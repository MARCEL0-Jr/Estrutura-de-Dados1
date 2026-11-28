from labirinto import Labirinto
from labirinto import Marca
from pilha import Pilha
import pytest

@pytest.fixture
def test_criar():
    labirinto = Labirinto.criar(15)

    assert len(labirinto) == 15

    for linha in labirinto:
        assert len(linha) == 15

def test_bordas_parede():
    n = 10
    labirinto = Labirinto.criar(n)

    for i in range(n):
        assert labirinto[0][i] == Marca.Parede
        assert labirinto[n-1][i] == Marca.Parede
        assert labirinto[i][0] == Marca.Parede

        # A saída é a única exceção na borda direita
        if i != n - 2:
            assert labirinto[i][n - 1] == Marca.Parede

    assert labirinto[n - 2][n - 1] == Marca.Livre

def test_posicao_inicial():
    labirinto = Labirinto.criar(10)

    assert labirinto[1][1] == Marca.Livre

def test_buscar_saida():
    # Labirinto com caminho garantido
    labirinto = [
        [Marca.Parede, Marca.Parede, Marca.Parede, Marca.Parede, Marca.Parede],
        [Marca.Parede, Marca.Livre, Marca.Livre, Marca.Livre, Marca.Parede],
        [Marca.Parede, Marca.Parede, Marca.Parede, Marca.Livre, Marca.Parede],
        [Marca.Parede, Marca.Parede, Marca.Parede, Marca.Livre, Marca.Livre],
        [Marca.Parede, Marca.Parede, Marca.Parede, Marca.Parede, Marca.Parede]
    ]

    pilha = Pilha()

    resultado = Labirinto.buscar_saida(labirinto, pilha)

    assert resultado is True

def test_labirinto_sem_saida():
    labirinto = [
        [Marca.Parede, Marca.Parede, Marca.Parede, Marca.Parede, Marca.Parede],
        [Marca.Parede, Marca.Livre, Marca.Parede, Marca.Parede, Marca.Parede],
        [Marca.Parede, Marca.Parede, Marca.Parede, Marca.Parede, Marca.Parede],
        [Marca.Parede, Marca.Parede, Marca.Parede, Marca.Livre, Marca.Livre],
        [Marca.Parede, Marca.Parede, Marca.Parede, Marca.Parede, Marca.Parede]
    ]

    pilha = Pilha()

    resultado = Labirinto.buscar_saida(labirinto, pilha)

    assert resultado is False

def test_pilha():
    pilha = Pilha()

    assert pilha.vazia() is True

    pilha.push(10)
    pilha.push(20)

    assert pilha.vazia() is False
    assert pilha.peek() == 20
    assert pilha.pop() == 20
    assert pilha.pop() == 10
    assert pilha.vazia() is True

if __name__ == "__main__":
    pytest.main(["-v"])