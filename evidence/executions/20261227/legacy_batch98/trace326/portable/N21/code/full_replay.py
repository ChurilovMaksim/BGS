if not __debug__:
    raise SystemExit("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")
import os
os.environ.setdefault('OMP_NUM_THREADS','1')
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import conv_c as C
import argparse,json,glob,time,math,pathlib,multiprocessing as mp
P=pathlib.Path('/tmp/legacy-recheck326')
BASE=pathlib.Path('/tmp/bgs-audit-main/evidence/executions/20261101/lineNgas/N21/logs')
def key(r): return (r['kind'],r['name'],r['h'],r['s'],r['G'],tuple(r['e']))
def idstr(r): return json.dumps(key(r),separators=(',',':'))
def all_jobs():
    orig=[json.loads(l) for l in open(P/'N15/logs/c3_mid.jsonl')]
    assert len(orig)==1560 and {r['k'] for r in orig}==set(range(1560))
    archived=[json.loads(l) for f in sorted(BASE.glob('convC_replay_p*.jsonl')) for l in open(f)]
    ext=[json.loads(l) for f in sorted(BASE.glob('convC_ext_16_60_p*.jsonl')) for l in open(f)]
    ext=[r for r in ext if 16<=r['G']<=36]
    assert len(archived)==1560 and set(map(key,orig))==set(map(key,archived))
    jobs=[]
    for G in range(16,37):
      for ti in C.TYPES:
        for tj in C.TYPES:
          for h in (0,1):
            for sg in (1,-1):
              ej=C.mulq(C.TYPES[tj],C.lamp(G))
              if h: ej=C.mulq(ej,C.EPS)
              jobs.append(dict(kind='pair',name=f'{ti}+{tj}',h=h,s=sg,G=G,e=[C.TYPES[ti][0]+sg*ej[0],C.TYPES[ti][1]+sg*ej[1]]))
    assert len(jobs)==2100 and set(map(key,jobs))==set(map(key,ext))
    allrows=archived+ext
    assert len(allrows)==3660 and len(set(map(key,allrows)))==3660
    # Ranking ONLY, not numerical evidence. Broadest archived worst-weight rows first.
    def center_and_err(r):
        A,B=(complex(*r[w]['mid']) for w in 'AB')
        ra,rb=(math.sqrt(2)*r[w]['rad'] for w in 'AB')
        x=A*B; dx=abs(A)*rb+abs(B)*ra+ra*rb
        return x**3,dx*(3*abs(x)**2+3*abs(x)*dx+dx**2)
    S={(r['name'],int(r['kind']=='single_eps')):center_and_err(r) for r in allrows if r['kind'] in ('single','single_eps')}
    assert len(S)==10
    def score(r):
        if r['kind'] in ('single','single_eps'): return float('inf')
        w,d=center_and_err(r)
        if r['kind']=='short': return abs(w)+d
        i,j=r['name'].split('+')
        x,dx=S[i,0];y,dy=S[j,r['h']]
        return abs(w-x*y)+d+abs(x)*dy+abs(y)*dx+dx*dy
    pair=sorted((r for r in allrows if r['kind']=='pair'),key=score,reverse=True)
    # Cover every G separately before global order and all single/epsilon centers first.
    priority=[r for r in allrows if r['kind'] in ('single','single_eps')]
    for G in range(1,37):
        priority.extend([r for r in pair if r['G']==G][:2])
    order=priority+sorted(allrows,key=score,reverse=True)
    uniq={}
    for r in order: uniq.setdefault(idstr(r),r)
    assert len(uniq)==3660
    return uniq
def calculate(r):
    t=time.monotonic(); w=C.window(*r['e']); row={k:r[k] for k in ('kind','name','h','s','G','e')}
    for W,(z,E,inf) in zip('AB',w):
        old=r[W]; dm=max(abs(z.real-old['mid'][0]),abs(z.imag-old['mid'][1]))
        re=(E-old['rad'])/old['rad']
        assert math.isfinite(E) and E>=0 and all(map(math.isfinite,(z.real,z.imag,dm,re)))
        row[W]=dict(mid=[z.real,z.imag],rad=E,dmid=dm,relE=re,conv=inf)
    row['elapsed']=time.monotonic()-t
    return row
def main():
    p=argparse.ArgumentParser(); p.add_argument('--workers',type=int,default=3);p.add_argument('--limit',type=int,default=0);args=p.parse_args()
    assert 1<=args.workers<=3 and args.limit>=0
    jobs=all_jobs(); target=P/'full_replay.jsonl'; done={}
    if target.exists():
        for l in target.read_text().splitlines():
            row=json.loads(l); key_=idstr(row); assert key_ in jobs and key_ not in done
            done[key_]=row
    remaining=[r for k,r in jobs.items() if k not in done]
    if args.limit: remaining=remaining[:args.limit]
    print('START',len(done),'remaining scheduled',len(remaining),'workers',args.workers,flush=True)
    t=time.monotonic()
    with open(target,'a',buffering=1) as out,mp.get_context('fork').Pool(args.workers) as pool:
        for row in pool.imap_unordered(calculate,remaining,chunksize=1):
            key_=idstr(row); assert key_ not in done and key_ in jobs
            out.write(json.dumps(row,separators=(',',':'))+'\n'); out.flush()
            done[key_]=row
            if len(done)%25==0:
                os.fsync(out.fileno()); print('PROGRESS',len(done),'/',len(jobs),'elapsed',round(time.monotonic()-t,1),flush=True)
    print('DONE',len(done),'/',len(jobs),'elapsed',round(time.monotonic()-t,1),flush=True)
if __name__=='__main__': main()
