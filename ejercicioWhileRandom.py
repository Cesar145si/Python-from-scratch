import random

numeroRandom=random.randint(1,10)
print("Adivina el numero del 1 al 10")
numero=int(input("Esrcibe el numero: "))
intento=1


while numero!=numeroRandom:
    intento += 1
    print(f"Te equivocaste intento numero:{intento}")
    numero=int(input("Esrcibe el numero: "))
print(f"Acertaste en el intento {intento}")




    