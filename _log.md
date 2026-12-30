# PedsEndoBrief — Project Log

Reverse-chronological record of what happened and when. Rationale for standing choices lives
in `DECISIONS.md`; current-state facts live in `MEMORY.md`. Backfilled 2026-08-04 from the
git history (33 commits to that date) and the dated sections formerly in `MEMORY.md`.

---

### [2026-12-30] missing-guidelines list: 77 added, 19 relabeled

Christian approved numbers 1-63, D3, and R1-R7 from the gap review
(https://claude.ai/artifact/U2KuG9XV7ffRk4XBo26DmT). Merged with `--backfill` and
`--run-date 2026-12-29`, so the 72 NEW flags from 12-29 are unchanged. Store 11399 -> 11476.

- **77 added** (76 for numbers 1-63, plus 41741298, declined 2026-10-13 and now approved).
  Raw records: `raw_guidelines_2026-12-30_gap_list.json`.
- **29 of the 77 had the wrong automatic topic**; topic set per article in
  `classifier_qa_decisions.json` (`decided_by: claude`, not yet reviewed by Christian).
- **R1-R6:** 12 articles relabeled Guideline/Consensus and recorded as approved. The four ISPAD
  2026 chapters now head their 2022 and 2018 editions in `guideline_groups.json`.
- **R7:** 7 articles that are not guidelines relabeled by hand (31694397, 32229598, 37051202,
  37278187, 42800888, 42137355, 40623385). **A `--rebuild` would undo R7**: the title test in
  `classify_study_type` marks them as guidelines again. A lasting fix needs a classifier change.
- `check_guideline_recall.py` will now report misses: many of these were approved precisely
  because the sweep's query cannot find them. The query change is not yet decided.

### [2026-12-30] guideline approvals (December sweep)

Christian reviewed the 13 December candidates and approved 8: 42948146, 42977490, 42876094,
43073169, 42887691, 43084303, 42974096, 42947898. The other 5, plus the 12 the agent rejected,
are recorded as rejected in `guideline_decisions.json` (671 -> 696). Merged with `--backfill`, so
the 72 NEW flags from 12-29 are unchanged. Store 11391 -> 11399. Regression check PASS.

### [2026-12-29] weekly-refresh (catch-up, cloud, Informatics Work project)

First refresh since 2026-11-15. Two causes: the cloud weekly task could not reach NCBI (failed
all 5 runs, 11-29 to 12-27), and the Mac run stopped at `check_classifier_regressions.py` because
the sweep date on main was still 2026-10-13. The sweep had in fact run on 11-01 and 12-01; its
results were on unmerged `claude/guideline-sweep-*` branches.

- `guideline_sweep_state.json` now records the 2026-12-01 run. This records that the sweep RAN,
  not that it was reviewed: 13 December candidates (7 accept, 6 borderline) still await
  Christian's decision and none were added.
- Gap fetch, Entrez window 2026-11-12 -> 2026-12-10 plus 12 PMIDs from the coverage audit,
  merged with `--backfill` (not flagged NEW); then the normal 21-day run.
- **217 added** (72 flagged NEW), 7 excluded in the two date-window runs; store 11174 -> 11391,
  0 removed. 84 of 217 dates corrected.
- `check_classifier_regressions.py` PASS; `audit_coverage.py` PASS (634 PMIDs, 0 never fetched).
  `pedendolit-data.json` 41.1 MB of the 45 MB limit.
- 3 PRACTICE-ALTERING: 43131056 (ISPAD 2026 DKA/HHS), 43183013 (ADA Standards 2027, children and
  adolescents), 43191533 (pediatric insulin injection technique). 10 HIGH, 62 MODERATE, 142 LOW.
- Classifier follow-ups: 43038348 (genetics of skeletal maturity) filed HIGH under Diabetes;
  42900778 (low-carbohydrate diets, perinatal outcomes in women) is likely adult-only.

### [2026-11-15] weekly-refresh

Scheduled run, Mac mini. Followed the current runbook path (`weekly_fetch.py`, Entrez-date
window 2026-10-25 -> 2026-11-15, all 19 journals) rather than the older MCP `pdat` steps in the
scheduled-task prompt, since the runbook is authoritative. **No fetch errors**; 93 PMIDs across
15 journals (4 journals returned 0, normal). 61 already stored, 2 excluded (erratum/retraction),
**30 new articles added and flagged NEW**.

- `audit_coverage.py` PASS on first run (609 PMIDs over 90 days, 0 never fetched); no backfill needed.
- `fix_pub_dates.py`: 17 of 30 dates corrected (9 moved month bucket).
- `check_classifier_regressions.py` PASS; store 11144 -> 11174 (+30), 0 archived. All scripts exit 0.
  Size check: `pedendolit-data.json` 40.3 MB of the 45 MB limit.
- **0 PRACTICE-ALTERING, 0 HIGH.** 30 total: 5 MODERATE, 25 LOW. By topic: Diabetes 10, Puberty 7,
  Bone/Mineral 4, Hyperinsulinism 2, PCOS 2, Adrenal 1, Obesity/Metabolic 1, Growth 1, Thyroid 1,
  Genetics 1.
- Classifier follow-ups: 43012423 (*Clinical Guidance for Disease-Modifying Immunotherapy in
  Children and Adolescents*, Diabetes Care) is a clinical guidance document typed Other/LOW; likely
  should be Guideline with higher impact. Adult/pregnancy or off-topic records: 42970573 (primary
  aldosteronism sickness absence, MODERATE), 43005031 (fetal reduction outcomes, filed Diabetes,
  MODERATE), 43021933 (KBG syndrome in an adult), 43000825 (cord-blood TSH filed under Diabetes,
  should be Thyroid). 43003909 (hypothalamic astrocytes, basic science) filed under Puberty as
  MODERATE review.

### [2026-11-08] weekly-refresh

Scheduled run, Mac mini. Followed the current runbook path (`weekly_fetch.py`, Entrez-date
window 2026-10-18 -> 2026-11-08, all 19 journals) rather than the older MCP `pdat` steps in the
scheduled-task prompt, since the runbook is authoritative. No 2026-11-01 run exists in git; the
21-day window overlaps the 2026-10-25 run, so that week is covered. **No fetch errors**; 97 PMIDs
across 12 journals. 43 already stored, 2 excluded (1 erratum/retraction, 1 adenomyosis
hard-exclude), **52 new articles added and flagged NEW**.

- `audit_coverage.py` first **FAILED**: 3 PMIDs from the last 90 days never fetched (2 Diabetes
  Care, 1 Thyroid: 42319764, 42378410, 42764528). Fetched into `backfill_raw.json` and merged with
  `--backfill`: 3 added (not flagged NEW), 0 excluded. Re-audit PASS.
- `fix_pub_dates.py`: 30 of 55 dates corrected (all moved month bucket).
- `check_classifier_regressions.py` PASS; store 11089 -> 11144 (+55), 0 archived. All scripts exit 0.
  Size check: `pedendolit-data.json` 40.2 MB of the 45 MB limit.
- **0 PRACTICE-ALTERING.** Weekly 52: 1 HIGH, 12 MODERATE, 39 LOW. By topic: Diabetes 11, Growth 9,
  Puberty 8, Bone/Mineral 5, Thyroid 4, Genetics 3, Hyperinsulinism 3, Obesity/Metabolic 3,
  Pituitary 2, Adrenal 2, PCOS 1, General Endocrinology 1.
  HIGH: 42961956 (GDM diagnostic criteria and outcomes, meta-analysis, JCEM).
- Classifier follow-ups: the lone HIGH (42961956) is maternal GDM, likely adult-only. Other
  adult/pregnancy or off-topic records: 42935518 (hyperparathyroidism in pregnancy), 42969211
  (pregnancy in PGM1-CDG), 42990895 (pregnancy vitamin D metabolites), 42974652 (young and
  middle-aged adults), 42978667 (NIPT discordance), 42959019 (Dubin-Johnson). Topic oddities under
  Puberty: 42964114 (post-weaning probiotic), 42989601 (scoliosis bone accrual), 42993160 (adrenal
  hypoplasia, should be Adrenal); 42974807 (paediatric T2D) under PCOS; 42978565 (acromegaly-type
  case) and 42990775 (pituitary volume) under Growth.

### [2026-10-25] weekly-refresh

Scheduled run, Mac mini. Followed the current runbook path (`weekly_fetch.py`, Entrez-date
window 2026-10-04 -> 2026-10-25, all 19 journals) rather than the older MCP `pdat` steps in the
scheduled-task prompt, since the runbook is authoritative. **No fetch errors**; 127 PMIDs across
14 journals (0 results, normal: Pediatr Diabetes, Endocr Rev, Nat Rev Endocrinol, Lancet Diabetes
Endocrinol, Diabetologia). 80 already stored, 3 excluded (1 erratum/retraction, 1 dialysis
hard-exclude, 1 adenomyosis hard-exclude), **44 new articles added and flagged NEW**.

- `audit_coverage.py` first **FAILED**: 4 PMIDs from the last 90 days never fetched (3 Diabetes,
  1 Diabetes Care). Fetched into `backfill_raw.json` and merged with `--backfill`: 4 added (not
  flagged NEW), 0 excluded. Re-audit PASS.
- `fix_pub_dates.py`: 17 of 48 dates corrected (all moved month bucket).
- `check_classifier_regressions.py` PASS; store 11041 -> 11089 (+48), 0 archived. All scripts exit 0.
  Size check: `pedendolit-data.json` 40.0 MB of the 45 MB limit.
- **0 PRACTICE-ALTERING.** 48 total: 2 HIGH, 13 MODERATE, 33 LOW. Weekly 44 by topic: Diabetes 15,
  Puberty 7, Thyroid 4, Bone/Mineral 3, PCOS 2, DSD 2, General Endocrinology 2, Pituitary 2,
  Growth 2, Genetics 1, Cancer Late Effects 1, Adrenal 1, Obesity/Metabolic 1, Hyperinsulinism 1.
  HIGH: 42610933 (teplizumab response metabolites, Diabetes, backfill), 42900651 (*Type 1 Diabetes
  in the Youngest*, Horm Res Paediatr).
- Classifier follow-ups: 42900651 reads as a review but is typed RCT/HIGH. Adult/reproductive
  records still slipping in via Front Endocrinol: 42908548 (IVF hCG-day progesterone, filed under
  Puberty; IVF hard-exclude did not fire), 42909326 (fertility counselling in women with cancer),
  42899007 (INSL3 in men), 42920910 (PCOS assisted reproduction). Topic oddities: 42920592 (free T3
  in ADHD) under Puberty, 42923075 (case report) typed Review.

### [2026-10-18] weekly-refresh

Scheduled run, Mac mini. Followed the current runbook path (`weekly_fetch.py`, Entrez-date
window 2026-09-27 -> 2026-10-18, all 19 journals) rather than the older MCP `pdat` steps in the
scheduled-task prompt, since the runbook is authoritative. **No fetch errors**; 117 PMIDs across
15 journals (4 journals returned 0, normal). 94 already stored, 4 excluded (2 erratum/retraction,
1 IVF hard-exclude, 1 dialysis hard-exclude), **19 new articles added and flagged NEW**.

- `audit_coverage.py` first **FAILED**: 9 PMIDs from the last 90 days never fetched (8 J Clin
  Endocrinol Metab, 1 Lancet Diabetes Endocrinol). Fetched into `backfill_raw.json` and merged
  with `--backfill`: 7 added (not flagged NEW), 2 excluded (zebrafish, adult-only). Re-audit PASS.
- `fix_pub_dates.py`: 5 of 19 dates corrected (month bucket moved); backfill 7/7 already correct.
- `check_classifier_regressions.py` PASS; store 11015 -> 11041 (+26), 0 archived. All scripts exit 0.
- **0 PRACTICE-ALTERING.** New 19: 8 MODERATE, 11 LOW; Diabetes 8, Growth 4, Puberty 3,
  Bone/Mineral 2, Pituitary 1, Thyroid 1.
- Classifier follow-ups: adult/pregnancy records still slipping in via JCEM and Front Endocrinol
  (42530032 adult T1D pump outcomes, 42530028 women with PCOS, 42888987 second-trimester pregnant
  women, 42128812 recurrent hypoglycemia in T1D adults). Topic oddities: 42867915 (alkaline
  phosphatase) filed under Puberty, 42872568 (iodine contrast thyroid function) under Growth,
  42886620 (Triple A syndrome) under Growth rather than Adrenal.
- Note: the 2026-10-13 refresh commit (32752a3) has no `_log.md` entry.

### [2026-10-11] weekly-refresh

Window 2026-09-27 -> 2026-10-11 (`pdat`), all 19 journals queried, **no errors**. 0 results
(normal): Pediatr Diabetes, J Clin Res Pediatr Endocrinol, Endocr Rev, Nat Rev Endocrinol,
Front Endocrinol (Lausanne). 96 unique PMIDs returned; 58 already in the store, so metadata was
fetched only for the 38 not yet stored. 7 excluded (3 adult-only, 2 dialysis hard-exclude,
2 erratum), **31 new articles added** (store 1633 -> 1664 active, 0 archived). Both build
scripts exited 0; store grew.

- **1 PRACTICE-ALTERING:** *Expert Recommendations on Insulin Injection Technique and Education
  for the Pediatric and Young Adult Population* (Horm Res Paediatr, PMID 42842500).
- 12 MODERATE, 18 LOW. Topic split of the 31: Diabetes 10, Growth 6, Adrenal 4, Thyroid 4,
  Bone/Mineral 2, Pituitary 2, Cancer Late Effects 1, DSD 1, General Endocrinology 1.
- Note: PMID 41816915 (adult T1D digital twin study) and 41997891 (adult T2D) entered via
  Diabetes Technol Ther / Diabetes Care (unfiltered or loosely filtered); check whether the
  adult-only filter should have caught them.

### [2026-10-04] weekly-refresh

Window 2026-09-20 -> 2026-10-04 (`pdat`), all 19 journals queried, **no errors** (searches run
in batches of 4-5; no rate limits hit). 0 results (normal): Pediatr Diabetes, J Clin Res
Pediatr Endocrinol, Endocr Rev, Front Endocrinol (Lausanne), Ann Pediatr Endocrinol Metab.
93 unique PMIDs returned; 57 already in the store, so metadata was fetched only for the 36 not
yet stored (all 36 with abstracts). 5 excluded, **31 new articles added** (store 1602 -> 1633
active, 0 archived).

- **2 PRACTICE-ALTERING:**
  - *Less can be more: the 2026 Endocrine Society Guideline for precision care in central
    precocious puberty* (Lancet Diabetes Endocrinol, PMID 42546728).
  - Moroccan acid sphingomyelinase deficiency case series (JPEM, PMID 42800888). **Rating looks
    inflated**: a single-country case series whose title opens "From guidelines to real-world
    practice" likely tripped the guideline signal. Classifier follow-up.
- **2 HIGH:** premeal insulin timing and myocardial microvascular flow in T1D (Diabetologia,
  PMID 42432283); multimodal metformin/inositol/diet in PCOS (Clin Endocrinol, PMID 42517336,
  title says "women", so adult-only filter may have missed it).
- 8 MODERATE, including GAD-alum delayed stage 3 T1D in HLA-DR3-DQ2 children (Diabetologia,
  PMID 42806034), prophylactic thyroidectomy morbidity in children (Thyroid, PMID 42565336),
  and the DiaBuddy pediatric decision-support pilot (Horm Res Paediatr, PMID 42821504). 19 LOW.
- Topic split of the 31: Diabetes 18, PCOS 3, Thyroid 2, Pituitary 2, Genetics 2, Puberty 1,
  DSD 1, General Endocrinology 1, Growth 1.
- **Exclusions fired (5):** 4 adult-only, 1 erratum/retraction. Excluded PMIDs: 41816915,
  41997891, 42366646, 42611023, 42786775 (the last a repeat from last week's window).

### [2026-09-27] weekly-refresh

Window 2026-09-13 -> 2026-09-27 (`pdat`), all 19 journals queried, **no errors** (3 searches
hit a transient MCP rate limit on the first parallel pass and succeeded on a single retry:
J Clin Res Pediatr Endocrinol, J Pediatr Endocrinol Metab, Thyroid). 64 unique PMIDs returned;
36 already in the store, so metadata was fetched only for the 28 not yet stored (all 28 with
abstracts). 3 excluded, **25 new articles added** (store 1577 -> 1602 active, 0 archived).

- **3 PRACTICE-ALTERING:**
  - *Diagnosis and management of Silver-Russell syndrome: second international consensus
    statement* (Nat Rev Endocrinol, PMID 42778655). **Topic looks misclassified as Diabetes**;
    it belongs under Growth. Classifier follow-up, not a refresh fix.
  - *Clinical practice guidelines for congenital hypothyroidism in Korean children and
    adolescents: 2025* (Ann Pediatr Endocrinol Metab, PMID 42767638).
  - ISPAD/EASD/ADA youth transition consensus report, now a **third co-publication**
    (Horm Res Paediatr, PMID 42784528), after last week's Diabetes Care and Diabetologia
    copies. The dashboard now shows it three times; strengthens the case for a
    same-title co-publication guard.
- **1 HIGH:** new genomic understanding and clinical care of Turner syndrome (Lancet Diabetes
  Endocrinol, PMID 42790437).
- 7 MODERATE, including 3-year real-world bihormonal fully closed-loop outcomes (Diabetes
  Technol Ther, PMID 42786561), whether pediatric DKA needs ICU-level care (APEM, PMID
  42767635), and Allgrove syndrome founder effect in Colombia (JPEM, PMID 42764719). 14 LOW.
- Topic split of the 25: Diabetes 11, Thyroid 4, Growth 4, Pituitary 2, Adrenal 2,
  Obesity/Metabolic 1, Puberty 1.
- **Possible classifier issues to review:** off-label palopegteriparatide for pediatric
  postsurgical hypocalcemia (PMID 42789535) filed under Thyroid rather than
  Calcium/Parathyroid; two case reports (PMIDs 42296202, 42765682) were kept rather than
  excluded.
- **Exclusions fired (3):** 2 adult-only (PMIDs 42740693, 42751863, both repeats from last
  week's window), 1 `hard-exclude:menopausal hormone therapy` on PMID 42786775 (CGM and
  hospitalization in adults with insulin-treated T2D). Exclusion is correct on adult-only
  grounds but the **reason label is again a keyword misfire**, same pattern as last week's
  PMID 42711848.

### [2026-09-20] weekly-refresh

Window 2026-09-06 -> 2026-09-20 (`pdat`), all 19 journals queried, **no errors**. 75 unique
PMIDs returned and all 75 fetched with abstracts; 57 already in the store, 4 excluded,
**14 new articles added** (store 1563 -> 1577 active, 0 archived; `ARCHIVE_AFTER_DAYS = None`
still in effect).

- **2 PRACTICE-ALTERING**, and they are the *same* document published simultaneously in two
  journals: *The Transition of Youth With Diabetes From Pediatric to Adult Diabetes Care
  Services: A Consensus Report of the Joint Working Group of ISPAD, EASD and ADA* -- Diabetes
  Care (PMID 42734244, doi 10.2337/dci26-0097) and Diabetologia (PMID 42734653,
  doi 10.1007/s00125-026-06803-5). Distinct PMIDs and DOIs, so the pipeline correctly treats
  them as two records; the dashboard will show the consensus twice. Worth a look at whether a
  same-title/same-week co-publication guard is wanted, but that is a classifier decision, not
  a refresh fix.
- **3 HIGH:** premature adrenarche to adult metabolic risk and hyperandrogenism, a systematic
  review and meta-analysis (J Clin Endocrinol Metab, PMID 42375004); thyroid autoimmunity and
  dysfunction in juvenile idiopathic arthritis, systematic review and meta-analysis
  (J Clin Endocrinol Metab, PMID 42306887); and maternal/neonatal complications in pregnant
  women with polyendocrine metabolic ovarian syndrome (PMOS, the proposed renaming of PCOS),
  a nested prospective cohort (Diabetes Care, PMID 42747940).
- 4 MODERATE, including MiniMed 780G two-year real-world outcomes in >16,000 users across 18
  Latin American countries (Diabetes Technol Ther, PMID 42762173), CGM hypoglycemia alarms in
  critical care (PMID 42746746), and pubertal delay in paternally derived 15q11.2-q13
  duplication with MKRN3 overexpression (J Clin Endocrinol Metab, PMID 42755695). 5 LOW.
- Topic split of the 14: Diabetes 8, PCOS 2, and 1 each Puberty, Thyroid, Genetics,
  Obesity/Metabolic.
- **Exclusions fired (4):** 2 adult-only (PMID 42740693 glucose excursions across reproductive
  life stages in women; PMID 42751863 weekly basal insulin efsitora alfa titration), 1
  hard-exclude menopausal hormone therapy (PMID 42711848, Eversense 365-day implantable CGM
  real-world data), 1 erratum (PMID 42711421). The 42711848 exclusion reason looks like a
  keyword misfire -- the article is an Eversense implantable-CGM real-world study, not
  menopausal HT -- but it is an adult-population study anyway, so the exclusion outcome is
  right for the wrong reason. Flag for the next classifier QA sweep.
- **Possible misclassification to review:** PMID 42747940 is titled a nested prospective
  cohort study but was typed `RCT`. Cause is traceable: its abstract states the cohort was
  nested inside "an international, multicenter, randomized controlled trial of gestational
  diabetes mellitus treatment", so the study-type rule matched the parent trial rather than
  the study itself. It is also a pregnant-adult population that cleared the peds filter. Not
  corrected here (a refresh run is mechanical); logged for the QA sweep.
- Zero-result journals (normal, not errors): Pediatr Diabetes, Eur J Endocrinol,
  Nat Rev Endocrinol, Lancet Diabetes Endocrinol, Front Endocrinol (Lausanne), Thyroid,
  Diabetes. Seven this week versus three last week.
- Sanity checks before publishing: `build_dataset.py` and `build_dashboard.py` both exited 0;
  `pedendolit-data.json` grew 5,429,693 -> 5,484,134 bytes; `is_new` count (14) matches the
  store delta (14); all 75 requested PMIDs verified present in the fetched metadata (the
  20-PMID silent cap noted on 2026-09-13 did not bite -- batches were 18).

### [2026-09-13] weekly-refresh

Window 2026-08-30 → 2026-09-13 (`pdat`), all 19 journals queried, **no errors**, every
journal returned a normal result. 151 unique PMIDs fetched; 107 already in the store,
7 excluded (6 adult-only, 1 erratum/retraction), **37 new articles added** (store
1526 → 1563 active, 0 archived; `ARCHIVE_AFTER_DAYS = None` still in effect).

- **0 PRACTICE-ALTERING** items this week.
- **2 HIGH-impact:** *Letrozole in Paediatric Females for Peripheral Precocious Puberty: A
  Systematic Review of Efficacy and Safety* (J Clin Endocrinol Metab, PMID 42711790,
  doi 10.1210/clinem/dgag372) and *Interventions to reduce diabetes-related distress among
  adults with type 1 or type 2 diabetes: a systematic review and meta-analysis of randomised
  controlled trials* (Diabetologia, PMID 42726276, doi 10.1007/s00125-026-06789-0).
- 9 MODERATE, including the pediatric AID long-term cost-effectiveness analysis across four
  countries (Diabetes Technol Ther, PMID 42719944), CAH hospitalizations across the lifespan
  (J Clin Endocrinol Metab, PMID 42711746), and diagnostic yield of brain MRI in pediatric
  short stature (Clin Endocrinol (Oxf), PMID 42720523).
- Topic split of the 37: Diabetes 13, Growth 8, Thyroid 3, Adrenal 3, Bone/Mineral 2,
  Pituitary 2, and 1 each DSD, Obesity/Metabolic, Gender Medicine, General Endocrinology,
  Puberty, Hyperinsulinism.
- Zero-result journals (normal, not errors): Pediatr Diabetes, Endocr Rev,
  Front Endocrinol (Lausanne). Same three as the 2026-09-06 run.
- **Tooling note:** the PubMed MCP `get_article_metadata` silently caps at **20 PMIDs per
  call**. A 26-PMID request returned 20 records with `count: 20` and no error, so the 6
  extras were dropped without warning. The runbook's batch size of ~18 stays under the cap
  and is correct; do not raise it. Also note that a batch small enough to fit inline is
  returned in the response instead of being written to `tool-results/`, so coverage must be
  checked against the requested PMID list rather than assumed from the file count.
- Sanity checks before publishing: `build_dataset.py` and `build_dashboard.py` both exited 0;
  `pedendolit-data.json` grew 5,296,469 → 5,429,693 bytes; `is_new` count (37) matches the
  store delta (37).

---

### [2026-09-06] weekly-refresh

Window 2026-08-23 → 2026-09-06 (`pdat`), all 19 journals queried, **no errors** — every
journal returned a normal result. 134 unique PMIDs fetched; 48 already in the store,
6 excluded (5 adult-only, 1 erratum/retraction), **80 new articles added** (store
1446 → 1526 active, 0 archived; `ARCHIVE_DAYS = None` still in effect).

- **1 PRACTICE-ALTERING:** *Long-acting growth hormone: An updated Growth Hormone Research
  Society consensus statement* — Eur J Endocrinol, PMID 42676236, doi 10.1093/ejendo/lvag167.
- 7 HIGH-impact (6 diabetes-technology / exercise RCTs and reviews; 1 peds T2D SGLT2i phase 3:
  luseogliflozin in Japanese children, Horm Res Paediatr, PMID 42700411).
- Topic split of the 80: Diabetes 42, Growth 10, Thyroid 8, General Endo 4, Adrenal 4,
  Bone/Mineral 3, PCOS 2, Puberty 2, and 1 each Obesity/Metabolic, Pituitary, Genetics,
  DSD, Cancer Late Effects.
- Zero-result journals (normal, not errors): Pediatr Diabetes, Endocr Rev,
  Front Endocrinol (Lausanne). Front Endocrinol was re-checked unfiltered — only 2 articles
  in the whole window, neither pediatric, so the 0 is real and not a query fault.
- Note: the 2026-08-23 refresh committed code/data but left no `_log.md` entry.

---

### [2026-08-06] UI redesign direction chosen; design spec written

Christian reviewed the three prototypes and picked **topic catch-up as primary, triage queue
as secondary**. Design worked through and agreed; written up as `REDESIGN_SPEC.md`. Not built.

Composition is **"grid is the door, queue is the room"** — there is one path in, and the
reader always arrives through a topic. Landing is a 16-topic grid (count new since last
visit + a one-line preview of the top article per tile) plus the catch-up sentence
("what's new in X since Y") and a coverage notice that **adapts to what was asked**, so
"since March 2025" says what it cannot see before showing three papers as if they were the
whole story. Clicking a topic opens the queue scoped to it, ranked impact-then-date, with
the **bottom line as the headline** and the title demoted beneath it — inverting today's
card, where the most valuable field is hidden behind a click.

Everything currently live survives: accounts, saved articles, notes, global search, impact
tiers, Analytics. Search / Saved / Analytics become header *destinations* rather than modes.
A search box does not undercut a grid-first landing; a browse-everything view would, so
there isn't one. Item **A** (async data boundary) is built at the same time — invisible, but
it makes the eventual move off the single-file embed plumbing instead of a rewrite.

**Blocking dependency Christian decided on: generate real bottom lines**, rather than
falling back to the title. 182 of 1,347 are extractive. Two conditions recorded: audit the
other 1,165 first, since the 182 were found by pattern-matching and the true number is
probably higher; and Christian spot-checks a sample before it ships, because these become
the most prominent clinical text on the page.

Risk carried into the spec: a topic-first UI **inherits the 11.5% topic error rate**, and
unevenly — `Genetics` 36.8%, `General Endocrinology` 34.5% against 0% for `Growth` and
`Hyperinsulinism`. This design makes misclassification more visible than the current page
does, so classifier QA runs alongside the rebuild rather than after it.

Also regenerated the three prototypes against current data — they had been built before the
Bone/Mineral merge and the pub_date repair, so they were showing retired topic names and
pre-repair dates. The brief now leads with genuinely recent work (the Endocrine Society CPP
guideline, a navepegritide/lonapegsomatropin trial) instead of a 2017 vitamin D guideline,
which is the date repair doing its job.

---

### [2026-08-06] the review panel was built, measured, and failed its gate

Ran the validation from `REVIEW_PANEL_SPEC.md`: 15 Sonnet agents (3 lenses × 5 batches),
1,254 verdicts, replayed over round 2's 418 articles where Christian's decisions are ground
truth. **It failed. Auto-apply is not enabled and should not be.** Full numbers in the
spec's RESULTS section.

| Metric | Gate | Measured |
|---|---|---|
| Escalation volume | lower is better | 27 of 418 (6.5%) |
| Auto-apply precision | ≥ 98% | **94.1%** |
| Silent failures on his 8 overrides | 0 | **3** |

**Why, and it is the whole finding: the lenses are not independent.** They agree with each
other 95–96% of the time while each is only ~91% accurate against Christian. They are far
more similar to one another than they are correct, so their agreement carries almost no
information — they converge confidently on the same mistakes. Different framings of the
same model do not make independent judges. No escalation rule rescued it: the strictest
tested (escalate anything not unanimously high-confidence) still leaked one silent failure
*and* sent 174 cards, more than the 131 that actually mattered in round 2.

Two confounds recorded for anyone retrying: **blinding made it worse, not more
independent** (the round-2 judge saw the existing label and scored 98.1% on an easier,
anchored task), and **a prompt bias explains most of the error** — 14 of 23 auto-apply
errors are cases where Christian chose `General Endocrinology` and the panel committed to
something specific, after the taxonomy text warned them off the catch-all.

What survives: the panel is a good **sorter**, not a decider — a 6.5% split rate is a
high-value queue and three opinions on a card beat one. And the persistent-split signal
works: the boundaries that split are exactly the contested ones (`General Endocrinology vs
PCOS`, `DSD vs Puberty`, `Adrenal vs Growth`), which is the same diagnostic that pointed at
the Bone/Mineral merge. Harness kept at `scratchpad/panel/score_panel.py`; the ground truth
does not expire.

Cost: ~2.1M subagent tokens for a definitive negative result — cheap against shipping a
system that silently mislabels 6% of the corpus while appearing to work.

**Also today: `fix_pub_dates.py` written, dry-run only, NOT applied** (awaiting Christian's
call). Root cause of the date bug is upstream: the raw feed supplies one merged
`publication_date` dict, so when the journal issue has only year+month the day is taken
from the e-publication date and glued on. The fix prefers `ArticleDate` (when a reader
could first see the paper — the right semantics for a keep-up brief), falls back to the
issue date, and **never invents a day**: partial dates pin to the start of the period and
record `pub_date_precision` of `month` or `year` so the UI can render "March 2018" rather
than a false "1 March 2018". Dry run over 1,406: **496 dates change, 469 move month
bucket**, and they move earlier (72 of 80 sampled, mostly by two years). Resulting
precision: 1,335 day / 61 month / 10 year. Re-runnable with `--only-missing` for the ~35
new articles each week, which is what stops the bug returning through the raw feed.

### [2026-08-06] Bone/Mineral merge; review-panel spec written

**Bone/Calcium + Calcium/Parathyroid merged into `Bone/Mineral`** with four subdomains.
Rationale, evidence and rejected alternatives in `DECISIONS.md`; the 2026-05-29 split entry is
now marked Superseded. Taxonomy is **16 topics**.

Subtopics: **Skeletal Fragility 18 · Phosphate/FGF23 16 · PTH/Calcium 14 · Vitamin D/Rickets
6** (54 articles). `Bone/Mineral` is the second topic after Diabetes to use `subtopic`, and the
dashboard already renders that field generically, so no dashboard change was needed. Subtopic
is scored, not first-match — a term in the title counts 2, anywhere counts 1 — because XLH
mentions fractures and hypoparathyroidism is treated with calcitriol, so a waterfall would
misfile both.

Touched: `classifier.py` (branches 5a/5b → one pre-check, 22a/22b → one branch, new
`bone_mineral_subtopic()`, merged tag maps), `build_dataset.py` (`apply_topic_overrides` now
recomputes subtopic instead of blanking it — otherwise every overridden Bone/Mineral article
would lose its subdomain), `suspicion_score.py` and `build_classifier_qa_review.py` (topic
lists, MeSH map), the ledger (110 topic fields migrated old → new), and the taxonomy statements
in `CLAUDE.md`, `MEMORY.md`, `CLASSIFIER_QA_RUNBOOK.md`, `WEEKLY_REFRESH_RUNBOOK.md`.

**`check_classifier_regressions.py` gained a `TOPIC_RENAMES` map.** Without it the merge read
as 50 unexplained regressions, and worse, six articles with *still-pending* fixes inside the
merged topic looked like fresh breakage. A rename is not a reclassification; renames are now
reported informationally. Add a row there in the same commit as any future topic rename.

Final state: 50 renamed, 36 changed as predicted, **1 unexplained** (41513899, unchanged from
before the merge).

**Review-panel design spec written** (`REVIEW_PANEL_SPEC.md`, approved, not built). Three
agents but **not** a 2/3 majority — majority voting discards the split, and the split is the
signal worth having. Measured from round 2: Christian's concordance with the single judge was
**98.1%**, and he overrode **0 of 287** `correct` calls versus **6 of 37** `defensible` ones.
So the panel's job is detecting disagreement, not resolving it: three different clinical lenses
(primary clinical question / indexer / reader), unanimity auto-applies, any split escalates.
Spec includes a hard validation gate — replay over round 2's 418 labelled articles and require
100% recall on his 8 overrides before auto-apply is enabled — plus override retirement and a 5%
cap, since auto-applied decisions are data patches that mask classifier bugs if left to
accumulate.

### [2026-08-06] round 2 reviewed and applied; classifier patched; a 4th collision found

Christian reviewed all 418 cards, agreeing with the judge on 410 and overriding 8. Applied,
patched, rebuilt, regression-checked. **Not committed** — one item still needs his call, and
committing would destroy the `git HEAD` baseline the check compares against.

**Review outcome:** 292 correct, 126 topic changes. Worth noting for future rounds: **32 of
the 126 came from cards the judge marked `defensible`, not `wrong`** — the dropdown is pre-set
to the judge's alternative, so leaving a defensible card untouched *accepts* the change. He
reverted 6 explicitly, so he did work the group, but the affordance is a trap.

**Comment box added** (his request, same session). `build_classifier_qa_review.py` now renders
a per-card note field; `apply_classifier_qa.py` stores it on the ledger entry (merge-only, so
clearing the box never erases an earlier round's reasoning) and prints a "Reviewer notes"
section in `classifier_qa_report.md`. Tested end to end; the test note was removed from the
ledger afterwards. This exists precisely for the `defensible` case above, where a dropdown
cannot distinguish "arguable, leave it" from "yes, move it."

**Patch applied and verified.** Re-measured against Christian's actual decisions before
applying: 17 fixed, **0 regressions** — unchanged from the judge-scored run. Net effect vs. the
published site: **40 topic changes, 1406 articles in and 1406 out, none lost.**

**A fourth substring collision, found mid-flight.** The regression check's unexplained list
included a carotid-atherosclerosis study that had become Growth. Cause: bare `"ghd"` matches
inside **`tyGHDl`** (the triglyceride-glucose–HDL index). Same class as `tandem`. The fix is
*not* a plain word boundary — `ighd`/`iighd` (isolated GH deficiency) are legitimate and would
stop matching — so `ghd` is bounded on the right only: `ghd(?![a-z])`. Verified both ways.
An audit of every other bare abbreviation also caught `"pth "` matching inside `in-dePTH `
(latent — earlier branches happened to claim those two articles first); now word-bounded.

**A branch-13 guard was measured and rejected.** Extending the title-or-≥2× guard to
`growth hormone`/`igf-1` moved 7 more articles for 1 fix and 1 regression, and pushed a
stress-and-bone-health paper to Adrenal. Not applied.

**Open:** PMID 41513899 ("Endocrine regulation of the hepatic fasting response") is classified
Growth on a single abstract mention of "growth hormone". It is a hepatic fuel-metabolism
review; Growth is wrong. Deliberately **not blessed** — blessing would record it as correct and
stop the sampler re-examining it. The general fix is the rejected branch-13 guard above, so it
needs a human call: accept as a residual with a stated target, or leave failing. 19 other
unexplained movers were blessed individually with reasons; 3 partials were recorded as accepted
residuals so they land on Christian's chosen topics via `apply_topic_overrides()`.

### [2026-08-06] root-caused the Diabetes over-firing; found two more classifier bugs

Follow-on to the round 2 sweep below. Traced all 94 `wrong` verdicts back through
`classify_topic(trace=True)` to the branch and literal that produced each one. Result is a
measured patch, **`proposed_classifier_fix.patch`, written up in `CLASSIFIER_FIX_PROPOSAL.md`
and deliberately not applied** — `classifier.py` is untouched, per the standing "reviewed,
never auto-merged" decision and the runbook's order (review → apply → root-cause → rebuild).

Three distinct bugs, one patch:

1. **`tandem` matched tandem mass spectrometry.** Branch 9 matched the bare substring, meaning
   the Tandem Control-IQ pump. **10 articles were labeled Diabetes purely because their methods
   said "liquid chromatography–tandem mass spectrometry"** — newborn screening for 21OHD,
   maternal vitamin D profiling, thyroid hormones in autism. Checked `libre` and `aid system`
   for the same collision; both clean.
2. **No subject guard on generic terms** — round 1's bug class, unfixed in general form, and
   what 7 of 9 judges flagged. Branch 10 fired on `insulin` / `type 1` / `type 2` /
   `hypoglycemia` anywhere in the text; 26 of the 31 wrong-Diabetes articles were triggered by
   abstract-only mentions, 11 by `insulin` alone. Fixed by splitting each branch's keywords
   into strong (fire on one mention) and weak (need the title-or-≥2× guard branches 5c/6
   already use). Applied to branch 10 and branch 22a (Calcium/Parathyroid, same over-firing on
   `vitamin d` / `hypocalcemia`).
3. **The classifier only reads American spellings.** Every keyword is spelled American, so
   `hypercholesterolaemia` never matches `hypercholesterolemia`. Found because the ORION-16
   inclisiran trial in *familial hypercholesterolaemia* missed the Lipids pre-check entirely
   and fell 23 branches to Genetics on the word "genetic". **113 store articles carry a term
   the classifier cannot see** (57 `paediatric`, 29 `glycaemic`, 18 `hypoglycaemia`, 12
   `tumour`). Mostly latent today, but the monitored list includes *Lancet*, *Lancet Diabetes
   & Endocrinology* and *Archives of Disease in Childhood*, so the 2015 backfill would make it
   bite hard. Fixed with a 28-entry British→American fold before matching — a fixed list, not
   a morphological rule, since `our → or` would maul "four" and "flour".

Measured against all 1,406 articles and scored against the judges: **40 articles move, 17 land
exactly where the judge said, 0 regressions, 0 landing in the catch-all.** Resolves 18% of the
94 wrong verdicts. Fixing bug 3 alone caused one regression (a bisphosphonate guideline sliding
Bone/Calcium → Calcium/Parathyroid on a newly-visible "hypocalcaemia"); adding the 22a guard
removed it and fixed three more. Harness kept at `scratchpad/fixcand/measure.py` so the numbers
can be re-derived if the review changes verdicts.

### [2026-08-06] classifier QA round 2, suspicion scoring, a date audit, and redesign prep

Overnight unattended session. Christian asked for work that wouldn't need his input for a
while; everything below stops at the point where a human decision is required. **Nothing was
committed** (`check_classifier_regressions.py` needs `git HEAD` as its baseline) and nothing
was published.

**Classifier QA round 2 — 418 articles judged, awaiting review.** Sampled with `--seed 2026`,
stratified across all 17 topics, plus 150 forced PMIDs: the whole `General Endocrinology`
catch-all (84, exhaustive), 33 DSD enzyme/keyword candidates found by grep, 33 F2
suspicion-scored Diabetes articles, and the known GnRH item. Nine Sonnet judges ran in
parallel; verdicts were merged and validated **globally** rather than per-batch (a dead agent
would otherwise have produced a review page silently covering fewer articles than it claimed).
All assertions passed: 418 sampled, 418 judged, no drift, no dupes.

Verdicts: **287 correct, 37 defensible, 94 wrong.** The 22.5% raw rate is not the store's error
rate — the sample was deliberately enriched, and the stratified draw over-weights small topics
(Diabetes is 51% of the store but ~7% of the random slice). Corrected by computing a per-topic
rate and weighting by each topic's share of the 1,406 — using a **census** for the ten topics
sampled exhaustively and the random slice for the seven that were subsampled:

**Topic-weighted store estimate: 11.5% wrong, ≈161 of 1,406 articles.** Full store coverage.

Worst topics: `Genetics` 36.8%, `General Endocrinology` 34.5% (census, so this is exact),
`Calcium/Parathyroid` 25.0%, `Gender Medicine` 22.2%. Clean: `Growth`, `Hyperinsulinism`,
`Lipids` at 0%. Diabetes, at half the store, sits at 11.1% — but on n=18, so it's the loosest
number in the table and the one most worth tightening next round.

Seeding-strategy precision, each against the right baseline:

| Strategy | n | wrong | baseline | lift |
|---|---|---|---|---|
| F2 suspicion score (Diabetes) | 33 | **81.8%** | 11.1% random Diabetes (n=18) | **7.4×** |
| DSD keyword grep (non-DSD targets only) | 18 | **44.4%** | 11.5% store | 3.9× |
| General Endocrinology (census, not a strategy) | 84 | 34.5% | — | — |

The DSD grep returned 33 hits, but 15 were already correctly labeled DSD and were never
targets; it left 14 of those 15 alone, so 44.4% over the 18 real targets is its hit rate.

Dominant flows: `Diabetes → Obesity/Metabolic` (9), `General Endocrinology → Diabetes` (7),
`General Endocrinology → Obesity/Metabolic` (7), `General Endocrinology → Pituitary` (5).
Seven of nine judges independently flagged the same pattern: the Diabetes branch fires on
incidental insulin/hyperglycemia mentions. That is round 1's bug class, unfixed in general
form. The known GnRH consensus (31319416) was confirmed `wrong → Puberty`.
`classifier_qa_review.html` is built and ready; round 1's artifacts preserved as `*.round1.*`.

**F2 suspicion scoring built and measured** (`suspicion_score.py`, read-only). Scores every
article on signals `classify_topic(trace=True)` already exposes plus NLM MeSH disagreement.
Round 2 doubled as its first evaluation because the sample kept seeded and random portions
separable: **81.8% precision against the 11.1% random-Diabetes baseline, a 7.4× lift.** The
baseline rests on only 18 randomly-sampled Diabetes articles, so treat the multiplier as
approximate; the direction is not in doubt. It also behaves correctly on history — round 1's
seven code-fixed PMIDs now score low (~rank 600/1406) while the two that could only be patched
per-PMID still rank 65 and 113.

**`pub_date` is wrong for 24.5% of the store** (`audit_pub_dates.py`, new; full list in
`pub_date_audit.md`). Found while building the redesign mockups, verified against PubMed for
all 1,406 articles. 165 dates are **fabricated** — the journal issue supplies year-month only,
so the day is taken from `ArticleDate` and glued on, producing a date in neither source
(`2026-01-31` where PubMed has article date `2025-07-31`, issue `2026-01`). 110 aren't
sortable (`2018-Oct`, bare `2018`). 69 are issue-dated, showing 2024 papers as 2026. This
field is what catch-up mode (item C) filters on, so it plausibly outranks B in the roadmap.
For whoever fixes it: `ArticleDate` is missing for **289 of 1,406 (20.6%)**, and
`JournalIssue/PubDate` is present for all 1,406 but is **not a full date in 52.6%** of them.
So the fix needs a stated fallback order and a rule for partial dates, not just a choice
between two fields.

**Redesign prep** (`REDESIGN_BRIEF.md` + three prototypes in `mockups/`). Per the agreed
process, B starts with brainstorming, so these are inputs to react to, not a design: The
Brief (editorial issue), Triage queue (inbox), Topic catch-up (topic grid + coverage floor).
Building them surfaced two more constraints beyond the date bug: **June–July 2026 held 1
Practice-Altering and 11 High articles total**, so a weekly editorial brief has no weekly lead
story to run; and **14% of `clinical_bottom_line` values are extractive**, the abstract's
opening words rather than a takeaway, which matters because all three directions promote that
field to the headline slot.

### [2026-08-05] regression check, and NCBI is reachable after all

Started a website-redesign conversation; it turned up two things worth more than the
redesign, so those landed first.

**`CLAUDE.md` was wrong about NCBI.** It said E-utilities was "not reachable directly from
the shell," which is the entire reason every fetch is an agent-mediated MCP step. Tested it:
`esearch` and `efetch` both answer from the sandbox over plain HTTPS, HTTP 200 in ~0.2s,
full metadata including abstracts, pub_types and MeSH. Since `efetch` takes 200 PMIDs per
request, a job the MCP path makes prohibitive — a full 2015-onward backfill, ~20k articles —
is about 100 requests, i.e. minutes as a plain script rather than many agent sessions. The
claim is corrected in `CLAUDE.md`; nothing has been migrated yet.

**Built `check_classifier_regressions.py`** — the deterministic, zero-LLM layer of
classifier QA, and the thing that would have caught today's earlier near-miss
automatically (a thalassemia guard that looked right but quietly moved an
already-correct Puberty article). It diffs topics between the last published store
(`git HEAD`) and the working tree; a change is legitimate only if the ledger holds a
`target_topic` matching the new topic. Exits 1 on unexplained topic changes and on any
article that *disappeared* (a classifier edit can make exclusion rules newly fire and
silently drop content). `study_type`/`impact` drift is reported but never fails, since
no ledger records intent for those and failing would cry wolf on every real improvement.
`--bless PMID "reason"` records a correct-but-unpredicted change into the same ledger,
because hand-editing JSON was exactly the friction that would make a future session
ignore a red exit code.

Verified against real scenarios rather than only the happy path: passes on the current
state, correctly recognises all 9 of today's topic moves as predicted when run against
the pre-fix commit, and — with a deliberately mutated store — fails on an unexplained
topic change, fails on a removed article, treats a `study_type` flip as informational,
and passes the topic case after `--bless`. Store and ledger restored afterward; the
test used a throwaway ledger copy so the real one was never touched.

**Also fixed the Analytics impact chart.** It was sorted by count, rendering an ordinal
scale as LOW → MODERATE → PRACTICE-ALTERING → HIGH, which reads as a ranking and isn't
one. `distBar` gained a `keepOrder` flag; impact now renders PRACTICE-ALTERING → HIGH →
MODERATE → LOW, and topic/journal still count-sort (correct, they're nominal). Confirmed
in a browser, not just in the source.

Agreed roadmap for the redesign, decomposed because it was six things pretending to be
one: (A) async data-loading boundary, (B) UI redesign, (C) catch-up mode "what's new in
topic X since date Y", (D) backfill to 2015, (E) unattended scheduling, (F) automated
classification QA. Decided to plan for an eventual 20,000 articles now — the binding
constraint is not storage (~65MB, trivial) but the single-file embed model, which would
make `index.html` ~62MB and breaks GitHub Pages' 100MB file cap near 30k articles. Git
history is a second real constraint and already visible: `.git` is 53MB after 8 commits
because the store is rewritten wholesale each week. Likely answer is a recent window
embedded plus deep archive queried from Supabase, which also maps onto C exactly. This
entry's work is F's layer 1; B and C are next, then D.

`gh auth refresh -s workflow` completed (needs `--hostname github.com` and a real TTY,
not the `!` prefix), so the scope is now in place for E later.

### [2026-08-05] classifier QA sweep — built the pipeline, closed round 1

Christian noticed filtering the live dashboard to Guidelines + Diabetes surfaced guidelines
that weren't actually about diabetes. `classify_topic()` has no rejection path (always
returns some topic, ends in an unconditional `General Endocrinology` fallback), so this is a
structural, ongoing risk, not a one-off bug — built a repeatable QA tool rather than a
one-shot patch, mirroring the guideline sweep's shape but for topic *correctness* instead of
coverage.

- **New pipeline**: `classifier_qa_sample.py` (stratified sampler, re-eligibility ledger
  instead of a flat skip-list — a PMID becomes eligible again once its store topic actually
  changes) → a Sonnet judge subagent (tri-state correct/defensible/wrong, not boolean, so a
  genuine taxonomy-boundary call isn't forced into "error") → `build_classifier_qa_review.py`
  (topic dropdown per card, not a checkbox) → `apply_classifier_qa.py` (ledger + a
  root-cause report grouped by current→target topic with a title/abstract trigger-location
  signal, via a new `classify_topic(art, trace=True)` — traced against the real waterfall,
  not a parallel reimplementation). Full procedure: `CLASSIFIER_QA_RUNBOOK.md`.
- **Round 1**: sampled all 64 articles tagged Diabetes + Guideline/Consensus. The judge
  flagged 6 wrong — the 5 suspected (Turner syndrome, Vitamin D, thalassemia, 2×
  Hyperinsulinism) plus a 6th it found independently (an EASL-EASD-EASO MASLD guideline).
  Root-caused into two `classifier.py` fixes:
  - **Hyperinsulinism substring/ordering bug**: bare `"insulin"` is a literal substring of
    `"hyperinsulinism"`, and a hyperinsulinism guideline's abstract almost always also says
    `"hypoglycemia"` — both are Diabetes-General (branch 10) triggers that fired before the
    Hyperinsulinism catch (branch 11) ever got a chance, because the earlier Hyperinsulinism
    pre-check (branch 8) only recognized phrase forms like "congenital hyperinsulinism," not
    the bare word. Fixed by adding bare `"hyperinsulinism"` to branch 8.
  - **Incidental multi-system mention**: Turner syndrome, thalassemia (and, transitively,
    Prader-Willi) guidelines discuss diabetes/glucose screening as one comorbidity among
    several; branch 10 had no "is this the subject" guard. Added a new pre-check (8b) before
    Diabetes for `"turner syndrome"`/`"prader-willi"` (→ Growth, the taxonomy's existing
    convention) and for `"thalassemia"` gated on an explicit broad-scope phrase (→ General
    Endocrinology) — the broad-scope gate was added after a bare `"thalassemia"` check
    over-fired on a single-organ ovarian-insufficiency article that was already correctly
    `Puberty`.
  - **2 residuals explicitly NOT fixed**: the Vitamin D and MASLD guidelines. Tested both a
    bare-keyword pre-check and a title-only guard for each — every version misrouted more
    genuinely-diabetes articles than it fixed (e.g. "High-dose vitamin D therapy and ...
    remission of type 1 diabetes"; "MASLD as Complication of Diabetes," which arguably
    belongs in Diabetes by its own framing). Recorded as accepted residuals
    (`residual_accepted: true` in `classifier_qa_decisions.json`, which the sampler now
    respects instead of force-including them every round).
  - **Verified via a full-store topic-diff** (snapshot before/after `--rebuild`): 7 total
    moves, all reviewed and confirmed correct — the 4 target fixes plus 2 beneficial side
    effects the sample never targeted (a Prader-Willi/diazoxide-choline article previously
    miscaught as Hyperinsulinism; a Turner-population glycemia study moved to Growth,
    consistent with the taxonomy convention) and one further genuinely multi-system
    thalassemia screening-framework article. `merge_raw_sources.py` also picked up its usual
    unrelated housekeeping (comprehensive_raw.json refresh); total store count unchanged at
    1406.
- **Not yet done**: the Gender Medicine/GnRH-analog item (PMID 31319416) and the DSD
  17β-HSD3 keyword gap weren't part of this sample — left for a round 2, per
  `CLASSIFIER_QA_RUNBOOK.md`.

**Follow-up after advisor review, same session**: caught a real bug before anything got
committed — `apply_classifier_qa.py` was writing a fresh dict per PMID instead of merging,
which would have silently dropped `residual_accepted`/`residual_reason` the next time either
residual got re-decided, putting it back into force-included `pending_fix` forever. Fixed to
merge; verified with a simulated round-2 re-decision that the flag survives. Also added the
missing documented path to actually set a residual (`apply_classifier_qa.py
--accept-residual PMID "reason"` — previously only settable by hand-editing the ledger, with
no CLI and no runbook mention of the field names) and fixed 3 hand-added regression-check
ledger entries that had put their reasoning in the `title` field (which the pending-list
printer reads as the article's actual title) rather than a dedicated field. Rebuilt the whole
ledger cleanly through the real tool afterward rather than patching the ad-hoc edits further.

Also asked Christian directly rather than deciding unilaterally: the Vitamin D and MASLD
guidelines were originally left as accepted residuals (rule-based fix rejected for collateral
damage) still showing under the Diabetes filter — his actual complaint, not fully resolved.
He chose a third option, a per-PMID topic override: `apply_classifier_qa.py
--accept-residual` now doubles as the trigger for a new `apply_topic_overrides()` in
`build_dataset.py`, which corrects just that one article (recomputing tags/subtype/rationale
via the real classifier functions) on every build. Verified in `index.html` — the actual
published artifact, not just the datastore, per the advisor's flag that the datastore check
alone wasn't sufficient. Final state: **9 total topic changes vs. the pre-session git
baseline** (7 from the classifier.py fix, 2 from the override), zero collateral, abstract/DOI
counts unchanged (1406 articles, 1347 abstracts).
- Not yet committed/pushed — pending Christian's review of the diff.

### [2026-08-04] wide all-journals pre-2024 sweep (2018–2023)

Ran the remaining priced-out option: the wide publication-type search, 2018–2023, across all
journals (139 hits; 29 already handled by earlier rounds; 109 fetched, 5 classifier-excluded,
104 for review — the largest single batch of the project).

- **Split across two parallel Sonnet subagents** (52 candidates each) to keep each context
  manageable; verdicts merged and validated (104/104, no gaps) before building the page.
- **41 accept / 21 borderline / 42 reject** — close to the ~35% precision estimate. Notable
  accepts: the 2023 international PCOS evidence-based guideline, AAP's 2023 pediatric obesity
  CPG, ETA congenital hypothyroidism and pediatric Graves' guidelines, a 5-part Mexican
  precocious-puberty guideline series, ADA Standards of Care ch.13, BSPED pediatric DKA, a
  French pediatric bone fragility guideline, USPSTF youth prediabetes/T2D screening, an
  international SGA consensus, and India's transgender youth care statement.
- **Christian approved 45**, including 7 deliberate overrides of `borderline` verdicts he
  judged in-scope (global vitamin D dosing, PWS management in adults/transition, pediatric
  parenteral-nutrition calcium/phosphorus, APA's pediatric-obesity behavioral-treatment
  guideline, post-HCT bone health, hospital CGM/automated-insulin-dosing consensus, Klinefelter
  syndrome). He declined 3 of the agent's `accept` calls: a duplicate ACOG summary (having
  already kept the full opinion), the Korean dyslipidemia guideline (consistent with his
  earlier call on a companion PMID), and one Russian congenital hypothyroidism guideline.
- Store 1361 → **1406**; guidelines 104 → **149**. Guideline-decision ledger now holds
  **184 rulings** (100 approved / 84 rejected) across five sweep rounds.
- **This closes every guideline-hunting angle identified this session**: journal-scoped
  weekly refresh, the 2024–25 backfill, the 2024–2026 wide sweep (both halves), the pre-2024
  dedicated-journal backfill, and the pre-2024 wide sweep. Ongoing coverage is now just the
  monthly sweep keeping pace with new publications.

### [2026-08-04] pre-2024 guideline backfill (ISPAD 2018 series)

Ran the high-precision option priced earlier: publication-type-scoped search restricted to
the 5 journals already dedicated to peds-endo (Horm Res Paediatr, Pediatr Diabetes,
J Clin Res Pediatr Endocrinol, Ann Pediatr Endocrinol Metab, J Pediatr Endocrinol Metab),
2018–2023. 32 hits; 1 already in the store; 31 reviewed.

- **Agent review: 31/31 accept, 0 borderline, 0 reject** — confirms the precision hypothesis
  (journal-dedicated scope ≈100% vs. the wide sweep's ~35%). 22 of the 31 are chapters of the
  **ISPAD 2018 Clinical Practice Consensus Guidelines** diabetes series; the rest: the ISPAD
  DKA COVID-era addendum, an EASD/ISPAD CGM-and-exercise statement, the 2018 international
  GnRH-analog consensus, three growth-diagnostic consensus papers, and a 2017 Korean pediatric
  dyslipidemia guideline.
- **Christian approved 30 of 31**, declining only the Korean dyslipidemia guideline as the
  most peripheral item — country-specific and the oldest (2017) in the batch.
- Store 1331 → **1361**; guidelines 74 → **104**. Guideline coverage now spans **2018 onward**
  in the monitored journals, on top of the 2024–2026 cross-journal sweep coverage.
- **Found:** the classifier's Gender Medicine pre-check mis-caught the GnRH-analog consensus
  (PMID 31319416, about precocious puberty) and filed it as Gender Medicine instead of
  Puberty — likely triggered by "GnRH analog" phrasing shared with gender-affirming-care
  literature. Article inclusion/content is correct; only the topic label is off. Logged as a
  known limitation rather than fixed immediately (single occurrence, not blocking).
- Not yet run: the wide all-journals sweep for 2018–2023 (139 hits, ~35% precision, ~45–50
  likely keepers) — priced but deferred pending interest.

### [2026-08-04] finished the wide sweep + priced the pre-2024 backfill

- **Found and closed a coverage hole of my own making.** The wide 2024–2026 all-journals
  guideline search had returned 63 hits, but the audit only pulled metadata for about half
  before moving on — 30 PMIDs had never been examined, stored, or ruled on. Fetched and
  reviewed the remainder (29; PMID 40029956 no longer resolves on PubMed).
- **Agent review: 12 accept / 6 borderline / 11 reject** — a richer batch than the first,
  because the original half had been picked arbitrarily rather than by relevance. Christian
  approved 14 (all 12 accepts plus the SIAMS/SIEDP andrology guideline and ESHRE testicular
  tissue cryopreservation), with **no overrides in either direction** — full agreement with
  the agent's accepts and rejects.
- Notable additions: congenital hypopituitarism, the French SFEDP consensus on endocrine
  management of transgender adolescents, CMAJ pediatric obesity CPG, Polish pediatric thyroid
  carcinoma, French preclinical stage 1–2 T1D screening, German pediatric diabetes, China 2025
  pediatric T2D, two Argentine guidelines, and an endocrine-screening framework for pediatric
  thalassemia — correctly accepted from a *hematology* journal because endocrine surveillance
  is the subject, in contrast to the hemophilia guideline the agent rejected earlier.
- Store 1317 → **1331**; guidelines 60 → **74**; Gender Medicine now 7 articles.
  49 decisions on record (25 approved / 24 rejected).
- **Priced a pre-2024 guideline backfill** (2018–2023, publication-type scoped): 32 hits in
  the 5 dedicated peds-endo journals (where the ISPAD 2018 and 2022 consensus series live),
  91 across all 19 monitored journals (the extra ~59 skew adult — that search has no peds
  filter), 139 for the wide all-journals query at ~35% precision. Recommended starting with
  the 32. Not yet run.

### [2026-08-04] agent-reviewed approvals (late evening, follow-on)

Christian asked for the sweep candidates to be triaged automatically for peds-endo relevance
and presented as a page with checkboxes he could submit.

- **Why an agent and not rules** (confirmed by reading `classifier.py`): `classify_topic` ends
  at line 348 with an unconditional `return "General Endocrinology", None`, so an off-topic
  guideline is never rejected — only mislabelled, which is exactly why hemophilia read
  "Obesity/Metabolic" and atopic dermatitis read "Calcium/Parathyroid". Pediatric scoping
  lives only in the PubMed query (`peds_terms` in `journals.json`), which a wide sweep
  bypasses. `is_excluded_v2` is a ~35-phrase blacklist, not a specialty filter. And MeSH —
  curated, reliable — is fetched and stored but **completely unused** in classification.
- **Built:** `guideline_sweep.py` gains decision-memory skipping; new `build_review_page.py`
  (self-contained checkbox page, agent reasoning per card, MeSH evidence line, three tiers,
  Submit → Blob download) and `apply_approvals.py` (records every decision, emits the approved
  raw file, prints the merge commands rather than running them).
- **First real run:** a Sonnet subagent judged all 20 candidates — 8 accept, 3 borderline,
  9 reject — and placed every obvious reject correctly (hemophilia A, atopic dermatitis,
  endometriosis, Axenfeld-Rieger, glomerulonephritis, home respiratory support, digital media,
  pediatric sports statement, all-ages I-131 parameter). Borderlines were the genuinely
  arguable ones: female athlete triad, EAU/ESPU urology transition (has a DSD chapter),
  Italian cardiovascular prevention.
- **Verified in Chrome**: pre-ticking, section-scoped select all/none, override on a collapsed
  reject, counter sync, and the real download landing in `~/Downloads/approved_pmids.json`
  with 8 approved / 12 rejected. Round-tripped through `apply_approvals.py` (idempotent on
  re-run), merged the 8, and confirmed a re-run of the sweep now reports 20 previously-decided
  and an empty queue.
- Store 1306 → **1314**; guidelines 49 → **57**. The 8 additions are the first articles ever
  admitted from unmonitored journals, each by explicit approval.
- **Christian then reviewed the page himself and approved 11 of 20** — the 8 recommended plus
  both DSD-adjacent borderlines (EAU/ESPU urology transition, Female Athlete Triad) and one
  override of an agent reject (the ACR I-131 thyroid practice parameter, which the agent had
  called all-ages radiology; the physician judged it relevant). Final: store **1317**,
  guidelines **60**. This is the override path working as designed — the agent triages, the
  clinician decides, and both borderline calls went the way the agent flagged as arguable.
- Two rough edges hit while applying his file, both fixed: `guideline_sweep.py` crashed on
  `--decisions /dev/null` (now tolerates an unreadable/empty decisions file, which is also the
  documented way to rebuild the full candidate list); and because a prior sweep run had left
  `guideline_candidates.json` empty, `apply_approvals.py` initially found no raw records —
  its "pmid not in candidates" warning caught it rather than silently writing nothing useful.

### [2026-08-04] guideline-coverage-audit (late evening)

Christian asked why the ISPAD guidelines were missing, whether ADA guidelines were present,
and how to guarantee no important peds-endo guideline is missed. The audit found **three
independent causes**, not one.

- **Cause 1 — date window (ISPAD).** The ISPAD Clinical Practice Consensus Guidelines 2024
  are published in *Horm Res Paediatr*, which **was already monitored**, in Dec 2024 – Jan
  2025. The store's coverage began ~Jan 2026 (pub years: 2024×21, 2025×91, 2026×1160) and
  held **zero** Horm Res Paediatr 2024–25 articles against 208 on PubMed. Nothing was wrong
  with the filter or classifier — those articles were never fetched.
- **Cause 2 — classifier title patterns (ADA).** The ADA Standards of Care peds chapter
  (PMID 41358890) *was* in the store but typed `Review`/`HIGH`. PubMed tags it only
  `Journal Article, Review`, and the title regex had no "standards of care" pattern. Also
  missing: "consensus report", and ISPAD's "Clinical Practice **Consensus** Guidelines 2024"
  (the intervening word breaks `\bclinical practice guidelines?\b`; the year breaks the
  preposition pattern). Fixed and verified 9 positives / 6 negatives; the rebuild changed
  **exactly one** article, the intended one.
- **Cause 3 — journal-scoped architecture.** Cross-checking confirmed the pipeline works:
  every guideline in a monitored journal within the window was captured (4/4 sampled). But a
  publication-type sweep across all journals found 22 peds-endo guidelines in 2026 alone,
  16 of them not in the store — all in unmonitored journals.

**Work done:** classifier fix (784fd53); 2024–25 guideline backfill across all 19 monitored
journals, +53 articles (3db0eae); `guideline_sweep.py` + review queue (341b08d). Guidelines
15 → 49; ISPAD 3 → 10, including all six 2024 CPCG chapters. Store 1273 → 1306.

**Mistake made and corrected:** the backfill assembled its raw file by globbing *every* saved
PubMed result, which swept in the exploratory wide-sweep searches — 20 guidelines from
unmonitored journals (hemophilia A, endometriosis, atopic dermatitis, Axenfeld-Rieger,
glomerulonephritis…) auto-merged into the store, the exact auto-add the design forbids. They
were reverted out of both the store and `comprehensive_raw.json` and rerouted to the review
queue. Lesson recorded in DECISIONS.md: assemble backfill raw files from *named* fetch
outputs, never a glob.

**Traps found:**
- The PubMed MCP nests the PMID at `identifiers.pmid`; a top-level `.get("pmid")` silently
  returns `None`. This produced a false "0 articles in store" reading mid-audit and is the
  same class of bug that once hit `map_raw()`. Always go through `map_raw()`.
- `classify()` returns **only** classification fields; the caller must merge them onto the
  article (`{**art, **res}`). The first review queue rendered topics with no titles.
- The MCP rejects a query with **more than 20 boolean operators** — a 19-journal OR-clause
  must be split.

**Token/model note:** Christian asked whether this work needed the top model. Conclusion
recorded in DECISIONS.md and the runbook — the fetch/merge loop is mechanical and belongs on
Sonnet or in a subagent; the stronger model earns its keep on diagnosis and classifier logic.

### [2026-08-04] https-resend-auth (evening session)

- **HTTPS finished on pedsendobrief.org.** The certificate was never provisioned because the
  GitHub Pages DNS check was stuck "in progress" despite DNS being verifiably correct. Fix:
  removed and re-added the custom domain in Settings → Pages (via browser). Cert issued within
  minutes (expires 2026-11-02, auto-renews); HTTPS enforcement enabled; http→https 301 and
  www→apex redirects verified. The remove/re-add made GitHub commit `Delete CNAME` +
  `Create CNAME` (53bf59c, cbd3cba) — pulled into local.
- **Google sign-in verified end-to-end on the new HTTPS domain** by Christian.
- **Resend set up for transactional email.** Account created by Christian (molonych@gmail.com,
  free tier 100/day); domain `pedsendobrief.org` added (us-east-1) with manual DNS: DKIM TXT
  `resend._domainkey`, MX + SPF TXT on `send`, DMARC TXT `_dmarc` (`v=DMARC1; p=none;`).
  Records added at Cloudflare (all DNS-only), verified live with dig, domain **Verified** in
  Resend ~18 min after creation. "Enable Receiving" skipped.
- **Supabase custom SMTP configured** (Christian pasted the API key): `smtp.resend.com:465`,
  user `resend`, sender `no-reply@pedsendobrief.org` / "PedsEndoBrief". Saving custom SMTP
  auto-raised the email rate limit 2→30/hour and unlocked template editing (templates are not
  editable before custom SMTP exists).
- **Both email templates rewritten to six-digit `{{ .Token }}` codes** (reset password +
  confirm signup), replacing the default `{{ .ConfirmationURL }}` links.
- **OTP length trap found and fixed:** first two test emails carried 8-digit codes — this
  project's "Email OTP length" was 8, not the documented default 6. Set to 6 in Sign In /
  Providers → Email. Second trap: setting the field by scripted value assignment appeared to
  save but silently reverted (React state); real keystrokes committed it. Third test email
  delivered a 6-digit code in seconds.
- **Password reset + signup confirmation UI shipped** (eb8ec91): "Forgot password?" →
  email → code → new password via `resetPasswordForEmail` → `verifyOtp(type:'recovery')` →
  `updateUser`, with a consumed-OTP guard so a spent code isn't re-verified if `updateUser`
  fails; signup confirmation mirrors it with `verifyOtp(type:'signup')` + `resend()`. Built in
  `HTML_TEMPLATE`, caught a name collision locally (`rstatus` already used by the bug-report
  form → renamed `pwstatus`; whole inline script now node --check'd), tested all view states
  locally, deployed, and **verified end-to-end by Christian on the live site**.
- **Email confirmation switched ON** (Sign In / Providers → Confirm email), closing the
  pre-account-takeover hole (see DECISIONS.md).
- **ISPAD gap diagnosed:** the ISPAD 2024 Clinical Practice Consensus Guidelines (~25 chapters,
  Horm Res Paediatr, late 2024) predate the dataset's coverage — the store has zero Horm Res
  Paediatr 2024–2025 articles (by pub year: 2024×21, 2025×91, 2026×1160). Targeted backfill
  added to TASKS.md.
- Docs updated (82e2af5); HANDOFF.md restructure into _log.md/DECISIONS.md agreed.

### [2026-08-04] rename-domain-google-perf (afternoon sessions)

- **Rebranded to PedsEndoBrief** on https://pedsendobrief.org (0caf02e, a914e2b; domain via
  Cloudflare Registrar ~$10/yr, auto-renew). Only user-facing strings renamed; internal
  filenames and the repo name deliberately unchanged. DNS: four apex A records to GitHub Pages
  + `www` CNAME, all DNS-only. Old github.io URL 301-redirects. Supabase redirect URLs and the
  Google OAuth origin were added additively, keeping the old URL valid through the transition.
- **Google sign-in shipped** (28cf37d, 2424f42, 5594fb7): Google Cloud project
  `indigo-cider-471318-p8`, OAuth client "PedEndoLit web (Supabase)", scopes exactly
  `openid email profile` (no verification review), published to production. Client secret
  lives only in the Supabase dashboard. `GOOGLE_ENABLED` flag gates the button. Old fake
  `molonychtest@gmail.com` account deleted first — with confirmation off it was "confirmed"
  without ownership proof and could have auto-linked to whoever owns that address.
- **Rendering performance** (b20ef6b, b94e2bb), measured with `performance.now()` on the live
  page: DOM nodes 36,133→14,091; cards built 1,274→512; abstract bodies in DOM 1,130→0 until
  opened; initial render 748→164 ms; filter interaction ~750→200 ms. `fillGroup()` builds a
  collapsed tier on first open; `absText()` inserts abstract text on demand.
- **Deploy gotcha recorded:** GitHub Pages' CDN caches by path and ignores query strings — a
  `?v=N` cache-buster does NOT fetch a fresh copy and made a working deploy look broken.
  Verify with a hard reload or `curl -H 'Cache-Control: no-cache'`.

### [2026-08-04] phase3b-features

- **Phase 3B shipped** (98bafc7, 7507410): `user_prefs` table (`last_seen_at` +
  `prev_seen_at`, so opening the page doesn't erase the "new since your last visit" marker),
  private notes on saves (debounced `update`, not the optimistic-insert/swallow-23505
  pattern used for saves — that pattern is wrong for free text), guidelines
  filter (two lines — the `.chip[data-flag]` handler binds any chip), and citation export
  (per-article copy, bulk copy, RIS download) as pure client-side string building.
- **Two long-standing bugs fixed:** open abstracts collapsed on every re-render (no backing
  state — added `openAbstracts` mirroring `openCards`); search re-rendered ~1,300 articles on
  every keystroke (added debounce).
- **Verified:** RLS isolation on `user_prefs` (owner 1 row / other user 0 / anon denied), note
  round-trip, guidelines filter (15 of 1,273), citation copy.
- Noted: Supabase leaked-password protection is Pro-only (advisor flags it; the free-tier
  toggle silently refuses to save). Password-reset limitation documented: the built-in
  sender refuses non-team addresses entirely ("Email address not authorized") on top of
  2/hour — and the owner's own address IS on the team, so self-testing passes while every
  colleague fails. This is why reset waited for custom SMTP.

### [2026-08-04] data-recovery-archive-fix

- **Defused the archive time bomb** (286366d): `ARCHIVE_AFTER_DAYS = None`. The 60-day rule
  keyed on `review_date` (date *added*); the historical backfill shares one date, so the site
  would have dropped 1,287→258 articles on 2026-08-30 and →35 by late September.
- **Recovered the data foundation** (f58cd82, a4e33e1, 9bbf888, 6ab0009): 74% of the store had
  no abstract and had been classified on title alone — the prior `comprehensive_raw.json` held
  1,053 records but only 93 abstracts while `_tmp_batches/` still had full text. Wrote
  `merge_raw_sources.py` (richest-value-wins merge, seeds from the store because 45 published
  articles exist in no raw file). Fixed `map_raw()` (dropped citation block, `identifiers.pmc`,
  truncated authors at 6). Fixed guideline detection (guidelines now tested before
  systematic-review, using `pub_types` + full title, with an about-guidelines guard).
  Re-fetched 427 abstracts from PubMed via MCP in batches of 20.
- **Cumulative result:** abstracts 336→1,214; clinical bottom lines 336→1,214; "Other" study
  type 853→400; guidelines 4→15; fully citable 308→1,266; board-relevant 69→186;
  volume/issue/pages 0→910; PMC ids 0→595. Store 1,287→1,273 (14 correct removals). Only 59
  articles still lack an abstract — all letters/editorials with none indexed.

### [2026-08-04] phase2-accounts-live

- **Phase 2 activated** (31ad9ce, 2a8a63b, 24131de): Supabase project `oiafndmmdplvitrttene`
  (ca-central-1, free tier), `saved_articles` table from `supabase_setup.sql`, publishable
  key, anon role grants explicitly revoked. Sign-in modal, per-card Save buttons, "My Saved
  Articles" tab.
- **This folder became the git repo / publish channel** (f87e612, 030336e): GitHub Pages
  first enabled on the repo — before this the handoff docs assumed a live site that had never
  actually been switched on.

### [2026-07-24] apem-and-legacy-backfill

- **APEM added as the 19th monitored journal** after confirming it active and PubMed-indexed;
  IJPE ruled out as dormant. Backfilled Jan 2026–present: 30 candidate PMIDs, 29 added,
  1 excluded (erratum). Runbook updated to 19 journals.
- Legacy metadata backfill for old records worked via `backfill_legacy_metadata.py`, then
  paused (`PedEndoLit Legacy Metadata Backfill Handoff.md`) — later superseded by the
  2026-08-04 data recovery.

### [2026-05-29 → -30] initial-build

- Ported the Perplexity classifier spec (v2.4.2 + Diabetes Framework) to `classifier.py`;
  pilot run caught two bugs (incidental "IGF"/"MEN1" mentions hijacking topic — fixed with
  subject-vs-mention guards; systematic reviews getting the generic "Authoritative review"
  rationale — now have their own) — both fixed.
- Added Gender Medicine topic and the Calcium/Parathyroid split; Turner/PWS placed under
  Growth.
- Built the three-stage pipeline and the self-contained dashboard; impact tier accordion +
  Analytics tab layout settled.
- **2026-05-30: month bucketing reversed** from entry-date to publication-date (0 mismatches
  verified) — see DECISIONS.md.
