"""
Utility Functions for AQI Prediction Project
Code developed by: Moupriyo Jana
Last updated: 2025
"""

import pandas as pd
import numpy as np
import os


def create_output_directory(directory='output'):
    """
    Create output directory if it doesn't exist
    
    Args:
        directory: Directory path
    """
    if not os.path.exists(directory):
        os.makedirs(directory)
        print(f"Created directory: {directory}")


def save_results(data, filename, output_dir='output'):
    """
    Save results to CSV file
    
    Args:
        data: DataFrame to save
        filename: Output filename
        output_dir: Output directory
    """
    create_output_directory(output_dir)
    filepath = os.path.join(output_dir, filename)
    data.to_csv(filepath, index=False)
    print(f"Results saved to: {filepath}")


def load_model_results(filepath):
    """
    Load saved model results
    
    Args:
        filepath: Path to results file
        
    Returns:
        pd.DataFrame: Loaded data
    """
    return pd.read_csv(filepath)


def get_data_summary(data):
    """
    Get summary statistics of the dataset
    
    Args:
        data: DataFrame
        
    Returns:
        dict: Summary statistics
    """
    summary = {
        'total_records': len(data),
        'columns': list(data.columns),
        'missing_values': data.isnull().sum().to_dict(),
        'data_types': data.dtypes.to_dict()
    }
    
    return summary


def print_summary(summary):
    """
    Print data summary in readable format
    
    Args:
        summary: Summary dictionary
    """
    print("\n" + "="*50)
    print("DATA SUMMARY")
    print("="*50)
    print(f"Total Records: {summary['total_records']}")
    print(f"\nColumns: {', '.join(summary['columns'])}")
    print("\nMissing Values:")
    for col, count in summary['missing_values'].items():
        if count > 0:
            print(f"  {col}: {count}")
    print("="*50 + "\n")
