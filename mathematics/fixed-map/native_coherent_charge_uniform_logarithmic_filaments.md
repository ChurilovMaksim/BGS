# Almost full charge packets in operator norm through every signed logarithmic time

Use the actual native N=41^n, literal coupling, true dual-Bloch fibres,
notation E,E_j,d,ε,ℓ=1/floor(N^(1/12)), H_s=(V_θ^{(s)})^⊗2, and
two-body structural charge POVM P_θ from the exact previous stage24
source 2f8b93602452eb84065ced13d956cb6ed373bd9f41ba571912f519d4d58a8a24,
theorem (1), §§1,3. Write ρ_a=Tr_other(E/d), G_a=1_[0,2/N](ρ_a),
G=G_1⊗G_2, Δ=Σ_a||ρ_a−I/N||_1=O(√ε). Let
e_N=C(ε^(1/4)+N^(-δ0)) be the rank-loss estimate of that theorem,
and l_N=C(sqrt(e_N)+ε^(1/4)) its average initial charge leakage.
Let K0=1/2+ε_* and γ>0 be the genuine uniform all-fibre powers of
TRACE1308, exact theorem eq. (T) in
native_all_twist_supercritical_corridor_and_short_path_invisibility.md.
Write λ=3+2√2. Electric/physical times s throughout are signed integers.
Balls mean supremum-norm balls on the charge torus.

Fix 0<r<b<1/12 and c≥0 with c+b≤K0. There are orthogonal subprojections
E'_j≤E_j (one for each genuine charge label, dropping zero ones) of total
rank at least d[1−e_N−h_N], for a deterministic
$$h_N=C\sqrt{\Delta+l_N+(1+\log N)N^{-2\gamma}}.$$
In particular the relative loss tends to zero whenever ε→0 at **any**
rate. For *every unit vector* ψ∈E'_j, *simultaneously for all* |s|≤
c log_λ N, one has
$$
 \langle H_s\psi,\mathcal P_{B^s\theta}
  (\mathbb T^2\setminus L^s B(t_j,N^{-r}))H_s\psi\rangle
  \le C\big(\sqrt{h_N}+N^{-2(1/12-b)}\big).
 \tag{1}
$$
This is an operator-norm bound on each compressed positive effect, not
just an average over basis vectors. L^s is an exact toral automorphism:
each possibly wrapped, long thin packet has Lebesgue area 4N^(-2r) for
large N. No isotropic-diameter bound on these filaments is implicit.
Taking sufficiently small fixed b,r allows c>1/2 up to but not including
K0; the positive margin ε_* is only the actual one in TRACE1308.

One can impose, on the **same subprojections**, the stronger isotropic
location at the shorter clocks: for any fixed R,C>0 with R+C<1/12 choose
B0 strictly between R and 1/12−C. For every |s|≤C log_λ N and all
ψ as above, the mass outside B(L^s t_j,N^-R) is at most
C′(sqrt(h_N)+N^(-2(1/12−C−B0))). Any fixed finite list of such parameter
choices may be handled at once with constants depending on that list.
All retained vectors also have initial original-cell leakage at most h_N.
These statements require no size lower bound on d or individual d_j.

**The point of the single common truncation.** Directly summing the
predecessor's final per-clock o(1) bound would pay log N times a power of
ε, which need not vanish. We sum only the inverse-power errors of genuinely
trimmed anti-Wick comparisons. The marginal and original-cell losses are
paid **once**, on the original fibre, for all comparisons and times.

Write A_θ(k)=∫e(k·t)P_θ(dt) and U_θ(k)=p_k^-2 W_k(θ)^⊗2 as in stage24,
p_k=exp(ic_τ k_u k_s/N), and D_θ(k)=U_θ(k)−A_θ(k), ||D_θ(k)||≤2.
Positive product frame gives A_θ(k)=A_N^θ(e(k·h))^⊗2 and TRACE1308
estimates the one-leg difference after removing p_k in normalized HS norm
by O(N^-γ) for every |k|≤C N^K0. Both one-leg factors are contractions.
Since Tr_other(G E G/d)≤2I/N on each leg, two-term tensor telescoping gives
$$d^{-1}\|D_\theta(k)G E\|_{HS}^2\le C N^{-2\gamma}. \tag{2}$$
Explicitly, each tensor-product error applied to GE has squared normalized
trace ≤(2/N)Tr(one-leg-error* one-leg-error), using other-leg op norm≤1.
The transported parent H_s E H_s* and its transported *same* local cutoff
G_s=H_s G H_s* satisfy exactly the same estimate, uniformly in s and its
true fibre, again by positivity of both marginals. No operator-norm
estimate on the entire parent E is being silently used.

For each allowed s in (1), take u uniformly in the product triangular
weights ω_q on k∈Q_q (so Σ_k ω_q(k)=1), q=floor(N^b). Pair the initial
frequency k=u with arrival k′=B^s u, an integer; ||k′||≤C λ^|s|q≤C N^K0.
For the isotropic addition at its clocks take u∈Q_{floor(N^B0)} in the same
weights and pair k=B^{-s}u, k′=u. In both tests k′=B^s k and
e(k·t_j)=e(k′·L^s t_j). Exact signed covariance
H_s U_θ(k) H_s*=U_{B^sθ}(k′) uses the invariance of k_u k_s, not a phase
choice depending on s. In the first tests |k|ℓ≤C N^(-1/12+b);
in the second |k|ℓ≤C N^(-1/12+C+B0).
For each test s define the positive operator
$$
 K_s=\sum_u\omega(u) G[ D_\theta(k)^*D_\theta(k)+
 H_s^*D_{B^s\theta}(k')^*D_{B^s\theta}(k')H_s]G .
$$
By (2) Tr(E K_s)/d≤C N^-2γ; include both types in the sum if requested.
On E_j form the positive compression of
(I−G)+P_θ(C_j^c)+Σ_s K_s, with C_j its original charge cell.
The sum of its traces over all retained predecessor blocks divided by d
is ≤Δ+l_N+C(1+log N)N^-2γ: the omitted norm of G is bounded by the
marginal positive excess, (2) applies by positivity since ΣE_j≤E, and
there are only O(log N) averaged tests. Keep the spectral subspace of
this compression with eigenvalues ≤h_N (choose constants so the discarded
rank/d≤h_N). Positivity bounds *each* summand's quadratic form there
by h_N, simultaneously on every vector; commuting summands are not needed.

For a unit ψ in that subspace, fix any retained time/test. Its averaged
squared difference ||D_θ(k)ψ||² is ≤2h_N+8h_N by splitting off G, and
the arrival version on H_s ψ has the same bound since ||(I−G)ψ||²≤h_N.
With z_k=e(k·t_j), positivity of P_θ and contractivity imply
$$\|(A_\theta(k)-z_k)\psi\|^2
 \le 2\big(1-\mathrm{Re}\,\overline z_k
        \langle\psi,A_\theta(k)\psi\rangle\big)
 \le C\big(h_N+|k|^2\ell^2\big).$$
Thus the average **squared** deviation of the initial (hence by exact
covariance also arrival) U from its scalar is ≤C(h_N+max|k|²ℓ²).
For a unitary this squared norm is twice the real-part deficit.
Replace the arrival unitary by the contraction A in that real part;
by averaged Cauchy the price is O(sqrt(h_N)). The resulting real deficit
is exactly the expectation of 1−F_q(L^{-s}t−t_j) for the returning
true charge distribution in the filament case, and of
1−F_q(t−L^st_j) in the isotropic case, F_q the positive normalized product
Fejér kernel. Off the chosen radius a single coordinate gives
F_q≤C(q times radius)^(-2)<1/2 eventually because b>r (or B0>R).
Dividing by 1/2 proves (1) and the isotropic claim. Constants may absorb
h_N into sqrt(h_N) in the nontrivial regime.

**Scope.** The extracted projectors are deterministic actual subspaces
after the hypotheses of stage24 are satisfied. They need not be invariant
under the full winding channel; a coherent superposition across different
charge labels is not supported on one claimed filament. Compression at
all clocks and all vectors in one E'_j does not evaluate Heisenberg traces
or prove full BGS. The gain beyond stage24 is simultaneous operator
control at all these times, two spatial geometries, and the longer
area-preserving transported-region horizon, not a new unconditional
assertion about the original eigenvectors.
