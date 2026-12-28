#!/usr/bin/env python3
"""Exact rational redecision on all seven prior actual nonleading sector contour anchors."""
from fractions import Fraction as Q
from pathlib import Path
import json,argparse,hashlib
p=argparse.ArgumentParser();p.add_argument('--repo',required=True,type=Path);p.add_argument('--analytic',required=True,type=Path);p.add_argument('--negative',action='store_true');a=p.parse_args()
def ck(ok,msg):
 if not ok:raise ArithmeticError(msg)
def up(x):
 s=x.strip('[]').split('+/-');return Q(s[0].strip())+(Q(s[1].strip()) if len(s)>1 else 0)
def sha(x):return hashlib.sha256(x.read_bytes()).hexdigest()
def out(x):
 den=10**24;n=-(-x.numerator*den//x.denominator);s=str(n).zfill(25);return s[:-24]+'.'+s[-24:]
v=json.load(open(a.analytic));root=a.repo/'evidence/executions/20261227'
U=Q(1,2**53);s2=Q('1.4142135623731');ck(s2*s2>2,'sqrt2 upper')
allrows=[]
for typ,b in [('V',2),('V',4),('V',6),*[('E',i) for i in (0,2,4,6)]]:
 if typ=='V':
  batch={2:101,4:103,6:104}[b]
  base=root/f'legacy_batch{batch}/trace208-v{b}';path=base/f'V{b}_fresh.json';d=json.load(open(path));m=json.load(open(base/'pilot_manifest.json'))
  ck(sha(path)==m['result_sha256'],'registered fresh V-sector result')
  info=base/f'prodV{b}.json';ck(sha(info)==d['build_hash'],'V builder matched')
  ck(d['radius_hash']==m['actual_inputs_sha256'][f'_b{b}_rad.npy'] and d['source_hash']==m['actual_inputs_sha256'][f'_b{b}_mid.npy'],'V actual source identities')
  logs=d['logs'];ck([x['k'] for x in logs]==d['plan'][:len(logs)],'fresh V plan')
 else:
  base=root/'legacy_batch99/spectrum-progress';path=base/f'actual_trace208_E{b}_rest.json';d=json.load(open(path));h=d['provenance']['build_json_sha256']
  name='prodE' if b==0 else f'prodE{b}'
  info=base/'build_metadata'/f'{name}-{h[:12]}.json';ck(sha(info)==h,'E builder matched')
  logs=d['logs'];ck([x['k'] for x in logs]==[1,2,4],'fresh E plan')
 inf=json.load(open(info));D=d['D'];R=Q(d['R']);ck(d['certified'] and d['sector']==b and D==(6762 if typ=='V' else 3920) and R==(Q('1.45') if typ=='V' else 1),'strict original sector specification')
 ck(tuple(inf[k] for k in ('typ','s','eta','K0','rho','beta','Nmax','Rmax','gamma','lami'))==(typ,-1,'2',2,'0.85','3.5',150,40,38,32),'actual original family metadata')
 ck(all(up(v[typ][k])<=Q.from_float(inf[k])*(1+Q(1,2**40)) for k in ('delta1','delta2','Delta','Xnorm')),'analytic bounds compare')
 P=sum(up(v[typ][k]) for k in ('delta1','delta2','Delta'))+up(d['epsA']);X=up(v[typ]['Xnorm'])
 gc=s2*(2*D+2)*U/(1-(2*D+2)*U);tiny=Q(64*D*D,2**1022)
 state={};Nanchor={}
 for row in logs:
  k=row['k'];f=up(row['Fro'] if typ=='V' else row['fro']);s=up(row['spectral'] if typ=='V' else row['midpoint_spectral'])
  ck(min(f,s)>=0,'nonnegative power bounds')
  if k==1:e=Q(0)
  else:
   i,j=row['pair'] if typ=='V' else (k//2,k//2)
   ck(i+j==k and i in state and j in state,'addition chain')
   ei,fi,si=state[i];ej,fj,sj=state[j];e=si*ej+sj*ei+ei*ej+gc*fi*fj+tiny
  state[k]=(e,f,s);Nanchor[k]=s+e
 pp=d['p'];ck(pp<=max(Nanchor),'complete power anchor')
 N=[Q(1)]
 for j in range(1,pp+1):N.append(min(([Nanchor[j]] if j in Nanchor else [])+[N[i]*N[j-i] for i in range(1,j)]))
 if a.negative and typ=='V' and b==2:R=Q('1.2')
 t=N[pp]/R**pp;ck(t<1,'strict rest contraction')
 sy=sum(N[j]/R**(j+1) for j in range(pp))/(1-t);F=P*((sy+1/R)*(1+X/R)+1/R)
 ck(F<1,'strict rest resolvent')
 allrows.append({'sector':f'{typ}{b}','p':pp,'R':str(R),'F_upper':out(F),'receipt_sha256':sha(path)})
print(json.dumps(allrows,indent=2))
