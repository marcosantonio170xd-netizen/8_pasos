import time
 
# creamos un decorador para medir el tiempo

def medir_tiempo(funcion):
    def envoltura(*args, **kwargs):
        inicio= time.time()
        resultado = funcion(*args, **kwargs)
        fin= time.time()
        print(f"tiempo total {fin - inicio:.5f} segundos")
        return resultado
    return envoltura

#2 generador yiel de practica
def generar_precios(cantidad):
    precio= 100.0
    for i in range(cantidad):
        precio += 1.5
        yield round(precio, 2)  #entrega un dato y se pausa hasta que pidan el siguiente

#funcion decorada que consume le generador
@medir_tiempo
def procesar_lote(total_datos):
    flujo = generar_precios(total_datos)
    suma = 0
    for p in flujo:
        suma += p
    return suma

if __name__ == "__main__":
    total = procesar_lote(1000)
    print(f"suma procesada {total}")