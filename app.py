
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="ShopSense AI",
    page_icon="🛍️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background-color: #f4f6fb;
}
h1, h2, h3 {
    color: #172554;
}
div[data-testid="stMetric"] {
    background: white;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}
section[data-testid="stSidebar"] {
    background-color: #172554;
}
section[data-testid="stSidebar"] * {
    color: white;
}
</style>
""", unsafe_allow_html=True)

st.title("🛍️ ShopSense AI")
st.caption("Customer Intelligence & Sentiment Analytics")
st.divider()

with st.sidebar:
    st.header("Project Menu")
    st.write("Upload your customer review dataset.")
    uploaded_file = st.file_uploader(
        "Upload CSV",
        type=["csv"]
    )
    st.info("Powered by Python, NLP and Machine Learning")

if uploaded_file is None:
    st.info("Upload your analysed CSV file using the sidebar.")
    st.stop()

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
    st.error("CSV must contain Sentiment or Rating.")
    st.stop()

df["Sentiment"] = df["Sentiment"].astype(str).str.title()

st.subheader("Dashboard Overview")

positive = (df["Sentiment"] == "Positive").sum()
negative = (df["Sentiment"] == "Negative").sum()
neutral = (df["Sentiment"] == "Neutral").sum()

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Reviews", f"{len(df):,}")
c2.metric("Positive Reviews", f"{positive:,}")
c3.metric("Negative Reviews", f"{negative:,}")
c4.metric("Neutral Reviews", f"{neutral:,}")

st.divider()

left, right = st.columns(2)

with left:
    st.subheader("Sentiment Distribution")
    sentiment_data = (
        df["Sentiment"].value_counts()
        .rename_axis("Sentiment")
        .reset_index(name="Count")
    )
    fig = px.pie(
        sentiment_data,
        names="Sentiment",
        values="Count",
        hole=0.55,
        color="Sentiment",
        color_discrete_map={
            "Positive": "#16a34a",
            "Negative": "#dc2626",
            "Neutral": "#e5a000"
        }
    )
    st.plotly_chart(fig, use_container_width=True)

with right:
    st.subheader("Customer Ratings")
    if "Rating" in df.columns:
        ratings = (
            df["Rating"].value_counts()
            .sort_index()
            .reset_index()
        )
        ratings.columns = ["Rating", "Count"]
        fig2 = px.bar(
            ratings,
            x="Rating",
            y="Count",
            color="Count",
            color_continuous_scale="Blues"
        )
        st.plotly_chart(fig2, use_container_width=True)
    else:
        st.info("Rating column is unavailable.")

st.divider()

if "Department Name" in df.columns:
    st.subheader("Department-wise Sentiment")
    dept = (
        df.groupby(["Department Name", "Sentiment"])
        .size()
        .reset_index(name="Count")
    )
    fig3 = px.bar(
        dept,
        x="Department Name",
        y="Count",
        color="Sentiment",
        barmode="group",
        color_discrete_map={
            "Positive": "#16a34a",
            "Negative": "#dc2626",
            "Neutral": "#e5a000"
        }
    )
    st.plotly_chart(fig3, use_container_width=True)

st.divider()
st.subheader("Customer Review Details")
st.dataframe(df.head(100), use_container_width=True)

st.download_button(
    "Download Analysis CSV",
    df.to_csv(index=False).encode("utf-8"),
    "customer_sentiment_analysis.csv",
    "text/csv"
)

st.caption("ShopSense AI | E-Commerce Customer Analytics")
