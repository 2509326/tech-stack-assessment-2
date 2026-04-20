from flask import Blueprint, jsonify, request, session

from models.ai_tool_model import (add_comment_ai_tool, create_ai_tool,
                                  get_all_ai_tools, upvote_ai_tool)
from utils.helpers import login_required

ai_bp = Blueprint("ai_tools", __name__)

@ai_bp.route("/", methods=["POST"])
@login_required
def add_ai_tool():
    data = request.json

    required_fields = ["title", "description", "link"]

    for field in required_fields:
        if field not in data or data[field] == "":
            return jsonify({"error": f"{field} is required"}), 400

    tool = {
        "title": data["title"],
        "description": data["description"],
        "link": data["link"],
        "user_id": session["user_id"],
        "upvotes": 0,
        "comments": []
    }

    create_ai_tool(tool)

    return jsonify({"message": "AI Tool added successfully"})

@ai_bp.route("/", methods=["GET"])
def get_ai_tools():
    tools = get_all_ai_tools()

    for t in tools:
        t["_id"] = str(t["_id"])

    return jsonify(tools)

@ai_bp.route("/upvote/<tool_id>", methods=["POST"])
@login_required
def upvote(tool_id):
    upvote_ai_tool(tool_id)
    return jsonify({"message": "AI Tool upvoted"})

@ai_bp.route("/comment/<tool_id>", methods=["POST"])
@login_required
def comment(tool_id):
    data = request.json

    if "text" not in data:
        return jsonify({"error": "Comment text required"}), 400

    comment_data = {
        "user_id": session["user_id"],
        "text": data["text"]
    }

    add_comment_ai_tool(tool_id, comment_data)

    return jsonify({"message": "Comment added"})