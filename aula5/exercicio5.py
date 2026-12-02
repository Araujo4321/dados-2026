# Peça uma palavra ao usuário e conte quantas vogais ela possui.

palavra = input("Digite uma palavra: ").lower()

quantidade = 0
Amor
for letra in palavra:
    if letra in "aeiouáàâãéêíóôõú":
        quantidade = quantidade + 1

print("Quantidade de vogais: ", quantidade)