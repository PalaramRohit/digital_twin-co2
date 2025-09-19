import os
from datetime import datetime
from pymongo import MongoClient
from pymongo.errors import DuplicateKeyError
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# MongoDB connection
client = MongoClient(os.getenv("MONGODB_URI"))
db = client[os.getenv("DB_NAME")]
users_collection = db["users"]
auth_logs_collection = db["auth_logs"]

def init_db():
    # Create indexes
    users_collection.create_index("username", unique=True)
    users_collection.create_index("email", unique=True)

def add_user(username, email, password):
    """Add a new user to the database"""
    try:
        user = {
            "username": username,
            "email": email,
            "password": password,  # In production, hash the password before storing
            "created_at": datetime.utcnow(),
            "last_login": None
        }
        users_collection.insert_one(user)
        return True, "User created successfully"
    except DuplicateKeyError as e:
        if "username" in str(e):
            return False, "Username already exists"
        return False, "Email already registered"

def verify_user(username, password):
    """Verify user credentials"""
    user = users_collection.find_one({"username": username, "password": password})
    return user is not None, user

def log_auth_attempt(username, success):
    """Log authentication attempts"""
    log_entry = {
        "username": username,
        "timestamp": datetime.utcnow(),
        "success": success,
        "ip_address": ""  # In production, get this from the request
    }
    auth_logs_collection.insert_one(log_entry)

def update_last_login(username):
    """Update the last login time for a user"""
    users_collection.update_one(
        {"username": username},
        {"$set": {"last_login": datetime.utcnow()}}
    )
