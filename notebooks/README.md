# Experiment notebook index

This is an archived notebook release, not a fully turnkey reproduction package. Original code and numerical outputs are preserved; newly recovered notebooks have provenance cells. Historical paths and external artifacts remain necessary for execution.

| Notebook | Paper relationship | Audit |
|---|---|---|
| [XJTU CQRF](xjtu/CQRF_XJTU_10Seeds.ipynb) · [QRR](xjtu/QRR_XJTU_10Seeds.ipynb) | Table 5, batch-wise LOO | Ten readout seeds; near but not exact paper rounding |
| [MIT seed 0](mit/CQRF_QRR_MIT_Seed0.ipynb) · [1–3](mit/CQRF_QRR_MIT_Seeds1-3.ipynb) · [4–6](mit/CQRF_QRR_MIT_Seeds4-6.ipynb) · [7–9](mit/CQRF_QRR_MIT_Seeds7-9.ipynb) | Table 5 | All ten paired seeds; [CSV](../results/mit/MIT_paired_seed_results_0_9.csv) means match published MAPE |
| [With-Qt transfer](transfer/CQRF_QRR_LODO_SingleSource_WithQt.ipynb) | Table 9, uncapped LODO and single-source | Saved macro MAPE compatible with paper's rounded scores |
| [No-Qt LODO](transfer/CQRF_QRR_LODO_NoQt.ipynb) | Table 9, uncapped LODO | Both macro scores match published precision |
| [HUST exploratory archives](hust/) | Earlier paired v3 experiments | Configured seeds 0–9; saved outcomes incomplete/reused; not validated against published HUST |
| [Extended IBM hardware](hardware/CQRF_IBM_QPU_Extended_150PerDataset.ipynb) | Separate experiment | 150 samples per dataset, not the paper's 50 per dataset |

The original No-Qt single-source candidate, main TJU runs, and the published 50-sample-per-dataset QPU notebook are not newly released here because exact provenance and numerical agreement remain unresolved. No training was rerun for the December audit.

See [research guide](../docs/RESEARCH_GUIDE.md), [data](../docs/DATA.md), [audit status](../docs/REPRODUCIBILITY.md), and the [published paper](https://doi.org/10.1109/ACCESS.2026.3727788). Keep hardware calls disabled unless explicitly authorized; no account credentials belong in the repository.
