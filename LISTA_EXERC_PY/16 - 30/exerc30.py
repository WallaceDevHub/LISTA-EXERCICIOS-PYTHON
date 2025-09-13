# 30. Crie uma lista de strings. Use um laço for para contar a quantidade de strings 
# que começam com a letra 'P'. 

list_str = ["Pêssego", "Pêra", "Mamão", "Abacate", "Maçã"]

cont_p = 0

for nome in list_str:
    letra = nome[0].lower()

    if letra == "p":
        cont_p += 1

print("Quantidade de strings que começam com p: ", cont_p)
