from fractions import Fraction as F

def check(p):
    if not p:
        raise AssertionError('exact effective aperture finite guard')

count=0
for k in range(129):
    g=F(k,128); d=g/(2-g)
    check(g/2<=d<=g);count+=1
    check((k not in (0,128)) or d==g);count+=1
    # Uniformly convergent polynomial functional calculus, valid at both endpoints.
    x=g/2; part=F(0)
    for m in range(1,17):
        part+=x**m
        check(d-part==x**(m+1)/(1-x));count+=1
        check(F(0)<=d-part<=F(1,2**m));count+=1
    for j in range(65):
        h=F(j,64);e=h/(2-h)
        check(d-e==2*(g-h)/((2-g)*(2-h)));count+=1
        check(abs(d-e)<=2*abs(g-h));count+=1
print('PASS',count)
