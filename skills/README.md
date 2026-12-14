# Laboratório

Código **meu**, feito só para estudo, rodando localmente.

| Pasta | O que é |
|-------|---------|
| `vulneravel/app.py` | Login com SQL montado por concatenação (SQL Injection proposital) |
| `corrigido/app.py` | O mesmo login com consulta parametrizada |

Rodar: `python3 lab/vulneravel/app.py` (só precisa do Python 3, sem dependências).

Observação: mesmo corrigido, o login ainda guarda senha em texto puro. É uma falha deixada de propósito para o agente apontar numa segunda rodada de análise.
