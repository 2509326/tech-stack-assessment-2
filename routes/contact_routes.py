from datetime import datetime

from flask import Blueprint, jsonify, request

from models.contact_model import create_contact, get_all_contacts

contact_bp = Blueprint("contact", __name__)

@contact_bp.route("/", methods=["POST"])
def submit_contact():
    data = request.json

    required_fields = ["name", "email", "message"]

    for field in required_fields:
        if field not in data or data[field] == "":
            return jsonify({"error": f"{field} is required"}), 400

    contact = {
        "name": data["name"],
        "email": data["email"],
        "message": data["message"],
        "created_at": datetime.utcnow().isoformat()
    }

    create_contact(contact)

    return jsonify({"message": "Message sent successfully"})

@contact_bp.route("/", methods=["GET"])
def get_contacts():
    contacts = get_all_contacts()

    for c in contacts:
        c["_id"] = str(c["_id"])

    return jsonify(contacts)