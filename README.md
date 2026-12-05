# Coupled Quantum Reservoir Features (CQRF) for Battery State-of-Health Estimation

Research notebooks accompanying:

> S. P. Gunasekar and P. K. Rangarajan, **“Coupled Quantum Reservoir Features for Multi-Chemistry Battery State-of-Health Estimation,”** *IEEE Access*, vol. 14, pp. 132697–132718, 2026. DOI: [10.1109/ACCESS.2026.3727788](https://doi.org/10.1109/ACCESS.2026.3727788).

## Architecture and simulation video

[![Watch the CQRF simulation video](https://img.youtube.com/vi/eZTHeFHSUXI/hqdefault.jpg)](https://youtu.be/eZTHeFHSUXI)

[Watch the CQRF simulation video on YouTube](https://youtu.be/eZTHeFHSUXI). This visualization complements the architecture description and the published paper; it is not an independent experimental validation.

## Scope

This is a **selected notebook release**, not a complete reproduction package for all four datasets in the article. It includes XJTU, all ten archived MIT paired seeds, uncapped transfer notebooks, **archived HUST paired CQRF/QRR exploratory notebooks (seeds 0–9; not validated against the published HUST averages)**, and a separate extended IBM Quantum hardware feasibility notebook. Main TJU simulations are not included.

CQRF uses a fixed 10-qubit quantum reservoir (4 auxiliary + 6 processor qubits) to produce 57 measured features. Only the classical compact bottleneck readout (57 → 2 → 2 → 1; 125 trainable parameters) is trained. QRR is the recurrent baseline.

## Repository layout

```text
CQRF-Quantum-Battery-SOH/
├── README.md                   # Project overview and architecture
├── CITATION.cff                # Citation for the IEEE Access article
├── LICENSE
├── requirements.txt            # Not a verified environment lockfile
├── docs/
│   ├── DATA.md                 # Dataset sources and required external artifacts
│   └── REPRODUCIBILITY.md      # Release scope, checks and known limitations
└── notebooks/
    ├── README.md              # Experiment index
    ├── xjtu/
    │   ├── CQRF_XJTU_10Seeds.ipynb
    │   └── QRR_XJTU_10Seeds.ipynb
    ├── mit/
    │   ├── CQRF_QRR_MIT_Seed0.ipynb
    │   ├── CQRF_QRR_MIT_Seeds1-3.ipynb
    │   ├── CQRF_QRR_MIT_Seeds4-6.ipynb
    │   └── CQRF_QRR_MIT_Seeds7-9.ipynb
    ├── transfer/                   # Uncapped LODO and single-source notebooks
    ├── hust/
    │   ├── README.md
    │   ├── CQRF_QRR_HUST_v3_Seeds0-2.ipynb
    │   ├── CQRF_QRR_HUST_v3_Seeds3-5.ipynb
    │   ├── CQRF_QRR_HUST_v3_Seeds6-7.ipynb
    │   └── CQRF_QRR_HUST_v3_Seeds8-9_Corrected.ipynb
    └── hardware/
        └── CQRF_IBM_QPU_Extended_150PerDataset.ipynb
```

Historical notebook code and numerical outputs are preserved; newly recovered notebooks have an added provenance cell and unnecessary Colab authorship metadata removed. The HUST notebooks are an archived v3 experiment set, **not a validated numerical reproduction of the published HUST results**. The MIT notebook group now covers the full ten-seed simulation; the extended hardware run remains distinct from the paper's 50-sample-per-dataset QPU audit. See [experiment index](notebooks/README.md) and [reproducibility notes](docs/REPRODUCIBILITY.md).

## December 2026 archival audit

The original MIT experiment notebooks for **seeds 0–9** are now available. The ten paired seed records were recovered from four original result exports; recalculating the unweighted seed means gives CQRF **0.013085797** and QRR **0.015681916**, which round to the published Table 5 values of **0.0131** and **0.0157**. CQRF has lower MAPE in all ten archived MIT pairs. This is a saved-output aggregation check, not a fresh training run.

| Published experiment | Archive | Numerical audit |
|---|---|---|
| MIT, Table 5 | [Seed 0](notebooks/mit/CQRF_QRR_MIT_Seed0.ipynb) · [Seeds 1–3](notebooks/mit/CQRF_QRR_MIT_Seeds1-3.ipynb) · [Seeds 4–6](notebooks/mit/CQRF_QRR_MIT_Seeds4-6.ipynb) · [Seeds 7–9](notebooks/mit/CQRF_QRR_MIT_Seeds7-9.ipynb) | All 10 paired seed rows; published MAPE matches at four-decimal precision |
| Transfer, Table 9, With-Qt | [Uncapped LODO + single-source notebook](notebooks/transfer/CQRF_QRR_LODO_SingleSource_WithQt.ipynb) | Saved macro MAPE 0.1395 / 0.1415 (LODO), 0.1476 / 0.1482 (single-source); compatible with the paper's rounded scores |
| Transfer, Table 9, No-Qt | [Uncapped LODO notebook](notebooks/transfer/CQRF_QRR_LODO_NoQt.ipynb) | Saved macro MAPE 0.1711 / 0.1881, equivalent to 82.89% / 81.19%; matches reported 82.9% / 81.2% |

[MIT paired seed CSV](results/mit/MIT_paired_seed_results_0_9.csv) · [Offline audit script](scripts/audit_mit_results.py) · [Detailed research guide](docs/RESEARCH_GUIDE.md)

Run `python scripts/audit_mit_results.py` from the repository root to verify the MIT MAPE aggregates without training or quantum hardware.

### Published headline results (article values, not newly executed)

| Measure | CQRF + CBR | QRR + CBR |
|---|---:|---:|
| Four-dataset macro MAPE | 0.0172 | 0.0265 |
| Four-dataset macro RMSE | 0.0188 | 0.0290 |
| Trainable readout parameters | 125 | 125 |

CQRF reduces macro MAPE by approximately 35.1% against the matched internal recurrent baseline; it has lower MAPE in 9 of 11 matched context-level aggregates. The published hardware study is an unmitigated feasibility audit, not a quantum advantage demonstration.

## Architecture (released XJTU CQRF + CBR implementation)

The following diagram summarizes the **simulator-based CQRF pipeline implemented in [`notebooks/xjtu/CQRF_XJTU_10Seeds.ipynb`](notebooks/xjtu/CQRF_XJTU_10Seeds.ipynb)**. It is a high-level map of the code, not a claim that every paper experiment or the IBM hardware implementation follows an identical execution path.

```mermaid
flowchart TD
    A["Battery-cycle data: 8 input features"] --> B["Cell-disjoint evaluation; training-only normalization; first 5 cycles excluded (XJTU)"]
    B --> C["Fixed seeded linear projection: 8 inputs to 6 processor angles"]
    C --> D["10-qubit CQRF: 4 auxiliary qubits and 6 processor qubits"]
    D --> E["Within-register CNOTs; cross-register CRY coupling (c = 0.3); 2 fixed random reservoir layers"]
    E --> F["57 expectation-value features"]
    F --> G["Standardize features using training data only"]
    G --> H["Compact bottleneck readout (CBR): 57 to 2 to 2 to 1"]
    H --> I["Predicted battery state of health"]
```

### What the quantum reservoir computes

| Component | Released XJTU configuration |
|---|---|
| Input | 8 battery-cycle features; seeded fixed projection into 6 processor rotations |
| Quantum registers | 4 auxiliary / memory-side qubits (wires 0–3) and 6 processor qubits (wires 4–9) |
| Reservoir | 2 fixed layers of seeded single-qubit rotations and entangling CNOTs |
| Coupling | Direct, reverse, and skip `CRY` connections between registers; coupling parameter `c = 0.3` |
| Quantum measurements | 18 processor `X/Y/Z` expectations + 15 processor-pair `ZZ` + 24 cross-register `ZZ` = **57 features** |
| Trainable component | Classical `57 → 2 → 2 → 1` tanh MLP (**125 trainable parameters**); reservoir parameters are fixed |
| Reservoir initialization | Seed 42 in the released XJTU comparison; readout seeds 0–9 |
| Evaluation | Batch-wise leave-one-cell-out (XJTU); normalization fitted using training cells |

**Important CQRF versus QRR distinction.** The released CQRF feature extractor sets the four auxiliary-register input angles to zero for each sample and **does not update them from previous time steps**. The auxiliary qubits participate in entangling gates and cross-register observables, but are *not a recurrent state*. The matched [QRR baseline](notebooks/xjtu/QRR_XJTU_10Seeds.ipynb) reads out four additional auxiliary `Z` expectations to update its recurrent memory angles between time steps. Both models expose the same 57 features to the classical readout.

**Implementation pointers.** In the released XJTU notebooks, see `CoupledQuantumReservoirFeatures10q` for the CQRF circuit, `QuantumRecurrentReservoir10q` for the QRR baseline, and `TinyMLP2Readout` for the trainable CBR. These are currently defined inside the notebooks, not exported as a pip-installable library.

## Earlier notebook release and additional archives

| Notebook | Contents | Scope |
|---|---|---|
| `notebooks/xjtu/CQRF_XJTU_10Seeds.ipynb` | CQRF + CBR, XJTU | 10 readout seeds; batch-wise leave-one-cell-out evaluation |
| `notebooks/xjtu/QRR_XJTU_10Seeds.ipynb` | QRR + CBR, XJTU | 10 readout seeds; matched batch-wise evaluation |
| [`notebooks/mit/`](notebooks/mit/) | Paired CQRF + CBR and QRR + CBR, MIT | Four notebooks covering seeds 0–9; saved aggregate matches published MAPE |
| [`notebooks/hust/`](notebooks/hust/) | Four archived HUST paired CQRF + CBR / QRR + CBR notebooks | Seeds 0–9 configured across files; saved results include reused/skipped seeds; **published HUST metrics not independently reproduced** |
| `notebooks/hardware/CQRF_IBM_QPU_Extended_150PerDataset.ipynb` | Real IBM hardware CQRF feature inference | Original notebook covers **MIT, HUST, and TJU**, 150 samples **per dataset**; this repository highlights the MIT portion. QRR was **not** run on QPU. |

## Comparison with the published paper

MAPE is reported on the original fractional scale (lower is better). The notebook figures reflect saved outputs, not fresh executions.

| Dataset | Model | Published paper (10 seeds) | Notebook release | Note |
|---|---|---:|---:|---|
| XJTU | CQRF + CBR | 0.0188 | 0.018741 | Small discrepancy; **not** identical at four-decimal rounding precision |
| XJTU | QRR + CBR | 0.0203 | 0.020225 | Small discrepancy; not identical at four-decimal rounding precision |
| MIT | CQRF + CBR | 0.0131 | 0.013085797 | 10-seed archive; matches published rounding |
| MIT | QRR + CBR | 0.0157 | 0.015681916 | 10-seed archive; matches published rounding |
| HUST | CQRF + CBR | 0.0221 | Not verified | Four v3 archives contain partial/reused results and require protocol/aggregate reconciliation |
| HUST | QRR + CBR | 0.0501 | Not verified | Archived v3 QRR results differ materially from the published mean |

The two XJTU figures are close to the paper but should not be described as exact rounded matches; differences may reflect experiment/aggregation details that this release does not resolve.

### Real IBM Quantum audit: distinguish paper from extension

The **published** unmitigated QPU audit used **150 total samples**: 50 MIT + 50 HUST + 50 TJU on `ibm_marrakesh`. Its MIT QPU MAPE-derived score was **92.60%**.

The **extended notebook** is configured for **150 samples per dataset** (450 total across MIT/HUST/TJU). Saved MIT results report **150 MIT samples, 450 measurement circuits at 512 shots, QPU CBR MAPE = 0.092272, MAPE-derived score = 90.77%**. This extension is **not** the published 50-sample MIT evaluation; those scores must not be conflated. The notebook still contains HUST and TJU code/results even though its release filename emphasizes MIT.

## Obtain the datasets

The public source datasets and their provenance are documented in [`docs/DATA.md`](docs/DATA.md). In particular:

- **XJTU:** [official Zenodo archive](https://doi.org/10.5281/zenodo.10963339) and [upstream preprocessing repository](https://github.com/wang-fujin/Battery-dataset-preprocessing-code-library).
- **MIT:** [MATR battery data project](https://data.matr.io/1/projects/5c48dd2bc625d700019f3204) and [dataset article](https://doi.org/10.1038/s41560-019-0356-8).

**Important:** The public raw archives alone do not satisfy every notebook path: some experiments consume project-specific `.npz` caches and readout checkpoints, which are not distributed here. The notebooks preserve recorded results but are not advertised as self-contained run-from-scratch reproductions.

## Usage and dependencies

These are preserved experiment notebooks, **not** turnkey rerunnable scripts. They reference the original authors' Google Drive directory layout, `.npz` feature caches, processed battery data, and (for the QPU notebook) trained checkpoint files. Those input artifacts are not included here. See [`docs/DATA.md`](docs/DATA.md).

1. Open the desired notebook in Jupyter/Google Colab and read its setup cells.
2. Install the dependencies in [`requirements.txt`](requirements.txt), using compatible versions for your environment. Exact original package versions were not recovered and this list is **not** a verified lockfile.
3. Supply the required dataset files, precomputed feature bundles, and any checkpoints; update paths **only if you intend to execute it**.
4. For hardware: the release notebook has `RUN_QPU = False` by default. Never place an IBM API token directly into a notebook. Running paid IBM hardware jobs requires explicit opt-in and available service access.

**Do not use Run All on the QPU notebook expecting it to reproduce saved hardware results without input files.** The saved results are preserved as an audit record; rerunning requires the missing inputs and may use additional paid quantum resources if explicitly enabled.

## Citation

Please cite the published article when using this repository. Machine-readable citation metadata is in [`CITATION.cff`](CITATION.cff).

## License

See [`LICENSE`](LICENSE) for the proposed permissive code license. Confirm that both code contributors/rightsholders approve this license before publishing. Battery datasets and IBM hardware services retain their own terms.

## Reproducibility limitations

- The located uncapped No-Qt single-source notebook has different macro MAPE values (0.1923/0.2227) than the paper implies (approximately 0.185/0.205); it was not included as an exact match. Other candidate HUST/TJU and hardware notebooks require further reconciliation.

- Selected experiments only; not an exhaustive release for every table in the article. The four HUST notebooks are **archival exploratory artifacts**, not a validated reproduction of HUST Table 5.
- Preprocessed data, quantum feature caches, and model weights may be required but are not included.
- Results are from saved notebook outputs and have not been freshly rerun as part of this release.
- Published 50-sample hardware audit and extended 150-MIT-sample hardware run are separate protocols.
- This release does not claim quantum computational advantage or real-hardware superiority over classical models.
