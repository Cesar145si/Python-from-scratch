parametro=input("Escribe palabras: ")

def contador_de_palabras(parametro):
    dicc={}
    lista_parametro=parametro.split()
    for x in lista_parametro:
        if x in dicc:
            dicc[x]+=1
        else:
            dicc[x]=1
    return dicc

x = contador_de_palabras(parametro)
print(x)

def mas_repetido(diccionario_palabras):
    clave_max=""
    valor_max=0
    for clave , valor in diccionario_palabras.items():
        if valor > valor_max:
            valor_max = valor
            clave_max=clave
        return valor_max, clave_max

y = mas_repetido(x)    
print(y)     






