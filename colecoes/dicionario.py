pessoa = {"Pessoa": "Tonhão dos seis caminhos",
          "idade": "Número inestimável (possivelmente 67 milhões de anos)",
          "Cidade": "Caucaia de mel",
          "profissoes":['Programador', 'Designer', 'Pintor']
}

# print(pessoa["Pessoa"])

# pessoa["Pessoa"] = "Shaolin matador de muriçoca"

# print(pessoa["Pessoa"])
# #del pessoa["Cidade"]

# print(pessoa["profissoes"][2]) 

# print(pessoa.keys())
# print(pessoa.values())

valores = list(pessoa.values())
# print(valores[2])
# print(pessoa.items())

print(pessoa.get("Telefone"))