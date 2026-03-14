# sentinel configuration

DATA_PATH = "titanic.csv"

# missing values: flag column if % missing exceeds this
MISSING_THRESHOLD = 0.05  # 5%

# class imbalance: flag if majority class exceeds this ratio
IMBALANCE_THRESHOLD = 1.5  # 1.5 : 1

# outliers: IQR multiplier (standard = 1.5, stricter = 1.0)
IQR_MULTIPLIER = 1.5

# which column is the target label (for imbalance check)
TARGET_COLUMN = "Survived"

# columns to run outlier detection on
NUMERIC_COLUMNS = ["Age", "Fare", "SibSp", "Parch"]
