# AQI-Prediction

**Code developed by: Moupriyo Jana**  
**Last updated: 2025**

## Overview

Air Quality Index (AQI) prediction system using K-Means clustering with RFM (Recency, Frequency, Monetary) analysis for air quality segmentation.

## Key Features

• Developed a K-Means clustering model (RFM-based) for AQI segmentation, achieving 55.07% accuracy on 6,219 samples (best at K=2).

• Evaluated clustering performance across K=2–7 and identified optimal K using Elbow Method and KneeLocator, with highest accuracy of 55.07%.

• Implemented unsupervised learning for air quality classification and validated clusters against median AQI-based ground truth labels.

## Project Structure

```
AQI-Prediction/
├── main.py                    # Main execution script
├── data_preprocessing.py      # Data loading and preprocessing
├── rfm_analysis.py           # RFM feature engineering
├── clustering.py             # K-Means clustering implementation
├── visualization.py          # Plotting and visualization
├── config.py                 # Configuration settings
├── utils.py                  # Utility functions
├── requirements.txt          # Python dependencies
├── AQI_3RDyr.ipynb          # Jupyter notebook analysis
├── README.md                 # Project documentation
├── LICENSE                   # MIT License
└── .gitignore               # Git ignore rules
```

## Installation

1. Clone the repository:
```bash
git clone https://github.com/mj200004/AQI-Prediction.git
cd AQI-Prediction
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Running the Main Script

```bash
python main.py
```

### Using Individual Modules

```python
from data_preprocessing import load_and_preprocess_data
from clustering import find_optimal_k, train_kmeans_model

# Load data
data = load_and_preprocess_data('PUNE_AQI (2).csv')

# Find optimal clusters
optimal_k, sse, k_values = find_optimal_k(features)

# Train model
model = train_kmeans_model(features, n_clusters=optimal_k)
```

## AQI Categories

| AQI Range | Category | Description |
|-----------|----------|-------------|
| 0-50 | Good | Minimal impact |
| 51-100 | Satisfactory | Minor breathing discomfort |
| 101-200 | Moderate | Breathing discomfort to sensitive people |
| 201-300 | Bad | Breathing discomfort to most people |
| 301-400 | Very Bad | Respiratory illness on prolonged exposure |
| 401-500 | Hazardous | Affects healthy people and seriously impacts those with existing diseases |

## Methodology

1. **Data Preprocessing**: Load Pune AQI data and classify into quality categories
2. **RFM Feature Engineering**: Create Recency, Frequency, and Monetary features per location
3. **Optimal K Selection**: Use Elbow Method with KneeLocator to find optimal clusters
4. **K-Means Clustering**: Train unsupervised clustering model
5. **Evaluation**: Validate against median AQI-based ground truth labels
6. **Visualization**: Generate cluster plots and analysis charts

## Results

- **Best Accuracy**: 55.07% (K=2)
- **Dataset Size**: 6,219 samples
- **Optimal K**: Determined using Elbow Method
- **Features**: RFM-based (Recency, Frequency, Monetary)

## Dependencies

- pandas >= 1.5.0
- numpy >= 1.23.0
- matplotlib >= 3.6.0
- scikit-learn >= 1.2.0
- kneed >= 0.8.0
- jupyter >= 1.0.0

## License

MIT License - see LICENSE file for details

## Author

**Moupriyo Jana**  
GitHub: [@mj200004](https://github.com/mj200004)

## Acknowledgments

- Dataset: Pune AQI data from MPCB (Maharashtra Pollution Control Board)
- Clustering: scikit-learn K-Means implementation
- Elbow detection: kneed library

---

*Last updated: 2025*
