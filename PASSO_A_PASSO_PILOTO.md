# PASSO A PASSO - PILOTO CARTÓRIO DIGITAL - XA TRUST

## PASSO 1 - Criar o documento
- Criar o termo em Markdown
- Ex: TERMO_CARTORIO_DIGITAL_PILOTO.md - E19
- Ex: ancoragem.txt - E20

## PASSO 2 - Gerar o Hash SHA-256
No Termux:
sha256sum TERMO_CARTORIO_DIGITAL_PILOTO.md ancoragem.txt
Isso prova que o arquivo não mudou. Se mudar 1 letra, o hash muda todo.

## PASSO 3 - Criar o selo OTS
ots stamp TERMO_CARTORIO_DIGITAL_PILOTO.md
ots stamp ancoragem.txt
Isso cria os arquivos .ots e manda o hash pros calendários OpenTimestamps.

## PASSO 4 - Esperar confirmar no Bitcoin
- Esperar as confirmações na rede Bitcoin
- Neste piloto: aguardadas 6 confirmações

## PASSO 5 - Completar o selo
ots upgrade TERMO_CARTORIO_DIGITAL_PILOTO.md.ots
ots upgrade ancoragem.txt.ots
Tem que aparecer: Success! Timestamp complete

Resultados:
- E19: adbbce5b1472406973fb91b3b5398d15892983745f2352e0fd18e21e532484d3
- E20: b6938c0e52a651da8ccbaf4142a90748dcf0d49668eab3f85bf72746793fc836

## PASSO 6 - Verificar (qualquer terceiro pode fazer)
ots verify TERMO_CARTORIO_DIGITAL_PILOTO.md.ots
Se der erro de nó Bitcoin no Termux, é normal. A prova já é o Success do upgrade + o arquivo .ots completo.

## PASSO 7 - Subir pro GitHub
git add .
git commit -m "E20: OTS completo no Bitcoin"
git push

## PASSO 8 - Relatório final
Criar RELATORIO_FINAL_E19_E20.md com:
- Documento original
- Arquivo .ots
- Hash SHA-256
- Relatório de verificação
- Histórico de commits
- Limitações: é prova complementar, não substitui o livro do cartório, só o hash vai pra chain, sem dado pessoal, LGPD ok.

## PRONTO - Piloto fechado