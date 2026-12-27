if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
if __name__ != '__main__':
    raise RuntimeError('Run this independent replay as a script.')
from fractions import Fraction as F
w=[F(i,1681) for i in [3600,19600,11664,784]]
x=[F(f)-F('.02060')*F(k,13)-F('.079979')*F(k,12)-F(e)-F(1,10**6) for k,f,e in zip(range(11,15),['.4748','.4747','.4862','.5079'],['.008853','.009869','.010885','.012066'])]
assert all(i>0 for i in x)
assert sum(a*b*b for a,b in zip(w,x))==F(3668326628445241703,1278400500000000000)
assert F('.7')*(F('.63018')-F('.26130'))==F('.258216')
assert w[1]*F('.396')**2+4*(F('.96415')+F('.396')-1)**2/(1/w[0]+1/w[2])==F(119273089761,44546500000)
assert F(43,44)*F(361,60)-4==F(4963,2640)
assert F(4963,2640)-F(4,3)==F(481,880)
print('exact four-clock scalar, table correction, conditional threshold, signed sector constants pass')
