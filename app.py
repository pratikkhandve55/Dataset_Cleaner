import streamlit as st
import pandas as pd
from utils.file_handler import load_file, convert_to_csv, convert_to_excel
from utils.analyzer import get_missing_info, get_basic_stats, get_duplicate_count
from utils.cleaner import remove_missing, fill_missing, remove_duplicates

# ─── Page Config ────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Data Cleaning App",
    page_icon="🧹",
    layout="wide"
)

# ─── Title ───────────────────────────────────────────────────────────────────
st.title("🧹 Data Cleaning App")
st.markdown("Upload a CSV or Excel file, inspect issues, clean your data, and download the result.")
st.divider()

# ─── Session State Init ──────────────────────────────────────────────────────
# We store the working dataframe in session_state so it persists across button clicks
if "df" not in st.session_state:
    st.session_state.df = None
if "original_df" not in st.session_state:
    st.session_state.original_df = None
if "filename" not in st.session_state:
    st.session_state.filename = ""

# ─── Step 1: File Upload ─────────────────────────────────────────────────────
st.subheader("📁 Step 1: Upload Your File")

uploaded_file = st.file_uploader(
    "Choose a CSV or Excel file",
    type=["csv", "xlsx", "xls"],
    help="Supported formats: .csv, .xlsx, .xls"
)

if uploaded_file is not None:
    try:
        df = load_file(uploaded_file)
        st.session_state.df = df.copy()
        st.session_state.original_df = df.copy()
        st.session_state.filename = uploaded_file.name
        st.success(f"✅ File **{uploaded_file.name}** loaded successfully!")
    except ValueError as e:
        st.error(str(e))

# ─── Main Content (only shows after file upload) ──────────────────────────────
if st.session_state.df is not None:
    df = st.session_state.df

    st.divider()

    # ─── Step 2: Data Overview ─────────────────────────────────────────────
    st.subheader("📊 Step 2: Data Overview")

    stats = get_basic_stats(df)
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Rows", stats["Total Rows"])
    col2.metric("Total Columns", stats["Total Columns"])
    col3.metric("Missing Values", stats["Total Missing Values"])
    col4.metric("Duplicate Rows", stats["Duplicate Rows"])

    st.markdown("#### Preview (first 10 rows)")
    st.dataframe(df.head(10), use_container_width=True)

    st.divider()

    # ─── Step 3: Missing Values ────────────────────────────────────────────
    st.subheader("🔍 Step 3: Missing Values")

    missing_info = get_missing_info(df)

    if missing_info.empty:
        st.success("✅ No missing values found in the dataset!")
    else:
        st.warning(f"⚠️ Found missing values in **{len(missing_info)}** column(s).")
        st.dataframe(missing_info, use_container_width=True)

        st.markdown("#### How would you like to handle missing values?")

        col_a, col_b = st.columns(2)

        with col_a:
            if st.button("🗑️ Remove rows with missing values", use_container_width=True):
                before = len(st.session_state.df)
                st.session_state.df = remove_missing(st.session_state.df)
                after = len(st.session_state.df)
                st.success(f"Removed **{before - after}** rows. Remaining rows: **{after}**")
                st.rerun()

        with col_b:
            strategy = st.selectbox(
                "Fill missing values with:",
                options=["mean", "median", "mode", "zero", "unknown"],
                help=(
                    "mean/median/zero → numeric columns only | "
                    "mode → all columns | "
                    "unknown → text columns get 'Unknown', numeric get 0"
                )
            )
            if st.button("✏️ Fill missing values", use_container_width=True):
                st.session_state.df = fill_missing(st.session_state.df, strategy=strategy)
                st.success(f"Filled missing values using **{strategy}** strategy.")
                st.rerun()

    st.divider()

    # ─── Step 4: Duplicate Rows ────────────────────────────────────────────
    st.subheader("👯 Step 4: Duplicate Rows")

    dup_count = get_duplicate_count(df)

    if dup_count == 0:
        st.success("✅ No duplicate rows found!")
    else:
        st.warning(f"⚠️ Found **{dup_count}** duplicate row(s).")

        # Show the duplicates
        with st.expander("👁️ View duplicate rows"):
            st.dataframe(df[df.duplicated(keep=False)], use_container_width=True)

        if st.button("🗑️ Remove duplicate rows", use_container_width=True):
            before = len(st.session_state.df)
            st.session_state.df = remove_duplicates(st.session_state.df)
            after = len(st.session_state.df)
            st.success(f"Removed **{before - after}** duplicate row(s). Remaining rows: **{after}**")
            st.rerun()

    st.divider()

    # ─── Step 5: Cleaned Data & Download ──────────────────────────────────
    st.subheader("✅ Step 5: Cleaned Data & Download")

    cleaned_df = st.session_state.df
    original_df = st.session_state.original_df

    col_x, col_y, col_z = st.columns(3)
    col_x.metric("Original Rows", len(original_df))
    col_y.metric("Cleaned Rows", len(cleaned_df))
    col_z.metric("Rows Removed", len(original_df) - len(cleaned_df))

    st.markdown("#### Cleaned Data Preview")
    st.dataframe(cleaned_df, use_container_width=True)

    st.markdown("#### Download Cleaned File")
    dl_col1, dl_col2, dl_col3 = st.columns(3)

    base_name = st.session_state.filename.rsplit(".", 1)[0]

    with dl_col1:
        st.download_button(
            label="⬇️ Download as CSV",
            data=convert_to_csv(cleaned_df),
            file_name=f"{base_name}_cleaned.csv",
            mime="text/csv",
            use_container_width=True
        )

    with dl_col2:
        st.download_button(
            label="⬇️ Download as Excel",
            data=convert_to_excel(cleaned_df),
            file_name=f"{base_name}_cleaned.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            use_container_width=True
        )

    with dl_col3:
        if st.button("🔄 Reset to Original Data", use_container_width=True):
            st.session_state.df = st.session_state.original_df.copy()
            st.success("Data reset to original!")
            st.rerun()

else:
    st.info("👆 Please upload a file to get started.")