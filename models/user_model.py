from bson.objectid import ObjectId

from utils.db import users_collection

def create_user(user_data):
    user_data.setdefault("profile_image", "")
    user_data.setdefault("skills", [])

    return users_collection.insert_one(user_data)

def find_user_by_email(email):
    return users_collection.find_one({"email": email})

def find_user_by_id(user_id):
    return users_collection.find_one({"_id": ObjectId(user_id)})

def update_user(user_id, updated_data):
    return users_collection.update_one(
        {"_id": ObjectId(user_id)},
        {"$set": updated_data}
    )

