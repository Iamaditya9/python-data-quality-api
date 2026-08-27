from fastapi import FastAPI
from pydantic import BaseModel, Field

app=FastAPI(title="Data Quality API",version="1.0.0")

class Record(BaseModel):
    name:str=Field(min_length=1)
    email:str=Field(min_length=5)
    score:float=Field(ge=0,le=100)

@app.get("/health")
def health(): return {"status":"ok"}

@app.post("/validate")
def validate(record:Record):
    issues=[]
    if "@" not in record.email: issues.append("invalid email format")
    return {"valid":not issues,"issues":issues,"record":record.model_dump()}
