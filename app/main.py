from fastapi import FastAPI 
from app.database import engine, Base 

Base.metadata.create_all(bind=engine) 

app = FastAPI(title="VerduFresh API", version="0.1.0") 

@app.get("/") 
def root(): 
    return {"mensaje": "API de VerduFresh funcionando"} 