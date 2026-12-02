# cartorio.py - XA-TRUST CARTORIO
import hashlib, json, sys
from pathlib import Path
from datetime import datetime
PASTA = Path("cartorio_dados")
PASTA.mkdir(exist_ok=True)
def hash_arquivo(caminho):
    return hashlib.sha256(Path(caminho).read_bytes()).hexdigest()
def carregar():
    f = PASTA / "registros.json"
    return json.loads(f.read_text()) if f.exists() else []
def salvar(lista):
    (PASTA / "registros.json").write_text(json.dumps(lista, indent=2, ensure_ascii=False))
def registrar(arquivo, tipo="OUTRO"):
    if not Path(arquivo).exists():
        print("Arquivo nao encontrado:", arquivo); return
    h = hash_arquivo(arquivo); regs = carregar()
    for r in regs:
        if r["sha256"] == h:
            print("Ja registrado:", r["protocolo"]); return
    proto = f"XA-{datetime.now().strftime('%Y%m%d')}-{len(regs)+1:03d}"
    novo = {"protocolo": proto, "arquivo": arquivo, "tipo": tipo.upper(), "sha256": h, "status": "REGISTRADO", "data": datetime.now().isoformat()}
    regs.append(novo); salvar(regs)
    print("REGISTRADO!", proto, h[:16])
def fechar_dia():
    regs = carregar(); hoje = datetime.now().strftime("%Y-%m-%d")
    de_hoje = [r for r in regs if r["data"].startswith(hoje)]
    if not de_hoje: print("Nenhum doc hoje."); return
    concat = "".join(sorted([r["sha256"] for r in de_hoje]))
    merkle = hashlib.sha256(concat.encode()).hexdigest()
    rel = {"data": hoje, "total": len(de_hoje), "merkle_root": merkle, "documentos": de_hoje}
    (PASTA / f"relatorio-{hoje}.json").write_text(json.dumps(rel, indent=2, ensure_ascii=False))
    print("DIA FECHADO! Total:", len(de_hoje), "Merkle:", merkle)
def verificar(arquivo):
    if not Path(arquivo).exists(): print("Arquivo nao encontrado"); return
    h = hash_arquivo(arquivo); regs = carregar()
    for r in regs:
        if r["sha256"] == h:
            print("VERDADEIRO!", r["protocolo"], r["tipo"]); return
    print("FALSO - nao esta no cartorio!")
def painel():
    regs = carregar(); hoje = datetime.now().strftime("%Y-%m-%d")
    de_hoje = [r for r in regs if r["data"].startswith(hoje)]
    print("PAINEL DO CHEFE - Hoje:", hoje, "Docs hoje:", len(de_hoje), "Total:", len(regs))
    for r in de_hoje: print(r["protocolo"], "|", r["tipo"], "|", r["status"])
if __name__ == "__main__":
    if len(sys.argv) < 2: print("Uso: registrar / fechar-dia / verificar / painel"); sys.exit()
    cmd = sys.argv[1]
    if cmd == "registrar": registrar(sys.argv[2] if len(sys.argv)>2 else "doc1.txt", sys.argv[3] if len(sys.argv)>3 else "OUTRO")
    elif cmd == "fechar-dia": fechar_dia()
    elif cmd == "verificar": verificar(sys.argv[2] if len(sys.argv)>2 else "doc1.txt")
    elif cmd == "painel": painel()