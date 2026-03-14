import csv
import argparse
import config
def load_data(filepath):
    """Load a CSV file and return headers + rows as a list of dicts."""
    rows = []
    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(row)
    headers = list(rows[0].keys())
    return headers, rows

def check_missing(headers, rows):
    """Count missing values per column."""
    total = len(rows)
    missing = {}
    for col in headers:
        count = sum(1 for row in rows if row[col].strip() == "")
        if count > 0:
            missing[col] = count
    return total, missing

def check_imbalance(rows, target_col):
    """Check class balance on the target column."""
    counts = {}
    for row in rows:
        val = row[target_col]
        counts[val] = counts.get(val, 0) + 1
    return counts

def check_outliers(rows, numeric_cols):
    """Detect outliers using the IQR method."""
    outliers = {}
    for col in numeric_cols:
        values = []
        for row in rows:
            if row[col].strip() != "":
                try:
                    values.append(float(row[col]))
                except ValueError:
                    pass
        values.sort()
        n = len(values)
        q1 = values[n // 4]
        q3 = values[(3 * n) // 4]
        iqr = q3 - q1
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        count = sum(1 for v in values if v < lower or v > upper)
        if count > 0:
            outliers[col] = count
    return outliers

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Sentinel — ML dataset health checker")
    parser.add_argument("--file", type=str, default=config.DATA_PATH, help="Path to CSV file")
    parser.add_argument("--target", type=str, default=config.TARGET_COLUMN, help="Target column for class balance check")
    args = parser.parse_args()

    headers, rows = load_data(args.file)
    print(f"\n============================")
    print(f"  SENTINEL — HEALTH REPORT")
    print(f"  {args.file} | {len(rows)} rows, {len(headers)} cols")
    print(f"============================\n")

    total, missing = check_missing(headers, rows)
    print("MISSING VALUES")
    for col, count in missing.items():
        pct = count / total * 100
        flag = "✗" if pct > 20 else "⚠" if pct > 5 else "✓"
        print(f"  {col:<12} {count:>4} / {total}  ({pct:.1f}%)  {flag}")

    print(f"\nCLASS BALANCE → {args.target}")
    counts = check_imbalance(rows, args.target)
    for val, count in counts.items():
        pct = count / total * 100
        print(f"  {val}   {count}  ({pct:.1f}%)")

    print("\nOUTLIERS (IQR method)")
    outliers = check_outliers(rows, config.NUMERIC_COLUMNS)
    for col, count in outliers.items():
        print(f"  {col:<12} {count:>4} outliers detected")

    print("\n============================")
