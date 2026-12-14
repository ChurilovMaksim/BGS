# Two-sided scalar transfer to an almost-full separated mask

**BGS-TRACE-716.** Two-sided scalar transfer on the literal fixed map.

Use (K1)–(K13), (L3)–(L9) and the notation of (F1)–(F3). All
statements concern the literal kick and the actual complementary pairs,
without bounded-energy or sign hypotheses. Write \(L_N=\log N\).
Take integers \(J,s\ge1\), possibly depending on N, with
\[
  D=2J,\quad q_a=a(2D+1),\ 0\le a\le s,\quad M=q_s+2D,\qquad
  B=8^M\le L_N^{1/8}.
\]
There are smooth real symmetric masks \(0\le\Phi_N\le1\) whose support
satisfies
\[
 \min_{|i|,|j|\le J}d(F^i x,F^j y)>
             N^{-1/4}L_N^{-9/8}/4,
\]
such that, writing \(c_\Phi=\iint\Phi_N\),
\[
 \boxed{\quad
 c_\Phi=\frac{1-O(BN^{-1/2}L_N^{-1/4})}{1+1/s},\qquad
 c_\Phi^{-1} R_N[\Phi_N]=V_N-8\gamma+O(L_N^{-1/4}).
 \quad}                                                            \tag{T2}
\]
The bound is uniform for these J,s. Both can grow; for example take
\(J=s=\lfloor\sqrt{\log_8 L_N/64}\rfloor\) eventually. Then
\(c_\Phi\to1\), but the factor \(c_\Phi^{-1}\) in T2 is retained:
\(V_N\) need not be bounded. In contrast with the one-sided estimate
(L2), this transports the **entire** scalar difference to a separated
mask, at shorter lags and smaller separation. It does not evaluate that
difference or assert a bound for an unweighted hard cut.

## 1. The exceptional periodic bump has negligible actual clock energy

Let P be the union of period sets through M, of cardinal \(O(B)\).
Set
\[
       r=N^{-1/4}L_N^{-1/8},\qquad \eta=N^{-1/4}L_N^{-1}.
\]
Take \(0\le h\le1\) smooth, equal to one on the r-neighborhood of P,
zero outside the \(3r\)-neighborhood, by convolving the indicator of
the \(2r\)-neighborhood with a probability bump of radius \(r/2\).
Use \(g=h^2,\ b=\int g=O(B r^2),\ f=(g-b)/(1-b)\).
For \(a=h,g,f\), every fixed integer \(j\ge0\), and \(|t|\le D\),
\[
 \|a\circ F^{-t}\|_{H^j}\le C_j B^{j+1/2} r^{1-j},\qquad
 \sum_v(1+|v|_1)^u|\widehat{a\circ F^{-t}}(v)|
                 \le C_{u,j} B^{j+1/2} r^{-u}\quad(0\le u<j-1).   \tag{T3}
\]
For \(t=0\) replace \(B^{j+1/2}\) by \(B^{1/2}\). Indeed
the nonconstant parts have support of area \(O(Br^2)\), derivatives
of order i bounded by \(C_i r^{-i}\) before composition, and
\(\|D^i F^{-t}\|\le C_i8^{i|t|}\) for \(i\ge1\) by the composition
recurrence of J6. Area is preserved. The constant in f is harmless.
For the second bound use Cauchy with weight \((1+r|v|_1)^j\);
the weighted square norm is \(O_j(B^{2j+1}r^2)\) by the first
bound, and the sum of \((1+|v|_1)^{2u}(1+r|v|_1)^{-2j}\)
is \(O_{u,j}(r^{-2-2u})\).

In the notation \(g^\flat=g\circ H\), the single-mode proof of (L7)
gives
\[
               \|C_N g^\flat-{\rm Op}_N(g)\|_\tau
                                  \ll B^{1/2}r^{-2}/N.              \tag{T4}
\]
Here and below the same estimate holds in every fibre. In detail the
low modes \(|v|_1\le\sqrt N\) use the bound \(C(1+|v|_1)^2/N\)
of (K12) and (L7), then (T3). Above this cutoff use (L4)'s direct
\(C(1+|v|_1)^{3/2}\) and (T3) with \(u=8,\ j=10\) to bound the tail by
\(C\sqrt B\, N^{-13/4} r^{-8}\), smaller than the right side.
Thus the integer scalar \(c_N(f^\flat)\) is \(O(B^{1/2}r^{-2}/N)\)
by integrated trace and the same estimate for f.

The ordinary Weyl square has the stronger positivity estimate
\[
        \|{\rm Op}_N(g)-{\rm Op}_N(h)^2\|_{\rm op}
                \le C N^{-2}\Big(\sum_v |v|_1^2|\widehat h(v)|\Big)^2
                \ll B N^{-2}r^{-4}.
\]
Indeed symmetrizing the two frequencies of h in the exact Weyl law
replaces the phase by \(\cos(\pi\sigma(v,w)/N)\). This holds with
all aliases. The square is positive since h is real, and has normalized
trace \(O(B r^2)\): by (J6), \(\|{\rm Op}_N(h)\|_\tau\ll
\|h\|_2+N^{-2}\|h\|_{H^2}\ll\sqrt B\,r\).
Since \(N^{-2}r^{-4}=o(r^2)\), for every integer l
\[
            |\tau_N({\rm Op}_N(g)U^l)|\ll B r^2 .
\]
This is also true for f. Hence the ordinary clock norm for f over
the \(O(N)\) clocks, also shifted by one, is \(O(B L_N^{-1/4})\).
Use (T4) and (K13) on the **single** error operator for f:
its clock norm is \(O(B^{1/2}r^{-2}/\sqrt{N L_N})
=O(B^{1/2}L_N^{-1/4})\). By the adjacent-clock formula it follows that
\[
             \sum_m w_*(m/N)|p_{m,f^\flat}|^2
                         \ll B^2 L_N^{-1/2}\le L_N^{-1/4}.          \tag{T5}
\]
The balance of the support and Fourier costs at r is used here.
Neither a one-sided comparison of energies nor boundedness of the
unmarked energy is needed.

## 2. A linear sum of graph cutoffs suffices

For \(K(x,y)=1-f(x)f(y)\), take a smooth nonnegative periodic bump
\(\zeta_\eta\le1\), equal to 1 on the ball of radius \(\eta/2\)
about zero and supported in the ball of radius \(\eta\), by scaling
a fixed bump. Put
\[
   W(x,y)=K(x,y)\sum_{|t|\le D}\zeta_\eta(x-F^t y),\qquad
   \Psi_a(x,y)=(F^{q_a}x,y).
\]
Among all pairs \((a,t)\), \(0\le a\le s,\ |t|\le D\), at most one
term \(K(\Psi_a(x,y))\zeta_\eta(F^{q_a}x-F^t y)\) can be nonzero.
Indeed for two close matches with \(a\ge a'\), the integer
\(p=q_a-q_{a'}+t'-t\) has \(1\le|p|\le M\), **including** \(a=a'\)
and \(t\ne t'\). As in L4, \(d(F^p y,y)\le 2 B\eta\); if \(a=a'\)
order the two matches to make p positive. Then (L9) places y within
\(O(B\eta)\) of P, and both matching first coordinates within
\(O(B^2\eta)=o(r)\) of P. Thus K vanishes there. This also shows
that on the original \(\eta/2\)-graph neighborhood, \(K-W\) and
every positively shifted W vanish.

As in L5, put \(\rho=b/(1-b)\), \(c=[(1+\rho)(1+1/s)]^{-1}\) and
symmetrize
\[
       \Phi_0=c\Big(K-W+\frac1s\sum_{a=1}^s W\circ\Psi_a\Big)
\]
to obtain \(\Phi_N\). We have \(0\le W\le K\le1+\rho\), at most
one nonzero shifted term, and \(\int K=1\); hence
\(0\le\Phi_N\le1,\ c_\Phi=c\). If a distance in the support
condition of T2 were at most \(\eta/(4B)\), both orientations
would lie strictly in the \(\eta/2\)-graph neighborhood by the
8-Lipschitz bound and \(8^J\le B\). This proves the claimed support.

## 3. Weighted Fourier cost without multiplying the two radii

Use the exponent \(\sigma=1/10\) of (L3)–(L5). By (L4) and (T3),
for every v and \(|t|\le D\),
\[
  \big\|[(f\circ F^{-t})e(v\cdot)]^\flat\big\|_{\mathcal A_\sigma}
              \ll B^{5}(1+|v|_1+r^{-1})^{3/2}.
\]
Indeed sum the translated coefficients using (T3) with \(j=4\)
and \(u=0,3/2\). The same bound holds for the factor without f.
Now expand each \(\zeta_\eta(x-F^t y)\) in v. In the product with
\(f(x)f(y)\) group the second factor as
\(((f\circ F^{-t})e(-v\cdot))\circ F^t\) **before** pulling back.
Composition costs \(8^{\sigma|t|}\) after pullback. The double
weighted Fourier norm of \(W^\flat\) is therefore at most
\[
       C(1+D) B^{11}\sum_v|\widehat{\zeta_\eta}(v)|
                           (1+|v|_1+r^{-1})^3
           \ll (1+D) B^{11}\eta^{-3},
\]
using the scaled smooth bump and \(\eta<r\). The norm of \(K^\flat\)
is bounded by the same quantity. In particular (K2) and exact
covariance (L3) on each tensor give
\[
 \left| R_N[W\circ\Psi_a]-R_N[W]\right|
              \ll (1+D) B^{12}\eta^{-3}L_N/N=o(L_N^{-1})
\]
uniformly; the leading terms cancel exactly even for moving times.
The same small bound holds for the remainder of (K2) on K. Thus
\[
 R_N[\Phi_N]=c R_N[K]+o(L_N^{-1})
    =c\left(V_N-8\gamma-\sum_m w_*(m/N)|p_{m,f^\flat}|^2\right)
          +O(L_N^{-1}).
\]
Here the constant mark uses (K13) as in L3, and (T4)'s squared
integer scalar is \(o(L_N^{-1})\). Since \(c\ge1/3\) eventually,
(T5) proves (T2).
