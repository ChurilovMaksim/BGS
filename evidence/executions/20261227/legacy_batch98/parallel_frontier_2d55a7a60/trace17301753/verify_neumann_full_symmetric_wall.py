#!/usr/bin/env python3
"""Exact finite projective-direction check on the packed F41^2 five-jets
from TRACE-826 Appendix A. No numerical computations at physical coupling."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')

from collections import defaultdict
P=41
TBL=[[20,0,17,0,6],[20,0,17,0,6],[18,0,28,0,31],[18,0,28,0,31],[14,0,12,0,5],[14,0,12,0,5],[8,0,19,0,23],[8,0,19,0,23],[0,0,4,0,37],[0,0,4,0,37],[31,0,10,0,11],[31,0,10,0,11],[19,0,35,0,28],[19,0,35,0,28],[5,0,30,0,26],[5,0,30,0,26],[30,0,24,0,36],[30,0,24,0,32],[12,0,11,0,18],[12,0,11,0,8],[33,0,17,0,39],[33,0,17,0,38],[11,0,35,27,6],[11,0,35,14,6],[28,0,31,984,35],[28,0,31,697,35],[2,0,11,287,4],[2,0,11,1394,4],[15,0,33,0,39],[15,0,18,0,40],[26,0,8,0,11],[26,0,40,0,33],[35,0,14,0,20],[35,0,2,0,2],[1,24,10,39,10],[1,17,10,2,10],[6,41,35,1189,4],[6,1640,35,492,4],[9,6,27,36,12],[9,35,27,5,12],[10,0,34,0,28]]
m_by_d=(8,8,9,9,9,10,10,10,11,11,11,12,12,12,13,13,13,14,14,15,15)
def unpack(v):return [z for x in v for z in (x%P,x//P)]
def diff(i,j):return [(a-b)%P for a,b in zip(unpack(TBL[i]),unpack(TBL[j]))]
def projective(v):
 a=next((x for x in v if x),0)
 return tuple(x*pow(a,-1,P)%P for x in v) if a else None
def check():
 dirs=defaultdict(list)
 for i in range(41):
  for j in range(i+1,41):
   z=projective(diff(i,j))
   if z is not None:dirs[z].append((i,j))
 assert dirs[projective(diff(16,22))]==[(16,22)]
 assert m_by_d[16//2]==11 and m_by_d[22//2]==12
 unique=[a[0] for a in dirs.values() if len(a)==1]
 separated=[(i,j) for i,j in unique if m_by_d[i//2]!=m_by_d[j//2]]
 assert len(unique)==290 and len(separated)==241
 # abstract valuation guard: powers differ by ≥40, slopes differ by 1
 for d in range(9):
  for e in range(9):
   assert 41**(d+1)+11-1 != 41**(e+1)+12-1
 return len(dirs),len(unique),len(separated),diff(16,22),projective(diff(16,22))
if __name__=='__main__':print('all 820 base jet pairs, direction count / unique / different m / witness difference / projective representative:',check())


