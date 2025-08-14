num = [987654321,2,7654321,56,1234567, 1, 88888, 3, 42,999999,5,1000000000,13,101010,7,444, 9, 2, 13, 9]   

def conta_ocorrencias(valor, lista):
    return lista.count(valor)

print(conta_ocorrencias(13, num))
print(conta_ocorrencias(1000000000, num))