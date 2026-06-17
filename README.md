
````md
# Academic Performance Clustering Dashboard

## Project Overview

This project analyzes student academic performance using Machine Learning and visualizes the results through an interactive Streamlit dashboard.

The main objective is to group students into meaningful performance categories using KMeans Clustering and identify factors that influence academic success.

---

## Dataset

- Dataset: Student Performance Dataset
- Source: UCI Machine Learning Repository
- Records: 649 Students
- Features: 33 Attributes

The dataset contains academic and demographic information such as:

- Study Time
- Absences
- Previous Grades (G1, G2)
- Final Grade (G3)
- Family and Social Factors
- School Support Information

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit

---

## Machine Learning Techniques

### KMeans Clustering
Used to group students into:

- At Risk Students
- Average Students
- High Performers

### PCA (Principal Component Analysis)
Used to reduce multiple features into two dimensions for visualization.

### Silhouette Score
Used to evaluate the quality of clustering.

---

## Project Structure

```text
Academic_Performance_Clustering/
│
|-app.py
|-model.py
|-preprocess.py
|-student-mat.csv
|-README.md
│
├── .streamlit
│   └── config.toml
```

---

## File Description

### preprocess.py

- Loads the dataset
- Removes duplicate records
- Encodes categorical features
- Standardizes data using StandardScaler

### model.py

- Applies KMeans Clustering
- Calculates Silhouette Score
- Assigns cluster labels
- Performs PCA for visualization

### app.py

- Creates the Streamlit dashboard
- Displays metrics and charts
- Provides cluster filtering
- Allows report download

---

## Dashboard Features

The dashboard provides interactive filtering, performance metrics, visualizations, cluster analysis, report download functionality, and summary insights for student performance clustering.

---

## Visualizations

### Student Performance Categories
Displays the number of students in each cluster.

### Performance Category Share
Displays the percentage distribution of students across clusters.

### Final Grade Distribution
Shows how final grades are distributed.

### Absences Distribution
Shows attendance patterns through absence frequency.

### Factors Affecting Final Grades
Displays correlations between important features and final grades.

### Student Performance Groups (PCA)
Visualizes student clusters in two-dimensional space.

### Cluster Summary Table
Displays average grade, study time, and absences for each cluster.

---

## Evaluation Metric

### Silhouette Score

Measures the quality of clustering by evaluating how well-separated the clusters are.

Higher values indicate better clustering performance.

---

## How to Run

### Install Required Libraries

```bash
pip install pandas numpy scikit-learn matplotlib seaborn streamlit
```

### Run the Dashboard

```bash
python -m streamlit run app.py
```

The dashboard will open automatically in your browser.

---

## Conclusion

The project successfully groups students into performance categories using KMeans Clustering and provides visual insights into factors affecting academic outcomes.

The dashboard can help educators identify at-risk students, understand learning patterns, and support data-driven academic decision-making.

---

## Author

Preethi M

SRN - PES1PG25CA164

MCA – Section C

PES University
````
