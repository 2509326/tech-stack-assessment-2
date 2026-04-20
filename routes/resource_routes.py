from flask import Blueprint, jsonify, request, session

from models.resource_model import search_resources  
from models.resource_model import (add_comment, create_resource,
                                   get_all_resources,
                                   get_resources_by_category, upvote_resource)
from utils.helpers import login_required

resource_bp = Blueprint("resource", __name__)

@resource_bp.route("/", methods=["POST"])
@login_required
def add_resource():
    data = request.json

    required_fields = ["title", "link", "description", "category"]

    for field in required_fields:
        if field not in data or data[field] == "":
            return jsonify({"error": f"{field} is required"}), 400

    resource = {
        "title": data["title"],
        "link": data["link"],
        "description": data["description"],
        "category": data["category"],
        "user_id": session["user_id"],
        "upvotes": 0
    }

    create_resource(resource)

    return jsonify({"message": "Resource added successfully"})

@resource_bp.route("/", methods=["GET"])
def get_resources():
    resources = get_all_resources()

    for r in resources:
        r["_id"] = str(r["_id"])

    return jsonify(resources)

@resource_bp.route("/category/<category>", methods=["GET"])
def filter_by_category(category):
    resources = get_resources_by_category(category)

    for r in resources:
        r["_id"] = str(r["_id"])

    return jsonify(resources)

@resource_bp.route("/search", methods=["GET"])
def search():
    query = request.args.get("q")

    if not query:
        return jsonify([])

    results = search_resources(query)  

    for r in results:
        r["_id"] = str(r["_id"])

    return jsonify(results)

@resource_bp.route("/upvote/<resource_id>", methods=["POST"])
@login_required
def upvote(resource_id):
    upvote_resource(resource_id)
    return jsonify({"message": "Upvoted successfully"})

@resource_bp.route("/comment/<resource_id>", methods=["POST"])
@login_required
def comment(resource_id):
    data = request.json

    if "text" not in data:
        return jsonify({"error": "Comment text required"}), 400

    comment_data = {
        "user_id": session["user_id"],
        "text": data["text"]
    }

    add_comment(resource_id, comment_data)

    return jsonify({"message": "Comment added successfully"})