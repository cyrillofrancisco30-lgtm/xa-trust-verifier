import hashlib, json, os, sys
from datetime import datetime, date
from pathlib import Path

BASE = Path("cartorio_dados")
BASE.mkdir(exist_ok=True)
(BASE/"recibos").mkdir(exist_ok=True)
(BASE/"relatorios").mkdir(exist_ok=True)
DB = BASE/"registros.json"
GENESIS = hashlib.sha256(b"XA-TRUST-CARTORIO-GENESIS").hexdigest()

def load():
    if not DB.exists(): return []
    return json.loads(DB.read_text())

def save(regs):
    DB.write_text(json.dumps(regs, indent=2, ensure_ascii=False))

def sha_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(8192), b""): h.update(b)
    return h.hexdigest()

def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=False)

def hash_canonico(obj):
    return hashlib.sha256(canonical(obj).encode()).hexdigest()

def next_proto(regs, hoje):
    nums = [int(r["protocolo"].split("-")[-1]) for r in regs if r["protocolo"].startswith(f"XA-{hoje}")]
    return max(nums, default=0) + 1

def check_cadeia(regs):
    prev = GENESIS
    for r in regs:
        exp = hashlib.sha256((prev + r["hash"] + r["protocolo"]).encode()).hexdigest()
        if exp != r.get("hash_registro"):
            return False, r["protocolo"]
        prev = r["hash_registro"]
    return True, None

def registrar():
    arq, tipo = sys.argv[2], sys.argv[3].upper() if len(sys.argv) > 3 else "DOC"
    if not os.path.exists(arq):
        print("ARQUIVO NAO ENCONTRADO!"); return
    regs = load()
    h = sha_file(arq)
    if any(r["hash"] == h for r in regs):
        print("JA REGISTRADO!"); return
    hoje = date.today().strftime("%Y%m%d")
    proto = f"XA-{hoje}-{next_proto(regs, hoje):03d}"
    prev = regs[-1]["hash_registro"] if regs else GENESIS
    rec = {"protocolo": proto, "arquivo": arq, "tipo": tipo, "hash": h,
           "data": datetime.now().isoformat(), "prev_hash": prev,
           "versao": "2.0"}
    rec["hash_registro"] = hashlib.sha256((prev + h + proto).encode()).hexdigest()
    regs.append(rec); save(regs)
    # tenta usar teu merkle.py se existir
    try:
        from merkle import merkle_proof
        proof = merkle_proof([r["hash"] for r in regs], len(regs)-1)
    except Exception:
        proof = None
    recibo = {**rec, "merkle_proof": proof, "nota": "Prova criptografica e temporal. Nao certifica validade juridica do conteudo."}
    (BASE/"recibos"/f"{proto}.json").write_text(json.dumps(recibo, indent=2))
    print(f"\nREGISTRADO! {proto}\nHash: {h}\nRecibo: cartorio_dados/recibos/{proto}.json")

def verificar():
    arq = sys.argv[2]
    if not os.path.exists(arq):
        print("ARQUIVO NAO ENCONTRADO!"); return
    h = sha_file(arq); regs = load()
    ok, onde = check_cadeia(regs)
    if not ok:
        print(f"ALERTA: CADEIA QUEBRADA EM {onde}"); return
    for r in regs:
        if r["hash"] == h:
            print(f"\nDOCUMENTO LOCALIZADO - SHA-256 CONFERE - CADEIA LOCAL INTEGRA.")
            print(f"Protocolo: {r['protocolo']} Tipo: {r['tipo']} Arquivo: {r['arquivo']}")
            print(f"Ancoragem externa: verificar relatorio do dia em cartorio_dados/relatorios/")
            print("Nota: prova propriedades criptograficas e temporais, nao validade juridica.")
            return
    print("NAO ENCONTRADO! Hash nao corresponde a nenhum registro. Arquivo pode ter sido alterado.")

def painel():
    regs = load(); hoje = date.today().strftime("%Y%m%d")
    print(f"\n=== PAINEL DO CHEFE v2.0 ===\nTotal: {len(regs)}\nHoje: {len([r for r in regs if hoje in r['protocolo']])}")
    for r in regs[-5:]: print(f" - {r['protocolo']} {r['tipo']} {r['arquivo']}")

def fechar():
    regs = load(); hoje = date.today().strftime("%Y%m%d")
    hoje_regs = [r for r in regs if hoje in r["protocolo"]]
    try:
        from merkle import merkle_root
        root = merkle_root([r["hash"] for r in hoje_regs]) if hoje_regs else GENESIS
    except Exception:
        root = hashlib.sha256("".join([r["hash"] for r in hoje_regs]).encode()).hexdigest() if hoje_regs else GENESIS
    rel_sem_hash = {"data": hoje, "total": len(hoje_regs), "merkle_root": root,
           "protocolos": [r["protocolo"] for r in hoje_regs],
           "versao": "2.0", "ancoragem": "PENDENTE - aguardando OpenTimestamps/Bitcoin",
           "aviso": "Prova criptografica e temporal, nao certificacao juridica."}
    hash_rel = hash_canonico(rel_sem_hash)
    rel = {**rel_sem_hash, "hash_relatorio": hash_rel}
    # tenta assinar com Ed25519 se teu assinatura.py existir
    try:
        from assinatura import assinar
        rel["assinatura_ed25519"] = assinar(hash_rel)
    except Exception:
        rel["assinatura_ed25519"] = None
    (BASE/"relatorios"/f"relatorio-{hoje}.json").write_text(json.dumps(rel, indent=2))
    print(f"\nDIA FECHADO! v2.0\nTotal: {len(hoje_regs)}\nMerkle: {root}\nHash relatorio (canonico): {hash_rel}\nRelatorio: cartorio_dados/relatorios/relatorio-{hoje}.json")

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    {"registrar": registrar, "verificar": verificar, "painel": painel, "fechar-dia": fechar}.get(cmd, lambda: print("Use: registrar|verificar|painel|fechar-dia"))()
