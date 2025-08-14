natureza = ["rio", "floresta", "leão", "montanha", "oceano", "estrela", "vento", "cachoeira", "lua", "girassol"]

def extrai_nomes(lista_objetos):
    return [obj for obj in lista_objetos if isinstance(obj, str)]

print(extrai_nomes(natureza))