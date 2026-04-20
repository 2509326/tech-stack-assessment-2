from utils.db import contact_collection

def create_contact(data):
    return contact_collection.insert_one(data)

def get_all_contacts():
    return list(contact_collection.find())