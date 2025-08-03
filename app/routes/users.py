from flask import Blueprint, request, jsonify
from app.services.user_service import (
    get_all_users,
    get_user_by_id,
    create_new_user,
    update_existing_user,
    delete_user_by_id,
    search_users_by_name,
    login_user
)
from app.utils.validators import validate_user_creation

user_bp = Blueprint("users", __name__)

# GET /users
@user_bp.route("/users", methods=["GET"])
def get_users():
    users = get_all_users()
    result = [{"id": u.id, "name": u.name, "email": u.email} for u in users]
    return jsonify(result), 200

# GET /user/<id>
@user_bp.route("/user/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = get_user_by_id(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify({"id": user.id, "name": user.name, "email": user.email}), 200

# POST /users
@user_bp.route("/users", methods=["POST"])
def create_user_route():
    data = request.get_json()
    errors = validate_user_creation(data)
    if errors:
        return jsonify({"errors": errors}), 400

    user, error = create_new_user(data)
    if error:
        return jsonify({"error": error}), 500

    return jsonify({"message": "User created", "id": user.id}), 201

# PUT /user/<id>
@user_bp.route("/user/<int:user_id>", methods=["PUT"])
def update_user_route(user_id):
    data = request.get_json()
    user = get_user_by_id(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404

    updated_user, error = update_existing_user(user, data)
    if error:
        return jsonify({"error": error}), 500
    return jsonify({"message": "User updated"}), 200

# DELETE /user/<id>
@user_bp.route("/user/<int:user_id>", methods=["DELETE"])
def delete_user_route(user_id):
    user = get_user_by_id(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404

    success, error = delete_user_by_id(user)
    if not success:
        return jsonify({"error": error}), 500
    return jsonify({"message": "User deleted"}), 200

# GET /search?name=<name>
@user_bp.route("/search", methods=["GET"])
def search_users_route():
    name = request.args.get("name", "")
    users = search_users_by_name(name)
    result = [{"id": u.id, "name": u.name, "email": u.email} for u in users]
    return jsonify(result), 200

# POST /login
@user_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({"error": "Email and password are required"}), 400

    user = login_user(email, password)
    if user:
        return jsonify({"message": "Login successful", "user_id": user.id}), 200
    return jsonify({"error": "Invalid credentials"}), 401
