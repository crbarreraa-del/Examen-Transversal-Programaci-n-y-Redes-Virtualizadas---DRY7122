import datetime
import requests
import json

# Desactivar advertencias de certificados SSL en entornos de laboratorio
requests.packages.urllib3.disable_warnings()

print("=========================================")
print(f"Fecha y Hora: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("=========================================")

ROUTER_IP = "192.168.56.101"
AUTH = ("admin", "admin")
HEADERS = {
    "Accept": "application/yang-data+json",
    "Content-Type": "application/yang-data+json"
}
URL_BASE = f"https://{ROUTER_IP}/restconf/data/Cisco-IOS-XE-native:native"

def ejecutar_item5():
    # 1. BORRAR LA INTERFAZ LOOPBACK 11 CREADA ANTERIORMENTE
    print("[+] 1. Eliminando la interfaz Loopback11...")
    url_del = f"{URL_BASE}/interface/Loopback=11"
    res_del = requests.delete(url_del, headers=HEADERS, auth=AUTH, verify=False)
    if res_del.status_code in [200, 204]:
        print("   -> ¡Éxito! Loopback11 eliminada del router.")
    else:
        print(f"   -> Nota: Loopback11 ya fue borrada o no existía.")

    # 2. CREAR LA INTERFAZ LOOPBACK 22 (22.22.22.22/32) Y APAGARLA (SHUTDOWN)
    print("\n[+] 2. Creando interfaz Loopback22 en estado deshabilitado (shutdown)...")
    url_create = f"{URL_BASE}/interface"
    payload = {
        "Cisco-IOS-XE-native:Loopback": [
            {
                "name": 22,
                "description": "Creada via RESTCONF - Item 5",
                "ip": {
                    "address": {
                        "primary": {
                            "address": "22.22.22.22",
                            "mask": "255.255.255.255"
                        }
                    }
                },
                "shutdown": [None]  # Activa el estado 'shutdown' en el modelo YANG de Cisco
            }
        ]
    }
    res_create = requests.patch(url_create, headers=HEADERS, auth=AUTH, data=json.dumps(payload), verify=False)
    if res_create.status_code in [200, 201, 204]:
        print("   -> ¡Éxito! Loopback22 configurada y apagada correctamente.")
    else:
        print(f"   -> Error al crear Loopback22: {res_create.text}")

    # 3. LISTAR LAS INTERFACES DEL ROUTER EN FORMATO JSON
    print("\n[+] 3. Solicitando estado de las interfaces en formato JSON...")
    url_get = f"https://{ROUTER_IP}/restconf/data/ietf-interfaces:interfaces-state"
    res_get = requests.get(url_get, headers=HEADERS, auth=AUTH, verify=False)
    
    if res_get.status_code == 200:
        print("\n📊 --- SALIDA JSON DE INTERFACES REQUERIDA ---")
        print(json.dumps(res_get.json(), indent=4))
        print("---------------------------------------------")

if __name__ == "__main__":
    ejecutar_item5()