texto = input("Digite a palavra:")
texto_invertido = ""

for letra in texto:
    texto_invertido = letra + texto_invertido
    print(texto_invertido)
if texto == texto_invertido:
    print("Eh um palindromo")
else:
    print("Nao eh palindromo")