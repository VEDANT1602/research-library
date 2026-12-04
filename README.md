# Vedant Thaker’s research library

Papers, technical reports and worked examples by Vedant Thaker. Each entry pairs the paper with the code, data notes and results for that edition.

[Download BibTeX citations](references.bib) · [Machine-readable catalog](catalog.json) · [Smoke-test results](SMOKE_TESTS.md)

## Recent preprints

| Paper | Finding | Replication materials |
|---|---|---|
| [Planning equivalence audits for synthetic microbiome data: two dietary contrasts in American Gut](papers/microbiome-contrast-audit.pdf) | At a tolerance of 0.10 bits, 2,800 balanced donors detected a halved plant-diversity contrast in 1,134 of 4,000 simulated panels. A fitted count generator underestimated both group means by about 0.8 bits, while its held-out contrast remained inconclusive. | [Experiment](https://github.com/VEDANT1602/microbiome-contrast-audit/tree/fcc13783ad3c0abfc8ab25f3d31d4e5a809d48df) · [Source text](https://github.com/VEDANT1602/microbiome-contrast-audit/blob/fcc13783ad3c0abfc8ab25f3d31d4e5a809d48df/manuscript.md) |
| [A difficulty-matched reference for lost passes on SWE-bench Verified](papers/coding-agent-retention-audit.pdf) | Of 872 higher-scoring pairs, 786 fell inside their difficulty-matched loss range, 65 below and 21 above. Among 126 pairs with enough disclosed model providers, removing shared providers gave a 20.14% expected median against 13.74% observed. | [Experiment](https://github.com/VEDANT1602/coding-agent-retention-audit/tree/c0287b22239aeff8e949012918965afb114103f4) · [Source text](https://github.com/VEDANT1602/coding-agent-retention-audit/blob/c0287b22239aeff8e949012918965afb114103f4/manuscript.md) |
| [Screening versus direct dispatch for sixteen offers on eight-hour charging rosters](papers/charging-profile-feasibility.pdf) | With 16 exact offers per eight-hour roster, direct dispatch averaged 23.16 ms per offer and parity screening averaged 24.57 ms. The estimated break-even was 45 offers in the primary run and 90 in a fresh process. | [Experiment](https://github.com/VEDANT1602/charging-profile-feasibility/tree/fc8a6ee38c8acc2a1d65bcf042236cebeac96c31) · [Source text](https://github.com/VEDANT1602/charging-profile-feasibility/blob/fc8a6ee38c8acc2a1d65bcf042236cebeac96c31/manuscript.md) |
| [Modeled standby demand at individual departures and burst starts in Google's 2011 Borg trace](papers/standby-capacity-replay.pdf) | The one-hour model gave a p99 of 119 immediately before individual Borg departures and 28 by elapsed time. Sampling once per burst gave 104 with a ten-second gap threshold and 20 with a one-minute threshold. | [Experiment](https://github.com/VEDANT1602/standby-capacity-replay/tree/cfee45aa13640116f8c0231e792b3f84d2936762) · [Source text](https://github.com/VEDANT1602/standby-capacity-replay/blob/cfee45aa13640116f8c0231e792b3f84d2936762/manuscript.md) |

## Computing systems

- [Separating KV reuse from discarded outputs in a single-layer attention benchmark](papers/attention-baselines.pdf) · Systems measurement report · [Replication materials](https://github.com/VEDANT1602/DataScienceProject/tree/be7a5b21ff8cc59176054f936c9430a6c4cd8a93/research/attention-baselines/study)
- [The carbon opportunity in one hour of flexibility at ARCHER2](papers/carbon-aware-scheduling-replay.pdf) · Scheduling study · [Replication materials](https://github.com/VEDANT1602/carbon-aware-scheduling-replay/tree/212480709f6f667a0438d919349c752f360e76b8/study)

## Robotics and motion

- [A two-station dispatch example with a shared ten-ticket batch](papers/verified-robot-dispatch.pdf) · Teaching note · [Replication materials](https://github.com/VEDANT1602/verified-robot-dispatch/tree/12f520da843537c55753278b6721fd28c8198dd2/study)
- [How much of a candidate foothold does a second terrain map observe?](papers/foothold-margin-planning.pdf) · Terrain mapping study · [Replication materials](https://github.com/VEDANT1602/foothold-margin-planning/tree/b9811f3ec7f468687265aa3711f3be731696a216/study)
- [Marker spacing and temporal smoothing in two-point fixture heading estimates](papers/fixture-pose-correction.pdf) · Robot-camera measurement report · [Replication materials](https://github.com/VEDANT1602/fixture-pose-correction/tree/e3b27293271136b8418cadb53e13eec682fb4d93/study)
- [When final stopping distances miss the largest closure during braking](papers/braking-clearance.pdf) · Computational methods report · [Replication materials](https://github.com/VEDANT1602/DataScienceProject/tree/be7a5b21ff8cc59176054f936c9430a6c4cd8a93/research/braking-clearance/study)
- [When is there time for a sixth contact? A worked example in ellipse centering](papers/aperture-contact-localization.pdf) · Worked geometry example · [Replication materials](https://github.com/VEDANT1602/aperture-contact-localization/tree/91ced4f0951ce63b9edf359ea50834292feea2d2/study)

## Manufacturing and materials

- [Carrying a caliper offset along a printed bead: five paths on one specimen](papers/bead-width-inspection.pdf) · Measurement report · [Replication materials](https://github.com/VEDANT1602/bead-width-inspection/tree/30a4b87a2d3349c3151d67ddb8744c4e0a688101/study)
- [Choosing two calibration readings on three nominally uniform magnetic strips](papers/magnetic-cantilever-clearance.pdf) · Calibration sensitivity report · [Replication materials](https://github.com/VEDANT1602/magnetic-cantilever-clearance/tree/2d55406e4f03bd02a024d98a16aef91e19b06f7b/study)
- [When a stiffness query can stop before a point solve](papers/lattice-fracture-calibration.pdf) · Numerical benchmark · [Replication materials](https://github.com/VEDANT1602/lattice-fracture-calibration/tree/39c01b115dd0f1321d91a864fb02a177aeccd9e3/study)

## Learning and reproducibility

- [Distractor forecasting delayed recall acquisition on two controlled tasks](papers/delayed-cue-recall.pdf) · Learning experiment · [Replication materials](https://github.com/VEDANT1602/delayed-cue-recall/tree/abd4e1ac9bad0bb3e80bfe61b02769d482cacaf8/study)
- [How the candidate catalog changes the recovery of a missing classifier score](papers/materials-workflow-replay.pdf) · Reproducibility study · [Replication materials](https://github.com/VEDANT1602/materials-workflow-replay/tree/09f304cac016d6a4865c8dcf3b584f760f47b9fe/study)

## Using and citing the collection

Use the BibTeX entry for the individual paper. The catalog records the Git commit, original PDF URL and SHA-256 checksum for each edition. The original projects document data sources, licenses and tool assistance.

To check the local PDFs, catalog and citation file, run `python check_library.py`. To compare all copies with their public source PDFs as well, run `python check_library.py --online`. Both commands use the Python standard library.
