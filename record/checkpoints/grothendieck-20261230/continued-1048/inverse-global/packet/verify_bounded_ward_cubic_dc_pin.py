#!/usr/bin/env python3
import argparse,itertools,json,random
from fractions import Fraction as Q
from verify_native_screened_ward_loop import require


def tests():
    rng=random.Random(274); ncases=0;mix=0
    for _ in range(2500):
        d=Q(rng.randrange(1,1000),127);a=Q(rng.randrange(1,100),17)
        require(d**3*(1+3/(2*(a*d)**2))==d**3+3*d/(2*a*a),'scaled sine cubic')
        ncases+=1
    for _ in range(1200):
        n=rng.randrange(2,9);w=[Q(rng.randrange(1,15)) for j in range(n)];w=[x/sum(w) for x in w]
        ds=[Q(rng.randrange(0,20),9) for j in range(n)];mean=sum(a*b for a,b in zip(w,ds))
        if mean==0:continue
        ds=[d/mean for d in ds];m1=sum(a*b for a,b in zip(w,ds));m3=sum(a*b**3 for a,b in zip(w,ds));require(m1==1,'density setup')
        gap=sum(a*(d-1)**2*(d+2) for a,d in zip(w,ds))
        require(gap==m3-1 and ((gap>0)==any(d!=1 for d in ds)),'strict cubic Jensen exact')
        for a in map(Q,(1,2,7,10)):
            profile=sum(t*(d**3+3*d/(2*a*a)) for t,d in zip(w,ds))
            require((profile-1)/6-1/(4*a*a)==(m3-1)/6,'constant full Abel DC defect')
            mix+=1
    # Bell partition sizes for fourth-moment uniform cap.
    def parts(n):
        if n==0:yield [];return
        for p in parts(n-1):
            yield p+[[n-1]]
            for i in range(len(p)):
                q=[v[:] for v in p];q[i].append(n-1);yield q
    counts={}
    for par in parts(4): counts[len(par)]=counts.get(len(par),0)+1
    require(counts=={4:1,3:6,2:7,1:1},'fourth label partition count')
    return {'scaling':ncases,'density_dc_widths':mix,'fourth_partition_counts':counts}

def adverse(mode):
    if mode=='bad-d-scaling':d=Q(2);a=Q(1);require(d**3*(1+3/(2*(a*d)**2))==d**3+3*d*d/(2*a*a),'wrong density factor')
    elif mode=='bad-dc-drop':require((Q(1,2)*0+Q(1,2)*2**3-1)/6==0,'unit mean mixture has positive cubic DC defect')
    else: raise ValueError(mode)

def main():
    a=argparse.ArgumentParser();a.add_argument('--adverse',choices=['bad-d-scaling','bad-dc-drop']);args=a.parse_args()
    if args.adverse:adverse(args.adverse);raise RuntimeError('invalid implementation did not fail')
    print(json.dumps(tests(),sort_keys=True,indent=2))
if __name__=='__main__':main()
