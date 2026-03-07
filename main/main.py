"""
Main Script for AQI Prediction using K-Means Clustering
Code developed by: Moupriyo Jana
Last updated: 2025
"""

import pandas as pd
import numpy as np
from data_preprocessing import load_and_preprocess_data, normalize_features
from rfm_analysis import create_rfm_features, analyze_clusters
from clustering import find_optimal_k, train_kmeans_model, evaluate_clustering
from visualization import plot_elbow_curve, plot_clusters, plot_cluster_analysis


def main():
    """
    Main execution function for AQI clustering analysis
    """
    # Load and preprocess data
    print("Loading data...")
    data_path = 'PUNE_AQI (2).csv'
    air_quality_data = load_and_preprocess_data(data_path)
    
    print(f"Data loaded: {len(air_quality_data)} records")
    print(f"Columns: {list(air_quality_data.columns)}")
    
    # Create RFM features
    print("\nCreating RFM features...")
    rfm_aqi_df = create_rfm_features(air_quality_data)
    print(f"RFM features created: {len(rfm_aqi_df)} locations")
    
    # Find optimal K
    print("\nFinding optimal number of clusters...")
    optimal_k, sse, k_values = find_optimal_k(rfm_aqi_df[['Recency', 'Frequency', 'Monetary']])
    print(f"Optimal K value: {optimal_k}")
    
    # Plot elbow curve
    plot_elbow_curve(k_values, sse, optimal_k)
    
    # Train K-Means model with optimal K
    print(f"\nTraining K-Means model with K={optimal_k}...")
    features = rfm_aqi_df[['Recency', 'Frequency', 'Monetary']]
    kmeans_model = train_kmeans_model(features, n_clusters=optimal_k)
    
    # Assign clusters
    rfm_aqi_df['Cluster'] = kmeans_model.labels_
    
    # Analyze clusters
    print("\nCluster Analysis:")
    cluster_summary = analyze_clusters(rfm_aqi_df)
    print(cluster_summary)
    
    # Visualize clusters
    print("\nGenerating visualizations...")
    plot_clusters(rfm_aqi_df, kmeans_model.labels_, kmeans_model.cluster_centers_)
    plot_cluster_analysis(rfm_aqi_df)
    
    # Evaluate model (if ground truth available)
    # Create ground truth based on median AQI
    median_aqi = air_quality_data.groupby('Location')['AQI'].median()
    ground_truth = (median_aqi > median_aqi.median()).astype(int)
    
    metrics = evaluate_clustering(features, kmeans_model.labels_, ground_truth.values)
    
    if 'accuracy' in metrics:
        print(f"\nModel Accuracy: {metrics['accuracy']:.2%}")
    
    print("\nAnalysis complete!")
    
    return rfm_aqi_df, kmeans_model


if __name__ == "__main__":
    rfm_df, model = main()
