contador = 0
soma = 0

for i in range(5):
    numero = int(input("Digite um número: "))
    
    if numero > 10:
        contador += 1
        soma += numero

print("Quantidade de números maiores que 10:", contador)
print("Soma dos números maiores que 10:", soma)