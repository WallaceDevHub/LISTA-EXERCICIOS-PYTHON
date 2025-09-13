#exercicio 9
numeros_lista = [10, 29, 38, 47, 56, 100, 92, 83, 74, 65]

menor_numero = numeros_lista [0]

for numero in numeros_lista:
    if numero < menor_numero:
        menor_numero = numero
    
print(f"O menor numero da lista é: {menor_numero}")

print()

