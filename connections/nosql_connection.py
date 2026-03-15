import firebase_admin
from firebase_admin import credentials, firestore
from pymongo import MongoClient
import redis
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from dotenv import load_dotenv
from os import getenv

online_nosql_host1 = os.getenv("ONLINE_NOSQL_HOST1")
online_nosql_host2 = os.getenv("ONLINE_NOSQL_HOST2")
online_nosql_host3 = os.getenv("ONLINE_NOSQL_HOST3")
offline_nosql_host = os.getenv("OFFLINE_NOSQL_HOST")

online_nosql_port2 = os.getenv("ONLINE_NOSQL_PORT2")

online_nosql_database = os.getenv("ONLINE_NOSQL_DATABASE")
online_nosql_collection = os.getenv("ONLINE_NOSQL_COLLECTION")
online_nosql_password = os.getenv("ONLINE_NOSQL_PASSWORD")

offline_nosql_database1 = os.getenv("OFFLINE_NOSQL_DATABASE1")
offline_nosql_database2 = os.getenv("OFFLINE_NOSQL_DATABASE2")
offline_nosql_database3 = os.getenv("OFFLINE_NOSQL_DATABASE3")

offline_nosql_collection1 = os.getenv("OFFLINE_NOSQL_COLLECTION1")
offline_nosql_collection2 = os.getenv("OFFLINE_NOSQL_COLLECTION2")
offline_nosql_collection3 = os.getenv("OFFLINE_NOSQL_COLLECTION3")

online_nosql_nodes = [
    {
        "type": "mongodb",
        "host": online_nosql_host1,
        "database": online_nosql_database,
        "status": True
    },
    {
        "type": "redis",
        "host": online_nosql_host2,
        "port": online_nosql_port2,
        "password": online_nosql_password,
        "status": True
    },
    {
        "type": "firebase",
        "credential": "firebase_key.json",
        "database_url": online_nosql_host3,
        "status": True
    }
]

offline_nosql_nodes = [
    {
        "host": offline_nosql_host,
        "database": offline_nosql_database1,
        "collection": offline_nosql_collection1,
        "status": True
    },
    {
        "host": offline_nosql_host,
        "database": offline_nosql_database2,
        "collection": offline_nosql_collection2,
        "status": True
    },
    {
        "host": offline_nosql_host,
        "database": offline_nosql_database3,
        "collection": offline_nosql_collection3,
        "status": True
    }   
]

# mongodb atlas #
client = MongoClient(online_nosql_host1)
mdb = client[online_nosql_database]
collection = mdb[online_nosql_collection]

# redis #
r = redis.Redis(
    host=online_nosql_host2,
    port=int(online_nosql_port2),  
    password=online_nosql_password,
    decode_responses=True
)

# firebase #
cred = credentials.Certificate("firebase_key.json")
firebase_admin.initialize_app(cred, {
    "databaseURL": online_nosql_host3  
})
fdb = firestore.client()

# mongodb compass #

client1 = MongoClient(f"{offline_nosql_host}")
mdb1 = client1[f"{offline_nosql_database1}"]
collection1 = mdb1[f"{offline_nosql_collection1}"]

client2 = MongoClient(f"{offline_nosql_host}")
mdb2 = client2[f"{offline_nosql_database2}"]
collection2 = mdb2[f"{offline_nosql_collection2}"]

client3 = MongoClient(f"{offline_nosql_host}")
mdb3 = client3[f"{offline_nosql_database3}"]
collection3 = mdb3[f"{offline_nosql_collection3}"]