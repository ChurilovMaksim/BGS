#!/usr/bin/env python3
"""Outward exterior and swept-side certificate for the exact original weighted sum.
Python standard library only. Run without -O: assertions certify acceptance.
"""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
import math,functools,sys,time
Q=1<<46
class I:
 __slots__=('l','h')
 def __init__(s,l,h):s.l=l;s.h=h
 def __add__(a,b):return I(a.l+b.l,a.h+b.h)
 def __sub__(a,b):return I(a.l-b.h,a.h-b.l)
 def __neg__(a):return I(-a.h,-a.l)
 def __mul__(a,b):
  v=(a.l*b.l,a.h*b.h,a.l*b.h,a.h*b.l);return I(min(v)//Q,-((-max(v))//Q))
 def __truediv__(a,b):
  assert b.l>0
  return a*I(Q*Q//b.h,-((-Q*Q)//b.l))
 def sc(a,k):
  return I(a.l*k,a.h*k) if k>=0 else I(a.h*k,a.l*k)
 def div(a,k):return I(a.l//k,-((-a.h)//k))
 def sq(a):
  low=0 if a.l<=0<=a.h else min(a.l*a.l,a.h*a.h);high=max(a.l*a.l,a.h*a.h);return I(low//Q,-((-high)//Q))
 def sqrt(a):
  assert a.l>=0
  return I(math.isqrt(Q*a.l),math.isqrt(Q*a.h)+1)
def rat(a,b=1):return I(a*Q//b,-((-a*Q)//b))
one=rat(1); two=rat(2); c19=rat(19,100); threshold=rat(11725,10000)
# e^(-.19) using Taylor remainder <1/Q; also sin/cos same at bounded y.
def taylor(x,typ,K):
 t=one;u=rat(0)
 for n in range(K+1):
  sg= ((1,-1)[n%2] if typ=='expneg' else ((1,0,-1,0) if typ=='cos' else (0,1,0,-1))[n%4])
  if sg:u=u+t.sc(sg)
  t=(t*x).div(n+1)
 return I(u.l-1,u.h+1)
E=taylor(c19,'expneg',14)
@functools.lru_cache(None)
def logp(v):
 x=I(v,v);a=(x-one)/(x+one);s=a.sq();f=a;total=rat(0)
 for j in range(65):
  total=total+f.div(2*j+1);f=f*s
 return I(2*total.l-1,2*total.h+1)
@functools.lru_cache(None)
def ab(a):
 if 5*a<=2*Q:return c19,I(a,a)*E
 x=I(a,a);v=rat(1,5)+x.sc(2);lg=I(logp(v.l).l,logp(v.h).h)
 return c19+lg,(x*E)/v
@functools.lru_cache(None)
def trigpoint(v):
 x=I(v,v);return taylor(x,'sin',60),taylor(x,'cos',60)
@functools.lru_cache(None)
def tri(lo,hi):
 m=(lo+hi)//2;r=max(m-lo,hi-m);s,c=trigpoint(m)
 return I(max(-Q,s.l-r),min(Q,s.h+r)),I(max(-Q,c.l-r),min(Q,c.h+r))
from fractions import Fraction as F
import bisect
TABLE=[(0, 45000), (2, 45000), (4, 45000), (6, 45000), (8, 45000), (10, 45000), (12, 45000), (14, 45000), (16, 45000), (18, 45000), (20, 45000), (22, 45000), (24, 45000), (26, 45000), (28, 45000), (30, 51548), (32, 77547), (34, 104719), (36, 132244), (38, 159719), (40, 186913), (42, 213643), (44, 239839), (46, 265425), (48, 290423), (50, 314788), (52, 338567), (54, 361710), (56, 384257), (58, 406239), (60, 427681), (62, 448605), (64, 469028), (66, 490669), (68, 508418), (70, 538266), (72, 553697), (74, 583087), (76, 599109), (78, 621735), (80, 643566), (82, 656990), (84, 684806), (86, 700002), (88, 715579), (90, 741119), (92, 754361), (94, 768330), (96, 792018), (98, 807037), (100, 817929), (102, 828269), (104, 840227), (106, 851704), (108, 862712), (110, 873230), (112, 886038), (114, 900003), (116, 914653), (118, 929975), (120, 940231), (122, 948404), (124, 958626), (126, 976106), (128, 989590), (130, 996210), (132, 1010256), (134, 1026965), (136, 1032602), (138, 1047861), (140, 1061120), (142, 1073154), (144, 1085046), (146, 1096799), (148, 1108414), (150, 1119895), (152, 1131242), (154, 1142459), (156, 1153548), (158, 1164510), (160, 1175347), (161, 1180720), (162, 1186063), (163, 1191376), (164, 1193407), (165, 1198407), (166, 1203407), (167, 1208407), (168, 1213407), (169, 1218407), (170, 1223407), (171, 1228407), (172, 1233407), (173, 1238407), (174, 1243407), (175, 1248407), (176, 1253407), (177, 1258407), (178, 1263407), (179, 1268407), (180, 1273407), (181, 1278407), (182, 1283951), (183, 1288334), (184, 1292689), (185, 1297015), (186, 1301314), (188, 1309828), (190, 1318235), (192, 1326537), (194, 1334736), (196, 1342835), (198, 1350835), (200, 1358740), (202, 1366551), (204, 1374270), (206, 1381900), (208, 1389441), (210, 1397514), (212, 1405983), (214, 1414370), (216, 1422667), (218, 1437653), (220, 1444669), (222, 1449170), (224, 1454884), (226, 1469299), (228, 1477645), (230, 1482434), (232, 1486923), (234, 1498235), (236, 1510923), (238, 1516027), (240, 1520893), (242, 1525510), (244, 1537726), (246, 1549598), (248, 1554821), (250, 1559850), (252, 1564678), (254, 1573439), (256, 1585935), (258, 1593728), (260, 1598955), (262, 1604024), (264, 1608932), (266, 1617372), (268, 1629167), (270, 1637797), (272, 1644701), (274, 1648878), (276, 1652823), (278, 1656743), (280, 1660640), (282, 1665829), (284, 1672692), (286, 1679468), (288, 1686162), (290, 1692776), (292, 1699312), (294, 1705773), (296, 1712162), (298, 1718480), (300, 1724729), (302, 1730912), (304, 1736024), (306, 1739592), (308, 1743139), (310, 1746667), (312, 1750176), (314, 1754931), (316, 1761046), (318, 1767095), (320, 1773081), (322, 1779004), (324, 1784868), (326, 1790673), (328, 1796421), (330, 1802114), (332, 1807753), (334, 1813339), (336, 1818873), (338, 1824357), (340, 1829003), (342, 1832206), (344, 1835393), (346, 1838564), (348, 1841720), (350, 1844861), (352, 1850181), (354, 1855588), (356, 1860945), (358, 1866254), (360, 1871517), (362, 1876733), (364, 1881905), (366, 1887033), (368, 1892118), (370, 1897162), (372, 1902164), (374, 1907126), (376, 1912049), (378, 1916933), (380, 1921779), (382, 1926053), (384, 1928917), (386, 1931768), (388, 1934607), (390, 1937434), (392, 1940248), (394, 1943667), (396, 1948475), (398, 1953245), (400, 1957979), (408, 1976558), (416, 1994601), (424, 2012145), (432, 2028386), (440, 2038511), (448, 2051769), (456, 2068355), (464, 2084523), (472, 2100297), (480, 2115702), (488, 2130756), (496, 2140933), (504, 2149822), (512, 2164306), (520, 2178722), (528, 2192831), (536, 2206649), (544, 2220190), (552, 2233467), (560, 2246134), (568, 2254044), (576, 2261938), (584, 2274777), (592, 2287377), (600, 2299748), (608, 2311901), (616, 2323844), (624, 2335585), (632, 2347132), (640, 2358493), (648, 2367150), (656, 2374041), (664, 2382140), (672, 2393223), (680, 2404133), (688, 2414875), (696, 2425457), (704, 2435883), (712, 2446159), (720, 2456289), (728, 2466278), (736, 2476131), (744, 2485850), (752, 2492112), (760, 2498097), (768, 2505246), (776, 2514797), (784, 2524222), (792, 2533525), (800, 2542711)]
knots=tuple(F(a,100) for a,j in TABLE)
xs=tuple(k/2+F(373406905265,10**12) if F(164,100)<=k<=F(181,100) else F(j,10**6) for k,(a,j) in zip(knots,TABLE))
assert all(a<=b for a,b in zip(xs,xs[1:]))  # branch ranges for x(a)
@functools.lru_cache(None)
def xpoint(v):
 a=F(v,Q);j=bisect.bisect_right(knots,a)
 if j==0:x=xs[0]
 elif j==len(xs):x=xs[-1]
 else:x=xs[j-1]+(xs[j]-xs[j-1])*(a-knots[j-1])/(knots[j]-knots[j-1])
 return rat(x.numerator,x.denominator)
@functools.lru_cache(None)
def data(a,b):
 x=I(xpoint(a).l,xpoint(b).h)
 inside_shift = a<=rat(188,100).h and b>=rat(160,100).l
 eps=rat(1,10**7).h if inside_shift else 0
 x=I(x.l-eps,x.h+eps)
 e=I(taylor(I(x.h,x.h),'expneg',36).l,taylor(I(x.l,x.l),'expneg',36).h)
 A=I(a,b)
 up=(A-rat(1))/rat(4,10)
 dn=(rat(27,10)-A)/rat(55,100)
 eta=I(max(0,min(Q,up.l,dn.l)),max(0,min(Q,up.h,dn.h)))*rat(397416710894,10**12)
 return x,e,I(eta.l-eps,eta.h+eps)
def ainside(A,y,k):
 return (A.l>=rat(1665,1000).h and A.h<=rat(1790,1000).l and
         y.l>=rat(237,100).h and y.h<=rat(2485,1000).l and k.l>=rat(99,100).h)
def bound(A,y,k):
 x,e,eta=data(A.l,A.h)
 sn,co=tri(y.l,y.h); inv=k.sc(4)/(x.sq()+y.sq()); ba=A*e; be=eta*e
 b0=ba*co+be*sn;b1=be*co-ba*sn
 R=one+inv*(b0*x+b1*y)
 R0=one+inv*ba*(co*x-sn*y)
 if min(R.l,R0.l)<=0:return None
 if ainside(A,y,k):return 0
 J=inv*(b1*x-b0*y)
 mod=(R.sq()+J.sq()).sqrt();H=((mod+R).div(2)).sqrt()
 G=x.sc(2)-A+b0*(one-H/mod)-b1*J/(H*mod).sc(2)
 return G.h if G.h<threshold.l else None
def check_sides(A):
 x,e,eta=data(A.l,A.h)
 ba=A*e;be=eta*e
 b=(ba.sq()+be.sq()).sqrt()
 Rmin=one-b*rat(4,5)
 assert Rmin.l>0
 outer=x.sc(2)-A+b*(one/Rmin.sqrt()-one)
 # y=0; along all intervening homotopy values of eta, inverse-root real part
 # is decreasing with k and eta, and the imaginary-cross contribution is nonpositive.
 R=one+ba.sc(4)/x; J=be.sc(4)/x
 mod=(R.sq()+J.sq()).sqrt();H=((mod+R).div(2)).sqrt()
 side=x.sc(2)-A+ba*(one-H/mod)
 return max(outer.h,side.h,(x.sc(2)-A).h)
def solve(aa,bb):
 A=I(aa,bb)
 # Subdivide A first to certify all y=0/gamma sides and |y|>=8 tails.
 todo=[A];worst=0
 while todo:
  a=todo.pop();p=check_sides(a)
  if p<threshold.l:worst=max(worst,p);continue
  if a.h-a.l<=2:raise Exception('side fails',a.l/Q,a.h/Q,p/Q)
  mid=(a.l+a.h)//2
  todo.extend([I(a.l,mid),I(mid,a.h)])
 stack=[(A,I(0,8*Q),I(0,Q),0)];n=0;ok=0;maxd=0
 while stack:
  a,y,k,d=stack.pop();n+=1
  g=bound(a,y,k)
  if g is not None:
   worst=max(worst,g);ok+=1; maxd=max(maxd,d);continue
  if d>=68:raise Exception('depth',[(z.l/Q,z.h/Q) for z in [a,y,k]])
  arr=[a,y,k]; i=max(range(3),key=lambda j:(arr[j].h-arr[j].l)*[3,1,1.2][j]); z=arr[i];mid=(z.l+z.h)//2
  for x0 in [I(z.l,mid),I(mid,z.h)]:
   aa=arr[:];aa[i]=x0;stack.append((*aa,d+1))
 return n,ok,maxd,worst
if __name__=='__main__':
 import multiprocessing as mp
 # Partition the A parameter without gaps. Interpolation is global continuous.
 cuts=sorted(set([F(0),F(8),F(1),F(14,10),F(215,100),F(270,100),F(1665,1000),F(1790,1000),*knots]))
 seg=[(rat(a.numerator,a.denominator).l,rat(b.numerator,b.denominator).h) for a,b in zip(cuts[:-1],cuts[1:])]
 now=time.time()
 with mp.Pool(4) as pool:
  out=pool.starmap(solve,seg)
 print('A cells',len(out),'interval nodes',sum(v[0] for v in out),
       'checked leaves',sum(v[1] for v in out),'max depth',max(v[2] for v in out),
       'largest directed G upper',max(v[3] for v in out)/Q,'elapsed',time.time()-now)
