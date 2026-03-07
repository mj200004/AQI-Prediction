"""
K-Means Clustering Module for AQI Prediction
Code developed by: Moupriyo Jana
Last updated: 2025
"""

import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.metrics import accuracy_score
from kneed import KneeLocator


def find_optimal_k(data, k_range=range(2, 8)):
    """
    Find optimal number of clusters using Elbow Method and KneeLocator
    
    Args:
        data: Feature matrix
        k_range: Range of K values to test
        
    Returns:
        int: Optimal K value
    """
    sse = []
    
    for k in k_range:
        kmeans = KMeans(n_clusters=k, max_iter=50, random_state=42, n_init='auto')
        kmeans.fit(data)
        sse.append(kmeans.inertia_)
    
    # Use KneeLocator to find elbow point
    kneedle = KneeLocator(list(k_range), sse, curve='convex', direction='decreasing')
    optimal_k = kneedle.elbow
    
    return optimal_k, sse, list(k_range)


def train_kmeans_model(data, n_clusters, max_iter=50, random_state=42):
    """
    Train K-Means clustering model
    
    Args:
        data: Feature matrix
        n_clusters: Number of clusters
        max_iter: Maximum iterations
        random_state: Random seed
        
    Returns:
        KMeans: Trained model
    """
    kmeans = KMeans(n_clusters=n_clusters, max_iter=max_iter, random_state=random_state)
    kmeans.fit(data)
    
    return kmeans


def evaluate_clustering(data, labels, ground_truth=None):
    """
    Evaluate clustering performance
    
    Args:
        data: Feature matrix
        labels: Cluster labels
        ground_truth: Ground truth labels (optional)
        
    Returns:
        dict: Evaluation metrics
    """
    metrics = {}
    
    if ground_truth is not None:
        accuracy = accuracy_score(ground_truth, labels)
        metrics['accuracy'] = accuracy
    
    return metrics
