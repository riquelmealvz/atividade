print("------------- SISTEMA DE USUARIOS-------------")
print("BEM VINDO...")

def cadastrar(usuario):
       novo_usuario = input("Digite o novo: ")
       usuario.append(novo_usuario)
       print(f"{novo_usuario} Adicionado com sucesso" )

def listrar(usuario):
    for i, usuarios in enumerate(usuario, start=1):
        print(f"{i}. {usuarios}") 
def remover(usuario):
    remover_usuario = input("Digite o nome do usuario: ")
usuario = []

while True:
   
    print("1 - Cadastrar Usuarios: ")
    print("2 - Listar Usuarios: ")
    print("3 - Remover Usuarios: ")
    print("0 - Sair do programa: ")

    opcao = input("Digite a opcao: ")

    if opcao == "1":
        cadastrar(usuario)
    elif opcao == "2":
        listrar(usuarios)
    elif opcao == "3":
        remover_usuario = input("Digite o nome do usuario: ")
        usuario.remove(remover_usuario)
        print(f"{remover_usuario} removido com sucesso !")
    elif opcao == "0":
        break