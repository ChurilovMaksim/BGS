# Complete finite multi-ratio heat contraction by a one-shore Cauchy frame; uniform gauged Hardy control

**Scope.** This is an all-degree identity at every unitary starting spectrum, for fixed finitely many positive ratio probes, and a uniform bound on the resulting finite paired analytic terms in a nonempty open set of probe parameters. It extends the exact one-ratio mean-trace mechanism of `fixed-microscopic-heat-pair` to arbitrary fixed probe number p. No law of the actual fixed map is evaluated. In particular no equality with Haar or native Sine₂ is claimed. The heat is the actual auxiliary normalized circular unitary heat, E B_t=e^{-t/2}I, not a substituted model. All bounds below hold at t=b/N, b in a fixed bounded nonnegative interval; some stronger co-centered bounds hold for every t≥0.

## 1. Rational probes and a universal one-shore frame

Let N=2L+1≥2p, sea S={0,...,N−1}. Denote the actual determinant by D(w)=det(I−wU). Fix p distinct denominator poles A_j=e^{−H_j/N+i s_j/N}, numerator parameters C_j=e^{−h_j/N+i s_j/N}, 0<h_j<H_j; all A_j distinct, all C_j distinct, no C_j equal to any A_i. Here the s_j are unfolded shifts in radians-scaled units (a physical unfolded shift s_j/(2π)). Put a_j=(H_j−h_j)/2>0,
    ψ(w)=prod_j (1−C_j w)/(1−A_j w),
    φ(w)=ψ(w)overline(ψ(1/overline w)).
On |w|=1 the latter is positive. Its two-sided Laurent coefficients satisfy \hatφ(−n)=conj(\hatφ(n)); for n≥1, \hatφ(n)=sum_i v_i A_i^n by partial fractions, since its only exterior poles are 1/A_i. The literal normalized common-origin product of positive ratios is
    Z(U)=e^{-2sum a_j}∫_{|z|=1} prod_{ℓ=1}^N φ(z λ_ℓ) dz.
Set Θ=(\hatφ(ℓ−j))_{ℓ,j∈S}; it is positive definite, and J is reversal of the sea labels, J overline(Θ) J=Θ. (Bar denotes entrywise conjugation.)

Use the exact arbitrary-start circular Dyson interpolation kernel from the main Poisson-pair source, shifting its centered modes by L. Let C^{int}_{ℓ,q} be the sea Laurent interpolation of z^q on the actual roots (initially distinct). Define the N×p analytic upper-tail matrix
    U^+_{ℓ,i}(z)=sum_{q≥N} C^{int}_{ℓ,q}
        exp[−t((q−L)^2−(ℓ−L)^2)/(2N)] A_i^q z^{q−ℓ},
    V_{i,j}=v_i A_i^{-j}.
The series have strictly positive z degrees; they converge absolutely for |z|≤1 and in a neighborhood, even at t=0. Indeed at fixed N and distinct roots the interpolation coefficients are uniformly bounded in q; for repeated roots use the actual polynomial hook formula of the Poisson-pair source, which has at most polynomial growth in q at fixed N. Center shifts do not change these interpolation coefficients after multiplication by z^L.

The finite conditional multiplicative expectation of φ(z·) under heat equals
    det[Θ+U^+(z)V+J overline(U^+(z)V) J]                       (1)
on the unit circle. This follows by the finite-rank determinantal generating formula applied to the kernel and conjugating the resulting sea matrix by the diagonal z^ℓ: the exponent multiplier is z^{q−ℓ} after this conjugation, the q∈S terms are exactly Θ, the q≥N terms factor as above, and the q<0 terms are their conjugate-reflection because reflection sends ℓ→N−1−ℓ, q→N−1−q and preserves the centered heat exponent. The formula at t=0 and repeated spectra follows by fixed-N continuity from the polynomial expressions and Feller continuity. Consequently (1) reduces to
    det Θ · det [ I+X   overline(Y)
                  Y     I+overline(X) ],
    X=V Θ^{-1}U^+,   Y=overline(V)J Θ^{-1}U^+.                 (2)
This matrix determinant lemma is exact; no independence of charge sectors or poles is used.

For any complex nonzero numerator parameter c different from all A_i, define rows
    R(c)_j=c^{-j},
    B(c)_i=A_i^N c^{1−N}/(A_i−c).
For any p distinct chosen numerators c_1,...,c_p, write R_I and B_I for the p×N and p×p matrices of these rows, in the chosen order. The Cauchy determinant implies B_I invertible. Then the exact one-shore heat expectation is
    F_I(z):=P_t [prod_{c∈I} D(cz)/prod_i D(A_i z)](U)
        = det[B_I+R_I U^+(z)]/det B_I.                        (3)
Here U^+ is unchanged, since it depends only on the common denominator poles (not the residues or numerators). To verify (3), set ψ_I(w)=prod_{c∈I}(1−cw)/prod_i(1−A_iw), with triangular sea Toeplitz Θ_I (diagonal 1). Its positive Fourier tail is sum_i v^I_i A_i^n, and the same generating determinant gives det(I+V_I Θ_I^{-1}U^+), V^I_{i,j}=v^I_i A_i^{-j}. The finite geometric sum and ψ_I(1/c)=0 give
    (R(c)Θ_I)_j=c^{-j} sum_{n=0}^{N−1−j} c^{-n}\hatψ_I(n)
        =−c^{-j} sum_i v^I_i (A_i/c)^{N−j}/(1−A_i/c)
        =(B(c)V_I)_j.
The middle equality is a rational finite geometric identity, not convergence of the series at 1/c: after multiplying by denominators it follows by the finite geometric formula and the zero of ψ_I. Thus R_I=B_I V_I Θ_I^{-1}, proving (3). Formula (3) also holds when some chosen |c|>1; only denominator poles restrict analyticity on the disk.

## 2. Exact paired subset expansion of the ENTIRE positive multi-ratio

Take the 2p distinct candidates c in the list `(C_1,...,C_p,1/overline(C_1),...,1/overline(C_p))`, and let K be the involution swapping the two halves of this list. All are zeros of φ(1/c) and differ from the denominator poles A_i and 1/overline(A_i) (assume these finite generic conditions; no collision limits needed below). Put
    B^−(c)_i=−c overline(A_i)^N/(1−c overline(A_i)),
    T_c=[B(c), B^−(c)].
Stack T into a 2p×2p matrix, and stack R(c) into R. Exactly,
    RΘ=T [ V ; overline(V)J ].                              (4)
Proof: (R(c)Θ)_j equals c^{-j} times the finite Laurent sum from n=−j to N−1−j. At φ(1/c)=0 it is the negative of the two rational geometric tails. The positive tail gives B(c)V as above, and the negative tail contributes
    −c^{-j} sum_i overline(v_i)(c overline(A_i))^{j+1}/
                                      (1−c overline(A_i))
    =(B^−(c) overline(V)J)_j.
The finite rational sum argument applies even outside the convergence annulus. R has full row rank, by the first 2p powers of the distinct reciprocals; Θ invertible and (4) imply T invertible.

Let M=[I+X;Y] be the first p columns of the block determinant (2). Let J_2 swap its upper/lower p-row blocks (not the sea reversal). The right p columns are J_2 overline(M). By (4) we have T M=(B(c)+R(c)U^+)_{c in list}=:M'. The candidate reciprocal symmetry gives exactly
    T_{K(c)}=overline(c)^{N−1} overline(T_c) J_2,
therefore T J_2 overline(M) has row c equal to c^{1−N} overline(M'_{K(c)}). Multiplying block determinant (2) by T, Laplace expansion over its first p columns and (3) now give
    P_t Z(U)=sum_{I⊂[2p], |I|=p} γ_{N,I}
          ∫ F_I(z) overline(F_{K(I^c)}(z)) dz.               (5)
All subset orders are inherited from the candidate list. Precisely,
    γ_{N,I}= e^{-2sum a_j} detΘ/detT · ε_I
                 · prod_{c∈I^c} c^{1−N}
                 · det B_I · overline(det B_{K(I^c)}),
where ε_I is the elementary Laplace sign (−1)^{sum of 1-based indices in I+p(p+1)/2}, multiplied by the sign of sorting the K-image of the increasing complement row list. Thus the formula includes all terms, even unequal numbers of original positive/negative charges. It is finite in p (binomial(2p,p) terms), with only paired actual heat means of holomorphic determinant ratios. No replacement by independent sources is implicit: both means are at the same U, common origin in the final integral. For p=1 the two terms reproduce the exact two positive mean-trace energies in the preceding packet (including their constant terms). The identity at repeated spectra extends by continuity as after (1).

**Uniform coefficients.** For fixed generic bounded microscopic probe parameters with distinct exponents on the pole lists, uniformly for large N:
    |γ_{N,I}|≤C_probes.                                     (6)
Here is an explicit bound mechanism. The residues v_i=O(N^{-1}) for distinct fixed microscopic denominator poles: at the exterior pole 1/A_i, the ψ numerator/denominator small factors give O(N^{-1}) (p factors versus p−1), and the opposite-shore rational factor is uniformly bounded there by ratios of fixed nonzero limiting sums of positive heights. Thus ||[V;overline(V)J]||≤C N^{-1/2}. The positive Toeplitz Gram Θ has uniformly bounded inverse because φ on the circle has a positive uniform lower bound: for each aligned C_j,A_j the ratio of moduli is bounded below by (1−|C_j|)/(1−|A_j|), with fixed nonzero limit. Its determinant is bounded by Hadamard since \hatφ(0)=1+O(1/N) (e.g. the normalized product φ differs from 1 by O(N^{-1}) in circle L¹ via the integral of each positive Cauchy profile). Also N^{-1}RR* tends to the strictly positive Gram of finitely many distinct exponential functions on [0,1] (Riemann sums), so smallest singular value of R is ≥c√N. Equation (4) yields σ_min(T)≥cN and every entry of T is O(N). Each det B_I is O(N^p), hence (6). All constants can depend on p and the fixed probes. No uniformity as probes coalesce is asserted.

## 3. Uniform full-p absolute exponential charge tail for co-centered overlapping probes

Assume all s_j are the same and max_j h_j<min_i H_i. Fix sufficiently small δ>0, less than both half the smallest h_j and one third of the common radial gap. For every subset I the one-shore mean function F_I is bounded holomorphic on |z|≤exp(δ/N), uniformly in N,U,t≥0:
    sup |F_I(z)|≤C_probes.                                   (7)
Indeed before heat, on the enlarged circle the candidate numerator c with positive signed height becomes an interior radius of height h_j−δ. A reciprocal candidate reflects by self-inversivity to an interior determinant of height h_j+δ, with modulus scalar exp(h_j+δ). All denominator heights are H_i−δ. The strict gap allows the resulting p interior numerators to be paired arbitrarily with the p denominators, all at the same center, with smaller numerator height than denominator height. For any one such pair, |D(e^{-h/N}z)/D(e^{-H/N}z)|≤exp((H−h)/2) on the unit circle, by the elementary identity |1−r e^{iθ}|²/r=r+r^{-1}−2cosθ decreasing in r∈(0,1). The extra reciprocal scalars are fixed bounded constants. Maximum modulus gives the disk bound, and the heat expectation preserves it. Parseval on the enlarged circle gives an unconditional bound for the analytic Fourier pairs in (5):
    sum_{d>RN} |[z^d]F_I| |[z^d]F_{K(I^c)}|
       ≤ C_probes exp(−2δR),                               (8)
at all U,N,t≥0, by Cauchy–Schwarz. This is a true absolute high-total-charge deletion for the complete multi-ratio at these probes, not a claim about individual original character terms. It requires no variance cap or time averaging.

In particular for p=1 write H=c+a, h=c−a, and F_+,F_- normalized as exp(−a)D(Cz)/D(Az) and exp(−c)D(z/overline C)/D(Az) at a zero shift. Both have modulus ≤1 on |z|≤exp(δ/N) for δ<min(a,c−a). Their positive degree coefficients, by exact hook formula, are respectively
    −2sinh(a/N) exp(−c d/N) S_d(t+2a/d),
    −2sinh(c/N) exp(−a d/N) S_d(t+2c/d).
Thus both positive energies in the prior one-ratio contraction have unconditional uniform fixed-time exponential high-clock tails after its k_N normalization, strengthening the earlier moving-height time-average tails.

## 4. Small distinct shifts: uniform common Herglotz gauge via heat concentration

Keep the overlapping height hypothesis, but allow all s_j in a sufficiently small fixed neighborhood of a common center s_0. Let h_* be a fixed reference positive height in the compact radial ranges, with h_*−δ>0. Define at each starting spectrum and origin z
    C_*(U,z)= (1/N) sum_{λ∈spec U}
                 (1+e^{-h_*/N+i s_0/N}zλ)/(1−e^{-h_*/N+i s_0/N}zλ),
    X_*=Re C_*, Y_*=Im C_*.
On |z|≤exp(δ/N) these are Herglotz functions with positive real part; X_* has circle mean one. For each I let σ_I=(sum of its p selected centers minus sum of all p denominator centers)/2, counting a reciprocal candidate with its unchanged center s_j. Then σ_{K(I^c)}=−σ_I. There are constants c_0>0, C_0 uniformly for these fixed probes such that on the enlarged circle the unheated ratio obeys
    |prod_{c∈I}D(cz)/prod_jD(A_jz)|
        ≤ C_0 exp[−c_0 X_* + σ_I Y_*].                      (9)

Proof of (9): reflect any numerator beyond radius one by self-inversivity at the enlarged circle, obtaining positive interior heights h_j±δ and fixed scalar. All denominator heights H_i−δ are strictly larger than all resulting numerator heights. Pair arbitrarily. For any height v and center s in these compact ranges, put C_{v,s} for the corresponding Herglotz function. For its elementary single-root summands direct differentiation in v or s gives modulus of derivative ≤[N sinh(v/N)]^{-1} Re(summand)≤v^{-1} Re(summand). Hence the real parts at the various centers/heights are uniformly comparable to X_* (integrate the differential inequality for log real part), and |C_{v,s}−C_*|≤C X_*. After reflecting on the enlarged circle, use the unit-circle argument with the already adjusted interior heights. The derivatives of log |D(e^{-v/N+i s/N}z)| there in height and center are respectively (Re C_{v,s}−1)/2 and Im C_{v,s}/2; the reference C_* on the enlarged circle has effective height h_*−δ. The radial path from denominator height to numerator height thus contributes fixed scalar minus c X_*, by the strictly positive radial gap. The center path contributes σ_I Y_* plus at most C times the center diameter times X_*. Choose center diameter small enough to absorb that error in the radial damping. Summing the paths proves (9). All comparisons are uniform in spectra, including multiplicity.

We need a uniform estimate for the actual heat expectation of the right side, not a pointwise kernel approximation. Let V=B_{b/N}U, b∈[0,b_1] fixed. Endow U(N) with geodesic distance N times the Hilbert–Schmidt bi-invariant Riemannian distance (HS tangent norm without normalization). Its heat laws from every deterministic U satisfy dimension-free Lipschitz concentration with constants depending only on b_1:
    P(f−Ef≥r)≤exp(−r²/(2b_1))
for real 1-Lipschitz f in that scaled distance (and the analogous lower tail). For completeness the normalized heat generator at group time t is Δ_HS/(2N). Convolution by the heat preserves gradient length in the inequality |∇P_t f|≤P_t|∇f| by averaging translations (bi-invariant metric). The diffusion chain rule applied to P_s(P_{t−s}g log P_{t−s}g), Cauchy–Schwarz with this gradient inequality, gives
    P_t(g log g)−P_t g log P_t g ≤(t/(2N)) P_t(|∇g|²/g).
Herbst's argument with g=exp(λf) and ||∇_HS f||≤N yields the displayed concentration because tN=b≤b_1. Smooth approximation of Lipschitz functions on the compact group extends it to metric distances. For a set of probability at least 1/4, the distance has expectation bounded by a constant (use its lower-tail concentration and its zero event), and its upper tail beyond C+r is ≤exp(−r²/(2b_1)). At b=0 deterministic laws satisfy all resulting estimates directly.

At a fixed z on the enlarged circle, X_*,Y_* as functions on U(N) satisfy
    |∇_scaled X_*|², |∇_scaled Y_*|²≤C X_*.                 (10)
Indeed angular derivative of one summand after dividing by N has magnitude 2r/(N|1−r e^{iθ}|²)≤C P_r(θ) for r=e^{−(h_*−δ)/N}, where P_r is the ordinary radius-r positive Poisson kernel. The HS gradient squared of class functions is the sum of squared angular derivatives, and sum P_r²≤(max P_r)sum P_r≤C N² X_*. Scaling the metric divides this by N², proving (10) on regular spectra and then by smooth continuity everywhere.

Here is the quantitative scalar consequence needed for (9). Denote Z=√X_*, so (10) gives globally bounded Lipschitz norm, and let z_0≥0,y_0 be medians of Z,Y_*. Concentration gives P(|Z−z_0|>C+r)≤C e^{−c r²}. Choose the two sets {Y_*≤y_0,Z≤z_0+C} and {Y_*≥y_0,Z≤z_0+C}, each of probability ≥1/4 by taking a sufficiently large C. Integrating the Y_* gradient on any geodesic of length d from such a set yields a bound C[(z_0+1)d+d²] for the corresponding one-sided difference, since Z along that geodesic is ≤z_0+C+Lip(Z)d. Distance concentration then gives
    P(|Y_*−y_0|>C[(z_0+1)(r+1)+(r+1)^2])≤C exp(−c r²).
Integrating this tail gives |EY_*−y_0|≤C(z_0+1), and, for q>0 small enough, 
    E exp(q|Y_*−EY_*|) ≤ C exp[C q(z_0+1)+C q²(z_0+1)²].
For example bound the tail by a scalar nonnegative random variable with subGaussian tail in r, complete the square in the exponent qC[(z_0+1)(r+1)+(r+1)²]−c r², and decrease q to keep the quadratic coefficient negative. Also E exp(−2c_0 X_*)≤C exp(−c' z_0²), by splitting into Z≥z_0/2 and its complement and applying the concentration of Z. Cauchy–Schwarz and these estimates show that for sufficiently small |σ| (depending on c_0, the radial ranges and b_1, not N,U,z),
    E exp[σ(Y_*−EY_*)−c_0 X_*]≤C.                           (11)
Indeed the negative quadratic in z_0 dominates Cσ² z_0² for small σ, and the linear term in z_0 is absorbed by the remaining negative quadratic. This argument uses the actual common heat law and no hypothesis on local counts.

Choose center diameter additionally small so all |σ_I| satisfy (11). The analytically gauged mean functions
    G_I(z)=exp[i σ_I P_t C_*(U,z)] F_I(z)
are then uniformly bounded by C on |z|≤exp(δ/N): on its boundary use (9), (11), and |exp(iσ P_t C_*)|=exp(−σ E Y_*); on the interior use maximum modulus. Thus every paired integrand in (5) equals
    F_I overline(F_{K(I^c)})
       = exp[−2i σ_I Re(P_t C_*)] G_I overline(G_{K(I^c)}).   (12)
The far Hilbert gauge cancels to a pure phase. This gives a finite bounded-term representation of the entire shifted positive ratio, without assuming the individual original Hardy norms are bounded.

## 5. Uniform finite-band truncation of the gauge-adjusted full-p hierarchy

The gauged analytic functions in (12) have uniform exponential H² tails beyond degree RN by Parseval on the enlarged circle. The remaining pure-phase factor W=exp(−2iσ Re P_t C_*) on the unit circle has Fourier energy tail O(1/R) in |d|>RN, uniformly. In unfolded origin x, the real Herglotz mean has mean one and its derivative is bounded pointwise by C times itself (same elementary kernel derivative bound with factor 2π). Thus the circle-averaged absolute difference under a shift u in unfolded units is ≤C |u|. The elementary bounded exponential difference yields E_x|W(x+u)−W(x)|²≤C|u|. Average over |u|≤1/R, apply Parseval, and use that 1−sin(2π d/(RN))/(2π d/(RN)) is bounded below for |d|>RN. This proves the claimed tail. Replace W by a smooth Fourier cutoff equal to one for |d|≤RN and supported in |d|≤2RN, with uniformly bounded circle convolution L¹ norm; its L² error is O(R^{-1/2}) and sup norm bounded. The cutoff existence follows by periodizing the inverse transform of a fixed compact smooth multiplier, whose L¹ norm is finite. Replace the analytic G functions by their degree ≤RN truncations with L² error O(e^{-δR}). In each integral (12) the total error is bounded by C(R^{-1/2}+e^{-δR}): first replace W against the two uniformly bounded G, then truncate G by Cauchy–Schwarz in L² and the bounded cutoff-W. Equation (6) preserves this finite-p bound on the full ratio.

Thus (5) and (12) provide an exact common-origin paired-mean representation and a uniform controlled finite-band reduction of the full multi-probe hierarchy at an open set of overlapping, sufficiently close shifted probes. The reduced bands are those of the **gauged functions**, not the original hook/character charges; the latter may have large individual amplitudes. Equations (7)-(8) give a stronger direct absolute high-charge deletion only for co-centered probes. These estimates do not evaluate the actual native compact-band gauged Fourier coefficients, nor assert that restricting the probe data to this open set already supplies the full weak criterion. No claim is made about arbitrary widely separated shifts or nonoverlapping radial intervals. The signed central cancellation for the fixed map remains open.

## 6. Actual logarithmic native prefix deletion in the COMPLETE paired heat means

Now use the actual fixed map, specifically its established TRACE-113 short-clock bound |p_m(U_N)|≤C a_*^m for m in a sufficiently small c log N range, with a_*>1 fixed. Choose K_0=floor(c log N), decreasing c>0 depending on the fixed probes. Then uniformly for normalized heat 0≤t≤b_1/N, actual short traces of V=B_tU_N stay close to those of U_N, with probability 1−O(K_0³/√N), along the entire path:
    |p_m(V)−p_m(U_N)|≤N^{-1/4}+C m a_*^m/N, 1≤m≤K_0.        (13)
Proof: the exact class generator is L_N p_m=−(m/(2N))(N p_m+sum_{r=1}^{m−1}p_r p_{m−r}); see `native_high_clock_exact_two_particle_hole_heat_and_cross_covariance.md` and its finite split/join calculation, valid all m. The complex martingale bracket rate is m² (differentiate p_m in an HS orthonormal Hermitian basis: the squared complex gradient sum is m²||V^m||²_HS=m²N, and normalized generator covariance is 1/N). Doob's L² inequality and union bound give probability O(K_0³/√N) that any of these martingales exceeds N^{-1/4} up to b_1/N. On the good event, bootstrap |p_m(V)|≤2C a_*^m simultaneously: before any first exit the drift absolute value is ≤C m a_*^m(1+C m/N), whose accumulated size is O(m a_*^m/N). For K_0=O(log N) this and the martingale threshold preclude an exit. The same integration gives (13). The determinant scalar also moves by at most N^{-1/4} on a good event with extra exceptional probability O(N^{-1/2}), since its phase is Brownian of variance t (trace of the normalized Hermitian driver). Thus
    sum_{m≤K_0}|p_m(V)−p_m(U_N)|/m=o(1)
on the good event if c log a_*<1, with all constants fixed before N.

For any selected numerator subset I, let r_I count reciprocal candidates in it, and call the other positive interior candidate list I^+. On the unit circle, by self-inversivity of D_V, its original one-shore function is exactly
    Q_I(V,z)=a_N(V)^{r_I} z^{r_I N}
       prod_{C_j reciprocal selected}(1/overline C_j)^N
       exp[sum_{m≥1} (p_m(V) z^m/m)
             (sum_i A_i^m−sum_{j∈I^+} C_j^m)
          −sum_{m≥1} (overline(p_m(V)) z^{−m}/m)
             sum_{j reciprocal selected} overline(C_j)^m],
where a_N(V)=[z^N]D_V, of modulus one. All interior logarithms converge since heights are positive; the reflection is a boundary identity and is not asserted inside the disk. Since all the fixed microscopic A_i,C_j satisfy A_i^m=1+O(m/N), C_j^m=1+O(m/N) for m≤K_0, the contribution of the low log terms m≤K_0 is
    r_I sum_{m≤K_0}(p_m(V)z^m−overline(p_m(V))z^{−m})/m
                  +O(N^{-1}sum_{m≤K_0}|p_m(V)|).
Its leading term is purely imaginary. On the good event (13), the whole low log differs by o(1) uniformly in origin z from the deterministic purely imaginary phase with V replaced by U_N. The real remainder is o(1) there. On EVERY path its real part is bounded in absolute value by C K_0, using |p_m(V)|≤N; no rare-event moment assumption is needed.

Define Q_I^{>K_0}(V,z) by deleting the terms m≤K_0 from the displayed interior logarithms and replacing a_N(V)^{r_I} by a_N(U_N)^{r_I}, keeping the other fixed scalars and z^{r_I N}. For the same small shifts as above, chosen if necessary to ensure (11) for doubled σ_I as well, we have uniformly in origin
    E |exp(iσ_I P_t C_*) Q_I(V,z)|²≤C.
This follows from (9),(11) with doubled damping and shift, and the same analytic gauge. On the good event, compare the gauged mean of Q_I to that of Q_I^{>K_0} multiplied by the deterministic low phase; their integrands differ by o(1) times the original gauged integrand. On the bad event the truncated integrand is at most e^{CK_0} times the original in modulus (determinant replacement is unimodular). Cauchy–Schwarz bounds the bad-event contribution by C e^{CK_0} (K_0³/√N)^{1/2}=o(1) on decreasing c in K_0=c log N. Consequently every gauged mean can be replaced, on the unit circle uniformly, by its mean with the actual K_0 low log terms removed, multiplied by that deterministic phase, at cost o(1).

Crucially the partner K(I^c) in (5) has exactly the same r_I: among the p omitted candidates precisely r_I are interior, which become reciprocal under K. The deterministic low phases therefore cancel from each entire paired product (12), not merely after summing all candidate subsets. Uniform gauge bounds and uniform finite coefficients (6) show the resulting error in the actual native full product expectation is o(1), uniformly over every bounded microscopic time interval. The short m≤K_0 contribution to the mean Herglotz gauge itself also vanishes after division by N: use (13) on the good event and |p_m|≤N on its complement, then sum m≤K_0. The constant term of that Herglotz function is retained. This is a true native prefix estimate; no long-clock coefficient or actual signed compensation in the remaining band is evaluated.

## 7. Separate open-probe completeness theorem

The independent companion `groth-next/local-probe-completeness/positive_ratio_open_probe_analytic_completeness.md` (source SHA beginning 6c5b6e2e) proves that a nonempty p-dependent open real parameter region of positive probes at each fixed p suffices to identify the full weak law by analytic continuation and the positive-ratio criterion. Thus the generic overlapping close-shift region treated here is a sufficient *future target*: equality there would identify the whole microscopic law. We do not duplicate that proof or claim such equality. The central-band evaluation remains open.

## 8. Upper cutoff in the actual trace-log band, without assuming trace-energy UI

The preceding prefix estimate and gauge bounds also permit a high cutoff of the actual heated trace logarithms, not merely of the Fourier degrees of the gauged mean functions. Fix a smooth cutoff χ equal to one on [0,1] and zero on [2,∞). For every fixed positive interior height h and shift s, the omitted log coefficient multiplier for m>0 is
    (1−χ(m/(RN))) exp[−hm/N+i s m/N]/m.
It is 1/N times the sample at m/N of the smooth function
    g_R(u)=1_{u>0}(1−χ(u/R)) exp(−hu+i s u)/u.
For R≥1, the L¹ norms of g_R and its second derivative are O(e^{-cR}), with c>0 depending on h and fixed probe data: differentiate on u≥R with uniformly bounded shifted transition derivatives, and use exponential decay and u^{-1}≤1. Its inverse Fourier transform is therefore bounded by C e^{-cR}(1+x²)^{-1} by two integrations by parts. Periodization to circle length N gives exactly the omitted Fourier multiplier, including the 1/N normalization. Multiply by each root's phase and sum over all N roots: averaging the absolute omitted log over one common uniform origin costs at most its line kernel L¹ norm O(e^{-cR}), for every deterministic spectrum. The same holds after arbitrary heat by expectation. For the omitted Herglotz multiplier use instead 2g_R(u)u, with the same bound. Conjugate log terms have identical control. There is no assumption on |p_m|² or factorial count moments.

There is a necessary care for complex exponentiation: direct truncation of the real logarithm need not preserve its damping. Here is a controlled bounded approximation. In §6 shrink the shift diameter once more so (11) also applies with four times σ_I and damping. This gives a uniform fourth moment of the original gauged ratio, at every origin. The low-deleted gauged integrand has uniformly bounded second moment as well: on the good event of (13) use the o(1) relative-amplitude bound; on its complement use the all-path bound e^{CK_0} and Cauchy–Schwarz with the fourth moment, decreasing c in K_0=floor(c log N) so e^{2CK_0}(K_0³/√N)^{1/2}=o(1).

In the low-deleted gauged expression, write its complex exponent (keeping deterministic unit-modulus prefactors separate) as L. Before taking the heat mean, use the cutoff map e^{L}→exp(min(Re L,M)+i Im L), whose Lipschitz constant is ≤C e^M on the complex plane. The mean L¹ error of clipping the original is O(e^{-M}) by its second moment just proved. Replace L in this clipped function by its smooth-truncated log L_R, retaining only degrees K_0<m≤2RN together with the constant gauge term and fixed prefactors. By the kernel estimate the common-root and heat average of this replacement error is O(e^M e^{-cR}). The upper-cutoff replacement includes the deterministic mean Herglotz logs; linearity and expected intensity justify the same bound there. Take M=cR/2. Finally project the truncated heat mean at each origin onto a fixed complex disk of radius larger than the uniform bound on the true low-deleted gauged mean. This disk projection is 1-Lipschitz and fixes the true mean, so it only improves its L¹ error while keeping a uniform sup bound for multiplication in (12). The pure-phase factor of (12) can itself be truncated by replacing the real mean Herglotz with its smooth log-band version, at common-origin L¹ cost O(e^{-cR}) (the phase is a bounded Lipschitz function of that real field). The low phase factors from §6 cancel exactly in each paired product.

These operations yield, on the actual native sequence, a bounded explicit full-p test built only from actual heated trace logs and their means in the remaining band K_0<m≤2RN, together with fixed scalar factors. Its error in the original positive multi-ratio expectation is
    o_{N→∞}(1) + O_probes(e^{-c'R}),  first N→∞ at fixed R,
uniformly for bounded microscopic heat times. Distinct from a formal high-degree truncation, the clipping/projection prevents uncontrolled large values from rare configurations. It applies also to the bounded time mixture. The compact trace band still requires the actual native evaluation; no signed CUE match is deduced from endpoint removal.
