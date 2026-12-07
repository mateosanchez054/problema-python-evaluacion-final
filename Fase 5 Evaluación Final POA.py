#Matriz de recursos y horas trabajadas
recursos = [
    ["Juan", 8, 8, 8, 8, 8],
    ["Ana", 9, 8, 9, 8, 8],
    ["Carlos", 7, 7, 7, 7, 7],
    ["Marta", 10, 8, 9, 8, 9]]

#funcion para calcular horas y clasificar jornada
def analizar_jornada(recurso):
    nombre = recurso[0]

    total_horas = sum(recurso[1:])

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return nombre, total_horas, clasificacion
for recurso in recursos:


# Procesar cada recurso
    nombre, total, clasificacion = analizar_jornada(recurso)

    print("Nombre:", nombre)
    print("Total horas:", total)
    print("Clasificación:", clasificacion)
    print()
