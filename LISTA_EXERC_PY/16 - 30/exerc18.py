# 18 - . Dada uma lista com 15 números, use um laço for para remover todas as 
# duplicatas. Ao final, imprima a lista com apenas valores únicos.

list_num = [1,2,3,4,4,5,6,7,7,8,9,10,10,14,15]
list_num_arrumada = []

for num in list_num:
    if num not in list_num_arrumada:
        list_num_arrumada.append(num)

print(list_num_arrumada)