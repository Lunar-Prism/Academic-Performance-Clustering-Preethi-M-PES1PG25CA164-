
# Purpose: This file creates the Streamlit dashboard and displays the clustering results interactively.
# Dashboard Features:
# The dashboard provides interactive filtering, performance metrics, visualizations, cluster analysis, report download,
# and summary insights for student performance clustering.
#
# Visualizations:
# - Bar Chart: Shows number of students in each cluster.
# - Pie Chart: Shows percentage distribution of clusters.
# - Grade Histogram: Shows distribution of final grades.
# - Absence Histogram: Shows distribution of student absences.
# - Correlation Chart: Shows factors affecting final grades.
# - PCA Scatter Plot: Visualizes student clusters in 2D space.

import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns
from model import run_model

st.set_page_config(
    page_title="Academic Performance Clustering Dashboard",
    layout="wide"
)

df, avg_grade, score = run_model()

# Fixed colors
category_colors = {
    "At Risk Students": "#3B82F6",
    "Average Students": "#22C55E",
    "High Performers": "#F59E0B"
}

# Sidebar
st.sidebar.title("Academic Performance")
st.sidebar.subheader("Filters")

selected_category = st.sidebar.selectbox(
    "Select Cluster",
    ["All"] + list(category_colors.keys())
)

filtered_df = df.copy()

if selected_category != "All":
    filtered_df = filtered_df[
        filtered_df["Category"] == selected_category
    ]

# ==================================================
# TITLE
# ==================================================

st.title("Academic Performance Clustering Dashboard")

st.info("""
This dashboard uses KMeans Clustering to group students into
At Risk, Average, and High Performer categories based on
academic and behavioral factors from the Student Performance Dataset.
""")

# ==================================================
# METRICS
# ==================================================

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric(
    "Total Students",
    len(filtered_df)
)

col2.metric(
    "Clusters",
    3
)

col3.metric(
    "Features Used",
    33
)

col4.metric(
    "Avg Final Grade",
    avg_grade
)

col5.metric(
    "Silhouette Score",
    round(score, 3)
)

# ==================================================
# DATASET INFO
# ==================================================

st.subheader("Dataset Information")

info1, info2 = st.columns(2)

info1.metric(
    "Dataset Size",
    len(df)
)

info2.metric(
    "Total Features",
    len(df.columns)
)

# ==================================================
# ROW 1
# ==================================================

col6, col7 = st.columns(2)

with col6:

    st.subheader(
        "Student Performance Categories"
    )

    counts = filtered_df["Category"].value_counts()

    colors = [
        category_colors[cat]
        for cat in counts.index
    ]

    fig, ax = plt.subplots(figsize=(7,5))

    ax.bar(
        counts.index,
        counts.values,
        color=colors
    )

    plt.xticks(rotation=15)

    st.pyplot(fig)

with col7:

    st.subheader(
        "Performance Category Share"
    )

    counts = filtered_df["Category"].value_counts()

    colors = [
        category_colors[cat]
        for cat in counts.index
    ]

    fig, ax = plt.subplots(figsize=(6,5))

    ax.pie(
        counts.values,
        labels=counts.index,
        colors=colors,
        autopct="%1.1f%%"
    )

    st.pyplot(fig)

# ==================================================
# ROW 2
# ==================================================

col8, col9 = st.columns(2)

hist_color = (
    category_colors[selected_category]
    if selected_category != "All"
    else "#8B5CF6"
)

with col8:

    st.subheader(
        "Final Grade Distribution"
    )

    fig, ax = plt.subplots(figsize=(7,5))

    sns.histplot(
        filtered_df["G3"],
        bins=20,
        color=hist_color,
        ax=ax
    )

    st.pyplot(fig)

with col9:

    st.subheader(
        "Absences Distribution"
    )

    fig, ax = plt.subplots(figsize=(7,5))

    sns.histplot(
        filtered_df["absences"],
        bins=20,
        color=hist_color,
        ax=ax
    )

    st.pyplot(fig)

# ==================================================
# CLUSTER SUMMARY
# ==================================================

st.subheader("Cluster Summary")

cluster_summary = filtered_df.groupby(
    "Category"
)[
    ["G3", "studytime", "absences"]
].mean()

cluster_summary.columns = [
    "Average Final Grade",
    "Average Study Time",
    "Average Absences"
]

st.dataframe(
    cluster_summary.round(2),
    use_container_width=True
)

# ==================================================
# ROW 3
# ==================================================

col10, col11 = st.columns(2)

with col10:

    st.subheader(
        "Factors Affecting Final Grades"
    )

    numeric_df = filtered_df.select_dtypes(
        include="number"
    )

    corr = numeric_df.corr()["G3"].sort_values()

    top_corr = corr[
        [
            "failures",
            "absences",
            "studytime",
            "G1",
            "G2"
        ]
    ]

    fig, ax = plt.subplots(figsize=(7,5))

    top_corr.plot(
        kind="barh",
        color="#EF4444",
        ax=ax
    )

    st.pyplot(fig)

with col11:

    st.subheader(
        "Student Performance Groups"
    )

    fig, ax = plt.subplots(figsize=(7,5))

    sns.scatterplot(
        data=filtered_df,
        x="PCA1",
        y="PCA2",
        hue="Category",
        palette=category_colors,
        s=120,
        ax=ax
    )

    st.pyplot(fig)

# ==================================================
# DOWNLOAD REPORT
# ==================================================

st.subheader("Download Results")

csv = filtered_df.to_csv(index=False)

st.download_button(
    label="Download Cluster Report",
    data=csv,
    file_name="cluster_report.csv",
    mime="text/csv"
)

# ==================================================
# CONCLUSION
# ==================================================

st.subheader("Conclusion")

st.success("""
KMeans clustering successfully grouped students into
At Risk, Average, and High Performer categories.

Previous grades (G1 and G2) and study time positively influence
student performance, while absences and failures negatively
affect academic outcomes.

The clustering results can help educators identify students
requiring additional academic support.
""")