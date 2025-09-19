from db_utils import (
    init_db, 
    add_user, 
    verify_user, 
    log_auth_attempt,
    update_last_login,
    users_collection,
    auth_logs_collection
)
import pymongo
from dotenv import load_dotenv
import os

def test_database_connection():
    try:
        # Test connection to MongoDB
        client = pymongo.MongoClient(os.getenv("MONGODB_URI"))
        client.server_info()  # Will throw an exception if connection fails
        print("✅ Successfully connected to MongoDB")
        return True
    except Exception as e:
        print(f"❌ Failed to connect to MongoDB: {e}")
        return False

def test_user_operations():
    print("\nTesting user operations...")
    
    # Test user data
    test_username = "testuser"
    test_email = "test@example.com"
    test_password = "testpass123"
    
    # Clean up any existing test data
    users_collection.delete_many({"username": test_username})
    auth_logs_collection.delete_many({"username": test_username})
    
    # Test adding a new user
    print("\n1. Testing user registration...")
    success, message = add_user(test_username, test_email, test_password)
    print(f"   - Add user: {success} - {message}")
    
    # Test duplicate username
    print("\n2. Testing duplicate username...")
    success, message = add_user(test_username, "another@email.com", "pass123")
    print(f"   - Duplicate username: {not success} - {message}")
    
    # Test user verification
    print("\n3. Testing user verification...")
    is_valid, user = verify_user(test_username, test_password)
    print(f"   - Valid credentials: {is_valid}")
    
    # Test wrong password
    print("\n4. Testing wrong password...")
    is_valid, user = verify_user(test_username, "wrongpassword")
    print(f"   - Wrong password: {not is_valid}")
    
    # Test auth logging
    print("\n5. Testing authentication logging...")
    log_auth_attempt(test_username, True)
    log_auth_attempt(test_username, False)
    print("   - Added 2 auth logs (success and failed)")
    
    # Test last login update
    print("\n6. Testing last login update...")
    update_last_login(test_username)
    user = users_collection.find_one({"username": test_username})
    print(f"   - Last login updated: {user['last_login'] is not None}")
    
    # Print all test data
    print("\nTest user data in database:")
    print(users_collection.find_one({"username": test_username}))
    
    print("\nAuth logs for test user:")
    for log in auth_logs_collection.find({"username": test_username}).sort("timestamp", -1):
        print(f"- {log['timestamp']} - Success: {log['success']}")
    
    # Clean up
    users_collection.delete_many({"username": test_username})
    auth_logs_collection.delete_many({"username": test_username})

if __name__ == "__main__":
    print("=== Testing MongoDB Connection ===")
    if test_database_connection():
        init_db()
        test_user_operations()
    else:
        print("\nPlease check your MongoDB connection and try again.")
        print("Make sure MongoDB is running and the connection string in .env is correct.")
        print("Default connection string: mongodb://localhost:27017/")
