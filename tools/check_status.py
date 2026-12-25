#!/opt/homebrew/bin/python3
# SPDX-License-Identifier: MIT
"""Gate for status records (data/status/<slug>/NNN.json). Exit 1 if any record fails.

    tools/check_status.py                 # every record, plus the spread of verdicts per volume
    tools/check_status.py --id math-003   # one record
    tools/check_status.py --shape         # without the book and the page cache: fields, allowed values, roll-up

A record is the answer to "has this problem been solved since the book was written?".
It passes only if what it claims can be traced:

  shape     the fields below, with the allowed values
  quotes    every evidence quote is a contiguous run of the page cached for its URL
            by tools/lit.py (whitespace ignored). A quote typed from memory fails
  solved    names the result, who, the year and the method, and has two sources
  claimed   a complete solution has been put forward but is not yet published or
            accepted: names what is claimed the same way, has two sources, and
            says in frontier what confirmation exists and what is still missing
  open      says how far things have got (frontier), and has a source from RECENT
            or later; if no such source exists the record must say confidence "low"

Fields: id, checked_at (YYYY-MM-DD), kind (conjecture | question | direction),
status (solved | claimed | partially_solved | unsolved | open_direction | undetermined),
confidence (high | medium | low), summary, searches [..], evidence [{url, title,
year, quote, supports}], and by status: solution {result, authors, year, method},
frontier, subproblems [{name, statement, posed, status, progress}], and notes.

posed is the article's own sentence that says the thing is not yet done, known or
proved, copied from the article's page (whitespace ignored). Every sub-problem that
is not an open direction has one; a question or conjecture without sub-problems has
one at the top level. It is
what keeps a plan, a forecast or an aside from being written up as a problem solved.
Records in LEGACY were written before this and are not held to it.
"""
from __future__ import annotations

import argparse
import collections
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from lit import cached, norm                        # noqa: E402

REPO = Path(__file__).resolve().parents[1]
STATUSES = {"solved", "claimed", "partially_solved", "unsolved", "open_direction", "undetermined"}
RECENT = 2019
DEFS = {      # the first sentence of each status in docs/核查规程.md step 3, word for word; the blind review uses these too
    "solved": "原文表述的问题已被解决（证明、否证，或达到了原文给的指标），并且已在同行评审的刊物正式发表，或被同行公认。",
    "claimed": "有人公开给出了完整的解决并为它负责，但还没到 `solved` 的门槛：只有预印本或手稿，只有形式化验证，或已出版而近年的专家综述仍称问题开放。未经人核对的 AI 生成稿、作者自己只称「候选证明」的稿件不算。",
    "partially_solved": "原文点名的某个子问题已经解决，或文献里明确当作「部分解决」的重要特例、弱化形式已经证明，而原问题没有闭合。只有解决声称、没有已确认结果的不算。",
    "unsolved": "仍然开放。界有改进、工具有发展但没有闭合任何一个陈述出来的问题，也记这一档。",
    "open_direction": "原文只是研究方向，没有可判定的完成判据。",
    "undetermined": "查不到足够证据，判不了。",
}
ROLLUP = ("有多个子问题时整篇这样取：全部 `solved` 记 `solved`；全部是 `solved` 或 `claimed`、且至少一个 `claimed`，记 `claimed`；"
          "有子问题 `solved` 或 `partially_solved`、其余没有闭合，记 `partially_solved`；全是 `open_direction` 记 `open_direction`；"
          "只剩 `open_direction` 和 `undetermined` 的记 `undetermined`；其余记 `unsolved`（只有 `claimed` 的子问题、别的仍开放，也是 `unsolved`，声称留在子问题里，照样进声称索引）。")
SUBPROBLEM = ("子问题必须是原文自己说成还没做到、还不知道或尚未证明的事。"
              "原文提到的计划、作者的预言、举例和展望里的条件句，"
              "后来有了结果的，写进 `frontier` 当里程碑，不立子问题。全文找不到这样一句话的，整篇记 `direction` / `open_direction`。")
LEGACY = ({f"math-{n:03d}" for n in range(1, 42)} | {f"physics-{n}" for n in range(239, 243)}
          | {"medicine-001", "medicine-002"})          # written before sub-problems had to quote the article


def article(slug: str, no: str) -> str:
    """The article as its page carries it, without spaces: what `posed` is checked against."""
    import build
    pages = sorted((REPO/build.SUBJECT[slug]).glob(f"*/{no}-*.md"))
    return "".join(pages[0].read_text(encoding="utf-8").split("-->", 3)[-1].split()) if pages else ""


def rollup(subs: list[str]) -> str:
    """The status of an article, from the statuses of its sub-problems (ROLLUP in words)."""
    s = set(subs)
    if s == {"solved"}:
        return "solved"
    if s <= {"solved", "claimed"}:
        return "claimed"
    if s & {"solved", "partially_solved"}:
        return "partially_solved"
    if s == {"open_direction"}:
        return "open_direction"
    if s <= {"open_direction", "undetermined"}:
        return "undetermined"
    return "unsolved"


def check(path: Path, shape: bool = False) -> list[str]:
    try:
        r = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        return [f"not JSON: {e}"]
    bad = []
    want = f"{path.parent.name}-{path.stem}"
    if r.get("id") != want:
        bad.append(f"id is {r.get('id')!r}, file says {want!r}")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(r.get("checked_at", ""))):
        bad.append("checked_at is not YYYY-MM-DD")
    if r.get("kind") not in {"conjecture", "question", "direction"}:
        bad.append(f"kind {r.get('kind')!r}")
    status = r.get("status")
    if status not in STATUSES:
        bad.append(f"status {status!r}")
    if r.get("confidence") not in {"high", "medium", "low"}:
        bad.append(f"confidence {r.get('confidence')!r}")
    if len(str(r.get("summary", ""))) < 40:
        bad.append("summary shorter than 40 characters")
    if len(r.get("searches") or []) < 2:
        bad.append("fewer than 2 searches recorded")
    if status == "open_direction" and r.get("kind") != "direction":
        bad.append("open_direction is for kind=direction; a conjecture or question is unsolved or undetermined")

    ev = r.get("evidence") or []
    years = []
    for n, e in enumerate(ev, 1):
        miss = [k for k in ("url", "title", "year", "quote", "supports") if not e.get(k)]
        if miss:
            bad.append(f"evidence {n}: missing {miss}")
            continue
        if not isinstance(e["year"], int):
            bad.append(f"evidence {n}: year is not a number")
        else:
            years.append(e["year"])
        page = "" if shape else cached(e["url"])
        if page is None:
            bad.append(f"evidence {n}: {e['url']} is not in the cache (read it with tools/lit.py)")
        elif not 15 <= len(e["quote"]) <= 700:
            bad.append(f"evidence {n}: quote must be 15-700 characters")
        elif not shape and norm(e["quote"]) not in norm(page):
            bad.append(f"evidence {n}: quote is not in the cached page: {e['quote'][:60]!r}")
    if not ev and status != "undetermined":
        bad.append("no evidence")

    if status in {"solved", "claimed"}:
        s = r.get("solution") or {}
        miss = [k for k in ("result", "authors", "year", "method") if not s.get(k)]
        if miss:
            bad.append(f"solution: missing {miss}")
        elif len(s["method"]) < 40:
            bad.append("solution.method shorter than 40 characters")
        if len({e.get("url") for e in ev}) < 2:
            bad.append(f"{status} needs two sources")
        if status == "claimed" and len(str(r.get("frontier", ""))) < 40:
            bad.append("claimed needs frontier: what confirmation exists and what is still missing")
    elif status in {"partially_solved", "unsolved", "open_direction"}:
        if len(str(r.get("frontier", ""))) < 40:
            bad.append("frontier (how far it has got) shorter than 40 characters")
        if (not years or max(years) < RECENT) and r.get("confidence") != "low":
            bad.append(f"no source from {RECENT} or later: find one, or set confidence to low and say so in notes")
    elif status == "undetermined" and len(str(r.get("notes", ""))) < 20:
        bad.append("undetermined needs notes saying what was looked for")
    for n, s in enumerate(r.get("subproblems") or [], 1):
        if s.get("status") not in STATUSES or not s.get("name") or not s.get("statement") or not s.get("progress"):
            bad.append(f"subproblem {n}: needs name, statement, status, progress")
    if want not in LEGACY:
        text = None if shape else article(path.parent.name, path.stem)
        asked = [(f"subproblem {n}", s.get("posed")) for n, s in enumerate(r.get("subproblems") or [], 1)
                 if s.get("status") != "open_direction"]
        if not asked and r.get("kind") in {"question", "conjecture"}:
            asked = [("the record", r.get("posed"))]
        for where, q in asked:
            q = "".join(str(q or "").split())
            if not 8 <= len(q) <= 400:
                bad.append(f"{where}: needs posed (8-400 characters): the article's own words, copied from its page, "
                           "saying this is not yet done, known or proved. No such sentence: it is a milestone for frontier, not a subproblem")
            elif text is not None and q not in text:
                bad.append(f"{where}: posed is not in the article: {q[:40]!r}")
    subs = [s.get("status") for s in r.get("subproblems") or []]
    if subs and status in STATUSES and set(subs) <= STATUSES and status != rollup(subs):
        bad.append(f"status is {status!r} but subproblems {subs} roll up to {rollup(subs)!r} (docs/核查规程.md step 3: "
                   "a claim alone does not make an article partially_solved; a confirmed special case goes in as its own subproblem)")
    return bad


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--id", help="e.g. math-003")
    ap.add_argument("--shape", action="store_true", help="skip the two checks that need the book's text and the cached pages")
    args = ap.parse_args()
    rules = (REPO/"docs"/"核查规程.md").read_text(encoding="utf-8")
    adrift = [k for k, v in {**DEFS, "ROLLUP": ROLLUP, "SUBPROBLEM": SUBPROBLEM}.items() if v not in rules]
    if adrift:
        print(f"docs/核查规程.md and DEFS/ROLLUP/SUBPROBLEM in tools/check_status.py no longer say the same thing: {adrift}")
        return 1
    root = REPO/"data"/"status"
    if args.id:
        slug, no = args.id.rsplit("-", 1)
        files = [root/slug/f"{no}.json"]
        if not files[0].exists():
            print(f"{args.id}: no record at {files[0]}")
            return 1
    else:
        files = sorted(root.glob("*/*.json"))
    failed, spread, pending = 0, collections.defaultdict(collections.Counter), []
    for f in files:
        bad = check(f, args.shape)
        if bad:
            failed += 1
            print(f"FAIL {f.parent.name}-{f.stem}")
            for b in bad:
                print(f"   - {b}")
        else:
            spread[f.parent.name][json.loads(f.read_text(encoding='utf-8'))["status"]] += 1
    for slug, c in sorted(spread.items()):
        n = sum(c.values())
        print(f"{slug}: {n} passed  " + "  ".join(f"{k}={v} ({v/n:.0%})" for k, v in c.most_common()))
    print(f"{len(files)-failed} of {len(files)} record(s) pass")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
