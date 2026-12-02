# Auditor de configuração SSH

Auditoria local de diretivas SSH e permissões com recomendações.

## Execução

Na pasta do projeto, com Python 3.11 ou superior

```bash
python3 app.py sshd_config.example
```

## Demonstração

O exemplo retorna achados para `PermitRootLogin yes` e `PasswordAuthentication yes`. O relatório aponta a linha e sugere validar a política e o acesso antes de alterar a configuração.

## Testes

```bash
python3 -m unittest -v
```

## Escopo e limitações

O analisador lê o arquivo fornecido, sinaliza includes e se limita ao bloco global anterior ao primeiro Match. A configuração efetiva depende do ambiente e das diretivas carregadas. A ferramenta é somente leitura.
