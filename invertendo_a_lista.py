num = [987654321,2,7654321,56,1234567, 1, 88888, 3, 42,999999,5,1000000000,13,101010,7,444, 9, 2, 13, 9]   

def inverte_lista(lista):
    invertida = []
    for i in range(len(lista)-1, -1, -1):
        invertida.append(lista[i])
    return lista[::-1]

print(inverte_lista(num))