# Verificacao Independente - relatorio-20261205.json

Qualquer pessoa pode verificar sem confiar neste repo.

## 1. Hash do arquivo
```bash
sha256sum cartorio_dados/relatorios/relatorio-20261205.json




## 2. Assinatura do cartorio
```bash
python3 assinatura.py verificar cartorio_dados/relatorios/relatorio-20261205.json


Esperado: `ASSINATURA VALIDA!`

## 3. OpenTimestamps


```bash
ots info cartorio_dados/relatorios/relatorio-20261205.json.ots

Esperado:
- `BitcoinBlockHeaderAttestation(978947)`

- `Transaction id 86cd16c8ef5d956cb4dc579574a108402a23e60b76537e13dcec57c6d53c1c1e`

## 4. Confirma na blockchain
```bash
curl -s https://mempool.space/api/tx/86cd16c8ef5d956cb4dc579574a108402a23e60b76537e13dcec57c6d53c1c1e/status


Aí volta pro `$`.


"confirmed":true "block_height" 978974

Link: https://mempool.space/tx/86cd16c8ef5d956cb4dc579574a108402a23e60b76537e13dcec57c6d53c1c1e

Nota: `ots verify` no celular falha por falta de no Bitcoin local (Connection refused). Por isso a verificacao usa `ots info` + mempool.space, que e independente.
