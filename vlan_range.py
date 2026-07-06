try:
    vlan = int(input("Por favor, ingrese el número de VLAN a verificar: "))

    if 1 <= vlan <= 1005:
        print(f"Resultado: La VLAN {vlan} corresponde al RANGO NORMAL.")
    elif 1006 <= vlan <= 4094:
        print(f"Resultado: La VLAN {vlan} corresponde al RANGO EXTENDIDO.")
    else:
        print(f"Error: El número {vlan} no es una VLAN válida (debe ser entre 1 y 4094).")

except ValueError:
    print("Error: Por favor, introduzca un número entero válido.")
