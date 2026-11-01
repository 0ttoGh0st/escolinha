def usuario(nome, idade):
    
    usuario = {
        "nome": nome,
        "idade": idade
    }
    
    print(f"Usuário {usuario['nome']} com idade {usuario['idade']} registrado com sucesso.")
    
    return usuario

def verificar_idade(usuario):
    if usuario["idade"] >= 18:
        print(f"{usuario['nome']} é maior de idade.")
        return True
    else:
        print(f"{usuario['nome']} é menor de idade.")
        return False
