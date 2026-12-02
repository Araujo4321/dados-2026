nomes =["Ana", "Roberto", "Carlos", "Sandro"]

procurar = input("Digite o nome a ser procurado:")

for nome in nomes:
    if procurar.lower() ==nome.lower():#lower define que indepente da maiuscula ou minuscula
        print("Nome encontrado!")
        break
    else:
        print("nome nao encontrado")