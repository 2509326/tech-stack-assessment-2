from bson.objectid import ObjectId

from utils.db import ai_tools_collection

def create_ai_tool(data):
    return ai_tools_collection.insert_one(data)

def get_all_ai_tools():
    return list(ai_tools_collection.find())

def upvote_ai_tool(tool_id):
    return ai_tools_collection.update_one(
        {"_id": ObjectId(tool_id)},
        {"$inc": {"upvotes": 1}}
    )

def add_comment_ai_tool(tool_id, comment):
    return ai_tools_collection.update_one(
        {"_id": ObjectId(tool_id)},
        {"$push": {"comments": comment}}
    )