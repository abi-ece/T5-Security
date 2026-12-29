from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBasic, HTTPBasicCredentials
import logging
import os

app = FastAPI()
security = HTTPBasic()

logging.basicConfig(level=logging.INFO)

USERNAME = os.getenv("API_USERNAME", "admin")
PASSWORD = os.getenv("API_PASSWORD", "12345")

@app.get("/")
def home():
    return {"message": "Secure Employee API"}

@app.get("/employees")
def get_employees(credentials: HTTPBasicCredentials = 
                  Depends(security)):
    if credentials.username != USERNAME or credentials.password != PASSWORD:
        raise HTTPException(status_code=401, detail="Unauthorized")

    logging.info("Employees accessed")
    return {"employees": ["Abi", "Ravi", "Priya"]}
