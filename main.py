"""
Main execution script for Fields ML Project - Mobile Device Security Analysis.

This script runs various anomaly detection algorithms on mobile device process data
to identify potentially compromised devices.
"""

import os
import sys
import pandas as pd

# Add src directory to Python path for imports
src_path = os.path.join(os.path.dirname(__file__), 'src')
if src_path not in sys.path:
    sys.path.insert(0, src_path)

from clustering.kmeans_analysis import get_devices_not_in_top_clusters
from clustering.dbscan_analysis import anomalous_devices_DBSCAN
from anomaly_detection.lof_detector import lof_outliers
from anomaly_detection.statistical_analyzer import analyze_df
from anomaly_detection.fuzzy_matcher import detect_anomalous_devices
from anomaly_detection.amnesty_comparator import detect_fuzzy_matched_processes
from analysis.simple_counting import filter_high_process_counts
from utils.output_formatter import print_analysis_results, print_summary_statistics


def load_data(csv_file):
    """
    Load and validate the input CSV data.
    
    Parameters:
        csv_file (str): Path to the CSV file
        
    Returns:
        pd.DataFrame: Loaded dataframe
    """
    try:
        df = pd.read_csv(csv_file)
        required_columns = ['device', 'scan', 'procName']
        
        for col in required_columns:
            if col not in df.columns:
                raise ValueError(f"Required column '{col}' not found in CSV file")
        
        print(f"Successfully loaded data: {len(df)} rows, {len(df.columns)} columns")
        print(f"Unique devices: {df['device'].nunique()}")
        print(f"Unique processes: {df['procName'].nunique()}")
        return df
        
    except FileNotFoundError:
        print(f"Error: CSV file '{csv_file}' not found.")
        print("Please place your data file in the 'data/' directory.")
        sys.exit(1)
    except Exception as e:
        print(f"Error loading data: {e}")
        sys.exit(1)


def run_analysis(df):
    """
    Run all anomaly detection algorithms on the dataset.
    
    Parameters:
        df (pd.DataFrame): Input dataframe
        
    Returns:
        dict: Results from all analysis methods
    """
    print("\\n" + "="*60)
    print("RUNNING ANOMALY DETECTION ANALYSIS")
    print("="*60)
    
    results = {}
    
    # 1. Amnesty Tech Comparison
    print("\\n1. Comparing against known malicious processes...")
    known_proc_file = "config/known_processes.txt"
    try:
        proc_matches, device_map = detect_fuzzy_matched_processes(df, known_proc_file, threshold=100)
        if proc_matches:
            print(f"   Found {len(proc_matches)} matches with known malicious processes")
            for proc, match, score in proc_matches:
                devices = device_map.get(proc, [])
                print(f"   - {proc} -> {match} (score: {score}, devices: {len(devices)})")
        else:
            print("   No matches found with known malicious processes")
        results['amnesty_matches'] = device_map
    except Exception as e:
        print(f"   Error in Amnesty Tech comparison: {e}")
        results['amnesty_matches'] = {}
    
    # 2. Simple Counting Analysis
    print("\\n2. Running simple counting analysis...")
    try:
        counting_results = filter_high_process_counts(df, 100)
        results['high_count_processes'] = counting_results
        print(f"   Found {len(counting_results)} high-frequency process instances")
    except Exception as e:
        print(f"   Error in counting analysis: {e}")
        results['high_count_processes'] = pd.DataFrame()
    
    # 3. K-means Clustering Analysis
    print("\\n3. Running K-means clustering analysis...")
    try:
        kmeans_devices = get_devices_not_in_top_clusters(df)
        results['kmeans_anomalies'] = kmeans_devices
        print(f"   Identified {len(kmeans_devices)} devices in minority clusters")
    except Exception as e:
        print(f"   Error in K-means analysis: {e}")
        results['kmeans_anomalies'] = set()
    
    # 4. DBSCAN Clustering Analysis
    print("\\n4. Running DBSCAN clustering analysis...")
    try:
        dbscan_devices = anomalous_devices_DBSCAN(df, show_plot=False)
        results['dbscan_anomalies'] = set(dbscan_devices)
        print(f"   Identified {len(dbscan_devices)} outlier devices")
    except Exception as e:
        print(f"   Error in DBSCAN analysis: {e}")
        results['dbscan_anomalies'] = set()
    
    # 5. LOF Outlier Detection
    print("\\n5. Running LOF outlier detection...")
    try:
        lof_results = lof_outliers(df, count_thresh=30, contamination=0.01)
        lof_devices = set(lof_results['device'].unique()) if not lof_results.empty else set()
        lof_processes = set(lof_results['process'].unique()) if not lof_results.empty else set()
        results['lof_devices'] = lof_devices
        results['lof_processes'] = lof_processes
        print(f"   Identified {len(lof_devices)} anomalous devices and {len(lof_processes)} processes")
    except Exception as e:
        print(f"   Error in LOF analysis: {e}")
        results['lof_devices'] = set()
        results['lof_processes'] = set()
    
    # 6. Statistical Analysis
    print("\\n6. Running statistical analysis...")
    try:
        statistical_devices = analyze_df(df, create_plots=False, output_dir='output/statistics', 
                                       anomaly_percentage=0.15, verbose=False)
        results['statistical_anomalies'] = statistical_devices
        print(f"   Identified {len(statistical_devices)} statistically anomalous devices")
    except Exception as e:
        print(f"   Error in statistical analysis: {e}")
        results['statistical_anomalies'] = set()
    
    # 7. Fuzzy Search Analysis
    print("\\n7. Running fuzzy search analysis...")
    try:
        fuzzy_devices = detect_anomalous_devices(df, n=8, verbose=False)
        results['fuzzy_anomalies'] = fuzzy_devices
        print(f"   Identified {len(fuzzy_devices)} devices with suspicious process names")
    except Exception as e:
        print(f"   Error in fuzzy search analysis: {e}")
        results['fuzzy_anomalies'] = set()
    
    return results


def main():
    """
    Main execution function.
    """
    print("Fields ML Project - Mobile Device Security Analysis")
    print("="*60)
    
    # Configuration
    csv_file = "data/synthetic_iphone_latest.csv"  # Update this path as needed
    
    # Check if data file exists
    if not os.path.exists(csv_file):
        print(f"\\nData file not found: {csv_file}")
        print("Please place your CSV data file in the 'data/' directory.")
        print("Expected columns: device, scan, procName, scan_proc_count, timestamp")
        return
    
    # Load data
    df = load_data(csv_file)
    
    # Run analysis
    results = run_analysis(df)
    
    # Display results
    print("\\n" + "="*60)
    print("ANALYSIS RESULTS")
    print("="*60)
    
    print_analysis_results(
        results.get('kmeans_anomalies', set()),
        results.get('lof_devices', set()),
        results.get('lof_processes', set()),
        results.get('statistical_anomalies', set()),
        results.get('fuzzy_anomalies', set())
    )
    
    # Print summary
    summary_results = {
        'K-means Clustering': results.get('kmeans_anomalies', set()),
        'DBSCAN Clustering': results.get('dbscan_anomalies', set()),
        'LOF Devices': results.get('lof_devices', set()),
        'Statistical Analysis': results.get('statistical_anomalies', set()),
        'Fuzzy Matching': results.get('fuzzy_anomalies', set())
    }
    
    print_summary_statistics(summary_results)
    
    print("\\nAnalysis complete! Check the 'output/' directory for detailed results.")


if __name__ == "__main__":
    main()
