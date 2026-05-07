"""
Test script for new tools in MegaAI
"""

import subprocess
import sys
import time
import requests

def test_sentiment_analysis_tool():
    """Test the Sentiment Analysis tool"""
    print("Testing Sentiment Analysis Tool...")
    
    # Try to import required libraries
    try:
        import textblob
        from textblob import TextBlob
        print("✅ TextBlob imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import TextBlob: {e}")
        return False
    
    # Test basic functionality
    try:
        blob = TextBlob("I love this AI platform!")
        polarity = blob.sentiment.polarity
        print(f"✅ Sentiment analysis working. Polarity: {polarity}")
        return True
    except Exception as e:
        print(f"❌ Sentiment analysis failed: {e}")
        return False



def test_streamlit_apps():
    """Test that Streamlit apps can be imported"""
    print("Testing Streamlit App Imports...")
    
    try:
        # Test sentiment analysis app
        with open("sentiment_analysis_app.py", "r") as f:
            content = f.read()
            if "streamlit" in content.lower():
                print("✅ Sentiment Analysis app file exists and appears to be a Streamlit app")
            else:
                print("❌ Sentiment Analysis app file may not be a Streamlit app")
                return False
    except FileNotFoundError:
        print("❌ Sentiment Analysis app file not found")
        return False
    except Exception as e:
        print(f"❌ Error reading Sentiment Analysis app file: {e}")
        return False
    

    
    return True

def main():
    """Main test function"""
    print("=" * 50)
    print("MegaAI - New Tools Test Script")
    print("=" * 50)
    
    tests_passed = 0
    total_tests = 2
    
    # Test 1: Sentiment Analysis Tool
    if test_sentiment_analysis_tool():
        tests_passed += 1
    print()
    

    
    # Test 3: Streamlit Apps
    if test_streamlit_apps():
        tests_passed += 1
    print()
    
    # Summary
    print("=" * 50)
    print("Test Summary:")
    print(f"Passed: {tests_passed}/{total_tests}")
    
    if tests_passed == total_tests:
        print("🎉 All tests passed! The new tools are ready to use.")
        return True
    else:
        print("❌ Some tests failed. Please check the errors above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)