# Sentinel

Sentinel is a lightweight Python tool that audits datasets for the most
common data quality issues that silently degrade ML model performance.

Before you train, Sentinel checks your data for missing values that bias
learning, class imbalance that skews predictions, and outliers that distort
decision boundaries — printing a clean health report straight to your terminal.

Built as part of a practical ML safety toolkit, Sentinel is the first thing
you run on any new dataset. Think of it as a pre-flight check before your
model leaves the ground.

---

## Quickstart
```bash
git clone https://github.com/yourusername/sentinel.git
cd sentinel
python checker.py
```

No dependencies beyond the Python standard library for the core tool.
Optional: `pip install pandas` for CSV export mode.

---

## Example output
```
============================
  SENTINEL — HEALTH REPORT
  titanic.csv | 891 rows, 12 cols
============================

MISSING VALUES
  Age          177 / 891   (19.9%)  ⚠
  Cabin        687 / 891   (77.1%)  ✗
  Embarked       2 / 891    (0.2%)  ✓

CLASS BALANCE  →  Survived
  0 (died)     549  (61.6%)
  1 (survived) 342  (38.4%)
  Imbalance ratio: 1.6 : 1  ⚠

OUTLIERS (IQR method)
  Fare:  116 outliers detected
  Age:    11 outliers detected
============================
```

---

## Configuration

Edit `config.py` to point at your own dataset and tune the thresholds:

| Setting | Default | Description |
|---|---|---|
| `DATA_PATH` | `titanic.csv` | Path to your CSV file |
| `MISSING_THRESHOLD` | `0.05` | Flag columns with >5% missing |
| `IMBALANCE_THRESHOLD` | `1.5` | Flag if majority class is 1.5× the minority |
| `IQR_MULTIPLIER` | `1.5` | Outlier sensitivity (lower = stricter) |
| `TARGET_COLUMN` | `Survived` | Column to check for class imbalance |
| `NUMERIC_COLUMNS` | `[Age, Fare, ...]` | Columns to run outlier detection on |

---

## Why data quality matters for AI safety

Poor data quality is one of the most common causes of silent model failure.
A model trained on imbalanced data learns to ignore minority classes.
Missing values introduce systematic bias when imputed carelessly.
Outliers can dominate gradient updates and warp decision boundaries.

Sentinel makes these issues visible before they become invisible problems
inside a deployed model.

---

## Roadmap

- [ ] Duplicate row detection
- [ ] Correlation heatmap export
- [ ] Support for JSON and Parquet formats
- [ ] HTML report output

---

## License

MIT
