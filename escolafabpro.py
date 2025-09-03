try:
    nome = input("Digite seu nome: ")
    nota1 = int(input("Digite a primeira nota: "))
    nota2 = int(input("Digite a segunda nota: "))
    nota3 = int(input("Digite a terceira nota: "))

    media = (nota1 + nota2 + nota3) / 3

    if media >= 7:
        print("Aprovado")
    elif media > 4:
        print("Em recuperação")
    else: 
        print("Reprovado")

except ValueError:
    print("Nao colocou um numero: ")
