import sys
import os
from fastapi import FastAPI
from rdbms_database_initializer import create_rdbms_tables
from nosql_database_initializer import create_nosql_structures
from api_end_points import get_all_routes

app = FastAPI(
    title = "Kam - Project (2RDMS & 3NoSQL)",
    description = "RDBMS + NoSQL Database Connection and Operation",
    version = "1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)


for route in get_all_routes():
    app.include_router(route)
    
    
@app.on_event("startup")
async def startup():
    create_rdbms_tables()
    create_nosql_structures()
    print("Database connected!")


@app.on_event("shutdown")
async def shutdown():
    print("Database connection closed")