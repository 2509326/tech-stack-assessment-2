from flask import Blueprint, jsonify, request, session

from models.user_model import find_user_by_id, update_user
from utils.helpers import login_required

user_bp = Blueprint("user", __name__)

@user_bp.route("/profile", methods=["GET", "PUT"])
@login_required
def profile():

    if request.method == "GET":
        user = find_user_by_id(session["user_id"])

        return jsonify({
            "first_name": user.get("first_name"),
            "last_name": user.get("last_name"),
            "email": user.get("email"),
            "age": user.get("age"),
            "gender": user.get("gender"),
            "pronouns": user.get("pronouns"),
            "profile_image": user.get("profile_image", ""),
            "skills": user.get("skills", [])
        })

    if request.method == "PUT":
        data = request.json
        user_id = session["user_id"]

        update_data = {}

        if "profile_image" in data:
            update_data["profile_image"] = data["profile_image"]

        if "skills" in data:
            if isinstance(data["skills"], list):
                update_data["skills"] = data["skills"]
            else:
                return jsonify({"error": "Skills must be a list"}), 400

        if not update_data:
            return jsonify({
                "error": "Only profile image and skills can be updated"
            }), 400

        update_user(user_id, update_data)

        return jsonify({"message": "Profile updated successfully"})
    
    