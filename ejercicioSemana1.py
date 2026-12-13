def promedioCalificaciones(calificaciones):
    calificaciones.sort()
    calificaciones.pop(0)
    sumaCalificaciones=sum(calificaciones)
    cantidadDeElementos=len(calificaciones)
    return sumaCalificaciones/cantidadDeElementos



lista=[8.7, 5, 9.8, 7, 6.1, 9, 8, 7.8, 6]
x = promedioCalificaciones(lista)
print(x)

