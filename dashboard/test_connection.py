from pymongo import MongoClient
from dotenv import load_dotenv
import os

def test_connection():
    try:
        # Load environment variables
        load_dotenv()
        
        # Get connection string from environment variables
        mongo_uri = os.getenv("MONGODB_URI", "mongodb://localhost:27017/")
        
        # Connect to MongoDB
        print(f"🔄 Connecting to MongoDB at {mongo_uri}...")
        client = MongoClient(mongo_uri)
        
        # Test the connection
        client.admin.command('ping')
        print("✅ Successfully connected to MongoDB!")
        
        # List all databases
        print("\n📂 Available databases:")
        for db in client.list_database_names():
            print(f"- {db}")
        
        # Test creating a collection and inserting a document
        db = client.get_database("test_db")
        collection = db["test_collection"]
        
        # Insert a test document
        test_doc = {"test": "This is a test document"}
        result = collection.insert_one(test_doc)
        print(f"\n📝 Inserted test document with ID: {result.inserted_id}")
        
        # Find the test document
        found = collection.find_one({"_id": result.inserted_id})
        print(f"🔍 Found document: {found}")
        
        # Clean up
        collection.drop()
        print("🧹 Cleaned up test collection")
        
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    print("=== MongoDB Connection Test ===")
    if test_connection():
        print("\n✅ All tests passed! Your MongoDB connection is working correctly.")
    else:
        print("\n❌ Some tests failed. Please check the error messages above.")
