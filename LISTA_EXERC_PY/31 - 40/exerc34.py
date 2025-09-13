# 34 - Crie um dicionário com 5 produtos e seus preços. Use um laço for para calcular 
# e imprimir o valor total da compra de todos os produtos. 

produtos = [
    {
        "nome":"Fone de ouvido",
        "preço":129.90
    },
    {
        "nome":"Adaptador",
        "preço":99.90
    },
    {
        "nome":"Cabo HDMI",
        "preço":109.90
    },
    {
        "nome":"Monitor",
        "preço":114.90
    },
    {
        "nome":"Processador",
        "preço":125.90
    },
]

sum = 0

for produto in produtos:

    sum += produto["preço"]

print("O valor total da compra é R$",sum)

