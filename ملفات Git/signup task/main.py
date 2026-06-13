# main.py
from fastapi import FastAPI
from routers import items

app = FastAPI(title="User Management System with External MySQL")

app.include_router(items.router)


@app.get("/")
def root():
    return {"message": "Welcome, Server is running and connected to your MySQL!"}
