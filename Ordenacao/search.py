from ListaLigada.lista_ligada import ListaLigada
lista = ListaLigada()

#Busca binária
def binary_search(lista, item, begin = 0, end = None):
    if end is None:
        end = len(lista) - 1
    if begin <= end:
        m = (begin + end) // 2
        if lista[m] == item:
            return m
        if item < lista[m]:
            return binary_search(lista, item, begin, m - 1)
        else:
            return binary_search(lista, item, m + 1, end)
    return None