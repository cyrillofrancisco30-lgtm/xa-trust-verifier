# TERMO DE HOMOLOGACAO TECNICA

## XA-TRUST - Verificacao Independente de Provas Bitcoin

Identificacao: XA-TRUST-HOM-2026-12-06-001
Data: 06 de dezembro de 2026
Local: Florianopolis - SC - Brasil
Responsavel: Francisco Fernando Lopes Cyrillo

### 1. OBJETO

Este termo registra a verificacao tecnica independente de duas provas temporais produzidas pelo XA-TRUST, utilizando OpenTimestamps (OTS) e conferencia da respectiva ancoragem na blockchain Bitcoin.

### 2. METODO DE VERIFICACAO

1. Verificacao criptografica dos arquivos de prova OpenTimestamps.
2. Execucao do comando ots verify.
3. Consulta independente via mempool.space.
4. Comparacao dos resultados obtidos com os registros originais do XA-TRUST.

### 3. EVIDENCIAS VERIFICADAS

PROVA 01
- Arquivo original: certidao_teste.txt
- Arquivo OTS: certidao_teste.txt.ots
- Bloco Bitcoin: 979007
- Hash do bloco: 0000000000000000000016f4c821d36f0a216dfe957fa4c27c624956cd3de598b
- Merkle Root: c67e050963e351426ab5e7ebadde9890dded267f43d88e57fcd333857baed296
- Status: VERIFICADO

PROVA 02
- Arquivo original: relatorio-20261205.json
- Arquivo OTS: relatorio-20261205.json.ots
- Bloco Bitcoin: 978947
- Merkle Root: ee9ac673dea9b9101f7e066091a598e324eb35c9a79c6d2e5176d5ae41b9f78d
- Status: VERIFICADO

### 4. RESULTADO DA VERIFICACAO

As duas evidencias possuem resultados positivos e verificaveis individualmente.

STATUS: APROVADO - PARA PRODUCAO

### 5. ESCOPO E LIMITACOES

Esta homologacao tecnica refere-se exclusivamente as duas provas identificadas neste documento.

A ancoragem Bitcoin demonstra a existencia de um compromisso criptografico em determinado contexto temporal. Isoladamente, nao comprova a veracidade material do documento, sua autoria juridica ou a legitimidade de seu conteudo.

Este termo nao representa autorizacao do Banco Central, CVM, Poder Judiciario ou qualquer orgao regulador.

### 6. DECLARACAO DO RESPONSAVEL

Declaro que os procedimentos e resultados registrados neste termo correspondem as evidencias tecnicas preservadas e aos registros de verificacao reproduziveis.

Responsavel tecnico pelo projeto XA-TRUST:
Francisco Fernando Lopes Cyrillo

Data: 06/12/2026
Local: Florianopolis - SC - Brasil

### 7. PRESERVACAO CRIPTOGRAFICA

Apos o preenchimento e a conferencia final, este termo devera receber:
- Hash SHA-256 proprio.
- Carimbo temporal OpenTimestamps.
- Registro do resultado da verificacao.
- Preservacao do arquivo original e de seu respectivo .ots.

XA-TRUST - Infraestrutura de Governanca Verificavel por Claim.
Nao e selo. Nao e PDF. E prova executavel.
