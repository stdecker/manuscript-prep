---
name: manuscript-prep
description: Develop a full research manuscript from the user's results, figures, notes and analysis code, section by section in the user's own academic voice, and format a finished manuscript to a specific journal's requirements (word and figure limits, abstract structure, section order, reference style, required statements) with a compliance checklist and a .docx. Use whenever the user wants to draft, write up, assemble or outline a paper, write Methods or Results from analysis output, reformat a paper for a journal, resubmit to a new journal after rejection, or check a manuscript against author guidelines, even if they only say "turn this into a paper" or "get this ready for J Physiol".
---

# manuscript-prep

Two modes. **Develop** writes the paper. **Format** fits a finished paper to a journal. Ask which one if it isn't obvious; "write up these results" is Develop, "get this ready for [journal]" is Format, and a new paper headed to a named journal is Develop then Format.

Follow `lgtm` throughout: the user's claims, framing and positions go in as they state them, nothing outside the request changes, and problems get flagged rather than silently fixed. All prose follows `beep-boop-not`, Academic register (read `references/voice.md` in that skill before drafting).

## Ground rules for both modes

- **No invented content.** Every number, n, p value, reagent, strain, instrument and citation comes from the user's material. Where something is missing, leave a bracketed placeholder ("[n per group]", "[catalog #]", "[citation: proximal tubule OXPHOS dependence]") and list the placeholders at the end. A plausible-looking invented detail is worse than a gap because it survives proofreading.
- **Citations come from real sources.** Prefer the user's Zotero library (`zotero_search`). New citations come from PubMed or Scite searches and get checked by `cite-check` before the draft is called done.
- **Journal profiles** live in `~/.claude/journal-profiles/` (format and rules in the README there). Read the target journal's profile if it exists. Create or refresh it from the live author instructions if it doesn't, or if `checked:` is older than about 6 months.
- **Confidentiality.** Results may be unpublished, and in an industry setting they may be company-confidential. Don't paste unpublished results into outside search tools; search with keywords instead.

---

## Develop mode

### D1. Inventory

Gather and list what you have: aims or hypothesis, figures (files or descriptions), stats output, analysis scripts, lab notes or protocols, prior abstracts or posters, target journal if any. Read manuscripts with the `docx` or `pdf` skills as needed. Then tell the user in a few lines what's there and what's missing for a complete paper (e.g., "no stats for Fig 3B", "methods for the high-resolution respirometry protocol aren't in the notes").

### D2. Story and outline

Before writing prose, propose a one-paragraph story (gap, question, approach, main finding, why it matters) and a figure-by-figure outline: for each figure, the one claim it supports and the panels. Stop here and get the user's OK. The figure order is the paper's argument, and changing it after the Results are written means rewriting them.

### D3. Draft section by section

Order: Methods → Results → figure legends → Discussion → Introduction → Abstract → Title. Methods and Results are the facts. Writing them first keeps the Introduction and Discussion honest about what was actually shown.

Stop after each section for review unless the user says to draft straight through.

**Methods.** Build from the user's protocols and the analysis code, not from what a typical paper would say.
- Read the analysis scripts for the statistical tests, corrections, software and package versions, exclusion rules, and how n was defined. If the code and the notes disagree, flag it rather than picking one.
- Name species, strain, sex, age, supplier, housing, diet and duration. Name instruments and assay conditions with values and units.
- Include the ethics/IACUC or IRB statement as a placeholder unless they give the protocol number.
- Check the draft against the reporting guideline that applies (`references/reporting-guidelines.md`). Report missing items as a short list. Don't pad the Methods to cover them.

**Results.** One subsection per figure, led by the claim. Numbers inline in the user's style: group means ± SD with units and p values ("CONTROL: 45.4 ± 11.2 and CSC: 27.5 ± 12.0 pmol O2/s/mg; p = 0.01"). Report what was measured, with no interpretation beyond a clause.

**Figure legends.** Title sentence stating the finding, then panel descriptions, then n, the statistical test, and what the error bars show. If `pub-figure` made the figures, use its figure specs.

**Discussion.** Main finding first. Then how it fits or conflicts with prior work (cited), mechanism and alternative explanations, limitations in their own plain sentences, and a short conclusion. Use "Collectively," or "Our findings underscore that..." once at most.

**Introduction.** 3–5 paragraphs that narrow from the field to the gap. End with "Accordingly, the purpose of this study was to..." or "Therefore, this study aimed to..." and the hypothesis.

**Abstract.** Match the target journal's format and limit if known; otherwise ~250 words, unstructured.

### D4. Hand-off

Assemble the full draft (Markdown, or .docx via the `docx` skill if they want Word), then:
- run `cite-check` on the reference list
- list remaining placeholders and the reporting-guideline gaps
- offer, in one line, `council` review mode on the draft, and `journal-fit` if there's no target yet

---

## Format mode

### F1. Load the requirements

Read or build the journal profile, all sections. Confirm the article type with the user if more than one could apply. Note whether initial submission is format-free. If it is, say so; then only the required items matter for first submission.

### F2. Measure the manuscript

Run the section counter on the manuscript:

```bash
python ~/.claude/skills/manuscript-prep/scripts/section_wordcount.py <manuscript.docx|.md>
```

It prints words per heading and totals. Apply the journal's rule for what counts (many exclude abstract, methods, references and legends) when comparing to the limit. Also count figures, tables, references, abstract words and title length.

### F3. Compliance checklist

Check every item in the profile and produce a table:

| Requirement | Journal rule (source) | Manuscript now | Status |
|---|---|---|---|

Status is ✅ meets, ❌ fails, or ⚠️ can't tell. Cover structure and order, every limit, abstract format, keywords, running head, reference style and limit, figure specs, required statements (data and code availability, ethics, funding, COI, author contributions, AI-use disclosure), reporting-guideline checklist, and the cover letter if required.

### F4. Fix

Mechanical fixes the user doesn't need to approve one by one: section order and headings, reference style (`formatCitation` / `exportCitation` with the journal's CSL style, or Zotero `zotero_export_bibliography`), abstract headings, statement placement, figure callout format, units and abbreviation conventions.

Changes that alter content need the user's call, because they change what the paper says: cutting words to fit a limit, moving Methods to a supplement, merging or dropping figures, shortening the title. Propose specific cuts (which sentences, and how many words each saves) and apply only what they approve. For figure resizing or re-export, hand the specs to `pub-figure`.

Required statements the user hasn't provided get placeholders in the journal's wording, not drafted facts.

### F5. Output

- the formatted manuscript as .docx (via the `docx` skill), using the journal template if one exists
- the checklist, with what's still open at the top
- a cover-letter draft if the journal wants one, in the user's voice, with [placeholders] for anything they haven't said (why this journal, suggested reviewers)

### Resubmitting after rejection

Treat it as Format mode against the new journal. Also go through the old reviews: list points that will likely come up again and say whether the current draft addresses each. Don't silently revise to answer them; that's the user's decision.
