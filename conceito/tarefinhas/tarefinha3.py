nota = float(input("Digite sua nota: "))

if nota == 9 or nota == 10:
    print("Nota Excelente!")
elif nota == 9 or nota == 8:
    print("Nota muito boa!")
elif nota == 7 or nota == 6:
    print("Nota regular!")
else:
    print("Nota abaixo da média!")

valor_compra = float(input("Digite o valor de sua compra: "))

cliente_cadastro = True

if valor_compra >= 100 and cliente_cadastro:
    print("Frete grátis aplicado")
else:
    print("Frete não aplicado")