#!/opt/homebrew/bin/python3
# SPDX-License-Identifier: MIT
"""Literature lookup for status checks. Everything it shows is also cached, and a
status record may only quote text that is in the cache (tools/check_status.py).

    lit.py search "lattice embedding recursively enumerable degrees" --from-year 2009
    lit.py arxiv  "Vaught conjecture" [--cat math.LO] [--sort date]
    lit.py arxiv  --id 2610.15217                    # one preprint by its number
    lit.py wiki   "Vaught conjecture" [--lang zh] [--pick 2]
    lit.py fetch  https://...  [--grep WORD] [--hits 20]   # any page or PDF; --grep "open|unsolved" finds either word
    lit.py show   URL [--grep WORD]                  # reread what is cached for a URL
    lit.py quote  URL "exact words"                  # is this a contiguous run of the cached text?

search uses OpenAlex (title, year, authors, venue, citations, abstract) and falls back
to Crossref when OpenAlex keeps refusing anonymous searches (Crossref ranks poorly and
has few abstracts: prefer arxiv, wiki or a web search then); arxiv uses the arXiv API,
wiki the MediaWiki API. None needs a key; OpenAlex uses the one in
~/.config/openalex/api-key.txt if that file exists. A call that fails (rate limit,
error page, blocked site) exits non-zero and caches nothing.

The cache is .cache/pages/, one text file per URL (sha1 of the URL), not committed.
A file holds the page that fetch read, the abstract record that search or arxiv
returned, or both: an abstract record never stands in for the page.
"""
from __future__ import annotations

import argparse
import fcntl
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path

CACHE = Path(__file__).resolve().parents[1]/".cache"/"pages"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
OPENALEX_KEY = Path.home()/".config"/"openalex"/"api-key.txt"
ABSTRACT = "\n\n=== abstract record (search/arxiv) ===\n\n"
LIGATURES = str.maketrans({"ﬀ": "ff", "ﬁ": "fi", "ﬂ": "fl", "ﬃ": "ffi", "ﬄ": "ffl"})
BLOCKED = re.compile(r"Just a moment|Verifying your connection|Attention Required|Enable JavaScript and cookies|"
                     r"HTTP 50\d|Service Unavailable|Access Denied|403 Forbidden|404 Not Found|Page not found|"
                     r"Target URL returned error|^\{\"data\":null", re.I)


def norm(s: str) -> str:
    return " ".join(s.split())


def cache_path(url: str) -> Path:
    return CACHE/(hashlib.sha1(url.strip().encode()).hexdigest() + ".txt")


def parts(url: str) -> dict[str, str]:
    """What is cached for a URL: {"page": ..., "abstract": ...}, either or neither."""
    p = cache_path(url)
    if not p.exists():
        return {}
    head, _, body = p.read_text(encoding="utf-8").partition("\n\n")
    kind = re.search(r"(?m)^KIND: (.*)$", head)
    kinds = kind.group(1).split("+") if kind else ["page"]
    if "error" in kinds:
        return {}
    page, _, abstract = body.partition(ABSTRACT) if "abstract" in kinds and "page" in kinds else (body, "", "")
    return {"page": page} | ({"abstract": abstract} if abstract else {}) if "page" in kinds else {"abstract": body}


def save(url: str, text: str, kind: str) -> None:
    got = parts(url) | {kind: text}
    body = ABSTRACT.join(got[k] for k in ("page", "abstract") if k in got)
    CACHE.mkdir(parents=True, exist_ok=True)
    tmp = cache_path(url).with_suffix(f".{os.getpid()}.tmp")
    tmp.write_text(f"URL: {url}\nFETCHED: {time.strftime('%F')}\nKIND: {'+'.join(k for k in ('page', 'abstract') if k in got)}\n\n{body}",
                   encoding="utf-8")
    os.replace(tmp, cache_path(url))


def cached(url: str) -> str | None:
    """Everything cached for a URL as one text (a quote must be a contiguous run of it)."""
    got = parts(url)
    return ABSTRACT.join(got[k] for k in ("page", "abstract") if k in got) if got else None


def curl(url: str, accept: str = "*/*", timeout: int = 40) -> tuple[int, bytes]:
    p = subprocess.run(["/usr/bin/curl", "-sSL", "--max-time", str(timeout), "-A", UA, "-H", f"Accept: {accept}",
                        "--compressed", "-w", "\n%{http_code}", url], capture_output=True)
    if p.returncode != 0:
        raise RuntimeError(f"curl rc={p.returncode}: {p.stderr.decode(errors='replace')[:200]}")
    body, _, status = p.stdout.rpartition(b"\n")
    return int(status or 0), body


def reader(url: str) -> tuple[str, str]:
    """A page the site would not give us, through TinyFish Fetch (free, 1000 URLs a day): (text, why not)."""
    key = Path.home()/".config"/"tinyfish"/"api-key.txt"
    if not key.exists():
        return "", "no reader: ~/.config/tinyfish/api-key.txt is missing"
    throttle("tinyfish-fetch", 1.0)
    p = subprocess.run(["/usr/bin/curl", "-sS", "--max-time", "90", "-X", "POST", "https://api.fetch.tinyfish.ai",
                        "-H", "Content-Type: application/json", "-H", "X-API-Key: " + key.read_text().strip(),
                        "-d", json.dumps({"urls": [url]})], capture_output=True)
    try:
        got = json.loads(p.stdout)
        text = (got.get("results") or [{}])[0].get("text") or ""
    except (json.JSONDecodeError, AttributeError, IndexError):
        return "", f"reader: {p.stdout[:160].decode(errors='replace') or p.stderr[:160].decode(errors='replace')}"
    return text, (unusable(text) if text else f"reader: {str(got.get('errors') or got)[:160]}")


def throttle(name: str, gap: float) -> None:
    """At most one call per `gap` seconds to a service, across every process using this cache."""
    CACHE.mkdir(parents=True, exist_ok=True)
    with open(CACHE.parent/f"{name}.lock", "a+") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        f.seek(0)
        wait = float(f.read() or 0) + gap - time.time()
        if wait > 0:
            time.sleep(wait)
        f.seek(0)
        f.truncate()
        f.write(str(time.time()))


def api(url: str, accept: str, name: str, gap: float, good, pauses: tuple = (5, 20, 45)) -> bytes:
    """A keyless API call that waits its turn and retries when the service says slow down."""
    for pause in (*pauses, None):
        throttle(name, gap)
        status, raw = curl(url, accept)
        if status == 200 and good(raw):
            return raw
        if pause is None:
            raise RuntimeError(f"{name} did not answer (HTTP {status}): {raw[:160].decode(errors='replace')!r}")
        asked = re.search(rb'"retryAfter":\s*(\d+)', raw)         # OpenAlex says how long to stay away
        if asked and int(asked.group(1)) <= 120:
            pause = int(asked.group(1)) + 1
        print(f"{name}: HTTP {status}, retrying in {pause}s", file=sys.stderr)
        time.sleep(pause)


class Text(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.out, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "noscript", "svg"):
            self.skip += 1
        elif tag in ("p", "br", "div", "li", "h1", "h2", "h3", "h4", "tr", "blockquote"):
            self.out.append("\n")

    def handle_endtag(self, tag):
        if tag in ("script", "style", "noscript", "svg") and self.skip:
            self.skip -= 1

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)


def to_text(raw: bytes) -> str:
    if raw[:5] == b"%PDF-":
        p = subprocess.run(["/opt/homebrew/bin/pdftotext", "-layout", "-", "-"], input=raw, capture_output=True)
        return p.stdout.decode("utf-8", errors="replace").translate(LIGATURES)
    s = raw.decode("utf-8", errors="replace")
    if not re.search(r"<(!doctype|html|head|body)\b", s[:4000], flags=re.I):
        return s                                      # source code, Markdown, plain text: a "<" there is not a tag
    t = Text()
    t.feed(s)
    return re.sub(r"\n\s*\n+", "\n\n", html.unescape("".join(t.out))).strip()


def unusable(text: str) -> str:
    """Why a fetched text is not the page (empty string when it looks like one)."""
    flat = norm(text)
    if len(flat) < 200:
        return f"only {len(flat)} characters"
    m = BLOCKED.search(flat[:3000]) if len(flat) < 4000 else re.search(r"Target URL returned error \d+", flat[:600])
    return f"looks like an error or challenge page ({m.group(0)!r})" if m else ""


def grep(text: str, word: str | None, limit: int, hits: int = 8) -> str:
    if not word:
        return text[:limit]
    found = [m.start() for m in re.finditer("|".join(re.escape(w) for w in word.split("|") if w), text, flags=re.I)]   # a|b: either
    spans: list[list[int]] = []
    for h in found:                                   # windows that overlap are shown once
        lo, hi = max(0, h-400), h+600
        if spans and lo <= spans[-1][1]:
            spans[-1][1] = hi
        else:
            spans.append([lo, hi])
    if not spans:
        return f"(no match for {word!r} in {len(text)} chars)"
    more = f"\n---\n({len(spans)-hits} more passage(s); --hits {len(spans)} shows all)" if len(spans) > hits else ""
    return f"({len(found)} match(es) in {len(spans)} passage(s))\n" + "\n---\n".join(norm(text[a:b]) for a, b in spans[:hits]) + more


def openalex(a) -> tuple[list[tuple], str]:
    q = {"search": a.query, "per-page": str(a.n),
         "select": "id,doi,title,publication_year,authorships,cited_by_count,abstract_inverted_index,primary_location,type"}
    if a.from_year:
        q["filter"] = f"from_publication_date:{a.from_year}-01-01"
    if a.sort == "date":
        q["sort"] = "publication_date:desc"
    if OPENALEX_KEY.exists():               # a free key lifts the limit on anonymous searches
        q["api_key"] = OPENALEX_KEY.read_text().strip()
    data = json.loads(api("https://api.openalex.org/works?" + urllib.parse.urlencode(q), "application/json", "openalex", 0.3,
                          lambda raw: b'"results"' in raw, pauses=(40,)))
    rows = []
    for w in data["results"]:
        inv = w.get("abstract_inverted_index") or {}
        abstract = " ".join(t for _, t in sorted((i, t) for t, idx in inv.items() for i in idx))
        authors = ", ".join(x["author"]["display_name"] for x in (w.get("authorships") or [])[:5])
        venue = ((w.get("primary_location") or {}).get("source") or {}).get("display_name") or ""
        rows.append((w.get("publication_year"), w.get("title"), authors, venue, w.get("cited_by_count"), w.get("type"), w.get("doi") or w["id"], abstract))
    return rows, f"{len(rows)} of {data.get('meta', {}).get('count')} works, OpenAlex"


def crossref(a) -> tuple[list[tuple], str]:
    q = {"query": a.query, "rows": str(a.n), "select": "DOI,title,author,container-title,issued,abstract,type,is-referenced-by-count"}
    if a.from_year:
        q["filter"] = f"from-pub-date:{a.from_year}"
    if a.sort == "date":
        q["sort"], q["order"] = "issued", "desc"
    data = json.loads(api("https://api.crossref.org/works?" + urllib.parse.urlencode(q), "application/json", "crossref", 0.5,
                          lambda raw: b'"items"' in raw))["message"]
    rows = []
    for w in data["items"]:
        authors = ", ".join(" ".join(x for x in (p.get("given"), p.get("family")) if x) for p in (w.get("author") or [])[:5])
        year = ((w.get("issued") or {}).get("date-parts") or [[None]])[0][0]
        abstract = norm(html.unescape(re.sub(r"<[^>]+>", " ", w.get("abstract") or "")))
        rows.append((year, norm(" ".join(w.get("title") or [])), authors, " ".join(w.get("container-title") or []),
                     w.get("is-referenced-by-count"), w.get("type"), "https://doi.org/" + w["DOI"], abstract))
    return rows, f"{len(rows)} of {data.get('total-results')} works, Crossref (OpenAlex was not answering; Crossref has fewer abstracts)"


def cmd_search(a) -> int:
    try:
        rows, where = openalex(a)
    except RuntimeError as e:
        print(f"{e}\nfalling back to Crossref", file=sys.stderr)
        rows, where = crossref(a)
    for year, title, authors, venue, cited, kind, url, abstract in rows:
        save(url, f"{title}\n{authors}\n{venue}, {year}\n\n{abstract}", "abstract")
        print(f"[{year}] {title}\n    {authors} | {venue} | cited {cited} | {kind}\n"
              f"    {url}\n    {abstract[:a.abstract] if abstract else '(no abstract)'}\n")
    print(f"({where}; abstract records cached under the URL shown)")
    return 0


def cmd_arxiv(a) -> int:
    if a.id:
        q = {"id_list": a.id}
    elif a.query:
        terms = " AND ".join(f"all:{w}" for w in re.findall(r"[\w'-]{3,}", a.query))      # bare "all:a b" is an OR
        q = {"search_query": terms + (f" AND cat:{a.cat}" if a.cat else ""), "max_results": str(a.n),
             "sortBy": "submittedDate" if a.sort == "date" else "relevance", "sortOrder": "descending"}
    else:
        print("give a query or --id", file=sys.stderr)
        return 2
    raw = api("https://export.arxiv.org/api/query?" + urllib.parse.urlencode(q), "*/*", "arxiv", 3.2,
              lambda raw: raw.lstrip()[:5] == b"<?xml")
    ns = {"a": "http://www.w3.org/2005/Atom", "x": "http://arxiv.org/schemas/atom"}
    entries = [e for e in ET.fromstring(raw).findall("a:entry", ns) if e.findtext("a:title", "", ns).strip() != "Error"]
    for e in entries:
        url = re.sub(r"v\d+$", "", e.findtext("a:id", "", ns).replace("http://", "https://"))
        title, summary = norm(e.findtext("a:title", "", ns)), norm(e.findtext("a:summary", "", ns))
        authors = ", ".join(x.findtext("a:name", "", ns) for x in e.findall("a:author", ns)[:5])
        date, cat = e.findtext("a:published", "", ns)[:10], (e.find("x:primary_category", ns).get("term") if e.find("x:primary_category", ns) is not None else "")
        journal = norm(e.findtext("x:journal_ref", "", ns))
        save(url, f"{title}\n{authors}\narXiv, {date}\n\n{summary}", "abstract")
        print(f"[{date}] {title}\n    {authors} | {cat}{' | published: ' + journal if journal else ''}\n    {url}\n    {summary[:a.abstract]}\n")
    print(f"({len(entries)} preprint(s); abstract records cached under the URL shown)")
    return 0 if entries or not a.id else 1


def cmd_wiki(a) -> int:
    base = f"https://{a.lang}.wikipedia.org/w/api.php?"
    found = json.loads(api(base + urllib.parse.urlencode({"action": "query", "format": "json", "list": "search",
                                                         "srsearch": a.query, "srlimit": "6"}), "application/json", "wikipedia", 0.3,
                           lambda raw: b'"query"' in raw))["query"]["search"]
    if len(found) < a.pick:
        print(f"({len(found)} article(s) found)")
        return 1
    title = found[a.pick-1]["title"]
    pages = json.loads(api(base + urllib.parse.urlencode({"action": "query", "format": "json", "prop": "extracts", "explaintext": "1",
                                                         "redirects": "1", "titles": title}), "application/json", "wikipedia", 0.3,
                           lambda raw: b'"query"' in raw))["query"]["pages"]
    pg = next(iter(pages.values()))
    url = f"https://{a.lang}.wikipedia.org/wiki/" + urllib.parse.quote(pg["title"].replace(" ", "_"))
    save(url, pg.get("extract", ""), "page")
    others = "; ".join(f"{n}. {x['title']}" for n, x in enumerate(found, 1))
    print(f"{pg['title']}\n{url}\n({len(pg.get('extract', ''))} chars cached; search results: {others}; --pick N reads another)\n\n"
          f"{grep(pg.get('extract', ''), a.grep, a.limit, a.hits)}")
    return 0


def cmd_fetch(a) -> int:
    text = None if a.refresh else parts(a.url).get("page")
    if text is None:
        try:
            status, raw = curl(a.url)
            body = to_text(raw)
            why = f"HTTP {status}" if status >= 400 else unusable(body)
        except RuntimeError as e:
            body, why = "", str(e)
        if why:                                  # blocked or script-rendered: ask the reader
            print(f"direct fetch: {why}; trying the reader", file=sys.stderr)
            body, why = reader(a.url)
        if why:
            print(f"(could not read {a.url}: {why}; nothing cached)")
            return 1
        save(a.url, body, "page")
        text = body
    print(f"({len(text)} chars of the page cached for {a.url})\n\n{grep(text, a.grep, a.limit, a.hits)}")
    return 0


def cmd_show(a) -> int:
    text = cached(a.url)
    if text is None:
        print("(not cached; fetch it first)")
        return 1
    print(f"(cached: {' + '.join(parts(a.url))})\n" + grep(text, a.grep, a.limit, a.hits))
    return 0


def cmd_quote(a) -> int:
    text = cached(a.url)
    if text is None:
        print("NOT CACHED")
        return 1
    ok = norm(a.text) in norm(text)
    print("OK" if ok else "NOT FOUND (the quote must be a contiguous run of the cached text)")
    return 0 if ok else 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name, fn in (("search", cmd_search), ("arxiv", cmd_arxiv)):
        p = sub.add_parser(name)
        p.add_argument("query", nargs="?" if name == "arxiv" else None)
        p.add_argument("--from-year", type=int)
        p.add_argument("--n", type=int, default=8)
        p.add_argument("--sort", choices=["relevance", "date"], default="relevance")
        p.add_argument("--abstract", type=int, default=500, help="characters of abstract to print")
        p.set_defaults(fn=fn)
    sub.choices["arxiv"].add_argument("--cat", help="arXiv category, e.g. math.LO")
    sub.choices["arxiv"].add_argument("--id", help="arXiv number(s), comma-separated")
    p = sub.add_parser("wiki")
    p.add_argument("query")
    p.add_argument("--lang", default="en")
    p.add_argument("--pick", type=int, default=1, help="which search result to read")
    p.set_defaults(fn=cmd_wiki)
    p = sub.add_parser("fetch")
    p.add_argument("url")
    p.add_argument("--refresh", action="store_true")
    p.set_defaults(fn=cmd_fetch)
    p = sub.add_parser("show")
    p.add_argument("url")
    p.set_defaults(fn=cmd_show)
    for name in ("wiki", "fetch", "show"):
        sub.choices[name].add_argument("--grep")
        sub.choices[name].add_argument("--limit", type=int, default=3000)
        sub.choices[name].add_argument("--hits", type=int, default=8, help="passages to print for --grep")
    p = sub.add_parser("quote")
    p.add_argument("url")
    p.add_argument("text")
    p.set_defaults(fn=cmd_quote)
    a = ap.parse_args()
    try:
        return a.fn(a)
    except RuntimeError as e:
        print(f"FAILED: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
