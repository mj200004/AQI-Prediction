# File Index

**Code developed by: Moupriyo Jana**  
**Last updated: 2025**

Complete index of all files in the AQI-Prediction project.

## Core Python Modules

### `main.py`
**Purpose**: Main execution script  
**Description**: Orchestrates the complete AQI analysis workflow from data loading to visualization  
**Key Functions**: `main()`  
**Dependencies**: All other modules  
**Usage**: `python main.py`

### `data_preprocessing.py`
**Purpose**: Data loading and preprocessing  
**Description**: Handles CSV loading, AQI classification, and feature normalization  
**Key Functions**: 
- `aqi_comment(aqi)` - Classify AQI values
- `load_and_preprocess_data(file_path)` - Load and clean data
- `normalize_features(data, columns)` - Normalize features  
**Dependencies**: pandas, numpy, sklearn

### `rfm_analysis.py`
**Purpose**: RFM feature engineering  
**Description**: Creates Recency, Frequency, Monetary features from raw AQI data  
**Key Functions**:
- `create_rfm_features(data)` - Generate RFM features
- `analyze_clusters(rfm_df)` - Analyze cluster characteristics  
**Dependencies**: pandas, numpy

### `clustering.py`
**Purpose**: K-Means clustering implementation  
**Description**: Implements clustering algorithm, optimal K finding, and evaluation  
**Key Functions**:
- `find_optimal_k(data, k_range)` - Find optimal clusters
- `train_kmeans_model(data, n_clusters)` - Train model
- `evaluate_clustering(data, labels, ground_truth)` - Evaluate performance  
**Dependencies**: sklearn, kneed, numpy

### `visualization.py`
**Purpose**: Data visualization  
**Description**: Creates plots for elbow curves, clusters, and analysis  
**Key Functions**:
- `plot_elbow_curve(k_values, sse, optimal_k)` - Elbow plot
- `plot_clusters(data, labels, centers)` - Cluster scatter plot
- `plot_cluster_analysis(rfm_df)` - Multi-view analysis  
**Dependencies**: matplotlib, numpy

### `config.py`
**Purpose**: Configuration management  
**Description**: Centralized settings for paths, parameters, and constants  
**Key Variables**:
- `DATA_PATH` - Input data path
- `RANDOM_STATE` - Random seed
- `K_RANGE` - Cluster range
- `AQI_THRESHOLDS` - Category thresholds  
**Dependencies**: None

### `utils.py`
**Purpose**: Utility functions  
**Description**: Helper functions for file I/O and data operations  
**Key Functions**:
- `create_output_directory(directory)` - Create output folder
- `save_results(data, filename)` - Save to CSV
- `get_data_summary(data)` - Generate summary
- `print_summary(summary)` - Display summary  
**Dependencies**: pandas, numpy, os

## Testing

### `test_clustering.py`
**Purpose**: Unit tests  
**Description**: Test cases for clustering module functionality  
**Test Classes**: `TestClustering`  
**Test Methods**:
- `test_find_optimal_k()` - Test K finding
- `test_train_kmeans_model()` - Test training
- `test_evaluate_clustering()` - Test evaluation  
**Usage**: `python test_clustering.py`  
**Dependencies**: unittest, numpy, pandas

## Analysis Notebook

### `AQI_3RDyr.ipynb`
**Purpose**: Interactive analysis  
**Description**: Jupyter notebook with complete step-by-step analysis  
**Sections**:
- Library imports
- Data loading
- AQI classification
- Data exploration
- RFM feature creation
- K-Means clustering
- Elbow method
- Visualization
- Results analysis  
**Usage**: `jupyter notebook AQI_3RDyr.ipynb`

## Documentation

### `README.md`
**Purpose**: Main project documentation  
**Description**: Comprehensive project overview, installation, and usage guide  
**Sections**:
- Overview
- Features
- Installation
- Usage
- AQI categories
- Methodology
- Results
- Dependencies
- License

### `API_DOCUMENTATION.md`
**Purpose**: API reference  
**Description**: Detailed documentation of all functions and classes  
**Coverage**: All public functions with parameters, returns, and examples

### `PROJECT_SUMMARY.md`
**Purpose**: Technical summary  
**Description**: In-depth project architecture and methodology  
**Sections**:
- Architecture
- Data features
- Methodology
- Results
- File structure
- Future enhancements

### `QUICKSTART.md`
**Purpose**: Quick start guide  
**Description**: 5-minute setup and usage guide  
**Sections**:
- Installation
- Setup
- Quick test
- Common issues
- Example workflow

### `CHANGELOG.md`
**Purpose**: Version history  
**Description**: Track changes and updates to the project  
**Format**: Semantic versioning with dated entries

### `CONTRIBUTING.md`
**Purpose**: Contribution guidelines  
**Description**: How to contribute to the project  
**Sections**:
- Bug reporting
- Enhancement suggestions
- Pull request process
- Code style
- Testing

### `FILE_INDEX.md`
**Purpose**: This file  
**Description**: Complete index of all project files

## Configuration Files

### `requirements.txt`
**Purpose**: Python dependencies  
**Description**: List of required packages with versions  
**Packages**:
- pandas >= 1.5.0
- numpy >= 1.23.0
- matplotlib >= 3.6.0
- scikit-learn >= 1.2.0
- kneed >= 0.8.0
- jupyter >= 1.0.0  
**Usage**: `pip install -r requirements.txt`

### `setup.py`
**Purpose**: Package setup  
**Description**: Configuration for installing as Python package  
**Metadata**: Name, version, author, dependencies  
**Usage**: `pip install -e .`

### `.gitignore`
**Purpose**: Git ignore rules  
**Description**: Files and directories to exclude from version control  
**Categories**:
- Python artifacts
- Virtual environments
- Jupyter checkpoints
- Data files
- Output files
- IDE files
- OS files

### `LICENSE`
**Purpose**: Software license  
**Description**: MIT License for the project  
**Rights**: Open source, free to use, modify, and distribute

## Scripts

### `run_analysis.bat`
**Purpose**: Windows automation script  
**Description**: Automated setup and execution for Windows  
**Actions**:
- Check Python installation
- Create virtual environment
- Install dependencies
- Run analysis  
**Usage**: Double-click or `run_analysis.bat`

### `run_analysis.sh`
**Purpose**: Unix automation script  
**Description**: Automated setup and execution for Linux/Mac  
**Actions**:
- Check Python installation
- Create virtual environment
- Install dependencies
- Run analysis  
**Usage**: `./run_analysis.sh` (after `chmod +x`)

## File Statistics

| Category | Count | Total Lines |
|----------|-------|-------------|
| Python Modules | 7 | ~800 |
| Test Files | 1 | ~60 |
| Documentation | 7 | ~1,500 |
| Configuration | 4 | ~150 |
| Scripts | 2 | ~100 |
| Notebook | 1 | ~6,000 |
| **Total** | **22** | **~8,610** |

## File Dependencies Graph

```
main.py
├── data_preprocessing.py
│   ├── pandas
│   ├── numpy
│   └── sklearn.preprocessing
├── rfm_analysis.py
│   ├── pandas
│   └── numpy
├── clustering.py
│   ├── sklearn.cluster
│   ├── sklearn.metrics
│   ├── kneed
│   └── numpy
├── visualization.py
│   ├── matplotlib
│   └── numpy
├── config.py
└── utils.py
    ├── pandas
    ├── numpy
    └── os
```

## File Size Reference

| File | Approximate Size |
|------|------------------|
| AQI_3RDyr.ipynb | ~500 KB |
| README.md | ~8 KB |
| PROJECT_SUMMARY.md | ~6 KB |
| API_DOCUMENTATION.md | ~5 KB |
| main.py | ~2 KB |
| clustering.py | ~2 KB |
| visualization.py | ~2 KB |
| data_preprocessing.py | ~2 KB |
| Other files | < 2 KB each |

## Quick Access

**Want to...**
- Start using the project? → `QUICKSTART.md`
- Understand the code? → `API_DOCUMENTATION.md`
- Learn about the project? → `README.md`
- See technical details? → `PROJECT_SUMMARY.md`
- Run the analysis? → `main.py` or `run_analysis.bat/.sh`
- Explore interactively? → `AQI_3RDyr.ipynb`
- Contribute? → `CONTRIBUTING.md`
- Check versions? → `CHANGELOG.md`

---

**All files developed by: Moupriyo Jana**  
**Last updated: 2025**  
**Total Project Files: 22**
