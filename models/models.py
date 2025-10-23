# main.py
from fastapi import FastAPI
from config.db import engine, Base

app = FastAPI()

# Crear tablas en la base de datos (solo la primera vez)
Base.metadata.create_all(bind=engine)

@app.get("/")
def read_root():
    return {"mensaje": "Conexión a la base de datos de Neon funcionando 🚀"}
