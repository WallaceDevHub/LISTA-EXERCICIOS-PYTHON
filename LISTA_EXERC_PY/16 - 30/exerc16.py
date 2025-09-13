#  16 - Crie uma lista com 10 números inteiros. Use um laço for para separar os 
# números pares e ímpares em duas novas listas.

list_num = [34,2,3,4,5,6,7,8,9,10]

list_par = []
list_impar = []

for num in list_num:

    if num % 2 == 0:
        list_par += [num]
    else:
        list_impar += [num]

print("Lista original: ", list_num)
print("Números pares: ", list_par)
print("Números ímpares: ", list_impar)