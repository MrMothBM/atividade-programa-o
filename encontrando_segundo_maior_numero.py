num = [987654321,2,7654321,56,1234567, 1, 88888, 3, 42,999999,5,1000000000,13,101010,7,444, 9, 2, 13, 9]   

def segundo_maior(lista):
    if len(lista) < 2:
        return None
    maior = float('-inf')
    segundo = float('-inf')
    for num in lista:
        if num > maior:
            segundo = maior
            maior = num
        elif num > segundo and num != maior:
            segundo = num
    if segundo == float('-inf'):
        return None
    return segundo

print(segundo_maior(num))