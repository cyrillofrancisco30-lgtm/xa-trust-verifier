import hashlib

def h(x: bytes):
    return hashlib.sha256(b"XA-LEAF:" + x).hexdigest()

def h_node(a: str, b: str):
    return hashlib.sha256(("XA-NODE:" + a + b).encode()).hexdigest()

def merkle_root(hashes):
    if not hashes:
        return hashlib.sha256(b"XA-EMPTY").hexdigest()
    level = [h(bytes.fromhex(x)) for x in hashes]
    while len(level) > 1:
        nxt = []
        for i in range(0, len(level), 2):
            left = level[i]
            right = level[i+1] if i+1 < len(level) else left
            nxt.append(h_node(left, right))
        level = nxt
    return level[0]

def merkle_proof(hashes, index):
    level = [h(bytes.fromhex(x)) for x in hashes]
    proof = []
    idx = index
    while len(level) > 1:
        if idx % 2 == 0:
            sib = level[idx+1] if idx+1 < len(level) else level[idx]
            proof.append(("R", sib))
        else:
            proof.append(("L", level[idx-1]))
        nxt = []
        for i in range(0, len(level), 2):
            l = level[i]
            r = level[i+1] if i+1 < len(level) else l
            nxt.append(h_node(l, r))
        level = nxt
        idx //= 2
    return proof
