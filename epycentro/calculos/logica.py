import math

# Suelos de combo box a valores numericos
SUELOS = {
    "roca": 0.001,
    "dura": 0.002,
    "arena": 0.004,
    "arcilla": 0.006,
    "blando": 0.008
}

# Validaciones de entrada
def parse_float(valor, defecto=0.0):
    try:
        return float(valor)
    except:
        return defecto

def parse_int(valor, defecto=0):
    try:
        return int(valor)
    except:
        return defecto

# Operaciones matemáticas
def magnitud_a_energia(magnitud):
    return 10 ** (1.5 * magnitud)

def intensidad_con_distancia(energia, distancia, k):
    return energia * math.exp(-k * distancia)

def radio_onda(tiempo, velocidad=3.5):
    return tiempo * velocidad

# Llamar desde main
def calcular_simulacion(magnitud_txt, tiempo_txt, tipo_suelo, profundidad_txt=None):
    # Text box a número
    magnitud = parse_float(magnitud_txt)
    tiempo = parse_float(tiempo_txt)
    profundidad = parse_float(profundidad_txt) if profundidad_txt is not None else 0

    # Combo box a coeficiente
    k = SUELOS.get(tipo_suelo.lower(), SUELOS["arena"])

    # Cálculos principales
    energia = magnitud_a_energia(magnitud)
    radio = radio_onda(tiempo)

    # datos que se van a graficar
    datos = []
    for d in range(0, int(radio)):
        intensidad = intensidad_con_distancia(energia, d, k)
        datos.append({
            "distancia": d,
            "intensidad": intensidad
        })

    # Info de regreso a main
    return {
        "magnitud": magnitud,
        "tiempo": tiempo,
        "profundidad": profundidad,
        "tipo_suelo": tipo_suelo,
        "coeficiente": k,
        "energia": energia,
        "radio": radio,
        "datos": datos
    }

# Prueba rápida
if __name__ == "__main__":
    print(calcular_simulacion("6.4", "10", "arena"))
