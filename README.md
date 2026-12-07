# XA-TRUST

## V2 — Registro histórico
- `value` fora do conteúdo assinado
- Falha: `value` alterado para 999999 -> VERIFIED
- Mantida intacta, não reescrita

## V3 — COMPLETE CLAIM BINDING
- Regra: Nenhum campo declarado como parte do claim pode ficar fora do conteúdo autenticado
- `value` dentro do `claim`, dentro do `canonical`, assinado com Ed25519
- Verificador reconstrói canonical a partir do objeto completo
- Allowlist estrita: rejeita campo extra ou faltando
- Critério: NO UNBOUND CLAIM FIELDS -> NO VERIFIED

### Arquivos
- `gerar_claim_v3.py` -> gera `claim_v3.json` + `priv_v3.pem`
- `verificar_claim_v3.py` -> VERIFIED / exit:0 ou FAIL / exit:1
- `test_v3.sh` -> bateria de 6 testes
- `claim_v3.json` -> claim V3

### Como rodar


### Testes V3
| Teste | Esperado |
|---|---|
| Original | VERIFIED / exit:0 |
| canonical adulterado | FAIL / exit:1 |
| value alterado | FAIL / exit:1 |
| Hash adulterado | FAIL / exit:1 |
| Assinatura adulterada | FAIL / exit:1 |
| Campo adicional | FAIL / exit:1 |
