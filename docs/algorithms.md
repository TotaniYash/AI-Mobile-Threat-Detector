# Algorithm Documentation


This document explains the different anomaly detection algorithms used in the Fields ML Project.

## Overview

The project implements multiple complementary anomaly detection techniques to identify potentially compromised mobile devices based on their process execution patterns.

## Algorithms

### 1. K-means Clustering (`src/clustering/kmeans_analysis.py`)

**Purpose**: Identifies devices that don't belong to the largest clusters (majority behavior).

**How it works**:
- Creates a feature matrix where rows are (device, scan) pairs and columns are process names
- Counts how many times each process appears in each scan
- Standardizes the features using StandardScaler
- Applies K-means clustering (default: 10 clusters)
- Identifies devices that belong to smaller clusters (not in top 2 largest)

**Assumption**: Most devices exhibit similar, normal behavior patterns. Anomalous devices will form smaller, separate clusters.

### 2. DBSCAN Clustering (`src/clustering/dbscan_analysis.py`)

**Purpose**: Identifies outlier devices using density-based clustering.

**How it works**:
- Creates the same feature matrix as K-means
- Applies PCA for dimensionality reduction (default: 10 components)
- Uses k-distance graph to automatically determine optimal eps parameter
- Runs DBSCAN clustering
- Labels points that don't belong to any cluster as anomalies (noise points)

**Advantage**: Automatically determines the number of clusters and identifies true outliers.

### 3. Local Outlier Factor (LOF) (`src/anomaly_detection/lof_detector.py`)

**Purpose**: Detects processes that behave abnormally compared to their local neighborhood.

**How it works**:
- Creates feature vectors for each (device, scan) pair
- Calculates local density for each point
- Identifies points with significantly lower density than their neighbors
- Filters results to focus on high-frequency anomalous processes

**Strength**: Good at finding local anomalies that might be missed by global methods.

### 4. Statistical Analysis (`src/anomaly_detection/statistical_analyzer.py`)

**Purpose**: Uses statistical methods and isolation forest to detect anomalous behavior patterns.

**How it works**:
- Calculates the difference between total process count and unique process count per scan
- Computes mean and standard deviation of this difference for each device
- Uses Isolation Forest to identify devices with unusual statistical patterns
- Optionally creates visualizations with change point detection

**Focus**: Detects devices with unusual process repetition patterns.

### 5. Fuzzy String Matching (`src/anomaly_detection/fuzzy_matcher.py`)

**Purpose**: Identifies devices running processes with suspicious names.

**How it works**:
- Groups similar process names using phonetic similarity (Soundex) and fuzzy matching
- Scores devices based on rarity of their processes
- Looks for suspicious naming patterns (special characters, unusual endings)
- Returns devices with the highest suspicion scores

**Use case**: Catches malware that uses process names similar to legitimate ones but with slight variations.

### 6. Amnesty Tech Comparison (`src/anomaly_detection/amnesty_comparator.py`)

**Purpose**: Compares processes against known malicious processes from the Pegasus project.

**How it works**:
- Loads a list of known malicious process names
- Uses fuzzy matching to find similar process names in the dataset
- Accounts for slight variations in naming
- Reports devices running processes that match known malicious ones

**Data source**: Based on processes identified by Amnesty Tech in their Pegasus investigation.

### 7. Simple Counting (`src/analysis/simple_counting.py`)

**Purpose**: Identifies processes that appear with unusually high frequency.

**How it works**:
- Counts how many times each process appears in each (device, scan) pair
- Filters to show only processes that exceed a threshold count
- Simple but effective for catching obvious anomalies

**Rationale**: Malicious processes often run repeatedly or crash frequently.

## Combining Results

The main script runs all algorithms and provides:
- Individual results from each method
- Summary statistics showing how many devices each method identified
- Formatted output for easy interpretation

The combination of multiple methods provides:
- **Robustness**: Different algorithms catch different types of anomalies
- **Confidence**: Devices identified by multiple methods are more likely to be truly anomalous
- **Comprehensive coverage**: Statistical, behavioral, and signature-based detection

## Interpretation Guidelines

- **High confidence**: Devices identified by 3+ methods
- **Medium confidence**: Devices identified by 2 methods
- **Investigate further**: Devices identified by 1 method, especially statistical or LOF
- **Process-level anomalies**: Check LOF process results for specific suspicious processes
- **Known threats**: Any matches from Amnesty Tech comparison require immediate attention
