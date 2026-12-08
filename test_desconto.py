import pytest
from desconto import calcular_total


def test_abaixo_de_100_sem_desconto():
    assert calcular_total(50) == 50


def test_exatamente_100_tem_10_por_cento():
    assert calcular_total(100) == pytest.approx(90)


def test_entre_100_e_500_tem_10_por_cento():
    assert calcular_total(300) == pytest.approx(270)


def test_exatamente_500_tem_20_por_cento():
    assert calcular_total(500) == pytest.approx(400)


def test_acima_de_500_tem_20_por_cento():
    assert calcular_total(1000) == pytest.approx(800)


def test_valor_negativo_lanca_excecao():
    with pytest.raises(ValueError):
        calcular_total(-1)