import sys
import os
from fastapi import APIRouter, HTTPException, Query, Path, Body, Depends
from fastapi.concurrency import run_in_threadpool
from typing import List, Dict, Any
from pydantic import BaseModel
from controllers.rdbms_controller import *
from controllers.nosql_controller import *

PersonRouter = APIRouter(prefix="/person", tags=["Person"])
MessageRouter = APIRouter(prefix="/message", tags=["Message"])
PersonHistoeryRouter = APIRouter(prefix="/person_history", tags=["Person History"])
MessageHistoryRouter = APIRouter(prefix="/message_history", tags=["Message History"])


@PersonRouter.post("/")
async def create_person_endpoint(person_name: str = Body(...), person_email: str = Body(...)):
    try:
        await run_in_threadpool(create_person_history, person_name, "Create")
        return await run_in_threadpool(create_person, person_name, person_email)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    
@PersonRouter.get("/")
async def get_all_person_endpoint():
    try:
        await run_in_threadpool(create_person_history, "All Persons", "Read")
        return await run_in_threadpool(get_all_person)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    
@PersonRouter.put("/")
async def update_person_endpoint(person_id: int, person_name: str = Body(...), person_email: str = Body(...)):
    try:
        await run_in_threadpool(create_person_history, f"Person ID {person_id}", "Update")
        return await run_in_threadpool(update_person, person_id, person_name, person_email)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    
@PersonRouter.delete("/")
async def delete_person_endpoint(person_id: int):
    try:
        await run_in_threadpool(create_person_history, f"Person ID {person_id}", "Delete")
        return await run_in_threadpool(delete_person, person_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    
@MessageRouter.post("/")
async def create_message_endpoint(sender_name: str = Body(...), content: str = Body(...)):
    try:
        await run_in_threadpool(create_message_history, sender_name, "Create")
        return await run_in_threadpool(create_message, sender_name, content)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    
@MessageRouter.get("/")
async def get_all_message_endpoint():
    try:
        await run_in_threadpool(create_message_history, "All Messages", "Read")
        return await run_in_threadpool(get_all_message)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    
@MessageRouter.delete("/{message_id}")
async def delete_message_endpoint(message_id: str):
    try:
        await run_in_threadpool(create_message_history, f"Message ID {message_id}", "Delete")
        return await run_in_threadpool(delete_message, message_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    
@PersonHistoeryRouter.get("/")
async def get_person_history_endpoint():
    try:
        return await run_in_threadpool(get_all_person_history)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    
@PersonHistoeryRouter.delete("/")
async def clear_person_history_endpoint():
    try:
        return await run_in_threadpool(clear_person_history)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    
@MessageHistoryRouter.get("/")
async def get_message_history_endpoint():
    try:
        return await run_in_threadpool(read_all_message_history)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
    
def get_all_routes():
    return [PersonRouter, MessageRouter, PersonHistoeryRouter, MessageHistoryRouter]