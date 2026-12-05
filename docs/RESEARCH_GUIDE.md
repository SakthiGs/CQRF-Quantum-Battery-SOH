# CQRF research guide

This guide summarizes the published IEEE Access article, Sections III–VI, and the archived notebooks. [DOI: 10.1109/ACCESS.2026.3727788](https://doi.org/10.1109/ACCESS.2026.3727788). The December 5, 2026 audit compares saved outputs; it does not rerun training or hardware.

## Scientific question

Can a fixed coupled quantum feature map estimate battery state of health (SOH) without recurrent quantum memory? CQRF resets the auxiliary register for each completed cycle, unlike QRR. The trainable classical readout is identical in the controlled primary comparison.

## Architecture and quantum observables

```mermaid
flowchart LR
 A["Completed-cycle summaries"] --> B["Normalize and clip"]
 B --> C["Fixed projection: 6 processor angles"]
 C --> D["6-qubit processor"]
 E["4-qubit auxiliary register: fixed zero input"] <--> D
 D --> F["57 expectations"]
 E --> F
 F --> G["57 → 2 → 2 → 1 CBR"]
 G --> H["Estimated SOH"]
```

The two registers form a 10-qubit circuit. Fixed seeded rotations, within-register entangling operations and cross-register controlled rotations create the feature map. The released XJTU implementation uses two reservoir layers and coupling c = 0.3. See the notebook class `CoupledQuantumReservoirFeatures10q` for the precise gate sequence.

| Readout group | Count |
|---|---:|
| Processor single-qubit X, Y, Z expectations | 18 |
| Processor-pair ZZ expectations | 15 |
| Cross-register ZZ expectations | 24 |
| Total | 57 |

The quantum reservoir is fixed. The compact bottleneck readout has 125 trainable parameters: (57×2+2) + (2×2+2) + (2×1+1). The released CBR uses tanh hidden activations. Ridge has 58 parameters; the larger MLP has 2,401 parameters. See Tables 3 and 8.

CQRF processes each sample without feedback. QRR updates its auxiliary angles from the previous auxiliary Z expectations. Both expose the same 57 features to the readout in the matched comparison. Standard QRC in the architecture ablation is an eight-qubit single-register recurrent-feedback model with Ridge, not a substitute for the published ten-qubit CQRF.

## Data and evaluation

The paper uses 398 evaluated cells: XJTU (55), HUST (77), MIT (140), and TJU (126: 66 NCA, 51 NCM, 9 Blend). XJTU is NCM; HUST/MIT are LFP. TJU is chemically heterogeneous. Temperature is available for XJTU and MIT; HUST and TJU use six electrical summary features in the manuscript. This work does not learn from raw within-cycle time series. Refer to the article and each notebook's actual feature schema before reusing code.

- XJTU: leave-one-cell-out within each batch; results aggregated across folds and ten readout seeds.
- MIT, HUST and TJU: cell-disjoint 60/20/20 train/validation/test protocol; TJU chemistry subsets reported separately.
- The matched reservoir comparison discards the first five cycles per cell as a warmup control, even though CQRF is not recurrent.
- Within-dataset normalization uses training data only. Do not mix cycles from the same cell across train/test sets.
- The With-Qt and No-Qt experiments are different input configurations. Capacity-derived inputs may be strongly associated with the SOH target; report the No-Qt control and do not claim early or partial-cycle prediction from completed-cycle features.
- The cross-dataset experiments use unlabeled target-domain statistics for normalization. They involve mild unsupervised domain adaptation, not strict zero-shot generalization. Earlier cap=200 results are distinct from the final uncapped runs.

## Metric definitions

MAPE is the mean absolute percentage error on the fractional scale: mean(abs((y_pred - y_true) / y_true)). RMSE is sqrt(mean((y_pred - y_true)^2)). The paper reports a MAPE-derived score = 100 × (1 − MAPE), not classification accuracy or a conventional R². Preserve the paper's cell, fold, seed and dataset aggregation order; do not pool all cycles as a replacement for a reported macro average.

## Using the archive

1. Read [dataset documentation](DATA.md) and [audit status](REPRODUCIBILITY.md). Obtain upstream datasets subject to their own terms.
2. Open the notebook for the exact protocol from the [notebook index](../notebooks/README.md). Historical code refers to the authors' Drive paths, feature caches, source modules and checkpoints. Replace those paths only after obtaining the required artifacts.
3. For an offline numerical check with no dependencies beyond Python, from the repository root run `python scripts/audit_mit_results.py`. It reads the ten archived paired MIT seed rows; no model fitting or QPU access.
4. For further experiments use a separate results directory, preserve seeds and split provenance, record package versions, and avoid using test outcomes to select hyperparameters.
5. The extended QPU notebook is not the published 50-sample-per-dataset audit. Keep live execution disabled unless you explicitly intend to submit jobs with your own account, budget and permissions.

## Interpretation

The publication reports four-dataset macro MAPE 0.0172 for CQRF+CBR versus 0.0265 for QRR+CBR, approximately 35.1% lower. CQRF wins 9 of 11 matched context-level aggregates. The paper's controlled comparison is between CQRF and QRR with equal parameter count. External literature baselines may differ in preprocessing and splits; the paper does not establish quantum advantage or superior absolute accuracy.

The published IBM audit uses 150 total samples (50 each MIT, HUST and TJU), 450 basis-specific circuits, 512 shots per circuit, nine jobs, and no error mitigation on ibm_marrakesh. Feature correlations range from 0.181 to 0.411; TJU's derived score drops from 99.02% to 63.53%. These are feasibility and noise-sensitivity observations, not validation of quantum hardware superiority. The public extended hardware notebook is a separate protocol (150 per dataset).

Cite the published article and identify the repository commit used. See [CITATION.cff](../CITATION.cff).
