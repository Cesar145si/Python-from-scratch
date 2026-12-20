def saludo(nombre2):
    print("hola " + nombre2)
    print("que tengas un buen dia")

nombre="cesar"
saludo(nombre)



def saludo2(nombre3):
    print("hola " + nombre3)
    print("que tengas un buen dia ")

nombre4=input("Ingresa tu nombre: ")
saludo2(nombre4)

def saludo2(primer_nombre , apellido):
    print("hola " + primer_nombre + " " + apellido)
    print("que tengas un buen dia ")

nombre5=input("Ingresa tu nombre: ")
saludo2(nombre5 , "martinez")


def saludo2(primer_nombre , apellido, edad):
    print("hola " + primer_nombre + " " + apellido + " Tienes " + str(edad) + " años de edad")
    print("que tengas un buen dia ")

nombre6=input("Ingresa tu nombre: ")
saludo2(nombre6 , "martinez", 21)



def multiplicar(numero_uno, numero_dos):
    resultado= numero_uno * numero_dos
    return resultado

print(multiplicar(6,8))
x=multiplicar(6,8)
print(x)

def multiplicar2(numero_uno_1, numero_dos_1):
    return numero_uno_1 * numero_dos_1

x2 = multiplicar2(2,5)
print(x2)