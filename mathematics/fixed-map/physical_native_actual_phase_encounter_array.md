# Actual sector phases conditioned on the entire critical encounter array

12 December 2026. **BGS-TRACE-624**, after [the asynchronous marked process](physical_native_asynchronous_poisson_clusters.md) (P), [the transverse pair limit](physical_native_transverse_pair_zoom_weibull.md) (T), and global assignment I. This uses the actual complex fixed-map coefficients, the exact all-character Bloch cap and odd/even auxiliary plane replication. It is not a trace-scale bound on the full signed energy or an eigenphase law.

## 1. Statement

Use odd \(N\to\infty\), \(m\asymp N\), fixed \(\tau=10^{-80}\), the original \(F\), and \(\beta(p)\) at physical periodic roots as in I. Write
\[
 b_p=|\beta(p)|,\quad Z_m=\sum_p b_p,\quad
 w(p)=b_p/Z_m,\quad \zeta(p)=\beta(p)/b_p .
\]
This phase is defined at every root for all sufficiently large \(N\), by the uniform asymptotic in I (1). The roots \(x,y\) are independent under \(w\otimes w\). Put \(x_i=F^i x,\ y_j=F^j y\), cyclic dates. Let \(\mathcal E=(1_{\{d(x_i,y_j)\le\delta\}})_{i,j\bmod m}\) be the complete **labelled** binary matrix, at \(\delta\asymp m^{-2/d_2}\) with \(d_2\) of P. No averaging of positions or phases is performed.

For every fixed integer \(k\ne0\),
\[
 \sup_{|G|\le1}\left|
    \mathbb E\{\zeta(x)^k G(\mathcal E,y)\}\right|
       \longrightarrow0 .
 \tag{A1}
\]
Here \(G\) may be **any** function of the full array and the entire independent target root \(y\), and may vary with \(N\). There is also the reversed version. Thus for any fixed continuous \(f\) on the two phase circles,
\[
 \sup_{|G|\le1}\left|
 \mathbb E\{G(\mathcal E)[f(\zeta(x),\zeta(y))-\int f\,d{\rm Haar}^{\otimes2}]\}
            \right|\longrightarrow0.
 \tag{A2}
\]
In particular at \(\delta=s m^{-2/d_2}\), fixed \(s>0\), the two sector phases are asymptotically independent Haar variables jointly independent of the limiting Poisson start counts and compound-Poisson matching cardinalities in T. One may condition (A2) on **any** sequence of array events whose probabilities stay bounded below, including emptiness and nonemptiness at this scale. The full-array statement is stronger than convergence jointly with a finite list of count statistics. It is weak for the angular variables; finite phase laws cannot converge to Haar in total variation. All results remain valid on restricting to distinct primitive orbits.

For the signed first harmonic, (A2) implies
\[
 \sup_{|G|\le1}\left|\sum_{x,y}\beta(x)\overline{\beta(y)}G(\mathcal E)\right|
                 =o(Z_m^2).
 \tag{A3}
\]
This is **normalized cancellation**, not \(o(N)\): \(Z_m^2\sim e^{2mP}\). A separate raw polynomial estimate for a fixed number of smooth local encounters, not arbitrary Boolean decisions on the entire array, is given in §3.

## 2. A weighted Wiener estimate for the actual conjugacy

Write \(L=S^{-1}\) for the integral bare map, here not the logarithm of \(m\), and let \(H=\mathrm{id}+u\) be the structural conjugacy from \(L\) to \(F\). Use \(e(s)=e^{2\pi i s}\) and
\[
 \|v\|_{\mathcal A_s}=\sum_{n\in\mathbb Z^2}(1+|n|_1)^s|\widehat v(n)|,\qquad
 s=1-10^{-30},\qquad \mathcal A=\mathcal A_0 .
\]
Use the maximum component norm on vector-valued functions. In this section the symbol \(s\) denotes the Wiener exponent, unrelated to a radius multiplier. The weight is submultiplicative. We have
\[
 u\in\mathcal A_s,\qquad
 \|e(n\cdot H(\cdot))\|_{\mathcal A}
       \le C(1+|n|_1)^{1/s}.
 \tag{A4}
\]

Here are quantitative details. As in **physical_primitive_diagonal_phase_modulus_joint_20261208.md** §2, solve
\(u\circ S-Su=R_\tau\circ(\mathrm{id}+u)\) for \(F^{-1}x=Sx+R_\tau(x)\). The stated complex strip estimate gives \(\|R_\tau\|_\infty\le10^5\tau\) on the strip of width \(\rho=10^{-4}\) (this is also immediate by integrating the finite Fourier Hamiltonian vector field on a slightly larger strip). Thus its Fourier coefficients obey \(10^5\tau e^{-2\pi\rho|n|_1}\). The inverse of the left side in \(\mathcal A_s\) has norm at most
\[
 \frac{100}{1-\lambda^{-(1-s)}}<10^{33},\qquad \lambda=3+2\sqrt2.
\]
Indeed diagonalize \(S\): the stable solution on input \(g\) is \(\sum_{j\ge1}\lambda^{-(j-1)}g_s\circ S^{-j}\), and the unstable solution is \(-\sum_{j\ge0}\lambda^{-j-1}g_u\circ S^j\), with the corresponding projections. The projection norms are at most 3 and \(\|S^{\pm j}\|_\infty\le3\lambda^j\) by the explicit eigenbasis. Thus pulling back a Fourier series costs at most \((3\lambda^j)^s\), proving the estimate by geometric summation.

For \(\|u\|_{\mathcal A_s}\le\rho/4\), substitution in the \(n\)-th mode costs at most \((1+|n|_1)^s e^{2\pi |n|_1\rho/4}\); its Lipschitz bound in \(u\) gains a factor \(2\pi|n|_1\). Both the norm and Lipschitz constant of the right side are \(\le10^{25}\tau\): bound the sums by \(10^5\tau\sum_n (1+|n|_1)(1+2\pi|n|_1)e^{-\pi\rho |n|_1}\), using \(4j\) sites at positive length \(j\) and \(\sum_{j\ge1}j^3 z^j\le6/(1-z)^4\). After inversion this is \(<10^{-21}\), so contraction gives the small real solution, equal by uniqueness to the actual conjugacy correction. No derivative of the conjugacy is used.

For the second assertion of (A4) set \(R=(1+|n|_1)^{1/s}\), and split \(u=u_{\le R}+u_{>R}\) by frequency length. The exponential of the tail has \(\mathcal A\)-norm \(\le\exp(C |n|_1 R^{-s})=O(1)\). The truncated function is real on the real torus. On the complex strip of width \(1/R\) its imaginary part is \(O(R^{-s})\), since each difference from its value on the real part costs \(O(|j|_1/R)\) per retained coefficient. Thus \(|e(n\cdot u_{\le R})|\) is bounded by a fixed constant throughout that strip. Parseval on the four imaginary translates \((\pm1/R,\pm1/R)\) bounds its Fourier coefficients \(a_j\) by \(\sum_j |a_j|^2 e^{4\pi|j|_1/R}\le C\). Cauchy–Schwarz gives \(\sum_j|a_j|\le C R\). The bare character has norm 1, proving (A4). The simpler value \(s=1/2\) would also suffice everywhere below.

## 3. Exact angular cap and a raw polynomial signed test

We use **physical_primitive_diagonal_phase_modulus_joint_20261208.md** §1 (2)–(4) and §4 (8). For clarity about the scope: on \(\mathcal F_m=\mathrm{Fix}(L^m)\) the auxiliary coefficient \(b_{K,m}\) is the same **plane** geometric sector at \(h_K=(2\pi K)^{-1}\), not a claim that the original odd-\(N\) operator has been defined at even dimension. For every integer \(K\ge1\),
\[
 \left|\sum_{z\in\mathcal F_m} b_{K,m}(z)\xi(z)\right|\le K
 \quad\text{for every character }\xi\text{ of }\mathcal F_m .
 \tag{A5}
\]
Indeed the adjusted lattice operators \((-1)^{K n_q n_p}\mathcal T_n\) form a genuine representation, and \(L\equiv I\bmod2\) preserves the adjustment. A character of \(\mathbb Z^2/(L^m-I)\mathbb Z^2\), identified with the root-label dual by \(n\mapsto(L^m-I)^{-1}n\bmod1\), gives a compatible invariant comb. Plane covariance and unitarity induce the return on its \(K\)-dimensional fiber; taking its trace gives the marked sum up to the common phase, by the cited coherent unfolding. Only integer \(K\) is needed here, including when \(K=|k|N\) is even. At original odd \(N\), \(b_{N,m}(z)\) equals \(\beta(H z)\) up to one unit scalar independent of \(z\). Restricting arbitrary torus Fourier modes to \(\mathcal F_m\) thus costs at most \(N\) for the original signed sum. These exact cap statements require no clock cutoff.

For any integer clock lists \(i_a,j_b\), and a function \(A\) in the corresponding separate physical variables, define
\[
 \|A\|_{\rm sep}=\sum_{\mathbf n}|\widehat A(\mathbf n)|
                            \prod_a(1+|n_a|_1)^{1/s},
\]
with one factor for **each** torus variable. Substituting \(H(L^{i_a}z),H(L^{j_b}z')\) gives ordinary product Wiener norm at most \(C^l\|A\|_{\rm sep}\), where \(l\) is the number of variables. This follows modewise from (A4), multiplication and the \(\mathcal A\)-isometry of each integral unimodular pullback, regardless of clock gaps or repetitions. Therefore
\[
 \left|\sum_{x,y}\beta(x)\overline{\beta(y)}
                 A((x_{i_a})_a,(y_{j_b})_b)\right|
           \le C^l N^2\|A\|_{\rm sep}.
 \tag{A6}
\]
This is an unnormalized bound. In particular for fixed \(r\), take a product over \(\ell=1,\ldots,r\) of smooth periodized displacement kernels \(f_\ell((x_{i_\ell}-y_{j_\ell})/\delta)\), with \(f_\ell\in C_c^\infty(\mathbb R^2)\), \(0<\delta<1\). Use standard torus coordinates and absorb any fixed eigenbasis change into the kernels. The bound becomes
\[
 C_{r,f}N^2\delta^{-2r/s},
 \tag{A7}
\]
since one displacement contributes \(\delta^2\sum_n|\widehat f_\ell(\delta n)|(1+|n|_1)^{2/s}=O_{f_\ell}(\delta^{-2/s})\). Thus the raw signed sum is polynomial for each fixed number of smooth local factors at every polynomial aperture, including \(m\asymp N\). For \(s=1/2\) this gives the less sharp \(\delta^{-4r}\). Neither bound evaluates the signed sum.

## 4. Fixed harmonics and finite encounter intersections

Let \(k>0\) be fixed and \(h_N=(2\pi N)^{-1}\). The exact plane coefficient comparison gives
\[
 b_x\zeta(x)^k =
 c_{k,N,m}\ b_{kN,m}(z)
       \exp\!\left(i(k-1/k)h_N S_m b(z)\right)
       (1+O_k(m/N^2+e^{-cm})),\qquad x=Hz,
 \tag{A8}
\]
with \(|c_{k,N,m}|=1\) common and \(b\) a continuous real subprincipal observable on the bare torus, unrelated to \(b_x\). The action including the lattice winding sign is \(e(K A(z))\) at dimension \(K\), \(A=S_n^{\rm crit}+n_q n_p/2\bmod1\). It cancels exactly when comparing the \(k\)-th harmonic at \(N\) to the plane sector at \(kN\). The leading modulus \(e^{-S_m\phi/2}\) occurs **once** on both sides. The subprincipal phases are \(k h_N S_m b\) and \((h_N/k)S_m b\), respectively. This is the same pointwise computation as the cited (8), here with one fewer real modulus. The cited expansion sums a uniform one-step \(O(h_K^2)\) log remainder over \(m\) clocks and an exponentially small transverse term, so it applies on any fixed compact Heisenberg band, as in I §1. Negative harmonics follow by conjugation. For \(k=1\) use the exact equality with \(b_{N,m}\), without the error or subprincipal factor.

For fixed \(\epsilon>0\), replace \(b\) by a real trigonometric polynomial within \(\epsilon\) in the uniform norm. In (A8) this produces a pointwise residual bounded by \(C_k(\epsilon+N^{-1})b_x\), since \(m h_N=O(1)\). The corrected multiplier of \(b_{kN,m}\) has \(\mathcal A\)-norm \(\le\exp(C_k\|b_\epsilon\|_{\mathcal A})\) independent of \(N,m\), by the isometry of \(L\). Thus for a nonnegative test \(0\le A\le1\) as in §3 with finitely many positions, uniformly in a fixed target \(y\),
\[
 \left|\sum_x w(x)\zeta(x)^k A(x,y)\right|
 \le C_{k,\epsilon,l}\frac N{Z_m}\|A\|_{\rm sep}
       +C_k(\epsilon+N^{-1})\sum_x w(x) A(x,y).
 \tag{A9}
\]
It suffices here to expand only the first-root variables by (A4); the displayed larger separated norm works uniformly in the second-root values. For \(k=\pm1\) the second term is zero and the first constant needs no \(\epsilon\). This distinguishes the **exponential cap term** from mere \(o(1)\) after modulus and subprincipal comparisons for general harmonics.

Fix a maximum length \(K_0\) independent of \(m\), and let \(I_p\) now denote a **true** start at position \((i,j)\) of length \(1\le k'\le K_0\), where \(p=(i,j,k')\). A fully occupied cyclic diagonal has no start. For a fixed number \(r\) of distinct indices let \(I_B=\prod_{p\in B}I_p\), \(|B|=r\). Smooth each of its \(O_{r,K_0}(1)\) distance inequalities with values in \([0,1]\), changing it only when the separation lies within \(\eta\) of \(\delta\). Convolving a torus ball indicator with a nonnegative smooth approximate identity of support radius \(\eta/2\) works, using its complement for strict outside. The separated Fourier norm of the resulting product is at most \(C_{r,K_0}\eta^{-C_{r,K_0}}\), by the rapid Fourier decay of the mollifier; each displacement mode on two variables contributes \((1+|n|_1)^{2/s}\). Treat repeated variables as separate slots at substitution.

Take \(\eta=e^{-\epsilon_0 m}\) for a sufficiently small fixed \(\epsilon_0>0\) depending on \(r,K_0\). For the two actual roots the probability of changing a specified comparison is \(O(e^{-c_{\epsilon_0}m})\): use the annulus estimate (P7) at \(2\eta\) after enclosing it by two windows of radius \(\lfloor m/8\rfloor\) whose projection uncertainty is \(O(5^{-m/8})=o(\eta)\). The cyclic one-block comparison with the complementary free gap of order \(m\), the **pointwise relative** comparison to real periodic weights and the exponentially small code-boundary correction give the required upper. There is no additive \(O(1/N)\) probability cost here. Choose also \(\epsilon_0\) sufficiently small that \(\eta^{-C_{r,K_0}}/Z_m\le C e^{-mP/2}\). Applying (A9), averaging over \(y\), and adding back the changed comparisons yields
\[
 \sum_y w(y)\left|\sum_x w(x)\zeta(x)^k I_B(x,y)\right|
 \le C_{k,\epsilon,r,K_0} e^{-c_{r,K_0}m}
      +C_k(\epsilon+N^{-1})\Pr\{I_B=1\}.
 \tag{A10}
\]
For \(k=\pm1\) only the exponential term remains. This fixed-tuple bound is for **normalized** hard intersections; the raw polynomial bound (A7) was for smooth tests.

## 5. All fixed factorial moments, not just a TV approximation

Let \(A_m=\sum_p I_p\) for the finitely many admitted lengths. For each fixed \(r\),
\[
 \mathbb E\binom{A_m}{r}
      =\frac{\lambda_{m,K_0}^r}{r!}+o(1),\qquad
 \lambda_{m,K_0}=m^2\sum_{k'=1}^{K_0}\Pi_{k'}\le C .
 \tag{A11}
\]
Small TV error in (P1) alone would not prove this. We give the additional argument.

First work under the two symbolic periodic laws, mapping their full paths to physical coordinates. For the actual laws the pointwise relative error \(O(1/N)\) applies to each nonnegative joint indicator, with a total boundary correction \(O(m^{2r}e^{-cm})\) across tuples. For the factorial moment we may replace true starts by the inner indicators requiring the start for every extension of the two centered windows of radius \(h=\lceil C_r\log m\rceil\). Indeed choose \(C_r\) large enough for positional precision \(o(m^{-10r-10})\) at all shifts \(-1,\ldots,K_0\); the shell argument of P (P8) then gives \(o(1)\) after the \(O_{r,K_0}(m^{2r})\) tuple union or summation. The same approximation holds under independent stationary blocks. Increase \(G=\lceil C'_r\log m\rceil\) so \(G-2h-3\) suffices for the relative periodic comparisons of P §3.

Consider an ordered tuple of \(r\) distinct marked indices. Group the first-date positions into clusters generated by cyclic distances \(\le G\), and do the same for second-date positions. Each cluster with its padded windows fits in a cyclic interval of length \(O_{r,K_0}(\log m)\); different clusters in one list have free gaps at least \(G-2h-3\). Make a bipartite graph with clusters as vertices and the selected comparisons as edges. Repeated positions are allowed but conflicting lengths at the same pair give zero. By the relative atom comparison of P §3 we may compute joint probabilities, up to \(1+o(1)\) uniformly, using an **independent stationary two-sided sample for each cluster** and the corresponding offsets for its dates. Thus graph components are independent in this comparison. With \(v\) vertices in total the number of placements for any fixed combinatorial configuration is \(O_{r,K_0}(m^v(\log m)^{2r-v})\), choosing one date per cluster and all other dates within \(rG\) of it. Only finitely many configurations occur for fixed \(r,K_0\).

For a connected component with \(v'\ge3\) vertices, impose the first edge at cost \(\le\Gamma_1\le C m^{-2}\), then expose vertices along a spanning tree, each new independent stationary sample being constrained to a \(\delta\)-ball at one date. This costs \(C\delta^{d_-}\) per new vertex by IV (28). Since \(2d_-/d_2>1\), the component's probability is \(O_{r,K_0}(m^{-v'-c})\) for some fixed \(c>0\). For two vertices with at least two distinct edges, their offsets are both \(O_r(\log m)\); the double-start estimates of P §4 give \(O_r(m^{-2-.03})\) for these two independent stationary samples. Here the inner indicators guarantee genuine starts, so close synchronous duplicates are excluded. Explicitly one offset of magnitude \(\ge\lfloor.04\log m\rfloor\) costs \(O(m^{-2.0416})\) by the two Bowen windows; if both offsets are smaller, unequal ones force the approximate short-period return at cost \(O(m^{-.70}\delta^{d_-})\), and equal nonzero ones are impossible. A two-vertex one-edge component costs \(O(m^{-2})\). Thus every tuple with at least one nonsingle-edge component contributes \(o(1)\) in total, paying all fixed logarithmic factors.

The remaining ordered tuples have each coordinate list pairwise \(G\)-separated. For each fixed list of lengths they number \(m^{2r}(1+O_r(G/m))\). Their events are jointly comparable with relative \(1+o(1)\) to the products of the independent stationary inner probabilities, and replacing these by \(\Pi_{k'}\) costs \(o(1)\) in the total by the chosen fine shell precision. Summing and dividing by \(r!\) proves (A11).

Summing (A10) over all size-\(r\) subsets costs at most a polynomial on the exponential term and at most \(C_k(\epsilon+N^{-1})\mathbb E\binom{A_m}{r}\) on the other. First send \(m\to\infty\), then \(\epsilon\downarrow0\). For \(r=0\) use (A9) with constant test. Hence
\[
 \sum_{|B|=r}\sum_y w(y)
       \left|\sum_x w(x)\zeta(x)^k I_B(x,y)\right|\longrightarrow0
 \qquad(r\text{ fixed}).
 \tag{A12}
\]

## 6. From intersections to the complete observed array

For each set \(B\) of \(r\) indices the indicator that **exactly** \(B\) occurs has the inclusion-exclusion approximation
\[
 \sum_{j=0}^{J-1}(-1)^j\sum_{\substack{C\cap B=\varnothing\\ |C|=j}} I_{B\cup C},
\]
with absolute error at most \(I_B\binom{A_m-r}{J}\) when \(B\) occurs and zero otherwise. This is the elementary alternating binomial remainder, valid without any independence. After multiplying by \(\zeta(x)^k\), taking the absolute conditional sum over \(x\), then summing over \(y\) with weights \(w(y)\) and over all \(|B|=r\), the finite approximation tends to zero by (A12): each size-\(r+j\) term occurs at most \(\binom{r+j}r\) times. The error is at most
\[
 \binom{r+J}r\,\mathbb E\binom{A_m}{r+J}
 \le \frac{C^{r+J}}{r!J!}+o(1)
\]
by (A11). Let \(J\to\infty\) **after** \(m\to\infty\), then sum over fixed \(r\) up to a cutoff and use \(\Pr(A_m>R)\le C/R\). This proves (A1) for the complete labelled array of starts through any fixed length \(K_0\), uniformly over all bounded functions of it and of \(y\).

With probability at least \(1-Ce^{-c K_0}-o(1)\), no longer start or fully occupied diagonal occurs, by P §4–5 and (P5), since \(m^2\Gamma_1=O(1)\). Equivalently a longer run forces an occupied fragment of length \(K_0+1\), whose expected number is at most \(C m^2\Gamma_{K_0+1}+o(1)\) by a finite-word enclosure. Off this exception the full matrix \(\mathcal E\) is reconstructed by filling the indicated diagonal fragments from the retained starts. Sending \(K_0\to\infty\) proves (A1). Reversing the samples and approximating any continuous two-angle test by a finite Fourier polynomial proves (A2): if the first harmonic index is nonzero absorb the second factor into \(G(\mathcal E,y)\), and otherwise exchange the samples. Bounded tests are unaffected in the limit by primitive-distinct conditioning by I §1.

The proof uses **only fixed orders** before sequential limits. No rate for the full hard array, no uniformity over growing harmonics, and no bound of order \(o(N)\) for its raw signed contribution is inferred. The Fourier cap, raw polynomial smooth bound and normalized full-array limit are distinct statements.
