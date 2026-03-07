# API Documentation

**Code developed by: Moupriyo Jana**  
**Last updated: 2025**

## Module: data_preprocessing.py

### `aqi_comment(aqi)`
Classify AQI value into quality categories.

**Parameters:**
- `aqi` (float): Air Quality Index value

**Returns:**
- `str`: Quality category (Good, Satisfactory, Moderate, Bad, Very Bad, Hazardous)

**Example:**
```python
category = aqi_comment(150)  # Returns "Moderate"
```

---

### `load_and_preprocess_data(file_path)`
Load and preprocess AQI dataset.

**Parameters:**
- `file_path` (str): Path to CSV file

**Returns:**
- `pd.DataFrame`: Preprocessed data with Comment column

**Example:**
```python
data = load_and_preprocess_data('PUNE_AQI (2).csv')
```

---

### `normalize_features(data, columns)`
Normalize numeric features using MinMaxScaler.

**Parameters:**
- `data` (pd.DataFrame): Input DataFrame
- `columns` (list): Column names to normalize

**Returns:**
- `tuple`: (normalized_data, scaler)

**Example:**
```python
data, scaler = normalize_features(data, ['SO2 µg/m3', 'Nox µg/m3'])
```

---

## Module: rfm_analysis.py

### `create_rfm_features(data)`
Create RFM features from AQI data.

**Parameters:**
- `data` (pd.DataFrame): AQI data with Date, Location, and AQI columns

**Returns:**
- `pd.DataFrame`: RFM features (Recency, Frequency, Monetary)

**Example:**
```python
rfm_df = create_rfm_features(air_quality_data)
```

---

### `analyze_clusters(rfm_df)`
Analyze cluster characteristics.

**Parameters:**
- `rfm_df` (pd.DataFrame): DataFrame with cluster assignments

**Returns:**
- `pd.DataFrame`: Cluster analysis summary

**Example:**
```python
summary = analyze_clusters(rfm_df)
```

---

## Module: clustering.py

### `find_optimal_k(data, k_range=range(2, 8))`
Find optimal number of clusters using Elbow Method.

**Parameters:**
- `data` (pd.DataFrame): Feature matrix
- `k_range` (range): Range of K values to test

**Returns:**
- `tuple`: (optimal_k, sse_list, k_values)

**Example:**
```python
optimal_k, sse, k_vals = find_optimal_k(features)
```

---

### `train_kmeans_model(data, n_clusters, max_iter=50, random_state=42)`
Train K-Means clustering model.

**Parameters:**
- `data` (pd.DataFrame): Feature matrix
- `n_clusters` (int): Number of clusters
- `max_iter` (int): Maximum iterations
- `random_state` (int): Random seed

**Returns:**
- `KMeans`: Trained model

**Example:**
```python
model = train_kmeans_model(features, n_clusters=3)
```

---

### `evaluate_clustering(data, labels, ground_truth=None)`
Evaluate clustering performance.

**Parameters:**
- `data` (pd.DataFrame): Feature matrix
- `labels` (array): Cluster labels
- `ground_truth` (array, optional): Ground truth labels

**Returns:**
- `dict`: Evaluation metrics

**Example:**
```python
metrics = evaluate_clustering(features, labels, ground_truth)
```

---

## Module: visualization.py

### `plot_elbow_curve(k_values, sse, optimal_k=None)`
Plot elbow curve for K-Means clustering.

**Parameters:**
- `k_values` (list): List of K values
- `sse` (list): Sum of squared errors
- `optimal_k` (int, optional): Optimal K value

**Example:**
```python
plot_elbow_curve([2, 3, 4, 5], [100, 80, 70, 65], optimal_k=3)
```

---

### `plot_clusters(data, labels, centers=None, feature_x='Recency', feature_y='Frequency', title='K-Means Clustering')`
Plot clustering results.

**Parameters:**
- `data` (pd.DataFrame): DataFrame with features
- `labels` (array): Cluster labels
- `centers` (array, optional): Cluster centers
- `feature_x` (str): X-axis feature name
- `feature_y` (str): Y-axis feature name
- `title` (str): Plot title

**Example:**
```python
plot_clusters(rfm_df, model.labels_, model.cluster_centers_)
```

---

### `plot_cluster_analysis(rfm_df)`
Plot multiple cluster analysis views.

**Parameters:**
- `rfm_df` (pd.DataFrame): DataFrame with RFM features and clusters

**Example:**
```python
plot_cluster_analysis(rfm_df)
```

---

## Module: utils.py

### `create_output_directory(directory='output')`
Create output directory if it doesn't exist.

**Parameters:**
- `directory` (str): Directory path

---

### `save_results(data, filename, output_dir='output')`
Save results to CSV file.

**Parameters:**
- `data` (pd.DataFrame): Data to save
- `filename` (str): Output filename
- `output_dir` (str): Output directory

---

### `get_data_summary(data)`
Get summary statistics of the dataset.

**Parameters:**
- `data` (pd.DataFrame): Input DataFrame

**Returns:**
- `dict`: Summary statistics

---

**Moupriyo Jana** - 2025
