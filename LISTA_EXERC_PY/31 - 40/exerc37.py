#exercicio 37

linguagens_dos_cursos = {
    "Análise e Desenvolvimento de Sistemas" : "JavaScript",
    "Ciência da Computação" : "SQL",
    "Ciência de Dados" : "Python",
    "Engenharia de Software": "Python",
    "Engenharia de Computação": "C++",
}

linguagem_procurada = "Python"
encontrado = False

for linguagem in linguagens_dos_cursos.values():
    if linguagem == linguagem_procurada:
        encontrado = True
        break 
    
if encontrado:
    print(f"A linguagem '{linguagem_procurada}' foi encontrada nos valores do dicionário.")
else:
    print(f"A linguagem '{linguagem_procurada}' não foi encontrada nos valores do dicionário.")

print()

