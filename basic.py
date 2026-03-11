# from flask import Flask

# app = Flask(__name__)
# @app.route('/')
# def hello_class():
#     return '<h1>Hello, Class!</h1>'


# @app.route('/test', methods=['GET'])
# def test():
#     return "Test"

# if __name__ == '__main__':
#     app.run(debug=True)



from flask import Flask, request, jsonify
app = Flask(__name__)

# In-memory database
users = []
user_id_counter = 1

@app.route("/")
def index():
    return "<h1>User Management System</h1><p>Welcome to the minimal user management API!</p>"

# Helper function to find a user by ID
def find_user(user_id):
    for user in users:
        if user["id"] == user_id:
            return user
    return None

# GET /users - Get all users
@app.route("/users", methods=["GET"])
def get_users():
    return jsonify(users), 200

# GET /users/:id - Get a single user
@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = find_user(user_id)
    if user:
        return jsonify(user), 200
    return jsonify({"error": "User not found"}), 404

# POST /users - Create a new user
@app.route("/users", methods=["POST"])
def create_user():
    global user_id_counter
    data = request.get_json()
    if not data or "name" not in data or "email" not in data:
        return jsonify({"error": "Name and email are required"}), 400
    new_user = {
        "id": user_id_counter,
        "name": data["name"],
        "email": data["email"]
    }
    users.append(new_user)
    user_id_counter += 1
    return jsonify(new_user), 201

# PUT /users/:id - Update a user
@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    user = find_user(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    
    data = request.get_json()
    if "name" in data:
        user["name"] = data["name"]
    if "email" in data:
        user["email"] = data["email"]
        
    return jsonify(user), 200

# DELETE /users/:id - Delete a user
@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    user = find_user(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    
    users.remove(user)
    return jsonify({"message": "User deleted"}), 200

if __name__ == "__main__":
    app.run(debug=True)
