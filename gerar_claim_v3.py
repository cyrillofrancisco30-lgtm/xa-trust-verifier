import json, hashlib, base64
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives import serialization

# --- 1. Nova chave V3 (não reutiliza a V2) ---
priv = Ed25519PrivateKey.generate()
pub = priv.public_key()
pub_pem = pub.public_bytes(
    serialization.Encoding.PEM,
    serialization.PublicFormat.SubjectPublicKeyInfo
).decode()

# --- 2. Claim COMPLETO - value DENTRO, nenhum campo fora ---
claim = {
    "autor": "Cyrillo Francisco",
    "data": "2026-11-21",
    "intent": "declaracao_de_autoria",
    "mensagem": "Eu sou o autor",
    "policy": "XA-TRUST",
    "projeto": "XA-TRUST",
    "value": 1,
}

# --- 3. Canonicalização determinística (JCS-like / RFC 8785) ---
# sort_keys + separators compactos + ensure_ascii=False
canonical = json.dumps(claim, sort_keys=True, separators=(',', ':'), ensure_ascii=False)
canonical_bytes = canonical.encode('utf-8')
canonical_sha256 = hashlib.sha256(canonical_bytes).hexdigest()

# --- 4. Assina OS MESMOS bytes canônicos ---
sig = priv.sign(canonical_bytes)
sig_b64 = base64.b64encode(sig).decode()

out = {
    "version": "XA-TRUST-V3",
    "claim": claim,
    "canonical": canonical,
    "canonical_sha256": canonical_sha256,
    "signature_b64": sig_b64,
    "public_key_pem": pub_pem,
    "proof_type": "Ed25519",
}

with open("claim_v3.json", "w") as f:
    json.dump(out, f, indent=2, ensure_ascii=False)

# Salva chave privada SÓ local, não vai no claim
with open("priv_v3.pem", "wb") as f:
    f.write(priv.private_bytes(
        serialization.Encoding.PEM,
        serialization.PrivateFormat.PKCS8,
        serialization.NoEncryption()
    ))

print("OK - claim_v3.json gerado")
print("canonical:", canonical)
print("sha256:", canonical_sha256)
