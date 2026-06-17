
# This file performs clustering and prepares data for visualization.
#
# Functions:
# - Receives preprocessed data from preprocess.py.
# - Applies KMeans clustering to divide students into three groups.
# - Calculates the Silhouette Score to evaluate cluster quality.
# - Assigns meaningful labels:  1. At Risk Students,  2. Average Students, 3. High Performers
# - Uses PCA (Principal Component Analysis) to reduce multiple features into two dimensions.
# - Returns the clustered dataset, average grade, and Silhouette Score.
#
# Output: Clustered dataframe, Average Final Grade, Silhouette Score

from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import silhouette_score
from preprocess import preprocess_data

def run_model():

    # Load and preprocess data
    df, scaled_data = preprocess_data()

    # KMeans Clustering
    kmeans = KMeans(
        n_clusters=3,
        random_state=42,
        n_init=10
    )

    df["Cluster"] = kmeans.fit_predict(scaled_data)

    # Silhouette Score
    score = silhouette_score(
        scaled_data,
        df["Cluster"]
    )

    # Assign cluster names based on average G3
    cluster_means = (
        df.groupby("Cluster")["G3"]
        .mean()
        .sort_values()
    )

    cluster_map = {
        cluster_means.index[0]: "At Risk Students",
        cluster_means.index[1]: "Average Students",
        cluster_means.index[2]: "High Performers"
    }

    df["Category"] = df["Cluster"].map(cluster_map)

    # PCA
    pca = PCA(n_components=2)

    pca_result = pca.fit_transform(scaled_data)

    df["PCA1"] = pca_result[:, 0]
    df["PCA2"] = pca_result[:, 1]

    avg_grade = round(df["G3"].mean(), 2)

    return df, avg_grade, score
