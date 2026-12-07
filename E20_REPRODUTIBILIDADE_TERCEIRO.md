# E20 - Reprodutibilidade por Terceiro

## Objetivo
Provar que o XA-TRUST funciona em outro dispositivo, por outra pessoa, sem depender do celular ou infraestrutura do autor.

## Procedimento
1. Clone limpo: git clone https://github.com/xa-trust/xa-trust-verifier.git
2. Entrar na pasta: cd xa-trust-verifier
3. Verificar hash: python3 verify.py
4. Verificar assinatura Ed25519
5. Verificar ancoragem: ots verify ancoragem.txt.ots

## Critério de Sucesso
- Resultado: PASS em todas as verificações
- Sem intervenção do autor
- Em dispositivo diferente

## Status
PENDENTE - Aguardando teste por terceiro

## Relação com E19
E19 provou ancoragem temporal no Bitcoin.
E20 prova reprodutibilidade independente.
