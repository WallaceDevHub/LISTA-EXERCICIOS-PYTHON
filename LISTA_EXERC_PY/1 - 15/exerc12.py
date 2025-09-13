# 12 - Crie uma lista de 5 palavras. Use um laço for para contar e imprimir o número 
# total de vogais em todas as palavras. 

list = ["Alicate", "Britadeira", "Liquidificador", "Cafeteira", "Faca"]

num_vogais = 0

for palavra in list:

    for letra in palavra.lower():
        if letra in "aeiou":
            num_vogais += 1
    
print("Total de vogais: ", num_vogais)
