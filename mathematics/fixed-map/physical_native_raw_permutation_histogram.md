# Raw signed cancellation for almost every completion of a clock matching

12 December 2026. Proof for independent audit. We use A = **raw_asynchronous_couplings** and its references R, J, C, always on the same unmodified pinned map in the odd-dimensional Heisenberg band. This is a statement about the original **physical** coefficients. There is no ensemble of maps, clock lengths, dimensions or boundary characters. The counted variable is a combinatorial permutation of the dates in a prescribed weight.

## 1. Result

Recall \(V_0(x,y)=\sin^2\pi(q_x-q_y)+\sin^2\pi(p_x-p_y)\), the actual rooted coefficients \(\beta(x)\), \(x=HX,\ x_j=F^j x\), and
\[
 L_B(t;D)=\sum_{X,Y}\beta(x)\overline{\beta(y)}D(X,Y)
            \exp\!\big(-t\sum_{j,k}b_{jk}V_0(x_j,y_k)\big),\qquad
 L_0(D)=L_B(0;D).
\]
Choose **any** subset \(\mathcal I\) of row dates and \(\mathcal J\) of column dates of equal size. Fix any bijection of their complements and choose \(\pi:\mathcal I\to\mathcal J\) uniformly among bijections, extending it by the given bijection. Write \((P_\pi)_{jk}=\mathbf1_{\{k=\pi(j)\}}\). More generally put
\[
             B=(1-\epsilon)B_0+\epsilon P_\pi,\qquad 0\le\epsilon\le1,
\]
with any deterministic doubly stochastic \(B_0\). Let d be the largest number of dates in \(\mathcal I\) at pairwise cyclic distances at least \(C_*\log N\), for a sufficiently large fixed \(C_*\). One can interchange row and column dates and take the larger packing number by conjugation. Uniformly for all these choices, \(s=mt,\ 0\le t\le1\), and every predetermined mark \(\|D\|_{\mathcal A_m}\le1\), one has
\[
 \boxed{\displaystyle
        \mathbf E_\pi |L_B(t;D)|^2
          \le C e^{-c\epsilon t d}\,(1+N^4 e^{-c\sqrt{s}}).}             \tag{P1}
\]
In particular the factor involving d does **not** require a singular gap of B: \(\epsilon=1\) is allowed. For a full uniform permutation, \(d\asymp m/\log N\); at fixed \(t>0,\epsilon=1\), the complete raw sum is \(O(e^{-c'm/\log N})\) for all but an \(O(e^{-c'm/\log N})\) fraction of matchings. Even \(C_A\log N\) separated free dates suffice to force \(O_A(N^{-A})\) except on a fraction \(O_A(N^{-A})\) of their completions. The exceptional sets need not work simultaneously over marks. For small fixed \(t>0\) every matching has total **absolute** mass at least \(\exp((2P-2t)m+o(m))\) at \(D=1\).

One also has the critical law
\[
 \boxed{\displaystyle
 \left\|2\int_0^1 t L_B(t;D)\,dt-\frac{2L_0(D)}{m^2}\right\|_{L^2(\pi)}
     \le C\left(\frac1{\log N}+\frac1{(1+\epsilon d)^2}\right).}          \tag{P2}
\]
For \(D=1\), \(L_0=|\operatorname{Tr}U_N^m|^2\), not a normalized trace. Both estimates apply also on distinct primitive orbits with either choice of \(L_0\) in (P2), as proved in §6. No smallness of the unmasked trace is deduced. In particular the rare synchronized permutation itself can have a surviving order-one diagonal in the damped sum.

## 2. A four-root localization estimate

We detail the only changes to R and J. For four physical points \(x,x',y',y\), ordered with coefficients \(\beta(x)\overline{\beta(x')}\beta(y')\overline{\beta(y)}\), consider synchronized products of masks \(a_j\) on their four date-j positions with the same fixed analytic strip and uniform bound as in R. Suppose
\[
 |a_j|\le1,\qquad
 1-|a_j|^2\ge c_0 t\{V_0(x,x')+V_0(y',y)\}
       + c_0 u\,\mathbf1_{j\in I}\,\operatorname{dist}(x,z_j)^2,           \tag{P3}
\]
where \(0\le u\le t\), the displayed variables denote the input to the mask, and I is any set of d dates with the stated spacing. The centers are arbitrary real torus points. The absolute value of the **signed** synchronized sum with a unit-Wiener four-label mark is at most
\[
                    C e^{-c u d}\,(1+N^4 e^{-c\sqrt{s}}).                  \tag{P4}
\]
This also holds with no centers, \(u=0\).

First, R5–R11 hold on this fixed tensor product. Use four independent comb fibres and the product frame, the second and fourth factors conjugated, with matrix-space dimension \(N^4\). The inserted symbol in R5 now has eight frequencies, and the same Gaussian and strip estimates ensure absolute summability in R6. More explicitly, expand in Fourier monomials before insertion. Each such monomial is a tensor of four single insertions. The zero-parameter normalized kernel is the fourfold tensor of the uninserted one-copy kernels. After subtracting the value of the symbol times the uninserted kernel, the order-\(\sqrt h\) term is odd under simultaneous transverse reflection: apply R7–R8 in each factor and telescope the tensor difference; its linear terms have one odd factor and the three other zero-order factors are even. The \(O(h)\) trace-class Wiener error follows by the same finite tensor expansion and summation of the strip Fourier majorants, since the per-frequency bounds in R8 multiply in the four independent frequency pairs. The normalized complement over n dates has the bound \(C(.22)^n\) exactly as in R10: in the fourfold product splitting there are at most 15 nonempty choices of complement subset, and consecutive terms with different subsets vanish. Thus the bounded inverse for the cyclic normalized recurrence, reflection cancellation in the scalars, and the squarefree inverse bound with weight 2 hold verbatim; all dimensions here are fixed independently of N. This gives the transfer of retained-word estimates, with a tail \(C N^4 2^{-k}\) for more than k omissions. The positive-law estimates here do not use any four-body trace asymptotic.

For a retained matrix word use the tensor of the two cross-character Weyl bases of R4. Put \(r_\pm=\max_{i=1,2}|(\rho_i)_q\pm(\rho_i)_p/\sqrt2|\), \(r=\max(r_+,r_-)\). Projection above \(R_*=N/100\) costs \(C b_j/t\) in squared norm by R12 and (P3), since one of the two chord frequencies is high; \(b_j\) denotes the squared norm loss of the input at that date. Use the forward cone \(r_+\ge r_-\) and the backward complement. The one-step leakage J5 persists: an analytic shift with total length \(\le10^{-4}L\) displaces each of the four linear coordinates by at most \(2\cdot10^{-4}L\), and paths with total kick length \(l\le10^{-4}r\) displace each by at most \(.002r\) in the two kicks combined. Both linear transports are by \(S^T\). The dominant coordinate expands by at least 5, with no wrap, as in J5. For the tail, expand the sum of the two commuting kick generators. A path still acts as a weighted permutation and has bound
\[
            t_*^l (10^6(r+l))^l\prod |g_{n_i}|/l!,
                  \qquad t_*=10^{-80}/(2\pi),
\]
using \(r<10^4l\) on the restricted tail columns; summing now uses \(2\sum|g_n|<4\). This gives \(C e^{-c L}\) just as in J5, in either direction. The isometric dilation J6 and clipping J7 therefore yield
\[
     \|P_{r\ge K} v_i\|^2
        \le C t^{-1}\sum_{|j-i|\le J_K} b_j + C e^{-cK},
 \qquad J_K=1+\lfloor\log_5(R_*/K)\rfloor,                               \tag{P5}
\]
on any retained centered window for \(1\le K\le R_*\). At most \(256 K^4\) modes lie below K. With \(K=k^{1/4}/1000\) for sufficiently large fixed \(k_0\le k\le N^4/2\), the low rank is \(<k\). J7–J8's exterior-power proof gives trace norm \(\le C(1+N^4 e^{-c\sqrt s})\) on a half word with at most \(m/(C_0\log N)\) omissions, taking \(C_0\) large: the block length is \(O(1+\log(N^4/k))\) and the dyadic rank sum is unchanged with \(N^4\) in place of \(N^2\).

Now use a sufficiently large **fixed** K in (P5). Each normalized low mode is a tensor of two normalized Weyls; on the first physical factor its frame marginal is bounded by \(C\,dz\). Thus any vector supported below K has frame mass on a ball of radius a in that factor at most \(C K^4 a^2\) times its squared norm, by Cauchy over the modes and the frame trace bound of A §3. Choose a small after K. For each marked date i with a fully retained centered window, a unit input either loses at least \(c_1 t\) on the window or (P5) forces the high part at i to have norm \(<.1\) with total norm \(>.9\). In the latter case its first marginal has mass bounded below outside the ball around \(z_i\) as in A §3, so its loss at i alone is at least \(c u\). This gives operator norm \(\le1-cu\) for the window. The windows are disjoint by the choice of \(C_*\). Use this estimate in the half word containing at least \(d/2\) centers, losing \(O(1)\) boundary windows, and the preceding trace norm estimate in the other half. For omission set E the additional factor is at most \(C e^{-c u d} e^{c' u |E|}\), since one omission spoils at most one marked window. We may decrease the numerical loss so \(e^{c'u}\le 2\). Sum with R10–R11; the tail \(C N^4 e^{-cm/\log N}\) is absorbed by decreasing constants as \(d\le 1+C m/\log N\). This proves (P4). Zero strength is covered by contraction.

## 3. Projection onto a histogram

It suffices to prove (P1) for a product of two characters \(D=\chi\otimes\bar\psi\), then use Minkowski. Choose a fixed maximal-cardinality spaced subset \(I\subset\mathcal I\). Condition on all matches outside I. Its image J is then fixed and \(I\to J\) is uniform; the conditioning will be harmless because the estimate is independent of J and of the revealed matches.

For a real \(u\ge0\) write \(p^{(1)}_u\) for the law of the sum of Poisson(u) independent uniform harmonics \(\{\pm e_1,\pm e_2\}\). Its characteristic function is \(e^{-u V_0(x,0)}\). Use independent edge labels with laws \(p^{(1)}_{(1-\epsilon)t(B_0)_{jk}}\) on all edges of \(B_0\) and independent labels of law \(p^{(1)}_u\) on permutation edges, where \(u=\epsilon t\). Let \(Z_\chi=\sum_X\beta(x)\chi(X)\prod_j e(n_j\cdot x_j)\) for total row labels \(n_j\), and use the analogous expression for column totals. As in (A3), the expectation of the row expression times the conjugate column expression is \(L_B(t;D)\). Take two independent copies of all labels, using primes for the second; write
\[
                  W_\chi=Z_\chi\overline{Z'_\chi}
\]
on the row side, with \(W_\psi\) on the column side. For fixed matching, \(|L_B|^2\) is exactly the expectation of \(W_\chi\overline{W_\psi}\). Call all edge labels except those on the d unrevealed matches the background. Conditional on the background, the remaining pairs of labels have common law
\[
                 p_h=p^{(1)}_u(h_1)p^{(1)}_u(h_2),
                           \quad h=(h_1,h_2)\in\mathbb Z^4 .
\]
For the row sites in I let \(H=(H_h)\) be their histogram, with probabilities \(P_H=d!\prod_h p_h^{H_h}/H_h!\). The column list at J is a uniform permutation of the row list, so conditional on the histogram the two lists are independent uniform arrangements. This assertion includes repeated values. Cauchy after conditioning gives
\[
 \mathbf E_\pi |L_B(t;\chi\otimes\bar\psi)|^2
       \le \mathcal M_\chi^{1/2}\mathcal M_\psi^{1/2},
 \quad
 \mathcal M_\chi=\sum_H P_H \|F_H\|_2^2,\qquad
 F_H=\mathbf E(W_\chi\mid H,\text{background}),                         \tag{P6}
\]
where the norm integrates over the background. The analogous column quantity \(\mathcal M_\psi\) needs no separation: by Jensen it is at most \(\mathbf E|W_\psi|^2=L_I(t;\psi\otimes\bar\psi)^2\le C(1+N^4 e^{-c\sqrt s})\). Here the subscript I in \(L_I\) denotes the identity matrix. Each complete marginal has independent site totals of law \(p^{(1)}_t\). We need an exponential improvement only on the row side.

Take independent phase variables \(z_h\) uniform on the circle, and \(z^H=\prod z_h^{H_h}\). Parseval gives
\[
 \sum_H P_H^2\|F_H\|_2^2
       =\int\left\|\sum_H P_H F_H z^H\right\|_2^2 dz
       \le C e^{-cud}\mathcal C_s,\qquad
                  \mathcal C_s=1+N^4 e^{-c\sqrt{s}}.                      \tag{P7}
\]
For each finite N the expansions are absolutely summable; one can equivalently use finite phase sets and pass to the limit. Indeed after taking the norm squared the four roots are ordered as in §2: \(x,y\) are the roots of \(W_\chi\), and \(x',y'\) of its conjugate. At every unselected date the resulting mask is \(e^{-t V}\), \(V=V_0(x,x')+V_0(y',y)\). At selected dates it is
\[
 e^{-(t-u)V}\,g_z(x,y)\overline{g_z(x',y')},\qquad
    g_z(x,y)=\sum_h p_h z_h e(h_1\cdot x-h_2\cdot y).
\]
All have uniform strip bounds, by the Poisson exponential moments. For \(0<u\le1\), \(p_0\ge e^{-2}\), and each positive unit coordinate vector in four dimensions has mass at least \(e^{-2}u/4\). In \(1-|g_z|^2\) use the average of half the squared phase difference for two independent labels. Retain the pairs consisting of zero and one such unit vector. This yields
\[
 1-|g_z(x,y)|^2\ge c u\{V_0(x,a)+V_0(y,b)\}
\]
for centers a,b determined by these phases. The same centers apply to \(x',y'\). Thus their product controls \(c u V\) and also localization of x at a. Combining with \(e^{-(t-u)V}\) proves (P3), since for \(0\le a_i\le1\) one has \(1-\prod a_i\ge \max_i(1-a_i)\). Apply (P4) to get (P7).

## 4. Recovering a single histogram weight

Write \(\lambda=ud\) in this section. If \(\lambda\le1\), Jensen as on the column side already suffices. Suppose \(\lambda>1\). The types live on an infinite alphabet; discarding a high-frequency tail by its original unweighted probability would not suffice for the signed sum. Instead, let R be any probability on this alphabet with \(R_h\ge c_1 p_h\) and \(\sum R_h e^{c_2 |h|_1}\le C_1\), where \(c_2\) exceeds \(4\pi\cdot10^{-4}\). Resample just the d row labels from R. Then
\[
                     \mathbf E_R |W_\chi|^2\le C\mathcal C_s.              \tag{P8}
\]
In fact this gives the same four-root product as before but with the selected mask
\[
       e^{-(t-u)V}
          \sum_h R_h e\big(h_1\cdot(x-x')-h_2\cdot(y-y')\big).
\]
It has the required strip bound provided \(c_2>4\pi\cdot10^{-4}\), which we henceforth take, for example \(c_2=1\). Decompose \(R=c_1p+(1-c_1)\widetilde R\). Its characteristic function has modulus at most \(1-c_1(1-e^{-uV})\), so (P3) without centers holds with strength comparable to t. This proves (P8). All tilt constants below can be fixed independent of d and u.

Put \(A_H=\sum_h |h|_1 H_h\). The contribution to \(\mathcal M_\chi\) of \(A_H>K\lambda\) is at most \(C e^{-c\lambda}\mathcal C_s\) for a sufficiently large constant K. Indeed Jensen bounds the contribution by the corresponding expectation of \(|W_\chi|^2\). Tilt by \(R_h=p_h e^{|h|_1}/Z\); then \(Z\le \exp(2u(e-1))\) by the two Poisson counts, and (P8) applies. Undoing the tilt costs \(Z^d e^{-K\lambda}\) on the stated event.

For any remaining histogram write \(q_h=H_h/d\), \(\mathcal D=\sum_{q_h>0}q_h\log(q_h/p_h)\). The specific tilt
\[
                R_h=\frac{p_h+\sqrt{p_h q_h}}
                           {1+\sum_l\sqrt{p_l q_l}}
\]
satisfies (P8) uniformly by Cauchy applied to the exponential moment of \(p_h^{1/2}q_h^{1/2}\), and \(R_h\ge p_h/2\). By \(1+\sqrt v\ge 2v^{1/4}\) and the denominator bound 2,
\[
 \sum_h q_h\log(R_h/p_h)\ge\mathcal D/4,\qquad
          P_H\|F_H\|_2^2\le C e^{-d\mathcal D/4}\mathcal C_s.              \tag{P9}
\]
The second inequality uses conditional Jensen and the likelihood ratio, constant on each histogram. No uniform lower bound on individual positive masses of p is required.

On \(A_H\le K\lambda\) the number of distinct nonzero labels present is \(O_K(\lambda^{4/5})\): a lattice ball of radius \(\lambda^{1/5}\) contains at most \(C\lambda^{4/5}\) labels, and larger ones spend at least that radius per occurrence. Every nonzero label used has length and count \(\le K\lambda\), and the zero count is determined by the others. Hence the number of possible histograms is
\(\le\exp(C_K\lambda^{4/5}\log(2+\lambda))\). Also Stirling's formula gives
\[
                   P_H^{-1}\le
       \exp\{d\mathcal D+C_K\lambda^{4/5}\log(2+\lambda)\}.
\]
In detail, with uniform Stirling constants the correction to \(d\mathcal D\) in \(-\log P_H\) is at most a constant times the support size plus \(\tfrac12\sum_h\log(H_h+1)-\tfrac12\log(d+1)\). The zero count's logarithm cancels against the negative last term; retaining a \(\log d\) loss here would not suffice when u is small.

Choose \(\alpha>0\) smaller than half the exponential constant in (P7). Histograms with \(d\mathcal D>\alpha\lambda\) cost \(C e^{-c'\lambda}\mathcal C_s\) in total by (P9) and the subexponential count. On the others the inverse probability bound converts (P7) to the same single-weight estimate. Thus \(\mathcal M_\chi\le C e^{-c'\lambda}\mathcal C_s\). Equation (P6) proves (P1), including zero strength by the Jensen case.

## 5. Critical integration

Up to \(t_0=A\log^2 N/N\) the argument of A §5 is uniform in **every** permutation, giving the term \(2m^{-2}L_0(D)\) with error \(O(1/\log N)\). For sufficiently large fixed A the square root of the parenthesis in (P1) is \(O(1)\) above \(t_0\). Apply Minkowski and integrate \(2t e^{-c\epsilon t d}\), costing at most \(C(1+\epsilon d)^{-2}\). This proves (P2).

## 6. Primitive restrictions

Use the uniform imprimitive and rotation estimates of A §6. Each imprimitive slice costs \(C N e^{-c s/\log N}\) and the double overlap \(C e^{-c s}\). Their squares are bounded as in (P1) after decreasing the constants, since \(\epsilon td\le C s/\log N\) and \(s/\log N\ge\sqrt s\) for \(s\ge\log^2 N\); below this threshold the right side absorbs \(O(N^2)\).

For the rotations write \(h_\ell=m-\sum_j b_{j,j-\ell}\) as in (A9). Those with \(h_\ell\ge m/2\) cost \(C m e^{-c s}\) in aggregate and hence fit (P1). For the others, condition as in §3 leaving only the d selected matches unexposed. Each lag's matched weight has the form \(a_\ell+\epsilon R_\ell\) where \(a_\ell\) is now fixed with \(\sum_\ell a_\ell=m-\epsilon d\), and \(R_\ell\) counts the selected matches agreeing with that offset. A candidate lag must have \(a_\ell>m/2-\epsilon d\ge m/3\) for large N since \(d=O(m/\log N)\), leaving at most two candidates. For each fixed candidate \(\mathbf E\binom{R_\ell}j\le1/j!\) by counting the possible j specified matches in a uniform bijection. Thus \(\mathbf E e^{v R_\ell}\le\exp(e^v-1)\) for \(v\ge0\). Since \(h_\ell\ge\epsilon(d-R_\ell)\), the square of the bound in (A9) has expectation \(O(e^{-c\epsilon t d})\). This proves (P1) for the restricted total. For (P2) the small-t deletions cost \(O((N+m)t_0^2)\) as in A §6, and changing the unmasked term costs \(O(1/N)\). The rest follows from the restricted (P1).

In particular the permutation conclusion is not a sum over matchings without normalization, a Boolean union of matching events, or a uniform claim for a matching selected after observing the phases. It controls the fraction of deterministic clock completions at the indicated raw scale.
