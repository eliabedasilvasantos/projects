# Analisador de registros DNS

Análise de variações de volume e falhas em registros sintéticos.

## Execução

Na pasta do projeto, com Python 3.11 ou superior

```bash
python3 app.py sample.csv
```

## Demonstração

O cliente de exemplo recebe um alerta às 12:01 UTC com duas razões, aumento de volume e proporção de falhas. O CSV aceita `timestamp,client,domain,rcode`.

## Testes

```bash
python3 -m unittest -v
```

## Escopo e limitações

Os limiares padrão são três consultas, 60% de falhas e volume pelo menos duas vezes superior ao minuto anterior. Janelas fixas são sensíveis a eventos na fronteira entre minutos. Uma alteração legítima de serviço pode elevar o volume ou a taxa de falhas.
