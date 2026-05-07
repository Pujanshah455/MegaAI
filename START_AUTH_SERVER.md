# Authentication Server Setup

## To start the authentication server:

1. Make sure you have Python and Flask installed:
   ```bash
   pip install flask
   ```

2. Run the authentication server:
   ```bash
   python user_api.py
   ```

3. The server will start on `http://localhost:5000`

## Endpoints:

- `POST /api/auth/register` - Register a new user
- `POST /api/auth/login` - Login a user
- `GET /api/users` - Get all users (for admin purposes)

## Data Storage:

- User data is stored in `users.json` file in the root directory
- The file is created automatically when the first user registers
- All user data persists between server restarts