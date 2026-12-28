# Character-resolved collision resolvent for the signed all-distinct static trace, with coherent low-relink excursion localization

**Registry:** BGS-TRACE-1937. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Twelfth-wave actual trace reduction.** This addresses the genuine long all-singleton static sector after the norm/rank obstruction. An exact finite permutation-character Jacobi identity isolates its signed angular correction in a collision-resolvent log determinant. The established signed bit and persistent-class gaps then localize that nonlinear determinant to short or few-relink excursions without persistent long same-sign windows, simultaneously and with a superpolynomial trace error at macroscopic clocks. The residual log determinants are not evaluated. This is not a bound for unweighted BGS or all-singleton trace itself; it specifies an actual lower-dimensional, phase-sensitive quantity that still needs control.

## 1. Exact signed permutation-character log identity

Retain the actual literal static exterior \(S=S_0\) of TRACE1450/1452 on \(\mathcal R=\{(i,j):i\ne j\}\), \(D_R=N(N-1)\). Fix r≥2, put \(\mathcal H=\mathcal R^{\otimes r}\), \(V=S^{\otimes r}\) (unitary), and let \(R\) be the cyclic permutation of the r whole exterior replicas, in the orientation for which \(\operatorname{Tr}[R(A_r\otimes\cdots\otimes A_1)]=\operatorname{Tr}(A_r\cdots A_1)\). Write E for the exact all-singleton coordinate projector (all 2r underlying generator labels distinct), F=I−E for its collision complement, and \(A=EVE|_{E\mathcal H}\). These operators commute with R except for the obvious restriction notation: E, F and V independently commute with R, as does A on its reduced coordinate space. Let \(\zeta\) range over r-th roots of unity and use subscript ζ for restriction to the R-eigenspace of eigenvalue ζ. In particular \(F_\zeta\mathcal H\) is the corresponding collision eigenspace and \(q_\zeta=\operatorname{rank}F_\zeta\). Empty spaces have determinant one. For \(|z|<1\) define the **actual collision resolvent** on F\(_\zeta\mathcal H\)
\[
        H_\zeta(z)=F_\zeta(I-z V_\zeta)^{-1}F_\zeta|_{F_\zeta\mathcal H}.
\]
All determinants/logs below are finite ordinary determinants and normalized analytic logs with value zero at z=0. Then
\[
 \det(I-zA_\zeta)=\det(I-zV_\zeta)\det H_\zeta(z). \tag{1}
\]
Indeed Schur-complement the E\(_\zeta\) block \(I-zA_\zeta\) of \(I-zV_\zeta\), invertible since A is a contraction. The inverse's F diagonal block is the inverse of that Schur complement, so ordinary determinant multiplication gives (1). For unitary V the scalar spectral formula yields
\[
 \operatorname{Re}(I-zV_\zeta)^{-1}
   =\frac12\left[I+(1-|z|^2)(I-zV_\zeta)^{-*}(I-zV_\zeta)^{-1}\right]
   \succeq\tfrac12 I,
 \qquad \operatorname{Re}H_\zeta(z)\succeq\tfrac12 I. \tag{2}
\]
Thus H has all eigenvalues in the open right half-plane, is invertible, and its matrix principal log is analytic. Its trace gives the required normalized log determinant (trace of a holomorphic matrix function is the sum of its values on eigenvalues with algebraic multiplicity). Branch compatibility in (1) follows either by differentiating or since the three logs coincide at zero. No choice of individual continuous eigenvalue labels is needed.

Taking power-series log coefficients and weighting by the character ζ gives the exact formula
\[
 \boxed{\operatorname{Tr}_{E\mathcal H}(R A^d)
       =\operatorname{Tr}S^{rd}
         -d[z^d]\sum_{\zeta^r=1}\zeta\log\det H_\zeta(z),\quad d\ge1.} \tag{3}
\]
This is the actual one-copy **signed** all-distinct folded record score for r adjacent chronological length-d blocks in a trace of \(S^{rd}\), with exact all-distinct generator labels at each of their common columns. Indeed its exact tensor expression is \(\operatorname{Tr}[R(EV)^d]\); the upper row-block form of EV on E⊕F and the R-reducing coordinate splitting give \(\operatorname{Tr}_{E\mathcal H}(RA^d)\). The full unmarked tensor trace is \(\operatorname{Tr}(RV^d)=\operatorname{Tr}S^{rd}\). This statement has **no free seam insertion**: an arbitrary terminal free seam gate in general does not commute with E,R and would require a different trace-log identity. It already applies to macroscopic clocks rd∼N and is not an ensemble average.

## 2. Rank magnitude and exact permutation-character cancellation structure

The full dimension is \(D_R^r\), all-distinct rank \((N)_{2r}\) for \(N\ge2r\). Thus collision rank
\[
 q=\operatorname{rank}F=D_R^r-(N)_{2r}
           =2r(r-1)N^{2r-1}+O_r(N^{2r-2}). \tag{4}
\]
The cyclic action is free on E coordinates. Hence the E-character ranks are exactly \((N)_{2r}/r\). For \(1\le k<r\), \(\operatorname{Tr}(R^k|_{\mathcal H})=D_R^{\gcd(r,k)}\) by counting coordinate tuples constant around the cycles of the k-shift. These tuples all belong to F, since a nontrivial shift repeats a full exterior label. Orthogonal finite Fourier projection onto the character then gives exactly
\[
 q_\zeta=\frac1r\left(q+\sum_{k=1}^{r-1}\bar\zeta^k D_R^{\gcd(r,k)}\right),
 \quad \sum_\zeta q_\zeta=q,
 \quad \sum_\zeta\zeta q_\zeta=\operatorname{Tr}(R|_F)=D_R. \tag{5}
\]
These identities explain why summing **absolute** determinant ranks misses the available directional character cancellation. They do not by themselves imply cancellation of the log determinants, whose spectral angular data can differ by character.

For fixed unitary V, (2) implies the imaginary part of each log determinant in its normalized branch is bounded in absolute value by \(\pi q_\zeta/2\), by summing the principal eigenvalue arguments. For an analytic function f normalized by f(0)=0 the nth Taylor coefficient, n≥1, equals \(2i t^{-n}\) times the nth Fourier coefficient of its imaginary part on the circle |z|=t<1 (the conjugate analytic series has no positive modes). Thus \(|[z^d]\log\det H_\zeta|\le\pi q_\zeta\) letting t↑1. The absolute rank bound therefore gives only O(dq) on the correction in (3), i.e. O(N^{2r}) at d∼N. This is nowhere near the needed normalized microscopic pin scale. The usual finite rank telescoping bound leads to the same size, not a phase estimate.

**A more explicit character cancellation target.** Split F as the span \(F_{\rm reg}\) of cyclic coordinate orbits of length r and \(F_{\rm short}\) of all shorter orbits; the latter has rank at most \(\sum_{k=1}^{r-1}D_R^{\gcd(r,k)}\), bounded by O\(_r(N^r)\) and by O\(_r(N^2)\) for prime r. Write L=rank(F_reg)/r and choose one coordinate representative of each regular orbit. Identifying its ζ-character subspace with \(\mathbb C^L\) by the isometry \(v\mapsto r^{-1/2}\sum_{t=0}^{r-1}\zeta^{-t}R^t v\), the regular diagonal block of H has the exact orbit Fourier formula
\[
 H_{\rm reg,\zeta}(z)=\sum_{s=0}^{r-1}\zeta^{-s}H_s(z),\qquad
       (H_s(z))_{x,y}=\langle x,(I-zV)^{-1}R^s y\rangle, \tag{6}
\]
where x,y are the chosen regular representatives. Indeed commuting R past the resolvent makes the sum over the two orbit times depend only on their difference. All blocks \(H_{\rm reg,\zeta}\) and their average \(H_0\) have real part ≥1/2 by (2). Let \(J_{\rm short,\zeta}\) be the Schur complement of this regular block in \(H_\zeta\), on its short-character space. It also satisfies \(\operatorname{Re}J_{\rm short,\zeta}\succeq\tfrac12 I\): for a short vector y apply (2) to \((x,y)\) with \(x=-H_{rr}^{-1}H_{rs}y\), so the output's regular component vanishes and its short component is the Schur complement y. Thus
\[
 \sum_\zeta\zeta\log\det H_\zeta
 = \sum_\zeta\zeta\big(\log\det H_{\rm reg,\zeta}-\log\det H_0\big)
     +\sum_\zeta\zeta\log\det J_{\rm short,\zeta}. \tag{7}
\]
The common regular term cancels exactly because \(\sum_\zeta\zeta=0\). Along the segment between H\(_{\rm reg,\zeta}\) and H0 the inverse norm is ≤2 by accretivity; differentiating logdet gives
\[
 \left|\sum_\zeta\zeta\big(\log\det H_{\rm reg,\zeta}-\log\det H_0\big)\right|
       \le 2\sum_\zeta\|H_{\rm reg,\zeta}-H_0\|_1
       \le 2r\sum_{s\ne0}\|H_s\|_1. \tag{8}
\]
In each difference the logs are the common normalized analytic branches (both value zero at z=0). Equations (6)–(8) pinpoint the remaining character-dependent interference: the regular collision-resolvent's transfer **between shifted orbit representatives**, plus a smaller-rank short-orbit Schur log. The latter's rank-based coefficient bound is still O(d rank F_short), at least potentially too large even for r=2 or prime r. No small bound on the offshift matrices H_s at Heisenberg frequencies or on the short Schur angular correction is established here. In particular (8) is an exact deterministic reduction and sufficient additional condition, not an inferred angular decorrelation from the stochastic transition law. Both kinds of orbit transfer are in the actual native static basis.

## 3. Simultaneous coherent excursion localization inside the nonlinear determinant

Now invoke the separately proved eleventh-wave exact static partial partition and entropy-free bit theorems. For every coordinate tuple the exact equality partition of its 2r labels is unique; let its orthogonal coordinate projector be \(E_\pi\), with \(\sum E_\pi=I\). Call an edge bad for the **relink bit** if there exist overlapping unequal nonsingleton classes on its two dates, optionally also if an identical higher-multiplicity class persists across those dates (we may include both throughout). Define the exact matrices
\[
 B=\sum_{\text{counted edges }(\sigma,\pi)}E_\sigma VE_\pi,
 \qquad C=V-B,
 \qquad \delta_N=\|B\|\le C_r\sqrt{p_N}=O(N^{-\alpha/2})
\]
by the actual endpoint-local singleton-transfer theorem (the number of partitions depends only on r). Here p_N is the maintained native generator pmax, with \(0<\alpha\le1\). Both B,C commute with R: the predicate is invariant under relabeling whole replicas, including their sign legs. Introduce the complex counting variable w and exact weighted edge matrix
\[
                         T(w)=C+w B=V+(w-1)B. \tag{9}
\]
For every coordinate history each edge weight is exactly w to the power of its bit. Put \(R_N=N^{\alpha/8}>1\). On \(|w|=R_N\), \(\|T(w)-V\|\le(R_N+1)\delta_N=O(N^{-3\alpha/8})\), so \(\|T(w)\|\le1+O(R_N\delta_N)\).

A second independent deletion is possible within the same polynomial model. For any specified same-sign pair a of generator label legs from different exterior replicas, let Q_a impose equality of its two coordinates, all other labels free. For V, the actual singleton theorem proves a uniform two-step gap \(\rho_*<1\) for any three consecutive such projections and their arbitrary coordinate subprojections. On \(|w|=R_N\) replace the two V transitions by T(w); their product differs in norm by at most \(\|T-V\|(1+\|T\|)=o(1)\), including all intervening projections. Thus the uniform two-step contraction persists with a fixed \(\rho'\in(\rho_*,1)\) for all sufficiently large N. This is an ordinary stable operator estimate, not stochastic weighting with a modulus greater than one.

Take a deterministic grid of consecutive full windows of length \(L_N=\lceil C_J\log N\rceil\) **output columns**, followed by a final shorter free window. The constant \(C_J\) will be chosen for any requested exponent J. In each full window let its bad event mean that at least one of the fixed finite \(J_r=2\binom r2\) same-sign pair equalities persists throughout its output columns. The exact window polynomial for this event is \(Y(w)\), obtained by inclusion-exclusion over all nonempty subsets of these pair possibilities; an intersection imposes the product of their commuting Q projections on every output column, with transition T(w) and one initial step. This polynomial counts each history in the event exactly once with its original complex amplitude times w to its total relink count **on the window's edges**, including its first incoming edge. Every intersection projector is a subprojection of one specified pair; grouped two-step loss and the initial \(\|T(w)\|\) factor prove uniformly on \(|w|=R_N\)
\[
 \|Y(w)\|\le (2^{J_r}-1)(1+O(R_N\delta_N))
             (\rho')^{\lfloor (L_N-1)/2\rfloor}\le\eta_N:=N^{-J} \tag{10}
\]
for sufficiently large fixed \(C_J\). The same bound holds at w=1 by the corresponding V gap (or by the analytic maximum principle applied to scalar matrix entries and operator duality). For each full window the exact no-bad polynomial is \(Z(w)=T(w)^{L_N}-Y(w)\), **not** assumed contractive.

For a length-n excursion (n individual tensor edges, from its input tuple through n output tuples), write \(n=hL_N+t\), \(0\le t<L_N\). Define the polynomial \(Z_n(w)=T(w)^t Z(w)^h\) in chronological product order, with the final free short window. Each coefficient of \(w^k\) is the exact signed sum of excursions with k counted relinks and **no bad full grid window**; the binomial/Boolean inclusion-exclusion in a window and the full product across disjoint windows count precisely those histories. The weight of an incoming edge is included exactly once, also when a window starts, so relinks between windows are counted correctly. There is no assertion about a bad run crossing the input tuple outside this specified grid, and the final short free window carries no same-sign constraint. Every matrix here commutes with R, since relink bits and the existential same-sign-pair window event are invariant under whole replica permutations. This fact will ensure that the truncated collision resolvent remains character-diagonal.

On \(|w|=R_N\) set \(u_N=O(R_N\delta_N)\) with a positive uniform constant; by (9)–(10) we have
\[
 \|Z_n(w)\|\le (1+u_N)^t((1+u_N)^{L_N}+\eta_N)^h
                          \le\exp[n(u_N+\eta_N)]. \tag{11}
\]
Cauchy coefficient extraction in w gives \(\|[w^k]Z_n(w)\|\le R_N^{-k}\exp[n(u_N+\eta_N)]\). Choose a fixed \(\alpha/4<\beta<1\) and for \(n\ge N^\beta\) put \(K_n=\lceil n N^{-\alpha/4}\rceil\). Summing k≥K_n yields
\[
 \|\sum_{k\ge K_n}[w^k]Z_n(w)\|
 \le 2\exp[n(u_N+\eta_N)-K_n\log R_N]
 \le 2e^{-c n N^{-\alpha/4}\log N}. \tag{12}
\]
The last step uses \(u_N=O(N^{-3\alpha/8})=o(N^{-\alpha/4}\log N)\), and choose J>1, so η costs no change. This is a joint bound on high relinks **inside the no-bad-window event**, not an unjustified application of the relink union bound to an arbitrary subset of hidden paths. Its proof uses the persistent-pair gap after the actual small complex counting perturbation. Thus the two masks can be combined without an overlapping-union error.

At w=1, deleting bad windows alone has exact complement \(Z_n(1)\). Since \(V^{L_N}=Y(1)+Z(1)\), \(\|Y(1)\|\le\eta_N\), \(\|Z(1)\|\le1+\eta_N\), the norm of the signed union difference obeys
\[
       \|V^n-Z_n(1)\|\le (1+2\eta_N)^h-(1+\eta_N)^h
                        \le n\eta_N e^{2n\eta_N}. \tag{13}
\]
The free tail has literal norm one at w=1. Define the actual retained excursion operator
\[
 W_n=\begin{cases}
        Z_n(1), & n<N^\beta,\\
        \displaystyle\sum_{0\le k<K_n}[w^k]Z_n(w),& n\ge N^\beta,
      \end{cases}\qquad W_0=I . \tag{14}
\]
Thus short excursions keep all relink counts but still omit bad full windows when such windows exist. Long excursions have few counted relink/persistent-higher edges and no persistent same-sign full grid windows (a run of length ≥2L_N consecutive output columns necessarily contains a full grid window). Equations (12)–(13) prove an **actual operator norm bound on the exact signed removed excursion union**, for every n, with no sum of microscopic absolute path weights. The permissible masks depend on the deterministic elapsed excursion length n; the grid resets at each excursion input. This is not a claim about a single global grid across the subsequent log expansion's excursions.

Fix any a>0, set \(r_N=e^{-a/N}\) (radius symbol r_N distinct from replica count r). For N large with \(2\eta_N<a/(2N)\), sum (13) with the radius weights:
\[
 \sum_{n\ge0} r_N^n\|V^n-Z_n(1)\|
       \le \eta_N\sum_{n\ge0} n e^{-a n/(2N)}=O_a(\eta_N N^2).
\]
The sum of (12) from \(n\ge N^\beta\) is smaller than every inverse polynomial: the exponent's first value is \(c N^{\beta-\alpha/4}\log N\), and the geometric denominator is at most polynomial in N. Consequently for any desired fixed A>0, by choosing J and then \(C_J\) sufficiently large, the rank-preserving collision-resolvent replacement
\[
        H^{\rm loc}(z)=\sum_{n\ge0} z^n F W_n F\big|_{F\mathcal H}
\]
satisfies
\[
             \boxed{\sup_{|z|\le r_N}\|H(z)-H^{\rm loc}(z)\|=O_A(N^{-A}).} \tag{15}
\]
This function is analytic on a neighborhood of the closed radius-r_N disk: for large n, (12) and \(\|Z_n(1)\|\le(1+\eta_N)^n\) bound \(\|W_n\|\) by this latter slow exponential plus the exponentially decreasing error; sufficiently small η guarantees convergence for a slightly larger radius. We do not infer convergence on |z|=1 from the cruder growth bound at |w|=R_N. Every W_n commutes with R, and W0=I. Thus (15) holds on each collision-character subspace, where at zero the replacement is still the identity. No spectral count or positivity of an angular coefficient was used to obtain this operator error.

## 4. Nonlinear log determinant variation at the Heisenberg coefficient scale

For large N the replacement and every convex interpolant between \(H_\zeta(z)\) and \(H_\zeta^{\rm loc}(z)\) on this disk has real part at least I/4 by (2),(15). Inverse norms are at most four, and each determinant has its normalized analytic logarithm there. At any fixed z interpolate \(H_s=(1-s)H_\zeta+sH_\zeta^{\rm loc}\), 0≤s≤1. Differentiating along s integrates the exact identity
\[
 \log\det H_\zeta^{\rm loc}-\log\det H_\zeta
          =\int_0^1\operatorname{Tr}\!\left[H_s^{-1}
                  (H_\zeta^{\rm loc}-H_\zeta)\right]ds.
\]
There is no multiple-of-2π ambiguity: the logs are analytic and normalized on the same connected disk; the interpolant stays strictly accretive. Hence the absolute weighted log difference is at most \(4 q\,\|H^{\rm loc}-H\|\), polynomial q from (4). Taking any sufficiently strong A in (15) and a Cauchy coefficient at radius r_N for d∈[a_0 N,b_0 N], \(r_N^{-d}\le e^{ab_0}\), yields for every prescribed fixed B>0
\[
 \boxed{\operatorname{Tr}_{E\mathcal H}(R A^d)
 =\operatorname{Tr}S^{rd}
  -d[z^d]\sum_{\zeta^r=1}\zeta\log\det H_\zeta^{\rm loc}(z)
        +O_B(N^{-B}).} \tag{16}
\]
This is an actual nonlinear determinant/excursion localization: the union deletions have been transmitted through an inverse-resolvent-derived analytic log and its macroscopic Taylor coefficient, not merely applied to a linear trace after assuming positivity. All choices of A,J,C_J for a requested B are fixed independently of N. The full determinant still has potentially enormous rank and the surviving soft, low-relink, short nonbalanced pulses and fully distinct excursions can carry arbitrary angular interference. In particular (16) does **not** bound either log determinant or \(\operatorname{Tr}S^{rd}\) to the required microscopic normalized error. It specifies where the missing phase cancellation must occur. The exact character-rank decomposition (5)–(8) can also be formed for the replacement (with inverse norm constants adjusted to four), but no small offshift trace norm or short-orbit Schur coefficient follows from the localization alone.

**Dependency/scope.** TRACE1450/1452 actual unitary/static exterior and pmax TRACE1366; reviewed eleventh singleton endpoint-local signed transfer and spectral entropy-free relink/persistent-grid deletions; elementary Jacobi/Schur determinant, accretivity of unitary resolvent, character decomposition and complex Cauchy coefficient identities given here. No synthetic alternative dynamics, phase averaging, or unsupported long fixed-pin conclusion. The actual all-distinct short macroscopic norm/rank obstruction remains entirely compatible with this trace-level angular localization.
