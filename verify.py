from pathlib import Path
from hashlib import sha256
p = Path(__file__).with_name('MAHI_Independent_Review_Brief_v1.1_DRAFT.pdf')
if sha256(p.read_bytes()).hexdigest() != '25b88992282a12ba71309493b2df5d3c2799ffe2cc1afdf21caddeede73ed921':
    raise SystemExit('Brief differs from v1.1 draft')
print('Independent Review Brief v1.1 draft verified')
