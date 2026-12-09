import requests
#Objeto "Se escriben entre llaves {}"
#Arreglo o lista "Se escriben entre corchetes []"
url="https://bored-api.appbrewery.com/random"
respuesta=requests.get(url)
"""if respuesta.status_code==200:
    datos=respuesta.json()
    print("Conexión exitosa a la API")
    print(f"")"""
print(respuesta.json())