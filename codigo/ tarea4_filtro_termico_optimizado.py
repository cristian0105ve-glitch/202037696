
# ESCENARIO 2: FILTRADO DE RUIDO TERMICO
# Sensor RTD PT100
# Codigo optimizado bajo el estandar PEP 8

 
temperaturas_caldera = [
    110.5,
    112.3,
    115.8,
    111.2,
    118.4,
] * 2000


def filtrar_ruido_termico_original(temperaturas):
    """Calcula promedios acumulados mediante ciclos anidados."""
    temperaturas_filtradas = []

    for indice in range(len(temperaturas)):
        suma_temporal = 0.0

        for posicion in range(indice + 1):
            suma_temporal += temperaturas[posicion]

        promedio = suma_temporal / (indice + 1)
        temperaturas_filtradas.append(promedio)

    return temperaturas_filtradas


def filtrar_ruido_termico_optimizado(temperaturas):
    """Calcula promedios acumulados usando una suma acumulada."""
    temperaturas_filtradas = []
    suma_acumulada = 0.0

    for indice, temperatura in enumerate(temperaturas):
        suma_acumulada += temperatura
        promedio = suma_acumulada / (indice + 1)
        temperaturas_filtradas.append(promedio)

    return temperaturas_filtradas


# Ejecutar el algoritmo optimizado
resultado_optimizado = filtrar_ruido_termico_optimizado(
    temperaturas_caldera
)

# Verificar resultados
print("FILTRADO DE RUIDO TERMICO - RTD PT100")
print("Lecturas procesadas:", len(resultado_optimizado))
print("Primer promedio:", resultado_optimizado[0])
print("Ultimo promedio:", resultado_optimizado[-1])
