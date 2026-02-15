"""
Connect to MongoDB and print a list of collections.
Set MONGODB_URI for connection string (default: mongodb://localhost:27017).
Optionally set DB_NAME for a specific database (default: from URI or 'test').
"""

import os
from pymongo import MongoClient

MONGODB_URI = os.environ.get("MONGODB_URI", "mongodb://localhost:27017")
DB_NAME = os.environ.get("DB_NAME", "Aircraft")


def list_collections():
    client = MongoClient(MONGODB_URI)
    try:
        if DB_NAME:
            db = client[DB_NAME]
        else:
            # Use database from URI or default "test"
            db = client.get_database()
        name = db.name
        print("Connected to MongoDB\n")
        print(f"Database: {name}")

        collections = db.list_collection_names()
        print(f"\nCollections ({len(collections)}):\n")

        if not collections:
            print("  (no collections)")
        else:
            for col in sorted(collections):
                print(f"  - {col}")
    except Exception as e:
        print(f"Error: {e}")
        raise SystemExit(1)
    finally:
        client.close()
        print("\nDisconnected.")


if __name__ == "__main__":
    list_collections()
