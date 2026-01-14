import json, requests

def api_json_server():
    try:
        ruta_server = f"config/config.json"
        with open(ruta_server, "r", encoding="UTF-8") as archivo:
            datos_server = json.load(archivo)
        return datos_server
    except Exception as e:
        print(e)
        return False
    
def api_consultar_saldo_registral(kardex):
    try:
        datos_server = api_json_server()
        url = datos_server["server"]
        data = {
            "Kardex": kardex
        }
        response = requests.post(url, json=data)

        if response.status_code == 200:
            respuesta_json = response.json()
            saldo_registral = respuesta_json.get("SaldoRegis")  
            if saldo_registral is not None:
                print("Saldo Registral:", saldo_registral)
                return saldo_registral
            else:
                print("El campo 'SaldoRegis' no está en la respuesta:", respuesta_json)
        elif response.status_code == 400:
            print("Error de autenticación o datos inválidos:", response.json())
        else:
            print("Error:", response.status_code, response.json())
    except Exception as e:
        print("Error en la consulta:", e)