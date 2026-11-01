livro = {"Título":" A volta dos que não foram",
        "Autor":"Jalim Rabei",
        "Ano":1967}

print(livro.items())

print("//////////////////////////////////////")

nome = input("Escreva seu nome: ")
idade = int(input("Digite sua idade:"))

usuario = {"usuario": nome,"idade": idade}

if usuario["usuario"] == "Tonhão" and usuario["idade"] >= 18:
    print(f"O acesso do usuário {nome} foi autorizado!")
else:
        print(f"O acesso do usuário {nome} foi negado!")

print("//////////////////////////////////////")
user_correto = "Otávio"
senha_correta = "1234"

valores = {"usuário":user_correto,
           "senha":senha_correta}

user = input("Escreva seu nome de usuário: ")
senha = str(input("Escreva sua senha de usuário: "))

valores_entrada = {"usuario1":user,
                   "senha1":senha}

if valores_entrada["usuario1"] == valores["usuário"] and valores_entrada["senha1"] == valores["senha"]:
      print("Seu login foi um sucesso!")
else:
      print("Seu nome de usuário ou senha estão incorretos!")