# Detector de falhas SSH

Análise de logs Linux em Python.

## Execução

Na pasta do projeto, com Python 3.11 ou superior

```bash
python3 app.py sample.log
```

## Demonstração

O exemplo gera dois alertas sobre as mesmas três falhas, um por IP e outro por conta, com referências às linhas 2, 3 e 4. Use `--threshold` e `--seconds` para ajustar a regra. Para integrar com o painel, salve a saída em JSON e aponte o painel para esse arquivo com `--alerts`.

## Testes

```bash
python3 -m unittest -v
```

## Escopo e limitações

O formato suportado é syslog com timestamp ISO 8601 e fuso. Um alerta é emitido ao atingir o limiar na janela móvel. Erros de senha legítimos também podem disparar a regra.
