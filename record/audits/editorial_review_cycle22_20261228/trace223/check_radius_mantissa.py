from pathlib import Path
from fractions import Fraction as F
import ast,struct,random,json
p=Path(__file__).parent/'redecide_raw_radii.py';tree=ast.parse(p.read_text())
q=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in ('ck','mantissa_ceil')]
ns={};exec(compile(ast.Module(body=q,type_ignores=[]),str(p),'exec'),ns);ceil=ns['mantissa_ceil']
g=random.Random(20261228);n=0
for e in range(2047):
    for mant in (0,1,(1<<52)-1,g.randrange(1<<52)):
        bits=(e<<52)|mant;x=struct.unpack('<d',struct.pack('<Q',bits))[0]
        v=F.from_float(x)*2**120
        expected=(v.numerator+v.denominator-1)//v.denominator
        if ceil(bits)!=expected:raise ArithmeticError('radius ceiling')
        n+=1
for x in (0x7ff0000000000000,0x7ff0000000000001,0xbff0000000000000):
    try:ceil(x)
    except ArithmeticError:continue
    raise ArithmeticError('invalid radius accepted')
print(json.dumps({'exact_mantissa_ceiling_controls':n,'nonfinite_or_negative_rejections':3}))
