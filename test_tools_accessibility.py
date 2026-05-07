"""
Test script to check if all tools are accessible
"""
import requests
import time

TOOL_URLS = {
    'Health Assistant': 'http://localhost:8501',
    'Diet & Recipe Assistant': 'http://localhost:8502',
    'Finance Advisor': 'http://localhost:8503',
    'Stock Price Predictor': 'http://localhost:8504',
    'Scholar Assistant': 'http://localhost:8505',
    'Spam Detection': 'http://localhost:8506',
    'Resume Screening': 'http://localhost:8507',
    'Image Caption Generator': 'http://localhost:8508',
    'Astro-AI Kundli': 'http://localhost:8509',
    'AI Chatbot': 'http://localhost:8510',
    'Flask API Server': 'http://localhost:5000',
}

def test_tool(name, url):
    """Test if a tool is accessible"""
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            return True, "✅ Running"
        else:
            return False, f"❌ Status: {response.status_code}"
    except requests.exceptions.ConnectionError:
        return False, "❌ Not running"
    except requests.exceptions.Timeout:
        return False, "⚠️  Timeout"
    except Exception as e:
        return False, f"❌ Error: {str(e)}"

def main():
    print("=" * 60)
    print("🔍 MegaAI Tool Accessibility Test")
    print("=" * 60)
    print()
    
    results = []
    
    for name, url in TOOL_URLS.items():
        print(f"Testing {name}...", end=" ")
        success, message = test_tool(name, url)
        results.append((name, url, success, message))
        print(message)
        time.sleep(0.5)
    
    print()
    print("=" * 60)
    print("📊 Summary")
    print("=" * 60)
    
    running_count = sum(1 for _, _, success, _ in results if success)
    total_count = len(results)
    
    print(f"Running: {running_count}/{total_count}")
    print()
    
    if running_count == total_count:
        print("✅ All tools are accessible!")
    else:
        print("⚠️  Some tools are not accessible:")
        print()
        for name, url, success, message in results:
            if not success:
                print(f"  • {name}: {message}")
                print(f"    URL: {url}")
        print()
        print("💡 Make sure to run: python launch_all_tools.py")
    
    print("=" * 60)

if __name__ == "__main__":
    main()
