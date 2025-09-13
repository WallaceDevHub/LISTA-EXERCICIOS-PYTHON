# 50 - Crie um dicionário que mapeie nomes de pessoas para suas listas de hobbies. 
# Use um laço for para encontrar e imprimir o nome das pessoas que têm 
# "leitura" como um de seus hobbies. 

hobbies_pessoas = {
    "Wallace": ["futebol", "academia", "leitura"],
    "Diego": ["futebol", "volei", "música"],
    "Miguel": ["academia","programação","leitura"]
}

for nome, hobbies in hobbies_pessoas.items():

    if "leitura" in hobbies:
        print(nome)

