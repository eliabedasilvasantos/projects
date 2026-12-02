# Estudo de resposta a incidente

Caso de investigação de falhas SSH com evidências e linha do tempo.

## Execução

Na pasta do projeto, com Python 3.11 ou superior

```bash
python3 app.py
```

## Demonstração

Leia [o relatório do caso](case.md). Execute o script para ordenar os registros de evidência. Compare os dois alertas com as linhas originais de auth.log e explique por que pertencem à mesma investigação.

## Testes

```bash
python3 -m unittest -v
```

## Escopo e limitações

O caso é sintético. O conjunto de registros cobre uma janela curta e a avaliação de impacto é preliminar.
