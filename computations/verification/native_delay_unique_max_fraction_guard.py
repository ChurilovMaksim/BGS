from fractions import Fraction as F

def need(ok, what):
    if not ok:
        raise ArithmeticError(what)

def cos_bracket(t):
    # For 0 <= t <= 9/4 the terms from degree 2 onward decrease;
    # truncate through degrees 18 and 20 for lower and upper bounds.
    term = F(1)
    val = F(1)
    lo = None
    for j in range(1, 11):
        term *= -t*t/F((2*j-1)*(2*j))
        val += term
        if j == 9:
            lo = val
    return lo, val

def atan_bracket(t):
    val = sum((-1)**j*t**(2*j+1)/F(2*j+1) for j in range(24))
    return val, val+t**49/49

def main():
    pl, ph = map(F, ("3.1415926", "3.1415927"))
    al, ah = atan_bracket(F(1,5))
    bl, bh = atan_bracket(F(1,239))
    need(pl < 16*al-4*bh < 16*ah-4*bl < ph, "Machin pi enclosure")

    Cmin, Cp, Cpp = map(F, (".78", ".14", ".16"))
    test = F(".92")+F(".02")*(1-(ph/7)**2/2)
    need(test > F(".93798"), "test at 6pi/7")
    need((F(".94")-F(".93798"))/Cmin < F(".003"), "global rail guard")
    need(1-cos_bracket(F(".08"))[1] > F(".003"), "rail distance guard")
    need(ph/14+F(".012") < F(".24"), "low center cosine guard")
    need(F(".92")+F(".02")*F(".24") < test, "low center exclusion")
    curv = F(".02")-49*(1-F(".08")**2/2)*Cmin+2*F(".56")*Cp+F(".003")*Cpp
    need(curv < -37 and F(".01")/37 < F(".0003"), "strict curvature and shift")

    # G'(6pi/7) = .02 sin(pi/7), sin t < t.
    need(F(".02")*ph/7 < F(".01"), "positive rail upper derivative")
    ul, uh = 6*pl/7, 6*ph/7+F(".0003")
    vl, vh = map(F, ("2.2142", "2.2144"))
    need(cos_bracket(vl)[0] > -F(3,5) > cos_bracket(vh)[1],
         "unique p maximizer phase enclosure")
    # Actual S^-1=(3,-4;-2,3), S^-2=(17,-24;-12,17).
    q1l,q1h=3*ul-4*vh,3*uh-4*vl
    q2l,q2h=17*ul-24*vh+2*pl,17*uh-24*vl+2*ph
    need(F("-.780") < q1l <= q1h < F("-.777"), "first bare p-q leg")
    need(F("-1.086") < q2l <= q2h < F("-1.074"), "second bare p-q leg")
    t1l,t1h=7*q1l+2*pl,7*q1h+2*ph
    t2l,t2h=-7*q2h-2*ph,-7*q2l-2*pl
    need(0<t1l<=t1h and t1h*t1h<2 and t1l-t1l**3/6>F(".72"), "first sine")
    need(0<t2l<=t2h and t2h*t2h<2 and t2l-t2l**3/6>F(".9"), "second sine")
    need(7*F(".72")*F(".76")-F(".28") > F("3.5"), "first g_u guard")
    need(7*F(".9")*F(".76")-F(".28") > F("4.5"), "second g_u guard")
    # Symbolic determinant coefficients in (a,b) and (c,d).
    # Row (a,b) S^-1=(3a-2b,-4a+3b).
    # Row (c,d) S^-2=(17c-12d,-24c+17d).
    coeff=(3*(-24)-(-4)*17,3*17-(-4)*(-12),
           (-2)*(-24)-3*17,(-2)*17-3*(-12))
    need(coeff == (-4,3,-3,2), "determinant algebra")
    det_lower = 4*F("3.5")*F("4.5")-6*F("7.42")*F(".04")-2*F(".04")**2
    need(det_lower > 61, "bare determinant lower margin")
    need(10**20*F(2)*ph*F(1,10**80)<1, "fixed-pin perturbation budget")
    print(f"PASS curvature<{float(curv):.9f}; "
          f"bare determinant>{float(det_lower):.9f}; max/delay guards")

if __name__ == "__main__":
    main()
