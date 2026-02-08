# ML Lending

Binarna klasyfikacja kredytów na podstawie danych z Lending Club. Model przewiduje, czy kredyt zostanie spłacony (**Fully Paid**) czy niespłacony (**Charged Off**).

## Struktura projektu

- **`src/load_to_parquet.py`** - Skrypt do pobrania i wczytania danych
- **`src/eda/`** - Analiza danych (EDA)
  - `1_class_balance.ipynb` - Analiza balansu klas
  - `2_time_analysis.ipynb` - Analiza zmian w czasie
  - `3_data_leakage.ipynb` - Sprawdzenie wycieku danych
  - `4_corr_heatmap.ipynb` - Mapa korelacji
- **`src/training/`** - Trening modeli
  - `1_baseline.ipynb` - Model baseline
  - `2_models_comparison.ipynb` - Porównanie modeli
  - `3_feature_eng.ipynb` - Inżynieria cech
  - `4_nlp_feature.ipynb` - Cechy z NLP
  - `5_optimization.ipynb` - Optymalizacja modelu
  - `6_interpretation.ipynb` - Interpretacja wyników

## Setup

Projekt używa narzędzia `uv` do zarządzania zależnościami. Aby zainstalować wymagane pakiety:

```bash
uv sync
```

## Pobieranie danych

Aby pobrać i przygotować dane, uruchom:

```bash
uv run src/load_to_parquet.py
```

Lub:

```bash
python src/load_to_parquet.py
```