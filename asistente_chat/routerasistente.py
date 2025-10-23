# routes/asistente.py
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
from asistente_chat.chat_model import AssistantModel

router = APIRouter(prefix="/asistente", tags=["asistente"])

class TextoIn(BaseModel):
    texto: str

class ClassifyIn(BaseModel):
    texto: str
    categorias: List[str]

assistant = AssistantModel()

@router.post("/summarize")
async def summarize(payload: TextoIn):
    try:
        resultado = assistant.summarize_text(payload.texto)
        return {"resumen": resultado.resumen}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/classify")
async def classify(payload: ClassifyIn):
    try:
        resultado = assistant.classify_text(payload.texto, payload.categorias)
        return resultado.dict()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
