import json, base64
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
from cryptography.hazmat.primitives import serialization

BASE = Path("cartorio_dados")
KEY_PRIV = BASE/"chave_privada.pem"
KEY_PUB = BASE/"chave_publica.pem"

def gerar_chave():
    if KEY_PRIV.exists():
        print("Chave ja existe!"); return
    priv = Ed25519PrivateKey.generate()
    KEY_PRIV.write_bytes(priv.private_bytes(serialization.Encoding.PEM, serialization.PrivateFormat.PKCS8, serialization.NoEncryption()))
    KEY_PUB.write_bytes(priv.public_key().public_bytes(serialization.Encoding.PEM, serialization.PublicFormat.SubjectPublicKeyInfo))
    print("CHAVE Ed25519 CRIADA!\nNUNCA mande a chave_privada.pem pra ninguem!")

def carregar_priv():
    return serialization.load_pem_private_key(KEY_PRIV.read_bytes(), None)

def carregar_pub():
    return serialization.load_pem_public_key(KEY_PUB.read_bytes())

def assinar_arquivo(arquivo):
    dados = Path(arquivo).read_bytes()
    sig = carregar_priv().sign(dados)
    sig_file = str(arquivo) + ".sig"
    Path(sig_file).write_bytes(sig)
    print(f"ASSINADO! {arquivo}\nAssinatura: {sig_file}\nBase64: {base64.b64encode(sig).decode()[:60]}...")

def verificar_arquivo(arquivo):
    dados = Path(arquivo).read_bytes()
    sig = Path(str(arquivo) + ".sig").read_bytes()
    try:
        carregar_pub().verify(sig, dados)
        print(f"ASSINATURA VALIDA! {arquivo} - foi assinado pelo cartorio e ninguem mexeu.")
    except Exception:
        print(f"ASSINATURA INVALIDA! {arquivo} foi alterado OU nao e do cartorio.")

if __name__ == "__main__":
    import sys
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "gerar": gerar_chave()
    elif cmd == "assinar": assinar_arquivo(sys.argv[2])
    elif cmd == "verificar": verificar_arquivo(sys.argv[2])
    else: print("Use: gerar | assinar <arquivo> | verificar <arquivo>")
