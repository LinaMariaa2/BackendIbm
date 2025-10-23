# asistente_chat/chat_model.py
from typing import List, Dict, Optional
import os
import logging
from pydantic import BaseModel
from ibm_client import get_model_inference_client  # función helper que exportes desde ibm_client.py

logger = logging.getLogger(__name__)

class SummaryResult(BaseModel):
    resumen: str

class ClassificationResult(BaseModel):
    label: str
    confidence: Optional[float] = None
    extra: Optional[Dict] = None

class AssistantModel:
    def __init__(self, model_name: str = None):
        # Model name por defecto; poner el que uses en IBM
        self.model_name = model_name or os.getenv("IBM_DEFAULT_MODEL", "your-model-id")
        # Cliente / wrapper que encapsula la SDK
        self.client = get_model_inference_client()

    def _call_model(self, prompt: str, temperature: float = 0.0, max_tokens: int = 800) -> str:
        """
        Llamada genérica al modelo. Adapta esto a la API real de ibm_watsonx_ai.
        """
        try:
            # Ejemplo pseudo-código; adapta según la API real del paquete ibm_watsonx_ai
            resp = self.client.run_inference(
                model_id=self.model_name,
                input=prompt,
                temperature=temperature,
                max_tokens=max_tokens
            )
            # Si la SDK devuelve JSON, extrae texto:
            salida_texto = ""
            if isinstance(resp, dict):
                # Cambia la extracción al campo correcto según el SDK
                salida_texto = resp.get("output", {}).get("text", "") or resp.get("text", "")
            else:
                salida_texto = str(resp)
            return salida_texto.strip()
        except Exception as e:
            logger.exception("Error calling model")
            raise

    def summarize_text(self, texto: str, max_tokens: int = 400) -> SummaryResult:
        prompt = (
            "Eres un asistente que resume textos largos de estudiantes de forma clara y corta. "
            "Resume el siguiente texto en 2-4 oraciones, manteniendo las ideas principales y evitando juicios:\n\n"
            f"{texto}\n\nResumen:"
        )
        salida = self._call_model(prompt, temperature=0.0, max_tokens=max_tokens)
        # limpieza mínima
        resumen = salida.replace("\n", " ").strip()
        return SummaryResult(resumen=resumen)

    def classify_text(self, texto: str, categorias: List[str]) -> ClassificationResult:
        cat_list = "\n".join(f"{i+1}. {c}" for i,c in enumerate(categorias))
        prompt = (
            "Eres un clasificador. Dados unos comentarios de estudiantes, asigna la categoría más adecuada "
            "entre las opciones listadas y responde solo con la categoría (y opcionalmente un score entre 0-1):\n\n"
            f"Opciones:\n{cat_list}\n\nComentario:\n{texto}\n\nRespuesta:"
        )
        salida = self._call_model(prompt, temperature=0.0, max_tokens=60)
        # intentar separar label y confidence si el modelo lo devuelve
        label = salida.splitlines()[0].strip()
        confidence = None
        # si viene con formato "Categoria - 0.87"
        import re
        m = re.search(r'([0-1]\.\d+)', salida)
        if m:
            try:
                confidence = float(m.group(1))
            except:
                confidence = None
        return ClassificationResult(label=label, confidence=confidence, extra={"raw": salida})
