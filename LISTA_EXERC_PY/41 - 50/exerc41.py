#exercicio 41

famosos_2025 = {
    "Bruna Tavares" : 39,
    "Demi Moore": 62,
    "Sabrina Carpenter" : 26,
    "Scarlett Johansson": 40,
    "Taylor Swift" : 35
}

nomes_mais_30 = []

for nome, idade in famosos_2025.items():

    if idade > 30:

        nomes_mais_30.append(nome)

print(f"Dicionário de pessoas famosas: {famosos_2025}")
print(f"Nomes de pessoas com mais de 30 anos: {nomes_mais_30}")

print()

