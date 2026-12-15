
import streamlit as st
import pandas as pd
import numpy as np
import json
import plotly.express as px

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="YouTube Trending Analytics",
    page_icon="▶️",
    layout="wide"
)

# ==========================================
# 2. DATA LOADING
# ==========================================

CSV_PATH = r"D:\AI\data science essentials\data\datasnaek\youtube-new\versions\115\INvideos.csv"

JSON_PATH = r"D:\AI\data science essentials\data\datasnaek\youtube-new\versions\115\IN_category_id.json"


@st.cache_data
def load_data():

    df = pd.read_csv(CSV_PATH)

    with open(JSON_PATH, "r", encoding="utf-8") as file:
        data = json.load(file)

    category_map = {
        int(item["id"]): item["snippet"]["title"]
        for item in data["items"]
    }

    return df, category_map


try:
    df, category_map = load_data()
except Exception as e:
    st.error(f"Dataset loading error: {e}")
    st.stop()


# ==========================================
# 3. DATA CLEANING & FEATURE ENGINEERING
# ==========================================

df = df.drop_duplicates().copy()

df["description_missing"] = df["description"].isnull()
df["description"] = df["description"].fillna("")

# Numeric columns
numeric_cols = ["views", "likes", "dislikes", "comment_count"]

for col in numeric_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Category mapping
df["category_name"] = (
    pd.to_numeric(df["category_id"], errors="coerce")
    .map(category_map)
    .fillna("Unknown")
)

# Date conversion
df["trending_date"] = pd.to_datetime(
    df["trending_date"],
    format="%y.%d.%m",
    errors="coerce"
)

df["publish_time"] = pd.to_datetime(
    df["publish_time"],
    utc=True,
    errors="coerce"
)

# Feature engineering
df["publish_date"] = df["publish_time"].dt.date
df["publish_hour"] = df["publish_time"].dt.hour
df["publish_day"] = df["publish_time"].dt.day_name()

# Engagement rate
df["engagement_rate"] = (
    (
        df["likes"] +
        df["dislikes"] +
        df["comment_count"]
    )
    / df["views"].replace(0, np.nan)
) * 100

# ==========================================
# 4. DASHBOARD HEADER
# ==========================================

st.title("▶️ YouTube Trending Videos Analytics")

st.markdown(
    "### India | Exploratory Data Analysis & Business Insights"
)

st.markdown(
    "Explore trending video patterns, category performance, "
    "channel popularity and audience engagement."
)

st.divider()

# ==========================================
# 5. SIDEBAR FILTERS
# ==========================================

st.sidebar.title("Dashboard Filters")

# Category filter
categories = ["All"] + sorted(
    df["category_name"].dropna().unique().tolist()
)

selected_category = st.sidebar.selectbox(
    "Select Category",
    categories
)

# Channel filter
channels = ["All"] + sorted(
    df["channel_title"].dropna().unique().tolist()
)

selected_channel = st.sidebar.selectbox(
    "Select Channel",
    channels
)

# Date filter
valid_dates = df["trending_date"].dropna()

if not valid_dates.empty:

    min_date = valid_dates.min().date()
    max_date = valid_dates.max().date()

    selected_dates = st.sidebar.date_input(
        "Trending Date Range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

else:
    selected_dates = None

# Apply filters
filtered_df = df.copy()

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["category_name"] == selected_category
    ]

if selected_channel != "All":
    filtered_df = filtered_df[
        filtered_df["channel_title"] == selected_channel
    ]

if selected_dates and len(selected_dates) == 2:

    start_date, end_date = selected_dates

    filtered_df = filtered_df[
        filtered_df["trending_date"].dt.date.between(
            start_date, end_date
        )
    ]

st.sidebar.divider()
st.sidebar.caption("YouTube India Trending Dataset")

# ==========================================
# 6. OVERVIEW - KPI CARDS
# ==========================================

st.header("📊 Dashboard Overview")

total_appearances = len(filtered_df)

total_videos = filtered_df["video_id"].nunique()

total_channels = filtered_df["channel_title"].nunique()

total_categories = filtered_df["category_name"].nunique()

avg_views = filtered_df["views"].mean()

avg_engagement = filtered_df["engagement_rate"].mean()

col1, col2, col3 = st.columns(3)

col1.metric(
    "Trending Appearances",
    f"{total_appearances:,}"
)

col2.metric(
    "Unique Videos",
    f"{total_videos:,}"
)

col3.metric(
    "Total Channels",
    f"{total_channels:,}"
)

col4, col5, col6 = st.columns(3)

col4.metric(
    "Categories",
    f"{total_categories:,}"
)

col5.metric(
    "Average Views",
    f"{avg_views:,.0f}" if pd.notna(avg_views) else "N/A"
)

col6.metric(
    "Average Engagement Rate",
    f"{avg_engagement:.2f}%" if pd.notna(avg_engagement) else "N/A"
)

st.caption(
    "Trending appearances count individual dataset records. "
    "A video appearing on multiple dates is counted multiple times."
)

st.divider()

# ==========================================
# 7. CATEGORY ANALYSIS
# ==========================================

st.header("📂 Category Analysis")

category_counts = (
    filtered_df["category_name"]
    .value_counts()
    .reset_index()
)

category_counts.columns = ["Category", "Appearances"]

col1, col2 = st.columns(2)

with col1:

    st.subheader("Trending Videos by Category")

    fig = px.bar(
        category_counts,
        x="Category",
        y="Appearances",
        title="Category Frequency",
        color="Appearances"
    )

    fig.update_layout(xaxis_tickangle=-45)

    st.plotly_chart(fig, use_container_width=True)

with col2:

    st.subheader("Average Engagement by Category")

    category_engagement = (
        filtered_df.groupby("category_name")["engagement_rate"]
        .mean()
        .sort_values(ascending=False)
        .reset_index()
    )

    category_engagement.columns = [
        "Category", "Average Engagement Rate"
    ]

    fig = px.bar(
        category_engagement,
        x="Category",
        y="Average Engagement Rate",
        title="Category-wise Engagement Rate",
        color="Average Engagement Rate"
    )

    fig.update_layout(xaxis_tickangle=-45)

    st.plotly_chart(fig, use_container_width=True)

# ==========================================
# 8. CHANNEL ANALYSIS
# ==========================================

st.divider()

st.header("📺 Channel Analysis")

col1, col2 = st.columns(2)

with col1:

    st.subheader("Top 10 Channels by Total Recorded Views")

    top_channels = (
        filtered_df.groupby("channel_title")["views"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    fig = px.bar(
        top_channels,
        x="views",
        y="channel_title",
        orientation="h",
        title="Top 10 Channels by Views"
    )

    fig.update_layout(yaxis={"categoryorder": "total ascending"})

    st.plotly_chart(fig, use_container_width=True)

with col2:

    st.subheader("Top 10 Channels by Unique Trending Videos")

    top_video_channels = (
        filtered_df.groupby("channel_title")["video_id"]
        .nunique()
        .sort_values(ascending=False)
        .head(10)
        .reset_index()
    )

    top_video_channels.columns = [
        "Channel", "Unique Trending Videos"
    ]

    fig = px.bar(
        top_video_channels,
        x="Unique Trending Videos",
        y="Channel",
        orientation="h",
        title="Channels with Most Unique Trending Videos"
    )

    fig.update_layout(yaxis={"categoryorder": "total ascending"})

    st.plotly_chart(fig, use_container_width=True)

# ==========================================
# 9. PERFORMANCE ANALYSIS
# ==========================================

st.divider()

st.header("🚀 Video Performance Analysis")

performance_cols = [
    "views",
    "likes",
    "dislikes",
    "comment_count"
]

performance_data = filtered_df[performance_cols].describe()

st.subheader("Performance Statistics")

st.dataframe(
    performance_data.style.format("{:,.2f}"),
    use_container_width=True
)

# Correlation
st.subheader("Correlation Between Performance Metrics")

correlation = filtered_df[performance_cols].corr()

fig = px.imshow(
    correlation,
    text_auto=".2f",
    color_continuous_scale="RdBu_r",
    title="Performance Correlation Matrix",
    aspect="auto"
)

st.plotly_chart(fig, use_container_width=True)

# Views vs Likes
st.subheader("Views vs Likes Relationship")

fig = px.scatter(
    filtered_df,
    x="views",
    y="likes",
    color="category_name",
    hover_data=["title", "channel_title"],
    title="Views and Likes Relationship"
)

st.plotly_chart(fig, use_container_width=True)

# ==========================================
# 10. PUBLISHING ANALYSIS
# ==========================================

st.divider()

st.header("🕒 Publishing Time Analysis")

col1, col2 = st.columns(2)

with col1:

    st.subheader("Trending Appearances by Publishing Day")

    day_order = [
        "Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday", "Sunday"
    ]

    day_counts = (
        filtered_df["publish_day"]
        .value_counts()
        .reindex(day_order, fill_value=0)
        .reset_index()
    )

    day_counts.columns = ["Day", "Appearances"]

    fig = px.bar(
        day_counts,
        x="Day",
        y="Appearances",
        title="Publishing Day Analysis"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:

    st.subheader("Trending Appearances by Publishing Hour")

    hour_counts = (
        filtered_df["publish_hour"]
        .value_counts()
        .sort_index()
        .reset_index()
    )

    hour_counts.columns = ["Hour", "Appearances"]

    fig = px.bar(
        hour_counts,
        x="Hour",
        y="Appearances",
        title="Publishing Hour Analysis"
    )

    st.plotly_chart(fig, use_container_width=True)

# ==========================================
# 11. UNUSUAL PERFORMANCE
# ==========================================

st.divider()

st.header("⚠️ Unusual Video Performance")

if filtered_df["views"].notna().any():

    q1 = filtered_df["views"].quantile(0.25)
    q3 = filtered_df["views"].quantile(0.75)

    iqr = q3 - q1

    upper_boundary = q3 + (1.5 * iqr)
    lower_boundary = q1 - (1.5 * iqr)

    high_mask = filtered_df["views"] > upper_boundary
    low_mask = filtered_df["views"] < lower_boundary

    unusual_videos = filtered_df[
        high_mask | low_mask
    ]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "High View Outliers",
        f"{high_mask.sum():,}"
    )

    col2.metric(
        "Low View Outliers",
        f"{low_mask.sum():,}"
    )

    col3.metric(
        "Total Outliers",
        f"{len(unusual_videos):,}"
    )

    st.subheader("Unusual Videos")

    st.dataframe(
        unusual_videos[
            [
                "title",
                "channel_title",
                "category_name",
                "views",
                "likes",
                "comment_count"
            ]
        ].sort_values("views", ascending=False),
        use_container_width=True
    )

else:
    st.info("No valid view data available for outlier analysis.")

# ==========================================
# 12. BUSINESS INSIGHTS
# ==========================================

st.divider()

st.header("💡 Business Insights & Recommendations")

if not filtered_df.empty:

    most_common_category = (
        filtered_df["category_name"].value_counts().idxmax()
    )

    most_common_channel = (
        filtered_df["channel_title"].value_counts().idxmax()
    )

    best_engagement_category = (
        filtered_df.groupby("category_name")["engagement_rate"]
        .mean()
        .idxmax()
    )

    best_publishing_day = (
        filtered_df["publish_day"].value_counts().idxmax()
    )

    best_publishing_hour = (
        filtered_df["publish_hour"].value_counts().idxmax()
    )

    st.markdown(
        f"""
        **1. Most Frequent Category**

        {most_common_category} has the highest number of trending appearances.

        **2. Most Frequently Appearing Channel**

        {most_common_channel} appears most frequently in the trending records.

        **3. Highest Average Engagement Category**

        {best_engagement_category} has the highest average engagement rate.

        **4. Popular Publishing Day**

        {best_publishing_day} has the highest number of trending appearances.

        **5. Popular Publishing Hour**

        Videos published at hour {best_publishing_hour}:00 have the highest
        number of trending appearances.
        """
    )

    st.info(
        "These findings describe patterns in videos already present in "
        "the trending dataset. They do not establish that a category, "
        "channel, or publishing time causes a video to trend."
    )

else:
    st.warning("No records available for the selected filters.")

# ==========================================
# 13. RAW DATA
# ==========================================

st.divider()

st.header("📄 Dataset Explorer")

st.write("Explore the filtered dataset below.")

st.dataframe(
    filtered_df,
    use_container_width=True,
    height=400
)

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Filtered Dataset",
    data=csv_data,
    file_name="youtube_trending_filtered.csv",
    mime="text/csv"
)

# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "YouTube Trending Videos Analytics | "
    "Built with Python, Pandas, Streamlit and Plotly"
)
