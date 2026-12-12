# A polynomial floor on the whole raw signed pair sum

Registry: **BGS-TRACE-655**. Independently checked internally; no external refereeing.

12 December 2026. Scoped project proof using R = **bgs_20261212_raw_synchronized_analytic.md**, D = **bgs_20261212_raw_synchronized_diagonal.md**, E = **bgs_20261212_raw_synchronized_weyl_escape.md**. Keep the original physical pair amplitudes, \(m\asymp N\), odd N, \(\tau=10^{-80}\), and all conventions of D. The masks are weights on the unmodified series, not a perturbation of the map. The estimate for all t below concerns the actual sums, not positivity of individual words in a model channel.

## P1. Complete raw kernel with only algebraic attenuation

Write \(V(x,y)=\sin^2\pi(q_x-q_y)+\sin^2\pi(p_x-p_y)\), and let \(S_\ell(x,y)=\sum_{j=0}^{m-1}V(x_j,y_{j+\ell})\). For any fixed \(\alpha>2\) put
\[
          K_\alpha(s)=\alpha\int_0^1 t^{\alpha-1}e^{-ts}\,dt .
\]
This positive continuous decreasing kernel satisfies \(K_\alpha(0)=1\), \(K_\alpha(s)\sim\Gamma(\alpha+1)s^{-\alpha}\) at infinity and
\[
       e^{-1}(1+s)^{-\alpha}\le K_\alpha(s)
                       \le C_\alpha(1+s)^{-\alpha}\quad(s\ge0).
\]
The lower bound follows by restricting to \(0\le t\le 1/(1+s)\). Uniformly over **every** offset \(0\le\ell<m\),
\[
 \boxed{\displaystyle
      \sum_{x,y}\beta(x)\overline{\beta(y)} K_\alpha(S_\ell(x,y))
                          =1+o(1).}                            \tag{P1}
\]
On distinct primitive orbits this sum is \(o(1)\). The full main term comes from the one corresponding rotation, and the total over all other pairs is \(o(1)\). Summing all m weights gives
\[
       \sum_{x,y}\beta(x)\overline{\beta(y)}
                   \sum_{\ell=0}^{m-1} K_\alpha(S_\ell(x,y))
                      =m+o(m),
\]
with \(o(m)\) on distinct primitive orbits. No individual pair is zeroed out: its multiplier in this last sum is at least \(e^{-1}m(1+2m)^{-\alpha}\). The corresponding **absolute** growth rate in \(m\) is therefore exactly \(2P\), the same as for all unweighted pairs (I (1)), even on distinct primitive orbits. In particular there is no exponential or stretched-exponential penalty anywhere in the final weight. At \(\alpha=3\) the function is simply
\[
                  K_3(s)=6\,[1-e^{-s}(1+s+s^2/2)]/s^3
\]
by continuous extension. The power \(\alpha\) can also equal 2 with an extra logarithmic factor as specified below.

More generally one can use a bounded family \(V_j(x,y)\) of holomorphic functions on the same strip as R1, \(V_j(z,z)=0,\ \operatorname{Re} V_j(x,y)\ge c d(x,y)^2\), using \(S_0=\sum_j V_j(x_j,y_j)\) in the same integral; the positivity and lower bound above require real values. A fixed bare Wiener mark \(D(X,Y)\) in the unshifted sum gives the leading term \(\int D(H^{-1}z,H^{-1}z)\,dz\). The real-valued version uses just D's elementary flat-diagonal proof. The general complex version uses the geometric skew identity K cited by D.

This is a **weighted** statement. Sending \(\alpha\) to zero or substituting 1 for all the weights is not justified. Nor does summing all offsets compute a once-counted metric event or a minimum over alignments. The polynomial floor does not order signed sums.

## P2. Weak damping all the way to \(A(\log N)^2/N\)

Let \(0<t\le1\) and allow any mask family satisfying uniformly in j
\[
 a_{j,t}=1+t c_{j,t},\qquad
 \sup_{\rm strip}|c_{j,t}|\le C,\quad
 a_{j,t}(z,z)=1,\qquad
             |a_{j,t}(x,y)|\le1-c\,t\,d(x,y)^2.
                                                               \tag{P2}
\]
Here \(c>0\) is fixed. This includes \(e^{-t V_j}\) from P1 by the boundedness of the exponents and the elementary exponential inequality. We claim (D2), with its distinct primitive restriction, uniformly for
\[
                  A(\log N)^2/N\le t\le1                       \tag{P3}
\]
when A is a sufficiently large constant depending only on the bounds and the band. For \(0\le t\le1\) without (P3) we always have the \(C N^2\|D\|_{\mathcal A}\) cap of R4. The same cap on distinct primitive orbits follows by R4 for a slice in the arbitrary root, the \(O(1)\) imprimitive mass in the fixed root and the \(O(m)\) absolute cost of all rotations. Here and below constants in caps are independent of t.

Here are the strength-dependent details. Use E's escape function and \(b=\lceil C_0\log N\rceil\). In E3 write \(\ell_j=\|v\|^2-\|A_jv\|^2\) for the anti-Wick loss. For paired masks and \(\|v\|\le1\),
\[
    \|P_h v\|^2\le C\ell_j/t,\qquad
                    \|(I-A_j)v\|^2\le C t\,\ell_j .
\]
Indeed (R12) and (P2) imply the first, and \(|1-a_{j,t}|\le C t\,d\) by strip Cauchy and the diagonal value implies the second. Here \(P_h\) is E's projection on chord frequencies \(>N/40\). Apply E2 to the **unmasked** input v and compare \(\mathcal V v\) and \(\mathcal V A_jv\) in the quadratic form using \(\|G\|\le3\log N\). Thus E6 now has error at most
\(C\log N(\ell_j/t+\sqrt{t\ell_j})\) apart from E2's tiny constant. For a one-root mask with fixed centers, use the pure-state doubling of D7 and E4. The product-frame variance and the high-frequency mass are bounded by \(C\ell_j/t\) and the Hilbert–Schmidt propagation error by \(C\sqrt{t\ell_j}\); the same quadratic-form cost applies.

Consequently the second singular value for a coupled block and the **first** singular value for a localized one-root block are at most \(1-\delta\), where
\[
                 \delta=c_1\min(t,1/\log N) .                 \tag{P4}
\]
Indeed if two orthogonal inputs survived on a subspace with minimum ratio \(\ge1-\delta\), the two escape gains sum to a fixed positive amount each step as in E3, since the tiny-frequency projection has rank at most 1. On a one-root block the doubled state has overlap \(\le1/\sqrt N\) with that projection as in E4. In each case the total variable error over the block is at most
\[
                  C\log N\,(\delta/t+\sqrt{b t\delta}).
\]
Choose \(C_0\) sufficiently large to beat the bounded endpoint cost \(12\log N\), then \(c_1\) small enough, using \(\delta/t\le c_1\) and \(b t\delta\le (C_0+1)c_1\). This proves (P4) for all t.

For two copies replace the anti-Wick smoothing by D (D3). The operator difference per step is \(O(th)\), since the constant symbol 1 is unchanged by either rule. Thus each norm is \(\le1+Cth\) and the b-block error \(O(bth)=o(\delta)\), uniformly. By the exterior-power or Schatten argument of D2, a word missing at most \(m/(3b)\) slots now has trace bounded by
\[
                C + C N^2\exp[-c_2 m\delta/b]                 \tag{P5}
\]
at all pairs of characters. The second term is \(o(1)\) under (P3) for sufficiently large A, fixed from now on. For one copy retain anti-Wick, where even the first singular value contracts. R11 then gives a single-root bound
\(C N\exp[-c_2 m\delta/b]+C N 2^{-m/(4b)}=o(1)\)
times the slice Wiener norm. Here and below we decrease \(c_2\) and increase A when needed. The intersection of the two imprimitive populations costs \(o(1)\) absolutely by D7 with \(m t\to\infty\) in place of m. Nontrivial rotations likewise cost at most \(Cm(e^{-c_3 m}+e^{-c_4 t m})=o(1)\) by R7.

## P3. Transfer to the original coefficients

On equal zero-character fibres, the two errors of D (D4) are now \(O(th)\) and \(O(th^2)\). For a fully retained gap of length at least \(m/2\), the same proof of D5 with (P4) gives trace-norm convergence to the constant projection. Explicitly \(bth=o(\delta)\), so complement products are bounded by \(C e^{-c l\delta/b}\) at length l; the forcing produces at most \(Cth b/\delta=o(1)\) in the complementary component. The scalar error is
\(O(mth^2+th b/\delta+ m(th)^2 b/\delta)=o(1)\).
The exterior-square estimate gives a trace-norm tail \(O(N^2 e^{-c m\delta/b})=o(1)\) for \(l\ge m/2\), by taking A sufficiently large. No multiple-gap comparison at separation \(N^{.97}\) is needed in the weak regime.

For a fixed Wiener test D and **no omissions**, the inserted sum \(B_{[0,m)}\) consequently has limit \(\int D(H^{-1}z,H^{-1}z)\,dz\). Indeed the proof of D3–D4 works with a single window at zero and a complementary gap of length \(m-O(1)\): the uniform \(O(1)\) caps with sparse omissions follow from (P5) and R11, the \(O(\sqrt h)\) local-defect estimate of D7's numbered formula uses fixed strip bounds only, and the limiting mask on the diagonal is always 1. The area integral thus remains unchanged for these moving symbols. For \(D=1\) one uses just the unmodified equal-fibre product and the trace-norm convergence.

If \(t\to0\), the squarefree correction \({\cal M}^{-1}\) differs from 1 by \(O(t)\) in the weighted norm (R9) with parameter 2. In fact take the exact coefficients for the bounded holomorphic symbols \(1+c_{j,t}\). In R3 the defect is linear in the difference from 1, so replacing every \(\varepsilon_j\) by \(t\varepsilon_j\) gives exactly \({\cal M}^{-1}\) for (P2). The estimate (R10) for \(1+c_{j,t}\) only uses uniform holomorphic boundedness in that **transverse** argument, not the real contraction condition. Every nonconstant coefficient therefore pays at least one factor t. Use (P5) and the \(C N^2\) bound beyond \(m/(3b)\) with the squarefree weight 2, giving an \(O(t)+o(1)\) total difference from the inserted sum. This proves (D2) whenever \(t\to0\) subject to (P3). On any sequence bounded away from zero apply D itself. The two alternatives applied to subsequences prove the uniform claim. The primitive corrections of P2 apply throughout.

## P4. Integration and the borderline power

Use (P3) and the \(O(N^2)\) cap below it in the defining positive mixture of P1. The omitted part has absolute **signed-total** error at most
\[
              C N^2 (A(\log N)^2/N)^\alpha=o(1)
\]
for each \(\alpha>2\), and the limiting main value there has vanishing mass. This proves (P1). More generally every fixed probability law \(\nu\) on \([0,1]\) with
\[
           \nu([0,u])=o\!\left(u^2/\log^4(1/u)\right)
                     \quad(u\downarrow0)                      \tag{P6}
\]
can replace \(\alpha t^{\alpha-1}\,dt\). For example normalize \(t(1+\log(1/t))^{-4-\eta}\,dt\) with any \(\eta>0\). Its kernel has two-sided bounds by constant multiples of
\[
              (1+s)^{-2}(1+\log(1+s))^{-4-\eta}.
\]
For the lower bound integrate over \(1/(2(1+s))\le t\le1/(1+s)\). For the upper at large s substitute \(v=t s\); on \(v\le\sqrt s\) the logarithmic denominator is comparable from below to \((1+\log s)^{4+\eta}\), and the remaining exponential tail beats all powers. Thus even the summed multipliers on the entire \(m^2\) comparison layout (one pair, m offsets, m dates per offset) have a uniform floor of order \(1/(m\log^{4+\eta}m)\).

Only a raw **weighted** law has been proved. The estimates explicitly leave the interval \(0<t<A(\log N)^2/N\) at its dimension cap, which is why (P6) is imposed. The argument cannot discard an atom at \(t=0\), the undamped case.
