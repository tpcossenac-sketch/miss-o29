numero = int(input("Digite um número inteiro para ver a tabuada: "))
print("Tabuada de", numero)
for i in range(1, 11):
    print(numero, "x", i, "=", numero * i)