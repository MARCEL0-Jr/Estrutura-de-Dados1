import random
import os
from time import sleep
from enum import Enum
from pilha import Pilha

class Marca(Enum): #Definição
    Livre = 0
    Parede = 1
    Visitado = 2
    Beco = 3

class Labirinto:
    def criar(n):
        lab = [[
        Marca.Livre for _ in range(n)] for _ in range(n)] #Matriz quadrada

        for i in range(n):
            lab[0][i] = Marca.Parede #Cima         
            lab[n-1][i] = Marca.Parede #Baixo
            lab[i][0] = Marca.Parede #Esquerda
            lab[i][n-1] = Marca.Parede #Direita

        for i in range(1, n-1): #Linha
            for j in range(1, n-1): #Coluna
                if random.randrange(3) == 0:
                    lab[i][j] = Marca.Parede #1/3
                else:
                    lab[i][j] = Marca.Livre #2/3

        lab [1][1] = Marca.Livre #Início
        lab [n-2][n-1] = Marca.Livre #Saída
        return lab

    def exibir(lab, rato = None):
        simbolo = {
            Marca.Livre: " ",
            Marca.Parede: "█",
            Marca.Visitado: ".",
            Marca.Beco: "░"
        }

        n = len(lab)
        os.system('cls' if os.name == 'nt' else 'clear')
        for i in range(n): #Linha
            for j in range(n): #Coluna
                if rato == (i,j):
                    print("☺", end="")
                else:
                    print(simbolo[lab[i][j]], end="")
            print()
        sleep(0.3)
        
    def buscar_saida(lab, pilha):
        n = len(lab)

        i = 1
        j = 1

        while True:

            if (i,j) == (n - 2, n -1): #Verifica se encontrou a saída
                Labirinto.exibir(lab, (i,j))
                return True

            lab[i][j] = Marca.Visitado

            if lab[i][j+1] == Marca.Livre: # Direita
                pilha.push(i * 100 + j) #Guarda a posição atual na pilha
                j += 1 #Move o rato
            elif lab[i+1][j] == Marca.Livre: # Baixo
                pilha.push(i * 100 + j)
                i += 1
            elif lab[i][j-1] == Marca.Livre: # Esquerda
                pilha.push(i * 100 + j)
                j -= 1
            elif lab[i-1][j] == Marca.Livre: # Cima
                pilha.push(i * 100 + j)
                i -= 1
            else:
                lab[i][j] = Marca.Beco

                if pilha.vazia():
                    Labirinto.exibir(lab)
                    return False
                
                posicao = pilha.pop() #Recupera uma posição anterior

                #Recupera as coordenadas
                i = posicao // 100 #Divisão inteira
                j = posicao % 100 #Resto

            Labirinto.exibir(lab, (i,j))
            print()

if __name__ == "__main__":

    tamanho = 15

    lab = Labirinto.criar(tamanho)

    pilha = Pilha()

    print("LABIRINTO INICIAL:")
    Labirinto.exibir(lab)
    print()

    Labirinto.buscar_saida(lab, pilha)
