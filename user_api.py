from flask import Flask, request, jsonify
import json
import os
from datetime import datetime
from save_user_data import save_user_to_json, authenticate_user

app = Flask(__name__)

@app.route('/api/auth/register', methods=['POST'])
def register():
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        email = data.get('email')
        
        if not username or not password or not email:
            return jsonify({"success": False, "error": "Missing required fields"}), 400
        
        result = save_user_to_json(username, password, email)
        if result["success"]:
            return jsonify(result), 200
        else:
            return jsonify(result), 400
            
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/api/auth/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        if not username or not password:
            return jsonify({"success": False, "error": "Missing username or password"}), 400
        
        result = authenticate_user(username, password)
        return jsonify(result), 200
            
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

@app.route('/api/users', methods=['GET'])
def get_users():
    """Get all users from users.json"""
    try:
        users_file = 'users.json'
        if os.path.exists(users_file):
            with open(users_file, 'r') as file:
                users = json.load(file)
            return jsonify({"success": True, "users": users}), 200
        else:
            return jsonify({"success": True, "users": []}), 200
    except Exception as e:
        return jsonify({"success": False, "error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)