"""
Test script to verify the project structure and imports.
Run this to check if everything is set up correctly.
"""

import os
import sys

def test_project_structure():
    """Test if all required directories and files exist."""
    print("Testing project structure...")
    
    required_files = [
        "README.md",
        "requirements.txt", 
        "main.py",
        "config/known_processes.txt",
        "src/__init__.py",
        "src/clustering/__init__.py",
        "src/clustering/kmeans_analysis.py",
        "src/clustering/dbscan_analysis.py",
        "src/clustering/visualization.py",
        "src/anomaly_detection/__init__.py",
        "src/anomaly_detection/lof_detector.py",
        "src/anomaly_detection/statistical_analyzer.py",
        "src/anomaly_detection/fuzzy_matcher.py",
        "src/anomaly_detection/amnesty_comparator.py",
        "src/analysis/__init__.py",
        "src/analysis/simple_counting.py",
        "src/utils/__init__.py",
        "src/utils/output_formatter.py",
        "docs/algorithms.md"
    ]
    
    missing_files = []
    for file_path in required_files:
        if not os.path.exists(file_path):
            missing_files.append(file_path)
    
    if missing_files:
        print("❌ Missing files:")
        for file in missing_files:
            print(f"   - {file}")
        return False
    else:
        print("✅ All required files present")
        return True

def test_imports():
    """Test if the imports work correctly."""
    print("\\nTesting imports...")
    
    # Add src to path
    src_path = os.path.join(os.path.dirname(__file__), 'src')
    if src_path not in sys.path:
        sys.path.insert(0, src_path)
    
    try:
        # Test each module import
        modules = [
            "clustering.kmeans_analysis",
            "clustering.dbscan_analysis", 
            "clustering.visualization",
            "anomaly_detection.lof_detector",
            "anomaly_detection.statistical_analyzer",
            "anomaly_detection.fuzzy_matcher",
            "anomaly_detection.amnesty_comparator",
            "analysis.simple_counting",
            "utils.output_formatter"
        ]
        
        for module in modules:
            try:
                __import__(module)
                print(f"✅ {module}")
            except ImportError as e:
                print(f"❌ {module}: {e}")
                return False
        
        print("✅ All imports successful")
        return True
        
    except Exception as e:
        print(f"❌ Import test failed: {e}")
        return False

def main():
    """Run all tests."""
    print("Fields ML Project - Structure Test")
    print("=" * 40)
    
    structure_ok = test_project_structure()
    imports_ok = test_imports()
    
    print("\\n" + "=" * 40)
    if structure_ok and imports_ok:
        print("🎉 All tests passed! Project is ready to use.")
        print("\\nNext steps:")
        print("1. Place your CSV data file in the 'data/' directory")
        print("2. Run 'python main.py' to start the analysis")
    else:
        print("⚠️  Some tests failed. Please check the issues above.")
        print("\\nTry running the setup script:")
        print("  bash setup.sh")

if __name__ == "__main__":
    main()
