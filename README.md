# Lung Cancer Classification with C-Swin

[![Reproduce](https://github.com/DinaaaAmaliahhhh/CSwin-Lung_Cancer_Classification/actions/workflows/reproduce.yml/badge.svg)](https://github.com/DinaaaAmaliahhhh/CSwin-Lung_Cancer_Classification/actions/workflows/reproduce.yml)


A reproducible rebuild of **Yousafzai et al. (2026)** integrating a Convolutional Neural Network (**VGG16**) and an **Improved Swin Transformer (C-Swin)** for 3-class lung cancer CT-scan classification (*Benign*, *Malignant*, and *Normal*).

This project separates **GPU training** (executed in Google Colab using a public Kaggle dataset) from **CPU evaluation and reporting** (reproduced locally or via GitHub Actions using **Pixi** and **Quarto** from lightweight prediction/metric artifacts stored in the repository).

Author: Dina Amaliah (GitHub: [@DinaaaAmaliahhhh](https://github.com/DinaaaAmaliahhhh))

## Publication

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


## Reproduce the results

Requirements: [Pixi](https://pixi.sh/) and an internet connection, on Linux (`linux-64`), WSL2 Ubuntu, or macOS. No other installation or local GPU is needed to reproduce the evaluation tables, figures, and final report.

```bash
git clone [https://github.com/DinaaaAmaliahhhh/CSwin-Lung_Cancer_Classification.git](https://github.com/DinaaaAmaliahhhh/CSwin-Lung_Cancer_Classification.git)
cd CSwin-Lung_Cancer_Classification
pixi run reproduce
```

`pixi run reproduce` installs the exact software versions in `pixi.lock`, runs `scripts/evaluate_and_plot.py` to generate evaluation tables and figures, and renders the report `reports/report.html` via Quarto. A GitHub Action runs the same command on every push and pull request.

Other entry points (`pixi task list` shows all):

| Command | What it does |
| :--- | :--- |
| `pixi run evaluate` | Runs `scripts/evaluate_and_plot.py` to generate `results/classification_report.csv` and figures in `reports/figures/` |
| `pixi run report` | Renders `reports/report.qmd` into `reports/report.html` using Quarto and Jupyter |

## Hardware

Any recent laptop or desktop can run the evaluation and reporting pipeline. No GPU is required locally; model training (`notebooks/c_swin_colab_training.ipynb`) was performed on Google Colab with a GPU, while `pixi run reproduce` runs purely on CPU in less than a minute once the Pixi environment is installed.

## Outputs

| Path | Content |
| :--- | :--- |
| `reports/report.html` | The rendered Quarto report: metrics summary, classification table, figures, and software versions |
| `results/classification_report.csv` | Per-class test evaluation metrics (precision, recall, f1-score, support) |
| `results/metrics.json` | Summary metadata and metrics saved from the Google Colab training run |
| `reports/figures/` | Generated evaluation figures and plots |

## Data

**Dataset (public, Kaggle).** Augmented IQ-OTH/NCCD lung cancer CT-scan dataset (`subhajeetdas/iq-othnccd-lung-cancer-dataset-augmented`), containing three classes: `Benign cases`, `Malignant cases`, and `Normal cases`. Raw CT images are not stored in this repository to keep it lightweight; they are downloaded directly inside `notebooks/c_swin_colab_training.ipynb` using `kagglehub`.

**Experiment configuration.** Hyperparameters and paths are defined in `config.yaml` (seed `42`, image size `112 × 112`, batch size `32`, `100` epochs, learning rate `0.001`, split ratio `0.7 / 0.1 / 0.2`).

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
