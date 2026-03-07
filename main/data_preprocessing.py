"""
AQI Data Preprocessing Module
Code developed by: Moupriyo Jana
Last updated: 2025
"""

import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler


def aqi_comment(aqi):
    """
    Classify AQI value into quality categories
    
    Args:
        aqi: Air Quality Index value
        
    Returns:
        str: Quality category
    """
    if aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Satisfactory"
    elif aqi <= 200:
        return "Moderate"
    elif aqi <= 300:
        return "Bad"
    elif aqi <= 400:
        return "Very Bad"
    elif aqi <= 500:
        return "Hazardous"
    else:
        return "Invalid AQI"


def load_and_preprocess_data(file_path):
    """
    Load and preprocess AQI dataset
    
    Args:
        file_path: Path to CSV file
        
    Returns:
        pd.DataFrame: Preprocessed data
    """
    # Load data
    air_quality_data = pd.read_csv(file_path)
    
    # Add comment column
    air_quality_data['Comment'] = air_quality_data['AQI'].apply(aqi_comment)
    
    return air_quality_data


def normalize_features(data, columns):
    """
    Normalize numeric features using MinMaxScaler
    
    Args:
        data: DataFrame
        columns: List of column names to normalize
        
    Returns:
        pd.DataFrame: Data with normalized features
    """
    scaler = MinMaxScaler()
    data[columns] = scaler.fit_transform(data[columns])
    
    return data, scaler
