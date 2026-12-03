#1 usa una imagen oficial ligera de Python 3.11 en Linux
From python:3.11-slim

#2 Crea y entra a la carperta / app dentro del contenedor
WORKDIR /app

#3 Copia tu lista de librerias e instalalas adentro de tu caja
COPY requirements.txt .
RUM pip install --no-cache-dir -r requirements.txt

#4Copia todo tu codigo(api.py, carpeta motor, modelo_inmueble.joblib)
COPY . .

#5 Enciende tu API de FastAPI y abrela al exterior en el puerto 8000
CDM ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]