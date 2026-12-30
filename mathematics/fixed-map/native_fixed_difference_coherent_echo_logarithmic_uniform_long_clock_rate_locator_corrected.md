# Quantitative companion: actual coherent cross-echo O(1/min(T,log N)) over every shifted clock band

Use unchanged source `native_fixed_difference_prequantum_coherent_cross_echo_long_clock_decay.md` SHA fcd09f39ff2a940509e89522c44faee4212ac285e9f2ddf8e7cea599b7824644: fixed positive even K, coprime odd N, M=N−K, original physical Q_N=U_N tensor conjugate U_M, actual trace-one critical Gaussian relative state or its exact spectral-uniform-marginal microscopic Weyl twirl. Its probability difference-angle measure mu_N has Fourier coefficients C_N(m). The source proves a unitary limiting charged prequantum section dynamics P, no L² eigen-sections, and finite-to-limit fixed-clock comparison O_K(N^−1/2 B^|m|). Here use the classical fixed-mode anisotropic spectral theorem to obtain, with constants for each fixed K, uniformly for all positive integers T and all integers A, as N→∞,

(1/T) sum_(m=A+1)^(A+T) |C_N(m)|² ≤ C_K / min(T,log N).       (Q1)

The same positive spectral measure has uniformly O(1/log N) mass on every arc of microscopic size O(1/N), or even size c/log N for a fixed sufficiently small corridor constant c>0. The estimate is for the normalized critical and uniformized coherent states, not full cross traces or any same-level pair limit.

## 1. Exact external input and absence of peripheral resonances, not assumed from unitarity

Use F. Faure and M. Tsujii, *Prequantum transfer operator for symplectic Anosov diffeomorphism*, **arXiv:1206.0282v2**, https://arxiv.org/pdf/1206.0282v2, Theorem 1.15 (printed p.15, zero-based PDF index 14), Definitions 1.9 and 1.11, Remark 1.13 (printed p.14, zero-based PDF index 13), and Definition 7.12 (printed p.116, zero-based PDF index 115). Theorem 1.15 holds at EACH fixed integer prequantum Fourier mode: there is an anisotropic Sobolev Hilbert completion of smooth sections, continuously embedded in distributions, on which the prequantum transfer extends boundedly with essential spectral radius at most lambda^(-r) exp(max V), for arbitrarily large r. Definition 7.12 explicitly gives the completion of the smooth mode by local anisotropic Sobolev norms. Its continuous smooth inclusion and distribution embedding follow from those finite localizations and polynomial weights (Definition 5.9, printed p.87, zero-based PDF index 86); for fixed mode no uniformity in the mode is needed. Thus smooth vectors are dense and smooth test sections separate distributions in this space.

Check applicability directly. The already constructed degree-K principal circle bundle connection has curvature −2π i K dq∧dp. Take the symplectic form omega=K dq∧dp on the two-torus, an integral class preserved by the smooth Anosov base h^−1. The first homology is torsion-free and h^−1 induces the hyperbolic linear matrix L^−1 on H_1, so it has no eigenvalue 1. The smooth connection-preserving bundle lift was explicitly proved in §§2–3 of the source; our P is its weighted pullback, equivalently Definition 1.9 with base h^−1 and V=0, on the one-dimensional charge representation (mode +1 or −1 according to the principal-frame convention; Theorem 1.15 permits either). One may take this actual degree-K prequantum bundle itself, not a Kth root or a varying quantum mode. All hypotheses of the fixed-mode theorem thus hold. Constants, metric and anisotropic space may depend on fixed K. In particular choose one such space H with essential spectral radius <1/2.

We must not assume a unitary L² dynamics has the same spectrum on a distribution space. Here is the needed implication rigorously. On smooth f,g the scalar anisotropic resolvent
R_H(z;g,f)=<g,(z−P_H)^−1 f>
is meromorphic outside the essential spectrum disk, with poles of finite order at discrete eigenvalues; the pairing is by the distribution embedding. On sufficiently large |z| it equals the scalar L² resolvent R_2 by equality of the convergent Neumann series on smooth vectors (all integer powers act by the same smooth pullback). The latter is analytic for |z|>1 by L² unitarity. Uniqueness of analytic continuation on the connected exterior disk with discrete points removed shows that no scalar pairing can have a pole at |z|>1. A discrete eigenvalue there would have a nonzero finite-rank Riesz projector; some smooth f detects it by density and some smooth g detects its nonzero distribution value. Its Laurent coefficient would then be nonzero, contradiction.

At any lambda with |lambda|=1 the source proves absence of L² eigen-sections. Therefore by the spectral theorem,
lim_(s↓1) (s−1)lambda R_2(s lambda;g,f)=0
for all smooth pairs: the scalar kernel (s−1)lambda/(s lambda−zeta) has modulus ≤1 for |zeta|=1 and tends to zero except at zeta=lambda, which has zero mass in every scalar spectral measure (by Cauchy--Schwarz or polarization). Since R_H agrees with R_2 radially outside the unit circle, a nonzero Laurent pole at lambda would contradict this zero limit: a simple pole has a nonzero limit, and a pole of higher order diverges. Again a discrete eigenvalue gives a nonzero Riesz projector detected by a smooth pair. Thus H has NO eigenvalues of modulus ≥1. Essential spectral radius <1/2 and the discreteness outside that disk imply actual spectral radius r_H<1 (outside any fixed larger radius there can be only finitely many eigenvalues). The spectral-radius formula for the bounded operator gives ||P_H^m||≤C r^m for some r_H<r<1, m≥0.

Consequently <v,P^m v> decays exponentially for smooth v, and uniformly on any compact smooth family: the inclusion into H is continuous and the smooth test pairings are bounded in terms of finitely many smooth seminorms for this fixed anisotropic space. In particular the finite critical Gaussian vectors and the compact translated families T_(s,t)^∞ fhat_r from §4 satisfy one common exponential bound. Positive or negative clocks have conjugate correlations. The limiting mixtures in (11) and its uniformized version thus obey |c(m)|≤C_K r_K^|m|, with 0<r_K<1. This proof uses neither a unitary spectral gap on L² nor the large-mode band estimates in the external paper.

## 2. Bounded short-clock absolute correlation sum for the actual physical states

For the un-twirled critical mark, the source §4 together with (10) gives
|chi_N^(-m) C_N(m)−c(m)| ≤ C_K N^−1/2 B_K^|m|
for the logarithmic corridor (in fact the indicated upper bound holds at every integer m, becoming useless far out). For the uniformized state the sampled vector comparisons are uniform in the compact parameter family. The finite w/N mixing measure can be coupled to the continuous limiting mixture with parameter displacement O_K(1/N): couple each grid coordinate of a/N,a'/N,b/N,b'/N to a uniform [0,1] variable by its partition interval, and use M/N=1−K/N. Its Riemann error for the scalar correlation is uniformly O_K(1/N) at ALL m, because P^m is unitary and the smooth translated unit vectors form a uniformly Lipschitz family in the Hilbert norm; parameter differences only enter those two test vectors, not the dynamics. The rest of the finite-to-section error satisfies the same C_K N^−1/2 B_K^|m| bound by (10), (4) and the beta_N convergence. Thus for either physical state we have this comparison on |m|≤h_N=floor(c_K log N), with c_K sufficiently small that B_K^h_N≤N^1/4. The scalar is the exact physical relative gauge and only affects the argument, not |C_N|. Summing exponential limiting correlations plus the O(h_N N^−1/4) error yields
sum_(|m|≤h_N) |C_N(m)| ≤ C_K.                                (Q2)

## 3. Positive Fejer argument across arbitrary longer clocks

For integer h≥1 define the nonnegative normalized Fejer kernel
F_h(theta)= h^−1 |sum_(j=0)^(h−1) exp(i j theta)|².
It is at least c h for |theta|≤1/h by the sine formula, and at most min(h,C/(h theta²)) for circular distance |theta|≤π. Its Fourier coefficients are 1−|m|/h on |m|<h and zero otherwise.

For 1≤h≤h_N, (Q2) gives ∫ F_h(theta−phi) dmu_N(theta)≤C_K at every phi. Therefore every circular arc of radius 1/h has mu_N mass ≤C_K/h. In particular for every integer T≥1,
sup_phi mu_N(arc radius 1/T about phi) ≤ C_K/min(T,h_N)        (Q3)
(by h=min(T,h_N)). No long-time finite approximation is needed.

Let nu_N=mu_N*reflected(mu_N), a positive probability on angles; its integer Fourier coefficients are |C_N(m)|²≥0. For every integer A and T≥1, the Fejer weights of j=1,...,T at width 2T are ≥1/2. All shifted-clock squared coefficients are nonnegative, so
sum_(j=1)^T |C_N(A+j)|²
 ≤2 sum_(|j|<2T) (1−|j|/(2T)) |C_N(A+j)|²
 =2∫ exp(i A theta) F_(2T)(theta) dnu_N(theta)
 ≤2∫ F_(2T)(theta) dnu_N(theta).
The expression is real nonnegative by the sum, and the final bound is its modulus with a nonnegative kernel. For any angle arc its nu_N mass is bounded by the supremum of mu_N over arcs of that length, by the definition of convolution. Partition the circle into successive intervals of size 1/T on either side of zero. On the j-th such interval the above Fejer upper bound is at most C T/(1+j²), with the finitely many central intervals bounded by 2T. Use (Q3) on each interval and sum the convergent quadratic tail to conclude
∫ F_(2T) dnu_N ≤ C_K T/min(T,h_N).
Dividing proves (Q1), since h_N is comparable to log N. This is a true arbitrary-start, arbitrary-length long-clock estimate for the actual marked echo. On a linear band Cauchy--Schwarz gives O((log N)^−1/2) for absolute averaged echo and hence for bounded signed weights. This rate and all estimates remain restricted to the fixed-degree microscopic Gaussian family, including its compact-parameter exact uniformization; they do not supply a same-level trace estimate or any pointwise long-time asymptotic.
