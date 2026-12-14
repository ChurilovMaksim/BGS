# A nonlocal cancellation witness for the true unmarked plateau

**BGS-TRACE-713.** Necessary distant signed contribution in the original fixed-strength map.

Work at the original fixed strength and zero character. Keep the notation
of the smooth physical midpoint formula (K7), in particular
\(x=HL^h X,\ y=HL^h Y,\ F=HLH^{-1}\), and fix \(1/3<\gamma\le
1/2-10^{-50}\). For a real symmetric mask \(\Phi\) write
\[
 R_N[\Phi]=N^{-2}\sum_{m\in I_N} w_*(m/N)
        \sum_{(X,Y)\in\mathcal C_{m+1}}
            \overline{\alpha_X}\alpha_Y\,\Phi(x,y).
\]
The inner set is the actual once-counted complementary primitive
distinct-orbit set, not the entire square or a modified flight.
For complex or nonsymmetric masks use the same linear expression;
\(R_N\) is real on real symmetric masks by transposition.

**Theorem.** For every fixed integer \(J\ge0\), \(0<\epsilon<1\)
there exist \(\delta>0\) and a single smooth real symmetric mask
\(0\le\Phi\le1\), independent of N, of product integral
\(c_\Phi\ge1-\epsilon\). Its support is contained in
\[
 \left\{(x,y):\min_{|i|,|j|\le J}
       \operatorname{dist}(F^i x,F^j y)>\delta\right\}.             \tag{F1}
\]
There is a smooth real \(f:\mathbb T^2\to[-1,1]\), \(\int f=0\),
such that for the **unmarked** physical band \(V_N=V_N(U)\),
\[
 R_N[\Phi]=c_\Phi\big(V_N-8\gamma-G_N(f)\big)
      +O_{J,\epsilon}((\log N)^{-1}),\qquad
 G_N(f)=\sum_{m\in I_N} w_*(m/N)
 |\tau_N({\rm Op}_N(f)U^m)|^2\ge0.                                \tag{F2}
\]
Constants can also depend on the fixed map and \(\gamma\). In particular:

* If \(V_N\to8/3\), then \(\limsup R_N[\Phi]\le
  -(1-\epsilon)(8\gamma-8/3)<0\). Nearly the full scalar deficit
  relative to the selected family is necessary on one smooth,
  macroscopically separated mask bounded by one.
* Conversely, if all such separated tests are \(o(1)\), or just
  \(\liminf R_N[\Phi]\ge0\) for this one, then
  \(\liminf V_N\ge8\gamma>8/3\). A proof by dismissing every smooth
  separated contribution once the bounded-lag encounters have been
  kept would therefore contradict the CUE band value.

This neither decides the sign of the physical unmarked discrepancy nor
bounds every distant hard-cut sum. The marks are on the physical
midpoints of the common undisplaced bases; (F1) does not exclude
recurrences at arbitrary lags growing with N or control the entire
trajectory at other dates.

## 1. Separate invariance of the actual signed functional

Use smooth finite tensor sums \(A(x,y)=\sum_\ell\overline{a_\ell(x)}
b_\ell(y)\) throughout. By (K7) each term of \(R_N[A]\) is its mixed
physical Gram entry minus \(8\gamma\overline{\int a_\ell}\int b_\ell\)
up to \(O_{a_\ell,b_\ell}(1/\log N)\). For any fixed integer q,
\[
 R_N[A(F^q x,y)-A(x,y)]=O_{A,q}(1/\log N),                         \tag{F3}
\]
and likewise for the other variable. To see the required precision,
fixed-time Weyl Egorov gives
\[
 \|{\rm Op}_N(a\circ F^q)-U^{-q}{\rm Op}_N(a)U^q\|_{\rm op}
 \le C_{a,q}/N.
\]
Use the exact metaplectic covariance and the single-kick commutator
estimate, iterating a fixed number of times (or the fixed-time part
of the midpoint symbol proof). In detail the finite Fourier generator
and the ordinary Weyl sine law differ from the Hamiltonian derivative
by an operator error bounded by
\(C_g N^{-2}\sum_v (1+|v|)^3|\widehat b(v)|\) on a transported smooth
symbol b, by \(|\sin u-u|\le |u|^3/6\); exact ordinary Weyls include
all aliases. Integrating the Duhamel comparison on each fixed kick
interval and applying the linear covariance gives the stated weaker
bound. Either direction follows by the inverse flight. Cyclicity makes
the conjugated trace identical. By (K13) the weighted clock-vector
difference has norm \(O_{a,q}((N\log N)^{-1/2})\); the other vector
has norm \(O_b(\sqrt{N/\log N})\). Thus the mixed difference is
\(O_{a,b,q}(1/\log N)\) without a bounded-energy assumption. Area
preservation cancels the subtraction exactly. For example, with
\(C_{a,q}\) the displayed Egorov constant and \(C(a,b)\) the (K7)
error constant, a bound for the implied constant in (F3) is
\[
 \sum_\ell\left(C(a_\ell\circ F^q,b_\ell)+C(a_\ell,b_\ell)
         +16C_{13}^2 C_{a_\ell,q}\|\widehat b_\ell\|_1\right)
\]
where \(C_{13}\) is the absolute sampling constant in (K13).
No infinite-rank mask approximation is needed.

## 2. A flattened carrier and relocation off all prescribed graphs

Put \(D=2J,\ q_a=a(2D+1),\ 0\le a\le s\), where s is a large fixed
positive integer. Define \(\Psi_a(x,y)=(F^{q_a}x,y)\), and let P be
the union of the fixed-point sets of \(F^p,\ 1\le p\le q_s+2D\).
It is finite by conjugacy to L and invariant under F.
Choose a smooth \(0\le g\le1\) equal to one on a neighborhood of P,
with mean \(b=\int g\) as small as desired, by using bumps in small
disks. Write
\[
 f=(g-b)/(1-b),\qquad \rho=b/(1-b),\qquad K(x,y)=1-f(x)f(y).
\]
Choose s large and then b small so \(\rho<1\) and
\(c=[(1+\rho)(1+1/s)]^{-1}\ge1-\epsilon\). Now f has mean zero and
range in \([-\rho,1]\); K is in \([0,1+\rho]\), has product integral 1
and vanishes near \(P\times P\).

Let \(\Gamma=\bigcup_{|t|\le D}\{x=F^t y\}\), which is symmetric
and contains every coincidence locus in (F1). The compact sets
\[
                    \Psi_a^{-1}(\Gamma\cap\operatorname{supp}K),
                       \qquad 0\le a\le s
\]
are pairwise disjoint; moreover the sets with \(a>0\) miss \(\Gamma\).
Indeed if both \(\Psi_a(x,y),\Psi_{a'}(x,y)\) lie on \(\Gamma\)
at distinct \(a,a'\), then
\(F^{q_a}x=F^t y,\ F^{q_{a'}}x=F^{t'}y\) with \(|t|,|t'|\le D\).
Thus y has period dividing a nonzero integer of absolute value
at most \(q_s+2D\). Both image pairs are in \(P\times P\), outside
the support of K. These separations persist if \(\Gamma\) inside
the displayed inverse images is replaced by a sufficiently small
closed neighborhood W, by compactness and finiteness.

Choose a smooth finite tensor sum \(0\le C\le1\) supported in W and
identically one on a neighborhood of \(\Gamma\): take finitely many
bumps \(c_\ell(x)d_\ell(y)\) with factors in \([0,1]\), supported
in product boxes inside W and equal to 1 on smaller boxes still
covering the graphs; set \(C=1-\prod_\ell(1-c_\ell d_\ell)\).
Put \(B=CK\) and
\[
 \Phi_0=c\left(K-B+\frac1s\sum_{a=1}^s B\circ\Psi_a\right),\qquad
 \Phi(x,y)=\tfrac12(\Phi_0(x,y)+\Phi_0(y,x)).
\]
Both \(K-B\) and all shifted terms vanish near \(\Gamma\), giving
(F1) by compactness. At most one shifted term can be nonzero, so
\(0\le\Phi\le1\), and area preservation gives \(c_\Phi=c\).
By (F3) and symmetry,
\(R_N[\Phi]=c R_N[K]+O_{J,\epsilon}(1/\log N)\).
Applying (K7) to the two terms of K gives (F2).

## 3. Individual separated windows

There is even a finite decomposition
\(\Phi=\sum_{\ell=1}^A a_\ell(x)b_\ell(y)\)
with smooth nonnegative factors (absorbing positive scalars), each
product supported in (F1). Indeed
\[
 K=(1+\rho)[g(x)(1-g(y))+(1-g(x))g(y)]
        +(1-\rho^2)(1-g(x))(1-g(y)).
\]
Also \(1-c_\ell d_\ell=(1-c_\ell)+c_\ell(1-d_\ell)\);
for C telescope \(1-\prod_\ell(1-c_\ell d_\ell)\) into
\(\sum_\ell c_\ell d_\ell\prod_{i<\ell}(1-c_i d_i)\).
Both C and \(1-C\) therefore have such nonnegative expansions.
Products, separate shifts and transposes preserve this property, and
nonnegativity puts every summand's support inside that of \(\Phi\).

Discard zero terms. Since their product integrals sum to \(c_\Phi\),
(F2) gives
\[
 \min_{1\le\ell\le A}
 \frac{\operatorname{Re}R_N[a_\ell(x)b_\ell(y)]}
      {(\int a_\ell)(\int b_\ell)}
 \le V_N-8\gamma+O_{J,\epsilon}(1/\log N).                          \tag{F4}
\]
Consequently if \(V_N\to8/3\), there is a **fixed** pair of
smooth nonnegative separated windows for which the liminf of this
ratio is at most \(8/3-8\gamma\). This last assertion is subsequential
by finiteness; it is not sign control at every N for a fixed rectangle.
