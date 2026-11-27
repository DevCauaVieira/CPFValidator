# validador-br

Validação de **CPF** e **CNPJ** em Python, sem dependências — incluindo o **novo CNPJ alfanumérico** da Receita Federal (ex.: `12.ABC.345/01DE-35`).

## Recursos
- Valida dígitos verificadores de CPF e CNPJ.
- Aceita valores com ou sem máscara (`529.982.247-25` ou `52998224725`).
- Rejeita sequências repetidas (`111.111.111-11`, `00.000.000/0000-00`).
- Suporta CNPJ alfanumérico (letras nas 12 primeiras posições, cálculo pela regra oficial ASCII − 48).
- Formata documentos válidos.
- Zero dependências em produção; Python 3.9+.

## Instalação
```bash
git clone https://github.com/DevCauaVieira/validador-cpf-cnpj.git
cd validador-cpf-cnpj
pip install .
```

## Como usar
```python
from validador_br import validar_cpf, validar_cnpj, formatar_cpf, formatar_cnpj

validar_cpf("529.982.247-25")      # True
validar_cpf("111.111.111-11")      # False
validar_cnpj("11.222.333/0001-81") # True
validar_cnpj("12.ABC.345/01DE-35") # True (alfanumérico)

formatar_cpf("52998224725")        # '529.982.247-25'
formatar_cnpj("12abc34501de35")    # '12.ABC.345/01DE-35'
```
`formatar_*` lança `ValueError` se o documento for inválido.

## Rodando os testes
```bash
pip install -r requirements.txt
pytest -v
```

## Licença
MIT — veja [LICENSE](LICENSE).
