# 42 - Crie um dicionário de alunos e suas notas (em uma lista). Exemplo: {'João': [8.5, 
# 9.0], 'Maria': [7.0, 6.5]}. Use um laço for para calcular a média de cada aluno e 
# imprimir o resultado. 

alunos = {
    "Wallace" : [8.0, 9.5, 10],
    "Miguel": [8.5, 7.5, 10],
    "Diego": [9, 7, 9.5]
}

media = 0

for nomes, notas in alunos.items():

    media = round(sum(notas)/len(notas),2)
    
    print(nomes,"sua média foi de:", media )


   