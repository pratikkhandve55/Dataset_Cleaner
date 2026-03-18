import pandas as pd


def remove_missing(df: pd.DataFrame) -> pd.DataFrame:
    """
    Drops all rows that contain at least one missing value.
    Returns a new cleaned DataFrame.
    """
    return df.dropna().reset_index(drop=True)


def fill_missing(df: pd.DataFrame, strategy: str = "mean") -> pd.DataFrame:
    """
    Fills missing values based on the chosen strategy.

    Strategies:
      - "mean"   : fill numeric columns with column mean
      - "median" : fill numeric columns with column median
      - "mode"   : fill all columns with column mode (most frequent value)
      - "zero"   : fill numeric columns with 0
      - "unknown": fill non-numeric (object) columns with the string "Unknown"
                   and numeric columns with 0
    """
    df = df.copy()

    numeric_cols = df.select_dtypes(include="number").columns
    text_cols = df.select_dtypes(include="object").columns

    if strategy == "mean":
        for col in numeric_cols:
            df[col] = df[col].fillna(df[col].mean())

    elif strategy == "median":
        for col in numeric_cols:
            df[col] = df[col].fillna(df[col].median())

    elif strategy == "mode":
        for col in df.columns:
            if not df[col].mode().empty:
                df[col] = df[col].fillna(df[col].mode()[0])

    elif strategy == "zero":
        for col in numeric_cols:
            df[col] = df[col].fillna(0)

    elif strategy == "unknown":
        for col in text_cols:
            df[col] = df[col].fillna("Unknown")
        for col in numeric_cols:
            df[col] = df[col].fillna(0)

    return df


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """
    Removes fully duplicate rows, keeping the first occurrence.
    Returns a new cleaned DataFrame.
    """
    return df.drop_duplicates().reset_index(drop=True)