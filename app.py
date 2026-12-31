
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Sales CSV Data Cleaner",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Sales CSV Data Cleaner")
st.caption("Upload, Clean, Analyze and Download your data")

st.sidebar.header("⚙️ Cleaning Options")

duplicates = st.sidebar.checkbox(
    "Remove Duplicate Rows", value=True
)

missing = st.sidebar.checkbox(
    "Remove Missing Values", value=True
)

file = st.file_uploader(
    "Upload your CSV file", type=["csv"]
)

if file is not None:
    try:
        df = pd.read_csv(file)

        st.subheader("📋 Original Data")
        st.dataframe(df, use_container_width=True)

        clean = df.copy()

        if duplicates:
            clean = clean.drop_duplicates()

        if "Amount" in clean.columns:
            clean["Amount"] = pd.to_numeric(
                clean["Amount"], errors="coerce"
            )

        if missing:
            clean = clean.dropna()

        if st.button("🚀 Clean Data", type="primary"):
            st.session_state["cleaned"] = True

        if st.session_state.get("cleaned", False):
            st.success("Data processed successfully!")

            st.subheader("📊 Data Summary")

            a, b, c, d = st.columns(4)

            a.metric("Original Rows", len(df))
            b.metric("Cleaned Rows", len(clean))
            c.metric("Rows Removed", len(df) - len(clean))
            d.metric("Missing Values Left", int(clean.isna().sum().sum()))

            st.subheader("✅ Cleaned Data")
            st.dataframe(clean, use_container_width=True)

            if {"Category", "Amount"}.issubset(clean.columns):
                sales = clean.groupby("Category", as_index=False)["Amount"].sum()

                st.subheader("📈 Sales Dashboard")

                x, y = st.columns(2)

                with x:
                    fig = px.bar(
                        sales,
                        x="Category",
                        y="Amount",
                        color="Category",
                        title="Sales by Category"
                    )
                    st.plotly_chart(fig, use_container_width=True)

                with y:
                    if (sales["Amount"] >= 0).all() and sales["Amount"].sum() > 0:
                        fig = px.pie(
                            sales,
                            names="Category",
                            values="Amount",
                            title="Category Distribution"
                        )
                        st.plotly_chart(fig, use_container_width=True)

            st.download_button(
                "⬇️ Download Cleaned CSV",
                clean.to_csv(index=False),
                "cleaned_sales_data.csv",
                "text/csv"
            )

    except Exception as e:
        st.error(f"Unable to process CSV: {e}")

else:
    st.info("Please upload a CSV file to get started.")

st.divider()
st.caption("Developed by Priyanshi Sharma | Python Data Engineering Project")

