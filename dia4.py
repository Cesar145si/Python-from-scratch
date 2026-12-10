my_list=["cesar",21,"juan",22]

print(my_list[0])
print(my_list[-1])

print(my_list[0:2])

my_list.append("eduardo")
print(my_list)

my_list.insert(2,"nvElemento")
print(my_list)

my_list.remove("cesar")
print(my_list)

my_list.pop(2)
print(my_list)

my_list.append(22)
print(my_list.count(22))

my_list.reverse()
print(my_list)

my_list.clear()
print(my_list)

numeros=[1,3,5,7,2,4,6]
numeros.sort()
print(numeros)

numeros.sort(reverse=True)
print(numeros)


palabras=["d","b","c","a"]

palabras.sort()
print(palabras)

tupla=("cesar",21,"juan",22,21)
print(tupla)

print(tupla.index(21))

print(tupla.count(21))



lista=[1,2,3]
nueva_lista=[]
for numero in lista:
    nueva_lista.append(numero*2)
print(nueva_lista)

squares = [x**2 for x in range(10)]

nueva_lista = [numero*2 for numero in lista]
print(nueva_lista)

suma=sum([1, 2, 3, 4, 5])
print(suma)

suma_lista=[1,2,2]
suma_resultado=sum(suma_lista)
print(suma_resultado)



elementos=[1,2,3,4,5]
cuantos=len(elementos)
print(cuantos)