try:    
    temperatura = float(input("Digite a temperatura: "))

    if temperatura >= 30:
        print("MUITO QUENT🥵")
    elif temperatura >= 20:
        print("AGRADAVEL👌")
    elif temperatura >= 10:
        print("Esta frio🥶")
    else:
        print("SURTA FROZEN❄️")

except ValueError:
    print("voce nao digitou um numero: ")