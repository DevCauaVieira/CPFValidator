"""Validação de CPF e CNPJ (numérico e alfanumérico)."""
from .cpf import validar_cpf, formatar_cpf
from .cnpj import validar_cnpj, formatar_cnpj

__all__ = ["validar_cpf", "formatar_cpf", "validar_cnpj", "formatar_cnpj"]
__version__ = "0.1.0"
