# Native marked clock sparsity and exact hard-void Pell harmonic jumps

**Registry:** BGS-TRACE-1558.

**Scope.** These deterministic statements concern the unchanged zero-character operator \(U_N=e^{iN10^{-80}A_N}M_N\), \(N=41^n\). They use registered actual short-clock and algebraic rigidity results. No auxiliary ensemble or altered unitary enters. They do not prove a persistent marked amplitude at any fixed Pell harmonic or evaluate the original canonical energy.

Put \(T=5N/41\), \(D=N/T=41/5\), and \(e(t)=\exp(2\pi it)\). Here \(T\) is the true scalar-return clock of the bare cat; the full kicked propagator is not assumed periodic at \(T\). Write the native eigenvalues as \(\lambda_j=e(x_j/N)\), \(x_j\in[0,N)\), and let \(\operatorname{tr}_N=N^{-1}\operatorname{Tr}\). All historical native input citations below are pinned to main commit 91d25a6b39052faefd2650cfec09c28cf475b730.

## 1. Unconditional logarithmic Bessel bound for all spectral marks

Let \(q=q_N=\lfloor(1/P+a)\log N\rfloor\), using the positive constants \(P,a,b\) of [TRACE-651, (L1)](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/physical_native_raw_leclerc_pressure_prefix.md). Its actual trace bound is \(|\operatorname{tr}_N U_N^j|\le C N^{-b}\) for \(1\le |j|\le q\) and sufficiently large native \(N\); negative clocks follow by unitarity.

For arbitrary possibly spectrum-dependent marks \(G_j\in\mathbb C\), let
\[
 P_m^G=N^{-1}\sum_{j=1}^N G_j\lambda_j^m,\qquad
 s_G^2=N^{-1}\sum_{j=1}^N|G_j|^2 .
\]
This covers bounded local Palm marks \(G_j=G(\tau_{x_j}X_N)\) of the native eigenvalue configuration \(X_N\), with no independence assumption.

**Proposition 1.** Uniformly over every integer start \(M\), integer interval length \(L\ge1\), and choice of marks,
\[
 \sum_{j=0}^{L-1}|P_{M+j}^G|^2
       \le \lceil L/q\rceil(1+CqN^{-b})s_G^2.                   \tag{1}
\]
The same result holds for \(P_m^G=\operatorname{tr}_N(U_N^m X)\), \(s_G=\|X\|_{2,N}\), for an arbitrary matrix \(X\) and normalized Hilbert--Schmidt norm.

*Proof.* The \(q\) unit vectors \(U_N^{-(M+j)}\), \(0\le j<q\), in the matrix Hilbert space have Gram entries \(\operatorname{tr}_N U_N^{i-j}\). The diagonal equals 1, all off-diagonal entries have modulus at most \(CN^{-b}\); the Schur row-sum bound on the positive Gram is \(1+CqN^{-b}\). Bessel's inequality gives
\[
 \sum_{j=0}^{q-1}|\langle U_N^{-(M+j)},X\rangle|^2
                  \le(1+CqN^{-b})\|X\|_{2,N}^2 .
\]
Take \(X\) diagonal in the Floquet eigenbasis with entries \(G_j\). Divide a general interval into consecutive pieces of length at most \(q\). \(\square\)

For \(|G_j|\le1\), each window of \(q\) consecutive clocks, including starts \(M=kT\), contains at most \((1+o(1))/\delta^2\) normalized marked amplitudes of modulus at least fixed \(\delta>0\). Its mean squared marked amplitude is \(O(1/\log N)\), even for a mark chosen using the full actual spectrum and then held fixed across that clock window. This is the marked/operator extension of the established short-clock Gram argument. It does **not** control the single distinguished clock \(kT\). For bounded origin functions their Fourier coefficients already have a global Parseval bound, so (1) is useful precisely for the atomic spectral/Palm marks rather than as an improvement of Parseval.

## 2. Arithmetic inputs and exact finite hard-void aliases

[FM-008](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/frozen_algebraic_spectral_simplicity.md) gives, for the present odd \(N\) with \(7\nmid N\), a simple native spectrum whose distinct eigenvalue ratios are transcendental, and simple algebraic eigenvalues of \(A_N\) and nonzero principal minors of \(M_N\) in its eigenbasis. The stronger projective independence is [TRACE-1005](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_projective_phase_independence.md). Only the pair-ratio statement is required to separate endpoints below. For exact nonzero Fourier coefficients we use the following extension of the first-power linear independence already proved in [TRACE-1089, §4](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/exact_native_pell_lift_barrier_and_intertwiner.md).

**Lemma 2.** At every native \(N=41^n\), the \(N\) numbers \(\lambda_j^m\) are linearly independent over \(\overline{\mathbb Q}\) for every nonzero integer \(m\).

*Proof.* Choose an algebraic orthonormal kick eigenbasis (algebraic Gram--Schmidt and normalization). As in TRACE-1089 §4, write the distinct real algebraic kick eigenvalues \(a_i\) as integer combinations of a rational basis of their span after absorbing a common denominator. At nonzero algebraic parameter \(N10^{-80}\), the corresponding exponential variables are algebraically independent by Lindemann--Weierstrass: distinct Laurent monomials have distinct algebraic exponents. A proposed relation \(\sum_i c_i\lambda_i^m=0\) with algebraic \(c_i\) not all zero gives the symmetric expression \(\prod_{\pi\in S_N}\sum_i c_i\lambda_{\pi(i)}^m=0\). Express it through elementary secular coefficients, multiplying by the requisite nonzero determinant power for \(m<0\). Algebraic independence transfers its asserted vanishing to an identity in the formal exponential variables. Evaluate on a generic positive toric ray on which the distinct \(a_i\) have distinct growth scores. As in TRACE-1089 §4, order the distinct scores \(w_1>\cdots>w_N\). The nonzero principal minors imply that the \(k\)-th elementary coefficient along the ray of parameter \(r\) is \(b_k r^{\sum_{j\le k}w_j}(1+o(1))\), \(b_k\ne0\), by its unique largest subset. For a test radius \(r^a\) with \(w_{k+1}<a<w_k\), the \(k\)-th term of the monic secular polynomial dominates all other terms uniformly on that circle; Rouché gives exactly \(N-k\) roots inside. Varying the test exponents (also outside the extreme scores) shows the successive root moduli are \(r^{w_j+o(1)}\). For either sign of nonzero \(m\), every proposed permuted relation has a unique largest-order term among its nonzero coefficients and cannot vanish for all sufficiently large \(r\). Their finite product is not identically zero, a contradiction. This is exact linear independence over the algebraic numbers, not a numerical lower bound on sums. \(\square\)

Order the now simple unfolded nodes \(0\le x_1<\cdots<x_N<N\), write \(x_{N+1}=x_1+N\), let \(g_j=x_{j+1}-x_j\), and choose
\[
             \ell=\tfrac12,\qquad \ell/D=5/82.
\]
Write \(h_N=\#\{j:g_j>\ell\}\), and let \(v_N(s)\) be the indicator that the forward circular open interval \((s,s+\ell)\) contains no node. There are no gaps exactly \(\ell\), since that would produce a distinct eigenvalue ratio equal to the algebraic root \(e(\ell/N)\). Since gaps have mean one, \(h_N\ge1\).

Define
\[
 a_m=N^{-1}\int_0^N v_N(s)e(-ms/N)\,ds,
 \qquad
 c_N(u)=T^{-1}\sum_{j=0}^{T-1}v_N(u+jD),\quad u\in\mathbb R/D\mathbb Z .
\]
Decomposition of the integral into its \(T\) translates shows that the normalized phase-circle coefficient of \(c_N\) at \(k\) is exactly \(a_{kT}\).

**Proposition 3.** For every integer \(k\ne0\),
\[
 \boxed{
 a_{kT}=\frac1{2\pi i k T}
         \sum_{j:g_j>\ell}
            \bigl(\lambda_j^{-kT}-e(5k/82)\lambda_{j+1}^{-kT}\bigr).
 }                                                            \tag{2}
\]
Thus \(a_{kT}\ne0\) at every native dimension whenever \(82\nmid k\). If \(82\mid k\), nonvanishing still holds whenever \(0<h_N<N\); when all gaps exceed \(\ell\), these exceptional harmonics are zero.

*Proof.* Up to endpoints the allowable starts are the disjoint circular union of intervals \((x_j,x_{j+1}-\ell)\) for \(g_j>\ell\). Integrate the exponential on these intervals, including wrap-around by periodicity. The coefficients of \(\lambda_i^{-kT}\) in (2)'s numerator are \(1_{\{g_i>\ell\}}-e(5k/82)1_{\{g_{i-1}>\ell\}}\), algebraic numbers. If \(82\nmid k\), choose a long gap; at its starting label the coefficient is nonzero regardless of the previous gap. If \(82\mid k\), a mix of long and short gaps has a cyclic boundary where the coefficient is nonzero; if all gaps are long every coefficient is zero. Lemma 2 proves the assertions. \(\square\)

The original hard void thus has nontrivial exact phase harmonics on every dimension of the tower, not just at a finite certified plateau. This alone is **not** an infinite persistent-amplitude obstruction: the exact values may tend to zero.

## 3. Exact jump structure, very-high-harmonic identity and native quantitative count

**Proposition 4.** For this profile all \(2h_N\) interval endpoints project to pairwise distinct points of the phase circle of circumference \(D\). Each gives a jump of magnitude \(1/T\), with opposite signs at the two ends of each interval. Therefore
\[
 \operatorname{TV}_{\rm phase}(c_N)=2h_N/T,\qquad
 \sup_u|c_N(u)-a_0|\ge1/(2T),                                  \tag{3}
\]
and
\[
 \boxed{\quad
 \lim_{K\longrightarrow\infty}\frac1K\sum_{k=1}^K
                         k^2|a_{kT}|^2
          =\frac{h_N}{2\pi^2T^2}.
 \quad}                                                        \tag{4}
\]
The limit is at each **fixed** \(N\). Also \(\sum_{k\ne0}|a_{kT}|=\infty\) at each such \(N\).

*Proof.* Each endpoint is either a distinct \(x_i\) or a distinct \(x_i-\ell\). Coincidence modulo \(D\) between endpoints from distinct labels would imply \((\lambda_i/\lambda_j)^T\) equals either 1 or \(e(\pm5/82)\), an algebraic number, contradicting FM-008: a nonzero integral power of a transcendental number is transcendental. Shifted and unshifted endpoints from the same label are distinct modulo \(D\), since \(\ell/D\notin\mathbb Z\). There are exactly \(2h_N\) distinct endpoint jumps and no cancellations. Their size is \(1/T\); the oscillation is at least this much, proving (3).

In normalized phase variable \(u/D\), let the jump locations be \(r_j\in\mathbb R/\mathbb Z\) and signs \(\sigma_j=\pm1\). The distributional derivative of the step profile has atoms \(\sigma_j/T\), so
\[
  2\pi i k a_{kT}=T^{-1}\sum_{j=1}^{2h_N}\sigma_je(-kr_j).
\]
Distinctness of the phases means each cross character in its squared modulus has zero Cesàro mean over positive integer \(k\); the diagonal contributions sum to \(2h_N\). This proves (4), with no spacing or equidistribution estimate. The bounded sequence \(k|a_{kT}|\) has positive limiting mean square, and thus its Cesàro mean absolute value has positive liminf. Partial summation implies that \(\sum_{k\ge1}|a_{kT}|\) diverges. \(\square\)

**Proposition 5.** The actual short-clock bound supplies, for all sufficiently large \(N=41^n\),
\[
 \max_j g_j\le12N/q,\quad h_N\ge q/24,\quad
 \operatorname{TV}_{\rm phase}(c_N)\ge q/(12T),\quad
 \lim_{K\to\infty}\frac1K\sum_{k=1}^K k^2|a_{kT}|^2
                \ge q/(48\pi^2T^2).                           \tag{5}
\]

*Proof.* In circle turns let \(\rho_N=N^{-1}\sum_j\delta_{x_j/N}\), and use the Fejér kernel \(K_q(t)=q^{-1}|\sum_{j=0}^{q-1}e(jt)|^2\). Its integral against \(\rho_N\) at any translated center is \(1+O(qN^{-b})\) by TRACE-651 (L1) and the Fourier weights on the short window. For \(|t|\le1/(2q)\), \(K_q(t)\ge4q/\pi^2\), from \(\sin\pi q|t|\ge2q|t|\), \(\sin\pi|t|\le\pi|t|\). Thus for all sufficiently large \(N\), every arc of length at most \(1/q\) has \(\rho_N\)-mass at most \(3/q\). If the open centered radius \(6/q\) arc were empty, on each remaining annulus \([j/q,(j+1)/q]\) and its negative, \(j\ge6\), after truncation at \(1/2\), \(K_q\le q/(4j^2)\) because \(\sin(\pi|t|)\ge2|t|\). Its total integral is then at most \((3/2)\sum_{j\ge6}j^{-2}\le3/10\), contradicting the uniform lower bound \(1/2\). The maximum empty arc length is at most \(12/q\), proving the first inequality. The long gaps carry total unfolded length at least \(N(1-\ell)=N/2\), as all others have length at most \(\ell\). This gives \(h_N\ge q/24\), and the rest follows from (3) and (4). \(\square\)

These exact native lower bounds are of orders \(\log N/N\) and \(\log N/N^2\), respectively. The high-harmonic formula has its fixed-\(N\) Cesàro limit **before** any dimension limit. Neither bound yields a persistent defect at one fixed \(k\), and no uniform convergence rate in the very-high-frequency average is inferred.

## 4. Boundary under hypothetical weak Sine-2 convergence

Suppose, only conditionally, the actual uniform-origin point process converges weakly to the density-one Sine-2 process. Then the ordinary void fractions \(H_N(b)=N^{-1}\sum_j(g_j-b)_+\) converge at each fixed \(b>0\) to its Sine-2 void probability, since the endpoints have intensity-zero mass in the limit. The limit has the stationary Campbell gap formula \(H_{\sin}(b)=\mathbb E_{\sin}^{0}(G-b)_+\), where \(G\) is the forward nearest-neighbor distance of the rooted Palm process. This formula follows by assigning each void start to the preceding label and using the stationary Campbell theorem. At any positive fixed \(b\) the Palm gap has no atom, since the reduced one-point Palm intensity is \(\rho_2(0,y)=1-|\sin(\pi y)/(\pi y)|^2\), absolutely continuous. Convex-function difference-quotient bounds therefore give
\[
 \frac{h_N}{N}=-H_N'(\ell)
      \longrightarrow \mathbb P_{\sin}^0(G>\ell).
\]
Here \(H_N\) is differentiable at the chosen rational \(\ell\) by the exact arithmetic gap exclusion. The displayed probability is at least \(1-\ell=1/2\) by \(\mathbb E_{\sin}^0\#(\xi\cap(0,\ell])\le\ell\). Consequently
\[
 \operatorname{TV}_{\rm phase}(c_N)\longrightarrow
          2D\,\mathbb P_{\sin}^0(G>\ell)>0,\qquad
 N\left[\lim_{K\to\infty}\frac1K\sum_{k=1}^K k^2|a_{kT}|^2\right]
    \longrightarrow \frac{D^2}{2\pi^2}\mathbb P_{\sin}^0(G>\ell)>0 .
\]
This is entirely consistent with fixed-harmonic vanishing and phase-uniform convergence of void probability profiles in the newer conditional TRACE-1550 (not part of the pinned main ancestry; for the extension from continuous Laplace tests to hard intervals, use monotone inner and outer continuous approximations and the limiting null endpoints, uniformly in phase). Absolute summability of smooth nonlinear origin aliases must not be extrapolated to a hard void indicator; its exact isolated jumps prevent even fixed-dimension absolute summability. The displayed conditional limit is not a new unconditional native Sine-2 or non-Sine-2 result.

## 5. Independent finite controls (nonnative fixture only)

The following 41 simple rational unfolded nodes, with denominator 1009, were chosen independently of the physical map. Take \(N=41,T=5,\ell=1/2\), and the integer numerators:

    838,1527,3330,4957,7764,8018,10833,10961,11138,13594,
    19047,20291,20382,20394,20720,21866,23901,24415,26454,26598,
    26640,26877,27186,27234,29913,32786,33350,33364,33866,34311,
    34739,36567,37323,37949,39087,39191,39476,39577,40481,40915,41038

Using integers with cyclic last endpoint \(838+41\cdot1009\), exactly 21 gaps exceed \(1/2\). The signed folded endpoints on the normalized phase circle have denominator \(H=2\cdot41\cdot1009=82738\), and integer numerators
\[
  10x_j^{\rm int}\bmod H,\qquad
  (10x_{j+1}^{\rm int}-5\cdot1009)\bmod H
\]
for each long gap, with respective signs \(+1,-1\). All 42 endpoint integers are distinct. Hence the jump variation is exactly \(42/5=8.4\), and the average in (4) over the complete finite harmonic period \(H\) is exactly \(21/(50\pi^2)\), by finite root orthogonality. Direct independent numerical integration of the step profile yielded maximum coefficient disagreement \(1.44\cdot10^{-16}\) for \(k=1,\ldots,12\); the full-period measured squared average \(0.04255489712978205\) agrees with \(21/(50\pi^2)=0.04255489712978186\).

An exact finite replay (Python standard library; use the list above as the integer array):

    from fractions import Fraction
    N, T, Q = 41, 5, 1009
    x = [838,1527,3330,4957,7764,8018,10833,10961,11138,13594,
         19047,20291,20382,20394,20720,21866,23901,24415,26454,26598,
         26640,26877,27186,27234,29913,32786,33350,33364,33866,34311,
         34739,36567,37323,37949,39087,39191,39476,39577,40481,40915,41038]
    H = 2*N*Q
    ep = []
    for a, b in zip(x,x[1:]+[x[0]+N*Q]):
        if 2*(b-a)>Q:
            ep += [(10*a % H,1), ((10*b-5*Q) % H,-1)]
    if not (len(x)==len(set(x))==N and x==sorted(x)):
        raise ArithmeticError("invalid nodes")
    if len(ep)!=42 or len(set(a for a,s in ep))!=42:
        raise ArithmeticError("gap or endpoint count")
    z = sum(s*t for a,s in ep for b,t in ep if a==b)
    if Fraction(len(ep),T)!=Fraction(42,5) or Fraction(z,4*T*T)!=Fraction(21,50):
        raise ArithmeticError("variation or character orthogonality")
    print("PASS: h=21; jumps=42; TV=42/5; mean*pi^2=21/50")

For a separate exact adversarial guard on Proposition 1, use the nonnative equispaced \(N\)-clock with \(\lambda_j=e(j/N)\) and choose \(G_j=\lambda_j^{-M}\). The \(q<N\) consecutive powers have exactly identity Gram, but \(P_M^G=1\) and its next \(q-1\) amplitudes vanish exactly. Thus even a perfect Bessel frame for consecutive powers cannot exclude an exceptional prescribed clock for arbitrary marks.

Neither guard is an evaluation of native eigenphases. Native endpoint distinctness and exact nonzero Fourier coefficients use the algebraic inputs above. These finite checks supply no Lean certificate of the analytic short-clock trace estimate, Lindemann--Weierstrass, or Sine-2 process.

**Scientific boundary.** Persistent normalized physical marked amplitudes at a fixed nonzero harmonic, as required for the weak Sine-2 falsifier, remain unproved. The strongest unconditional new facts here use the true native operator but do not reach that threshold. In particular do not conflate this hard-void step derivative with a smooth local cylinder Fourier estimate, or infer the original canonical squared-tent limit from the high-harmonic Cesàro average.
