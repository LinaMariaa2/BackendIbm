# config/db.py
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("❌ No se encontró DATABASE_URL en .env")

# Opciones útiles: echo para ver queries; pool_pre_ping para reconectar automáticamente
# Si tu URL ya incluye sslmode=require no es necesario connect_args,
# pero algunos drivers necesitan explicit connect_args.
connect_args = {}
# Si tienes problemas con channel_binding, prueba a remover ese parámetro de la URL
# o si lo necesitas explícitamente (no común) ponerlo aquí.

engine = create_engine(
    DATABASE_URL,
    echo=False,
    future=True,
    pool_pre_ping=True
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, future=True)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
