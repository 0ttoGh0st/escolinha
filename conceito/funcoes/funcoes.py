# nome = input("Digite seu nome: ")

# def saudacao(nome):
#      print(f"Olá {nome}, seja bem-vindo(a)!")

# saudacao(nome)

v1 = int(input("Digite um valor: "))
v2 = int(input("Digite outro valor: "))

def soma(v1, v2):
    somatorio = v1 + v2
    print(f"A soma entre {v1} e {v2} é {somatorio}")

def sub(v1, v2):
    subtracao = v1 - v2
    print(f"A subtração entre {v1} e {v2} é {subtracao}")
    return subtracao

def mult(v1, v2):
    multiplicacao = v1 * v2
    print(f"A multiplicação entre {v1} e {v2} é {multiplicacao}")
    return multiplicacao

def div(v1, v2):
    if v2 == 0:
        print("Não é possível dividir por zero!")
        return None
    else:
        divisao = v1 / v2
        print(f"A divisão entre {v1} e {v2} é {divisao}")
        return divisao

soma(v1, v2)
sub(v1, v2)
mult(v1, v2)
div(v1, v2)

