# test_db_connection.py
from config import db as db_module
import os
from sqlalchemy import text
import traceback

def run():
    print("DATABASE_URL desde .env ->", os.getenv("DATABASE_URL"))
    try:
        # Intento de conexión simple
        engine = db_module.engine
        print("Engine creado:", engine)
        with engine.connect() as conn:
            r = conn.execute(text("SELECT 1")).scalar()
            print("Resultado SELECT 1 ->", r)
            # listar tablas (opcional)
            tablas = conn.execute(text(
                "SELECT table_name FROM information_schema.tables WHERE table_schema='public' LIMIT 20"
            )).fetchall()
            print("Tablas public (hasta 20):", tablas)
        print("✅ Conexión OK")
    except Exception as e:
        print("❌ Error conectando a la BD:")
        traceback.print_exc()

if __name__ == "__main__":
    run()
