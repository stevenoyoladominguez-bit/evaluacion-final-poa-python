# Funcion para evaluar el nivel de compromiso
def evaluar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# Matriz con los datos: [ID Cliente, Duracion en segundos, Clics]
datos_sesiones = [
    [1001, 200, 10],
    [1002, 45, 2],
    [1003, 120, 6],
    [1004, 250, 12],
    [1005, 300, 14]
]

print("REPORTE DE COMPROMISO DE CLIENTES")
print("ID Cliente \t Clasificacion")
print("-----------------------------------")

# Recorremos la matriz para mostrar cada cliente
for fila in datos_sesiones:
    id_cliente = fila[0]
    tiempo = fila[1]
    num_clics = fila[2]
    
    nivel = evaluar_compromiso(tiempo, num_clics)
    print(id_cliente, "\t\t", nivel)