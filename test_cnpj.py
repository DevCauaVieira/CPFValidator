import pytest
from validador_br import validar_cnpj, formatar_cnpj


@pytest.mark.parametrize("cnpj", [
    "11.222.333/0001-81", "11222333000181", "45.723.174/0001-10",
    "12.ABC.345/01DE-35", "12abc34501de35",
])
def test_cnpj_valido(cnpj):
    assert validar_cnpj(cnpj)


@pytest.mark.parametrize("cnpj", [
    "11.222.333/0001-80", "45723174000111", "123", "",
    "12.ABC.345/01DE-36", "12.ABC.345/01DE-3A", "12.AB@.345/01DE-35", None, 11222333000181,
])
def test_cnpj_invalido(cnpj):
    assert not validar_cnpj(cnpj)


@pytest.mark.parametrize("d", "0123456789")
def test_cnpj_sequencia_repetida(d):
    assert not validar_cnpj(d * 14)


def test_formatar_cnpj():
    assert formatar_cnpj("11222333000181") == "11.222.333/0001-81"
    assert formatar_cnpj("12abc34501de35") == "12.ABC.345/01DE-35"


def test_formatar_cnpj_invalido():
    with pytest.raises(ValueError):
        formatar_cnpj("00000000000000")
