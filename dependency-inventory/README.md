# Inventário de dependências

Inventário de pacotes Python fixados e triagem de avisos simulados.

## Execução

```bash
python3 app.py packages.txt advisories.json
```

## Testes

```bash
python3 -m unittest -v
```

## Escopo e limitações

A base de avisos é fictícia e serve apenas para demonstrar correspondência de nome e versão. Não consulta fontes externas nem confirma vulnerabilidades reais.
