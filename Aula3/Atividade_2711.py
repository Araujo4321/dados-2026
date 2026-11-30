# Implemente um programa que considera as seguintes opções para determinar se o usuário usará a fila preferencial ou a fila comum.
# O usuário usa a fila preferencial caso :
# ● Possui mais de 65 anos : Usa fila preferencial
# ● É deficiente físico : Usa fila preferencial
# ● É gestante : Usa fila preferencial
# O programa recebe como entrada nome, a idade, e a condição especial do usuário, se houver.
# Exemplo de entrada: Maria, 22, deficiente
# Saída esperada: Fila preferencial

nome=input("Insira nome:")
idade=int(input("Insira idade:"))
condicao=input("Informe a sua condição(gestante ou deficiente):").lower()
if idade>65 or condicao=="gestante" or condicao=="deficiente":
    print("Fila preferencial")
else:
    print("Não preferencial")

