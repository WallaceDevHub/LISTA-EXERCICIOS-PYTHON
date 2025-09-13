# 24 -  Crie uma lista de 5 palavras. Use um laço for para criar uma nova lista contendo 
# as palavras em maiúsculas.

list_palavra = ["Notebook", "Apontador", "Mouse", "Fone de ouvido", "Caderno"]

list_palavra_maiuscula = []

for palavra in list_palavra:

    palavra_maiuscula = palavra.upper()

    list_palavra_maiuscula.append(palavra_maiuscula)

print(list_palavra_maiuscula)