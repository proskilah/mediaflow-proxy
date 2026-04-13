FROM python:3.11-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

# Instalar dependencias
RUN pip install --no-cache-dir -r requirements.txt

# Copiar aplicación
COPY run.py .

# Puerto de Hugging Face Spaces
EXPOSE 7860

# Variables de entorno
ENV PORT=7860

# Comando de inicio
CMD ["python", "run.py"]
