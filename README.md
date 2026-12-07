# Technical reports by Vedant Thaker

These three studies look at how I measure an inference speedup, compare classifiers and decide when a network has learned a task.

**What does a faster attention layer actually skip?** In 48 CPU configurations, the median ratio between full recomputation and KV reuse was 4.505. Once the reference computed only the requested attention output, that ratio fell to 1.271. The archive includes the raw trials and a second experiment that also matched the query and output projections. [Attention report](papers/attention-baselines.pdf) · [Timing data and controls](https://github.com/VEDANT1602/DataScienceProject/tree/be7a5b21ff8cc59176054f936c9430a6c4cd8a93/research/attention-baselines/study)

**A missing classifier score.** On OpenML's credit-g folds, two classifiers both had 70% accuracy and a kappa of zero. Their saved probabilities gave AUCs of 0.500 and 0.759. The two printed scores leave the ranking ambiguous. [OpenML report](papers/materials-workflow-replay.pdf) · [Refits and results](https://github.com/VEDANT1602/materials-workflow-replay/tree/09f304cac016d6a4865c8dcf3b584f760f47b9fe/study)

**A second training objective slowed recall.** A GRU had to remember an entrance cue through a string of distracting symbols. Across 16 paired seeds, the cue-only model reached sustained 90% recall in 70 updates on average. Asking it to predict the next distractor as well raised that to 78.75. The repository includes the per-run curves and a separate check using recorded smartphone movement. [Delayed-cue study and results](https://github.com/VEDANT1602/delayed-cue-recall)

## Report archive

The [full catalog](CATALOG.md) groups 16 documents by subject. Each entry identifies where the measurements came from, what was simulated and which code produced the result. Earlier learning projects are listed separately at the end.

Four entries are author-released preprints on GitHub. The other twelve are measurement reports, computational studies and teaching examples. Release tags and source commits identify the editions held here. Citations to outside papers and datasets belong to their respective authors.

Zenodo also hosts my related attention preprint, *Separating KV Reuse from Baseline Work in Tiny Attention Benchmarks*. Its DOI identifies that deposited version. [Zenodo record and PDF](https://doi.org/10.5281/zenodo.24375579)

[BibTeX](references.bib) · [File hashes and source commits](catalog.json) · [Recorded checks](SMOKE_TESTS.md)

Run `python check_library.py` to verify the PDFs, citations and catalog locally. Add `--online` to compare the PDFs with the pinned source copies.
