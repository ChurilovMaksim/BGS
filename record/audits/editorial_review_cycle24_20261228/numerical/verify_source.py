#!/usr/bin/env python3
import hashlib,json,argparse
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('--repo',type=Path,required=True);a=p.parse_args()
scope=json.loads((Path(__file__).resolve().parent/'source-scope-hashes.json').read_text())
for rel,h in scope['files'].items():
 f=a.repo/rel
 if not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest()!=h:raise ArithmeticError('source mismatch: '+rel)
print('PASS exact source files',len(scope['files']),scope['git_tree'])
