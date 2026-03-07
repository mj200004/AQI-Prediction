"""
Configuration File for AQI Prediction Project
Code developed by: Moupriyo Jana
Last updated: 2025
"""

# Data Configuration
DATA_PATH = 'PUNE_AQI (2).csv'
OUTPUT_DIR = 'output'

# Model Configuration
RANDOM_STATE = 42
MAX_ITERATIONS = 50
K_RANGE = range(2, 8)

# Feature Configuration
NUMERIC_COLUMNS = ['SO2 µg/m3', 'Nox µg/m3', 'RSPM µg/m3', 'SPM', 'AQI']
RFM_FEATURES = ['Recency', 'Frequency', 'Monetary']

# AQI Thresholds
AQI_THRESHOLDS = {
    'Good': (0, 50),
    'Satisfactory': (51, 100),
    'Moderate': (101, 200),
    'Bad': (201, 300),
    'Very Bad': (301, 400),
    'Hazardous': (401, 500)
}

# Visualization Configuration
FIGURE_SIZE = (10, 6)
COLORMAP = 'viridis'
ALPHA = 0.6
