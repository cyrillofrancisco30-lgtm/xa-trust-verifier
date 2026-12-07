
import json, hashlib, base64, sys
import rfc8785
from cryptography.hazmat.primitives import serialization

def fail(msg):
    print(f"RESULTADO: FAIL - {msg}")
    sys.exit(1)

s = json.load(open("claim.json"))

# 1. Canonical tem que bater, senão FAIL
c = rfc8785.dumps(s["claim"])
if c.decode() != s["canonical"]:
    fail("CANONICAL_MISMATCH")

# 2. SHA-256 tem que bater, senão FAIL
h = hashlib.sha256(c).hexdigest()
if h != s["canonical_sha256"]:
    fail(f"HASH_MISMATCH esperado={s['canonical_sha256']} calculado={h}")

# 3. Assinatura tem que ser válida, senão FAIL
try:
    pub = serialization.load_pem_public_key(s["public_key_pem"].encode())
    pub.verify(base64.b64decode(s["signature_b64"]), c)
except Exception as e:
    fail(f"SIGNATURE_INVALID {e}")

print("RESULTADO: VERIFIED")
sys.exit(0)
