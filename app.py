import streamlit as st
import pandas as pd

# PAGE CONFIG
st.set_page_config(
    page_title="Smart Data Cleaning Utility",
    page_icon="📊",
    layout="wide"
)

# CUSTOM CSS
st.markdown("""
    <style>

    .main {
        background-color: #0e1117;
        color: white;
    }

    h1 {
        color: #4CAF50;
        text-align: center;
    }

    .stButton>button {
        background-color: #4CAF50;
        color: white;
        border-radius: 10px;
        height: 3em;
        width: 100%;
    }

    .stDownloadButton>button {
        background-color: #2196F3;
        color: white;
        border-radius: 10px;
        height: 3em;
        width: 100%;
    }

    </style>
""", unsafe_allow_html=True)

# TITLE
st.title("📊 Smart Data Cleaning Utility")

st.write(
    "Upload a messy CSV dataset and automatically clean missing values, duplicates, and formatting issues."
)

# SIDEBAR
st.sidebar.header("About")

st.sidebar.write("""
This project performs:
- Missing value handling
- Duplicate removal
- Column standardization
- CSV cleaning
""")

# FILE UPLOAD
uploaded_file = st.file_uploader(
    "Upload CSV File",
    type=["csv"]
)

# PROCESS FILE
if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    st.subheader("Original Dataset")

    st.dataframe(df, use_container_width=True)

    # Clean column names
    df.columns = (
        df.columns
        .str.strip()
        .str.lower()
        .str.replace(" ", "_")
    )

    # Remove duplicates
    duplicates_removed = df.duplicated().sum()

    df = df.drop_duplicates()

    # Missing values
    missing_values = df.isnull().sum().sum()

    # Fill missing values
    df = df.fillna("Unknown")

    st.subheader("Cleaned Dataset")

    st.dataframe(df, use_container_width=True)

    # METRICS
    col1, col2 = st.columns(2)

    col1.metric(
        "Duplicates Removed",
        duplicates_removed
    )

    col2.metric(
        "Missing Values Handled",
        missing_values
    )

    # DOWNLOAD BUTTON
    csv = df.to_csv(index=False)

    st.download_button(
        label="Download Cleaned CSV",
        data=csv,
        file_name="cleaned_data.csv",
        mime="text/csv"
    )

    st.success("Dataset cleaned successfully!")