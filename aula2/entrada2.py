horas_normais = float (input("Digite o numero de horas trabalhadas por ano:"))
horas_extras = float (input("Digite o numero de horas extras trabalhadas por ano:"))
salario = (horas_normais*10.00)+(horas_extras*15.00)


print(f"O salario da pessoa eh {salario:.2f}")