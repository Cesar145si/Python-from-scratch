diccionario={"hola":3, "mundo":2, "python":1}

print(diccionario)

personas={"cesar":21, "juan":22}

print(personas.get("cesar"))
print(personas.keys())
print(personas.values())
print(personas.items())

for x,y in personas.items():
    print(x,y)

personas.update({"eduardo":21})
print(personas)

personas["cesar"]=23
print(personas)

conjunto_numeros={1,2,3,4,2,3}
print(conjunto_numeros)