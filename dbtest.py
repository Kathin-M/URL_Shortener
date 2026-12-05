from dotenv import load_dotenv
import os
load_dotenv()
uri = os.getenv("URL")
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

# Establishing connection
try:
    # MongoClient('mongodb://username:password@hostnameOrReplicaset/?tls=True') replica by your own Service URI
    client: MongoClient = MongoClient(uri)
    database = client["URLS"]
    collection = database["data"]
    print("MongoDB cluster is reachable")
except ConnectionFailure as e:
    print("Could not connect to MongoDB")
    print(e)

print(client.list_database_names())