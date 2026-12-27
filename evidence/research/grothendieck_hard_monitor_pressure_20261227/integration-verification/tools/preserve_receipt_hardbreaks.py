#!/usr/bin/env python3
"""Preserve exact submitted Markdown receipt strings while showing hard breaks without trailing whitespace."""
from pathlib import Path
import argparse,hashlib,json,re
p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path,required=True);p.add_argument('--inputs',type=Path,required=True);a=p.parse_args();d=a.repo/'evidence/research/grothendieck_hard_monitor_pressure_20261227';names={'capped-finite-verification.md':'e7ba4cc8bfe184924a61ed91251f4c2c91c5492492b395aa6a06b61e8612e22e','plateau-finite-verification.md':'e833630d2b2d37eff16c05650563ee409a3f8304423ddc482dd164fc831bdcfd'};pack={}
for n,exp in names.items():
 raw=(a.inputs/n).read_bytes();assert hashlib.sha256(raw).hexdigest()==exp;before=raw.decode();projected=re.sub(r' {2}(?=\n)',lambda _:chr(92),before);assert projected!=before and not re.search(r'[ \t]+$',projected,re.M);dst=d/n;assert dst.read_bytes() in (raw,projected.encode());dst.write_text(projected);pack[n]={'original_sha256':exp,'original_utf8':before,'canonical_sha256':hashlib.sha256(projected.encode()).hexdigest()}
(d/'submitted-markdown-hardbreak-receipts.json').write_text(json.dumps(pack,ensure_ascii=False,indent=2)+'\n');p=d/'README.md';s=p.read_text();line='Two submitted execution receipts use Markdown two-space hard breaks. Their readable copies use equivalent terminal backslashes; [exact original UTF-8 bytes and SHA-256](submitted-markdown-hardbreak-receipts.json) are preserved separately. Scientific proof bytes are not affected.'
if line not in s:p.write_text(s.rstrip()+'\n\n'+line+'\n')
