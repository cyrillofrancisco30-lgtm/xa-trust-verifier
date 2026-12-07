import hashlib, json, os, sys
from pathlib import Path
from datetime import date

BASE = Path(__file__).parent
DATA = BASE / "data"
PROOFS = BASE / "proofs"

def sha256_file(p):
    h = hashlib.sha256()
    with open(p,'rb') as f:
        for chunk in iter(lambda: f.read(8192), b''):
            h.update(chunk)
    return h.hexdigest()

def merkle_root(hashes):
    if not hashes: return None
    if len(hashes)==1: return hashes[0]
    level = hashes[:]
    while len(level)>1:
        nxt=[]
        for i in range(0,len(level),2):
            a=level[i]
            b=level[i+1] if i+1<len(level) else a
            nxt.append(hashlib.sha256(bytes.fromhex(a)+bytes.fromhex(b)).hexdigest())
        level=nxt
    return level[0]

def day_file(d):
    p = DATA / d / "documentos.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    return p

def add_document(filepath, d=None):
    d = d or str(date.today())
    p = day_file(d)
    docs = json.loads(p.read_text()) if p.exists() else []
    h = sha256_file(filepath)
    if any(x['sha256']==h for x in docs):
        print(f"REJEITADO duplicado: {h}")
        return False
    docs.append({"arquivo": os.path.basename(filepath), "sha256": h, "data": d})
    p.write_text(json.dumps(docs, indent=2, sort_keys=True))
    print(f"OK registrado: {h}")
    return True

def close_day(d=None):
    d = d or str(date.today())
    p = day_file(d)
    if not p.exists():
        print("Nenhum documento no dia"); return
    docs = json.loads(p.read_text())
    hashes = sorted([x['sha256'] for x in docs])
    root = merkle_root(hashes)
    proof = {
        "data": d,
        "quantidade": len(docs),
        "documentos": docs,
        "merkle_root": root,
        "status": "PENDING_OTS",
        "merkle_convention": "sha256(bytes.fromhex(a)+bytes.fromhex(b))",
        "assinatura": None,
        "public_key": None
    }
    # JSON canonico
    canon = json.dumps(proof, sort_keys=True, separators=(',',':')).encode()
    proof["sha256_canonico"] = hashlib.sha256(canon).hexdigest()
    outdir = PROOFS / d
    outdir.mkdir(parents=True, exist_ok=True)
    out = outdir / "publish_proof.json"
    out.write_text(json.dumps(proof, indent=2, sort_keys=True))
    print(f"Fechado dia {d} root={root}")
    print(f"Arquivo: {out}")
    print("Proximo: ots stamp "+str(out))
    # arquiva dia
    (DATA / d / "documentos.json").rename(outdir / "documentos_arquivados.json")
    print("Dia arquivado, pronto para novo dia.")

if __name__=="__main__":
    if len(sys.argv)>=3 and sys.argv[1]=="add":
        add_document(sys.argv[2])
    elif len(sys.argv)>=2 and sys.argv[1]=="close":
        close_day(sys.argv[2] if len(sys.argv)>2 else None)
    else:
        print("Uso: python3 e18/e18.py add <arquivo> | python3 e18/e18.py close [AAAA-MM-DD]")
