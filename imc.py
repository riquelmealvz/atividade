nome = input("Digite seu nome: ")

peso = float(input("Digite seu peso: "))
altura = float(input("Digite sua altura: "))

imc = peso / (altura * altura)

if imc < 18.5:
     print("ABAIXO DO PESO")
elif imc < 24.9:
     print("PESO NORMAL")
else:
     print("OBESIDADE")

print(f"O IMC do aluno {nome} é : {imc}")