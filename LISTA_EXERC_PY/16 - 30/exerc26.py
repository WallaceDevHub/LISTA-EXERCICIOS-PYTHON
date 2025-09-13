# 26 -  Crie uma lista de strings. Use um laço for para remover todas as strings que 
# contêm a letra 'a'. 

list_str = ["Apontador", "Mentos", "Pente", "Escova", "Mente"]

list_str_sem_a = []

for nome in list_str[:]:

        if not "a" in nome.lower():
            list_str_sem_a.append(nome)
            
print(list_str_sem_a)