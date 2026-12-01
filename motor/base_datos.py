import sqlite3
import pandas as pd

def iniciar_y_poblar_db():
    #1 crea o abre el archivo de b.datos en tu carpeta
    conexion = sqlite3.connect("portafolio.db")  # abre o lo crea vacio
    cursor = conexion.cursor()  # conexion es la calle une python con el archivo de b.datos, cursor es el vehiculo que viaja por la calle
                            
    #2 Crea la tabla usando SQL estandar(igual que en MySQL) , cursor.execute=#viaja y trae los resultados de vuelta
    cursor.execute("""                           
        CREATE TABLE IF NOT EXISTS acciones (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ticker TEXT,
        precio REAL,
        cantidad INTEGER
        )
    """)

    #3 limpia datos previos de prueba e inserta 3 registros
    cursor.execute("DELETE FROM acciones")      #El delete se usa en este caso para que puedas ejecutar el comando varias veces
    datos = [                                   # sin que se dupliquen, pero no se hace   
        ("META", 520.0, 10),
        ("NU", 14.5, 100),
        ("GOOG", 175.0, 15)
    ]
#----------------------------------------------------------------------------
    #ahora en vez de hacer 3 insert le pasas una lista y el los inserta, (? son espacios seguros donde se acomodan los valores de cada tupla
    cursor.executemany("INSERT INTO acciones(ticker, precio, cantidad) VALUES (?, ?, ?)", datos)  
    conexion.commit() # es el boton de guardar los cambios en la b.datos sino se queda flotando en la memoria y se borra cuando cierres el programa
    conexion.close()  # cierra la calle

def consultar_a_pandas(query_sql): 
    #El mensajero: ejecuta tu consulta SQL y devuelve un DF listo
    conexion = sqlite3.connect("portafolio.db")
    df = pd.read_sql_query(query_sql, conexion)
    conexion.close()
    return df
if __name__ == "__main__":
    iniciar_y_poblar_db()

#traemos solo las acciones que valen mas de $50 directo a pandas
    df_resultado= consultar_a_pandas("SELECT ticker, precio, cantidad FROM acciones WHERE precio > 50")
    print(df_resultado)