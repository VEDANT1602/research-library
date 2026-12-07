# Catalog of technical reports

Each entry identifies the source of the observations and the code for that edition. A GitHub preprint tag identifies an author-released manuscript. The archived PDFs have their own [BibTeX records](references.bib) and [file hashes](catalog.json).

## Computing systems and scheduling

### [Separating KV reuse from discarded outputs in a single-layer attention benchmark](papers/attention-baselines.pdf)

CPU timings from a single attention layer. Two archived Tesla T4 runs compare the original programs. The matched-baseline result comes from the CPU.

Systems measurement report · [Code and results at this revision](https://github.com/VEDANT1602/DataScienceProject/tree/be7a5b21ff8cc59176054f936c9430a6c4cd8a93/research/attention-baselines/study)

### [A difficulty-matched reference for lost passes on SWE-bench Verified](papers/coding-agent-retention-audit.pdf)

Comparison of 872 pairs of public SWE-bench Verified submissions. The analysis uses issue-level pass records to show which earlier passes disappeared as the total score rose.

[GitHub preprint v4.1](https://github.com/VEDANT1602/coding-agent-retention-audit/releases/tag/preprint-v4.1) · [Code and results at this revision](https://github.com/VEDANT1602/coding-agent-retention-audit/tree/c0287b22239aeff8e949012918965afb114103f4)

### [Modeled standby demand at individual departures and burst starts in Google's 2011 Borg trace](papers/standby-capacity-replay.pdf)

Replay of machine departures in Google's 2011 Borg trace and faults in a StepFun GPU trace. The timestamps were recorded in the clusters. Spare occupancy comes from the replacement rule in the model.

[GitHub preprint v4.1](https://github.com/VEDANT1602/standby-capacity-replay/releases/tag/preprint-v4.1) · [Code and results at this revision](https://github.com/VEDANT1602/standby-capacity-replay/tree/cfee45aa13640116f8c0231e792b3f84d2936762)

### [The carbon opportunity in one hour of flexibility at ARCHER2](papers/carbon-aware-scheduling-replay.pdf)

Archived start times for 292,776 ARCHER2 allocations anchor a scheduling replay. The change in carbon emissions is an estimate under assumed power and delay rules.

Scheduling study · [Code and results at this revision](https://github.com/VEDANT1602/carbon-aware-scheduling-replay/tree/212480709f6f667a0438d919349c752f360e76b8/study)

### [Screening versus direct dispatch for sixteen offers on eight-hour charging rosters](papers/charging-profile-feasibility.pdf)

Solver benchmark using rosters derived from NREL's workplace charging sessions. Some rosters combine sessions from different days. Feasibility decisions and solver timings are included.

[GitHub preprint v4.1](https://github.com/VEDANT1602/charging-profile-feasibility/releases/tag/preprint-v4.1) · [Code and results at this revision](https://github.com/VEDANT1602/charging-profile-feasibility/tree/fc8a6ee38c8acc2a1d65bcf042236cebeac96c31)

## Model evaluation and public biological data

### [How the candidate catalog changes the recovery of a missing classifier score](papers/materials-workflow-replay.pdf)

Archive of classifier runs from OpenML. On credit-g, two workflows with identical accuracy and kappa gave different AUCs. The study checks how many other workflows could match a rounded score.

Reproducibility study · [Code and results at this revision](https://github.com/VEDANT1602/materials-workflow-replay/tree/09f304cac016d6a4865c8dcf3b584f760f47b9fe/study)

### [Planning equivalence audits for synthetic microbiome data: two dietary contrasts in American Gut](papers/microbiome-contrast-audit.pdf)

American Gut supplied 703 high-variety and 1,973 low-variety donors. At 1,400 draws per group sampled with replacement, 1,134 of 4,000 simulated panels flagged a halved association at a tolerance of 0.10 bits.

[GitHub preprint v2.0](https://github.com/VEDANT1602/microbiome-contrast-audit/releases/tag/preprint-v2.0) · [Code and results at this revision](https://github.com/VEDANT1602/microbiome-contrast-audit/tree/fcc13783ad3c0abfc8ab25f3d31d4e5a809d48df)

### [Distractor forecasting delayed recall acquisition on two controlled tasks](papers/delayed-cue-recall.pdf)

Controlled GRU training runs on a generated sequence task, with a second delayed task built from recorded smartphone movements. Results include individual seeds and the evaluation schedule.

Learning experiment · [Code and results at this revision](https://github.com/VEDANT1602/delayed-cue-recall/tree/abd4e1ac9bad0bb3e80bfe61b02769d482cacaf8/study)

## Robotics and motion

### [How much of a candidate foothold does a second terrain map observe?](papers/foothold-margin-planning.pdf)

Secondary analysis of ETH lidar scans and a survey of the same ANYmal traverse. Of 190 candidate tiles, 73 lacked enough survey coverage for a decision.

Terrain mapping study · [Code and results at this revision](https://github.com/VEDANT1602/foothold-margin-planning/tree/b9811f3ec7f468687265aa3711f3be731696a216/study)

### [Marker spacing and temporal smoothing in two-point fixture heading estimates](papers/fixture-pose-correction.pdf)

Reanalysis of Tabb and Ahmad Yousef's DS1 robot-camera data, using 32 held-out stops to compare checkerboard marker spacings.

Robot-camera measurement report · [Code and results at this revision](https://github.com/VEDANT1602/fixture-pose-correction/tree/e3b27293271136b8418cadb53e13eec682fb4d93/study)

### [When is there time for a sixth contact? A worked example in ellipse centering](papers/aperture-contact-localization.pdf)

Simulated ellipse-centering task with 3,200 starts. The example varies touch time to see when an additional contact fits the deadline.

Worked geometry example · [Code and results at this revision](https://github.com/VEDANT1602/aperture-contact-localization/tree/91ced4f0951ce63b9edf359ea50834292feea2d2/study)

### [A two-station dispatch example with a shared ten-ticket batch](papers/verified-robot-dispatch.pdf)

Small teaching example. Exact enumeration compares decisions for two stations drawing from a ten-ticket order batch.

Teaching note · [Code and results at this revision](https://github.com/VEDANT1602/verified-robot-dispatch/tree/12f520da843537c55753278b6721fd28c8198dd2/study)

### [When final stopping distances miss the largest closure during braking](papers/braking-clearance.pdf)

Computational methods report. The inputs are simulated braking trajectories.

Computational methods report · [Code and results at this revision](https://github.com/VEDANT1602/DataScienceProject/tree/be7a5b21ff8cc59176054f936c9430a6c4cd8a93/research/braking-clearance/study)

## Physical measurements and numerical mechanics

### [Choosing two calibration readings on three nominally uniform magnetic strips](papers/magnetic-cantilever-clearance.pdf)

Calibration reanalysis of published measurements on three physical strips. The experimental points come from Figure 6 of Yan, Abbasi and Reis. Code reads the plotted markers from the authors' PDF.

Calibration sensitivity report · [Code and results at this revision](https://github.com/VEDANT1602/magnetic-cantilever-clearance/tree/2d55406e4f03bd02a024d98a16aef91e19b06f7b/study)

### [Carrying a caliper offset along a printed bead: five paths on one specimen](papers/bead-width-inspection.pdf)

Figure 10 in Badarinath and Prabhu supplies the published camera and caliper readings from five paths on one specimen. The analysis compares corrections on the same downstream locations.

Measurement report · [Code and results at this revision](https://github.com/VEDANT1602/bead-width-inspection/tree/30a4b87a2d3349c3151d67ddb8744c4e0a688101/study)

### [When a stiffness query can stop before a point solve](papers/lattice-fracture-calibration.pdf)

Numerical spring-network benchmark. Generated stiffness fields and measured solver runtimes are available with the timing environment.

Numerical benchmark · [Code and results at this revision](https://github.com/VEDANT1602/lattice-fracture-calibration/tree/39c01b115dd0f1321d91a864fb02a177aeccd9e3/study)

## Earlier learning projects

The [portfolio archive](https://github.com/VEDANT1602/DataScienceProject/tree/master/legacy) preserves earlier project files and credits. Three examples also have their own repository histories.

- [Heart disease prediction](https://github.com/VEDANT1602/Heart-Disease-Prediction-System)
- [Used-car price prediction](https://github.com/VEDANT1602/Sales-Prediction-of-Cars-using-ML)
- [Cryptocurrency sentiment analysis](https://github.com/VEDANT1602/Cryptocurrency-Sentiment-Analysis-System)
