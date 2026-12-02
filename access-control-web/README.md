# API web com controle de acesso

API HTTP local com papéis de leitura e administração e trilha de auditoria.

## Execução
Na pasta do projeto, com Python 3.11 ou superior:
```bash
python3 app.py
```

## Demonstração
Abra http://127.0.0.1:8001/records. Use o usuário `reader` e a credencial temporária exibida no terminal. Em `/audit`, o mesmo usuário recebe 403. Use `curl -u admin http://127.0.0.1:8001/audit` e informe a senha temporária.

## Testes
```bash
python3 -m unittest -v
```

## Escopo e limitações
Credenciais regeneradas a cada execução; localhost apenas. HTTP Basic é usado para demonstrar autenticação/autorização. Produção exigiria HTTPS, gestão de identidade e armazenamento de auditoria adequado.
