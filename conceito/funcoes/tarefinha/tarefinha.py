num = int(input("Insira um valor: "))
def quadrado(num):
    return num * num

print(f"O quadrado de {num} é {quadrado(num)}")

quadrado(num)

nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))

def apresentacao(nome, idade):
    print(f"Olá! meu nome é {nome} e tenho {idade} anos.")

    return apresentacao

apresentacao(nome, idade)

valor = int(input("Digite um valor: "))
def num_par(valor):

    if valor % 2 == 0:
        print(f"O número {valor} é par.")
        return valor
    else:
        print(f"O número {valor} é ímpar.")
        return None

num_par(valor)