#exercicio 27

lista_numeros_mediana = [50, 45, 40, 35, 30, 25, 20, 15, 10, 5]

lista_numeros_mediana.sort()

for i in range(len(lista_numeros_mediana)):
    if i == (len(lista_numeros_mediana) // 2) - 1:
 
        valor1 = lista_numeros_mediana[i]
    if i == (len(lista_numeros_mediana) // 2):

        valor2 = lista_numeros_mediana[i]

mediana = (valor1 + valor2) / 2

print(f"Lista ordenada: {lista_numeros_mediana}")
print(f"O primeiro valor do meio é: {valor1}")
print(f"O segundo valor do meio é: {valor2}")
print(f"A mediana da lista é: {mediana}")

print()

