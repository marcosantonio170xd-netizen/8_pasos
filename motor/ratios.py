def calcular_per(precio, beneficio):
    if beneficio <=0:
        raise ValueError("El beneficio debe ser mayor que cero")
    return precio / beneficio
#El portero: solo corre si ejecutas ratios.py directamente
if __name__ == "__main__":
    print("Prueba interna:", calcular_per(100, 5))