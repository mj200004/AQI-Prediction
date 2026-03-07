"""
Unit Tests for Clustering Module
Code developed by: Moupriyo Jana
Last updated: 2025
"""

import unittest
import numpy as np
import pandas as pd
from clustering import find_optimal_k, train_kmeans_model, evaluate_clustering


class TestClustering(unittest.TestCase):
    """Test cases for clustering module"""
    
    def setUp(self):
        """Set up test data"""
        np.random.seed(42)
        self.test_data = pd.DataFrame({
            'feature1': np.random.rand(100),
            'feature2': np.random.rand(100),
            'feature3': np.random.rand(100)
        })
    
    def test_find_optimal_k(self):
        """Test optimal K finding"""
        optimal_k, sse, k_values = find_optimal_k(self.test_data, k_range=range(2, 5))
        
        self.assertIsInstance(optimal_k, int)
        self.assertGreaterEqual(optimal_k, 2)
        self.assertLessEqual(optimal_k, 4)
        self.assertEqual(len(sse), 3)
        self.assertEqual(len(k_values), 3)
    
    def test_train_kmeans_model(self):
        """Test K-Means model training"""
        model = train_kmeans_model(self.test_data, n_clusters=3)
        
        self.assertIsNotNone(model)
        self.assertEqual(len(model.labels_), 100)
        self.assertEqual(model.n_clusters, 3)
    
    def test_evaluate_clustering(self):
        """Test clustering evaluation"""
        labels = np.random.randint(0, 2, 100)
        ground_truth = np.random.randint(0, 2, 100)
        
        metrics = evaluate_clustering(self.test_data, labels, ground_truth)
        
        self.assertIn('accuracy', metrics)
        self.assertGreaterEqual(metrics['accuracy'], 0)
        self.assertLessEqual(metrics['accuracy'], 1)


if __name__ == '__main__':
    unittest.main()
