from assinante import Assinante
from plataforma import Plataforma

def main():
    plataforma = Plataforma()

    while True:
        print("\n1. Cadastrar")
        print("2. Listar")
        print("3. Cancelar")
        print("4. Sair")

        opcao = input("Opção: ")

        if opcao == "1":
            nome = input("Nome: ")
            plano = input("Plano: ")
            senha = input("Senha: ")
            plataforma.cadastrar_assinantes(Assinante(nome, plano, senha))
            print("Cadastro realizado com sucesso!")

        elif opcao == "2":
            plataforma.listar_assinantes()

        elif opcao == "3":
            id_conta = int(input("ID para cancelar: "))
            if plataforma.cancelar_assinatura(id_conta):
                print("Cancelado com sucesso!")
            else:
                print("Não foi possivel encontrar o ID")

        elif opcao == "4":
            print("Relatorio final:")
            plataforma.listar_assinantes()
            break


if __name__ == "__main__":
    main()