# Test script to verify API endpoints
# Run this after starting the Flask server

import requests
import json

API_BASE = "http://localhost:5000/api"

print("=" * 60)
print("🧪 Testing MegaAI API Endpoints")
print("=" * 60)

# Test 1: Health Check
print("\n1. Testing Health Check...")
try:
    response = requests.get(f"{API_BASE.replace('/api', '')}/api/health")
    if response.status_code == 200:
        result = response.json()
        print(f"✓ Status: {result['status']}")
        print(f"✓ Models: {result['models_loaded']}")
    else:
        print(f"✗ Failed: {response.status_code}")
except Exception as e:
    print(f"✗ Error: {e}")
    print("  Make sure Flask server is running: python api_server.py")

# Test 2: BMI Calculator
print("\n2. Testing BMI Calculator...")
try:
    data = {"height": 170, "weight": 65}
    response = requests.post(f"{API_BASE}/health/bmi", json=data)
    if response.status_code == 200:
        result = response.json()
        print(f"✓ BMI: {result['bmi']}")
        print(f"✓ Category: {result['category']}")
    else:
        print(f"✗ Failed: {response.status_code}")
except Exception as e:
    print(f"✗ Error: {e}")

# Test 3: Diabetes Prediction
print("\n3. Testing Diabetes Prediction...")
try:
    data = {
        "pregnancies": 1,
        "glucose": 120,
        "bloodPressure": 70,
        "skinThickness": 20,
        "insulin": 80,
        "bmi": 25,
        "diabetesPedigreeFunction": 0.5,
        "age": 30
    }
    response = requests.post(f"{API_BASE}/health/diabetes", json=data)
    if response.status_code == 200:
        result = response.json()
        print(f"✓ Result: {result['result']}")
        print(f"✓ Message: {result['message']}")
    else:
        print(f"✗ Failed: {response.status_code}")
except Exception as e:
    print(f"✗ Error: {e}")

# Test 4: Budget Calculator
print("\n4. Testing Budget Calculator...")
try:
    data = {
        "income": 50000,
        "housing": 15000,
        "food": 8000,
        "transport": 5000,
        "utilities": 3000,
        "entertainment": 4000
    }
    response = requests.post(f"{API_BASE}/finance/budget", json=data)
    if response.status_code == 200:
        result = response.json()
        print(f"✓ Savings Rate: {result['savingsRate']}%")
        print(f"✓ Remaining: ₹{result['remaining']}")
    else:
        print(f"✗ Failed: {response.status_code}")
except Exception as e:
    print(f"✗ Error: {e}")

# Test 5: Spam Detection
print("\n5. Testing Spam Detection...")
try:
    data = {"message": "Congratulations! You won $1000. Click here to claim."}
    response = requests.post(f"{API_BASE}/spam/detect", json=data)
    if response.status_code == 200:
        result = response.json()
        print(f"✓ Result: {result['result']}")
        print(f"✓ Confidence: {result['confidence']:.2f}%")
    else:
        print(f"✗ Failed: {response.status_code}")
except Exception as e:
    print(f"✗ Error: {e}")

print("\n" + "=" * 60)
print("✅ API Testing Complete!")
print("=" * 60)
print("\nIf all tests passed, your backend is working correctly!")
print("You can now use the frontend at: app.html")
print("=" * 60)
