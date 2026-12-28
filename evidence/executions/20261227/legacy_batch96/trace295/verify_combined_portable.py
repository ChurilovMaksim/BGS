import json, math, pathlib, sys, numpy as np
from fractions import Fraction
from flint import arb,ctx
if not __debug__:raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
ctx.prec=128
p=pathlib.Path(sys.argv[2]).resolve(); src=pathlib.Path(sys.argv[1]).resolve()/'computations/verification'
def up(x):return arb(math.nextafter(float(x),math.inf))
def assembly(f,nR,nRi,cj,factor=1):
    eps=factor*sum((up(cj[k]) for k in ['delta1','delta2','Delta']),arb(0)); Xn=factor*up(cj['Xnorm']); b=f/(Xn*(nRi+1)); pen=eps*max(nR,arb(1),b)*(nRi+1+1/b); return f+pen,pen
cells=[]; pre=[]
for name,lo,hi in [('hybrid8V.log',0,150),('hybrid8V_150_275.log',150,275),('hybrid8V_275_400.log',275,400)]:
    npre=0; done=[]; whole=[]
    for line in open(p/name):
        r=json.loads(line)
        assert r['kind'] in {'pre','cell','done'}
        if r['kind']=='pre':
            assert 0<=r['F']<1e-6
            pre.append(r);npre+=1
        if r['kind']=='done':done.append(r)
        if r['kind']=='cell':
            a,b=Fraction(r['lo']),Fraction(r['hi']); assert 0<=a<b<=1 and math.isfinite(r['bound']) and r['bound']>0
            whole.append((a,b))
            if a>=Fraction(lo,400) and b<=Fraction(hi,400):cells.append((a,b,r['bound']))
    assert npre==1 and len(done)==1 and done[0]['cells']==len(whole)
    whole.sort(); assert whole[0][0]==Fraction(lo,400) and (whole[-1][1]==Fraction(hi,400) or (lo==0 and whole[-1][1]==1)) and all(whole[i][1]==whole[i+1][0] for i in range(len(whole)-1))
cells.sort();assert cells[0][0]==0 and cells[-1][1]==1 and all(cells[i][1]==cells[i+1][0] for i in range(len(cells)-1))
f=up(max(c[2] for c in cells)); F=max(up(r['F']) for r in pre); nR=max(up(r['r']) for r in pre); nRi=max(up(r['s']) for r in pre)/(1-F)
L,pen=assembly(f,nR,nRi,json.load(open(src/'lineF/logs/certV_eta2_a4.json')))
print('8V',len(cells),'core',f,'pen',pen,'bound',L); assert L<arb('1.9656353')
for stem,typ,fam,cap in [('b16_schur_V_P0','V',16,'2.9413897'),('b16_schur_V_P1','V',16,'2.9413897'),('b16_schur_E_P0','E',16,'0.4474396'),('b16_schur_E_P1','E',16,'0.4474396'),('b8_schur_E','E',8,'0.4915932')]:
    sj=json.load(open(p/(stem+'.json'))); x=np.load(p/(stem+'_x.npy'));y=np.load(p/(stem+'_y.npy')); assert x.shape==y.shape==(sj['dim'],) and np.all(np.isfinite(x)) and np.all(np.isfinite(y)) and np.min(x)>0 and np.min(y)>0
    d=[arb(float(a))/arb(float(b)) for a,b in zip(x,y)]; nR=(max(q.upper() for q in d)/min(q.lower() for q in d)).sqrt().upper(); nRi=arb(1)
    cj=json.load(open(src/(f'lineN4/logs/cert16_{typ}.json' if fam==16 else 'lineF/logs/certE_eta2.json')))
    f=up(sj['f_core']);L,pen=assembly(f,nR,nRi,cj,2 if fam==16 else 1)
    print(stem,'f',f,'D cond',nR,'pen',pen,'bound',L);assert L<arb(cap)
