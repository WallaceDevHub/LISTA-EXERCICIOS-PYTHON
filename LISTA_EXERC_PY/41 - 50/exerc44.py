# 44 - Crie uma lista de dicionários, onde cada dicionário representa um livro com 
# titulo e autor. Use um laço for para imprimir o título de todos os livros do autor 
# 'Machado de Assis'. 

livros = [
    {
        "titulo": "Dom Casmurro",
        "autor": "Machado de Assis"
    },
    {
        "titulo": "Capitães da Areia",
        "autor": "Jorge Amado"
    },
    {
        "titulo": "Triste fim de Policarpo Quaresma",
        "autor": "Lima Barreto"
    },
    {
        "titulo": "Vidas Secas",
        "autor": "Graciliano Ramos"
    },
    {
        "titulo": "Iracema",
        "autor": "José de Alencar"
    },
    {
        "titulo": "Memórias Póstumas de Brás Cubas",
        "autor": "Machado de Assis"
    },
]

for livro in livros:

    if livro["autor"] == "Machado de Assis":
        print(livro["titulo"], "-", livro["autor"])