"""
Output formatting utilities for displaying analysis results.

This module provides functions to format and display the results
of various anomaly detection algorithms in a readable format.
"""


def format_set_with_line_breaks(s, max_items_per_line=7):
    """
    Format a set or list for display with line breaks.
    
    Parameters:
        s: Set or list to format
        max_items_per_line (int): Maximum items per line
        
    Returns:
        str: Formatted string with line breaks
    """
    if not s:
        return "(None)"
    items = sorted(str(item) for item in s)
    lines = [
        ", ".join(items[i:i+max_items_per_line])
        for i in range(0, len(items), max_items_per_line)
    ]
    return "\\n".join(lines)


def print_analysis_results(kmeans_devices, lof_devices, lof_processes, statistical_devices, fuzzy_devices):
    """
    Print the results of all analysis methods in a formatted way.
    
    Parameters:
        kmeans_devices: Set of devices identified by K-means clustering
        lof_devices: Set of devices identified by LOF
        lof_processes: Set of processes identified by LOF
        statistical_devices: Set of devices identified by statistical analysis
        fuzzy_devices: Set of devices identified by fuzzy matching
    """
    BOLD = '\\033[1m'
    UNDERLINE = '\\033[4m'
    END = '\\033[0m'

    output = (
        f"{BOLD}{UNDERLINE}Devices with rare processes:{END}\\n"
        f"{format_set_with_line_breaks(kmeans_devices)}\\n\\n"
        f"{BOLD}{UNDERLINE}Devices that have an unusual number of crashing processes:{END}\\n"
        f"{format_set_with_line_breaks(lof_devices)}\\n\\n"
        f"{BOLD}{UNDERLINE}Processes that crash an unusual number of times:{END}\\n"
        f"{format_set_with_line_breaks(lof_processes)}\\n\\n"
        f"{BOLD}{UNDERLINE}Devices that have unusual statistical process count behaviour:{END}\\n"
        f"{format_set_with_line_breaks(statistical_devices)}\\n\\n"
        f"{BOLD}{UNDERLINE}Devices which have strange letter combinations for processes:{END}\\n"
        f"{format_set_with_line_breaks(fuzzy_devices)}\\n"
    )
    print(output)


def print_summary_statistics(all_results):
    """
    Print summary statistics of the analysis results.
    
    Parameters:
        all_results (dict): Dictionary containing results from all analysis methods
    """
    print("\\n" + "="*60)
    print("ANALYSIS SUMMARY")
    print("="*60)
    
    for method_name, devices in all_results.items():
        if isinstance(devices, set):
            count = len(devices)
        else:
            count = len(set(devices)) if devices else 0
        print(f"{method_name}: {count} anomalous devices detected")
    
    # Find devices detected by multiple methods
    all_devices = set()
    for devices in all_results.values():
        if isinstance(devices, set):
            all_devices.update(devices)
        elif devices:
            all_devices.update(set(devices))
    
    print(f"\\nTotal unique anomalous devices: {len(all_devices)}")
    print("="*60)
