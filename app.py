import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px


# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------


st.set_page_config(
    page_title="Media Growth Intelligence",
    page_icon="📊",
    layout="wide"
)


# ----------------------------------
# APPLICATION HEADER
# ----------------------------------


st.title("AI-Powered Media Growth Intelligence")


st.caption(
    "Advertiser Retention | Supplier Expansion | "
    "Predictive Intelligence"
)


# ----------------------------------
# SIDEBAR NAVIGATION
# ----------------------------------


st.sidebar.title("Growth Intelligence")


page = st.sidebar.radio(
    "Select Module",
    [
        "Executive Dashboard",
        "Churn Intelligence",
        "Supplier Growth",
        "Revenue Forecasting",
        "JBP Generator"
    ]
)


st.sidebar.divider()

uploaded_file = st.sidebar.file_uploader(
    "Upload Advertiser Performance Data",
    type=["csv", "xlsx"],
    help="Upload a CSV or Excel file containing advertiser data"
)


# ----------------------------------
# DEMO DATA
# ----------------------------------


if uploaded_file is not None:
    try:
        if uploaded_file.name.lower().endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(
                uploaded_file,
                engine="openpyxl"
            )


        st.sidebar.success(
            f"File loaded: {uploaded_file.name}"
        )


    except Exception as error:
        st.error(f"Unable to read file: {error}")
        st.stop()


else:


    df = pd.DataFrame({
        "Advertiser": [
            "Retail Alpha",
            "Brand Beta",
            "Supplier Gamma",
            "Retail Delta",
            "Brand Echo"
        ],
        "Previous_Spend": [
            25000, 18000, 12000, 30000, 15000
