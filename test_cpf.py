import pytest
from validador_br import validar_cpf, formatar_cpf


@pytest.mark.parametrize("cpf", ["529.982.247-25", "52998224725", "111.444.777-35", " 111.444.777-35 "])
def test_cpf_valido(cpf):
    assert validar_cpf(cpf)


@pytest.mark.parametrize("cpf", [
    "529.982.247-24", "11144477734", "123", "", "1234567890123",
    "abc.def.ghi-jk", "529.982.247-2A", None, 52998224725,
])
def test_cpf_invalido(cpf):
    assert not validar_cpf(cpf)


@pytest.mark.parametrize("d", "0123456789")
def test_cpf_sequencia_repetida(d):
    assert not validar_cpf(d * 11)


def test_formatar_cpf():
    assert formatar_cpf("52998224725") == "529.982.247-25"


def test_formatar_cpf_invalido():
    with pytest.raises(ValueError):
        formatar_cpf("11111111111")
