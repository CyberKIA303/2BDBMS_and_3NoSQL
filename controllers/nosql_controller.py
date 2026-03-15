import sys
import os
from datetime import datetime
from bson import ObjectId
import json
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from connections.nosql_connection import (collection, collection1, collection2, collection3, r, fdb)


# -------------------------
# MESSAGE CRUD (MongoDB)
# -------------------------

def create_message(sender_name: str, content: str):
    qstatus = "Online"
    try:
        collection.insert_one({
            "sender_name": sender_name,
            "content": content
        })
    except Exception:
        qstatus = "Offline"
        print("Switching to Offline MongoDB")
        collection1.insert_one({
            "sender_name": sender_name,
            "content": content
        })
    return {"message": f"Message created on {qstatus} database"}


def get_all_message():
    try:
        return list(collection.find({}, {"_id": 0}))
    except Exception:
        print("Switching to Offline MongoDB")
        return list(collection1.find({}, {"_id": 0}))


def delete_message(message_id: str):
    qstatus = "Online"
    try:
        collection.delete_one({"_id": ObjectId(message_id)})
    except Exception:
        qstatus = "Offline"
        print("Switching to Offline MongoDB")
        collection1.delete_one({"_id": ObjectId(message_id)})
    return {"message": f"Message deleted on {qstatus} database"}


# -------------------------
# PERSON HISTORY (Redis)
# -------------------------

def create_person_history(person_name: str, status: str):
    time = datetime.utcnow().isoformat()
    history = {
        "time": time,
        "description": f"{status} operation on {person_name}"
    }
    try:
        r.rpush("person_history", json.dumps(history))
    except Exception:
        print("Redis failed, switching to Offline MongoDB")
        collection2.insert_one(history)
    return {"message": "Person history stored"}


def get_all_person_history():
    try:
        return [json.loads(x) for x in r.lrange("person_history", 0, -1)]
    except Exception:
        return list(collection2.find({}, {"_id": 0}))


def clear_person_history():
    try:
        r.delete("person_history")
    except Exception:
        collection2.delete_many({})
    return {"message": "Person history cleared"}


# -------------------------
# MESSAGE HISTORY (Firebase)
# -------------------------

def create_message_history(sender: str, status: str):
    time = datetime.utcnow().isoformat()
    history = {
        "time": time,
        "description": f"{status} message by {sender}"
    }
    try:
        fdb.collection("message_history").add(history)
    except Exception:
        print("Firebase failed, switching to Offline MongoDB")
        collection3.insert_one(history)
    return {"message": "Message history stored"}


def read_all_message_history():
    try:
        return [doc.to_dict() for doc in fdb.collection("message_history").stream()]
    except Exception:
        return list(collection3.find({}, {"_id": 0}))