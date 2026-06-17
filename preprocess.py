
# Functions:
# - Loads the Student Performance dataset.
# - Removes duplicate records.
# - Converts categorical features into numerical values using Label Encoding.
# - Standardizes all features using StandardScaler so that every feature contributes equally to clustering.
# - Returns the cleaned dataset and scaled data.
#
# Output: Original cleaned dataframe and a standardized dataset for KMeans clustering


import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler

def preprocess_data():
    df = pd.read_csv("student-mat.csv", sep=";")

    df = df.drop_duplicates()

    categorical_cols = df.select_dtypes(include='object').columns

    for col in categorical_cols:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])

    scaler = StandardScaler()
    scaled_data = scaler.fit_transform(df)

    return df, scaled_data