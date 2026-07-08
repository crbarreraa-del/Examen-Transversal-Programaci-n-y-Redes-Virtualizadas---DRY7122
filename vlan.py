import datetime


print("=========================================")
print(f"Fecha y Hora: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("=========================================")

try:
    
    vlan = int(input("Ingrese el número de VLAN a verificar: "))
    
    # Validación de rangos según estándares de red
    if 1 <= vlan <= 1005:
        print(f"Resultado: La VLAN {vlan} corresponde al rango NORMAL.")
    elif 1006 <= vlan <= 4094:
        print(f"Resultado: La VLAN {vlan} corresponde al rango EXTENDIDO.")
    elif vlan == 0 or vlan == 4095:
        print(f"Resultado: La VLAN {vlan} es una VLAN de sistema o reservada.")
    else:
        print("Resultado: Número de VLAN inválido (Rango permitido: 1-4094).")
        
except ValueError:
    print("Error: Por favor, ingrese un número entero válido.")

print("=========================================")