"""
Setup Configuration for AQI-Prediction Package
Code developed by: Moupriyo Jana
Last updated: 2025
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="aqi-prediction",
    version="1.0.0",
    author="Moupriyo Jana",
    author_email="",
    description="AQI prediction system using K-Means clustering with RFM analysis",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/mj200004/AQI-Prediction",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    keywords="aqi air-quality clustering kmeans machine-learning rfm-analysis",
    project_urls={
        "Bug Reports": "https://github.com/mj200004/AQI-Prediction/issues",
        "Source": "https://github.com/mj200004/AQI-Prediction",
    },
)
