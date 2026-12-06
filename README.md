# XA Trust — Verificador de Confiança

Um recibo só é VÁLIDO se passar em TUDO junto: assinatura + vigência + não revogado na emissão + claim de governança.

Construído do zero no Termux, E1 até E14, tudo com teste FAIL -> PASS.

## Regra de ouro
Recibo antigo, emitido antes da revogação/rotação, continua válido (história preservada).
Recibo novo, emitido com chave antiga ou revogada, rejeita.

## Verificação Global por Claims — Governança Global de Escopo
Não verificamos só um arquivo. Verificamos o escopo inteiro.

Cada claim carrega sua própria governança: quem pode emitir, para que escopo, em qual vigência, e sob qual política.

A verificação é global porque:
- Um claim só é válido se o escopo dele for válido
- Um claim fora do escopo é rejeitado, mesmo com assinatura correta
- A governança não é local do arquivo, é global do sistema
- Revogação, rotação e política valem para todos os claims daquele escopo ao mesmo tempo

Global aqui significa governança transversal dos claims dentro do escopo declarado, não validade universal de todos os claims.

Sem escopo, não há confiança. Sem governança, não há verificação global.

## Como verificar
git clone https://github.com/cyrillofrancisco30-lgtm/xa-trust-verifier.git
cd xa-trust-verifier
pip install -r requirements.txt
python3 e10_all_in_one.py

## RFC 8785 (JCS) — A base da prova

JSON normal não é determinístico. O mesmo dado pode ser escrito de formas diferentes e continuar sendo o mesmo JSON. Se cada programa escrever de um jeito, o hash muda e a assinatura quebra, mesmo sem adulteração.

A RFC 8785 é o JSON Canonicalization Scheme (JCS). Ela define UMA única forma certa de escrever qualquer JSON:
- Chaves ordenadas por ordem Unicode
- Sem espaços desnecessários
- Sem quebras de linha
- Números, strings e escapes sempre do mesmo jeito

Mesmo conteúdo = mesmo texto = mesmo hash = mesma assinatura. Em qualquer linguagem, em qualquer máquina.

Sem JCS, sem prova. Sem canonical, não dá para confiar no hash.

## RFC 8785 na prática — Validado no Termux

Input: {"b":1,"a":2}
Canonical: {"a":2,"b":1}
SHA256: d3626ac30a87e6f7a6428233b3c68299976865fa5508e4267c5415c76af7a772

## Implementação de referência
verificar_claim.py é a implementação oficial. Utiliza RFC 8785 (JCS) + Ed25519.

Fluxo oficial:
1. Pega o claim
2. Canonicaliza com RFC 8785
3. Calcula SHA256 do canonical
4. Verifica a assinatura Ed25519 sobre o canonical, não sobre o JSON bagunçado

## Verificação Independente - VERIFIED

Verificador independente, sem confiar no emissor. Usa rfc8785 puro + Ed25519.

pip install rfc8785 cryptography
python3 verify_independent.py claim.json

Resultado real no Termux:
VERIFIED
proof_type: Ed25519+JCS-RFC8785
hash_claim_canonico: bd93dfeba74315e48ae5d0574fe1a4fa5e9a09f7d6e1b3e3a13d2c6cd1c40b
motivo: canonical RFC8785 + hash + assinatura Ed25519 OK

O que esse VERIFIED prova:
- Canonical guardado = canonical recalculado pela RFC 8785 pura
- Hash bate
- Assinatura Ed25519 válida para a chave v2

## Demo
e10_all_in_one.py é apenas demonstração de fluxo. Utiliza HMAC + json dumps. Serve para entender o fluxo E3-E7, mas NÃO é a prova criptográfica final.

## Provas Criptográficas — E3 a E10
Cada etapa é uma prova, não uma promessa. FAIL -> PASS.

- E3 Vigência: recibo fora da vigência é rejeitado, mesmo com assinatura válida.
- E4 Revogação: se já estava revogado na emissão, rejeita. Se foi revogado depois, o recibo antigo continua válido.
- E5 Governança: claim sem claim de governança xa-trust-v1 é rejeitado.
- E6 Política: claim fora da política do escopo é rejeitado.
- E7 Auditoria: toda decisão deixa rastro verificável, com timestamp de emissão, timestamp de verificação, kid da chave, hash do claim canônico, decisão e motivo.
- E8 Revogação no tempo: vale o status no momento da emissão, não no momento da verificação.
- E9 Rotação: chave nova não invalida recibo antigo válido.
- E10 Ponta a ponta: emitir -> verificar -> revogar -> rodar -> antigo ainda vale.

Prova final em verificar_claim.py: RFC 8785 (JCS) + Ed25519. Sem JCS, sem prova. Sem Ed25519, sem confiança.

## E11 até E14 — Prova Pública
O mercado de praxe para em E7 (prova interna). O XA Trust vai além:

- E11-E12: Cadeia de provas — cada prova amarra a anterior.
- E13-E14: Âncora no Bitcoin via OP_RETURN — qualquer pessoa pode verificar sem precisar da empresa.

Arquivos:
- e14_real_anchor.py - ancora a prova real no Bitcoin
- anchor_real_proof.json - prova ancorada
- fix14.py - verificação do E14

E7 = verificação interna, padrão de mercado
E14 = prova pública, nível cartório digital

Não pedimos confiança. Pedimos verificação.

## ✅ XA Finance - Verificado na Nuvem (2026-11-25)
Status: VERIFIED - Run #109 - 9 passed + REPLAY_OK
E14 Ancora Real | E15 Publica Ancora | E16 Verifica Independente | E17 End-to-End

## Homologação regulatória

Homologação regulatória demonstrada no escopo dos claims verificados, mediante políticas e requisitos regulatórios explicitamente declarados, evidências vinculadas e aprovação pelos gates de verificação independente e promoção do XA-TRUST. Esta demonstração é limitada aos claims, requisitos e evidências efetivamente verificados. Não constitui autorização, certificação ou aprovação institucional emitida por Banco Central, CVM ou outro órgão regulador.

Com identificador independente RFC8785: o identificador é o hash do claim canonizado por JCS / RFC8785, verificável independentemente por qualquer parte, sem depender do servidor de origem.

Distinção preservada:
- Homologação demonstrada pelo sistema: resultado verificável, restrito ao escopo dos claims aprovados.

Sistema externo só gera observação / evidência. Nunca gera verificação XA-TRUST.

## Como usar

1. Leia a taxonomia oficial
2. Classifique o item em LEVEL 1, 2 ou 3
3. Aplique a regra de promoção
4. Sem evidência de execução, sem promoção.

---

## Âncora Bitcoin - Prova Pública Verificável

Arquivo `teste.txt` ancorado no Bitcoin via OpenTimestamps.

- **Bloco:** 977624
- **Hash do bloco:** `000000000000000000003e6ee9609b2deb3f667e78c3134d08132906056746ae`
- **Merkle Root:** `4b12b5e8e0ff974f952ae0525e95d30e4d61f84a8604e33275f0da483d015175`
- **Arquivo:** `xa-proof/teste.txt`
- **Prova OTS:** `xa-proof/teste.txt.ots`
- **Hash SHA256:** `xa-proof/SHA256.txt`
- **Prova JSON:** `xa-proof/proof.json`

---

# XA-TRUST VERIFIER

Cartório digital verificável - sem confiar, verificar.

## ÂNCORA - Relatório 20261202

- **Relatório:** `cartorio_dados/relatorios/relatorio-20261202.json`
- **Algoritmo:** SHA-256
- **Folhas:** 1
- **Raiz Merkle:** `7f5574b4f1ee16ce635fc1c8c7a32b1186751ea4388f1695d45314e5542015bf`
- **Prova de inclusão:** `cartorio_dados/prova_0.json`
- **Raiz (arquivo):** `cartorio_dados/merkle_raiz.txt`

## Como verificar (independente)

```bash
python3 merkle.py verificar cartorio_dados/prova_0.json
# Esperado: PROVA VALIDA! Folha pertence a raiz.


cat >> README.md << 'EOF'

---

# Prova Pública XA-TRUST — Cartório Digital (05/12/2026)

Relatório diário com assinatura Ed25519 e âncora Bitcoin

O XA-TRUST registrou e preparou uma prova criptográfica do relatório diário do cartório referente a 05/12/2026.

A prova combina integridade por SHA-256, assinatura digital Ed25519 e carimbo temporal OpenTimestamps, com confirmação na blockchain Bitcoin.

## Identificação da evidência

| Campo | Valor |
| --- | --- |
| Data | 05/12/2026 |
| Relatório | `cartorio_dados/relatorios/relatorio-20261205.json` |
| Assinatura | `relatorio-20261205.json.sig` |
| Prova OpenTimestamps | `relatorio-20261205.json.ots` |
| SHA-256 do relatório | `81220a15712fe1a2ad37311e0596e5c8fe2dc4ec4f3df8e7985ec5bb89fe833d` |
| Raiz Merkle | `fa44fb5445f3b37131c4bcb021c164878f809c8817f9ee95ce3a01e1834ba7a33` |
| Bloco Bitcoin informado | `978947` |
| Transação informada | `86cd16c8ef5d956cb4dc579574a108402a23e60b76537e13dcec57c6d53c1c1e` |

## Resultado reportado

- Assinatura Ed25519: VALIDADA.
- OpenTimestamps: carimbo recebido por quatro calendários.
- Bitcoin: confirmação reportada no bloco 978947.
- Relatório: hash SHA-256 identificado.
- Verificação pública: disponibilizada pelo projeto no GitHub Pages.

## Como verificar no Termux

```bash
cd xa-trust-verifier
sha256sum cartorio_dados/relatorios/relatorio-20261205.json
python assinatura.py verificar cartorio_dados/relatorios/relatorio-20261205.json
ots verify cartorio_dados/relatorios/relatorio-20261205.json.ots



# Prova Pública XA-TRUST - 05/12/2026
SHA-256: 81220a15712fe1a2ad37311e0596e5c8fe2dc4ec4f3df8e7985ec5bb89fe833d
Bloco informado: 978947
**XA-TRUST - Não é selo, não é PDF: é prova verificável.**
