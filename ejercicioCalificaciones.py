calificaciones=[8.4,9,6,7,7.4,10,6.7,8.9,6]

calificaciones.sort()
print(calificaciones)
calificaciones.pop(0)
print(calificaciones)
cuantos=len(calificaciones)
suma=sum(calificaciones)
promedio=suma/cuantos

print(promedio)