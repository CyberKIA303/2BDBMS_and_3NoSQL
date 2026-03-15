from pymongo import MongoClient
import redis
import firebase_admin
from firebase_admin import credentials, db
from connections.nosql_connection import online_nosql_nodes, offline_nosql_nodes


def create_nosql_structures():
    for node in online_nosql_nodes:
        try:
            if node["type"] == "mongodb":
                client = MongoClient(node["host"])
                database = client[node["database"]]
                if "message" not in database.list_collection_names():
                    database.create_collection("message")
                    print(f"MongoDB 'message' collection created on {node['host']}")
                else:
                    print(f"MongoDB 'message' collection already exists on mongodb atlas node")

            elif node["type"] == "redis":
                r = redis.Redis(
                    host=node["host"],
                    port=int(node["port"]),
                    password=node.get("password"),
                    decode_responses=True
                )
                r.set("person_history", "time,discription")
                print(f"Redis 'person_history' initialized on online redis node")

            elif node["type"] == "firebase":
                if not firebase_admin._apps:  
                    cred = credentials.Certificate(node["credential"])
                    firebase_admin.initialize_app(cred, {
                        "databaseURL": node["database_url"]
                    })
                ref = db.reference("message_history")
                if not ref.get():
                    ref.set({"initialized": True})
                print(f"Firebase 'message_history' structure initialized")

            else:
                raise ValueError(f"Unsupported DB type {node['type']}")

        except Exception as e:
            node["status"] = False
            print(f"Failed on {node['type']} node → {e}")
            
    for node2 in offline_nosql_nodes:
        try:
            client = MongoClient(node2["host"])
            database = client[node2["database"]]
            if node2["collection"] not in database.list_collection_names():
                database.create_collection(node2["collection"])
                print(f"MongoDB '{node2['collection']}' collection created on {node2['host']}")
            else:
                print(f"MongoDB '{node2['collection']}' collection already exists on {node2['host']}")

        except Exception as e:
            node2["status"] = False
            print(f"Failed on Offline MongoDB node → {e}")