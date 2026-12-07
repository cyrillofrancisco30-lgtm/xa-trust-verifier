import json, sys, hashlib, base64
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
from cryptography.hazmat.primitives import serialization
from cryptography.exceptions import InvalidSignature

def fail(reason):
    print(f"RESULTADO: FAIL - {reason}")
    sys.exit(1)

# --- Allowlist estrita: nada fora disso pode existir ---
TOP_ALLOWED = {"version", "claim", "canonical", "canonical_sha256", "signature_b64", "public_key_pem", "proof_type"}
CLAIM_ALLOWED = {"autor", "data", "intent", "mensagem", "policy", "projeto", "value"}
CLAIM_REQUIRED = CLAIM_ALLOWED  # todos obrigatórios na V3

try:
    with open("claim_v3.json") as f:
        d = json.load(f)
except Exception as e:
    fail(f"READ_ERROR: {e}")

# 1. Versão e tipo
if d.get("version") != "XA-TRUST-V3":
    fail("VERSION_MISMATCH")
if d.get("proof_type") != "Ed25519":
    fail("PROOF_TYPE_MISMATCH")

# 2. Nenhum campo extra no topo - campo adicional não autenticado
extra_top = set(d.keys()) - TOP_ALLOWED
if extra_top:
    fail(f"UNBOUND_TOP_FIELDS: {sorted(extra_top)}")

# 3. Claim deve existir e ser dict
claim = d.get("claim")
if not isinstance(claim, dict):
    fail("CLAIM_NOT_OBJECT")

# 4. Nenhum campo extra / faltando dentro do claim
extra_claim = set(claim.keys()) - CLAIM_ALLOWED
missing = CLAIM_REQUIRED - set(claim.keys())
if extra_claim:
    fail(f"UNBOUND_CLAIM_FIELDS: {sorted(extra_claim)}")
if missing:
    fail(f"MISSING_CLAIM_FIELDS: {sorted(missing)}")

# 5. Reconstrói canonical a partir do objeto COMPLETO
rebuilt = json.dumps(claim, sort_keys=True, separators=(',', ':'), ensure_ascii=False)

# 6. Compara canonical armazenado
if rebuilt != d.get("canonical"):
    fail("CANONICAL_MISMATCH")

# 7. Compara hash
h = hashlib.sha256(rebuilt.encode('utf-8')).hexdigest()
if h != d.get("canonical_sha256"):
    fail("HASH_MISMATCH")

# 8. Verifica assinatura sobre os MESMOS bytes
try:
    pub = serialization.load_pem_public_key(d["public_key_pem"].encode())
    sig = base64.b64decode(d["signature_b64"])
    pub.verify(sig, rebuilt.encode('utf-8'))
except InvalidSignature:
    fail("SIGNATURE_INVALID - TAMPERED")
except Exception as e:
    fail(f"VERIFY_ERROR: {e}")

print("RESULTADO: VERIFIED")
sys.exit(0)
