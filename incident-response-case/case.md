# Falhas sucessivas de autenticação SSH

Caso 001, ambiente simulado, 1 de janeiro de 2026 (UTC).

| Hora | Observação | Evidência |
|---|---|---|
| 12:00 | Ana entrou com chave a partir de 192.0.2.2 | auth.log, linha 1 |
| 12:01 a 12:03 | Três falhas para maria a partir de 192.0.2.8 | auth.log, linhas 2 a 4 |
| 12:03 | O detector gerou dois alertas sobre as mesmas falhas, um por IP e outro por conta | alerts.json |
| 12:04 | O analista abriu o caso e agrupou os dois alertas | evidence.csv |

## Avaliação

Os registros sustentam a ocorrência de tentativas malsucedidas. As hipóteses incluem um erro legítimo de senha, um cliente configurado com credencial antiga ou tentativas indevidas. O login de Ana tem conta, IP e método diferentes. O trecho disponível não confirma acesso indevido nem permite estimar o impacto fora do host.

## Contenção e recuperação propostas

1. Preservar logs e consultar o período anterior e posterior em busca de um login aceito para maria ou sessões correlatas.
2. Confirmar com a equipe responsável se o IP pertence a um acesso esperado e verificar outros hosts com logs centralizados.
3. Se houver indício adicional de acesso indevido, acionar o responsável pelo incidente e avaliar bloqueio temporário ou revogação de credenciais conforme a política.
4. Após eventual correção, confirmar acesso legítimo, revisar sessões e monitorar a recorrência do padrão.
5. Encerrar com classificação, evidência e lacunas registradas.

O exercício termina na triagem. Nenhuma ação operacional foi executada.
