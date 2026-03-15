import psycopg2
import pymysql
from typing import List, Dict, Any
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from connections.rdbms_connection import online_rdbms_nodes, offline_rdbms_nodes


def connect_rdbms(node):
    if node.get("type") == "postgres":
        return psycopg2.connect(
            host=node["host"],
            port=node["port"],
            dbname=node["database"],
            user=node["username"],
            password=node["password"]
        )
    elif node.get("type") == "mysql":
        return pymysql.connect(
            host=node["host"],
            port=int(node["port"]),
            database=node["database"],
            user=node["username"],
            password=node["password"]
        )
    else:
        raise Exception("Unsupported RDBMS type")


# -------------------------
# CREATE PERSON
# -------------------------

def create_person(person_name: str, person_email: str):
    query = f"""
    INSERT INTO person (person_name, person_email)
    VALUES ('{person_name}', '{person_email}')
    """
    success = 0
    qstatus = "Online"
    for node in online_rdbms_nodes:
        try:
            if not node["status"]:
                continue
            conn = connect_rdbms(node)
            cur = conn.cursor()
            cur.execute(query)
            conn.commit()
            cur.close()
            conn.close()
            success += 1
        except Exception as e:
            node["status"] = False
            print(f"Online node failed → {node['host']} : {e}")
    if success == 0:
        qstatus = "Offline"
        print("Switching to Offline RDBMS")
        for node in offline_rdbms_nodes:
            try:
                if not node["status"]:
                    continue
                conn = connect_rdbms(node)
                cur = conn.cursor()
                cur.execute(query)
                conn.commit()
                cur.close()
                conn.close()
                success += 1
            except Exception as e:
                node["status"] = False
                print(f"Offline node failed → {node['host']} : {e}")
    if success == 0:
        raise Exception("All RDBMS nodes failed!")
    return {"message": f"Person created on {qstatus} database nodes"}
    

# -------------------------
# GET ALL PERSON
# -------------------------

def get_all_person() -> List[Dict[str, Any]]:
    all_person = []
    query = "SELECT * FROM person"
    success = 0
    for node in online_rdbms_nodes:
        try:
            if not node["status"]:
                continue
            conn = connect_rdbms(node)
            cur = conn.cursor()
            cur.execute(query)
            rows = cur.fetchall()
            DB = f"{node['host']}:{node['port']}/{node['database']}"
            for row in rows:
                all_person.append({
                    "DB": DB,
                    "person_id": row[0],
                    "person_name": row[1],
                    "person_email": row[2]
                })
            cur.close()
            conn.close()
            success += 1
        except Exception as e:
            node["status"] = False
            print(f"Online read failed → {node['host']} : {e}")
    if success == 0:
        print("Switching to Offline RDBMS")
        for node in offline_rdbms_nodes:
            try:
                if not node["status"]:
                    continue
                conn = connect_rdbms(node)
                cur = conn.cursor()
                cur.execute(query)
                rows = cur.fetchall()
                DB = f"{node['host']}:{node['port']}/{node['database']}"
                for row in rows:
                    all_person.append({
                        "DB": DB,
                        "person_id": row[0],
                        "person_name": row[1],
                        "person_email": row[2]
                    })
                cur.close()
                conn.close()
                success += 1
            except Exception as e:
                node["status"] = False
                print(f"Offline read failed → {node['host']} : {e}")
    if not all_person:
        raise Exception("No person found")
    return all_person


# -------------------------
# UPDATE PERSON
# -------------------------

def update_person(person_id: int, person_name: str, person_email: str):
    query = f"""
    UPDATE person
    SET person_name = '{person_name}',
        person_email = '{person_email}'
    WHERE person_id = {person_id}
    """
    success = 0
    qstatus = "Online"
    for node in online_rdbms_nodes:
        try:
            if not node["status"]:
                continue
            conn = connect_rdbms(node)
            cur = conn.cursor()
            cur.execute(query)
            conn.commit()
            cur.close()
            conn.close()
            success += 1
        except Exception as e:
            node["status"] = False
            print(f"Online update failed → {node['host']} : {e}")
    if success == 0:
        qstatus = "Offline"
        print("Switching to Offline RDBMS")
        for node in offline_rdbms_nodes:
            try:
                if not node["status"]:
                    continue
                conn = connect_rdbms(node)
                cur = conn.cursor()
                cur.execute(query)
                conn.commit()
                cur.close()
                conn.close()
                success += 1
            except Exception as e:
                node["status"] = False
                print(f"Offline update failed → {node['host']} : {e}")
    if success == 0:
        raise Exception("Update failed on all nodes")
    return {"message": f"Person updated on {qstatus} nodes"}


# -------------------------
# DELETE PERSON
# -------------------------

def delete_person(person_id: int):
    query = f"DELETE FROM person WHERE person_id = {person_id}"
    success = 0
    qstatus = "Online"
    for node in online_rdbms_nodes:
        try:
            if not node["status"]:
                continue
            conn = connect_rdbms(node)
            cur = conn.cursor()
            cur.execute(query)
            conn.commit()
            cur.close()
            conn.close()
            success += 1
        except Exception as e:
            node["status"] = False
            print(f"Online delete failed → {node['host']} : {e}")
    if success == 0:
        qstatus = "Offline"
        print("Switching to Offline RDBMS")
        for node in offline_rdbms_nodes:
            try:
                if not node["status"]:
                    continue
                conn = connect_rdbms(node)
                cur = conn.cursor()
                cur.execute(query)
                conn.commit()
                cur.close()
                conn.close()
                success += 1
            except Exception as e:
                node["status"] = False
                print(f"Offline delete failed → {node['host']} : {e}")
    if success == 0:
        raise Exception("Delete failed on all nodes")
    return {"message": f"Person deleted on {qstatus} nodes"}