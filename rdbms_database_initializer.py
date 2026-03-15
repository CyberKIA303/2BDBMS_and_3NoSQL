from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, create_engine
from connections.rdbms_connection import online_rdbms_nodes, offline_rdbms_nodes

Base = declarative_base()

class Person(Base):
    __tablename__ = "person"
    person_id = Column(Integer, primary_key=True, autoincrement=True)
    person_name = Column(String(100))
    person_email = Column(String(100))


def create_rdbms_tables():
    for node in online_rdbms_nodes:
        database = "postgres"
        try:
            if node.get("type") == "postgres":
                database = "neon"
                url = f"postgresql+psycopg2://{node['username']}:{node['password']}@{node['host']}:{node['port']}/{node['database']}"
                engine = create_engine(url, connect_args={"sslmode": node.get("sslmode", "prefer")})
                
            elif node.get("type") == "mysql":
                database = "railway"
                url = f"mysql+pymysql://{node['username']}:{node['password']}@{node['host']}:{node['port']}/{node['database']}"
                engine = create_engine(url)
                
            else:
                raise ValueError(f"Unsupported DB type: {node.get('type')}")
            
            Base.metadata.create_all(engine)
            print(f"Tables created or already exist on {database}/{node['database']}")
        except Exception as e:
            node["status"] = False
            print(f"Failed on {database}/{node['database']} → {e}")
            
    for node2 in offline_rdbms_nodes:
        try:
            engine = create_engine(f"postgresql://{node2['username']}:{node2['password']}@{node2['host']}:{node2['port']}/{node2['database']}")
            Base.metadata.create_all(engine)
            print(f"Tables created or already exist on Offline/{node2['database']}")
        except Exception as e:
            node2["status"] = False
            print(f"Failed on {node2['host']}:{node2['port']}/{node2['database']} → {e}")