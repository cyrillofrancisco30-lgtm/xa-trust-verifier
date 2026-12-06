import json, hashlib, sys
from pathlib import Path

def h(data: bytes):
    return hashlib.sha256(data).hexdigest()

def hash_folha(texto: str):
    return h(texto.encode())

def construir_arvore(folhas: list):
    # folhas = lista de hashes hex
    nivel = folhas[:]
    arvore = [nivel]
    while len(nivel) > 1:
        proximo = []
        for i in range(0, len(nivel), 2):
            esq = nivel[i]
            dir = nivel[i+1] if i+1 < len(nivel) else esq  # duplica se impar
            proximo.append(h((esq + dir).encode()))
        nivel = proximo
        arvore.append(nivel)
    return arvore

def raiz(arvore):
    return arvore[-1][0]

def prova(arvore, indice):
    # retorna lista de (hash_irmao, lado) onde lado = 'esq' ou 'dir'
    p = []
    idx = indice
    for nivel in arvore[:-1]:
        if idx % 2 == 0:
            irmao_idx = idx + 1 if idx + 1 < len(nivel) else idx
            lado = 'dir'
        else:
            irmao_idx = idx - 1
            lado = 'esq'
        p.append((nivel[irmao_idx], lado))
        idx //= 2
    return p

def verificar_prova(folha_hash, prova_lista, raiz_esperada):
    atual = folha_hash
    for irmao, lado in prova_lista:
        if lado == 'dir':
            atual = h((atual + irmao).encode())
        else:
            atual = h((irmao + atual).encode())
    return atual == raiz_esperada

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "raiz":
        # uso: python3 merkle.py raiz cartorio_dados/relatorios/relatorio-20261202.json
        arquivo = Path(sys.argv[2])
        dados = json.loads(arquivo.read_text())
        # pega todos os registros do relatorio
        registros = dados.get("registros", dados if isinstance(dados, list) else [dados])
        folhas = [hash_folha(json.dumps(r, sort_keys=True)) for r in registros]
        arv = construir_arvore(folhas)
        r = raiz(arv)
        print(f"Folhas: {len(folhas)}")
        print(f"RAIZ MERKLE: {r}")
        # salva raiz
        Path("cartorio_dados/merkle_raiz.txt").write_text(r)
        # salva prova da folha 0 como exemplo
        pv = prova(arv, 0)
        Path("cartorio_dados/prova_0.json").write_text(json.dumps({"folha": folhas[0], "prova": pv, "raiz": r}, indent=2))
        print("Salvo: cartorio_dados/merkle_raiz.txt e cartorio_dados/prova_0.json")
    elif cmd == "verificar":
        # uso: python3 merkle.py verificar cartorio_dados/prova_0.json
        p = json.loads(Path(sys.argv[2]).read_text())
        ok = verificar_prova(p["folha"], [tuple(x) for x in p["prova"]], p["raiz"])
        print("PROVA VALIDA! Folha pertence a raiz." if ok else "PROVA INVALIDA!")
    else:
        print("Use: raiz <relatorio.json> | verificar <prova.json>")


def merkle_root(hashes):
    return raiz(construir_arvore(hashes))

def merkle_proof(hashes, indice):
    return prova(construir_arvore(hashes), indice)
