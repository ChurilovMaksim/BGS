# Critical inverse-square damping sees precisely the undamped return

12 December 2026. **Working theorem for independent audit.** Original fixed physical \(\tau=10^{-80}\), odd \(N\to\infty\), \(m\asymp N\). Inputs: **raw_synchronized_analytic** (R), **raw_synchronized_diagonal** (D), **raw_polynomial_floor** (P), **raw_synchronized_weyl_escape** (E). The large-damping statement with quantitative remainder for the unmarked test is given separately below. The critical term is left explicit; this is **not** an unweighted spectral-universality claim.

## C1. Main result

Write \(V_0(x,y)=\sin^2\pi(q_x-q_y)+\sin^2\pi(p_x-p_y)\) and \(S(x,y)=\sum_{j<m}V_0(F^jx,F^jy)\). Use R's rooted physical coefficients and bare variables \(x=HX,\ y=HY\). Denote
\[
 {\cal T}_t(D)=\sum_{X,Y\in Z_m}\beta(x)\overline{\beta(y)}D(X,Y)e^{-t S(x,y)},
 \qquad {\cal K}_2(D)=\int_0^1 2t\,{\cal T}_t(D)\,dt .
\]
The actual weight per ordered pair is
\( K_2(S)=2[1-(1+S)e^{-S}]/S^2\) with continuous value 1 at zero. A fixed bare Wiener test D gives
\[
 \boxed{\displaystyle
 {\cal K}_2(D)=\int D(H^{-1}z,H^{-1}z)\,dz
                       +\frac{2}{m^2}{\cal T}_0(D)+o(1) .}        \tag{C1}
\]
The error is uniform for D on compact subsets of the Wiener algebra and for m in any fixed positive Heisenberg band. On distinct primitive orbits drop the diagonal integral; either the restricted or the complete undamped return may be used in the second term. In particular
\[
 \boxed{\displaystyle
 {\cal K}_2(1)=1+\frac{2|\operatorname{Tr}U_N^m|^2}{m^2}
                         +O(1/\log N).}                          \tag{C2}
\]
In (C2) **the ordinary trace is unnormalized**. The proof of (C1) does not require the quantitative large-t supplement for (C2).

Thus the critical weighted diagonal law at a prescribed sequence of clocks is equivalent to \(\operatorname{Tr}U_N^m=o(N)\), not a consequence of the higher-power weighted laws alone. For \(D=1\) arbitrary cyclic offsets give the same totals. In any fixed band \(aN\le m\le bN\), \(0<a<b\), the mean absolute discrepancy in (C2) from 1 is \(O(1/\log N)\), by the all-start raw Gram bound recalled in C7. In particular the critical law holds in density there. Even the distinct-primitive subtotal is \(o(1)\) on average in absolute value, by (C1) and the same bound. No claim at individual clocks with a large normalized trace is implicit.

More generally the probability mixture statement of P holds already for
\[
                       \nu([0,u])=o(u^2)\quad (u\downarrow0) .    \tag{C3}
\]
Thus any arbitrarily small extra logarithmic power at the inverse-square floor suffices. The cap proving this extension applies to all mask families (P2), not only the cosine exponential. The explicit critical coefficient in (C1)–(C2) uses the stated cosine exponential.

## C2. Short anti-Wick comparison

Let \(t_0=A\log^2 N/N\) with A sufficiently large for P3 and with fixed upper bound independent of N. In this section use R's anti-Wick operators on the two-copy comb fibres, including all pairs of characters, and let \({\cal V}_j\) denote the unmasked step. Write \(\Pi_j(f)\) for the positive frame quantization at date j. In comparing a short interval renumber the dates from zero, and write \(U_j\) for the unmasked product from its start through the **input** at date j. For each \(j\le b=\lfloor c_0\log N\rfloor\), \(c_0>0\) sufficiently small,
\[
 B_j=U_j^*\Pi_j(V_0)U_j,\qquad
 \|B_j-\Pi_0(V_0\circ(F^j,F^j))\|\le C N^{-1/2}.                 \tag{C4}
\]
The same estimate holds with \(V_0\) replaced by a fixed single-coordinate unit Fourier mode and on a single fibre.

For completeness the one-step Weyl comparison in the Heisenberg direction uses the inverse sign from R5's matrix transport. Write \(Q(f)\) for plane Weyl quantization restricted to the appropriate fibre. All integer Fourier modes may be kept before residue reduction. For the kick, the exact commutator coefficient on the shift \(\rho\mapsto\rho+n\) is \(2 h^{-1}g_n\sin(\pi[n,\rho]/N)\), and the corresponding derivative of \(f\circ\Phi_g^{-t}\) has \(4\pi^2 g_n[n,\rho]\), with the bracket of R4. The difference is \(O(|g_n||n|^3|\rho|^3/N^2)\). Integrating the generator difference against the unitary conjugations, using the chain rule on the bounded real kick interval and absolute Fourier series, gives a bound \(C N^{-2}\|f\|_{C^8}\) on one copy. The metaplectic conjugation is exact on the integer frequencies. Replacing either Weyl operator by its R5 frame smoothing costs \(C N^{-1}\|f\|_{C^8}\). The chain rule gives \(\|f\circ F^j\|_{C^8}\le C_f C_1^j\) by the one-step bounded composition operator on this space. Telescoping gives (C4) for sufficiently small \(c_0\), also after complex conjugation and tensor products (the test has five separated Fourier terms). The argument is uniform in all character choices and uses no high-time symbol propagation.

We record three elementary consequences. For
\(W_j(z,z')=V_0(F^jz,F^jz')\) and independent area variables let \(Y_j=W_j-1\). Then
\[
 \begin{split}
 \operatorname{area}\{\textstyle\sum_{j<b} W_j\le c_1 b\}
       &\le C e^{-c_2 b},\\
 \int|\textstyle\sum_{j<b}Y_j|^4&\le C b^2,\\
 \left\|\textstyle\sum_{j<b}(B_j-I)\right\|_{4,\mathrm{av}}&\le C\sqrt b ,
 \end{split}                                                       \tag{C5}
\]
where \(\|T\|_{p,\mathrm{av}}=(N^{-2}\operatorname{Tr}|T|^p)^{1/p}\) in two copies. The assertions hold for any smaller positive integer length with its own right sides. For the first, choose fixed small radius, a fixed coding length and \(\gg b\) disjoint windows; if the sum is small then at least half the selected windows have nearby centers. The stationary probability per independent word pair is bounded by the area of a ball of three times the radius, and the fixed Gibbs concatenation constant for the two copies is absorbed by choosing the radius small before the window length, as in R7. The subset union bound gives the exponential estimate. For the second, order four dates \(i\le j\le k\le l\). Their centered product expectation is bounded by
\( C e^{-c\max(j-i,l-k)}\): separate the more distant end from the other three. To justify this directly, for gap d approximate each of the four Lipschitz functions by its value on a centered word of radius \(\lfloor d/4\rfloor\) in each copy. The uniform approximation error is \(O(e^{-cd})\) by hyperbolicity. The remaining two blocks (one may include the whole span of the other three windows) are separated by a gap \(\ge d/2-O(1)\); stationary relative word mixing in the area Gibbs inputs of R6 gives covariance \(O(e^{-cd})\) by summing the bounded word functions, independently on the two copies. The isolated factor has mean zero before the approximation. Small d uses a constant. Summing over the two end gaps, free middle gap and base date proves the fourth-moment bound. Finally for a real f, diagonalize \(\Pi_0(f)\) and use scalar Jensen against each unit eigenvector's frame measure:
\(\operatorname{Tr}|\Pi_0(f)|^4\le\int |f|^4\operatorname{Tr}dM\).
The frame trace density is bounded by \(CN^2\) by R2. Apply this with (C4) and the preceding bound to obtain the last line of (C5).

## C3. A uniform small-t cap

For any family (P2) on \(0\le t\le t_0\), its physical sum and its distinct-primitive subtotal satisfy
\[
 \boxed{\displaystyle
       |{\cal T}_t(D)|\le C N^2(e^{-c mt}+N^{-\eta})\|D\|_{\mathcal A_m}}
                                                                     \tag{C6}
\]
for some fixed \(\eta>0\). Here and only for this general statement \({\cal T}\) denotes the corresponding product of the masks. In particular this bound extends into the interval previously costing \(N^2\) throughout.

Take a fully retained short block T of b dates. By frame compression
\(I-A_j^*A_j\ge c t\,\Pi_j(V_0)\), and \(\|A_j-I\|\le C t\). The actual input at date j differs by \(O(jt)\) in norm from the unmasked input. Summing its squared norm losses and applying (C4) gives
\[
 T^*T\le(1+C b^2 t^2+C b t N^{-1/2})I
              -c t\,\Pi_0(\textstyle\sum_{j<b}W_j).
\]
For any real \(1\le p\le 4m/b\), apply \((1+x)^{p/2}\le e^{px/2}\) on each eigenvector's quadratic-form bound, then Jensen's inequality for the convex scalar exponential on that vector's frame measure. Since \(p(b^2t^2+btN^{-1/2})=o(1)\), (C5) gives
\[
                  \|T\|_{p,\mathrm{av}}^p
                       \le C(e^{-c pbt}+N^{-\eta}).                \tag{C7}
\]
All powers refer to singular values; no operator monotonicity of the exponential was used.

Any word with at most \(m/(4b)\) omissions contains at least \(m/(2b)\) disjoint full b-blocks. Taking p equal to their count, Schatten Hölder and the other contractions give the bound (C6) on the comb trace. R10–R11 give the physical bound because the remaining squarefree tail costs \(CN^2 2^{-m/(4b)}\); the expansion is uniform for P2. Imprimitive slices cost at most \(CN\|D\|_{\mathcal A_m}\) by R4 and the bounded imprimitive mass, and the rotations cost \(O(m)\|D\|_{\mathcal A_m}\), absorbed by decreasing \(\eta<1\). This proves (C6).

Consequently the integral over \(0\le t<t_0\) against a law satisfying (C3) is \(o(1)\): the term \(N^{2-\eta}\nu([0,t_0])\) vanishes and \(N^2\int_{[0,t_0]}e^{-cmt}\nu(dt)=o(1)\) by the small-ball hypothesis (split into intervals \(j/m\le t<(j+1)/m\)). The rest uses P3. This proves (C3)'s assertion.

## C4. A first-order insertion is smaller than its Hilbert–Schmidt norm

For the specific mask \(e^{-tV_0}\), a sharper signed comparison is available throughout the short interval. Write \(Z\) for the two-copy unmasked full return on any fixed pair of return fibres and use normalized trace \(\mathrm{tr}_{\rm av}=\operatorname{Tr}/N^2\) here. For a block of length \(l\le b\), put \(L_l=\sum_{j<l}(B_j-I)\) in its input frame. Then
\[
                  |\mathrm{tr}_{\rm av}(Z_{\rm cyc} L_l)|\le C,     \tag{C8}
\]
where \(Z_{\rm cyc}\) is the unmasked full cyclic return based at that input. The bound is **independent of l**.

Indeed \(V_0=1-\frac14\sum_{n=\pm e_1,\pm e_2}e(n\cdot(z-z'))\). On each single copy let \(W_{j,n}\) be the unit-frequency Weyl at date j conjugated back to the block input by its own unmasked product. For fixed n their Gram matrix in normalized Hilbert–Schmidt inner product has uniformly bounded norm:
\[
     |\langle W_{j,n},W_{k,n}\rangle_{\rm av}|
                         \le C e^{-c|j-k|}+C N^{-1/2}.
\]
To see this cancel the common unitaries through the earlier date, then use the single-copy comparison in C2 over \(|j-k|\) dates, retaining Weyl rather than frame smoothing. Against the earlier fixed Weyl, the normalized trace picks out the matching Fourier coefficient up to exponentially growing derivative constants times an inverse power of N: all other matching frequencies differ by nonzero N-lattice vectors and their total is bounded by \(C N^{-6}\|f\circ F^{|j-k|}\|_{C^8}\). Choose \(c_0\) smaller if necessary. Exponential area mixing and zero mean bound the selected coefficient. Absolute row and column sums give the Gram bound. Hence for the single-copy return unitary \(Z_i\),
\(\sum_{j<l}|N^{-1}\operatorname{Tr}(Z_i W_{j,n})|^2\le C\)
by the synthesis-operator inequality. The conjugate second copy has the corresponding estimate. Apply Cauchy–Schwarz to the product of the two traces, using the common bounded smoothing factor of R5. The constant term of \(V_0\) cancels I, proving (C8).

## C5. Uniform signed expansion down to zero damping

For \(0\le t\le t_0\), put \(s=mt\). In the notation of C1 the following estimate holds with absolute clock-band constants:
\[
 \boxed{\displaystyle
 |{\cal T}_t(D)-e^{-s}{\cal T}_0(D)|
   \le C N^2\left\{\frac{s+s^2}{b}(e^{-cs}+N^{-\eta})
                                     +N^{-\eta}\right\}\|D\|_{\mathcal A_m}.}
                                                                    \tag{C9}
\]
All exponents \(\eta>0\) may decrease at any occurrence. This statement is about the **actual signed physical sum**, not an absolute-term expansion.

Divide the word into \(\lfloor m/b\rfloor\) b-blocks and one possible shorter final block. For each block of length \(l\le b\) write \(T_i\) for its retained comb product, \(U_i\) for the unmasked block, \(C_i=e^{-lt}U_i,\ E_i=T_i-C_i\). In its input frame
\[
           E_i=U_i(-t L_l+O_{\rm op}(b^2t^2)),\qquad
                 \|E_i\|_{4,\mathrm{av}}\le C t\sqrt b .            \tag{C10}
\]
Indeed \(\Pi_j(e^{-tV_0})=I-t\Pi_j(V_0)+O_{\rm op}(t^2)\); expand the full short product through first order using \(bt=o(1)\). Then (C5) and \(b^{3/2}t=o(1)\) give the stated bound.

Expand the product difference exactly by the first and last block at which an E is used. With only one E, all other factors are C's. Its normalized trace is bounded by
\( C e^{-s+bt}(t+b^2 t^2)\)
by cyclic rotation and (C8). Summing these terms costs \(C e^{-s}(s/b+mbt^2)\).

For distinct first and last E, the outer factors are C's, and the entire intervening product is retained exactly, not expanded absolutely. For p complete intervening b-blocks its normalized Schatten 2-norm is bounded by \(C(e^{-c p b t}+N^{-\eta})\): use Hölder with exponent \(2p\) on each and (C7), then take the square root. For \(p=0\) the same bound holds trivially. A short leftover block lies only at an endpoint of the entire word. Hölder with exponents \(4,2,4\), the outer scalar decay, and (C10) give cost
\[
        C b t^2(e^{-c s}+N^{-\eta})
\]
per pair, since outside and inside together cover at least \(m-2b\) dates. Sum over \(O((m/b)^2)\) pairs. The term \(mbt^2\) above is \(O(N^{-\eta})\) uniformly. This proves (C9) on the comb products for all return fibres, after undoing normalized trace.

Finally R6 and Fourier expansion give the same result with weight D for inserted coefficients. The squarefree difference from the physical coefficients costs at most \(C t N^2\|D\|_{\mathcal A_m}\): as in P3 scale the formal variables using the uniformly bounded analytic family \(1+(e^{-tV_0}-1)/t\); the norm of \({\cal M}^{-1}-1\) is \(O(t)\), and every complementary retained trace is bounded by \(N^2\). This is absorbed into (C9). The distinct-primitive difference costs \(O(N)\|D\|_{\mathcal A_m}\) additionally, by the same estimates as in C3. This proves the signed estimate.

## C6. Critical integration

Multiply (C9) by \(2t\) and integrate up to \(t_0\). Since \(m\asymp N,\ mt_0\asymp\log^2N\), the normalized \(e^{-cs}\) integral costs \(O(1/b)\) after the substitution \(s=mt\); all fixed powers of \(\log N\) multiplying \(N^{-\eta}\) are negligible. The main term is
\[
 \int_0^{t_0} 2t\,e^{-mt}\,{\cal T}_0(D)\,dt
      =\frac{2}{m^2}{\cal T}_0(D)+O(N^{-A'})
\]
for each fixed \(A'>0\) and bounded Wiener norm. On the remaining interval P3 gives the diagonal integral times \(1-t_0^2\), up to \(o(1)\), including the stated primitive restriction. This proves (C1). The quantitative supplement below makes the remaining contribution \(1+O(1/\log N)\) at \(D=1\), proving (C2).

## C7. All-start consequence and strong-t quantitative estimate needed for (C2)

For any interval of D' consecutive integers with arbitrary starting point, the raw normalized second mean is \(O(1/\log N+1/D')\). Only the elementary prefix argument of **raw_leclerc_pressure_prefix** (L2) is required here: the given absolute pressure estimate \(\sum|\beta|\le C e^{Cm}\) for positive short clocks gives \(|\operatorname{Tr}U_N^j|/N\le C N^{-1/2}\) for \(1\le j\le q=\lfloor c\log N\rfloor\) with c small (or use L1 directly). The q consecutive powers in normalized Hilbert–Schmidt inner product have Gram norm \(\le1+O(q N^{-1/2})\), invariant under any common shift of the powers. Bessel against I and splitting into q-blocks prove the stated bound. In a fixed positive band, \(m/N\) stays away from zero, so the explicit residual in (C2) has mean \(O(1/\log N)\) and is nonnegative. The triangle inequality and Markov give the claims following (C2). With (C1) alone its mean contribution is still \(O(1/\log N)\), although that formula's other error is only \(o(1)\).

To complete the quantitative version we prove below
\[
       \sup_{t_0\le t\le1}|{\cal T}_t(1)-1|
                                  =O(1/\log N).                  \tag{C11}
\]
On \(t_0\le t\le N^{-1/2}\) use **anti-Wick** matrices. Since \(e^{-tV_0}\) has diagonal value 1 and differs from it by \(O(t)\) on the analytic strip, the two-copy zero-character identity line has per-step error \(O(t/N)\) for both the matrix and its adjoint, as in P6 of **raw_synchronized_sparse_schedule**. P4 of **raw_polynomial_floor** gives second-singular-value gap \(\gg t\) for each full long logarithmic block there. Thus over m dates the second singular value is \(O(N^{-6})\), on taking A large, and the identity and adjoint errors are \(O(t)\). The rank-one argument in the sparse-schedule note bounds the inserted trace difference from 1 by \(O(t+N^{-4})\). The squarefree replacement costs \(O(t)\) by P3. One can choose all threshold constants simultaneously: short comparison length b in C2 is unrelated to the larger logarithmic block length in P4.

For \(N^{-1/2}\le t\le1\) we give an explicit quantitative version of the **flat-mask** calculation D2–D6. It is needed only at \(D=1\). Its two additional points are an absolute Fourier approximation in independent *physical dates* and use of a slowly growing window. They avoid requiring any differentiability of the conjugacy H or a quantitative inverse to the density lemma in D4.

## C8. Fourier control before restricting the dates to a trajectory

Use the weaker smoothing (D3). In this section use the squarefree norm (R9) with weight 2. The logarithmic expansion (D10) has error \(O(m h^{3/2}+e^{-cm})=O(N^{-1/2})\) by D5. We verify the following quantitative approximation of its singleton and pair coefficients \(L_a,Q_{a,b,r}\). With each coefficient anchored at its center date, consider a trigonometric monomial
\[
               \exp(2\pi i\textstyle\sum_j \nu_j\cdot z_j)
\]
in **independent physical pairs** \(z_j=(x_j,y_j)\), \(j\in\mathbb Z\), \(\nu_j\in\mathbb Z^4\), finitely supported. Let
\[
        d(\nu)=\sum_j|\nu_j|_1,\qquad
        r(\nu)=\max_{\nu_j\ne0}|j|,\quad r(0)=0.
\]
The D10 coefficients are evaluations along the physical orbit of such absolutely convergent series. At \(\delta=10^{-8}\) their norms
\[
              \|f\|_*=\sum_\nu \|\widehat f(\nu)\|
                                     e^{\delta(d(\nu)+r(\nu))}
\]
satisfy \(\|L_a\|_*\le C,\ \|Q_{a,b,r}\|_*\le C\vartheta^r\) with \(\vartheta<1\) fixed. The same proof works for any sufficiently small fixed \(\delta\) above \(4\pi\|H-\mathrm{id}\|_{\mathcal A}\). The evaluation map has norm at most one into the bare Wiener algebra by W §3, using a cost \(e^{2\pi\|H-\mathrm{id}\|_{\mathcal A}d(\nu)}\) before summing. This argument remains valid for cyclically repeated dates.

Here is a verification of these bounds. Time shift by one has norm at most \(e^\delta\), and convolution gives the same bilinear inequalities as the usual Wiener algebra. In particular, for a product of factors shifted separately by integers \(j_i\) one has the sharper bound
\[
          \|\textstyle\prod_i f_i\circ\mathrm{shift}^{j_i}\|_*
                     \le e^{\delta\max_i |j_i|}\prod_i\|f_i\|_* ,   \tag{C12}
\]
since the largest time radius is bounded by \(\max |j_i|+\sum r(\nu_i)\). Products here may be operator contractions. One-step symbols and the fixed-order transverse coefficients in D5 have finite uniform norm by their physical strip bound: identical estimates apply before substituting the trajectory. In the zero-parameter graph construction W §3 it suffices to have the one-copy kernel within \(10^{-4}\) of the reference Gaussian in this one-date norm.

For explicit slack on the latter statement, the zero-parameter straight-contour kernel has the form \(c B_0 e^{v^T{\cal S}''v}\) for \(v=(y',y)\), \(B_0=2\sqrt{{\cal S}_{Qq}}\), with the same absolute normalization \(|c|<100\) as the bare reference in GC. On the physical width \(10^{-6}\) from W §2 the Hessian perturbation is \(<10^{-69}\) entrywise by the \(10^9 t_*\) spatial Cauchy bound there (\(t_*=\tau/(2\pi)\)); the amplitude perturbation is \(<10^{-67}\) by the square root near \(1/4\). The real part of every interpolated Gaussian exponent is \(\le-.4|v|^2\), since the bare Hessian has eigenvalues \(-1,-1/2\). Thus the difference after applying \(1+y^2-\partial_y^2\) on each side is bounded by
\(10^{-48}(1+|v|)^{10}e^{-.4|v|^2}\).
For example differentiate once along the interpolation in amplitude and Hessian, then use the two second-derivative operators; each successive first derivative replaces a monomial of degree at most ten by a polynomial of coefficient sum at most 20 times the previous one since the entries of the interpolated Hessian are bounded by 1. The displayed slack also absorbs the multiplier terms. Its \(L^2(\mathbb R^2)\) norm is \(<10^{-36}\) by radial moments, so the trace norm is \(<10^{-35}\) by the harmonic-oscillator inverse bound in GC (4.2). The Fourier sum with weight \(e^{\delta d(\nu)}\) at a single two-dimensional point loses less than \(10^{14}\) by shifting by \(5\cdot10^{-7}\). This proves the required closeness prior to trajectory restriction.

Consequently W's two normalized graph contractions work in this algebra as well, multiplying their contraction and radius estimates by at most \(e^\delta\) for the one-date shift. Explicitly \(e^\delta(\lambda^{-1}r_g+10^{-4}(1+r_g))/(1-.0002)<r_g\) at \(r_g=.00025\), and the Lipschitz bound stays below .18. The normalized complement is bounded by .23 in \(\|\cdot\|_*\), by the same rank-one subtraction as W4; normalized line operators have norm \(<1.01\). The two-copy complementary norm is therefore at most \(2(1.01)(.23)+.23^2<.53\). Restriction to a trajectory gives the previous sections by uniqueness. In D5's scalar formulas use (C12) on each string of complementary operators and its bounded end factors. This costs at most \(C e^{\delta(r+1)}(.53)^{r-1}\) at lag r. Summing the singleton tails in the two time directions proves the claimed norm bounds. This proof does not assert holomorphy of any invariant bundle in the physical base.

## C9. Controlled slowly growing probes

Set \(K=\lceil(\log N)^{1/3}\rceil\), \(t\ge N^{-1/2}\) in this section. Replace \({\cal M}^{-1}\) in D6 by the exponential of minus D10's two displayed terms, truncate lags to K, and in every centered local coefficient keep \(d(\nu)+r(\nu)\le K\). The cost in squarefree norm is \(O(N^{-1/2}+e^{-cK})\) by C8 (the restricted Wiener tail still retains at least half the exponential weight), \(mh=O(1)\), and the norm-Lipschitz exponential on bounded sets. Truncate the outer exponential to degree K with the same bound by its factorial tail. The D6 evaluation functional is uniformly bounded here: P5 applies to every word with \(O(m/\log N)\) omissions within its stated margin, and beyond that use \(CN^2\) with the exponential squarefree weight. In the following estimates \(e^{O(K^2+K\log(K+2))}=N^{o(1)}\).

In a term of outer degree \(1\le d\le K\) each center has coefficient h, and every omission is within K of a center. Center tuples with a pair at cyclic distance \(<3N^{.8}\) contribute \(O(N^{-.2})\) altogether: use \(C d^2 m^{d-1}N^{.8}\) for their number and the bound \(C^d h^d/d!\) after summing per-center lag and coefficient norms. On all other tuples there are at most K windows of radius K with gaps \(\ge N^{.8}\). The sum of absolute Fourier coefficients per tuple is bounded by \(C^d\) after summing lags. Any resulting product monomial has total order \(\le K^2\), hence at most \(K^2\) nonconstant probe positions.

We spell out the uniform D3 bounds for these monomials. At an individual probe of physical frequency n, R7–R8 bound the trace-class Wiener norm of the shifted inserted kernel after division by the zero-parameter scalar by \(C e^{C|n|_1}\); its difference from the unmodified kernel times that physical monomial is \(O(\sqrt h e^{C(1+|n|_1)})\). This follows from the same fixed strip by multiplying the original mask by the one monomial, using a narrower strip for Fourier summation. The order-zero evaluated monomial has the same Wiener bound. Expand as in D7: between the modified slots use its bounded squarefree arc operators, at each of the at most \(K^2\) slots use these bounds, with one or more differences, and count at most \(2^{K^2}\) terms. Thus the cost of moving all probes into a zero-character comb trace is \(O(N^{-1/2}e^{C K^2})\) per monomial. The physical sums with additional retained-mask omissions arising in D7 have the uniform bounds used there by P5 and R11, since \(K^2=o(m/\log N)\).

Each uninterrupted gap projects to the identity line \(P_0\) with trace-norm error \(O(N^{-.3})\) uniformly. In detail D4–D5 and P3 use logarithmic blocks of length \(b_1\asymp\log N\), singular gap \(\delta_1\ge c\min(t,1/\log N)\), per-step off-line errors \(O(th)\), scalar errors \(O(th^2)\). For length \(l\ge N^{.8}\) the exterior-power tail \(CN^2 e^{-c l\delta_1/b_1}\) is superpolynomially small. The operator error \(O(lth^2+th b_1/\delta_1+l(th)^2 b_1/\delta_1)\) is \(O((\log N)^2/N)\), giving the claim by rank truncation. All other factors have operator-norm products bounded by \(e^{C K^2}\), since the ordinary masks cost \(1+Cth\) per date and the probes have the preceding Fourier bounds. Replacing all gaps therefore costs \(O(N^{-.3}e^{C K^2})\).

It remains to evaluate each window between the constant vectors. The argument of D8 is quantitative at these lengths. For a smooth torus function f insert \(N^{-1/2}Q(f)\) as a Hilbert–Schmidt vector. Multiplication by a date's two-copy operator for symbol b times a probe with frequency n differs from the vector for
\(b(z,z)e(n\cdot(z,z)) f(z)\)
by \(O(N^{-1} (1+|n|_1)^2\|f\|_{C^8})\): expand into Weyls, omit the phase using R4 and omit D3 smoothing with the absolute Fourier moments. Here b is either the unmodified mask or 1, and \(b(z,z)=1\). The unitary step carries the vector to the one for \(f\circ F^{-1}\) with error \(O(N^{-2}\|f\|_{C^8})\), by C2 in the reverse direction. Its constant entry is \(\int f+O(N^{-6}\|f\|_{C^8})\) by the same alias estimate as C4. In a window of length \(O(K)\), the intermediate derivatives of the classical functions are bounded by \(e^{O(K\log(K+2))}\), by the composition bound and multiplication by frequencies of order \(\le K^2\). The telescoping cost, including all other windows, is \(O(N^{-1}e^{C(K^2+K\log(K+2))})\). This proves the uniform version of D8 needed here.

The result of the replacement on each separated tuple is exactly the product of diagonal integrals of the truncated coefficient functions on their respective windows. By D11 those of the full functions vanish (the mask is flat on the diagonal), so their total cost at each nonempty tuple is bounded after summing lags by \(C^d e^{-cK}\). The zero-degree term gives 1 up to the gap projection error. Summing with \(h^d m^d/d!\), all errors are \(O(e^{-c' K})\) for some fixed \(c'>0\). This proves (C11), in fact with an error smaller than every fixed inverse power of \(\log N\) in the large-t part. It completes (C2).

**Scope.** C2 is a response identity at a critical polynomial floor. The undamped term is of order one at the largest possible raw peaks. Its presence is exactly why the averaged consequence does not give a pointwise unweighted trace law. No variation of the physical kick is used.
