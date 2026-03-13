from dotenv import load_dotenv
import os
import certifi
from pymongo import MongoClient

load_dotenv()

mongo_db = os.getenv("MONGO_URI")
db_name = os.getenv("DB_NAME")

client = MongoClient(mongo_db, tlsCAFile=certifi.where())

db = client[db_name]

async def test_connection():
    try:
        client.server_info()
        print("database connected successfully")

    except Exception as e:
        print(f"MongoDb connection failed: {e}")
