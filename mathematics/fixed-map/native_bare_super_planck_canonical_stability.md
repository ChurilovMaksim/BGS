# Quantitative native bare-cat canonical stability beyond the Planck phase scale

**Registry:** BGS-TRACE-1973. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Actual vanishing-coupling theorem, not the fixed literal coupling.** For the unchanged native generator A_N and bare matrix M_N, on N=41^n, set U_N(t)=exp(iNt A_N)M_N. For every deterministic real parameter window
\[
              |t|\le a_N/N^2,\qquad
              a_N=o((N^2/\log N)^{1/7}),\quad a_N\ge0,             \tag{1}
\]
the original weighted canonical pair scalar satisfies
\[
                  \sup_{|t|\le a_N/N^2}
                   |V_N(U_N(t))-V_N(M_N)|\longrightarrow0.    \tag{2}
\]
Unlike merely weak point-process or normalized trace stability, (2) controls the actual squared power-trace canonical sum on the Heisenberg band, including all bare degeneracies. In particular a_N can tend to infinity, so the kick phase perturbation can be a polynomially diverging multiple of 1/N (the spectral Planck scale). The bare value has a finite limiting constant strictly greater than 8/3. No estimate here transfers this behavior to the literal **fixed** τ=10^-80, since eventually τ lies outside every window (1).

## 1. Arithmetic long bare averaging and an exact finite coboundary

Use normalized Hilbert--Schmidt norm \(\|X\|_{2,N}=N^{-1/2}\|X\|_{HS}\). The specified actual A_N is a Hermitian finite Weyl polynomial, with a fixed set of bounded integer nonzero frequencies and uniformly bounded coefficients, and no constant Fourier term (odd trace source §2, equation (2.4) and TRACE1458's actual Weyl convention). For large N exact Weyl orthogonality has no alias of those original fixed distinct frequencies. Bare exact Egorov ([odd trace and algebraic rigidity](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md) (10.1)–(10.2)) transports every Weyl frequency by S, up to the consistent orientation. For \(\mathcal Q=\operatorname{Ad}M_N\), define
\[
 A_H=\frac{1}{H}\sum_{j=0}^{H-1}\mathcal Q^j A_N,\qquad
 B_H=\frac1H\sum_{j=0}^{H-2}(H-1-j)\mathcal Q^j A_N,
             \quad 1\le H\le T=5N/41.                      \tag{3}
\]
All operators are Hermitian. Then
\[
 \begin{aligned}
 &A_N=A_H+B_H-\mathcal Q B_H,\\
 &\|A_H\|_{\rm op}\le C,\quad \|B_H\|_{\rm op}\le CH,\\
 &\|A_H\|_{2,N}\le C/\sqrt H,\quad \|B_H\|_{2,N}\le C\sqrt H.
\end{aligned}
\tag{4}
\]
The first identity is the exact telescoping of the coefficient weights, and the operator bounds are the triangle inequality. For the Hilbert--Schmidt bounds, the actual finite Fourier support has |a|≤1, |b|≤9 and no zero mode, hence each support vector is primitive modulo 41. The exact bare split arithmetic TRACE1458 gives a symplectic diagonalization of S over Z/41^n with reciprocal eigenvalues both of exact order T=5N/41. A primitive vector has at least one unit coordinate in the split basis, so its orbit length is exactly T. For any two original support vectors v,w, an exact modular equation S^h v=w therefore determines one class h modulo T, if it is soluble at all. In the interval |h|<H≤T this gives at most two admissible signed lags for each pair of support vectors. Each lag admits at most H time-pair occurrences; original support and coefficients are fixed and bounded. Exact Weyl orthogonality then bounds the squared normalized Hilbert--Schmidt norms of the unweighted time sum and of any weighted time sum with each weight bounded by one by CH. Divide by H for A_H; B_H already has weights bounded by one. This arithmetic argument extends to H of polynomial or linear length and has no Ehrenfest restriction.

Write δ=Nt (signed real). Exact unitary conjugation gives
\[
 \begin{aligned}
 e^{-i\delta B_H} U_N(t)e^{i\delta B_H}
 &=e^{-i\delta B_H}e^{i\delta A_N}e^{i\delta\mathcal Q B_H}M_N\\
 &=e^{i\delta A_H}M_N+E,\\
 &\|E\|_{\rm op}\le C\delta^2H,\quad\|E\|_{2,N}\le C\delta^2\sqrt H.
\end{aligned}
\tag{5}
\]
The equality on the left uses true bare covariance on operators, so no Taylor approximation occurs until the last step. For either unitarily invariant operator or normalized Hilbert--Schmidt norm and Hermitian X,Y, the exact Duhamel product comparison is ||exp(iδX)exp(iδY)−exp(iδ(X+Y))||≤δ²||[X,Y]||/2: differentiate the interpolated unitary product and integrate the inner commutator identity, whose integrand has norm ≤|s| ||[X,Y]||. No small δ||X|| assumption is necessary. First combine −B_H and A_N, then A_N−B_H and Q B_H. The coboundary identity implies Q B_H−B_H=A_H−A_N has bounded operator norm. Thus both [−B_H,A_N] and [A_N−B_H,Q B_H]=[A_N,Q B_H]−[B_H,B_H+(A_H−A_N)] have norm O(H) in operator norm and O(√H) in normalized Hilbert--Schmidt norm: each commutator multiplies one operator of bounded operator norm by B_H or Q B_H in the relevant norm. This yields exactly the two error estimates in (5), uniformly for both signs of δ.

## 2. Simultaneous eigenangle matching including bare degeneracies

For the path \(Y(s)=e^{is A_H}M_N\), from s=0 to s=δ, there exist continuous lifted eigenangle branches even at crossings or degeneracies with instantaneous velocities the eigenvalues of the compression of A_H to each instantaneous eigenspace. Precisely this elementary finite-dimensional path argument is proved in TRACE1953 §2, by a local Hermitian logarithm, degenerate first-order compression and a finite local-cut cover. It simultaneously bounds all velocity magnitudes by \(\|A_H\|_{\rm op}\), and the instantaneous squared velocity sum divided by N by \(\|A_H\|_{2,N}^2\) (the squared Hilbert--Schmidt norm of the orthogonal spectral-block diagonal compression is at most that of the matrix). Consequently endpoint matching with M_N has maximum displacement ≤C|δ| and RMS ≤C|δ|/√H in radians, using the same continuous branches and Minkowski integration. There is no simple-spectrum assumption.

By (5), joining its right endpoint to the exactly conjugated U_N(t) is a short unitary path e^{isK}Y(δ), s∈[0,1], where K is the Hermitian principal logarithm of the relative unitary. By |θ|≤(π/2)|1−e^{iθ}| for |θ|≤π, its operator norm is at most Cδ²H and its normalized Hilbert--Schmidt norm at most Cδ²√H, directly from (5). The same branch matching lemma gives maximum and RMS displacements of the segment at most these respective bounds. Compose the two matchings; conjugation by e^{−iδ B_H} has not altered the actual eigenvalues. Thus there is one matching of actual U_N(t) eigenangles with the bare eigenangles θ_i, writing θ_i+Δ_i for real lifts, for which simultaneously
\[
 \max_i|\Delta_i|\le C(|\delta|+\delta^2H),\qquad
 \sigma:=\left(N^{-1}\sum_i\Delta_i^2\right)^{1/2}
                \le C(|\delta|/\sqrt H+\delta^2\sqrt H).         \tag{6}
\]
The simultaneous maximum bound is important below; an independent optimal RMS matching with potentially different labels would not suffice. The global continuous lift choice is immaterial to circular trace tests.

## 3. Native arithmetic comb: cubic multiplicity, deterministic RMS pair-trace stability

TRACE1458 proves bare M_N is, up to scalar, an exact finite cyclic dilation with eight cycles at every depth s=1,…,n of lengths T_s=5·41^{s−1}, plus one fixed position. Thus its N eigenangles are at a common shift of the T-grid (T=T_n=5N/41), with multiplicity list \(r_l\), \(l\in\mathbb Z/T\). A root first appearing at depth s has r_l=8(n−s+1)+1_{l=0}. There are at most T_s such roots. It follows directly, including the first depth and the extra position, that
\[
  \sum_l r_l=N,\qquad
  \sum_l r_l^3\le C T\sum_{j\ge1}(8j+1)^3 41^{-(j-1)}
                  \le C' N.                                \tag{7}
\]
The maximum multiplicity need not stay bounded; the cubic mass, not the worst row, is essential.

We now give a deterministic pair stability bound valid for ANY matched spectrum θ_i+Δ_i relative to this bare comb, not merely phase-family perturbations. Use the literal w(x)=16(1−4|x−3/2|)_+² and \(F_N(\theta)=\sum_m w(m/N)e^{im\theta}\). Then
\[
       V_N(U)=N^{-2}\sum_{i,j} F_N(\theta_i-\theta_j).
\]
The finite sum is real, including degenerate pairs, by its exact trace identity. Set a=N max_i|Δ_i| and e=Nσ, with the matched maximum and RMS as in §2. We first claim
\[
       |V_N(\{\theta_i+\Delta_i\})-V_N(\{\theta_i\})|
                              \le C e(1+a).                   \tag{8}
\]
Indeed with \(g(t)=t w(t)\) compactly supported continuous and distributional second derivative a finite signed measure, twice discrete summation by parts gives
\[
 |F_N'(\phi)|=N\left|\sum_m g(m/N)e^{im\phi}\right|
        \le C N^2\bigl(1+(N\operatorname{dist}(\phi,2\pi\mathbb Z))^2\bigr)^{-1}.
\]
The trivial bound is CN², and the second-difference sum is at most total variation of g'' divided by N (triangle convolution); |1−e^{iφ}|≥2 dist(φ,2πZ)/π. These two bounds imply the displayed kernel form after a fixed adjustment of C.

Let l_i be the initial T-grid label of eigenangle θ_i and d_T(k,0) the centered circular grid distance. Along the straight angle-segment interpolation every pair difference changes by at most 2a/N. Since N times the bare grid spacing equals g_* = 2πN/T=2π·41/5, put the positive counting kernel on Z/T
\[
 h_a(k)=\left[1+(g_*d_T(k,0)-2a)_+^2\right]^{-1}.
\]
Then uniformly \(\|h_a\|_{\ell^1}\le C(1+a)\): at most O(1+a) grid points lie in the flat portion, and beyond it an inverse-square tail is summable uniformly on either side. The derivative estimate and elementary fundamental theorem along the pair segment show that its normalized score difference is at most
\(C(|\Delta_i|+|\Delta_j|)h_a(l_i-l_j)\).
Sum over ordered pairs, set \(y_l=(h_a*r)_l=\sum_u h_a(l-u)r_u\), and apply Cauchy--Schwarz over i followed by Hölder and the finite-group Young bound:
\[
 \begin{split}
 |V_{\rm shifted}-V_{\rm bare}|
  &\le2C\sum_i|\Delta_i|y_{l_i}
   \le2C\sqrt{N}\sigma\left(\sum_l r_l y_l^2\right)^{1/2},\\
 \sum_l r_l y_l^2
  &\le\|r\|_3\|y\|_3^2
   \le\|h_a\|_1^2\|r\|_3^3
   \le C N(1+a)^2.
 \end{split}
\]
The Young inequality here is simply the triangle inequality in ℓ³ for translated copies of r. This proves (8), relying only on the exact cubic depth mass and the single jointly matched set of displacements. In particular no postperturbation spectral crowding bound, pair UI, random eigenbasis, or simple-spectrum hypothesis is needed.

## 3.1. Good/bad displacement separation improves the polynomial window

In addition to cubic mass (7), the exact multiplicity formula gives max_l r_l≤8n+1=O(log N). For any R≥1, call an index good if N|Δ_i|≤R, bad otherwise. Their bad count M satisfies M/N≤e²/R² by the RMS bound. The good-good part of the proof of (8) uses the smaller kernel h_R and costs C e(1+R), since restricting the multiplicities to good labels can only decrease each positive row sum.

For any shifted bad root angle, summing the absolute kernel against all good roots costs at most CN(1+R) max_l r_l: the shifted bad root is an arbitrary center, the good shifts are ≤R/N, and the counting kernel [1+(N dist(center−bare grid angle)−R)_+²]^-1 has ℓ¹ norm ≤C(1+R) uniformly even at a non-grid center. The unshifted bad-good term satisfies the same estimate, using the derivative-free bound |F_N(φ)|≤CN/(1+(N dist(φ,2πZ))²), proved by the same second differences of w itself. Thus all bad-good ordered pairs in the normalized difference cost C (1+R) log N · M/N.

For bad-bad terms (both bare and shifted), the derivative-free bound gives envelope CN h_a(l_i−l_j) since their shifts are at most a/N. Let b_l be the bad multiplicity at each bare label, b_l≤r_l. The entire normalized bad-bad absolute sum is at most
C N^-1 <b,h_a*b>≤C N^-1(1+a)||b||²_2≤C(1+a) log N · M/N,
by the ℓ² Young bound and ∑ b_l=M. The same bound for the unshifted pairs is included. Hence
\[
 |V_{\rm shifted}-V_{\rm bare}|
  \le C\left[e(1+R)+\frac{e^2\log N}{R^2}(2+R+a)\right].
                                                               \tag{8a}
\]
Choosing R=max(1,[(1+a)e log N]^{1/3}) yields the useful estimate
\[
 |V_{\rm shifted}-V_{\rm bare}|
   \le C\left[e+e^{4/3}((1+a)\log N)^{1/3}
                            +e^2\log N\right].               \tag{8b}
\]
Indeed if X=(1+a)e log N≥1, eR=e X^{1/3} and (1+a)e² log N/R²=e X^{1/3}; if X<1 the latter term is ≤e at R=1. The remaining (1+R)e² log N/R²≤2e² log N. This is a genuine deterministic control of rare larger displacements; an estimate using only the worst eigenangle shift at every pair loses the wider window established next.

## 4. Quantitative window and the limiting bare value

Set δ=Nt and u=N|δ|=N²|t|. For u=o(N), choose H=floor(cN/(1+u)) with fixed 0<c<5/41, so H≤T and H comparable to N/(1+u) for large N. Then |δ|H≤c. Equation (6) gives
\[
 a=N\max_i|\Delta_i|\le C u,\qquad
 e=N\sigma\le C\frac{u\sqrt{1+u}}{\sqrt N}.
\]
Inserting these bounds into (8b) yields the explicit actual error
\[
 |V_N(U_N(t))-V_N(M_N)|
      \le C\left[\frac{u\sqrt{1+u}}{\sqrt N}
             +\frac{u^{4/3}(1+u)(\log N)^{1/3}}{N^{2/3}}
             +\frac{u^2(1+u)\log N}{N}\right].              \tag{9}
\]
It tends uniformly to zero on (1). In particular when u grows polynomially below (N²/log N)^{1/7}, this is a genuine polynomially super-Planck kick-phase window in the exact parameter t, not an auxiliary nearby spectrum. For example any fixed η<2/7 gives uniform canonical stability for |t|≤N^{-2+η}.

For completeness the exact bare trace |Tr M_N^m|² is the number of fixed finite Weyl labels. By the split 41-adic arithmetic from TRACE1458 it is 1 if 5∤m, otherwise 41^{2r}, r=min(n,1+v_41(m/5)). Group the m in the support of w by r=n−k. For k=0 (all multiples of T_n) its contribution to V_N(M_N) is exactly \(\sum_{\ell\ge1} w(5\ell/41)\). For k=1,…,n−1, the contribution is
\(41^{-2k}\sum_{\ell\ge1,41\nmid\ell} w(5\ell/41^{k+1})\).
The clocks with 5∤m cost O(1/N). The k-th term is bounded by C·41^{-k}: fixed compact support gives at most C41^{k+1} integers and w is bounded. Dominated summation proves
\[
 \lim_{n\to\infty}V_N(M_N)=
     \sum_{\ell\ge1}w(5\ell/41)
     +\sum_{k\ge1}41^{-2k}\sum_{\ell\ge1,41\nmid\ell}
                                w(5\ell/41^{k+1}).            \tag{10}
\]
This positive constant is finite and already the ℓ=12 term of the first sum is \(w(60/41)=16(35/41)^2>8/3\). Thus (9) makes an explicit native arithmetic nonuniversal regime extend beyond the naive 1/N kick-phase perturbation scale. This is a quantitative obstruction to claiming that bare degeneracies automatically become universal as soon as the kick exceeds that scale. It does NOT extend to the fixed literal τ or show its deterministic canonical V differs from 8/3. The actual asymptotic signed compensation remains open.

Dependencies: exact odd native Weyl/Egorov convention ([odd trace and algebraic rigidity](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md) (10.1)–(10.2)); TRACE1458 bare spectrum/carrier arithmetic; finite eigenangle velocity lemma TRACE1953 §2; elementary finite-group convolution and differentiable scalar test. No new external mathematical theorem beyond the maintained finite path lemma is used. Numerical and Lean controls concern finite averaging/coboundary, matched kernel estimate and arithmetic constituents, not the full infinite-dimensional asymptotic proof.
