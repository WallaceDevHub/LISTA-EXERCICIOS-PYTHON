# 4 - Crie uma lista com 8 números. Use um laço for para criar uma nova lista que 
# contenha apenas os números pares. 

list = [1,2,3,4,5,6,7,8]

par = []

for num in list:

    if num % 2 == 0:
        par += [num]
    
print("Números pares: ", par)