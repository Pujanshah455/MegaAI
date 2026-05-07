import json
import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime

app = Flask(__name__)
CORS(app)  # Enable CORS to allow requests from your HTML files

# Path to the users.json file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
USERS_FILE = os.path.join(BASE_DIR, 'users.json')

def load_users():
    """Load users from the JSON file."""
    if not os.path.exists(USERS_FILE):
        return {}
    
    try:
        with open(USERS_FILE, 'r') as f:
            content = f.read().strip()
            if not content:
                return {}
            return json.loads(content)
    except (json.JSONDecodeError, IOError):
        return {}

def save_users(users):
    """Save users to the JSON file."""
    try:
        with open(USERS_FILE, 'w') as f:
            json.dump(users, f, indent=2)
        return True
    except IOError as e:
        print(f"Error saving users: {e}")
        return False

@app.route('/api/auth/register', methods=['POST'])
def register():
    data = request.get_json()
    
    if not data:
        return jsonify({"success": False, "error": "No data provided"}), 400
        
    username = data.get('username')
    password = data.get('password')
    email = data.get('email')
    
    if not all([username, password, email]):
        return jsonify({"success": False, "error": "Missing required fields"}), 400
        
    users = load_users()
    
    if username in users:
        return jsonify({"success": False, "error": "Username already exists"}), 409
        
    # Create new user entry
    users[username] = {
        "email": email,
        "password": password,
        "created_at": datetime.now().isoformat()
    }
    
    if save_users(users):
        return jsonify({"success": True, "message": "User registered successfully"})
    else:
        return jsonify({"success": False, "error": "Failed to save user data"}), 500

@app.route('/api/auth/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    
    users = load_users()
    
    if username in users and users[username].get('password') == password:
        return jsonify({"success": True, "user": {"username": username, "email": users[username].get('email')}})
    
    return jsonify({"success": False, "error": "Invalid username or password"}), 401

if __name__ == '__main__':
    print(f"Server running on http://localhost:5000")
    print(f"Saving data to: {os.path.abspath(USERS_FILE)}")
    app.run(port=5000, debug=True)