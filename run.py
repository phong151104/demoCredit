"""
Credit Scoring System - Application Entry Point
Run with: streamlit run run.py
"""
import subprocess
import sys
from pathlib import Path


def main():
    """Launch the Streamlit application"""
    app_path = Path(__file__).parent / "app" / "main.py"
    
    subprocess.run([
        sys.executable, "-m", "streamlit", "run",
        str(app_path),
        "--server.port=8501",
        "--theme.primaryColor=#4A90D9",
        "--theme.backgroundColor=#0E1117",
        "--theme.secondaryBackgroundColor=#1A1F2E",
        "--theme.textColor=#FFFFFF"
    ])


if __name__ == "__main__":
    main()
