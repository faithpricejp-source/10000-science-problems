# How to take part

[中文](CONTRIBUTING.md) · **English** · [日本語](CONTRIBUTING.ja.md) · [한국어](CONTRIBUTING.ko.md) · [Español](CONTRIBUTING.es.md) · [Français](CONTRIBUTING.fr.md) · [Deutsch](CONTRIBUTING.de.md) · [Русский](CONTRIBUTING.ru.md)

Two kinds of contribution are welcome: checking the records, and solving the problems. An issue is enough; you do not need git. If you prefer to edit a record directly, send a pull request. Any language is fine.

What you submit is released under the repository's licences: code under `tools/` under MIT, everything else under CC0 1.0 (see the Copyright section of the [README](README.en.md)). Please do not paste the book's text or long passages from third parties.

## 1. You disagree with a record

Open an issue with the article id in the title (for example `math-085`) and say:

- What is wrong: the status, the way the sub-problems are split, a missing paper, a misread quote, a claim that is too strong or too cautious.
- On what grounds: a link to a paper, preprint, survey or problem list, ideally down to the theorem or sentence.

A confirmation such as "this is my field and this record is right" is just as useful. Please leave one.

## 2. Claim an article that has not been checked

Any article marked 尚未核查 (not yet checked) in a volume's `README.md` can be claimed. The articles are not in the repository, so you need the book; find the article by its number and title in the volume's index.

1. Read [docs/核查规程.md](docs/核查规程.md) and [docs/子代理任务书.md](docs/子代理任务书.md) (Chinese; a machine translation is good enough to work from).
2. Write `data/status/<volume>/NNN.json` on the model of the existing records. Good ones to copy from: math 005, 059, 071, 083, 107, 125, 148; physics 025, 157, 228.
3. Run `python3 tools/check_status.py --shape --id <id>`. It checks the fields, the allowed values, and how the article's status is derived.
4. Send a pull request. The readable pages and indexes are regenerated from the records by the maintainers; do not edit them.

The full gate (without `--shape`) checks two more things. It cannot run in the public repository, so the maintainers run it before merging: every evidence quote must be a contiguous run of text on the page it cites (you can check this yourself after `tools/lit.py fetch <url>` puts the page in the cache), and `posed` must be the article's own words.

A pull request is not merged with the button: the pages and indexes are generated from the record files, so the maintainers check the change, bring it in, regenerate, then close the pull request with a note naming the commit that took it. That commit credits you as co-author.

Records are currently written in Chinese. If you cannot write Chinese, write the record in English and say so; the maintainers will translate it.

Writing records with an AI is fine; that is how these were made. Say which model you used, and make sure every quote really is on the page you cite.

## 3. You have solved a problem

Open an issue with the article id and "solution claim" in the title, and give:

- The exact statement of the result, and which sub-problem of the record it answers.
- A link to the paper, preprint or formal-proof repository.
- Who stands behind it (named people), whether anyone else has checked it, and whether AI was used in the proof.

The record is then updated under step 3 of [docs/核查规程.md](docs/核查规程.md):

- A complete solution given publicly by named authors who stand behind it is recorded as "claimed, unconfirmed". A text-only manuscript only a few weeks old is first recorded as progress and looked at again later; one with a complete, machine-checked formalization is not held back.
- Once it is published after peer review, or used as an established result in someone else's refereed paper, or a survey of the field says the problem is solved, it is recorded as "solved".
- A special case, a result under extra hypotheses, or an improved bound goes into the progress notes, and the rules decide whether it counts as "partially solved".

This repository records status. It does not referee proofs; whether a proof is right is for the field to say.

## 4. You disagree with the rules

The README lists the rules that are not yet settled. To discuss one, open an issue whose title starts with "Rules:".

## The fields of a record

`id`, `checked_at`, `kind` (conjecture / question / direction), `status`, `confidence`, `summary` (the state of things, written for a non-specialist), `searches` (what was looked for), `evidence` (`url`, `title`, `year`, `quote`, `supports`), `subproblems` (`name`, `statement`, `posed`, `status`, `progress`), `solution` (when solved or claimed: `result`, `authors`, `year`, `method`), `frontier` (how far things have got), `notes` (remarks on the verdict, the other possible reading, what was not verified, conflicts of interest). The details are at the top of `tools/check_status.py`.

*This page is a translation. The [Chinese version](CONTRIBUTING.md) is the reference.*
