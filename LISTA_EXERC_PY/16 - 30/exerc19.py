#exercicio 19

lista_numeros = [6, 12, 18, 24, 30, 36, 42, 48, 54, 60]

soma_pares = 0
contador_pares = 0

for numero in lista_numeros:
    if numero % 2 == 0: 
        soma_pares += numero
        contador_pares += 1

if contador_pares > 0: 
    media_pares = soma_pares / contador_pares
    print(f"A lista de números é: {lista_numeros}")
    print(f"A média dos números pares é: {media_pares}")
else:
    print("Não há números pares na lista.")
    
print()

