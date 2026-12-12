#!/usr/bin/env python3
"""Finite symbolic model: exact anchored positive periodic weights."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product
from math import prod
import json

p0 = (9,2,4,10)
def w(x,y,z):
    return p0[2*y+z] if x==0 else 13-p0[2*y+z]


def anchored(m, marks):
    ans = 0
    for a,b in product(range(2),repeat=2):
        layer={(a,b):1}  # fixed two-symbol future at m
        for t in reversed(range(m)):
            new={}
            for (y,z),mass in layer.items():
                for x in range(2):
                    if (t in marks and x!=marks[t]) or (t==0 and x!=a) or (t==1 and x!=b):
                        continue
                    new[x,y]=new.get((x,y),0)+mass*w(x,y,z)
            layer=new
        ans+=sum(layer.values())
    return ans


def main():
    test_words=tests=0
    for m in range(4,13):
        rows=[(v,prod(w(v[i],v[(i+1)%m],v[(i+2)%m]) for i in range(m))) for v in product(range(2),repeat=m)]
        for j in range(2,m-1):
            for mark in product(range(2),repeat=4):
                marks=dict(zip((0,1,j,j+1),mark))
                assert anchored(m,marks)==sum(p for v,p in rows if all(v[i]==x for i,x in marks.items()))
                tests+=1
                test_words+=len(rows)
    print(json.dumps(dict(marked_block_tests=tests,brute_force_periodic_word_visits=test_words,
                          scope='Order-two symbolic example; anchored vs direct exact periodic weights only.'),indent=2))

if __name__=='__main__':
    main()
