# # 28. Crie uma lista de 10 números. Use um laço for para imprimir os números em 
# # ordem decrescente.

list_num = [1,2,3,4,50,6,7,8,9,10]



for i in range(len(list_num)):
    maior = list_num[0]
    for num in list_num:
        if num > maior:
            maior = num
    print(maior)
    list_num.remove(maior)

  

