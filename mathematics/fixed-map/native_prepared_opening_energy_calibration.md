# The true open compression carries the entire anomalous pair energy: fixed apertures and Poisson depth doubling

**Registry:** BGS-TRACE-2031. Scoped mathematical and finite verification; integrated exact-head checks remain required.

**TRACE-2031 candidate.** On the actual $N=41^n$ tower keep the literal pinned propagator $U_N=e^{iN\tau A_N}M_N$ and $\tau=10^{-80}$. Prepare a whole physical orthonormal basis once per dimension as $e_j=Y_N v_j$ from a prescribed deterministic orthonormal basis by the exact short closed pulse of TRACE-2011/2025. All origin averages are over one uniform common $X\in[0,N)$; no boundary or mask average changes the quantity at the original closed pin. The only spectral hypothesis in the native application is **weak** common-origin Sine$_2$. No convergence or boundedness of the canonical pair energy, uniform integrability of its squares, local count variance estimate, or independent Haar law for the physical matrices is assumed.

Use the literal squared tent $w(t)=16(1-4|t-3/2|)_+^2$. For a subset $J$ of these ports write $Q_J=I-\sum_{j\in J}e_je_j^*$, $A_J=Q_J U_N Q_J|_{\operatorname{ran}Q_J}$, and define the full complex crossed scalar
$$
 \Gamma_N(J,K)=\frac{1}{N^2}\sum_{m\ge1}w(m/N)
      \operatorname{Tr}(A_J^m)\overline{\operatorname{Tr}(A_K^m)}.
$$
This is the actual nonunitary exterior/compression with no reinjection. The unfolding, clock and normalization stay at **original $N$**, not $N-|J|$. Write $v_N=\Gamma_N(\varnothing,\varnothing)=V_N(U_N)$, and
$$
 c_d=\int w(t)\int_0^1\left(\frac{u}{u+t}\right)^d du\,dt,\qquad
 c_0=8/3,\quad 0<c_d\le(8/3)(4/9)^d .
\tag{1}
$$
The integral need only be taken over the support of $w$.

**Fixed apertures.** For every deterministic choice of a fixed finite frame of input columns, almost surely in the one native pulse sequence, simultaneously for its subsets $J,K$,
$$
          \Gamma_N(J,K)-v_N\longrightarrow c_{|J\cup K|}-8/3 .
\tag{2}
$$
The same result holds along any prescribed bounded-cardinality input mask sequences, writing it as an additive $o(1)$ relative to the possibly varying right side, and simultaneously for countably many prescribed sequences. It is not a supremum over all selections from the full frame chosen *after* observing the pulse. For a fixed finite aperture the stronger uniform finite-frame boundary rotation result used below follows from TRACE-2025. The hypotheses for (2) also admit arbitrary deterministic unitaries and one deterministic frame with the matrix-marked sine limit of TRACE-2025 on the containing fixed aperture.

For $J=K$ of size $d$, the true **absolute** closed-minus-open energy converges to $8/3-c_d$, even if the two individual energies diverge. In particular at any one fixed $d\ge1$ the native canonical plateau conditional on weak sine is equivalent to convergence of the open energy to the explicit, strictly positive $c_d$. For a nested countable family of finite prepared apertures, the same statement also gives
$$
 \lim_{d\to\infty}\limsup_{N\to\infty}\Gamma_N(J_d,J_d)
        =\limsup_{N\to\infty}v_N-8/3,\qquad |J_d|=d ,
\tag{3}
$$
and likewise for the lower limit, including $+\infty$. This is an ordered limit rather than a bound at a prescribed increasing aperture. In particular the scalar cannot have negative limiting excess under weak sine, while a positive excess is not ruled out.

**Prepared-basis depth doubling.** In this same frozen full basis delete each port independently with probability $1-e^{-x/N}$, and let $J_x,K_x$ be independent such masks. Define the mask mean-square and the square of the mask-mean trace energy, respectively, by $\mathcal E_N(x)=\mathbb E\Gamma_N(J_x,J_x)$ and $E_N(x)=\mathbb E\Gamma_N(J_x,K_x)$. The second is real and nonnegative by independence. With probability one over the single pulse sequence, uniformly for $x$ in every fixed compact subinterval of $[0,\infty)$,
$$
 \begin{split}
 \mathcal E_N(x)&=v_N-8/3+\Phi(x)+o(1),\\
 E_N(x)&=v_N-8/3+\Phi(2x)+o(1),\\
 \Phi(x)&=\int w(t)\int_0^1 \exp[-xt/(u+t)]\,du\,dt .
 \end{split}                                                     \tag{4}
$$
Thus the actual mask-depth defect $E_N(x)-\mathcal E_N(2x)\to0$ and the (possibly unbounded) scalar excess remains **the same additive term**, not a multiplicative approximation. TRACE-981 already proves these comparison profiles in Haar expectation and an exact finite expression for the deterministic defect. Here the weak-law-conditioned transport to *one physically prepared basis* is essential. We do not assert these limits for arbitrary preassigned bare coordinate ports.

## Common-origin transfer of crossed observables without a quadratic moment assumption

Let $\psi(x)=e^{3\pi ix}(\sin(\pi x/4)/(\pi x/4))^2$ of TRACE-1004, so $\widehat\psi=\sqrt w$ with Fourier convention $e^{-2\pi itx}$. It belongs to $W^{1,1}$. On an $r$-dimensional containing frame $E$, set $D(B)=I+E(B-I)E^*$ for $B\in U(r)$, and write $L_B(X)$ for the sum of the periodized filter $\psi_N(X-y)$ over the eigenangles of $D(B)U_N$. By the centered primitive bound of TRACE-2025's [pair-excess companion](bounded_rank_pair_excess_transport.md),
$$
 |L_B-L_C|\le\tfrac12\operatorname{rank}(B-C)\|\psi'\|_1,\qquad
 \mathbb E_X |L_B|\le\|\psi\|_1 .
\tag{5}
$$
Under its matrix-marked sine hypothesis, the joint law of $(L_I,L_B,L_C)$ is asymptotically the same in bounded-Lipschitz distance as that for a Haar $U(N)$ and an independent Haar $r$-frame, with the **same origin across all three matrices** in each model. Here is why the joint statement follows rather than just equality of three marginal laws. TRACE-2025 §§1--2 compare the full matrix Herglotz field vectors at every finite list of interior endpoints and heights. At each such list form the three Schur transformations with $I,B,C$ of the **very same fields**. On the limiting field the Hermitian real parts are strictly positive definite, so these transformations are jointly continuous. The outgoing Poisson field vectors consequently match jointly in subsequential law. First trace intensity controls the Poisson tails; rational endpoints and positive rational heights determine the joint law of the three locally finite matrix measures by testing their Poisson smoothings and then decreasing the height. Support and unit-intensity saturation separately in each of the three coordinates identify each joint unweighted limit as exactly the support-point measure of its corresponding matrix limit. Marginal identification alone without shared fields would not establish this joint comparison. Finally compact tests approximate $\psi$ in origin mean by its integrable tails, in all three coordinates. These arguments hold along arbitrary deterministic $B_N,C_N$ after extracting convergent matrices in the compact $U(r)$, with the same extracted matrices in both models.

By (5),
$$
  \left|\overline{L_B}L_C-|L_I|^2\right|
   \le \tfrac r2\|\psi'\|_1\,(|L_C|+|L_I|).
\tag{6}
$$
The linear quantities on the right, **not** their squares, are uniformly integrable: for each marginal weak sine convergence, the analogous statistic with $|\psi|$ converges in law by compact approximation and has the same mean $\|\psi\|_1$ in the prelimit and limit. This holds also for the annealed Haar comparator. Thus the expectations of the complex differences in (6) agree up to $o(1)$ between the true frozen input and Haar, by joint convergence and uniform integrability of the difference. Formally take tight subsequences, identify the same joint field laws and truncate the single complex difference before removing the truncation. No subtraction of two infinite second moments is made. Compact subsequence selection gives uniform error over the two rotations of this fixed frame. Haar is used only to compute a finite-reference expectation, not assumed for the native spectrum.

## Opening by boundary averages and the union law

Let $B_J$ be diagonal phases on the ports of $J$, each averaged uniformly and independently, and identity elsewhere. With $\bar L_J=\mathbb E_{B_J} L_{B_J}$, the exact finite Fourier coefficients at positive $m$ are $\widehat\psi(m/N)\overline{\operatorname{Tr}A_J^m}/N$. Indeed the corresponding closed trace is a polynomial in the multiplying phases with only nonnegative exponents. Every term visiting a selected port has positive degree and averages to zero. The surviving trace is $\operatorname{Tr}(Q_J U_N)^m$, i.e. $\operatorname{Tr}((Q_J U_N)^m)=\operatorname{Tr}(A_J^m)$ by block triangularity. The trace of the power is intended, **not** the power of the trace. Negative exponents in its complex conjugate average in the same way. Parseval with the two sets of phases integrated independently yields $\Gamma_N(J,K)=\mathbb E_X[\overline{\bar L_J}\bar L_K]$. A common scalar phase on all of $J$ already computes the single opened trace mean; using independent port rotations makes the union projection identity below exact.

For Haar input and fixed frame the averaging operators $P_J$ on functions of $U$ are commuting orthogonal projections in Haar $L^2$: they integrate left multiplication by the coordinate torus of $J$, and $P_JP_K=P_{J\cup K}$ even on overlapping sets. Therefore
$$
 \mathbb E_{\rm Haar}\Gamma_N(J,K)
       =\mathbb E_{\rm Haar}\Gamma_N(J\cup K,J\cup K)
$$
exactly, by applying the Hilbert-space identity to each time trace. The right-hand side is real. For $d=|J\cup K|>0$ the Haar compression is an $(N-d)$-dimensional principal truncation. [TRACE-981, Haar comparison, Eq. (2)](native_coordinate_erasure_doubling.md) derives, from the squared-Vandermonde disk density with radial weight $(1-|z|^2)^{d-1}$, the exact expectation at all $m>N$:
$$
 \mathbb E_{\rm Haar}|\operatorname{Tr}A_{J\cup K}^m|^2
   =\sum_{j=0}^{N-d-1}\prod_{\ell=1}^d\frac{j+\ell}{j+m+\ell}.
\tag{7}
$$
The imported density is only for the Haar comparator: Życzkowski and Sommers, *Truncations of random unitary matrices*, [arXiv:chao-dyn/9910032v3](https://arxiv.org/abs/chao-dyn/9910032v3), §V, Eqs. (16)--(17), the already registered EXT-ZS-2000. For $d=0$ the CUE band expectation is $N$. After division by $N$, (7) tends to $\int_0^1(u/(u+t))^ddu$ uniformly on the compact band $m/N=t$ at fixed $d$, by bounded Riemann sums with denominators bounded away from zero in scaled variables. A second Riemann sum gives (1). Combining this with the native-to-Haar **difference** comparison (6) integrated in $B_J,B_K$ proves (2). The bound on $c_d$ is $u/(u+t)\le4/9$ on the band. Formula (3) follows by fixed-$d$ subtraction of the finite constant and then $c_d\to0$.

## Removing the random mask size cutoff for one frozen basis

Changing masks from $J$ to $J'$ while coupling all shared port phases identically costs at most $\tfrac12|J\triangle J'|\|\psi'\|_1$ in the sup norm of $\bar L_J-\bar L_{J'}$ by (5); here use the actual rank of the difference, not the ambient full frame dimension. Also $\mathbb E_X|\bar L_J|\le\|\psi\|_1$ for every mask. Consequently at every $N$ and for all inputs and masks,
$$
 |\Gamma_N(J,K)-\Gamma_N(J',K')|
 \le\tfrac12\|\psi'\|_1\|\psi\|_1
            (|J\triangle J'|+|K\triangle K'|).                 \tag{8}
$$

Fix $x$ and draw an entire sequence of mask pairs independently of the entire pulse sequence (they may have any coupling across dimensions). For each **deterministic** realization of mask sequences and cutoff $R$, on indices where $|J|+|K|\le R$ complete the corresponding input columns to an $R$-frame by a deterministic selection; use any prescribed $R$ columns otherwise, ignoring the finitely many $N<R$. This is a legitimate prescribed sequence in TRACE-2025's preparation theorem. Conditional on the masks, with probability one in the pulses the error in (2), multiplied by the cutoff indicator, tends to zero: there are only finitely many membership patterns within the chosen $R$-frame, so apply (2) along each pattern. Fubini now gives, for almost every **one sequence of full prepared bases**, convergence for almost every auxiliary mask sequence. On the cutoff the absolute error is bounded uniformly in $N$ by (8) and $c_d\le8/3$, so dominated convergence over the mask sequences yields vanishing conditional average error. Remove $R$: the sum of mask sizes has bounded second moment at fixed $x$, since $N(1-e^{-x/N})\le x$, and (8) bounds the tail cost linearly in those sizes. This proves the averaged (2) in the same frozen basis; there is no assertion of a simultaneous bound for pulse-adaptive adversarial choices of large numbers of columns.

With identical masks the union size is $\operatorname{Bin}(N,1-e^{-x/N})$; with independent masks it is $\operatorname{Bin}(N,1-e^{-2x/N})$. Their limits are Poisson of means $x$ and $2x$, respectively. Applying the bounded sequence $c_d$ and summing the exponential generating function gives precisely (4). To extend from countably many fixed rational depths to compact-uniform convergence, couple two depths in each mask by common uniform variables on the ports. The expected symmetric-difference size is $N|e^{-x/N}-e^{-y/N}|\le|x-y|$. Equation (8) makes both energy curves uniformly Lipschitz, independent of $N$, and $\Phi$ is continuous. Finite nets on compact intervals finish the proof.

**Scope.** This is a weak-sine-conditioned identity for full physical Heisenberg-band complex energies of open compressions, not only convergence of bounded point-process tests. It does not show weak sine for the fixed map, kill a possible positive scalar excess, transfer to a specified growing-rank opening, or replace the prepared frame by unprepared native position coordinates. Finite and Lean checks concern only the specified algebraic and numerical kernels.
