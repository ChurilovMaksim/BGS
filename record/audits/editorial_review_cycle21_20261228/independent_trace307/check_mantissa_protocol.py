#!/usr/bin/env python3
from pathlib import Path
import ast,struct,random,json
from fractions import Fraction as F
p=Path(__file__).parent/'independent_fraction_trace307.py'
tree=ast.parse(p.read_text());f=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='ceil_mantissa')
ns={};exec(compile(ast.Module(body=[f],type_ignores=[]),str(p),'exec'),ns);ceil=ns['ceil_mantissa']
rng=random.Random(20261228)
fixtures=[0,1,1<<63,(1<<52)-1,1<<52,0x3ff0000000000000,0xbff0000000000000]
for e in range(2047):
    fixtures.extend([(e<<52)|m|(sign<<63) for m in [0,(1<<52)-1,rng.randrange(1<<52)] for sign in (0,1)])
for bits in fixtures:
    x=struct.unpack('<d',struct.pack('<Q',bits))[0]
    v=abs(F.from_float(x))*2**32
    expected=(v.numerator+v.denominator-1)//v.denominator
    if ceil(bits)!=expected:raise ArithmeticError('binary mantissa ceil mismatch')
for bits in (0x7ff0000000000000,0x7ff0000000000001,0xfff0000000000000):
    try:ceil(bits)
    except ArithmeticError:continue
    raise ArithmeticError('nonfinite accepted')
print(json.dumps({'exact_binary64_edge_and_random_controls':len(fixtures),'nonfinite_rejections':3}))
