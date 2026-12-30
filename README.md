# Klasifikasi Kanker Paru dengan C-Swin

[![Reproduce](https://github.com/DinaaaAmaliahhhh/CSwin-Lung_Cancer_Classification/actions/workflows/reproduce.yml/badge.svg)](https://github.com/DinaaaAmaliahhhh/CSwin-Lung_Cancer_Classification/actions/workflows/reproduce.yml)


Implementasi reproduksibel dari penelitian Yousafzai et al. (2026) yang mengintegrasikan *Convolutional Neural Network* (**VGG16**) dan *Improved Swin Transformer* (**C-Swin**) untuk klasifikasi citra CT-scan kanker paru ke dalam 3 kelas (**Benign**, **Malignant**, dan **Normal**).

Proyek ini memisahkan tahap *training* berbasis GPU (dijalankan di Google Colab menggunakan dataset publik Kaggle) dari tahap evaluasi dan pelaporan berbasis CPU (direproduksi secara lokal maupun otomatis melalui GitHub Actions menggunakan Pixi dan Quarto dari artefak metrik ringan yang tersimpan di repositori).

Author: Dina Amaliah (GitHub: [@DinaaaAmaliahhhh](https://github.com/DinaaaAmaliahhhh))

## Publikasi

Yousafzai SN, Nasir IM, Mansour S, Negm N, Alhashmi AA, Alharbi MA, Kim E (2026). A hybrid deep learning approach integrating CNN and transformer for lung cancer classification using CT scans. *Scientific Reports* 16:15420. [https://doi.org/10.1038/s41598-026-41161-7](https://doi.org/10.1038/s41598-026-41161-7). Original code: [https://github.com/Samia-Nawaz/c-swin-for-lung-cancer-calssification](https://github.com/Samia-Nawaz/c-swin-for-lung-cancer-calssification)

## Alur Reproduksi (Two-Stage Reproducibility)

Karena pelatihan model *deep learning* (VGG16 + C-Swin Transformer, 100 *epochs*) membutuhkan GPU, repositori ini memisahkan proses menjadi dua tahap utama:

1. **Training GPU (Google Colab):** Pelatihan penuh model dari dataset publik Kaggle (*IQ-OTH/NCCD Lung Cancer Dataset Augmented*) dijalankan melalui `notebooks/c_swin_colab_training.ipynb` dan menyimpan metrik ringkasan ke `results/metrics.json`.
2. **Reproduksi Evaluasi & Pelaporan CPU (Lokal / GitHub Actions):** Cukup jalankan satu perintah `pixi run reproduce`, yang mengeksekusi 4 tahap otomatis secara berurutan:
   - **Tahap 1 — `validate` (`scripts/01_validate.py`):** Memverifikasi keberadaan file konfigurasi (`config.yaml`) dan integritas `results/metrics.json`.
   - **Tahap 2 — `evaluate` (`scripts/evaluate_and_plot.py`):** Menghasilkan ulang tabel metrik klasifikasi (`results/classification_report.csv`) dan grafik evaluasi di `reports/figures/`.
   - **Tahap 3 — `test` (`scripts/03_self_test.py`):** Menjalankan *self-test* otomatis untuk memastikan tabel CSV dan seluruh grafik `.png` terbentuk dengan benar.
   - **Tahap 4 — `report` (`quarto render reports/report.qmd`):** Merender laporan akhir interaktif ke `reports/report.html`.

## Struktur Repositori

| Path | Isi |
| :--- | :--- |
| `config.yaml` | Konfigurasi terpusat (*random seed*, ukuran citra 112×112, *batch size*, *epochs*) |
| `pixi.toml`, `pixi.lock` | Manajemen *environment* terkunci dan definisi *task* pipeline |
| `notebooks/c_swin_colab_training.ipynb` | Kode *training* GPU Google Colab (bersih tanpa output) |
| `scripts/01_validate.py` | Validasi file inti dan integritas `results/metrics.json` |
| `scripts/evaluate_and_plot.py` | Skrip evaluasi metrik dan pembuatan grafik visualisasi |
| `scripts/03_self_test.py` | *Unit test* otomatis untuk memverifikasi output CSV dan grafik |
| `results/` | Metrik ringkasan (`metrics.json`) dan tabel klasifikasi (`classification_report.csv`) |
| `reports/` | Sumber laporan Quarto (`report.qmd`), grafik (`figures/`), dan hasil `report.html` |
| `.github/workflows/` | Alur CI GitHub Actions untuk uji reproduksi otomatis pada setiap *push* |


## Cara Mereproduksi Hasil

Persyaratan: [Pixi](https://pixi.sh/) dan koneksi internet, pada Linux (`linux-64`), WSL2 Ubuntu, atau macOS. Tidak diperlukan instalasi tambahan maupun GPU lokal untuk mereproduksi tabel evaluasi, grafik, dan laporan akhir.

```bash
git clone https://github.com/DinaaaAmaliahhhh/CSwin-Lung_Cancer_Classification.git
cd CSwin-Lung_Cancer_Classification
pixi run reproduce
```

`pixi run reproduce` akan menginstal versi perangkat lunak yang terkunci di `pixi.lock`, lalu menjalankan seluruh pipeline 4 tahap hingga menghasilkan laporan `reports/report.html` melalui Quarto. GitHub Actions juga menjalankan perintah yang sama secara otomatis pada setiap *push* dan *pull request*.

Perintah lain yang tersedia (`pixi task list` untuk melihat semua):

| Perintah | Fungsi |
| :--- | :--- |
| `pixi run validate` | Memverifikasi kelengkapan file inti dan validitas `results/metrics.json` |
| `pixi run evaluate` | Menjalankan `scripts/evaluate_and_plot.py` untuk membuat `results/classification_report.csv` dan grafik di `reports/figures/` |
| `pixi run test` | Menjalankan `scripts/03_self_test.py` untuk memvalidasi output CSV dan grafik |
| `pixi run report` | Merender `reports/report.qmd` menjadi `reports/report.html` menggunakan Quarto |


## Hardware

Any recent laptop or desktop can run the evaluation and reporting pipeline. No GPU is required locally; model training (`notebooks/c_swin_colab_training.ipynb`) was performed on Google Colab with a GPU, while `pixi run reproduce` runs purely on CPU in less than a minute once the Pixi environment is installed.
    
## Outputs

| Path | Isi |
| :--- | :--- |
| `reports/report.html` | Laporan Quarto hasil render: ringkasan metrik, tabel klasifikasi, grafik evaluasi, dan versi perangkat lunak |
| `results/classification_report.csv` | Metrik evaluasi uji per kelas (*precision*, *recall*, *f1-score*, *support*) |
| `results/metrics.json` | Metadata dan ringkasan metrik yang disimpan dari proses *training* di Google Colab |
| `reports/figures/` | Grafik dan visualisasi hasil evaluasi |

## Data

**Dataset (publik, Kaggle).** *Augmented IQ-OTH/NCCD Lung Cancer CT-Scan Dataset* (`subhajeetdas/iq-othnccd-lung-cancer-dataset-augmented`), yang terdiri dari tiga kelas: `Benign cases`, `Malignant cases`, dan `Normal cases`. Citra CT-scan mentah tidak disimpan di repositori ini agar ukurannya tetap ringan; citra diunduh langsung di dalam `notebooks/c_swin_colab_training.ipynb` menggunakan `kagglehub`.

**Konfigurasi eksperimen.** *Hyperparameter* dan *path* didefinisikan di `config.yaml` (*seed* `42`, ukuran citra `112 × 112`, *batch size* `32`, `100` *epochs*, *learning rate* `0.001`, rasio pembagian data `0.7 / 0.1 / 0.2`).

**Data availability statement.** The CT-scan dataset used in this reproduction is publicly available via Kaggle ([`subhajeetdas/iq-othnccd-lung-cancer-dataset-augmented`](https://www.kaggle.com/datasets/subhajeetdas/iq-othnccd-lung-cancer-dataset-augmented)). The training notebook, evaluation scripts, environment lockfile, and lightweight evaluation artifacts are available at [https://github.com/DinaaaAmaliahhhh/CSwin-Lung_Cancer_Classification](https://github.com/DinaaaAmaliahhhh/CSwin-Lung_Cancer_Classification) (code MIT).

## Repository contents

* `.github/workflows/` — GitHub Actions CI workflow running `pixi run reproduce`
* `data/` — Placeholder folder for local data (raw Kaggle images are not committed)
* `notebooks/` — Google Colab GPU training notebook (`c_swin_colab_training.ipynb`)
* `scripts/` — CPU-based evaluation and plotting script (`evaluate_and_plot.py`)
* `results/` — Saved metrics (`metrics.json`) and generated classification report (`classification_report.csv`)
* `reports/` — Literate Quarto report template (`report.qmd`), generated figures, and rendered HTML report
* `config.yaml`, `pixi.toml`, `pixi.lock` — Configuration and locked software environment (Python 3.12, Jupyter, Quarto)

## Cite

See `CITATION.cff` (GitHub: "Cite this repository"). Please also cite the original paper by Yousafzai et al. (2026).

## License

Code: MIT (`LICENSE`). Please refer to the original Kaggle dataset page for the dataset's terms of use.

## Contact

Questions and problems: open an issue on GitHub at [https://github.com/DinaaaAmaliahhhh/CSwin-Lung_Cancer_Classification/issues](https://github.com/DinaaaAmaliahhhh/CSwin-Lung_Cancer_Classification/issues).
