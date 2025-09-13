#exercicio 45

estoque_cacau_show = {
    "Drageados Clássicos ao Leite com Licor 150g" : 101,
    "Marshmallow MonteBello Mousse de Chocolate 90g" : 32,
    "Tablete LaNut ao Leite e Branco Pistache 130g": 9,
    "Trufa La Creme ao Leite 13,5g": 6,
    "Wafer Biscoiteria Coberto ao Leite 80g" : 10,
}

for produto, quantidade in estoque_cacau_show.items():
    print(f"{produto}: {quantidade} unidades")
    if quantidade < 10:
        print("Estoque baixo!\n")
        
print()

