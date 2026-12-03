import random
from fila import Fila
from lista_ligada import ListaLigada

FIM = 14400 #4h em seg

def cliente_chegou():
    """
    Verifica se um cliente chegou á agência.
    Probabilidade de chegada: 1/30.
    """
    return random.randrange(30) == 0

def transacao():
    """
    Sorteia a transação realizada pelo cliente.

    0 = Saque: 60 segundos
    1 = Depósito: 90 segundos
    2 = Pagamento: 120 segundos
    """
    sorteio = random.randrange(3)

    if sorteio == 0:
        return 60
    elif sorteio == 1:
        return 90
    else:
        return 120

def simular_banco():
    """
    Simula o funcionamento de uma agência bancária durante 4 horas.
    """
    fila = Fila() #Armazena o horário de chegada
    guiches = ListaLigada()

    cronometro = 0
    total_clientes = 0
    tempo_espera = 0

    for i in range(3): #Inicializando os guiches
        guiches.adicionar(0) #O zero significa q está livre o guiche

    while cronometro < FIM or not fila.vazia():

        if cliente_chegou() and cronometro < FIM:
            fila.enqueue(cronometro) #add o horário de chegada do cliente no final da fila
        
        for i in range(3):
            tempo_guiche = guiches.obter(i)

            if tempo_guiche == 0 and not fila.vazia():
                chegada = fila.dequeue() #Retira o primeiro cliente da fila e guarda seu horário de chegada 
                tempo_espera += (cronometro - chegada) / 60 #Calcula o tempo de espera em min

                guiches.remover(i)
                guiches.inserir(i, transacao())

                total_clientes += 1

        for i in range(3):
            tempo_restante = guiches.obter(i)

            if tempo_restante > 0: #Verifica se o guiche está ocupado
                tempo_restante -= 1
                
                guiches.remover(i)
                guiches.inserir(i, tempo_restante)

        cronometro += 1

    #Exibição
    print("\n===== RESULTADO DA SIMULAÇÃO =====")
    print(f"Total de clientes atendidos: {total_clientes}")

    if total_clientes > 0:
        print(f"Tempo médio de espera: {tempo_espera / total_clientes:.2f} minutos")
    else:
        print("Tempo médio de espera: nenhum cliente atendido")

    print(f"Tempo extra de expediente: {(cronometro - FIM) / 60:.2f} minutos")

if __name__ == "__main__":
    simular_banco()