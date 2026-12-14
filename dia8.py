#Gestor de gastos

def gestor_de_gastos(lista_de_gastos):
    total = 0
    for gasto in lista_de_gastos.values():
        total += gasto
    return total

def promedio_de_gastos(lista_de_gastos):
    total = gestor_de_gastos(lista_de_gastos)
    numero_de_categoria = len(lista_de_gastos)
    return total/numero_de_categoria

def maxima_categoria(lista_de_gastos):
    gasto_maximo=0
    categoria_maxima=""
    for categoria , gasto in lista_de_gastos.items():
        if gasto > gasto_maximo:
            gasto_maximo=gasto
            categoria_maxima=categoria
    return categoria_maxima, gasto_maximo


diccionario_de_gastos={"comida":350, "transporte":120,"gym":80,"salidas":200}
x = gestor_de_gastos(diccionario_de_gastos)
print(x)

y = promedio_de_gastos(diccionario_de_gastos)
print(y)

z = maxima_categoria(diccionario_de_gastos)
print(f"categoria maxima: {z}")




