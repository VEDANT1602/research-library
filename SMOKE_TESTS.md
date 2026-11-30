# Release checks

The [catalog](catalog.json) identifies each tested edition by its Git commit and PDF checksum. The library check opens every PDF, verifies its checksum and matches the title to its README and BibTeX entries. With `--online` it also downloads each original PDF and verifies the bytes.

## Recent preprints

- **Coding-agent retention.** The clean checkout regenerated exact conditional ranges for 872 pairs. The observed loss count fell inside its pair-specific range in 786 cases. The artifact lists the 23 earlier Amazon Q passes absent from its later result.
- **Charging commitments.** CBC independently agreed on all 384 offer-budget decisions, including 103 infeasible cases. Its 281 feasible schedules were checked against the charging constraints. Paired timing differences were recomputed from the archived runs, with the four source-date anchors as the bootstrap units.
- **Standby capacity.** The tests reconstructed the Borg percentiles of 28, 119 and 120 and checked all 524 GPU timestamp omissions against the raw fault log. Omitting the eight-start batch gave 7 across 557 remaining starts. Omitting any other timestamp left 9.

## Ten earlier studies

Fifty-two commands passed on fresh checkouts: 22 checks and regenerations for the current study directories, plus three legacy commands per repository. The legacy commands verified the archived results before and after regeneration. The legacy CSV and JSON files reproduced byte for byte. Three current studies had small floating-point differences without a change to the reported findings.

| Repository | Current study scripts exercised |
|---|---|
| [bead-width-inspection](https://github.com/VEDANT1602/bead-width-inspection/tree/30a4b87a2d3349c3151d67ddb8744c4e0a688101/study) | `scripts/analyze.py`, `scripts/sensitivity.py`, `scripts/verify.py` |
| [lattice-fracture-calibration](https://github.com/VEDANT1602/lattice-fracture-calibration/tree/39c01b115dd0f1321d91a864fb02a177aeccd9e3/study) | `verify.py`, `verify_scaling.py`, `verify_threshold_compare.py`, `timing_spread.py` |
| [verified-robot-dispatch](https://github.com/VEDANT1602/verified-robot-dispatch/tree/12f520da843537c55753278b6721fd28c8198dd2/study) | `dispatch_note.py` |
| [carbon-aware-scheduling-replay](https://github.com/VEDANT1602/carbon-aware-scheduling-replay/tree/212480709f6f667a0438d919349c752f360e76b8/study) | `scripts/verify.py`, `scripts/verify_opportunity.py` |
| [fixture-pose-correction](https://github.com/VEDANT1602/fixture-pose-correction/tree/e3b27293271136b8418cadb53e13eec682fb4d93/study) | `verify.py`, `strong_comparator.py` |
| [magnetic-cantilever-clearance](https://github.com/VEDANT1602/magnetic-cantilever-clearance/tree/2d55406e4f03bd02a024d98a16aef91e19b06f7b/study) | `verify.py` |
| [aperture-contact-localization](https://github.com/VEDANT1602/aperture-contact-localization/tree/91ced4f0951ce63b9edf359ea50834292feea2d2/study) | `critical_duration.py`, `verify.py` |
| [foothold-margin-planning](https://github.com/VEDANT1602/foothold-margin-planning/tree/b9811f3ec7f468687265aa3711f3be731696a216/study) | `verify.py` |
| [delayed-cue-recall](https://github.com/VEDANT1602/delayed-cue-recall/tree/abd4e1ac9bad0bb3e80bfe61b02769d482cacaf8/study) | `verify.py`, `fine_endpoints.py` |
| [materials-workflow-replay](https://github.com/VEDANT1602/materials-workflow-replay/tree/09f304cac016d6a4865c8dcf3b584f760f47b9fe/study) | `check_expansion.py`, `catalog_dependence.py`, `flow_exclusion.py`, `check_expansion.py` |

The study checks use published inputs and result archives. For example, summing the eight published ARCHER2 weeks independently recovered the reported aggregate counts and savings.

## Computational benchmarks

- **Attention.** Five input checksums and three manuscript tables were verified. Four regenerated CSV files matched the archive byte for byte. Three fresh CPU processes recorded 288 timings. The two Tesla T4 ratios were recalculated from the published GPU recordings.
- **Braking clearance.** Independent calculations checked 2,916 factorial cases and 30,000 uncertainty cases. The regenerated six CSVs and summary JSON matched the archive byte for byte.
  The observational check downloaded all 30 FHWA source files and matched their published checksums. It recovered 138 qualifying followers. For seven of them, peak closure exceeded the endpoint estimate by more than one metre.
