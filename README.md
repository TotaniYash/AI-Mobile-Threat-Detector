# Fields ML Project - Mobile Device Security Analysis

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A comprehensive machine learning project for detecting anomalous behavior in mobile devices using multiple clustering and outlier detection algorithms. This system analyzes process execution patterns to identify potentially compromised devices.

## 🎯 Project Overview

This project implements a multi-algorithm approach to mobile device security analysis, specifically designed to detect devices that may be compromised by malware such as Pegasus spyware. By analyzing process execution patterns from device scans, the system can identify anomalous behaviors that might indicate security breaches.

### Key Features

- **Multi-Algorithm Detection**: Combines 7 different anomaly detection methods
- **Comprehensive Analysis**: Statistical, behavioral, and signature-based detection
- **Known Threat Detection**: Comparison against Amnesty Tech's Pegasus process list
- **Automated Analysis**: End-to-end pipeline from data loading to results
- **Visualization Support**: Statistical plots and clustering visualizations
- **Modular Architecture**: Clean, maintainable code structure

## 🏗️ Project Structure

```
Fields_ML_Project/
├── README.md                          # This file
├── requirements.txt                   # Python dependencies
├── main.py                           # Main execution script
├── config/
│   └── known_processes.txt           # Known malicious processes (Amnesty Tech)
├── src/                              # Source code modules
│   ├── __init__.py
│   ├── clustering/                   # Clustering algorithms
│   │   ├── __init__.py
│   │   ├── kmeans_analysis.py        # K-means clustering analysis
│   │   ├── dbscan_analysis.py        # DBSCAN clustering analysis
│   │   └── visualization.py          # Clustering visualization utilities
│   ├── anomaly_detection/            # Anomaly detection algorithms
│   │   ├── __init__.py
│   │   ├── lof_detector.py          # Local Outlier Factor detection
│   │   ├── statistical_analyzer.py  # Statistical anomaly detection
│   │   ├── fuzzy_matcher.py         # Fuzzy string matching detection
│   │   └── amnesty_comparator.py    # Known malicious process comparison
│   ├── analysis/                     # Basic analysis utilities
│   │   ├── __init__.py
│   │   └── simple_counting.py       # Process frequency analysis
│   └── utils/                        # Utility functions
│       ├── __init__.py
│       └── output_formatter.py      # Result formatting utilities
├── data/                             # Data directory
│   └── .gitkeep                     # Placeholder (place CSV files here)
├── output/                           # Output directory
│   ├── statistics/                  # Statistical analysis plots
│   └── results/                     # Analysis results
└── docs/                            # Documentation
    └── algorithms.md                # Detailed algorithm explanations
```

## 🔬 Detection Algorithms

### 1. **K-means Clustering**
- Identifies devices in minority clusters
- Assumes majority behavior is normal
- Detects devices with unusual process execution patterns

### 2. **DBSCAN Clustering**
- Density-based clustering with automatic outlier detection
- Identifies true outliers that don't belong to any cluster
- Robust to noise and varying cluster sizes

### 3. **Local Outlier Factor (LOF)**
- Detects local anomalies based on neighborhood density
- Excellent for finding subtle anomalies
- Process-level and device-level detection

### 4. **Statistical Analysis**
- Isolation Forest on process count statistics
- Change point detection for behavioral analysis
- Statistical visualization of device behavior

### 5. **Fuzzy String Matching**
- Detects suspicious process names
- Identifies malware using similar names to legitimate processes
- Phonetic similarity and pattern analysis

### 6. **Amnesty Tech Comparison**
- Compares against known Pegasus processes
- Fuzzy matching for process name variations
- Based on real-world threat intelligence

### 7. **Simple Counting**
- Identifies high-frequency process executions
- Catches obvious anomalies like process crashes
- Simple but effective baseline method

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/TotaniYash/Fields_ML_Project.git
   cd Fields_ML_Project
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Prepare your data**:
   - Place your CSV data file in the `data/` directory
   - Update the file path in `main.py` if needed

### Data Format

Your CSV file should contain the following columns:

| Column | Description | Example |
|--------|-------------|---------|
| `device` | Device identifier | "Device01", "iPhone_123" |
| `scan` | Scan number/identifier | 1, 2, 3, "scan_001" |
| `procName` | Process name | "com.apple.camera", "malicious_proc" |
| `scan_proc_count` | Process count in scan | 1, 5, 10 |
| `timestamp` | Timestamp (optional) | "2024-01-01 12:00:00" |

### Usage

1. **Basic execution**:
   ```bash
   python main.py
   ```

2. **With custom data file**:
   ```python
   # Edit main.py and change the csv_file variable
   csv_file = "data/your_data.csv"
   ```

3. **Generate statistical plots**:
   ```python
   # In statistical_analyzer.py, set create_plots=True
   analyze_df(df, create_plots=True, output_dir='output/statistics')
   ```

## 📊 Output Interpretation

### Console Output

The system provides detailed console output including:
- Data loading statistics
- Progress for each algorithm
- Detected anomalies summary
- Final results formatted for readability

### Result Categories

- **Devices with rare processes**: K-means minority clusters
- **Devices with unusual crashing processes**: LOF device-level anomalies
- **Processes that crash unusually**: LOF process-level anomalies
- **Statistical behavior anomalies**: Isolation Forest results
- **Suspicious process names**: Fuzzy matching results

### Confidence Levels

- **High confidence**: Devices detected by 3+ algorithms
- **Medium confidence**: Devices detected by 2 algorithms
- **Investigate further**: Single-algorithm detections
- **Critical**: Any Amnesty Tech matches (immediate attention required)

## 🔧 Configuration

### Algorithm Parameters

You can adjust algorithm parameters in `main.py`:

```python
# K-means clustering
get_devices_not_in_top_clusters(df, n_clusters=10, top_n=2)

# DBSCAN
anomalous_devices_DBSCAN(df, pca_components=10, k=5, show_plot=False)

# LOF
lof_outliers(df, count_thresh=30, contamination=0.01)

# Statistical analysis
analyze_df(df, anomaly_percentage=0.15, create_plots=False)

# Fuzzy matching
detect_anomalous_devices(df, n=8, threshold=85)
```

### Output Directories

- `output/statistics/`: Statistical analysis plots
- `output/results/`: Analysis results and reports
- Configure paths in the respective modules

## 🧪 Example Use Cases

### Mobile Device Security Audit
```python
# Analyze a fleet of corporate devices
python main.py
# Review devices detected by multiple algorithms
# Investigate Amnesty Tech matches immediately
```

### Malware Research
```python
# Focus on process-level anomalies
# Enable statistical plots for detailed analysis
# Use fuzzy matching to find process name variations
```

### Incident Response
```python
# Quick scan of suspected devices
# Cross-reference with known threat signatures
# Generate visualizations for reporting
```

## 📈 Performance Considerations

- **Dataset size**: Optimized for datasets up to 1M rows
- **Memory usage**: ~2-4GB RAM for typical datasets
- **Processing time**: 5-15 minutes depending on data size
- **Scaling**: Consider sampling for very large datasets

## 🤝 Contributing

Contributions are welcome! Please feel free to submit pull requests or open issues for:

- New anomaly detection algorithms
- Performance improvements
- Additional visualization features
- Bug fixes and improvements

### Development Setup

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes and test thoroughly
4. Submit a pull request with a clear description

## 📚 References

- [Amnesty Tech Pegasus Investigation](https://www.amnesty.org/en/latest/research/2021/07/forensic-methodology-report-how-to-catch-nso-groups-pegasus/)
- [DBSCAN Algorithm](https://en.wikipedia.org/wiki/DBSCAN)
- [Local Outlier Factor](https://en.wikipedia.org/wiki/Local_outlier_factor)
- [Isolation Forest](https://en.wikipedia.org/wiki/Isolation_forest)

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**TotaniYash**
- GitHub: [@TotaniYash](https://github.com/TotaniYash)

## 🙏 Acknowledgments

- Amnesty Tech for their groundbreaking work on Pegasus detection
- The scikit-learn community for excellent ML tools
- Contributors to the various open-source libraries used

---

**⚠️ Disclaimer**: This tool is for legitimate security research and device monitoring purposes only. Ensure you have proper authorization before analyzing any devices.
