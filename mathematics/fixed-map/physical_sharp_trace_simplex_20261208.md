# Sharp trace simplexes and a positive three-anchor variance
8 December 2026.

**Scope.** The finite identities below hold for every unitary. The three-anchor estimate is an actual signed subtotal for the unchanged fixed-coupling odd-dimensional kicked cat. The sharp trace benchmarks are **necessary consequences** of full local factorial Sine₂ correlations through the stated order; they do not prove any such convergence for the fixed map. In particular neither the full pair law nor the Sine₂ problem is closed.

## 1. A finite sharp identity
Let \(\mu_N=N^{-1}\sum_j\delta_{z_j}\) on the unit circle, with unitary eigenvalues repeated according to multiplicity. Put \(t_h=\int z^h\,d\mu_N\), \(S_T=\sum_{h=1}^T|t_h|^2\), and \(Z_T(z)=\sum_{h=1}^T\overline{t_h}z^h\). For \(d\ge2\) define
\[
 C_{T,d+1}=\sum_{\substack{h_1,\ldots,h_d\ge1\\H=h_1+\cdots+h_d\le T}}
                 \overline{t_{h_1}\cdots t_{h_d}}\,t_H.
\]
Write \(C_T=C_{T,3}\). With Haar probability \(dm\) on the circle, there are exact identities
\[
 \int Z_T^d\overline{Z_T}\,dm=C_{T,d+1},\qquad
 \int Z_T\,d\mu_N=S_T,\qquad
 \int |Z_T|^2\,d\mu_N=S_T+2\operatorname{Re}C_T.
\]
The first uses Fourier orthogonality. In the last, the diagonal \(i=j\) of the expanded square gives \(S_T\), and \(i>j\) gives the conjugate of the cubic under \((h_1,h_2)=(j,i-j)\). In particular
\[
 2\operatorname{Re}C_T=S_T^2-S_T+V_T,\qquad
 V_T=\int |Z_T-S_T|^2\,d\mu_N\ge0.                                      \tag{1}
\]
Thus \(\operatorname{Re}C_T\ge-1/8\), on the original sharp triangle, without placing any sign on an individual triple. This is sharp: the two points \(e^{\pm i\pi/3}\) of equal mass at \(T=2\) give \(V_T=0\), \(S_T=1/2\), \(C_T=-1/8\).

## 2. Actual three-anchor conjunction
Use the signed modular Weyl word-pair expansion \(\nu\) of \(|\operatorname{Tr}U_N^m|^2\), \(N<m<2N\) and fixed \(\tau=10^{-80}\). Let \(F\) be the full forward-or-reverse near-match Boolean union of the [modular Weyl ramp](physical_weyl_dihedral_ramp_20261208.md), with mismatch density \(\delta\). Fix three adjacent source blocks \(A,B,C\) with lengths \(a,b,c\ge(\delta+\eta)m\) for fixed \(\eta>0\), and \(T=m-a-b-c\ge\eta m\). Let \(G_D\) mean that the source block \(D\) occurs in the target word at **some** target start (forward inside the block). All overlaps are allowed, and this is a Boolean event, not a sum over choices. Then the actual conjunction satisfies
\[
 \frac{\operatorname{Re}\nu((G_A\cap G_B\cap G_C)\setminus F)}{m}
  = \frac{\binom{T+2}{2}}{N^2}
       +\frac{S_T^2+3S_T+V_T}{2}+o(1),                                  \tag{2}
\]
uniformly on this band. Hence it has a strictly positive order-\(N\) lower bound throughout the band. This extends the *selected* reverse-order sector of the [physical wire calculation](physical_modular_switched_exterior_one_cycle_20261208.md) to the entire three-anchor conjunction. It does not bound the sign of the union, the no-anchor complement, or the full exterior.

**Disjoint placements and first occurrences.** Take the first target occurrence of each source block in the linear target clock order. For each of the \(m^3\) possible triples, expand the earlier exclusions into pure equalities. A nonleading term duplicates a source block at two different target offsets. The equality-graph bound in the wire calculation gives a factor \(p_{\max}^{\min(a,b,c)/4}\) before the \(N^2\) trace normalization; summing at most \(2^{3m}\) terms per triple is exponentially negligible. The same proof, expanding just one near-match sector \(F_i\), gives an exponent of order \(\min(a,b,c)-\delta m\) if not all three forward lags are equal. A reverse threshold also conflicts with a forward anchor except at at most two clocks, by the congruence between a translation and a reflection of the cyclic clock, so its intersections have the same exponential bound. The absolute pairwise overlap bound for \(F_i\) then removes the true union \(F\), without multiplying its thresholds. The \(m\) common-lag placements and their intersection with \(F\) both have signed mass \(m+O(e^{-\gamma m})\) by the single-root mismatch-pattern estimate with no holes on the anchors, so they disappear. For a disjoint triple, replace each matched block moment by its scalar depolarizing limit \(J\), with uniform exponential error, and use the exact cyclic wire rule. In the same cyclic order the source gaps are \((0,0,T)\), the target gaps \((h,l,T-h-l)\), and the factor is \(t_{-h}t_{-l}t_{h+l}\). Each pair of gaps occurs at \(m\) roots. The open axes contribute \(2mS_T\), and the positive interior contributes \(mC_T\). In the reverse cyclic order the single wire contributes exactly \(N^{-2}\) since the total exponent is zero. There are \(m\binom{T+2}{2}\) reverse placements.

**All overlapping placements.** Put \(r=a+b+c-\lvert A'\cup B'\cup C'\rvert\), where primes denote the target images. Disjoint source clocks make the equality graph a union of stars: multiplicity \(u\) at a target vertex costs \(p_{\max}^{(u-1)/2}\). Thus the signed bound per tuple is \(N^2 p_{\max}^{r/2}\). From the [actual kick participation estimate](physical_one_mark_ridge_collective_20261208.md), \(p_{\max}=O_\tau(N^{-1})\) and \(\sum p_w^2=O_\tau(N^{-1-\epsilon})\) for some \(\epsilon>0\). Summing \(r>R\) costs \(o(N)\) for any sufficiently large fixed \(R\).
For \(1\le r\le R\), cut at an uncovered target clock, which exists because \(T>0\). Since all lengths exceed \(2R\), no interval contains another, and a triple intersection would force the middle interval in the ordered starts to be entirely covered, contrary to \(r\le R\). Overlaps are boundary strips; the remaining exclusive cores are contiguous and of lengths at least \(a_i-2R\). Replace their independent moments by \(J\) as before. There are \(O_R(m^2)\) small-overlap tuples, since one sliver fixes a displacement up to \(O_R(1)\). Reverse cyclic order retains the wire factor \(N^{-2}\) even for arbitrary fixed unitary gap products, so it contributes \(O_R(m^2N^{-2}\sqrt{p_{\max}})=o(N)\). In the same cyclic order, two boundary overlaps give only \(O_R(m)\) tuples and cost \(O_R(m\sqrt{p_{\max}})\). In the remaining one-boundary same-order case the shared word \(H\) occurs twice in the source gap as \(H U^{u}H\) and once in the target gap as \(H\), where \(u\) is the corresponding source free gap. One cancels cyclically in the normalized paired gap trace. Summing the repeated letters leaves \(\operatorname{tr}_N(U^u D^r)\), where \(D=\sum_w p_w\alpha_w W_w M\), \(p_w=|\alpha_w|^2\). The other two gap traces have modulus at most one. Orthogonality gives
\[
 \|D\|_{\mathrm{HS},N}^2=\sum_w p_w^3\le p_{\max}\sum_w p_w^2,\qquad
 \|D\|\le\sqrt{p_{\max}},
\]
so the remaining \(O_R(m^2)\) terms contribute \(O_R(N^{1-\epsilon/2})=o(N)\). Summing the disjoint terms and applying (1) proves (2). The absolute estimates here are used to control *only the overlaps*, not to assign a sign to fixed-map histories.

## 3. Exact CUE reference, all fixed orders
Let \(P\) project onto Fourier modes \(0,\ldots,N-1\). For positive integer clocks \(h_i\) put \(H=\sum_i h_i\), \(h_J=\sum_{i\in J}h_i\). From the CUE Vandermonde density and its two determinant expansions, the trace moment-generating function is
\(\det(P\exp(f(z)+u z^{-H})P)|_{\operatorname{ran}P}\), where \(f=\sum_i s_i z^{h_i}\). At \(u=0\) the compressed exponential has determinant one and inverse \(P\exp(-f)P\): all shifts in either factor are nonnegative, so a path that has exited the upper end cannot return. Differentiate once in \(u\) and extract \(\prod_i s_i\) in
\(\operatorname{Tr}(P\exp(-f)P z^{-H}\exp(f)P)\).
Assigning a subset \(J\) to \(\exp(-f)\) yields sign \((-1)^{|J|}\) and intermediate shift \(-h_J\) on the trace input, with \((N-h_J)_+\) starting indices allowed. Therefore the exact unnormalized expectation is
\[
 \mathbb E_{\mathrm{CUE}}\!\left[\operatorname{Tr}U^{-H}\prod_i\operatorname{Tr}U^{h_i}\right]
     =\sum_J(-1)^{|J|}(N-h_J)_+.                                         \tag{3}
\]
Labelled variables allow repeated clocks. Put \(A_d(N,T)=N^{d+1}\mathbb E_{\mathrm{CUE}} C_{T,d+1}\). The generating series equals
\[
 \sum_{N\ge1,T\ge0} A_d(N,T) X^N Y^T
   =\frac{X Y^d(1-X)^{d-2}}{(1-Y)^{d+1}(1-XY)^d}.
\]
Indeed summing \((N-u)_+\) over \(N\) gives \(X^{u+1}/(1-X)^2\); the cumulative \(T\)-sum contributes \(1/(1-Y)\), and the signed subset sum factors into \(d\) copies of \(\sum_{h\ge1}Y^h(1-X^h)\). In particular
\[
 A_d(N,T)=\sum_{i=0}^{d-2}(-1)^{d-2-i}\binom{d-2}{i}
             \binom{N+i}{d-1}\binom{T-N+d-1-i}{d},                        \tag{4}
\]
taking a binomial to be zero when its upper index is less than its lower index. The cubic expectation is \((T-N)_+((T-N)_++1)/(2N^2)\). The continuum limit of (3) for \(T/N\to x>0\) is the simplex integral of \(\sum_J(-1)^{|J|}(1-\sum_{j\in J}y_j)_+\) over \(y_j\ge0,\ \sum y_j\le x\), equivalently
\[
 B_d(x)=\sum_{q=1}^{d-1}(-1)^{q+1}\binom{d-2}{q-1}
           \frac{(x-1)_+^{\,d+1-q}}{q!(d+1-q)!}.                          \tag{5}
\]
To integrate, discard the alternating affine part of \((1-u)_+=1-u+(u-1)_+\). For fixed \(|J|=j\ge1\) the cross-section with \(\sum_{J}y_i=u\) has volume density \(u^{j-1}(x-u)^{d-j}/[(j-1)!(d-j)!]\). Set \(u=1+v\), expand \((1+v)^{j-1}\), and integrate by the beta integral. The coefficient at \(q=j-1-l\) from \(v^l\) is proportional to \(j-q\); summing gives \(\sum_{j=q+1}^d(-1)^j\binom dj(j-q)=(-1)^{q+1}\binom{d-2}{q-1}\) for \(q\ge1\), and zero if \(q=0\).

## 4. Conditional deterministic transfer to the sharp cutoffs
Assume full unfolded anchored local factorial correlations through order \(k=d+1\) converge vaguely to Sine₂ on every compact spatial test. Distinct indices are required in each factorial measure, and repeats are allowed in the underlying empirical spectrum. No second-moment or higher hypothesis beyond those factorial laws is used below. Then for any \(T/N\to x>0\),
\[
 C_{T,k}\longrightarrow B_{k-1}(x)
\]
as a complex number, and for \(k=3\) the actual detector in (1) necessarily satisfies
\[
 V_T\longrightarrow
 \begin{cases}
 x^2/2-x^4/4,&0<x\le1,\\
 1/4,&x\ge1.
 \end{cases}                                                            \tag{6}
\]
This is a plateau of a positive *third-order detector*, not a claim about the pair form factor. Here are the sharp-edge details, since convergence on smooth frequency weights by itself is insufficient.

1. Divide the circle into \(N\) unfolded unit cells with counts \(n_i\). Then \(M_k=N^{-1}\sum_i n_i^k=O(1)\) by the factorial partition and bounded local factorial masses. Its tail \(M_{k,>K}=N^{-1}\sum_i n_i^k 1_{n_i>K}\) tends to zero uniformly in the iterated limit \(\lim_{K\to\infty}\limsup_N\). Indeed divide each unit cell into \(L\) equal pieces of counts \(m_j\); when \(n\ge2(k-1)L\), Jensen and \((m)_k\ge(m-k+1)_+^k\) give \(n^k\le2^k L^{k-1}\sum_j(m_j)_k\). The total same-subcell count divided by \(N\) is bounded by the anchored \(k\)-point factorial mass in \([-1/L,1/L]^{k-1}\). Its limiting density is continuous and vanishes at total coincidence. Thus that mass is \(o(L^{1-k})\) after taking \(\limsup_N\); let \(L\to\infty\).
2. The full pair law gives vague convergence of \(\sum_{h\ne0}|t_h|^2\delta_{h/N}\) to \(\min(|u|,1)\,du\). To see the required tail control, the full pair measure, including its diagonal, has uniform mass in every periodically extended unfolded unit interval: a specified interval sees at most three bin shifts, each bounded by \(\sum_i n_i^2\) by Cauchy. Vague convergence then extends to Schwartz tests and one-dimensional Poisson summation gives the time measure. In particular \(S_T\to b(x)=\int_0^x\min(u,1)\,du\). For a real smooth cutoff \(\phi_\delta\) in \((0,x)\) equal to one except within \(2\delta\) of the endpoints, with uniformly bounded variation, the edge field \(E=Z_T-Y\), \(Y=\sum_h \phi_\delta(h/N)\overline{t_h}z^h\), consequently satisfies \(\limsup_N\|E\|_{L^2(dm)}^2=O_x(\delta)\).
3. Reproduce the bounded frequency band by convolution of \(\mu_N\) with a smooth compact frequency multiplier equal to one on \([-x-2,x+2]\) in \(h/N\). Its kernel is bounded by \(C N/(1+N\operatorname{dist}(\theta,\mathbb Z))^2\) in turn coordinates, by Poisson summation. The output on bin \(i\) is bounded by \(C\sum_j n_j/(1+\operatorname{dist}_N(i,j))^2\). Split the input into bins of count \(\le K\) and \(>K\). The first output has \(L^\infty\) norm \(O(K)\), and the second has \(L^k\) norm to power \(k\) at most \(C M_{k,>K}\) by discrete Young. Uniformly bounded-variation Fourier multipliers are bounded on \(L^k,L^{2k}\), by the \(L^p\) bound for the Riesz projection and summation by parts. One elementary proof of the required bounds uses the circle Hilbert transform \(H\): for real trigonometric \(f\), integrate \((f+iHf)^{2n}\), which has only nonnegative frequencies and constant term \((\int f)^{2n}\). Isolating \(\int(Hf)^{2n}\) and using Hölder gives \(X^{2n}\le C_n(1+X^{2n-2})\) for \(X=\|Hf\|_{2n}/\|f\|_{2n}\) when \(X\ge1\); the intermediate exponents follow by interpolation. Complex inputs follow by separating real and imaginary parts. Thus the low-count part of \(E\) has \(L^{2k}\) norm \(O(K)\); its high-count part has \(L^k\) norm to power \(k\) at most \(C M_{k,>K}\). Splitting at \(|E|=L_0\) and using these bounds gives
\[
 \|E\|_k^k\le L_0^{k-2}\|E\|_2^2+C_k K^{2k}/L_0^k+C_k M_{k,>K}.
\]
Take \(\limsup_N\), then \(\delta\downarrow0\), \(L_0\to\infty\), \(K\to\infty\), in this order. Hence the sharp field is approximated in \(L^k(dm)\) by the smooth field, while both \(L^k\) norms are bounded by \(C M_k^{1/k}\).
4. The Haar identity in §1 and Hölder transfer the sharp cubic and all fixed-order simplexes to the corresponding smooth trace products. For the smooth field the time weight is \(\phi_\delta(\sum u_i)\prod_i\phi_\delta(u_i)\); its \(d\)-dimensional inverse Fourier transform is Schwartz. Poisson summation pairs its periodization with the ordinary anchored difference measure. Repeated indices are handled by factorial partitions. The mass in any unit box of unfolded differences is bounded by a fixed multiple of \(M_k\), because a prescribed bin shift tuple counts at most \(\sum_i n_i n_{i+p_1}\cdots n_{i+p_d}\le \sum_i n_i^k\) by Hölder. Thus all Schwartz tails are controlled, and the smooth moments converge to the same limit as their finite CUE expectations. The latter comparison uses the explicit CUE projection kernel, whose scaled factorial determinants converge locally to Sine₂ and are bounded by one. For removing the edge in CUE expectation use \(\mathbb E M_{k,>K}\le \mathbb E M_{k+1}/K=O(1/K)\) and the finite form factor \(\mathbb E|t_h|^2=\min(N,|h|)/N^2\) for \(h\ne0\) (the second projection cumulant). The same edge inequality and Hölder on the joint spectral/Haar space justify replacement in expectation. Equations (3)–(5) now identify the hard limit. Finally (1) gives (6) from \(2B_2(x)+b(x)-b(x)^2\).

The pair law alone does **not** provide the required local \(k\)-point tail control. The spectral hypotheses in §4 have not been verified for the literal fixed map. The exact finite lower bound in (2) is independent of them.
