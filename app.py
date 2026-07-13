import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(
    page_title="Sales Forecast Dashboard",
    layout="wide"
)

st.title("📈 Sales Forecasting & Demand Intelligence Dashboard")

df = pd.read_csv("train.csv")

st.sidebar.title("Navigation")

option = st.sidebar.selectbox(
    "Choose Analysis",
    [
        "Dataset",
        "Sales Overview",
        "Category Analysis",
        "Region Analysis"
    ]
)

if option == "Dataset":

    st.subheader("Dataset")

    st.dataframe(df.head())

elif option == "Sales Overview":

    sales = df.groupby("Category")["Sales"].sum()

    fig, ax = plt.subplots(figsize=(8,5))

    sns.barplot(
        x=sales.index,
        y=sales.values,
        ax=ax
    )

    ax.set_title("Category Sales")

    st.pyplot(fig)

elif option == "Category Analysis":

    cat = df.groupby("Category")["Sales"].sum()

    st.bar_chart(cat)

elif option == "Region Analysis":

    region = df.groupby("Region")["Sales"].sum()

    st.bar_chart(region)