# manuscript-prep

A Claude skill with two modes: **Develop** writes a manuscript from results, figures and analysis code; **Format** fits a finished manuscript to a specific journal's requirements.

## Develop

Inventories what exists and says what's missing, agrees a story and figure-by-figure outline before any prose, then drafts in this order: Methods → Results → figure legends → Discussion → Introduction → Abstract → Title. Facts first, so the framing stays honest about what was actually shown.

Methods are built from the analysis scripts rather than from what a typical paper says — statistical tests, corrections, software versions, exclusion rules and how n was defined. Where the code and the notes disagree, it flags the conflict instead of picking one.

Nothing is invented. Missing values become bracketed placeholders, listed at the end.

## Format

Reads the target journal's profile, measures the manuscript, and produces a compliance table covering structure, every limit, abstract format, reference style, figure specs and required statements (data availability, ethics, funding, COI, AI use).

Mechanical fixes are applied without asking. Anything that changes what the paper says — cutting to fit a word limit, dropping a figure, moving Methods to a supplement — is proposed with specifics and applied only on approval.

Also handles reformatting for the next journal after a rejection.

## Contents

- `SKILL.md`
- `scripts/section_wordcount.py` — words per section for .docx or Markdown; handles manuscripts that use bold text instead of heading styles
- `references/reporting-guidelines.md` — which guideline applies (ARRIVE, CONSORT, STROBE, PRISMA…) and the items reviewers most often catch

## Journal profiles

Shared with `journal-fit`, stored at `~/.claude/journal-profiles/` (outside this repo).

## Requirements

- Python 3 for the word counter (standard library only)
- `docx` skill for Word output, `pdf` for reading PDFs
- `cite-check` for the reference list, `pub-figure` for figures
- Companion skills, not bundled: `lgtm`, `beep-boop-not`

## Install

```bash
git clone <this repo> ~/.claude/skills/manuscript-prep
```

## Status

Scripts tested on sample .docx and Markdown files. The skill itself hasn't been run end to end yet.

## License

Copyright (C) 2026 Stephen Decker

Licensed under the GNU General Public License v3.0. See [LICENSE](LICENSE).

You may use, modify and redistribute this, including commercially. Derivative
works must carry the same license and keep this notice, so the credit and the
freedoms travel together.
