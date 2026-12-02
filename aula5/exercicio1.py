#Pedir o usuário para digitar um número e mostrar a tabuada desse número

numero = int(input("Digite um numero"))

for i in range(1,11):
    print(f"{numero}x{i}={numero*i}")