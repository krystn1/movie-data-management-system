from pymongo import MongoClient

def connect_mongo():
    try:
        # connect to MongoDB running locally
        client = MongoClient("mongodb://localhost:27017/")
        db = client["entertainment"]
        collection = db["movies"]
        print("Connected to MongoDB successfully!")
        return collection
    except Exception as e:
        print("Connection failed:", e)
        return None


if __name__ == "__main__":
    connect_mongo()