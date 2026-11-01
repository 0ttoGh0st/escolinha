ano_atual = int(input("Digite o ano atual: "))
ano_nasc = int(input("Digite o ano que você nasceu: "))

idade = ano_atual - ano_nasc
print(f"você tem {idade} anos!")

print("//////////////////////////")

v1 = int(input("Digite um valor: "))
v2 = int(input("Digite outro valor: "))

soma = v1+v2
sub = v1-v2
mult = v1*v2
div = v1/v2

print(soma)
print(sub)
print(mult)
print(div)

print("//////////////////////////")

nota1 = float(input("Digite sua primeira nota: "))
nota2 = float(input("Digite sua segunda nota: "))
nota3 = float(input("Digite sua terceira nota: "))

media = (nota1+nota2+nota3)/3
print(f"A nota do fulaninho foi {media}")

if media > 6:
    print("Aluno aprovado!")
else:
    print("Aluno reprovado!")