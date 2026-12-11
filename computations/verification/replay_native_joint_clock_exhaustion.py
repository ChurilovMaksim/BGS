#!/usr/bin/env python3
"""Two independent integrations through order 23, verified split-prime rank certificates for one and joint fixed-clock tori."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from pathlib import Path
from itertools import product
import subprocess,tempfile,hashlib,json,sympy as sp
from replay_native_joint_action_collocation import calc
HERE=Path(__file__).parent
def ck(v,s):
    if not v:raise ArithmeticError(s)
def runrank(rows,p):
    piv={};sub=[];lab=[];ri=[]
    for t,entries in enumerate(rows):
        for ii,(key,row) in enumerate(entries):
            v=row[:]
            for k in sorted(piv):
                b=v[k]
                if b:v=[(a-b*c)%p for a,c in zip(v,piv[k])]
            j=next((k for k,x in enumerate(v) if x),None)
            if j is not None:piv[j]=[x*pow(v[j],-1,p)%p for x in v];sub.append(row);lab.append((t+1,*key))
        ri.append(len(piv))
    assert len(sub)==len(sub[0]);Q=[r[:] for r in sub];det=1
    for k in range(len(Q)):
        i=next(i for i in range(k,len(Q)) if Q[i][k]);Q[i],Q[k]=Q[k],Q[i];a=Q[k][k];det=det*a*(1 if i==k else -1)%p;inv=pow(a,-1,p)
        for i in range(k+1,len(Q)):
            h=Q[i][k]*inv%p;Q[i]=[(a-h*b)%p for a,b in zip(Q[i],Q[k])]
    h=hashlib.sha256(json.dumps(sub,separators=(',',':')).encode()).hexdigest()
    return dict(rank=ri,minor_dimension=len(Q),minor_determinant=det,minor_replay_row_order=lab,minor_sha256_compact_json=h)

def controls(p,rt8,rt28,ex):
    outer=[];rds={}
    for m,root in ((2,rt8),(3,rt28)):
        a=calc(p,root,22,m);d=[r for r in ex if r[0]==m];ck([r[1:3] for r in d]==[list(q) for q in a['primitive_representative_order']] and [r[3:] for r in d]==a['natural_jets'],'separate polynomial-in-flow-time C++ and exact-cardinal collocation Python, all 23 jets');rds[m]=a
        if m==2:
            rows=json.loads((HERE.parent.parent/'evidence'/'executions'/'20261211'/'native-low-clock-filtration'/'native_two_clock_exact_action_filtration.json').read_text())['exact_action_derivative_jets'];sq=(rt8+pow(rt8,-1,p))%p
            for i,x in enumerate(a['natural_jets']):
                for n in range(7):u,v,z=rows[n][i+1];ck(((u+sq*v)*pow(z,-1,p))%p==x[n],'real second-clock seven-jet table')
        else:
            rows=json.loads((HERE.parent.parent/'evidence'/'executions'/'20261211'/'native-three-clock-filtration'/'native_third_clock_action_splitting.json').read_text())['jet_data'];extra=json.loads((HERE.parent.parent/'evidence'/'executions'/'20261211'/'native-three-clock-filtration'/'native_third_clock_connected_fourth.json').read_text())['all_fourth_action_jets'];xr={(tuple(r['z'])):r['d3'] for r in extra};table={tuple(r['z']):r['jets']+[xr[tuple(r['z'])]] for r in rows};al=(rt28+pow(rt28,-1,p))%p
            for z,x in zip(a['primitive_representative_order'],a['natural_jets']):
                for n,c in enumerate(table[z]):ck(sum(v*pow(al,j,p) for j,v in enumerate(c[:-1]))*pow(c[-1],-1,p)%p==x[n],'real third-clock four-jet table')
    charts={m:rds[m]['galois_permutations'] for m in (2,3)};emb={2:[1,5],3:[1,5,9,13,17,25]};rows={i:[] for i in ['third_absolute','third_relative','joint_absolute']};P=pow(10,-1,p)
    for n in range(23):
        g={m:[[rds[m]['natural_jets'][i][n] for i in chart] for chart in charts[m]] for m in (2,3)};base=P if n==0 else 0
        rows['third_absolute'].append([((u,),[3*base%p]+v) for u,v in zip(emb[3],g[3])]);rows['third_relative'].append([((u,),[(x+33*base)%p for x in v]) for u,v in zip(emb[3],g[3])]);rows['joint_absolute'].append([((u,v),[base]+x+y) for (u,x),(v,y) in product(zip(emb[2],g[2]),zip(emb[3],g[3]))]);
    ranks={k:runrank(v,p) for k,v in rows.items()};expected={'third_absolute':[min(s,17)+min(s,16)+4*min(s,8) for s in range(1,24)],'third_relative':[2*min(s,16)+4*min(s,8) for s in range(1,24)],'joint_absolute':[min(s,23)+min(s,2)+min(s,16)+4*min(s,8) for s in range(1,24)]};ck(all(v['rank']==expected[k] and v['minor_determinant']!=0 for k,v in ranks.items()),'explicit determinants, every stage matching rational Galois upper bound');return dict(p=p,root8=rt8,root28=rt28,comparisons_per_independent_algorithm=72*23,orbit_lengths={2:rds[2]['galois_orbit_sizes'],3:rds[3]['galois_orbit_sizes']},ranks=ranks)
if __name__=='__main__':
 out=[]
 with tempfile.TemporaryDirectory() as d:
    exe=Path(d)/'jet';subprocess.run(['c++','-std=c++17','-O2',str(HERE/'native_joint_action_bivariate_flow.cpp'),'-o',str(exe)],check=True)
    for p in (7340033,998244353):
        g=int(sp.primitive_root(p));a=pow(g,(p-1)//8,p);b=pow(g,(p-1)//28,p);data=subprocess.check_output([str(exe),str(p),str(a),str(b),'22'],text=True);x=[list(map(int,l.split())) for l in data.splitlines()];out.append(controls(p,a,b,x))
 print(json.dumps(dict(convention='dA/dtau = sum d_n (2*pi*tau)^n; protected joint primitive coordinate tau/10, standalone third 3tau/10; degree-23 action uses d_22',prime_checks=out),indent=2))
