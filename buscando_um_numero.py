num = [987654321,2,7654321,56,1234567, 1, 88888, 3, 42,999999,5,1000000000,13,101010,7,444, 9, 2, 13, 9]   

def busca_numero(numero, lista):
    return numero in lista

print(busca_numero(42, num))
print(busca_numero(20, num))