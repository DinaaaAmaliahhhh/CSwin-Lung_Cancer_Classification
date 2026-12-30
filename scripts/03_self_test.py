import csv
import sys
from pathlib import Path

def main():
    csv_path = Path("results/classification_report.csv")
    fig_dir = Path("reports/figures")

    # Test 1: File CSV ada dan tidak kosong
    assert csv_path.exists(), "results/classification_report.csv tidak ditemukan!"
    with open(csv_path, "r", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    assert len(rows) > 1, "results/classification_report.csv tidak memiliki baris data!"

    # Test 2: Folder figures ada dan berisi minimal 1 file PNG tidak kosong
    assert fig_dir.exists(), "Folder reports/figures/ tidak ditemukan!"
    png_files = list(fig_dir.glob("*.png"))
    assert len(png_files) > 0, "Tidak ada file grafik .png di reports/figures/!"
    for png in png_files:
        assert png.stat().st_size > 0, f"File grafik kosong: {png}"

    print(f"[OK] Tahap 3 (Self-Test): CSV valid ({len(rows)-1} baris) & {len(png_files)} grafik PNG terverifikasi.")

if __name__ == "__main__":
    main()
