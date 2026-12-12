# Exact harmonic expansion for the unpadded three-cycle kernel

**BGS-TRACE-644**. Independently reviewed analytic source.

This computes the local area-law kernel, once the canonical three-cycle
relinking reduction fixes its phase. It does not by itself prove a
global approximation by those relinkings.

Let \(D=\{(u_1,u_2): |u_1|,|u_2|,|u_1-u_2|\le1\}\) and
\(Q(u,v)=(u_1-u_2)v_1+u_2v_2\), the cyclic bilinear form with the
third coordinate fixed to zero, up to reversing orientation.
Set \(\mathcal A(x)=\int_D\int_D\cos(x Q(u,v))du\,dv\).
Then
\[
 \Phi(x)=\sum_{n\ge1}\frac{(-1)^{n+1}H_{2n}x^{2n}}{2n(2n)!},
 \qquad
 \mathcal A(x)=\frac{24}{x^2}\Phi(x),                            \tag{HX1}
\]
with continuity at zero. In particular for the outgoing wall shell
\(qD\setminus D\) in \(u\), the integral is
\(q^2\mathcal A(qx)-\mathcal A(x)
 =24(\Phi(qx)-\Phi(x))/x^2\).

To derive HX1, map \(u\) to \((a,b)=(u_1-u_2,u_2)\). The resulting
hexagon \(|a|,|b|,|a+b|\le1\) is the polar of \(D\). The transformation
\((a,b)\mapsto(-b,a+b)\) permutes its six unit simplices and its dual
preserves the \(v\)-domain and the phase. It suffices to integrate
one simplex \(a,b\ge0,\ a+b\le1\) and multiply by six. For even \(k\)
on this simplex the integral of the \(k\)-th power of the phase is
\(\frac{k!}{(k+2)!}\sum_{j=0}^k v_1^j v_2^{k-j}\).
The two same-sign quadrants of \(D\) are squares, contributing
\(4H_{k+1}/(k+2)\) to the integral of this sum before that factor.
The other two are opposite simplices. In their positive magnitudes
\(r,s\), the polynomial is
\((r^{k+1}+s^{k+1})/(r+s)\). Substituting \(r+s=z\) gives
contribution \(4/(k+2)^2\); the sum of all four contributions is
\(4H_{k+2}/(k+2)\).
Odd moments vanish by symmetry. Summing the cosine powers proves HX1
directly, including its normalization \(\mathcal A(0)=9\).

In the bare area gauge let \(c=2\sqrt2\), \(q=3+2\sqrt2\), \(x=2\pi c R^2\).
The scaled local shell factor is therefore
\[
 F_3(R)=\frac6{\pi^2}[\Phi(qx)-\Phi(x)].
\]
At the genuine choice \(R=1\), the exact rational replay encloses
\(F_3\) in \((-0.078138465,-0.078138463)\).
The proof uses Machin bounds for \(\pi\), integer bounds for \(\sqrt2\),
and a directed alternating remainder after term 200. This is safe
at \(qx<105\). Sensitivity in \(x\) is bounded by the identity
\(\Phi'(x)=(\sin x\,\mathrm{Si}(x)-\cos x\,\mathrm{Cin}(x))/x\),
whose absolute value is at most 2 by
\(|\sin v|\le v\), \(1-\cos v\le v\). The identity follows by power
series (or one integration by parts). Hence the local sign is
stable to the tiny fixed-coupling perturbations of the adopted
chart parameters. Applicability of the kernel to the naturally
once-counted set still requires its separate shadowing, transfer and
relative exclusion estimates.

For the two-cycle in the same **cut-date** convention, the end of
the incoming arc is the previous clock. Its hit followed by a miss
at the cut places the unstable increment in
\(R<|u|\le qR\); the stable hit at the outgoing start requires
\(|v|\le R\). Thus
\[
  F_2(R)=\frac2\pi\bigl[\operatorname{Si}(qx)-\operatorname{Si}(x)\bigr].
\]
The direct rational replay gives the strict bare enclosures at \(R=1\)
\[
 .02121217325193251235<F_2<.02121217325193251236,\qquad
 -.07813846336531137733<F_3<-.07813846336531137732 .
\]
An earlier wall convention with an incoming hit at the cut and miss
one clock later would instead give a shell inside \(D\) and a different
coefficient. The above bounds are for the unpadded cut-date convention
only. A small fixed physical perturbation can be allowed in these
inequalities only after adding the proved perturbation error.
