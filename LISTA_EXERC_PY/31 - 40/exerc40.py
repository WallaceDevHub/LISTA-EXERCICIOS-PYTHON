# 40 -  Crie um dicionário com 5 nomes de frutas e suas cores. Use um laço for para 
# adicionar uma nova fruta com sua cor. 

frutas = {
    "Banana": "Amarela",
    "Maçã": "Vermelha",
    "Abacate": "Verde",
    "Laranja": "Laranja",
    "Limão": "Verde"
}

nova_fruta = {
    "Melancia":"Verde"
}

for fruta, cor in nova_fruta.items():

    frutas[fruta] = cor

print(frutas)
