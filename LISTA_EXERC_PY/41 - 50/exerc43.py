#exercicio 43

frase_miranha = "Com grandes poderes, vem grandes responsabilidades."

frequencia = {}

for letra in frase_miranha:
    if letra != " ":  
        if letra in frequencia:
            frequencia[letra] += 1
        else:
            frequencia[letra] = 1

frequencia_ordenada = dict(sorted(frequencia.items()))

print(frequencia_ordenada)

print()

