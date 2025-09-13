# 20 - Crie uma lista de 10 números. Use um laço for para contar quantas vezes o 
# número 5 aparece na lista. 

list_num = [1,2,3,4,5,5,7,5,8,5]

cont_5 = 0

for num in list_num:

    if num == 5:
        cont_5 += 1

print("O número 5 aparece", cont_5, "vezes na lista.")