# contador = int(input("Insira um valor: "))

# while contador >= 1:
#     print(f"contagem regressiva: {contador}")
#     contador -= 1

# num = []

# for n in range (1,6):
#     numero = int(input("Insira um valor: "))
#     num.append(numero)

# soma = 0 
# for numero in num:
#     soma += numero
 
# print(soma)

valor_total = 0
while True:
    valor = float(input("Insira um valor: "))
    if valor == 0:
        break
    valor_total += valor

print(valor_total) 

opc = input("Deseja continuar?: ")

comidas = input("Escoçha uma das refeições: pastel ou pizza: ")

pastel = 0
pizza = 0

while True:
    if opc == "sim":
        comidas = input("Escoçha uma das refeições: pastel ou pizza: ")
        if comidas == "pastel":
            pastel += 1
        elif comidas == "pizza":
            pizza += 1
    else:
        print(f"Quantidade de pastéis: {pastel}, enquanto que a pizza foi escolhida {pizza} vezes")
        break



