nome = input("Nome do cliente")
saldo = float (input("digite o saldo do cliente"))
saque = float (input("digite o valor do saque"))

print (type(nome))
print (type(saldo))

if saque <= 0:
    print("Valor de saque invalido")
elif saque > saldo:
    print("Valor insuficiente para o saque")
else:
    #saldo = saldo - saque
    saldo -= saque
    print(f"Saque realizado com sucesso. \n seu saldo atual e R$ {saldo:.2f}")
