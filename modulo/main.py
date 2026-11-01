# from funcoes import saudar
# from modulo1.math import dobro, metade
# from modulo1.operacoes import soma, subtracao, multiplicacao, divisao
# from modulo1.par import verificador_par 
# from modulo1.formatador import texto_alto
from modulo2.user import usuario , verificar_idade

nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))

# # saudar(nome)
# # print(soma(n1, n2))
# # print(subtracao(n1, n2))
# # print(multiplicacao(n1, n2))
# # print(divisao(n1, n2))
# # verificador_par(numero)
# # print(texto_alto(texto))
# print(dobro(v))
# print(metade(v))

usuario(nome, idade)
verificar_idade(usuario(nome, idade))







