import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from dotenv import load_dotenv
from os import getenv

load_dotenv()
online_rdbms_host1 = os.getenv("ONLINE_RDBMS_HOST1")
online_rdbms_host2 = os.getenv("ONLINE_RDBMS_HOST2")
offline_rdbms_host = os.getenv("OFFLINE_RDBMS_HOST")

online_rdbms_port1 = os.getenv("ONLINE_RDBMS_PORT1")
online_rdbms_port2 = os.getenv("ONLINE_RDBMS_PORT2")
offline_rdbms_port = os.getenv("OFFLINE_RDBMS_PORT")

online_rdbms_username1 = os.getenv("ONLINE_RDBMS_USERNAME1")
online_rdbms_username2 = os.getenv("ONLINE_RDBMS_USERNAME2")
online_rdbms_username3 = os.getenv("ONLINE_RDBMS_USERNAME3")
offline_rdbms_username1 = os.getenv("OFFLINE_RDBMS_USERNAME1")
offline_rdbms_username2 = os.getenv("OFFLINE_RDBMS_USERNAME2")
offline_rdbms_username3 = os.getenv("OFFLINE_RDBMS_USERNAME3")

online_rdbms_password1 = os.getenv("ONLINE_RDBMS_PASSWORD1")
online_rdbms_password2 = os.getenv("ONLINE_RDBMS_PASSWORD2")
online_rdbms_password3 = os.getenv("ONLINE_RDBMS_PASSWORD3")
offline_rdbms_password1 = os.getenv("OFFLINE_RDBMS_PASSWORD1")
offline_rdbms_password2 = os.getenv("OFFLINE_RDBMS_PASSWORD2")
offline_rdbms_password3 = os.getenv("OFFLINE_RDBMS_PASSWORD3")

online_rdbms_database1 = os.getenv("ONLINE_RDBMS_DATABASE1")
online_rdbms_database2 = os.getenv("ONLINE_RDBMS_DATABASE2")
online_rdbms_database3 = os.getenv("ONLINE_RDBMS_DATABASE3")
offline_rdbms_database1 = os.getenv("OFFLINE_RDBMS_DATABASE1")
offline_rdbms_database2 = os.getenv("OFFLINE_RDBMS_DATABASE2")
offline_rdbms_database3 = os.getenv("OFFLINE_RDBMS_DATABASE3")

# neon & railway #

online_rdbms_nodes = [
    {
        "type": "postgres",
        "host": online_rdbms_host1,
        "port": online_rdbms_port1,
        "username": online_rdbms_username1,
        "password": online_rdbms_password1,
        "database": online_rdbms_database1,
        "sslmode": "require",
        "status": True
    },
    {
        "type": "postgres",
        "host": online_rdbms_host1,
        "port": online_rdbms_port1,
        "username": online_rdbms_username2,
        "password": online_rdbms_password2,
        "database": online_rdbms_database2,
        "sslmode": "require",
        "status": True
    },
    {
        "type": "mysql",
        "host": online_rdbms_host2,
        "port": online_rdbms_port2,
        "username": online_rdbms_username3,
        "password": online_rdbms_password3,
        "database": online_rdbms_database3,
        "status": True
    }
]

# postgres #

offline_rdbms_nodes = [
    {
        "type": "postgres",
        "host": offline_rdbms_host,
        "port": offline_rdbms_port,
        "username": offline_rdbms_username1,
        "password": offline_rdbms_password1,
        "database": offline_rdbms_database1,
        "status": True
    },
    {
        "type": "postgres",
        "host": offline_rdbms_host,
        "port": offline_rdbms_port,
        "username": offline_rdbms_username2,
        "password": offline_rdbms_password2,
        "database": offline_rdbms_database2,
        "status": True
    },
    {
        "type": "postgres",
        "host": offline_rdbms_host,
        "port": offline_rdbms_port,
        "username": offline_rdbms_username3,
        "password": offline_rdbms_password3,
        "database": offline_rdbms_database3,
        "status": True
    },
]