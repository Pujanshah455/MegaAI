#!/usr/bin/env python3
"""
Quick launcher for Finance Advisor with optimizations
"""

import os
import sys
import time

def check_dependencies():
    """Check if required dependencies are installed"""
    print("🔍 Checking dependencies...")
    
    try:
        import streamlit
        import pandas
        import plotly
        print("✅ All dependencies found!")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("\nPlease install requirements:")
        print("  pip install -r requirements.txt")
        return False

def launch_finance_advisor():
    """Launch the Finance Advisor app"""
    print("\n🚀 Launching Finance Advisor...")
    print("=" * 50)
    
    # Get the directory of this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    app_path = os.path.join(script_dir, 'AI Finance Advisor', 'finance_advisor_streamlit.py')
    
    if not os.path.exists(app_path):
        print(f"❌ App file not found: {app_path}")
        return False
    
    print(f"📂 App location: {app_path}")
    print("\n⏳ Starting Streamlit server...")
    print("=" * 50)
    print("\n🌐 Access the app at:")
    print("   http://localhost:8510")
    print("\n💡 Tip: Press Ctrl+C to stop the server")
    print("=" * 50)
    print()
    
    # Launch Streamlit
    import subprocess
    try:
        # Use the same Python interpreter that's running this script
        process = subprocess.Popen([sys.executable, '-m', 'streamlit', 'run', app_path, '--server.port=8510'])
        process.wait()
        return True
    except Exception as e:
        print(f"❌ Error launching app: {e}")
        return False

def main():
    """Main function"""
    print("=" * 50)
    print("💰 MEGA AI FINANCE ADVISOR")
    print("=" * 50)
    print()
    
    # Check dependencies
    if not check_dependencies():
        return 1
    
    # Launch the app
    if launch_finance_advisor():
        print("\n✅ Finance Advisor launched successfully!")
        return 0
    else:
        print("\n❌ Failed to launch Finance Advisor")
        return 1

if __name__ == "__main__":
    sys.exit(main())