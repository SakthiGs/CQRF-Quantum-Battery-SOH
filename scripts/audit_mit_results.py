"""Check archived MIT seed metrics; does not execute quantum circuits or train models."""
import csv
import statistics
from pathlib import Path

path = Path(__file__).resolve().parents[1] / "results" / "mit" / "MIT_paired_seed_results_0_9.csv"
with path.open(newline="", encoding="utf-8") as file:
    rows = sorted(csv.DictReader(file), key=lambda row: int(row["seed"]))
if [int(row["seed"]) for row in rows] != list(range(10)):
    raise ValueError("Expected exactly one paired row for each seed 0–9")
for model, expected in (("CQRF+CBR", "0.0131"), ("QRR+CBR", "0.0157")):
    mape = [float(row[f"MAPE_{model}"]) for row in rows]
    rmse = [float(row[f"RMSE_{model}"]) for row in rows]
    mean = statistics.mean(mape)
    print(f"{model}: MAPE={mean:.9f} ± {statistics.stdev(mape):.9f}; "
          f"RMSE={statistics.mean(rmse):.9f}")
    if f"{mean:.4f}" != expected:
        raise AssertionError(f"{model}: archive does not match published MAPE")
wins = sum(float(r["MAPE_CQRF+CBR"]) < float(r["MAPE_QRR+CBR"]) for r in rows)
print(f"CQRF wins {wins}/{len(rows)} paired seeds")
print("PASS: archived Table 5 MIT MAPE values agree at published precision; no training rerun.")
