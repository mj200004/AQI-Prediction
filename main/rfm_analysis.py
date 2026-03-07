"""
RFM (Recency, Frequency, Monetary) Analysis for AQI Data
Code developed by: Moupriyo Jana
Last updated: 2025
"""

import pandas as pd
import numpy as np


def create_rfm_features(data):
    """
    Create RFM features from AQI data
    
    Args:
        data: DataFrame with AQI data
        
    Returns:
        pd.DataFrame: RFM features
    """
    # Group by location and calculate RFM metrics
    rfm_aqi_df = data.groupby('Location').agg({
        'Date': lambda x: (pd.to_datetime('today') - pd.to_datetime(x).max()).days,  # Recency
        'AQI': ['count', 'sum']  # Frequency and Monetary
    }).reset_index()
    
    # Flatten column names
    rfm_aqi_df.columns = ['Location', 'Recency', 'Frequency', 'Monetary']
    
    return rfm_aqi_df


def analyze_clusters(rfm_df):
    """
    Analyze cluster characteristics
    
    Args:
        rfm_df: DataFrame with cluster assignments
        
    Returns:
        pd.DataFrame: Cluster analysis summary
    """
    cluster_analysis = rfm_df.groupby('Cluster').agg({
        'Recency': 'mean',
        'Frequency': 'mean',
        'Monetary': 'mean'
    }).reset_index()
    
    return cluster_analysis
