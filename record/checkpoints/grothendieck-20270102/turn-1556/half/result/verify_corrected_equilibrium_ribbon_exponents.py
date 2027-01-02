import json
from fractions import Fraction as F
alpha=F('.985'); beta=F('.9999999'); eta=F('.0001'); t=F('1.001'); R=F('.55')
checks={
 'small_rectangle_replacement':1+2*beta*R-4*beta*F('.999'),
 'pure_derivative_gain':alpha-beta+5*eta,
 'mixed_main_ratio':alpha*t-F('.5')*(1+alpha),
 'two_waves':-2*alpha+162*eta*(t+R),
 'one_wave':-alpha+32*eta*R,
 'large_axis_linear_phase':-1-F('.4')+(F('.001')+40*eta)*R,
 'strip_average':-alpha+32*eta*R+F('.5')-R,
}
thresholds={'small_rectangle_replacement':F('-1.8'),'pure_derivative_gain':0,'mixed_main_ratio':0,'two_waves':F('-1.94'),'one_wave':F('-.983'),'large_axis_linear_phase':F('-1.39'),'strip_average':F('-1.03')}
for k,v in checks.items():
 if not v<thresholds[k]: raise RuntimeError((k,str(v),str(thresholds[k])))
if not F('.4')*(1+beta)<alpha*beta: raise RuntimeError('tail')
print(json.dumps({'status':'PASS rational exponent controls only','checks':{k:str(v) for k,v in checks.items()},'adverse_grid':'not evaluated'},sort_keys=True))
