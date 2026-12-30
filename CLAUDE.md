# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this is

PedEndoLit is a self-contained literature-surveillance dashboard for pediatric
endocrinology. It replaces a paid Perplexity Computer workflow: it pulls articles
from 19 monitored journals via PubMed (NCBI E-utilities), classifies each with a
rules-based classifier, and renders a single self-contained `PedEndoLit-Dashboard.html`
(data embedded, opens by double-click, no server required).

> **Correction, 2026-08-05:** this file previously said NCBI was "not reachable directly
> from the shell," which is why every fetch was routed through the PubMed MCP as an
> agent-only step. That is **false** — `esearch` and `efetch` both answer directly from
> the sandbox over plain HTTPS (verified: HTTP 200, ~0.2s, full metadata including
> abstracts, pub_types and MeSH). This matters a lot: `efetch` accepts up to 200 PMIDs
> per request, so a job the MCP path makes prohibitive (a full 2015-onward backfill,
> ~20k articles) is ~100 requests, i.e. minutes as a plain script. The MCP still works
> and the documented procedures below still use it; nothing has been migrated yet.
> *(Superseded 2026-10-13: both fetches are now scripts, `weekly_fetch.py` and
> `guideline_fetch.py`; see stage 1 below.)* Use
> `tool=` and `email=` params, and an API key, for anything beyond 3 req/sec.

This folder is a git repository (publishing = commit + push) but has no test suite,
linter, or build system — it's a small Python data pipeline plus one generated static
HTML file. There is no `npm test` / `pytest` / lint command to run; verification is done
by reading the `build_dataset.py` summary stats and spot-checking the generated dashboard
in a browser.

**Project docs, one home per kind of content:** `MEMORY.md` — current-state facts
(architecture, taxonomy, publishing, auth, operational traps); read it first.
`DECISIONS.md` — every standing decision with rationale and status (Active/Superseded).
`_log.md` — detailed reverse-chronological session log. `TASKS.md` — open ideas/backlog.
`WEEKLY_REFRESH_RUNBOOK.md` — the operational weekly procedure. `HANDOFF.md` — start-here
summary for a fresh session.

## The pipeline (three-stage, run in order)

1. **Fetch** — `python3 weekly_fetch.py` (since 2026-10-13; previously an agent-only
   PubMed MCP step) searches each journal in `journals.json` directly on PubMed over the
   last 21 days by **Entrez date** and writes `raw_articles.json`. The old 14-day
   publication-date window never saw articles PubMed dates by year only, which left
   606 articles from 2026 unfetched. `python3 audit_coverage.py` diffs the journal
   queries against everything the pipeline has seen (store, raw files, and
   `excluded_pmids.json`) and exits 1 if anything was never fetched.
2. **`build_dataset.py`** — reads `raw_articles.json`, runs it through `classifier.py`,
   dedupes by PMID against the existing store, applies the 60-day archive cutoff and
   `is_new` reset, and writes `pedendolit-data.json` (the datastore: active + archived
   articles, keyed by PMID).
3. **`build_dashboard.py`** — reads `pedendolit-data.json`, writes the self-contained
   `PedEndoLit-Dashboard.html` (data embedded inline) plus a copy to
   `01_Clinical_Research/` and the publish copy `index.html`.

Commands:
```
python3 build_dataset.py [--run-date YYYY-MM-DD] [--raw raw_articles.json] [--rebuild]
python3 build_dashboard.py
```

- `build_dataset.py` is **merge-only by default**: existing PMIDs are skipped, only
  new ones from `--raw` are classified and added.
- `--rebuild` reclassifies **everything from scratch** — but it reads from the raw
  file (default `raw_articles.json`), NOT from the existing store. Since the normal
  weekly run overwrites `raw_articles.json` with only that week's fetch, running
  `--rebuild` right after a normal weekly run will wipe the store down to just that
  week. Before a `--rebuild`, pass `--raw comprehensive_raw.json` (the maintained
  cumulative source — see `WEEKLY_REFRESH_RUNBOOK.md` for how to keep it current).
  Only use `--rebuild` after editing `classifier.py`.
- `--run-date` overrides "today" (useful for testing/backfills); it drives the
  60-day archive cutoff and `review_period` labeling.

The full weekly procedure is in `WEEKLY_REFRESH_RUNBOOK.md`. Since 2026-12-30 the weekly
refresh and the monthly guideline sweep run as cloud scheduled tasks in Christian's
"Informatics Work" Claude project, not on the Mac. Keep only one weekly task on. To trigger it, just ask: "run the PedEndoLit weekly refresh."

## Architecture / key files

- **`journals.json`** — the 19 monitored journals, each with `abbr` (used verbatim
  in the PubMed `[Journal]` field tag) and `peds_filter` (true = AND in `PEDS_TERMS`,
  a MeSH/title-abstract clause, aka "Template B"; false = journal is peds-endo-dedicated
  and doesn't need the filter, aka "Template A").
- **`classifier.py`** — pure functions, no I/O; a faithful port of the original
  `reclassify_v2.py` (spec v2.4.2 + Diabetes Classification Framework + Gender Medicine
  + the Bone/Mineral merge). `classify(art)` runs, in order: exclusion rules →
  topic/subtopic (25-branch waterfall in `classify_topic`) → study type → 4-tier impact
  (`classify_impact`, with a negative-outcome cap) → diabetes subtype → age range →
  society detection → board relevance → clinical bottom line → tags → open-access →
  rationale text. Input is a dict with `title, abstract, journal, journal_abbr,
  pub_types, authors, doi, pmid`; output merges the classification onto that dict.
  Edit this file to change classification logic — then `--rebuild` (see above).
  `classify_topic(art, trace=True)` also returns which branch fired and which literal(s)
  matched (title vs. abstract) — used by `apply_classifier_qa.py`'s root-cause report;
  `trace=False` (the default) is byte-identical to the original two-tuple return.
- **`build_dataset.py`** — pipeline stage 2 (see above). Also decodes HTML/XML
  entities in titles/abstracts at ingest (`_clean`), since PubMed metadata contains
  raw entities like `&#xa0;`. `ARCHIVE_AFTER_DAYS` at the top is the archive switch,
  currently `None` (nothing is ever hidden) — see the archive note below.
  `apply_topic_overrides()` applies per-PMID topic corrections from
  `classifier_qa_decisions.json`'s `residual_accepted` entries (classifier QA sweep
  residuals with no safe general-rule fix) on every build, merge or `--rebuild` —
  recomputes tags/subtype/rationale via the real classifier functions so nothing goes
  stale.
- **`merge_raw_sources.py`** — rebuilds `comprehensive_raw.json` from every raw file
  on disk, keeping the richest value per field per PMID, with no network calls. Run it
  before any `--rebuild`. It seeds from the current store first so a rebuild cannot
  delete an article that exists only in `pedendolit-data.json`.
- **Monthly guideline sweep** — triage for guidelines published outside the 19 monitored
  journals (the pipeline is journal-scoped and structurally cannot see them). Five parts:
  `guideline_fetch.py` (direct PubMed search by publication type AND title wording, since
  2026-10-13; also stamps `guideline_sweep_state.json`) → `guideline_sweep.py` (dedup vs store + `guideline_decisions.json`, classify) → a **Sonnet
  review subagent** that judges pediatric-ness and endocrine-ness and writes
  `guideline_verdicts.json` → `build_review_page.py` (self-contained `guideline_review.html`
  with checkboxes; Submit downloads `approved_pmids.json`) → `apply_approvals.py` (records
  decisions, emits `guideline_approved_raw.json`). **None of them write to the store** —
  approved records merge via `build_dataset.py --raw`. The agent step exists because
  `classify_topic` ends in an unconditional `return "General Endocrinology"`, so the
  classifier cannot reject an off-topic article, only mislabel it. Full procedure and the
  agent prompt are in `WEEKLY_REFRESH_RUNBOOK.md`.
- **`check_classifier_regressions.py`** — the deterministic, zero-LLM layer of classifier
  QA. Diffs topics between the last published store (`git HEAD`) and the working-tree
  store; exits 1 if any topic changed without a `classifier_qa_decisions.json` entry whose
  `target_topic` matches the new topic, if an article disappeared entirely, or (since
  2026-10-13) if any article lost metadata it had: abstract, authors, DOI, volume/issue/pages,
  PMC, publication types; if any pub_date is not ISO or lacks its precision; or if the
  guideline sweep is over 45 days old. `check_guideline_recall.py` separately guards the
  sweep's query against losing known guidelines. Reports
  `study_type`/`impact` drift without failing. `--bless PMID "reason"` records a correct-
  but-unpredicted change into the same ledger. **Run it after a rebuild and before
  committing** — it compares against `git HEAD`, so committing destroys the comparison.
- **Classifier QA sweep** — a different problem than the guideline sweep above: re-checks
  whether a PMID **already in the store** has the right topic (the guideline sweep only
  ever decides whether to add one). Same shape — `classifier_qa_sample.py` (stratified
  sample + a re-eligibility ledger, `classifier_qa_decisions.json`) → a **Sonnet judge
  subagent** (tri-state verdict: correct/defensible/wrong) → `build_classifier_qa_review.py`
  (`classifier_qa_review.html`, a topic dropdown per card) → `apply_classifier_qa.py`
  (records decisions, writes `classifier_qa_report.md` grouped by current→target topic
  with a title/abstract trigger-location signal). Never touches `classifier.py` or runs
  `--rebuild` — a human roots the report's groups into a code fix first. Full procedure
  and the judge prompt are in `CLASSIFIER_QA_RUNBOOK.md`.
- **`build_dashboard.py`** — pipeline stage 3. Contains the `WEB3FORMS_KEY` (bug/comment
  report form — safe to expose, send-only) and the Phase 2 Supabase config stubs
  (`SUPABASE_URL` / `SUPABASE_ANON_KEY`, currently empty — see Phase 2 below). Also
  contains the historical entry-date CSV override logic (`ENTRY_DATE_CSV`) — see the
  Month dating note below, since the runbook and `MEMORY.md` disagree on current behavior.
- **`pedendolit-data.json`** — the datastore. Top-level: `generated`, `review_period`,
  `last_run_date`, `articles` (list, keyed by `pmid`). Article fields include `title`,
  `abstract`, `journal`/`journal_abbr`, `authors`, `doi`, `pub_date`, `url`, `topic`,
  `study_type`, `ev_level`, `impact`, `board_relevant`, `tags`, `access`,
  `clinical_bottom_line`, `is_new`, `is_archived`.
- **`backfill_legacy_metadata.py`** — one-off/rare-use script for patching legacy
  article records from a raw MCP metadata dump (`--raw`, `--dry-run` supported).
  Not part of the normal weekly cycle.

## Taxonomy

16 topics (Diabetes, Growth, Puberty, Thyroid, Adrenal, Obesity/Metabolic, General
Endocrinology, Bone/Mineral, Pituitary, Hyperinsulinism, Genetics,
DSD, PCOS, Gender Medicine, Cancer Late Effects, Lipids) and 8 diabetes subtypes
(T1D, T1D·Stage, T2D, Technology, MODY/Monogenic, CFRD, GDM, Steroid-induced, General).
See `MEMORY.md` for the full rationale behind recent taxonomy changes (Gender Medicine,
the 2026-08-06 Bone/Mineral merge, Turner/Prader-Willi placement under Growth).
`Bone/Mineral` additionally carries a `subtopic`: Phosphate/FGF23, Skeletal Fragility,
PTH/Calcium, or Vitamin D/Rickets. It is the only non-Diabetes topic that uses `subtopic`.

## Things that will bite you

- **Month dating discrepancy**: `WEEKLY_REFRESH_RUNBOOK.md` describes month bucketing
  as entry-date-based (via the `all_articles_export.csv` override in
  `build_dashboard.py`); this was **reversed** on 2026-05-30 to publication-date
  (`pub_date`)-based bucketing, verified with 0 mismatches. `DECISIONS.md` is the
  authority; the runbook section is stale and hasn't been corrected.
- **`--rebuild` wipes the store to the current `raw_articles.json`** if run without
  `--raw comprehensive_raw.json` — always run `merge_raw_sources.py` first. See the
  runbook's "REBUILD PITFALL" callout.
- **Archiving is OFF** (`ARCHIVE_AFTER_DAYS = None`). The old 60-day rule keyed off
  `review_date`, which is when an article was *added*, not published — and the whole
  historical backfill shares one date, so all 1029 of those articles would have
  expired on the same weekly run. It was set to drop the site from 1287 articles to
  258 on 2026-08-30 and to 35 by late September. Don't re-enable it without also
  fixing what `review_date` means.
- **PubMed MCP `search_articles` errors (HTTP 500) at `max_results=500`** — always
  use 200; no monitored journal approaches that volume even over a multi-month window.
- **Data completeness is the classifier's real constraint.** Until 2026-08-04, 74% of
  the store had no abstract and was classified on title alone. If classification looks
  weak for a given article, check whether it actually has an abstract before touching
  `classifier.py`. ~430 records still lack one; those need a PubMed re-fetch (see
  `PedEndoLit Legacy Metadata Backfill Handoff.md`).
- **`is_new` means "added in the most recent run"**, not "new to this reader". It is a
  global flag, so it cannot answer "what's new for me" — that belongs to the per-user
  last-seen timestamp planned in Phase 3.
- Two large intermediate/output JSON files (`comprehensive_raw.json`,
  `pedendolit-data.json`) are the real state; the various `*.prev.json` and
  `*backfill*.json` files are point-in-time snapshots/inputs from past sessions,
  not live inputs to the pipeline. `_tmp_batches/` is gitignored but is a genuine
  metadata source for `merge_raw_sources.py` — don't delete it.

## Phase 2: accounts + saved articles (live since 2026-08-04)

Signed-in users can save articles to a personal list. All the client code lives in
the `HTML_TEMPLATE` string in `build_dashboard.py` — sign-in modal, per-card Save
buttons, the "My Saved Articles" tab, session persistence, and the stub rows shown
for saved PMIDs that have since dropped out of the dataset. **Edit the template, never
the generated HTML**, which is overwritten on every build.

- Supabase project `oiafndmmdplvitrttene` (`https://oiafndmmdplvitrttene.supabase.co`).
  Schema is one table, `public.saved_articles` (`user_id`, `pmid`, `saved_at`), created
  by `supabase_setup.sql`. **Only PMIDs are stored** — article text is read from the
  weekly dataset embedded in the page, so the saved list can never drift out of sync.
- `SUPABASE_URL` / `SUPABASE_ANON_KEY` at the top of `build_dashboard.py` are the
  feature's on/off switch. Emptying them rebuilds a pure Phase 1 page. The key is a
  publishable key and is safe in a public repo; the legacy `eyJ…` anon JWT is a drop-in
  substitute if it ever needs swapping.
- **`loadSaved()` issues a bare select with no `user_id` filter — per-user scoping rests
  entirely on Row-Level Security.** That's the correct design, but it means any change to
  the policies must be re-verified with a two-account isolation test. A broken policy
  would leak every user's list while looking completely normal in the UI.
- *(Corrected 2026-10-13, verified against the live auth settings: `mailer_autoconfirm`
  is false.)* Email confirmation is **ON**, with a six-digit code at signup, and there is
  a password-reset UI using six-digit email codes; both send through Resend on
  `pedsendobrief.org` (live since 2026-08-04, see `TASKS.md`). Signup is open. Google
  sign-in is enabled. Anonymous REST reads and writes to `saved_articles` and
  `user_prefs` are refused (HTTP 401, verified 2026-10-13).
- The page now fetches `@supabase/supabase-js` (pinned) from jsdelivr, so it is no longer
  strictly self-contained. If the CDN is blocked the dashboard still renders and accounts
  silently turn off.

## Publishing

Live at **https://pedsendobrief.org**, served by GitHub Pages from the `main` branch root
of https://github.com/molonych-source/pedendolit (public; repo name deliberately unchanged).
The old github.io URL 301-redirects. DNS is at Cloudflare: four apex A records to GitHub
Pages plus a `www` CNAME, all **DNS only** — Cloudflare's proxy blocks GitHub's TLS cert.

**The product is PedsEndoBrief** (renamed from PedEndoLit, 2026-08-04). Internal filenames,
the repo name, and `pedendolit-data.json` still use the old name on purpose — renaming them
is churn with real pipeline risk and no user-visible benefit.

This folder **is** the git repo. `build_dashboard.py` writes `index.html` here (the
published artifact, versioned) plus two identical convenience copies:
`PedEndoLit-Dashboard.html` here (gitignored — same bytes as `index.html`) and one at the
`01_Clinical_Research/` level, outside the repo. Publishing = commit and push; Pages
redeploys on its own, with a roughly 10-minute CDN cache. The weekly scheduled task
publishes this way when every check passes.
