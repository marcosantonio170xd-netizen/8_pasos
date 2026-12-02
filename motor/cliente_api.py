import requests

def obtener_tipo_cambio(moneda_base="USD", moneda_destino="MXN"):
    #1: direccion web(Endpoint) publica que devuelve tasas de cambio en tiempo real
   
    protocolo= "https://"
    servidor= "api." + "frankfurter.dev"
    ruta = "/v1/latest"
    url = protocolo + servidor + ruta

    #2: Hacemos la peticion GET hacia internet
    respuesta = requests.get(url, params={"from":moneda_base, "to":moneda_destino})

    #3: Verificamos que el servidor respondio con exito(codigo 200)
    if respuesta.status_code == 200:
        datos= respuesta.json() #convierte json de internet a diccionario de python
        tasa = datos["rates"][moneda_destino]
        return tasa
    else:
        raise ConnectionError(f"Error al conectar con la API: codigo {respuesta.status_code}")

if __name__ == "__main__":
    usd_mxn = obtener_tipo_cambio("USD", "MXN")
    print(f"Tipo de cambio actual: 1 USD = {usd_mxn} MXN")