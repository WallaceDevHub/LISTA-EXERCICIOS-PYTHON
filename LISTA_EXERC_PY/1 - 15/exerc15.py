#exercicio 15

nomes_pessoas = ["Pedro", "Maria", "Livia", "Marian", "Analice", "Ana", "Giovanna", "Agata", "Maria Eduarda", "Maria Regina"]
indice = 0 

while indice < len(nomes_pessoas):
    nome_atual = nomes_pessoas[indice]
    print(nome_atual)
    if nome_atual == "Ana":
        break
    indice += 1
    
print()

