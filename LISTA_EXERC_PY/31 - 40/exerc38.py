# 38 - Crie um dicionário com 5 nomes de cidades e suas populações. Use um laço for 
# para imprimir apenas as cidades com mais de 1 milhão de habitantes. 

cidades = {
    "Guaratinguetá": 1288623,
    "Aparecida": 1512355,
    "Lorena": 102456,
    "Potim":10238,
    "Taubaté":1788522
}

for cidade, populacao in cidades.items():

    if populacao > 1000000 :
        print(cidade)