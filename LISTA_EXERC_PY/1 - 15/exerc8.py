# 8 - Crie uma lista de 10 números. Use um laço for para encontrar e imprimir o 
# maior número da lista. 

list = [1,222,3,4444,5,666,7,888,9,10]

maior_num = 0

for num in list:
    if num > maior_num:
        maior_num = num

print("Maior número é: ", maior_num)
