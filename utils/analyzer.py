import pandas as pd


def get_missing_info(df: pd.DataFrame) -> pd.DataFrame:
    """
    Returns a summary DataFrame showing missing value stats per column.
    Columns: Column Name, Missing Count, Missing (%)
    Only returns columns that have at least one missing value.
    """
    total = len(df)
    missing_count = df.isnull().sum()
    missing_percent = (missing_count / total * 100).round(2)

    summary = pd.DataFrame({
        "Column": missing_count.index,
        "Missing Count": missing_count.values,
        "Missing (%)": missing_percent.values,
        "Data Type": df.dtypes.values
    })

    # Only show columns that have missing values
    summary = summary[summary["Missing Count"] > 0].reset_index(drop=True)
    return summary


def get_total_missing(df: pd.DataFrame) -> int:
    """Returns total number of missing cells in the dataframe."""
    return int(df.isnull().sum().sum())


def get_duplicate_count(df: pd.DataFrame) -> int:
    """Returns the number of fully duplicate rows."""
    return int(df.duplicated().sum())


def get_basic_stats(df: pd.DataFrame) -> dict:
    """
    Returns basic stats about the dataframe:
    rows, columns, total missing, duplicate rows.
    """
    return {
        "Total Rows": len(df),
        "Total Columns": len(df.columns),
        "Total Missing Values": get_total_missing(df),
        "Duplicate Rows": get_duplicate_count(df),
    }