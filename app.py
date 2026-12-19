
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="ShopSense AI",
    page_icon="🛍️",
    layout="wide"
)

# DARK THEME DESIGN

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #080d1c, #111a30);
    color: #ffffff;
}

[data-testid="stSidebar"] {
    background: #10182b;
}

.stApp p,
.stApp label,
.stApp span,
.stApp div,
.stApp h1,
.stApp h2,
.stApp h3 {
    color: #f1f5f9;
}

.stTextInput input,
.stTextArea textarea,
.stSelectbox div,
.stFileUploader,
[data-testid="stFileUploader"] {
    color: #ffffff !important;
}

[data-testid="stFileUploader"] section {
    background: #1b2942;
    border: 1px solid #64748b;
}

.stButton button {
    background: #7047eb;
    color: white !important;
    border: none;
    border-radius: 10px;
}

.stButton button:hover {
    background: #8b5cf6;
    color: white !important;
}

[data-testid="stMetric"] {
    background: #17243b;
    padding: 15px;
    border-radius: 12px;
}

[data-testid="stDataFrame"] {
    background: #17243b;
}

.hero {
    background: linear-gradient(120deg, #18264a, #30205a);
    padding: 30px;
    border-radius: 18px;
    border: 1px solid #5947a5;
    margin-bottom: 25px;
}

.metric-card {
    background: #17243b;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #344565;
    text-align: center;
}

.metric-value {
    font-size: 30px;
    font-weight: bold;
    color: #5eead4 !important;
}

.metric-label {
    color: #b7c5dc !important;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)


# HEADER
st.markdown("""
<div class="hero">
<h1>🛍️ ShopSense AI</h1>
<p>Customer Intelligence & Sentiment Analytics</p>
<p>Understand customer opinions. Discover business insights.</p>
</div>
""", unsafe_allow_html=True)

# SIDEBAR
st.sidebar.title("⚙️ Dashboard Controls")
st.sidebar.write("Upload your analysed customer review dataset.")

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV file",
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
        st.error("Your CSV must contain Sentiment or Rating.")
        st.stop()

    df["Sentiment"] = df["Sentiment"].astype(str).str.title()

    st.success("Dataset uploaded successfully!")

    # METRICS
    total = len(df)
    positive = (df["Sentiment"] == "Positive").sum()
    negative = (df["Sentiment"] == "Negative").sum()
    neutral = (df["Sentiment"] == "Neutral").sum()

    st.subheader("📊 Business Overview")

    c1, c2, c3, c4 = st.columns(4)

    metrics = [
        (c1, "Total Reviews", total),
        (c2, "Positive Reviews", positive),
        (c3, "Negative Reviews", negative),
        (c4, "Neutral Reviews", neutral)
    ]

    for col, label, value in metrics:
        col.markdown(
            f'<div class="metric-card">'
            f'<div class="metric-label">{label}</div>'
            f'<div class="metric-value">{value:,}</div>'
            f'</div>',
            unsafe_allow_html=True
        )

    # CHART THEME
    chart_template = "plotly_dark"

    left, right = st.columns(2)

    with left:
        st.subheader("💜 Sentiment Distribution")
        sentiment_data = df["Sentiment"].value_counts().reset_index()
        sentiment_data.columns = ["Sentiment", "Count"]

        fig = px.pie(
            sentiment_data,
            names="Sentiment",
            values="Count",
            hole=0.55,
            color="Sentiment",
            color_discrete_map={
                "Positive": "#22d3a6",
                "Negative": "#fb7185",
                "Neutral": "#a78bfa"
            },
            template=chart_template
        )
        fig.update_layout(paper_bgcolor="rgba(0,0,0,0)",
                          plot_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, use_container_width=True)

    with right:
        if "Rating" in df.columns:
            st.subheader("⭐ Customer Ratings")
            fig2 = px.histogram(
                df,
                x="Rating",
                color_discrete_sequence=["#38bdf8"],
                template=chart_template
            )
            fig2.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)"
            )
            st.plotly_chart(fig2, use_container_width=True)

    if "Department Name" in df.columns:
        st.subheader("🏬 Department-wise Sentiment")
        department_data = (
            df.groupby(["Department Name", "Sentiment"])
            .size().reset_index(name="Count")
        )

        fig3 = px.bar(
            department_data,
            x="Department Name",
            y="Count",
            color="Sentiment",
            barmode="group",
            color_discrete_map={
                "Positive": "#22d3a6",
                "Negative": "#fb7185",
                "Neutral": "#a78bfa"
            },
            template=chart_template
        )
        fig3.update_layout(
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)"
        )
        st.plotly_chart(fig3, use_container_width=True)

    st.subheader("📝 Customer Reviews")
    st.dataframe(df.head(100), use_container_width=True)

    csv_data = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇️ Download Analysed Dataset",
        data=csv_data,
        file_name="analysed_ecommerce_reviews.csv",
        mime="text/csv"
    )

else:
    st.info("👈 Upload your analysed CSV file using the sidebar.")
