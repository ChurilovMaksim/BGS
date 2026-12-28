from pathlib import Path
import json,argparse
p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);a=p.parse_args()
def ck(x,m):
    if not x:raise ArithmeticError(m)
original=a.root/'evidence/executions/20261211/native-coherent-arithmetic/replay_prime_extreme.txt'
x=json.load(open(Path(__file__).parent/'normal.json'))['maximal'];b=[list(map(int,l.split())) for l in original.read_text().splitlines()]
ck(len(x)==len(b)==20,'exact row count')
for a,y in zip(x,b):ck([a['p'],a['m'],a['count'],*a['square_classes'],a['norm4']]==y,'exact original archived row')
print('PASS all 20 original author archived full counts, square classes and algebraic norms')
