#!/usr/bin/env python3
"""Original four-variable count and independent inverse/coset controls."""
import argparse,re
from collections import Counter
from itertools import product
from pathlib import Path
P=53
def req(ok,msg):
    if not ok: raise RuntimeError(msg)
def main():
    ap=argparse.ArgumentParser();ap.add_argument('lean',type=Path);args=ap.parse_args()
    source=args.lean.read_text()
    H={pow(10,k,P) for k in range(13)}
    coords=range(2,P)
    pairs=list(product(coords,repeat=2))
    inv=[0]+[pow(x,-1,P) for x in range(1,P)]
    def key(x,y):
        return (x*inv[y]%P,(x-1)*inv[y-1]%P)
    def recover(u,v):
        y=(1-v)*inv[(u-v)%P]%P
        return u*y%P,y
    c=Counter(key(*p) for p in pairs)
    req(c[(1,1)]==51,'diagonal')
    off=[p for p in pairs if p[0]!=p[1]]
    req(all(recover(*key(*p))==p for p in off),'inverse')
    req(set(key(*p) for p in off)==set(off),'offdiag image')
    req(len(c)==2551 and set(c.values())=={1,51},'multiplicities')
    prodOK=lambda u,v: (u*v)%P in H
    dist=sum(a*b for (u,v),a in c.items() for (w,z),b in c.items() if prodOK(u,w) and prodOK(v,z))
    # The original coupled constraints, not the key-reduced expression.
    direct=0
    for x,y in pairs:
        for a,b in pairs:
            t1=x*a*inv[y*b%P]%P
            if t1 in H and (x-1)*(a-1)*inv[(y-1)*(b-1)%P]%P in H:
                direct+=1
    req(direct==dist==423879,'V4 agreement')
    cls=[4]+[next(i%4 for i in range(52) if pow(2,i,P)==x) for x in range(1,P)]
    req(all(prodOK(x,y)==((cls[x]+cls[y])%4==0) for x in range(1,P) for y in range(1,P)),'coset law')
    req(all(sum(prodOK(x,y) for y in coords)==(12 if cls[x]==0 else 13) for x in range(1,P)),'coset sizes')
    m=re.search(r'private def classOf .*?#\[([\d,]+)\]',source)
    if m:
        req(list(map(int,m[1].split(',')))==cls,'Lean coset table')
        rows=[]
        def count(x,y):
            s=lambda x:12 if cls[x]==0 else 13
            return (51 if cls[x]==cls[y]==0 else 0)+s(x)*s(y)-(s(x) if cls[x]==cls[y] else 0)
        for x in coords: rows.append(sum(count(x,y) for y in coords if x!=y))
        m=re.search(r'private def totalTable : List Nat := \[([\d,]+)\]',source)
        req(m is not None and rows==list(map(int,m[1].split(','))),'Lean row totals table')
        req(count(1,1)==183 and 51*count(1,1)+sum(rows)==direct,'coset count')
    print('PASS 51 diagonal keys; 2550 offdiag keys with exact inverse; original count=distribution=423879; four coset classes and 52 row cardinalities exact'+('; Lean coset/total tables exact' if m else ''))
if __name__=='__main__':main()
