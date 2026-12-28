from pathlib import Path
import ast,json,argparse
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);a=p.parse_args()
def ck(x,m):
    if not x:raise ArithmeticError(m)
original=a.root/'evidence/executions/20261211/native-coherent-arithmetic/replay_composite_crt.txt'
D=Path(__file__).parent;x=json.load(open(D/'normal.json'))['fixtures'][:56];b=[]
for l in original.read_text().splitlines():
    p,P,q,ls=l.split(maxsplit=3)
    for n,h in ast.literal_eval(ls):b.append((int(p),int(P),int(q),n,list(h)))
ck(len(x)==len(b)==56,'exact row count')
for a,y in zip(x,b):ck((a['p'],a['P'],a['q'],a['anchors'],a['reduced'])==y,'exact original archived row')
print('PASS all 56 original author archived full counts and group-ring residues')
