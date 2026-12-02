# Monitor de integridade de arquivos

Monitoramento de arquivos por baseline SHA-256.

## Execução

Na pasta do projeto, com Python 3.11 ou superior

```bash
python3 app.py init sample baseline.json
python3 app.py check sample baseline.json
```

## Demonstração

Adicione um arquivo em sample e execute `check` novamente. A saída JSON lista arquivos adicionados, removidos e modificados. O comando retorna 0 quando não há alteração e 1 quando há divergências.

## Testes

```bash
python3 -m unittest -v
```

## Escopo e limitações

A verificação cobre conteúdo e caminhos, ignora links simbólicos e não monitora mudanças continuamente. Proteja o baseline e refaça a leitura se o diretório mudar durante a execução.
