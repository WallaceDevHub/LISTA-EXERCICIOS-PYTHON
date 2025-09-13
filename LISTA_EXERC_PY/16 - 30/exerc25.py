#exercicio 25

lista_10numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

for num in lista_10numeros:
    print(f"- Tabuada do {num} -")

    for i in range(1, 11):
        resultado = num * i
        print(f"{num} x {i} = {resultado}")
    print("\n")

print()

