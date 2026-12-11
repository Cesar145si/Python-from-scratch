texto="hola mundo hola"

lista=texto.split()
print(lista)

diccionario={}

for x in lista:
    if x in diccionario:
        diccionario[x]+=1
    else:
        diccionario[x]=1

print(diccionario)


texto2="hola mundo hola python aprendiendo python aprendiendo a programar"

lista2=texto2.split()
print(lista2)

diccionaario2={}


for x in lista2:
    if x in diccionaario2:
        diccionaario2[x]+=1
    else:
        diccionaario2[x]=1
print(diccionaario2)