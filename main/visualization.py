"""
Visualization Module for AQI Clustering Analysis
Code developed by: Moupriyo Jana
Last updated: 2025
"""

import matplotlib.pyplot as plt
import numpy as np


def plot_elbow_curve(k_values, sse, optimal_k=None):
    """
    Plot elbow curve for K-Means clustering
    
    Args:
        k_values: List of K values
        sse: Sum of squared errors for each K
        optimal_k: Optimal K value (optional)
    """
    plt.figure(figsize=(10, 6))
    plt.plot(k_values, sse, marker='o')
    
    if optimal_k:
        plt.axvline(x=optimal_k, color='r', linestyle='--', 
                   label=f'Elbow at K={optimal_k}')
    
    plt.title('Elbow Method for Optimal K')
    plt.xlabel('Number of Clusters (K)')
    plt.ylabel('Sum of Squared Errors (SSE)')
    plt.xticks(k_values)
    plt.legend()
    plt.grid(True)
    plt.show()


def plot_clusters(data, labels, centers=None, feature_x='Recency', 
                 feature_y='Frequency', title='K-Means Clustering of AQI Data'):
    """
    Plot clustering results
    
    Args:
        data: DataFrame with features
        labels: Cluster labels
        centers: Cluster centers (optional)
        feature_x: X-axis feature name
        feature_y: Y-axis feature name
        title: Plot title
    """
    plt.figure(figsize=(10, 6))
    scatter = plt.scatter(data[feature_x], data[feature_y], 
                         c=labels, cmap='viridis', alpha=0.6, edgecolor='k')
    
    if centers is not None:
        plt.scatter(centers[:, 0], centers[:, 1], 
                   c='red', marker='X', s=200, edgecolor='black', 
                   label='Centroids')
    
    plt.xlabel(feature_x)
    plt.ylabel(feature_y)
    plt.title(title)
    plt.colorbar(scatter, label='Cluster Label')
    plt.legend()
    plt.grid(True)
    plt.show()


def plot_cluster_analysis(rfm_df):
    """
    Plot multiple cluster analysis views
    
    Args:
        rfm_df: DataFrame with RFM features and cluster assignments
    """
    # Plot 1: Recency vs Frequency
    plt.figure(figsize=(10, 6))
    plt.scatter(rfm_df['Recency'], rfm_df['Frequency'], 
               c=rfm_df['Cluster'], cmap='viridis', alpha=0.6, edgecolor='k')
    plt.xlabel('Recency')
    plt.ylabel('Frequency')
    plt.title('Clusters by Recency and Frequency')
    plt.colorbar(label='Cluster')
    plt.grid(True)
    plt.show()
    
    # Plot 2: Monetary vs Frequency
    plt.figure(figsize=(10, 6))
    plt.scatter(rfm_df['Monetary'], rfm_df['Frequency'], 
               c=rfm_df['Cluster'], cmap='viridis', alpha=0.6, edgecolor='k')
    plt.xlabel('Monetary (Total AQI)')
    plt.ylabel('Frequency')
    plt.title('Clusters by Monetary and Frequency')
    plt.colorbar(label='Cluster')
    plt.grid(True)
    plt.show()
