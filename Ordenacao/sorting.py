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