idade = 20
possui_habilitacao = True

if idade >= 18 and possui_habilitacao:
    print("pode dirigir")
else:
    print("nao pode dirigir")

print("pode dirigir" if idade >= 18 and possui_habilitacao else "Nao pode dirigir")