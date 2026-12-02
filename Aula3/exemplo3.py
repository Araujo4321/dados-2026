nota1 = float(input("digite a primeira nota:"))
nota2 = float(input("digite a segunda nota:"))
media = (nota1 + nota2)/2
print(f"Media: {media:.1f}")

if media >=9:
    print("Aprovado com Louvor!")
elif media >=7:
    print("Aprovado")
elif media >=5:
    print("Recuperacao")
else:
    print ("Reprovado")