# 46 - Crie um dicionário que contenha os nomes de 5 funcionários e seus salários. 
# Use um laço for para dar um aumento de 10% para cada funcionário e imprimir 
# o novo salário.

funcionarios = {
    "Wesley": 1500.00,
    "José" : 2200.00,
    "Rubens" : 1689.00,
    "Amarildo" : 2300.00,
    "Gumercindo" : 1500.01
}

for nome in funcionarios:

    funcionarios[nome] = funcionarios[nome] * 1.10
    

for nome, salario in funcionarios.items():
    print("O novo salário de", nome, "é R$", round(salario,2))
        
    


    