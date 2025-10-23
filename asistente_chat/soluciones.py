# routes/asistente.py
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from asistente_chat.openai_client import client

router = APIRouter(prefix="/asistente", tags=["asistente"])

class ProblematicaIn(BaseModel):
    problematica: str

@router.post("/soluciones")
async def generar_soluciones(payload: ProblematicaIn):
    try:
        prompt = (
            "Eres un experto en pedagogía y educación. "
            "Analiza la siguiente problemática educativa y genera entre 3 y 5 soluciones concretas, "
            "innovadoras y factibles, centradas en estrategias didácticas.\n\n"
            f"Problemática: {payload.problematica}\n\n"
            "Responde en formato JSON con el siguiente esquema:\n"
            "{ 'soluciones': [ '...', '...' ] }"
        )

        response = client.chat.completions.create(
            model="gpt-4o-mini",  # puedes usar "gpt-4o" si tu plan lo permite
            messages=[
                {"role": "system", "content": "Eres un asistente experto en pedagogía y resolución de problemas educativos."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.7,
        )

        contenido = response.choices[0].message.content

        # Si el modelo devuelve un JSON, parseamos
        import json
        try:
            data = json.loads(contenido)
        except json.JSONDecodeError:
            # si viene en texto, lo devolvemos sin romper
            data = {"soluciones": [contenido]}

        return {
            "problematica": payload.problematica,
            "soluciones": data.get("soluciones", [])
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
