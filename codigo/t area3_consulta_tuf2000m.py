
modbus_tuf = {
    "0x01": {
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding",
    },
    "0x03": {
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input",
    },
    "0x09": {
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding",
    },
}

nombres_registros = {
    "caudal instantaneo": "0x01",
    "velocidad del fluido": "0x03",
    "totalizador positivo": "0x09",
}

max_intentos = 5
intento = 0

print("CONSULTA DE REGISTROS - TUF-2000M")
print("Puede consultar por direccion o nombre.")
print("Ejemplos: 0x01, caudal instantaneo")
print("Escriba 'salir' para terminar.\n")

while intento < max_intentos:
    consulta = input(
        "Ingrese la direccion o variable: "
    ).strip().lower()

    if consulta == "salir":
        print("Consulta finalizada por el usuario.")
        break

    direccion = consulta

    if direccion not in modbus_tuf:
        direccion = nombres_registros.get(consulta, "")

    registro = modbus_tuf.get(direccion)

    if registro is not None:
        print("\nRegistro encontrado")
        print("Direccion:", direccion)
        print("Unidad:", registro.get("unit", "No disponible"))
        print(
            "Factor de escala:",
            registro.get("multiplier", "No disponible"),
        )
        print(
            "Tipo de registro:",
            registro.get("modbus_type", "No disponible"),
        )
    else:
        print("\nError: registro no encontrado.")
        print("Verifique la direccion o el nombre ingresado.")

    intento += 1
    print("Intento", intento, "de", max_intentos, "\n")

else:
    print("Se alcanzo el limite de consultas.")

print("Fin del programa.")
