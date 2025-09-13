#exercicio 39

paises_capitais = {
    "Brasil" : "Brasília",
    "China": "Pequim",
    "Coreia do Sul" : "Seul",
    "Japão": "Tóquio",
    "Tailândia": "Bangkok"
}

for pais, capital in paises_capitais.items():
    if pais == "Brasil":
        print(f"A capital do Brasil é: {capital}")
        break 

print()

