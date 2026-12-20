def contador_de_palabras(texto):
    diccionario={}
    lista = texto.split()
    for x in lista:
        if x in diccionario:
            diccionario[x] += 1
        else:
            diccionario[x] = 1
    return diccionario
    
texto = input("Ingresa un texto: ")
x=contador_de_palabras(texto)
print(x)
    