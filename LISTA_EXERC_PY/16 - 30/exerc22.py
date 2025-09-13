# 22 -  Crie uma lista de 10 números. Use um laço for para criar uma nova lista com o 
# dobro de cada número. 

list_num = [1,2,3,400,5,6,7,8,9,10]
list_num_dobro = []

for num in list_num:

    num *= 2

    list_num_dobro.append(num)

print(list_num_dobro)