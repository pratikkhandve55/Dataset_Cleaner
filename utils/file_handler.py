import pandas as pd
import io


def load_file(uploaded_file) -> pd.DataFrame:
    """
    Reads an uploaded CSV or Excel file and returns a pandas DataFrame.
    Works with Streamlit's UploadedFile object.

    Raises:
        ValueError: if the file type is not supported.
    """
    filename = uploaded_file.name.lower()

    if filename.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    elif filename.endswith(".xlsx"):
        df = pd.read_excel(uploaded_file, engine="openpyxl")
    elif filename.endswith(".xls"):
        df = pd.read_excel(uploaded_file, engine="xlrd")
    else:
        raise ValueError(f"Unsupported file type: '{uploaded_file.name}'. Please upload a CSV or Excel file.")

    return df


def convert_to_csv(df: pd.DataFrame) -> bytes:
    """
    Converts a DataFrame to CSV bytes for Streamlit's download button.
    """
    return df.to_csv(index=False).encode("utf-8")


def convert_to_excel(df: pd.DataFrame) -> bytes:
    """
    Converts a DataFrame to Excel bytes for Streamlit's download button.
    """
    buffer = io.BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Cleaned Data")
    return buffer.getvalue()