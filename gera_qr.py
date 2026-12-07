import json, segno
prova = json.load(open("publish_proof.json"))
texto = prova.get("merkle_root", prova.get("hash_relatorio", "XA-Trust"))
qr = segno.make(texto)
qr.save("recibo_qr.png", scale=8)
qr.save("recibo_qr.svg", scale=8)
print("QR criado!")
print("Conteudo:", texto[:60])
