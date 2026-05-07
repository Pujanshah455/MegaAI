"""
Verification script for MegaAI Streamlit apps
"""

import subprocess
import sys
import time
import threading

def test_app_launch(file_path, app_name):
    """Test if a Streamlit app can be launched"""
    print(f"Testing {app_name}...")
    
    try:
        # Try to launch the app with a timeout
        process = subprocess.Popen([
            sys.executable, "-m", "streamlit", "run", 
            file_path, "--server.port", "8599", 
            "--server.headless", "true"
        ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        
        # Give it a moment to start
        time.sleep(3)
        
        # Check if the process is still running
        if process.poll() is None:
            # Process is still running, which means it started successfully
            process.terminate()
            try:
                process.wait(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
            print(f"✅ {app_name} started successfully")
            return True
        else:
            # Process exited, check stderr
            stdout, stderr = process.communicate()
            print(f"❌ {app_name} failed to start: {stderr.decode()}")
            return False
            
    except Exception as e:
        print(f"❌ {app_name} failed to start: {e}")
        return False

def main():
    """Main verification function"""
    print("=" * 60)
    print("MegaAI - Streamlit Apps Verification")
    print("=" * 60)
    
    apps_to_test = [
        ("sentiment_analysis_app.py", "Sentiment Analysis Tool")
    ]
    
    passed = 0
    total = len(apps_to_test)
    
    for file_path, app_name in apps_to_test:
        if test_app_launch(file_path, app_name):
            passed += 1
        print()
    
    # Summary
    print("=" * 60)
    print("Verification Summary:")
    print(f"Passed: {passed}/{total}")
    
    if passed == total:
        print("🎉 All Streamlit apps can be launched successfully!")
        return True
    else:
        print("❌ Some apps failed to launch. Please check the errors above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)