# AQI Prediction Project Summary

**Code developed by: Moupriyo Jana**  
**Last updated: 2025**

## Project Overview

This project implements an Air Quality Index (AQI) prediction and segmentation system using K-Means clustering with RFM (Recency, Frequency, Monetary) analysis. The system analyzes air quality data from Pune, India, collected by the Maharashtra Pollution Control Board (MPCB).

## Technical Architecture

### Core Components

1. **Data Preprocessing Module** (`data_preprocessing.py`)
   - Loads and cleans AQI data
   - Classifies AQI into 6 categories (Good to Hazardous)
   - Normalizes features using MinMaxScaler

2. **RFM Analysis Module** (`rfm_analysis.py`)
   - Creates Recency, Frequency, Monetary features
   - Groups data by monitoring location
   - Analyzes cluster characteristics

3. **Clustering Module** (`clustering.py`)
   - Implements K-Means clustering
   - Finds optimal K using Elbow Method + KneeLocator
   - Evaluates model performance

4. **Visualization Module** (`visualization.py`)
   - Generates elbow curves
   - Creates cluster scatter plots
   - Produces multi-view analysis charts

5. **Utility Module** (`utils.py`)
   - File I/O operations
   - Data summary generation
   - Output directory management

6. **Configuration** (`config.py`)
   - Centralized settings
   - Model hyperparameters
   - Feature definitions

## Data Features

### Input Features
- **SO2 µg/m3**: Sulfur Dioxide concentration
- **Nox µg/m3**: Nitrogen Oxides concentration
- **RSPM µg/m3**: Respirable Suspended Particulate Matter
- **SPM**: Suspended Particulate Matter
- **CO2 µg/m3**: Carbon Dioxide concentration
- **AQI**: Air Quality Index
- **Location**: Monitoring station identifier
- **Date**: Timestamp of measurement

### RFM Features
- **Recency**: Days since last measurement
- **Frequency**: Number of measurements per location
- **Monetary**: Total AQI sum per location

## Methodology

### 1. Data Collection
- Source: MPCB monitoring stations in Pune
- Period: 2009-2019
- Locations: 11 monitoring stations
- Records: 7,844 measurements

### 2. Feature Engineering
- Convert raw data to RFM features
- Normalize features to [0, 1] range
- Handle missing values

### 3. Clustering
- Algorithm: K-Means
- K range: 2-7 clusters
- Optimization: Elbow Method with KneeLocator
- Initialization: k-means++
- Max iterations: 50

### 4. Evaluation
- Ground truth: Median AQI-based binary labels
- Metric: Accuracy score
- Best result: 55.07% at K=2

### 5. Visualization
- Elbow curve for optimal K
- 2D cluster scatter plots
- Multi-view RFM analysis

## Results

### Performance Metrics
- **Best Accuracy**: 55.07%
- **Optimal K**: 2 clusters
- **Dataset Size**: 6,219 samples (after RFM aggregation)
- **Features Used**: 3 (Recency, Frequency, Monetary)

### Cluster Characteristics
- **Cluster 0**: High recency, high frequency, high total AQI
- **Cluster 1**: Low recency, low frequency, low total AQI

### AQI Distribution
- Good (0-50): Minimal records
- Satisfactory (51-100): ~15%
- Moderate (101-200): ~70%
- Bad (201-300): ~10%
- Very Bad (301-400): ~3%
- Hazardous (401-500): ~2%

## File Structure

```
AQI-Prediction/
├── Core Modules
│   ├── main.py                    # Main execution
│   ├── data_preprocessing.py      # Data handling
│   ├── rfm_analysis.py           # Feature engineering
│   ├── clustering.py             # ML implementation
│   ├── visualization.py          # Plotting
│   ├── config.py                 # Configuration
│   └── utils.py                  # Utilities
│
├── Analysis
│   └── AQI_3RDyr.ipynb          # Jupyter notebook
│
├── Testing
│   └── test_clustering.py        # Unit tests
│
├── Scripts
│   ├── run_analysis.bat          # Windows runner
│   └── run_analysis.sh           # Unix runner
│
├── Documentation
│   ├── README.md                 # Main documentation
│   ├── API_DOCUMENTATION.md      # API reference
│   ├── PROJECT_SUMMARY.md        # This file
│   ├── CHANGELOG.md              # Version history
│   └── CONTRIBUTING.md           # Contribution guide
│
├── Configuration
│   ├── requirements.txt          # Dependencies
│   ├── setup.py                  # Package setup
│   ├── .gitignore               # Git ignore
│   └── LICENSE                   # MIT License
│
└── Output (generated)
    └── output/                   # Results directory
```

## Dependencies

- **pandas**: Data manipulation
- **numpy**: Numerical operations
- **matplotlib**: Visualization
- **scikit-learn**: Machine learning
- **kneed**: Elbow detection
- **jupyter**: Interactive analysis

## Usage Examples

### Basic Usage
```python
from main import main

# Run complete analysis
rfm_df, model = main()
```

### Custom Analysis
```python
from data_preprocessing import load_and_preprocess_data
from clustering import find_optimal_k, train_kmeans_model

# Load data
data = load_and_preprocess_data('PUNE_AQI (2).csv')

# Find optimal K
optimal_k, sse, k_vals = find_optimal_k(features)

# Train model
model = train_kmeans_model(features, n_clusters=optimal_k)
```

## Future Enhancements

1. **Model Improvements**
   - Try other clustering algorithms (DBSCAN, Hierarchical)
   - Implement ensemble methods
   - Add time series forecasting

2. **Feature Engineering**
   - Add temporal features (season, month, day)
   - Include weather data
   - Create interaction features

3. **Evaluation**
   - Add silhouette score
   - Implement Davies-Bouldin index
   - Cross-validation

4. **Deployment**
   - Create REST API
   - Build web dashboard
   - Real-time prediction system

5. **Data**
   - Expand to other cities
   - Include more pollutants
   - Real-time data integration

## Known Limitations

1. **Accuracy**: 55.07% indicates room for improvement
2. **Ground Truth**: Median-based labels are approximate
3. **Features**: Limited to RFM, could benefit from more features
4. **Data**: Historical data only, no real-time capability
5. **Scope**: Single city (Pune) analysis

## References

- MPCB: Maharashtra Pollution Control Board
- scikit-learn: Machine Learning in Python
- K-Means: MacQueen, J. (1967)
- RFM Analysis: Marketing analytics technique

## Contact

**Developer**: Moupriyo Jana  
**GitHub**: [@mj200004](https://github.com/mj200004)  
**Project**: [AQI-Prediction](https://github.com/mj200004/AQI-Prediction)

---

**Last updated: 2025**  
**Version: 1.0.0**
