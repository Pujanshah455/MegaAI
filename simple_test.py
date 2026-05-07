"""
Simple test script for new tools in MegaAI
"""

import sys

def test_sentiment_analysis():
    """Test the Sentiment Analysis tool"""
    print("Testing Sentiment Analysis Tool...")
    
    try:
        from textblob import TextBlob
        print("✅ TextBlob imported successfully")
        
        # Test basic functionality
        blob = TextBlob("I love this AI platform!")
        polarity = blob.sentiment.polarity
        print(f"✅ Sentiment analysis working. Polarity: {polarity}")
        return True
    except Exception as e:
        print(f"❌ Sentiment analysis failed: {e}")
        return False



def main():
    """Main test function"""
    print("=" * 50)
    print("MegaAI - Simple Test for New Tools")
    print("=" * 50)
    
    tests_passed = 0
    total_tests = 1
    
    # Test 1: Sentiment Analysis Tool
    if test_sentiment_analysis():
        tests_passed += 1
    print()
    

    
    # Summary
    print("=" * 50)
    print("Test Summary:")
    print(f"Passed: {tests_passed}/{total_tests}")
    
    if tests_passed == total_tests:
        print("🎉 All tests passed! The new tool is ready to use.")
        return True
    else:
        print("❌ Some tests failed. Please check the errors above.")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)