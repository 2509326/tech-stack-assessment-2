from pymongo import MongoClient

from config import MONGO_URI

client = MongoClient(MONGO_URI)
db = client["skill_swap_db"]

users_collection = db["users"]
resources_collection = db["resources"]
ai_tools_collection = db["ai_tools"]
contact_collection = db["contacts"]