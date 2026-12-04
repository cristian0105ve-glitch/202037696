
"""Simulacion de control de presion en una red de gas natural."""

PRESION_INICIAL = 1.5
LIMITE_CRITICO = 6.0
MAX_LECTURAS = 10

presion = PRESION_INICIAL

for lectura in range(MAX_LECTURAS):
    print(f"Lectura {lectura + 1}: {presion:.2f} bar")

    if presion >= LIMITE_CRITICO:
        print("CRITICO: Ruptura inminente. Abortar.")
        break

    if presion < 2.0:
        print("Accion: Inyectando presion a la red")
        presion += 0.5
    elif 2.0 <= presion <= 4.5:
        print("Accion: Flujo nominal estabilizado")
        presion += 0.1
    else:
        print("Accion: Purga de emergencia abierta")
        presion -= 0.8
