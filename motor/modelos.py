import joblib
from sklearn.linear_model import LinearRegression

def entrenar_y_guardar():
    #Datos simples de ejemplo
    X = [[50], [80], [100], [120]]
    y = [150, 240, 300, 360]

    #1. Entrenas el modelo 
    modelo = LinearRegression()
    modelo.fit(X, y)

    joblib.dump(modelo, "modelo_inmueble.joblib")
    print("modelo entrenado y guardado en disco")

def cargar_y_predecir(metros):
    modelo_cargado= joblib.load("modelo_inmueble.joblib")
    prediccion = modelo_cargado.predict([[metros]])
    return round(float(prediccion[0]), 2)
if __name__ == "__main__":
    entrenar_y_guardar()
    estimado= cargar_y_predecir(90)
    print(f"prediccion para 90 es {estimado}")