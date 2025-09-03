try:
    nome_carro = input("Digite o nome do carro: ")
    valor_carro = float(input("Digite o valor do carro: "))
    consumo_por_litro = float(input("Digite o consumo KM/L: "))

    print("----------------------------------")
    print(f"Carro   | {nome_carro}")
    print(f"Valor   | R${valor_carro}")
    print(f"Consumo | {consumo_por_litro}KM/l")
    print("-------------------------------")

except ValueError:
     print("Valor digitado errado: ")
