# ibm_client.py
import os
import logging
from dotenv import load_dotenv

# --- Cargar variables de entorno ---
load_dotenv()

logger = logging.getLogger(__name__)

IBM_API_KEY = os.getenv("IBM_API_KEY")
IBM_URL = os.getenv("IBM_URL")
IBM_PROJECT_ID = os.getenv("IBM_PROJECT_ID")

# ID del modelo Granite (puedes cambiarlo si usas otro)
GRANITE_MODEL_ID = "ibm/granite-3-2-8b-instruct"


# ---------------------------------------------------------
# Función principal para crear el cliente de inferencia
# ---------------------------------------------------------
def get_model_inference_client(model_id: str = GRANITE_MODEL_ID):
    """
    Devuelve un cliente configurado para ejecutar inferencias
    con modelos de IBM watsonx.ai.
    """
    try:
        from ibm_watsonx_ai.foundation_models import ModelInference
        from ibm_watsonx_ai import Credentials

        creds = Credentials(url=IBM_URL, api_key=IBM_API_KEY)

        # ✅ Ahora se pasa el model_id directamente aquí
        model_client = ModelInference(
            model_id=model_id,
            credentials=creds,
            project_id=IBM_PROJECT_ID,
        )

        # Wrapper estándar
        class ClientWrapper:
            def run_inference(
                self,
                input_text: str,
                temperature: float = 0.2,
                max_tokens: int = 800,
            ):
                """
                Ejecuta una inferencia con el modelo Granite.
                """
                try:
                    logger.info(f"Ejecutando inferencia con modelo {model_id}")
                    response = model_client.generate(
                        input=[{"role": "user", "content": input_text}],
                        parameters={
                            "temperature": temperature,
                            "max_new_tokens": max_tokens,
                        },
                    )
                    return response
                except Exception as e:
                    logger.exception("Error ejecutando inferencia del modelo Granite")
                    raise

        return ClientWrapper()

    except Exception as e:
        logger.exception("Error creando cliente de IBM watsonx.ai")
        raise


# ---------------------------------------------------------
# Crear instancia global del cliente y del modelo Granite
# ---------------------------------------------------------
try:
    model_client = get_model_inference_client()
    granite_model = {
        "client": model_client,
        "model_id": GRANITE_MODEL_ID,
    }
    logger.info("Cliente de IBM Watsonx Granite inicializado correctamente.")

except Exception as e:
    logger.exception("Error inicializando el modelo Granite")
    granite_model = None
