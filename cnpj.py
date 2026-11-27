"""Validação de CNPJ, incluindo o formato alfanumérico da Receita Federal."""
import re

_SEPARADORES = re.compile(r"[.\-/\s]")
_FORMATO = re.compile(r"^[0-9A-Z]{12}[0-9]{2}$")
_PESOS_1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
_PESOS_2 = [6] + _PESOS_1


def _limpar(cnpj: str) -> str:
    return _SEPARADORES.sub("", cnpj or "").upper()


def _valor(caractere: str) -> int:
    # Regra da Receita: valor ASCII menos 48 (0-9 -> 0-9, A-Z -> 17-42).
    return ord(caractere) - 48


def _digito(base: str, pesos: list) -> int:
    soma = sum(_valor(c) * p for c, p in zip(base, pesos))
    resto = soma % 11
    return 0 if resto < 2 else 11 - resto


def validar_cnpj(cnpj: str) -> bool:
    """Retorna True se o CNPJ for válido. Aceita com ou sem máscara,
    numérico (00.000.000/0000-00) ou alfanumérico (12.ABC.345/01DE-35)."""
    if not isinstance(cnpj, str):
        return False
    valor = _limpar(cnpj)
    if not _FORMATO.match(valor) or valor == valor[0] * 14:
        return False
    d1 = _digito(valor[:12], _PESOS_1)
    d2 = _digito(valor[:12] + str(d1), _PESOS_2)
    return valor[12:] == f"{d1}{d2}"


def formatar_cnpj(cnpj: str) -> str:
    """Formata um CNPJ válido como 00.000.000/0000-00. Lança ValueError se inválido."""
    if not validar_cnpj(cnpj):
        raise ValueError("CNPJ inválido")
    v = _limpar(cnpj)
    return f"{v[:2]}.{v[2:5]}.{v[5:8]}/{v[8:12]}-{v[12:]}"
