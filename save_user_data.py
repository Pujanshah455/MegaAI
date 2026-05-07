import json
import os
from datetime import datetime

def save_user_to_json(username, password, email, full_name=None):
    """
    Save user data to users.json file
    """
    # Create user object
    user_data = {
        "username": username,
        "password": password,  # In a real app, this should be hashed
        "email": email,
        "full_name": full_name,
        "created_at": datetime.now().isoformat(),
        "last_login": None
    }
    
    # Check if users.json exists
    users_file = 'users.json'
    if os.path.exists(users_file):
        # Load existing data
        with open(users_file, 'r') as file:
            try:
                users = json.load(file)
            except json.JSONDecodeError:
                users = []
    else:
        # Create new list if file doesn't exist
        users = []
    
    # Check if user already exists
    for user in users:
        if user['username'] == username:
            return {"success": False, "error": "Username already exists"}
    
    # Add new user
    users.append(user_data)
    
    # Write back to file
    with open(users_file, 'w') as file:
        json.dump(users, file, indent=2)
    
    return {"success": True, "message": "User registered successfully"}

def authenticate_user(username, password):
    """
    Authenticate user against users.json file
    """
    users_file = 'users.json'
    if not os.path.exists(users_file):
        return {"success": False, "error": "No users found"}
    
    with open(users_file, 'r') as file:
        try:
            users = json.load(file)
        except json.JSONDecodeError:
            return {"success": False, "error": "Invalid user data file"}
    
    # Find user
    for user in users:
        if user['username'] == username and user['password'] == password:
            # Update last login
            user['last_login'] = datetime.now().isoformat()
            
            # Save updated data
            with open(users_file, 'w') as file:
                json.dump(users, file, indent=2)
            
            return {
                "success": True, 
                "user": {
                    "username": user['username'],
                    "email": user['email'],
                    "full_name": user['full_name']
                }
            }
    
    return {"success": False, "error": "Invalid username or password"}

if __name__ == "__main__":
    # Test the functions
    print("Testing user registration...")
    result = save_user_to_json("testuser", "password123", "test@example.com", "Test User")
    print(result)
    
    print("\nTesting user authentication...")
    auth_result = authenticate_user("testuser", "password123")
    print(auth_result)