from flask import Blueprint, jsonify, make_response, request, session
from flask_bcrypt import Bcrypt

from models.user_model import create_user, find_user_by_email

auth_bp = Blueprint("auth", __name__)
bcrypt = Bcrypt()

@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.json

    required_fields = ["first_name", "last_name", "email", "age", "gender", "password", "confirm_password"]
    
    for field in required_fields:
        if field not in data or data[field] == "":
            return jsonify({"error": f"{field} is required"}), 400

    if data["password"] != data["confirm_password"]:
        return jsonify({"error": "Passwords do not match"}), 400

    if find_user_by_email(data["email"]):
        return jsonify({"error": "Email already registered"}), 400

    hashed_password = bcrypt.generate_password_hash(data["password"]).decode("utf-8")

    user = {
        "first_name": data["first_name"],
        "last_name": data["last_name"],
        "email": data["email"],
        "age": int(data["age"]),
        "gender": data["gender"],
        "password": hashed_password,
        "pronouns": data.get("pronouns", ""),
        "profile_image": "",
        "skills": []
    }

    create_user(user)

    return jsonify({"message": "User registered successfully"})

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.json

    if "email" not in data or "password" not in data:
        return jsonify({"error": "Email and password required"}), 400

    user = find_user_by_email(data["email"])

    if not user:
        return jsonify({"error": "User not found"}), 404

    if not bcrypt.check_password_hash(user["password"], data["password"]):
        return jsonify({"error": "Invalid credentials"}), 401

    from flask import session
    session["user_id"] = str(user["_id"])
    session["email"] = user["email"]

    return jsonify({"message": "Login successful"})

@auth_bp.route("/logout", methods=["POST"])
def logout():
    print("Before:", session)

    session.clear()

    print("After:", session)

    response = make_response(jsonify({"message": "Logged out"}))
    response.delete_cookie("session")

    return response