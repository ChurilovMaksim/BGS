# Actual polynomial-resolution pseudospectral counting inside the disk

**Registry:** BGS-TRACE-1834. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Theorem.** Let \(N=41^n\), \(\tau=10^{-80}\), \(D=PQP\) be the actual hard broad two-copy monitor of TRACE-1603 on the \(d=N^4\) physical endpoint space, \(Q=(\mathrm{Ad}\,U_N)^{\otimes2}\), and \(P\) the ordinary sharp total-residue aperture of width \(2048\tau N\). Set \(c=(\log\lambda)D_2/2>0\), \(\lambda=3+2\sqrt2\), where \(D_2\) is the native signed structural collision exponent of TRACE-1307. For every fixed \(0<r<1\) there exists \(s_*(r)>0\) such that for every fixed \(0<s<s_*(r)\), at all sufficiently large tower levels and **uniformly in the phase of \(z\)**, \(|z|=r\),
\[
 \boxed{\quad
   \#\{j:\sigma_j(D-zI)\le N^{-s}\}
      \asymp_{r,s,\tau} N^{\,4-sc/|\log r|}.
 \quad}                                                             \tag{1}
\]
This is a two-sided count at a scale coupled to the level, *not* an extrapolation from weak convergence of singular laws. The variable being counted is a singular value of the nonnormal **shifted** map, not an algebraic resonance of \(D\) or an eigenphase of the unmonitored quantization. No quantitative lower bound on the positive corridor width or claim for arbitrary \(s\), \(r=0,1\), or \(r=r_N\) is made.

## 1. Short logarithmic inputs, without a growing-order theorem

Write \(F_4=F^{\times4}\) in physical endpoint coordinates and \(v(x)\) for the signed ordinary total in the fixed Weyl orientation. Let \(G\) denote the fixed physical aperture. For a fixed polygon \(G'\) equal to a constant multiple between \(G/2\) and \(3G\), the native two-sided middle collision argument gives
\[
  p_T(G'):=m\{v(F_4^jx)\in G',\quad 0\le j\le T\}
           \asymp_{G',\tau} e^{-cT} .                               \tag{2}
\]
Here \(m\) denotes the product of the four physical area measures. It is invariant under \(F_4\), because each leg is a Hamiltonian perturbation of an area-preserving toral automorphism. The inner bound uses a structural signed-total ball of radius \(c_0\lambda^{-\lceil T/2\rceil}\) at the middle date; the outer bound follows from no-wrap of small lifts and the reverse middle ball of radius \(C\lambda^{-\lfloor T/2\rfloor}\). The structural displacement of the four physical endpoints is \(<104\tau\) in the native \(*\)-metric, or \(<208\tau\) in the diamond after the fixed Weyl rotation (TRACE-1259 §4), strictly less than the half-width \(1024\tau\) even at \(G/2\). The upper buffer \(3G\) is far within the small-lift window. TRACE-1307 gives comparable upper and lower ball probabilities, not merely a limiting dimension.

We use the following outputs of the independently justified smooth-monitor proof. There is a fixed ordinary multiplier \(0\le B\le1\) equal to one on \(G\) and supported in \(2G\); write \(K=BQ\). For all times used here,
\[
              D^j=P K^j P+O_{\rm op,A}(N^{-A})\quad(j\ge1)
\tag{3}
\]
for every fixed \(A\). This is the native finite collective no-return buffer identity; it is **not** \(D^j=P Q^jP\). The smooth-damped state \(K^j\Gamma_x\), even if entangled, and a version with its final \(Q\) but not its final \(B\), obey the fixed-order legwise positive cap bounds of the smooth-monitor proof: when each cumulative classical expanding sum is \(\le(1/2-\mu)\log N\), the full absolute Husimi mass outside a product neighborhood of \(F_4^jx\) of radius \(C N^{-\nu_p}\) is \(O_p((1+\log N)^p N^{-2p(\mu-\nu_p)})\), for each fixed \(p\) and sufficiently small \(\nu_p>0\). The same is true of \(Q^j\Gamma_x\). In particular, if some sampled \(v(F_4^jx)\) is beyond a fixed buffer of \(\mathrm{supp}\,B\), then \(\|K^m\Gamma_x\|=O_A(N^{-A})\) for every \(m\ge j\) in the interval by fixed-order inverse heat and contraction. A free packet at a strict interior center has \(\|(I-P)Q^j\Gamma_x\|=O_A(N^{-A})\).

Fix a sufficiently small positive \(a\) below; times are \(T\le a\log N\) (natural logarithm) plus any fixed number of dates. All centers then have a uniform accumulated expansion margin, with a fixed \(0<\mu<1/4\) after making \(a\) smaller, because of the finite uniform derivative ceiling. The preceding estimates hold uniformly on this shorter interval. The following short-clock rank estimate will also be used later. Uniformly for even \(T=2h\ge2\) in this range, a rank-\(\le Cde^{-cT}\) operator \(J_T\) can be chosen independently of \(A\) so that \(\|D^T-J_T\|\le C_A N^{-A}\) for every fixed \(A>0\).

To prove the estimate, let \(S\) consist of physical middle grid centers that survive the fixed aperture \(5G/2\) at the sampled dates \(-h+1,\ldots,h\). The forward \(K^h\) tests dates \(1,\ldots,h\), and the backward \((K^*)^h\) tests dates \(0,-1,\ldots,-h+1\). Hence each omitted center has a buffered failure on at least one of the two damped sides. Insert the exact frame identity between the two powers. With \(M_S=\sum_{x\in S}N^{-4}|\Gamma_x\rangle\langle\Gamma_x|\), the sum of omitted rank-one terms in operator norm is smaller than every fixed inverse power: the total frame weight is \(d\), and one chooses the fixed leakage order larger than the desired exponent plus four. By (3),
\[
D^T=P K^h M_S K^h P+O_{\mathrm{op},A}(N^{-A}).
\]
Thicken \(S\) in the physical metric by \(\rho=N^{-1/2+\eta}\), with small fixed \(\eta>0\), and let \(E=\mathbf1_{[1/2,1]}(M_{\rm enlarged})\). The initial frame localization shows that \(E\) nearly fixes every selected bare middle Gaussian to every fixed inverse power; summation with total weight at most \(d\) permits \(J_T=P K^h E M_S K^hP\). Because \(\operatorname{Lip}(F_4^{\pm h})\rho=o(1)\), the thickened grid cells survive at the same sampled dates in \(3G\) for sufficiently large levels. Their elapsed time is \(T-1\); invariance of physical area and (2) give volume at most \(C e^{-c(T-1)}\le C'e^{-cT}\). Thus \(\operatorname{rank}J_T\le\operatorname{rank}E\le 2\operatorname{Tr}M_{\rm enlarged}\le Cde^{-cT}\). This uses only the elementary small-clock case of the soft-stopped theorem, not conditioned Gibbs or cap-stop logic in this short corridor.

## 2. An approximate right inverse yields the upper bound

For \(t\ge1\) put \(S_t(D,z)=\sum_{j=0}^{t-1} z^{t-1-j}D^j\). Exactly
\[
    (D-zI)S_t=D^t-z^t I,\qquad \|S_t\|\le(1-r)^{-1}.
\tag{4}
\]
Use the preceding small-log approximation to \(D^T\) at even \(T\). Then
\[
 (D-zI)(-z^{-T} S_T)=I-R+E',\quad
 {\rm rank}R\le Cde^{-cT},\quad
 \|E'\|=O_A(r^{-T}N^{-A}).
\]
Choose \(A>a|\log r|+2\); the error is at most \(1/4\) eventually. On \(\ker R^*\), the adjoint of the left side has norm on each vector at least \(3/4\) times the norm of that vector. Since \(\|-z^{-T}S_T\|\le r^{-T}/(1-r)\), this implies \(\|(D-zI)^*v\|\ge 3(1-r)r^T\|v\|/4\) on a subspace of codimension at most \(\operatorname{rank}R\). The singular values of a square matrix and its adjoint coincide, so min--max gives the claimed lower bound for all but at most \(\operatorname{rank}R\) singular values. Thus at the strictly smaller threshold \((1-r)r^T/2\) the count is \(\le Cde^{-cT}\). Normality of \(D\) is not used.

## 3. A supply of sharply interior histories with a buffered exit

Let \(M\ge1\) be a fixed integer so large that if \(p_T(G/2)\ge c_1e^{-cT}\), \(p_{T+M}(3G)\le C_2 e^{-c(T+M)}\), then \(C_2 e^{-cM}<c_1/4\). By (2), a set of area at least \(3c_1e^{-cT}/4\) stays in \(G/2\) up to and including \(T\) and is outside \(3G\) at least once between \(T+1\) and \(T+M\). No independence of the masks or separate lower bound on an exact exit at \(T+1\) is required.

We need to rule out short orbital recurrences *near the final known surviving date*, to prevent phase cancellation of candidate vectors. Choose a fixed integer \(L_r\) with \(r^{L_r+1}/(1-r)\le1/4\), and set \(L_*=\max(L_r,M)\). For fixed nonzero \(|q|\le L_*\),
\[
            m\{y:\ d(F_4^q y,y)\le w\}\le C_{q} w^8
                    \quad(w\downarrow0).
\tag{5}
\]
Indeed the fixed points are finite by structural conjugacy and are nondegenerate by uniform Anosov hyperbolicity of the actual smooth map: \(DF_4^q-I\) is invertible there. In local lifts apply the inverse function theorem to \(F_4^q-\mathrm{id}\); elsewhere the continuous displacement has a positive minimum away from those neighborhoods. The product phase space has real dimension eight. Constants for these finitely many \(q\), even very large constants, may depend on \(r\) and the literal aperture.

Choose \(p=1\) in the absolute packet estimate in §1, fix one admissible \(\nu_1<\mu/2\), and then choose a separation exponent \(0<\nu<\nu_1/2\). By stationarity and (5), removing all tuples with \(d(F_4^{T+q}y,F_4^T y)\le 4N^{-\nu}\) at any relevant nonzero \(q\) costs \(O_r(N^{-8\nu})\) in ambient area. Take \(a>0\) so small that \(ac<8\nu\) and \({\rm Lip}(F_4^{T+M+L_*})/N=o(N^{-\nu})\) for \(T\le a\log N\), in addition to the earlier expansion margin. No dependence of \(\nu_1\) on the later *high* leakage order is necessary, because the separation estimate will be used only for an \(o(1)\) scalar overlap. Couple area to the exact product grid through cells of diameter \(O(1/N)\). Every remaining tuple rounds to a grid point \(x\) with:
- strict buffering inside \(G\), for instance within \(3G/4\), at all dates \(0,\ldots,T\);
- an exit beyond a fixed buffer of \(2G\) at some date \(T+1,\ldots,T+M\);
- \(d(F_4^j x,F_4^T x)\ge 2N^{-\nu}\) for all \(j\ne T\) with \(0\le j<T+M\) and \(T-L_r\le j\).
Only the dates in both indices above are needed if \(T<L_r\). In the application \(T\to\infty\). The large \(N\) fixed margin absorbs rounding even when \(\tau=10^{-80}\). Every such set of qualifying grid centers therefore has fraction at least \(c'e^{-cT}\) (take the full set of centers satisfying the three bullet conditions, denoted \(\mathcal S\)). This argument lower-bounds the volume of a phase-separated subfamily without conditioning a near-return estimate on a rare trajectory.

## 4. A phase-uniform family of actual polynomial quasimodes

Put \(k=T+M\). For \(x\in\mathcal S\), sharp telescoping on the strictly interior portion gives \(\|D^T\Gamma_x-Q^T\Gamma_x\|=O_A(N^{-A})\). The strict interior condition at date zero ensures \(P\Gamma_x=\Gamma_x+O_A(N^{-A})\). The soft-damped packet has a genuinely buffered exit by date \(k\); the endpoint-pinched identity (3) therefore implies \(\|D^k\Gamma_x\|=O_A(N^{-A})\). One may not instead assume all sharp masks in the last \(M\) dates have negligible disturbance.

For \(T-L_r\le j\le k-1,\ j\ne T\), we have, uniformly on the same centers,
\[
             |\langle Q^T\Gamma_x,D^j\Gamma_x\rangle|=o(1).
\tag{6}
\]
For \(j\ge1\), use (3), the input interior mask and the output test \(PQ^T\Gamma_x=Q^T\Gamma_x+O_A(N^{-A})\) to replace \(D^j\) in this overlap by \(K^j\); for \(j=0\) simply use \(\Gamma_x\). Their two free classical centers are at least \(2N^{-\nu}\) apart. The fixed first-order marginal Husimi cap estimates in the full product space localize \(Q^T\Gamma_x\) and \(K^j\Gamma_x\) inside \(o(N^{-\nu})\) neighborhoods, up to \(o(1)\) absolute Husimi mass. Split the exact frame overlap at a ball around the first center and apply Cauchy--Schwarz on the two pieces. This proves (6) even when the damped vector is not a product. The constants for these finitely many neighboring indices are uniform in \(z\).

Pair \(S_k(D,z)\Gamma_x\) with the unit vector \(Q^T\Gamma_x\). The \(j=T\) term has magnitude \(r^{M-1}(1-o(1))\). The other finitely many comparable terms are \(o(1)\) by (6). The sum of **all** earlier terms \(j<T-L_r\) has norm at most \(r^{M+L_r}/(1-r)\le r^{M-1}/4\) by the geometric series. Hence for all sufficiently large \(N\),
\[
          \|S_k(D,z)\Gamma_x\|\ge b_r:=r^{M-1}/2
                \quad (x\in\mathcal S,\ |z|=r).
\tag{7}
\]
This isolates one time without assuming all the \(T\) iterates are orthogonal or averaging the phase.

Define the positive subframe operator \(M_\mathcal S=\sum_{x\in\mathcal S}N^{-4}|\Gamma_x\rangle\langle\Gamma_x|\le I\), \(v={\rm Tr}\,M_\mathcal S\ge c'de^{-cT}\), and \(\Omega=S_k M_\mathcal S S_k^*\). Then
\[
 \|\Omega\|\le(1-r)^{-2},\qquad {\rm Tr}\,\Omega\ge b_r^2 v,
 \qquad {\rm Tr}\big[(D-zI)^*(D-zI)\Omega\big]\le4r^{2k}v .
\]
The last inequality follows from (4) and \(\|D^k\Gamma_x\|=O_A(N^{-A})\), choosing \(A>a|\log r|+2\) so this is at most \(r^k\). Put \(H=(D-zI)^*(D-zI)\), \(\delta=4r^k/b_r\), and \(\Pi=\mathbf1_{[0,\delta^2]}(H)\). Since \(H\ge\delta^2(I-\Pi)\) and \(\Omega\ge0\), the complementary trace mass is at most \(\delta^{-2}\operatorname{Tr}(H\Omega)\le b_r^2v/4\), without any commutation assumption. Also \(\operatorname{Tr}(\Pi\Omega)\le\|\Omega\|\operatorname{rank}\Pi\). Thus \(\operatorname{rank}\Pi\ge (3/4)b_r^2(1-r)^2v\): at least \(c_r d e^{-cT}\) genuine singular values of \(D-zI\) are \(\le C_r r^T\). This is a dimension estimate, not just the existence of a single pseudoeigenvector.

## 5. Matching at a tower-dependent threshold

For the upper bound choose an even \(T=s\log N/|\log r|+O_r(1)\) such that \((1-r)r^T/2\ge N^{-s}\); for the lower bound choose \(T=s\log N/|\log r|+O_r(1)\) such that \(C_r r^T\le N^{-s}\). These are different clocks if needed. If \(s<s_*(r)=a|\log r|\) all the fixed clock shifts fit the corridor eventually. Both ranks have order \(d e^{-cT}\asymp N^{4-sc/|\log r|}\), proving (1). The exterior zero block and the rank-two exact permutation block have shifted singular values \(r\) and \(|1-z|\ge1-r\), respectively. Neither contributes at \(N^{-s}\) for large \(N\); the same unnormalized count holds on the Haar-complementary retained space.

**Dependencies and nonclaims.** Load-bearing native inputs are the correct ordinary projector (TRACE-1603), physical-to-structural margin (TRACE-1259), two-sided collision pressure (TRACE-1307), the fixed-order physical packet calculus (TRACE-1312), and the separately audited no-return softening plus damped-packet extension. This is a finite-\(N\) count at a moving threshold; the iterated limiting Jordan CDF at fixed thresholds does not imply it. It supplies neither the exact multiplicative asymptotic constant, a boundary analogue at unit radius, nor unmonitored Heisenberg-time cancellation.
