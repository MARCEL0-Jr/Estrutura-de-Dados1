from ListaLigada.lista_ligada import ListaLigada
lista = ListaLigada()

def selection_sort(self, lista):
    for j in range(self.tamanho):
        min_index = j
        for i in range(j, self.tamanho):
            if lista[i] < lista[min_index]:
                min_index = lista[i]
        
        if lista[j] > lista[min_index]:
            aux = lista[j]
            lista[j] = lista[min_index]
            lista[min_index] = aux

def bubble_sort(self, lista):
    for j in range(self.tamanho - 1):
        for i in range(self.tamanho - 1):
            if lista[i] > lista[i + 1]:
                #troca de elementos
                lista[i], lista[i + 1] = lista[i + 1], lista[1]

def insertion_sort(self, lista):
    for i in range(1, self.tamanho):
        chave = lista[i]
        j = i - 1

        while j >= 0 and lista[j] > chave:
            lista[j + 1] = lista[j]
            j -= 1
        lista[j + 1] = chave

def mergesort(lista, inicio = 0, fim = None):
    if fim is None:
        fim = len(lista)
    if(fim - inicio > 1):
        meio = (fim + inicio) // 2
        mergesort(lista, inicio, meio)
        mergesort(lista, meio, fim)
        merge(lista, inicio, meio, fim)

def merge(lista, inicio, meio, fim):
    left = lista[inicio:meio]
    right = lista[meio:fim]
    i, j = 0, 0
    for k in range(inicio, fim):
        if i >= len(left):
            lista[k] = right[j]
            j += 1
        elif j >= len(right):
            lista[k] = left[i]
            i += 1
        elif left[i] < right[j]:
            lista[k] = left[i]
            i += 1
        else:
            lista[k] = right[j]
            j += 1