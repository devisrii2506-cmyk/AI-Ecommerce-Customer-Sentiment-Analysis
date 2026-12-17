
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="E-Commerce Sentiment Dashboard",
    page_icon="🛍️",
    layout="wide"
)

st.title(" E-Commerce Customer Sentiment Analysis")
st.write("Explore customer reviews, ratings and satisfaction patterns.")

uploaded_file = st.file_uploader(
    "Upload your analysed CSV file",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    if "Sentiment" not in df.columns and "Rating" in df.columns:
        def get_sentiment(rating):
            if rating <= 2:
                return "Negative"
            elif rating == 3:
                return "Neutral"
            return "Positive"

        df["Sentiment"] = df["Rating"].apply(get_sentiment)

    if "Sentiment" not in df.columns:
        st.error("CSV must contain a Sentiment or Rating column.")
        st.stop()

    df["Sentiment"] = df["Sentiment"].astype(str)

    st.success("Dataset uploaded successfully!")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Reviews", len(df))
    col2.metric(
        "Positive Reviews",
        int((df["Sentiment"].str.lower() == "positive").sum())
    )
    col3.metric(
        "Negative Reviews",
        int((df["Sentiment"].str.lower() == "negative").sum())
    )

    st.subheader("Customer Sentiment Distribution")

    sentiment_counts = (
        df["Sentiment"].value_counts()
        .reset_index()
    )
    sentiment_counts.columns = ["Sentiment", "Count"]

    fig = px.pie(
        sentiment_counts,
        names="Sentiment",
        values="Count",
        hole=0.4,
        title="Positive, Negative and Neutral Reviews"
    )
    st.plotly_chart(fig, use_container_width=True)

    if "Rating" in df.columns:
        st.subheader("Customer Rating Distribution")

        rating_counts = (
            df["Rating"].value_counts()
            .sort_index()
            .reset_index()
        )
        rating_counts.columns = ["Rating", "Count"]

        fig2 = px.bar(
            rating_counts,
            x="Rating",
            y="Count",
            title="Number of Reviews by Rating"
        )
        st.plotly_chart(fig2, use_container_width=True)

    if "Department Name" in df.columns:
        st.subheader("Department-wise Sentiment")

        department_data = (
            df.groupby(["Department Name", "Sentiment"])
            .size()
            .reset_index(name="Count")
        )

        fig3 = px.bar(
            department_data,
            x="Department Name",
            y="Count",
            color="Sentiment",
            barmode="group",
            title="Customer Sentiment by Department"
        )
        st.plotly_chart(fig3, use_container_width=True)

    st.subheader("Customer Review Data")
    st.dataframe(df.head(100), use_container_width=True)

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download analysed data",
        data=csv_data,
        file_name="analysed_ecommerce_reviews.csv",
        mime="text/csv"
    )

else:
    st.info("Please upload your analysed customer reviews CSV file.")
