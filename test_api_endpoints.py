import requests
import json

# Test the registration endpoint
def test_registration():
    url = "http://localhost:5000/api/auth/register"
    payload = {
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpassword"
    }
    headers = {
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.post(url, data=json.dumps(payload), headers=headers)
        print("Registration Response:")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        print()
    except Exception as e:
        print(f"Error during registration test: {e}")
        print()

# Test the login endpoint
def test_login():
    url = "http://localhost:5000/api/auth/login"
    payload = {
        "username": "testuser",
        "password": "testpassword"
    }
    headers = {
        "Content-Type": "application/json"
    }
    
    try:
        response = requests.post(url, data=json.dumps(payload), headers=headers)
        print("Login Response:")
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.json()}")
        print()
    except Exception as e:
        print(f"Error during login test: {e}")
        print()

if __name__ == "__main__":
    print("Testing MegaAI Authentication API Endpoints")
    print("=" * 50)
    test_registration()
    test_login()