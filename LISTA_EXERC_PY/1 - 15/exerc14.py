# 14 - Crie uma lista de 10 números. Use um laço while para imprimir cada número 
# até encontrar um que seja maior que 50. 

list_num = [1,2,3,4,5,6,7,8,51,10]

num = 0


while num < len(list_num):
    print(list_num[num])
    if list_num[num] > 50:
        print("Número maior que 50 encontrado! Programa finalizado")
        break

    num += 1