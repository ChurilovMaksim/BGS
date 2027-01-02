# Actual fixed-hole effective-aperture QE and diagonal thinning for scattering renormalization

**Native scope.** The exact open feedback scattering construction d8b and Cayley microscopic equivalence d3c use P_eff=(I-Q)/(I+Q), not automatically the original absorption symbol. We give an actual fixed-hole QE proof and a diagonal thinning that avoids assuming quantitative uniform QE for arbitrary shrinking transformed apertures. The actual fixed deterministic U is not changed. The required deep FUP for each fixed observing hole is the maintained native theorem; it is not reproved here. Weak spectral equivalence to the resulting scattering model still does not determine its law.

## 1. Fixed hole and transformed symbol, not just operator comparison

Fix a sufficiently small physical radius r>0 and center in the canonical chart. Choose the admitted actual heat-majority aperture construction from a fixed smooth real base b_r in [0,1], plateau on the inner observation set, zero on fixed buffered outside, with regular half-level boundary of area zero. Let g_{N,r}=majority(e^{t_N Δ}b_r), t_N~N^-1 polylog, odd degree M_N→∞ polylog as in maintained TRACE2133. In the actual construction all required fixed-order tiny-strip Fourier moments are polylog for this fixed r; Q_{N,r}=AW(q_{N,r}), q=1-g, 0<=Q<=I. For every point outside the regular half-level boundary the heat convolution tends to b_r and majority probability tends to 1 if b_r>1/2 and 0 if b_r<1/2, by the elementary binomial concentration. Hence g_{N,r}→1_{Omega_r} in L² of normalized physical area, Omega_r={b_r>1/2}, of positive area a_r. In particular d_{N,r}=g/(2-g)→the SAME indicator in L² and in measure; using only d between g/2 and g would not prove the desired scalar covariance.

The actual effective operator of the feedback colligation is P_eff,N,r=(I-Q)(I+Q)^-1. Let f(s)=(1-s)/(1+s) on [0,1]. For every fixed accuracy epsilon>0 approximate f uniformly by a fixed real polynomial f_eps (or the geometric inverse series). Since Q positive contraction, exact spectral functional calculus gives op difference <=epsilon. Fixed-degree semiclassical product calculus on the actual aperture symbol, with required fixed-order derivative/Fourier moments polylog, gives

    || f_eps(Q) - Op_N(f_eps(q_{N,r})) ||_{2,N}=o(1)                         (1)

for each fixed polynomial. It also gives normalized trace comparison; AW vs Weyl replacement uses the maintained fixed-order symbol moment estimates. The actual symbol f_eps(q_{N,r}) differs from d_{N,r} by <=epsilon on the real torus. Its fixed-order norm is bounded polylog, with constants allowed to depend on the fixed polynomial and r. The exact finite Weyl Parseval plus negligible aliases then bounds normalized HS of its quantization minus any fixed smooth test p by its L² distance plus o(1). For detail the aliased Fourier sum can be bounded by arbitrary fixed derivative norms through high-order tail, since each fixed derivative is only polylog; this avoids invoking HS isometry for arbitrary nonsmooth symbols.

Choose fixed smooth p_ε approximating 1_Omega_r in L² to accuracy epsilon (regular boundary is enough). Dominated convergence for d_{N,r} and the preceding estimates give

    limsup_N ||P_eff,N,r - Op_N(p_epsilon)||_{2,N} <= C epsilon.             (2)

Consequently a_{N,r}=Tr P_eff,N,r/N→a_r>0. All these estimates are on the actual positive effective aperture. They do not require a fixed error expansion of f(Q) uniformly at arbitrarily high polynomial order.

## 2. Relative short time-average QE at each fixed r

For every fixed integer T, fixed-time actual Egorov for the smooth p_epsilon and (2) (unitary conjugation preserves HS) show that the norm of the time average of P_eff minus a_{N,r}I is bounded in the limsup N by C epsilon plus

    || T^-1 sum_{t=0}^{T-1} p_epsilon∘F^t - integral p_epsilon ||_{L²}.

Equivalently one can replace p_epsilon by the indicator after adding its L² error. The actual classical F preserves area and is ergodic (maintained Anosov assumptions); the L² mean ergodic theorem makes the latter go to zero as T→∞. First fix epsilon and T and then let N→∞, afterwards choose epsilon small and T large. A deterministic slow diagonal T_N→∞, T_N<=c logN, therefore gives

    ||(P_eff)_{T_N}/a_{N,r}-I||_{2,N}→0.                                  (3)

No quantitative uniform mixing estimate in r or in the high derivatives of heat-majority was used. For each fixed r, a_r>0, so normalized relative error tends zero. From (3), the exact spectral local compression bound E_Theta||Pi_R P_eff Pi_R/a−Pi_R||HS²<=C R eta_N² for R T_N/N sufficiently small follows, as in5247/d3c. The same proof applies to small scalar feedback U_chi if T_N ||U_chi−U||/a→0 and, for derivative aperture D_chi, ||D_chi−P_eff||/a→0. All those perturbations are actual unitary maps and the comparison of powers is a simple op-norm telescope, not an assumption of their fixed-time Egorov uniformly in chi.

## 3. Slowly shrinking choices by diagonal selection; literal U unchanged

Take any sequence of fixed radii r_j↓0 in allowed charts with regular boundary and positive a_j=area(Omega_rj)↓0. For each fixed j, the maintained fixed-hole FUP gives deep contraction of actual A_{N,r_j}=U_N Q_{N,r_j}: for every fixed B, e.g. choose an observation time ell_{N,j}=C_{j,B} logN (or the maintained log^{1+o1} bound) so ||A^ell||<=N^-B for all sufficiently large odd N. The actual relative QE at this fixed hole is (3). Choose thresholds N_j increasing fast enough that for all odd N>=N_j the following hold for the chosen j-th fixed hole:

- a_{N,r_j} within fixed small relative error of a_j, and a_j N→large at the threshold;
- deep contraction with B=j, ell_{N,j}<=log^{1+1/j} N (if using maintained fixed-hole log-times, just enlarge threshold; more generally choose slowly diverging exponent envelope);
- for a prescribed fixed R_j≥j/a_j², the old local effective aperture compression error at R_j<=1/j (ordinary HS-squared), R_j T_N/N<=1/j, and R_j/N<=1/j;
- any prescribed slowly growing finite additional scalar feedback parameter span L_j, all needed smallness rates (e.g. L_j eta_N, L_j T_N/(a_j² N)) <=1/j; where eta_N is the actual relative QE error at this fixed hole.

These are finitely many conditions for each j, all follow by the fixed-hole results as N grows (if a hole construction only guarantees ell=log^{1+o1}, choose thresholds per j to enforce the displayed bound). Set j(N)=max{j:N_j<=N}, r_N=r_j(N). Then j(N)→∞, a_N→0, a_N N→∞, a_N R_j(N)→∞, R_j(N)/N→0, and the actual effective aperture micro compression o(1) of d3c follows. Deep open-time memory ell_N=log^{1+o1}, with error O(N^-D) for every fixed D, also follows. The actual U_N is untouched throughout; aperture choice is only a way of reading its spectrum and scattering feedback at K=I. No average over fixed perturbation, over N, or over tau is introduced. In particular this fills the transformed aperture condition for the spectral Cayley renormalization by a safe slow deterministic thinning even if one prefers not to invoke a uniform moving-hole relative QE estimate. The quantitative r_N may be extremely slow; nothing gives a polynomial dimension reduction.

## 4. Consequence and native remaining task

Under the existing actual fixed-hole FUP and basic exact Egorov/ergodicity, combine §§1–3 with d8b and d3c: the literal fixed closed common-origin weak point process is equivalent to the local boundary scattering eigenphase process of the actual short-memory open system, at scale a_N N with a_N→0. With the independently proved narrow scalar feedback averaging and its exact Cayley extension, one can also legitimately average an independent shrinking external scalar phase spanning a slowly diverging number of effective spacings, after removing deterministic common shift. This is a genuine renormalized boundary spectral formulation using only actual physical apertures, not a random substitute for U. It does not evaluate that scattering eigenphase law: short memory, positivity and broad aperture flatness alone are compatible with nonuniversal spectra, so genuine channel-phase mixing or a new boundary stationarity identity is still required. Unbounded canonical pair J₂ requires its own spectral UI/signed estimate and does not follow merely from weak point-process equivalence.
