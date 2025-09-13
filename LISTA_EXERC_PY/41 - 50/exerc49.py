#exercicio 49

# Dicionário aninhado
paises_asia = {
    "China": {"capital": "Pequim", "população": 1_400_000_000},
    "Coreia do Sul": {"capital": "Seul", "população": 52_000_000},
    "Japão": {"capital": "Tóquio", "população": 125_800_000},
    "Índia": {"capital": "Nova Délhi", "população": 1_380_000_000},
    "Tailândia": {"capital": "Bangkok", "população": 69_800_000}
}

# Laços aninhados para mostrar as capitais
for pais, info in paises_asia.items():
    for chave, valor in info.items():
        if chave == "capital":
            print(f"A capital do país {pais} é {valor}.")
            
print()