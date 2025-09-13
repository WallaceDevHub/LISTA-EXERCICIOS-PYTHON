#exercicio 11
numeros_inteiros = [-5, -4, -3, -2, -1, 1, 2, 3, 4, 5]
soma_negativos = 0 

for inteiros in numeros_inteiros:
     if inteiros < 0:
         soma_negativos = soma_negativos + inteiros
    
print(f"A soma dos numeros negativos fica: {soma_negativos}")

print()

