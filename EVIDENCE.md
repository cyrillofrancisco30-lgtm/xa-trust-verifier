<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>XA Trust - Verificar Documento</title>
<style>
body { font-family: sans-serif; text-align: center; padding: 20px; }
#resultado { word-break: break-all; margin-top: 20px; font-size: 14px; }
.ok { color: green; font-weight: bold; }
.erro { color: red; font-weight: bold; }
button { padding: 12px 20px; margin-top: 10px; font-size: 16px; }
</style>
</head>
<body>
<h1>XA Trust - Verificar Documento</h1>
<p>Escolha o documento oficial para verificar a autenticidade.</p>
<input type="file" id="arquivo">
<br>
<button onclick="verificar()">VERIFICAR DOCUMENTO</button>
<div id="resultado"></div>

<script>
async function verificar() {
  const file = document.getElementById('arquivo').files[0];
  const div = document.getElementById('resultado');
  if (!file) { div.innerHTML = "Escolha um arquivo primeiro."; return; }
  div.innerHTML = "Calculando hash...";
  const buf = await file.arrayBuffer();
  const hashBuf = await crypto.subtle.digest
('SHA-256', buf);
  const hash = [...new Uint8Array(hashBuf)].map(b => b.toString(16).padStart(2,'0')).join('');
  try {
    const resp = await fetch('publish_proof.json');
    const proof = await resp.json();
    const lista = proof.hashes || proof.documents || [];
    const achou = JSON.stringify(lista).includes(hash);
    if (achou) {
      div.innerHTML = "<div class='ok'>✅ DOCUMENTO AUTÊNTICO</div><br>Arquivo: " + file.name + "<br>Hash: " + hash;
    } else {
      div.innerHTML = "<div class='erro'>❌ DOCUMENTO NÃO ENCONTRADO / FALSIFICADO</div><br>Arquivo: " + file.name + "<br>Hash: " + hash;
    }
  } catch(e) {
    div.innerHTML = "Erro ao carregar publish_proof.json<br>Hash: " + hash;
  }
}
</script>
</body>
</html>