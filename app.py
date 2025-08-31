#!/usr/bin/env python3
# Bug Demo Python file with intentional bugs

import os
import json
from flask import Flask, request, jsonify

app = Flask(__name__)

# FIXED: Security vulnerability - hardcoded secret
SECRET_KEY = os.environ.get('SECRET_KEY', os.urandom(24).hex())
app.config['SECRET_KEY'] = SECRET_KEY

# Bug 2: Logic error - global variable misuse
users = []
current_user = None

# Bug 3: Security vulnerability - SQL injection (simulated)
def find_user(username):
    # Simulated SQL query - in real app this would be vulnerable
    query = f"SELECT * FROM users WHERE username = '{username}'"
    # This is vulnerable to SQL injection
    return query

# Bug 4: Performance issue - inefficient data structure
def get_user_by_id(user_id):
    # Inefficient: linear search through list
    for user in users:
        if user['id'] == user_id:
            return user
    return None

# FIXED: Logic error - improper error handling
@app.route('/api/users', methods=['GET'])
def get_users():
    try:
        # FIXED: Add pagination for better performance
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        
        start_idx = (page - 1) * per_page
        end_idx = start_idx + per_page
        paginated_users = users[start_idx:end_idx]
        
        return jsonify({
            'users': paginated_users,
            'page': page,
            'per_page': per_page,
            'total': len(users)
        })
    except (ValueError, TypeError) as e:
        # FIXED: Specific exception handling
        return jsonify({"error": f"Invalid pagination parameters: {str(e)}"}), 400
    except Exception as e:
        # FIXED: Log the actual error for debugging
        app.logger.error(f"Error in get_users: {str(e)}")
        return jsonify({"error": "Internal server error"}), 500

# Bug 6: Security vulnerability - XSS injection
@app.route('/api/users', methods=['POST'])
def create_user():
    data = request.get_json()
    
    # Security issue: no input validation
    username = data.get('username', '')
    password = data.get('password', '')
    
    # Logic error: no duplicate username check
    user = {
        'id': len(users) + 1,
        'username': username,
        'password': password  # Security issue: storing plain text password
    }
    
    users.append(user)
    return jsonify(user), 201

# Bug 7: Logic error - improper authentication
@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username', '')
    password = data.get('password', '')
    
    # Logic error: weak password validation
    if len(password) > 0:  # Should check minimum length and complexity
        global current_user
        current_user = username
        return jsonify({"message": "Login successful"})
    
    return jsonify({"error": "Invalid credentials"}), 401

# Bug 8: Performance issue - memory leak
@app.route('/api/logout', methods=['POST'])
def logout():
    global current_user
    # Bug: not clearing user data properly
    current_user = None
    # Should also clear any session data, tokens, etc.
    return jsonify({"message": "Logout successful"})

if __name__ == '__main__':
    # FIXED: Security issue - debug mode in production
    debug_mode = os.environ.get('FLASK_DEBUG', 'False').lower() == 'true'
    host = os.environ.get('FLASK_HOST', '127.0.0.1')
    port = int(os.environ.get('FLASK_PORT', 5000))
    
    app.run(debug=debug_mode, host=host, port=port)
