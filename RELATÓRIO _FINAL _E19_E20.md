# RELATÓRIO DE VERIFICAÇÃO - PILOTO CARTÓRIO DIGITAL - XA TRUST

## 1. Documento original
- TERMO_CARTORIO_DIGITAL_PILOTO.md - E19
- ancoragem.txt - E20

## 2. Arquivo .ots
- TERMO_CARTORIO_DIGITAL_PILOTO.md.ots - Completo
- ancoragem.txt.ots - Completo
- Verificação: ots upgrade retornou Success! Timestamp complete nos 2, em 07/12/2026

## 3. Hash SHA-256
- E19: adbbce5b1472406973fb91b3b5398d15892983745f2352e0fd18e21e532484d3
- E20: b6938c0e52a651da8ccbaf4142a90748dcf0d49668eab3f85bf72746793fc836

## 4. Relatório de verificação
- Calendários OTS confirmaram a transação no Bitcoin
- Aguardadas 6 confirmações
- Status final: Timestamp completo nos 2 arquivos

## 5. Histórico de commits do GitHub
- 0430d75 - E20: OTS completo no Bitcoin
- 44aff8e - Adiciona prova OTS E19
- ad3510d - Ancoragem OTS - E19
- Repositório: github.com/cyrillofrancisco30-lgtm/xa-trust-verifier

## PASSO 6 - Verificar (qualquer terceiro pode fazer)
ots verify TERMO_CARTORIO_DIGITAL_PILOTO.md.ots

ATENÇÃO - ERRO NORMAL NO TERMUX:
Se aparecer:
Could not connect to local Bitcoin node: [Errno 111] Connection refused

NÃO É ERRO DO SELO. É só porque o celular não tem um nó Bitcoin local rodando.

A prova real já foi o Success! Timestamp complete no ots upgrade.

Para verificar sem nó local:
Subir o arquivo .md + .ots em opentimestamps.org > Verify