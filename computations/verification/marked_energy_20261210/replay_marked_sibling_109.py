#!/usr/bin/env python3
"""Replay prior unmarked sign certificates, then transfer exact margins to marked full window.
Pass --verification-dir only when this file is outside the repository verification folder.
"""
import argparse,contextlib,hashlib,io,json,runpy
from fractions import Fraction as Q
from pathlib import Path
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--verification-dir",type=Path,default=Path(__file__).resolve().parents[1])
    args=parser.parse_args();d=args.verification_dir
    names=['heis_physical_sibling_109_replay_20261203.py',
           'heis_physical_first_four_ternary_layers_109_replay_20261203.py']
    with contextlib.redirect_stdout(io.StringIO()):
        side,mid=(runpy.run_path(str(d/name)) for name in names)
    tau=Q(1,10**80);piup=Q(355,113);delta=106*tau**2
    unmarked=[side['low']-1,mid['X'],side['right']]
    bounds=[Q(120574,100),-Q(2455,100000),Q(26239,10000)]
    rows=[]
    for i,offset in enumerate((-2,0,2)):
        n=3**109+offset
        e=(piup*Q(7491,1000))**2*n*tau*tau+piup**2*Q(51871,1000)*tau
        err=2*e+n*((1-delta)**-2-1)
        if not (0<err<Q(11,10**78)):raise ArithmeticError("score error")
        if not (unmarked[i]+err<bounds[i] if offset==0 else unmarked[i]-err>bounds[i]):
            raise ArithmeticError("certified sign margin lost")
        rows.append(dict(N=str(n),bound_type="strict_upper" if offset==0 else "strict_lower",
                         normalized_signed_marked_score=str(bounds[i]),score_error_below="1.1e-77"))
    return dict(rows=rows,unmarked_replays=[dict(file=name,sha256=hashlib.sha256((d/name).read_bytes()).hexdigest()) for name in names],
                self_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                exclusions=["three finite dimensions","no direct huge matrix diagonalization",
                            "unmarked inputs are prior exact certificates","no limiting law"])
if __name__=="__main__":print(json.dumps(main(),sort_keys=True))
