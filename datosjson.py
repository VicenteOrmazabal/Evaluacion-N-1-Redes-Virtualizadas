import json

json_path = "/home/devasc/labs/devnet-src/parsing/myfile.json"

try:
    with open(json_path, 'r') as json_file:
        ourjson = json.load(json_file)

        token = ourjson.get("access_token", "No encontrado")
        expires_in = ourjson.get("expires_in", "No encontrado")

        print ("=== ANÁLISIS DE ARCHIVO JSON ===")
        print (f"Valor del Token: {token}")
        print (f"Tiempo restante antes de caducar: {expires_in} segundos")

except FileNotFoundError:
    print (f"Error: El archivo {json_path} no fue encontrado en esta ruta.")
except Exception as e:
    print (f"Ocurrió un error: {e}")
