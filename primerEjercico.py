cuenta=int(input("Total a pagar: "))
propina=int(input("porcentaje de propina: "))


if propina > 0 and propina <=19:
    print("Si hay propina")
    propina=propina*cuenta/100
    cuenta=propina+cuenta
    print("Total a pagar: ")
    print(cuenta)
elif propina >= 20:
    print("Propina generosa")
    propina=propina*cuenta/100
    cuenta=propina+cuenta
    print("Total a pagar: ")
    print(cuenta)
else:
    print("No hay propina")
    print("Total a pagar: ")
    print(cuenta)