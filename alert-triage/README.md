# Painel de triagem de alertas

Painel local em Python, JavaScript e SQLite para registrar investigações.

## Execução
```bash
python3 app.py
```
Abra http://127.0.0.1:8000. Filtre por `maria`, selecione **Em investigação**, escreva uma observação e salve. Para importar outra saída: `python3 app.py --alerts caminho.json`.

## Testes
```bash
python3 -m unittest -v
```

## Escopo e limitações
Use localhost e dados sintéticos. A demonstração não tem contas e usa comparação textual de datas UTC normalizadas. Alertas idênticos são importados uma única vez.
