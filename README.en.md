# Where the "10000 Selected Problems in Sciences" stand today

[中文](README.md) · **English** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Русский](README.ru.md)

*10000 Selected Problems in Sciences* (《10000 个科学难题》, Science Press, Beijing, published volume by volume from 2009) is a series in which researchers in each field wrote up the problems that were open at the time. The 10000 is the name of the series, not a count: the 11 volumes covered here hold 3177 articles (the biology volume is not included yet). More than a decade later, which of them have been solved, which have an answer that is not yet confirmed, and which are still open?

This repository answers that question article by article. Each article gets one record: its status today, who solved it, when and how, or how far things have got. Every claim carries a source link and a verbatim quote that can be checked.

**It is unfinished. We are publishing it so that it can be finished together.** 492 articles have a record (all of physics and the first 188 of mathematics). The other volumes have only a list of titles.

## Two things we are asking for

1. **Check the records.** They were written by an AI, and no domain expert has gone through them line by line, so some of them are wrong. Read the ones you know. A wrong verdict, a missing key paper, a claim that goes too far: all are worth reporting. Articles not yet checked can be claimed.
2. **Solve what is unsolved.** If you (or your AI) solve a problem marked unsolved, post the paper, preprint or formal proof in an issue, and the record will be updated under the same rules. The 86 entries marked "claimed, unconfirmed" most need someone in the field to confirm them or find the gap: see [有解决声称索引.md](有解决声称索引.md).

How to submit: [CONTRIBUTING.en.md](CONTRIBUTING.en.md).

## Results so far

| Volume | Checked | Solved | Claimed, unconfirmed | Partially solved | Unsolved | Open direction | Undetermined |
|---|---|---|---|---|---|---|---|
| [数学](数学/README.md) Mathematics | 188 | 7 | 28 | 41 | 98 | 13 | 1 |
| [物理学](物理学/README.md) Physics | 304 | 11 | 3 | 44 | 184 | 62 | 0 |

Title index only, not started: [化学](化学/README.md) Chemistry, [天文学](天文学/README.md) Astronomy, [地球科学](地球科学/README.md) Earth science, [海洋科学](海洋科学/README.md) Marine science, [交通运输科学](交通运输科学/README.md) Transportation science, [制造科学](制造科学/README.md) Manufacturing science, [信息科学](信息科学/README.md) Information science, [医学](医学/README.md) Medicine, [农业科学](农业科学/README.md) Agricultural science.

- [已解决索引.md](已解决索引.md): the 89 entries where an article or one of its sub-problems is solved, with the method.
- [有解决声称索引.md](有解决声称索引.md): the 86 entries where a complete solution has been put forward but not yet confirmed by peers.

## The statuses

| Status | In the records | Meaning |
|---|---|---|
| Solved | `solved` 已解决 | The problem as the article states it has been proved, refuted, or the stated target reached, and the result is published in a peer-reviewed venue or accepted by the field |
| Claimed, unconfirmed | `claimed` 有解决声称，待确认 | Someone has publicly given a complete solution and stands behind it, but there is only a preprint or manuscript, only a formal verification, or it is published while recent surveys still call the problem open |
| Partially solved | `partially_solved` 部分解决 | A sub-problem the article names, or a special case or weaker form the literature treats as significant, is solved; the original problem is not closed |
| Unsolved | `unsolved` 未解决 | Still open (including improved bounds that close no stated problem) |
| Open direction | `open_direction` 开放方向 | The article describes a research direction with no decidable end point; only progress is recorded |
| Undetermined | `undetermined` 未能判定 | Not enough evidence was found |

An article often holds several problems. The record lists them as sub-problems, judges each, and derives the article's status from them by a fixed rule. The full rules are in [docs/核查规程.md](docs/核查规程.md) (Chinese).

## What is in the repository

- `<volume>/README.md`: every article of the volume with its status.
- `<volume>/NNN-title.md`: a readable page for each checked article, generated from its record. Do not edit by hand.
- `data/status/<volume>/NNN.json`: the record for each article, the single source of truth. The fields are described at the top of `tools/check_status.py`.
- `docs/核查规程.md`: how to check and how to judge. `docs/子代理任务书.md`: the steps for writing one record (written as a brief for AI sub-agents; a person can follow it too).
- `tools/check_status.py`: the gate a record must pass. `tools/lit.py`: literature search and page cache.
- `data/second_opinion.tsv`: other models' independent verdict on each record, and how disagreements were handled.

The records, the rules and the generated pages are in Chinese. Issues and pull requests are welcome in any language.

## How the records were made, and how far to trust them

- The records were written by Anthropic's Claude: sub-agents searched the literature and wrote each record, and a main session read them through before accepting them. The facts come mainly from the sub-agents' searches; the main session did not go back to the primary literature for each one.
- Every evidence quote was checked by script against the fetched page: it is a contiguous run of text on that page, not written from memory. A genuine quote does not make the conclusion right.
- Part of the records were also sent to Gemini, GPT, Kimi and GLM for an independent verdict (without showing them ours), and each disagreement was handled one by one; see `data/second_opinion.tsv`. Many records have not been reviewed this way, or the opinions have not all been processed.
- 2025–2026 saw many proofs produced or assisted by AI. These are judged strictly. A manuscript signed only by an institution, with no named person responsible and no complete formalization, is not recorded as "claimed". One with a complete formalization that a third party has re-checked is recorded as "claimed", not "solved".
- Conflict of interest: the checker is Claude. Where an entry involves work by Anthropic or OpenAI, the record's `notes` say so.
- The check date is around 25 December 2026. Later developments are not included.

## Rules not yet settled

These rules were made up along the way, and the other models disagreed with them more than once. Discussion is welcome.

- Whether to keep "claimed, unconfirmed" as a status or fold it into "unsolved".
- A question the article calls unclear, whose answer in fact existed before the book: currently recorded as unsolved, since it is not progress made after the book.
- A text-only preprint posted in the last few weeks: currently not recorded as "claimed"; to be looked at again some weeks later.
- A result with no refereed paper but several independent proofs and a complete formalization: can it be "solved"? (Example: a metric of positive sectional curvature on S²×S², math-085.)
- A special case the article does not name but the literature does, now proved: is the article "partially solved"? (math-068, 167, 169 and 175 are currently judged inconsistently.)
- When the article's own definition is narrower than its title, which one decides? (Example: physics-286, pentaquarks.)
- For observational and experimental discoveries, where "claimed" ends and "solved" begins.

## Copyright

The text of the articles belongs to Science Press and the authors. **It is not in this repository.** What is here: the titles of the articles, the records we wrote, and single sentences quoted from the articles to identify each problem (the `posed` field). To read an article, find the book.

**Licence.** The records, indexes, documents and translations that we wrote are dedicated to the public domain under [CC0 1.0](LICENSE): anyone may use, adapt and include them without asking. If you use them, please cite the source (see [CITATION.cff](CITATION.cff)); this is a request, not a condition. The code under `tools/` is under the [MIT licence](tools/LICENSE).

**Not covered.** The titles of the book's articles and their arrangement into volumes (listed here only to identify the problems; any rights remain with their holders); sentences quoted word for word from the book, from papers and from web pages (they belong to their authors or publishers and are quoted here only for verification and comment); and whatever the links point to.

This project is not affiliated with Science Press or the editorial committees of the series, and is not an official project. If you hold rights in something here and think it should not be here, please open an issue and we will deal with it promptly.

*This page is a translation. The [Chinese README](README.md) is the reference version.*
