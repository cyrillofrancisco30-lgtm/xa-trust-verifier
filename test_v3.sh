#!/bin/bash
cp claim_v3.json claim_v3.json.bak
run() { python verificar_claim_v3.py; echo "exit:$?"; echo "---"; cp claim_v3.json.bak claim_v3.json; }

echo "== 1. Original =="
python verificar_claim_v3.py; echo "exit:$?"; echo "---"

echo "== 2. canonical adulterado =="
python -c "import json; d=json.load(open('claim_v3.json')); d['canonical']=d['canonical'].replace('Eu sou o autor','HACKEADO'); json.dump(d, open('claim_v3.json','w'))"
run

echo "== 3. value alterado para 999999 =="
python -c "import json; d=json.load(open('claim_v3.json')); d['claim']['value']=999999; json.dump(d, open('claim_v3.json','w'))"
run

echo "== 4. Hash adulterado =="
python -c "import json; d=json.load(open('claim_v3.json')); d['canonical_sha256']='0'*64; json.dump(d, open('claim_v3.json','w'))"
run

echo "== 5. Assinatura adulterada =="
python -c "import json; d=json.load(open('claim_v3.json')); d['signature_b64']='AAAA'+d['signature_b64'][4:]; json.dump(d, open('claim_v3.json','w'))"
run

echo "== 6. Campo adicional nao autenticado =="
python -c "import json; d=json.load(open('claim_v3.json')); d['claim']['bonus']=1000; json.dump(d, open('claim_v3.json','w'))"
run

echo "== FIM =="
python verificar_claim_v3.py; echo "exit:$?"
