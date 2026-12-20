#Gestor de gastos

#The first function takes the total expenses of a dictionary
def gestor_de_gastos(lista_de_gastos):
    total = 0
    for gasto in lista_de_gastos.values():
        total += gasto
    return total


#The second function takes the average of the expenses of a dictionary
def promedio_de_gastos(lista_de_gastos):
    total = gestor_de_gastos(lista_de_gastos)
    numero_de_categoria = len(lista_de_gastos)
    return total/numero_de_categoria


#The third function takes out the key that has the maximum value inside a dictionary and prints both
def maxima_categoria(lista_de_gastos):
    gasto_maximo=0
    categoria_maxima=""
    for categoria , gasto in lista_de_gastos.items():
        if gasto > gasto_maximo:
            gasto_maximo=gasto
            categoria_maxima=categoria
    return categoria_maxima, gasto_maximo


diccionario_de_gastos={"comida":350, "transporte":120,"gym":80,"salidas":200}


#DAY 9 

categoria_input=input("Dame una categoria: ").lower().strip()
while categoria_input != "salir":
    while True:
        try:
            valor_input=int(input("dame un valor: "))
            break
        except ValueError:
            print("Error caracter no valido por facor vuelva a intentarlo")

    if categoria_input in diccionario_de_gastos:
        diccionario_de_gastos[categoria_input] += valor_input
    else:
        diccionario_de_gastos[categoria_input]=valor_input
    x = gestor_de_gastos(diccionario_de_gastos)
    print(x)
    categoria_input=input("dame una categoria: ").lower().strip()
x = gestor_de_gastos(diccionario_de_gastos)
print(x)

y = promedio_de_gastos(diccionario_de_gastos)
print(y)

z = maxima_categoria(diccionario_de_gastos)
print(f"categoria maxima: {z}")



