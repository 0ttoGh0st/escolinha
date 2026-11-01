opc_comida = int(input("escolha as opções de 1 até 3"))

match opc_comida:

    case 1:
        print("Pastel tora boga")
    case 2:
        print("pizza queijuda")
    case 3:
        print("Burgão sinistro")
    case _:
        print("Você é saudável")