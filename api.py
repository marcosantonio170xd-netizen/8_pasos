from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import os
from motor.modelos import entrenar_y_guardar

# 1 Creamos la aplicacion web y cargamos tu modelo entrenado
app = FastAPI()

#Si el archivo del modelo no existe en el servidor, lo entrena y crea solo
if not os.path.exists("modelo_inmueble.joblib"):
    entrenar_y_guardar()
modelo = joblib.load("modelo_inmueble.joblib")

# 2 Clase guardia(Hereda de BaseModel) que exige que 'metros' sea un numero decimal
class CasaEntrada(BaseModel):
    metros: float

# 3 Decorador que crea la ruta web '/predecir' para recibir datos(POST)
@app.post("/predecir")
def predecir_precio(datos: CasaEntrada):
    prediccion = modelo.predict([[datos.metros]])
    return {
        "metros_consulados": datos.metros,
        "precio_estimado_miles": round(float(prediccion[0]), 2)
    }