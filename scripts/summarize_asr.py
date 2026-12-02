"""Verify the per-detector baseline comparison against the archived counts."""

import csv
from decimal import Decimal
from pathlib import Path


RESULTS = Path(__file__).resolve().parents[1] / "results"
METHODS = {"PGD": "pgd_real", "APGD": "apgd_real", "MI-FGSM": "mi_fgsm_real", "DAELTA": "daelta_real"}
TOLERANCE = Decimal("0.005")


def asr_percent(count, total):
    if not 0 <= count <= total or total == 0:
        raise ValueError(f"Invalid count or sample size: {count}/{total}")
    return Decimal(count) * 100 / total


def read_table(filename):
    with (RESULTS / filename).open(encoding="utf-8", newline="") as handle:
        return {(row["setting"], row["detector"]): row for row in csv.DictReader(handle)}


def main():
    counts = read_table("baseline_comparison_counts.csv")
    reported = read_table("baseline_comparison_asr.csv")
    if counts.keys() != reported.keys():
        raise ValueError("The count table and published table list different detectors")

    for detector, row in reported.items():
        count_row = counts[detector]
        total = int(count_row["n_images"])
        for method, count_column in METHODS.items():
            calculated = asr_percent(int(count_row[count_column]), total)
            if abs(calculated - Decimal(row[method])) > TOLERANCE:
                raise ValueError(f"{detector[1]} / {method}: {calculated}% does not match {row[method]}%")

    print("| Setting | Detector | PGD | APGD | MI-FGSM | DÆLTA |")
    print("| --- | --- | ---: | ---: | ---: | ---: |")
    for detector, row in reported.items():
        print("| " + " | ".join([*detector, *(row[method] for method in METHODS)]) + " |")


if __name__ == "__main__":
    main()
