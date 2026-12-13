# RMSD across simulation runs

Summarize precomputed root-mean-square deviation (RMSD) and radius of gyration (Rg) by run. Use consistent atom selections, alignment, reference and units. The script sorts each series and drops the first fifth of frames, rounded down. Each synthetic run retains eight frames starting at 2 ns.

This illustrative cutoff does not establish equilibration. Choose a justified window for your own data. Frame-wise sample standard deviations describe fluctuations. Correlated frames cannot be treated as independent replicates. The script reads summaries only and makes no binding or convergence claim.

![Mean RMSD in nm after the first 20% of frames on synthetic data](sample/preview.svg)

## Run locally

Use Python 3.10 or newer. No packages or network access required. From this directory run

```sh
python analyze.py
python -m unittest -v
```

Compare the output in `results/` with [the example summary](sample/summary.csv). For a separate local CSV run `python analyze.py my_data.csv --out results`. Use the exact header below and one unique row per combination of the first two columns.

```csv
run,time_ns,rmsd_nm,rg_nm
```

The summary covers every group. The chart shows the first 20 in alphabetical order. Use short identifiers for the chart. Keep private data and derived outputs outside version control.

All bundled measurements are invented for teaching. They have no connection to a research cohort or experiment.
