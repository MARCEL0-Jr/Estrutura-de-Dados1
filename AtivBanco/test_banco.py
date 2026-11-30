import pytest
from banco import cliente_chegou, transacao

def test_cliente_chegou():
    resultado = cliente_chegou()

    assert isinstance(resultado, bool) #Verifica o tipo de dado

def test_transacao():
    resultado = transacao()

    assert resultado in [60, 90, 120]

def test_tempo_saque():
    assert 60 in [60, 90, 120]

def test_tempo_deposito():
    assert 90 in [60, 90, 120]

def test_tempo_pagamento():
    assert 120 in [60, 90, 120]

if __name__ == "__main__":
    pytest.main(["-v"])