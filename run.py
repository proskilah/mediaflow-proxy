"""
MediaFlow Proxy - Hugging Face Spaces Entry Point
"""
import os

# Puerto de Hugging Face Spaces
PORT = int(os.environ.get("PORT", 7860))

# Verificar API_PASSWORD
if not os.environ.get("API_PASSWORD"):
    print("=" * 50)
    print("ADVERTENCIA: API_PASSWORD no configurado")
    print("Configura el secreto API_PASSWORD en Settings")
    print("Usando contraseña temporal: stremio123")
    print("=" * 50)
    os.environ["API_PASSWORD"] = "stremio123"

# Importar la aplicación
from mediaflow_proxy.main import app

# Variable para uvicorn
main_app = app

if __name__ == "__main__":
    import uvicorn
    print(f"Iniciando MediaFlow Proxy en puerto {PORT}")
    uvicorn.run(app, host="0.0.0.0", port=PORT)
