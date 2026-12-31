import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

# Obtener API Key
# Localizar y cargar .env
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path, override=True)
api_key  = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    print(api_key)
    raise RuntimeError("Falta configurar OPENROUTER_API_KEY")

# Crear cliente OpenRouter
client = OpenAI(
    api_key=google_key, base_url="https://openrouter.ai/api/v1"
)

try:
    response = client.chat.completions.create(
        model="openrouter/free",
        messages=[
            {
                "role": "system",
                "content": "You are general AI assistant."
            },
            {
                "role": "user",
                "content": "1+1"
            }
        ]
    )

    print(response.choices[0].message.content)

except Exception as error:
    print(f"Error en OpenRouter: {error}")
