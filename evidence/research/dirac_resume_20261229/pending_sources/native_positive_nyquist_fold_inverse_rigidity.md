# Inverse rigidity at the sharp unmarked Nyquist bound; quadratic propagation from a one-period return

Use the notation of `native_sharp_nyquist_fold_direct_canonical.md` (proof SHA 4b27ba6f76a5650d7bbf1a851bd87a45a3aa69c5d53bdcb8be69691e7175e70d). Assume only D_N>0. For each k≥0 define a finite positive measure on [0,1/2] from the actual unmarked spectrum:
$$
 \mu_k=D_N^{-1}\sum_{r=1}^{N-1} t_r |g_{kN+r}|^2\delta_{t_r},\quad
 t_r=\min(r/N,1-r/N),\quad
 A_k=\tfrac12(2k+1)^2.
$$
Its total mass is at most A_k. Define Δ_s=F_s−I, its Hilbert--Schmidt norm d=(N D_N)^(1/2), and the directly measurable critical wrap defect
$$
 \delta=\|\Delta_N-\Delta_0\|_F/d .
$$
For example δ² is the normalized sum over distinct spectral labels of their squared critical N-clock overlap times |exp(2πiN(θ_a−θ_b))−1|². No randomness or classical-orbit sign model is involved.

**1. Quadratic propagation.** Put q_k=k(k+1)/2 and f_a(t)=min(t,a)/t for 0<a≤1/2, extended by f_a(0)=1. For all N,k,a,
$$
 \left|\int f_a\,d[\mu_k-(1-q_k)\mu_0-q_k\mu_1]\right|
 \le C_k\delta,\qquad C_k=(2k+1)k^2+3q_k .                         \tag{1}
$$
In particular whenever δ→0, *every* collection of weak subsequential limiting measures has the form
$$\mu_k^*=\mu_0^*+q_k\sigma,\qquad \sigma=\mu_1^*-\mu_0^*\ge0.$$
This concerns reflected masses about the middle of each Heisenberg band; absent saturation the two sides are not individually identified. There is no assumption D_N→0, and δ here is a property of the real spectrum, not a free phase perturbation.

**2. A single extremal canonical band rigidly fixes every band.** Let ε_N=1−V_N/(144D_N), necessarily in [0,1]. For every k≥0 and N≥2,
$$
 0\le A_k-\mu_k([0,1/2])\le C'_k\sqrt{\epsilon_N},\qquad
 \int(1/2-t)\,d\mu_k(t)\le C'_k\sqrt{\epsilon_N}.                    \tag{2}
$$
Thus the complete unreflected triangular form-factor mass on every band k+[0,1], divided by D_N, converges to A_k δ_(1/2) whenever ε_N→0. This even determines the *full* trajectory of tent energies: 0≤1−V_N^(k)/[16(2k+1)²D_N]≤C''_k sqrt(ε_N). Constants need only depend on the fixed k. This rigidity is a converse to the sharp universal upper bound, not an assertion that the literal nonlinear spectrum is near its extremizer. The exact native-prefix passive constructions of the companion attain this regime simultaneously and show it is nonempty even with those constraints. Full Sine₂ is not an extremizer comparison.

**Proof of propagation.** Let U be conjugation on the Hilbert space of Hermitian matrices by the diagonal unitary diag(e^(2πiθ_j)), so that U^hΔ_s=Δ_(s+h), and put T=U^N and u=Δ_0/d with ||u||_F=1. Given any integer cut l between 0 and N/2, take J=[0,l), I'=[l,N) and w=U^l u. For the sparse calendar J union (kN+I'), its normalized defect vector is exactly
$$
 z_k=u+\sum_{j=0}^{k-1}(T^{j+1}u-T^j w).
$$
Indeed F(I'+N)−F(I')=F_N−F_l and the other equalities follow by translation. The sparse calendar's defect squared consists of the same two within-block energies as at k=0, plus two cross terms with multiplicity min(r,N−r,l,N−l). Thus if M_k(a)=∫ f_a dμ_k,
$$
 2[M_k(l/N)-M_0(l/N)]=\|z_k\|_F^2-1 .
$$
At l=0 take M_k(0)=0 (no finite atom at zero). Since T and U^l commute, both ||Tu−u|| and ||Tw−w|| equal δ. Telescoping their unitary powers gives
$$\|z_k-[(1+k)u-kw]\|_F\le k^2\delta.$$
Both vectors have norm ≤2k+1 and ||(1+k)u−kw||²=1+2k(k+1)(1−Re⟨u,w⟩). Hence
$$
 |M_k-M_0-k(k+1)(1-\mathrm{Re}\langle u,w\rangle)|\le (2k+1)k^2\delta .
$$
Subtract q_k times the corresponding k=1 estimate. This proves (1) at the cut grid; M_k(a) is linear between its mesh points, constant from floor(N/2)/N to 1/2 in odd dimension, giving it for every a>0.

The measures have fixed-k bounded mass. For weak limits, f_a is bounded continuous including at zero, even if a limiting atom arrives from very small r/N. The family of all f_a separates finite signed measures: the right a-derivative of their integral equals ∫_(t>a) t^(-1)dμ(t) for 0<a<1/2, identifying the measure on (0,1/2], and letting a decrease to zero identifies the atom at zero by bounded convergence. Thus simultaneous subsequential limits (use a countable diagonal extraction if starting with a finite collection) satisfy the measure equality for every k. For each nonnegative test divide μ_k^*=μ_0^*+q_k(μ_1^*−μ_0^*) by q_k and let k→∞ only *after* taking the subsequential limits. Positivity gives σ≥0.

**Proof of inverse rigidity.** Write m_k for the total μ_k mass. At l=floor(N/2), W(t)=16(4t−1)_+²/t with W(0)=0 satisfies V_N^(k)/D_N=∫W dμ_k. On [0,1/2],
$$
 64(1/2-t)\le 32-W(t)\le192(1/2-t).
$$
For t≤1/4 this is immediate; for t=1/2−x≥1/4 the ratio (32−W)/(1/2−t)=16(6−16x)/(1/2−x) is between 128 and 192. Consequently m_1≥(9/2)(1−ε_N), and L_1:=∫(1/2−t)dμ_1≤(9/4)ε_N.

The within-block part of ||z_1||² is nonnegative, so ||u+Tu−w||²≥2m_1≥9(1−ε_N). For the three unit vectors u,Tu,−w, the deficit of their squared sum from 9 equals the sum of all three squared pairwise differences. Therefore δ≤3sqrt(ε_N). The unchanged within-block part is exactly 1−2m_0, and ||z_1||²≤9 also gives 0≤1/2−m_0≤(9/2)ε_N. Applying (1) at a=1/2 already proves the first inequality of (2) with an O_k(sqrt ε_N) error; here A_k=1/2+4q_k.

The key extra test is L(t)=1/2−t=2∫_0^(1/2) f_a(t) da−1/2, also at t=0. Thus (1) controls the same signed combination of L_j=∫L dμ_j to error at most (3/2)C_k δ. For k=2, q_2=3, and positivity L_2≥0 gives 2L_0≤3L_1+(3/2)C_2δ. Thus L_0=O(sqrt ε_N); (1) with this same test gives (2) for every fixed k. The full unreflected weighted measure on r/N has exactly the same total and the same distance integral from 1/2 since |r/N−1/2|=1/2−t_r. This implies concentration also before folding and quantitative bounded-Lipschitz control. Finally
$$
 32 A_k-V_N^{(k)}/D_N
  =32(A_k-m_k)+\int(32-W(t))d\mu_k .
$$
Using (2) and the displayed pointwise bound on W finishes the proof. Removing the need for any a priori closeness of individual eigenangles to a regular clock is essential: the hypotheses here use only two directly defined aggregate physical spectral measurements. No signed W6 aperture, probability ensemble, or unproved conclusion about the actual D_N is used.
