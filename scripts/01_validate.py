import json
import sys
from pathlib import Path

def main():
    required_files = [
        Path("config.yaml"),
        Path("results/metrics.json"),
        Path("scripts/evaluate_and_plot.py"),
        Path("reports/report.qmd"),
    ]
    for f in required_files:
        if not f.exists():
            print(f"[ERROR] File wajib tidak ditemukan: {f}")
            sys.exit(1)

    with open("results/metrics.json", "r", encoding="utf-8") as fp:
        metrics = json.load(fp)

    if not isinstance(metrics, dict) or len(metrics) == 0:
        print("[ERROR] results/metrics.json kosong atau formatnya tidak valid.")
        sys.exit(1)

    print("[OK] Tahap 1 (Validate): Semua file inti dan results/metrics.json valid.")

if __name__ == "__main__":
    main()
