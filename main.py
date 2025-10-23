from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config.db import engine, Base
# Importar los routers
from routes import resumen, clasificacion, procesar

app = FastAPI(
    title="Reto IBM Senasoft 2025",
    description="API que utiliza modelos de IBM Watsonx.ai para resumen, clasificación y procesamiento de datos educativos.",
    version="1.0.0"
)

# Crear tablas en la base de datos (solo la primera vez)
Base.metadata.create_all(bind=engine)
# Configuración de CORS
origins = [
    "http://localhost:3000",   # frontend local
    "https://tu-front.app"     # URL de despliegue (cuando tengas hosting)
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Registrar los routers
app.include_router(resumen.router, prefix="/api", tags=["🧠 Resumen"])
app.include_router(clasificacion.router, prefix="/api", tags=["🏷️ Clasificación"])
app.include_router(procesar.router, prefix="/api", tags=["📊 Procesamiento Dataset"])

# Endpoint raíz
@app.get("/")
def root():
    return {
        "mensaje": "✅ API del Reto IBM Senasoft funcionando correctamente.",
        "rutas_disponibles": [
            "/api/resumir",
            "/api/clasificacion",
            "/api/procesar_dataset"
        ]
    }

@app.get("/test_db_http")
def test_db_http():
    try:
        with engine.connect() as conn:
            v = conn.execute(text("SELECT 1")).scalar()
        return {"ok": True, "select_1": v}
    except Exception as e:
        return {"ok": False, "error": str(e)}

