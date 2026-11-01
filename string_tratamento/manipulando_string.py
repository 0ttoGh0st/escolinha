fruta = "banana"
# print(fruta[0:6]) # O índice de qualquer elemento em código Python se inicia no 0

frase = "Eu amo Java" # valor de caracteres são contados de forma literal (começando pelo 1)

tamanho_frase = len(frase)

print(f" A frase {frase} possui {tamanho_frase} caracteres")

# Função len() serve para contar a quantidade de caracteres em um código.

frase1 = "Python é duvidoso"

contagem_caractere = frase1.count('o')
print(contagem_caractere)

# Função .count() serve para contar quantas vezes um caractere se repetiu em um enunciado. 

print(frase1.find('P')) # Função .find() é utilizada para descobrir o índice do elemento em um código.


# Você, uma hora ou outra, irá ceder para a carne que tu juras que não entra no seu estômago.

if 'Java' in frase:
    print(" Java está na frase! ")
else:
    print(" Java não está na frase! ")

# A função IN serve para verificar se um elemento está ou não localizado numa variável

print(frase.upper()) # Função .upper()  serve para deixar todo texto em maiúsculo.

print(frase.lower()) #  serve para deixar todo texto em minúsculo.

# Função .strip() serve para cortar os espaços laterais de um texto muito espaçado

# .capitalize() serve para pôr a primeira palavra em maiúscula

# .title() serve para colocar a primeira letra de cada palavra de um código em maiúscula

# .replace() substitui caracteres do código
