# 48 - Crie um dicionário para um produto com as chaves: nome, preço, disponível. 
# Use um laço for para imprimir uma mensagem "O produto [nome] está 
# disponível" ou "O produto [nome] está indisponível".

produto = {
    "nome": "Fone de ouvido",
    "preço": 189.90,
    "disponível": False,
}

for msg in produto:
    if produto["disponível"] == True:
        mensagem = f"O produto {produto["nome"]} está disponível"
    else:
        mensagem = f"O produto {produto["nome"]} está indisponível"

print(mensagem)