from bson.objectid import ObjectId

from utils.db import resources_collection

def create_resource(resource_data):
    return resources_collection.insert_one(resource_data)

def get_all_resources():
    return list(resources_collection.find())

def get_resources_by_category(category):
    return list(resources_collection.find({"category": category}))

def search_resources(keyword):
    if not keyword:
        return []

    return list(resources_collection.find({
        "$or": [
            {"title": {"$regex": keyword, "$options": "i"}},
            {"description": {"$regex": keyword, "$options": "i"}}
        ]
    }))

def upvote_resource(resource_id):
    try:
        return resources_collection.update_one(
            {"_id": ObjectId(resource_id)},
            {"$inc": {"upvotes": 1}}
        )
    except:
        return None

def add_comment(resource_id, comment):
    try:
        return resources_collection.update_one(
            {"_id": ObjectId(resource_id)},
            {"$push": {"comments": comment}}
        )
    except:
        return None
    
