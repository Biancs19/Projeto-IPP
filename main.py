def main():
    # Menu principal do programa
    while True:
        print("\n===== GESTÃO DE ALUGUER DE AUTOMÓVEIS =====")
        print("1 - Gerir carros")
        print("2 - Gerir clientes")
        print("3 - Registar aluguer")
        print("4 - Registar devolução")
        print("0 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            print("Escolheu a opção de gerir carros.")

        elif opcao == "2":
            print("Escolheu a opção de gerir clientes.")

        elif opcao == "3":
            print("Escolheu a opção de registar um aluguer.")

        elif opcao == "4":
            print("Escolheu a opção de registar uma devolução.")

        elif opcao == "0":
            print("Programa terminado.")
            break

        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()   