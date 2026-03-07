# Quick Start Guide

**Code developed by: Moupriyo Jana**  
**Last updated: 2025**

Get started with AQI-Prediction in 5 minutes!

## Prerequisites

- Python 3.8 or higher
- pip package manager
- Git (optional)

## Installation

### Option 1: Clone from GitHub

```bash
git clone https://github.com/mj200004/AQI-Prediction.git
cd AQI-Prediction
```

### Option 2: Download ZIP

Download and extract the project files to your local directory.

## Setup

### Windows

1. Open Command Prompt or PowerShell
2. Navigate to project directory
3. Run the setup script:

```bash
run_analysis.bat
```

This will:
- Create a virtual environment
- Install all dependencies
- Run the analysis
- Display results

### Linux/Mac

1. Open Terminal
2. Navigate to project directory
3. Make the script executable and run:

```bash
chmod +x run_analysis.sh
./run_analysis.sh
```

## Manual Setup

If you prefer manual setup:

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run analysis
python main.py
```

## Using Jupyter Notebook

```bash
# Install Jupyter (if not already installed)
pip install jupyter

# Start Jupyter
jupyter notebook

# Open AQI_3RDyr.ipynb in the browser
```

## Quick Test

Test if everything is working:

```python
# test_installation.py
from data_preprocessing import aqi_comment
from clustering import train_kmeans_model
import numpy as np

# Test AQI classification
print(aqi_comment(75))  # Should print "Satisfactory"

# Test clustering
data = np.random.rand(100, 3)
model = train_kmeans_model(data, n_clusters=3)
print(f"Model trained with {model.n_clusters} clusters")
print("Installation successful!")
```

Run the test:
```bash
python test_installation.py
```

## Expected Output

When you run `main.py`, you should see:

```
Loading data...
Data loaded: 7844 records
Columns: ['Date', 'SO2 µg/m3', 'Nox µg/m3', ...]

Creating RFM features...
RFM features created: 11 locations

Finding optimal number of clusters...
Optimal K value: 2

Training K-Means model with K=2...

Cluster Analysis:
   Cluster     Recency    Frequency    Monetary
0        0  361.000000  1727.500000  266.023283
1        1  615.333333   460.666667   62.214558

Generating visualizations...
[Plots displayed]

Model Accuracy: 55.07%

Analysis complete!
```

## Common Issues

### Issue: "Python not found"
**Solution**: Install Python from [python.org](https://www.python.org/downloads/)

### Issue: "pip not found"
**Solution**: 
```bash
python -m ensurepip --upgrade
```

### Issue: "Module not found"
**Solution**: 
```bash
pip install -r requirements.txt
```

### Issue: "Permission denied" (Linux/Mac)
**Solution**: 
```bash
chmod +x run_analysis.sh
```

### Issue: Data file not found
**Solution**: Ensure `PUNE_AQI (2).csv` is in the project directory

## Next Steps

1. **Explore the code**: Check out individual modules
2. **Modify parameters**: Edit `config.py` to change settings
3. **Try different K values**: Modify K_RANGE in config
4. **Visualize results**: Run the Jupyter notebook
5. **Read documentation**: Check `API_DOCUMENTATION.md`

## Project Structure Quick Reference

```
├── main.py                    # Start here!
├── config.py                  # Modify settings here
├── requirements.txt           # Dependencies list
├── AQI_3RDyr.ipynb           # Interactive analysis
└── README.md                  # Full documentation
```

## Getting Help

- **Documentation**: Read `README.md` and `API_DOCUMENTATION.md`
- **Issues**: Check GitHub issues page
- **Questions**: Open a new issue on GitHub

## Example Workflow

```python
# 1. Import modules
from data_preprocessing import load_and_preprocess_data
from rfm_analysis import create_rfm_features
from clustering import find_optimal_k, train_kmeans_model
from visualization import plot_elbow_curve, plot_clusters

# 2. Load data
data = load_and_preprocess_data('PUNE_AQI (2).csv')

# 3. Create features
rfm_df = create_rfm_features(data)

# 4. Find optimal K
optimal_k, sse, k_vals = find_optimal_k(rfm_df[['Recency', 'Frequency', 'Monetary']])

# 5. Train model
model = train_kmeans_model(rfm_df[['Recency', 'Frequency', 'Monetary']], n_clusters=optimal_k)

# 6. Visualize
plot_elbow_curve(k_vals, sse, optimal_k)
plot_clusters(rfm_df, model.labels_, model.cluster_centers_)
```

## Tips

- Start with the Jupyter notebook for interactive exploration
- Use `main.py` for automated analysis
- Modify `config.py` instead of hardcoding values
- Check `utils.py` for helper functions
- Run tests with `python test_clustering.py`

---

**Ready to analyze air quality data!**

For detailed information, see `README.md` and `PROJECT_SUMMARY.md`

**Moupriyo Jana** - 2025
