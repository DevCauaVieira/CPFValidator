"""Validação de CPF."""
import re

_NAO_DIGITO = re.compile(r"\D")


def _limpar(cpf: str) -> str:
    return _NAO_DIGITO.sub("", cpf or "")


def _digito(base: str, peso_inicial: int) -> int:
    soma = sum(int(d) * p for d, p in zip(base, range(peso_inicial, 1, -1)))
    resto = soma % 11
    return 0 if resto < 2 else 11 - resto


def validar_cpf(cpf: str) -> bool:
    """Retorna True se o CPF for válido. Aceita com ou sem máscara."""
    if not isinstance(cpf, str):
        return False
    if re.search(r"[^\d.\-\s]", cpf):
        return False
    numeros = _limpar(cpf)
    if len(numeros) != 11 or numeros == numeros[0] * 11:
        return False
    d1 = _digito(numeros[:9], 10)
    d2 = _digito(numeros[:9] + str(d1), 11)
    return numeros[9:] == f"{d1}{d2}"


def formatar_cpf(cpf: str) -> str:
    """Formata um CPF válido como 000.000.000-00. Lança ValueError se inválido."""
    if not validar_cpf(cpf):
        raise ValueError("CPF inválido")
    n = _limpar(cpf)
    return f"{n[:3]}.{n[3:6]}.{n[6:9]}-{n[9:]}"
