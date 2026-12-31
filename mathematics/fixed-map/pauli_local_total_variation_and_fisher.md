# Quantitative local total variation and Fisher saturation of the Fermi sea

This continues `pauli_saturation_local_law.md`. It upgrades its comparison from Laplace functionals to local total variation for arbitrary mixed fermionic states, then gives a sharp kinetic variational criterion for general positive repulsive densities. No native BGS assumption is made. The independent general-relay worker derived and checked the TV upgrade; the reconciliation worker independently derived the optimal kinetic cost and ground-state transform.

## 1. Remove external particles in local total variation

Notation as in Theorem 1 of the companion, now H=L²(M,dx) with M a standard Borel space, P of finite rank, and B a measurable bounded window. Set T=M_{1_B}, a=Tr γ Q T Q, c₀=Tr γ P T P. Let ξ denote position measurement in ρ and ξ_in that in the reduced fermionic state on PH after tracing out QH (allowing all particle numbers ≤rank P). Then

    dTV(L(ξ|B),L(ξ_in|B)) ≤ 2√(a c₀)+a.             (TV1)

Proof: fix finite disjoint partition B=⊔A_l, T_l=M_{1_{A_l}}, T=ΣT_l. For 0≤t≤1 define D_t=P+tQ, local POVM E_t(l)=D_t T_l D_t for l≥1 and E_t(0)=I−D_t T D_t, where 0 is no detection. All effects are positive and sum I. For arbitrary labeled outcomes H:{0,…,m}^n→[0,1],

    F_H(t)=Σ_y H(y)Tr ρ ⊗_j E_t(y_j).

Differentiate this polynomial. Each term, fixing slot j and remaining outcomes z, is

    Σ_{l≥1}(H(z,l)−H(z,0))Tr ρ (Q T_lD_t+D_t T_lQ)_j R_{j,z},
    R_{j,z}=⊗_{i≠j}E_t(z_i)≥0.

The scalar difference is bounded by one. Apply HS CS for T_l^{1/2} Q R^{1/2}ρ^{1/2} and T_l^{1/2} D_t R^{1/2}ρ^{1/2} on slot j, followed by CS across j,l,z. Since Σ_z R=I, Σ_l T_l=T and the one-body trace formula holds,

    |F'_H(t)| ≤ 2√(a c_t),   c_t=Trγ D_t T D_t.

By HS triangle √c_t≤√c₀+t√a. Integration gives (TV1) for every finite partition and every event. Refining partitions generate the Borel σ-algebra of B with isolated 0; density of the finite algebra in measure under the sum of endpoint laws gives the same bound for all measurable events. Mapping labeled outcomes to an unordered configuration decreases TV. At t=0 every nonzero effect is compressed by P, Q never registers. Under ∧^n H=⊕_m (∧^m PH)⊗(∧^{n−m}QH), statistics are exactly those of the reduced particle-number-block-diagonal state on ⊕_m∧^m PH: verify first on products of generating variables for each finite partition, hence all its outcome probabilities. Its one-particle matrix is PγP. This proves (TV1).

## 2. Compare the internal state with the full band in TV

Suppose the finite-rank P has bounded kernel diagonal K(x,x)≤β on B, with L=|B|<∞. Define H_h=P−PγP≥0 and b_B=Tr H_h M_{1_B}. Let ξ_P be the filled-band projection DPP. Then

    dTV(L(ξ_in|B),L(ξ_P|B)) ≤ b_B(1+2βL)e^{2βL}.      (TV2)

Proof: let v_j=Pδ_{x_j} denote the evaluation vector in PH (choose measurable representatives of a basis and work a.e.), V=[v₁,…,v_k], G=V*V. If the columns are linearly dependent, both kth factorial densities vanish at the tuple. Otherwise orthonormalize them. The CAR identity gives

    a*(v₁)…a*(v_k)a(v_k)…a(v₁) = det G ∏_{i=1}^k n(u_i),

where {u_i} is an orthonormal basis of span V and n(u_i)=a*(u_i)a(u_i) are commuting projections. Thus the factorial density of any internal state is bounded above by det G, and the difference is bounded by a union bound of holes in the span:

    0 ≤ ρ_{k,P}−ρ_{k,in} ≤ det G Tr(H_h Π_spanV)
      = Tr(V*H_h V adj G)
      ≤ k β^{k−1} Σ_j ⟨v_j,H_h v_j⟩.

Indeed adj G is PSD and each diagonal cofactor is ≤β^{k−1} by Hadamard, so its operator norm is at most kβ^{k−1}. The factorial density identity follows by the exterior-coordinate measurement formula, or by applying the annihilation operators to pure antisymmetric wavefunctions and then linearity for mixed states. Integrating over B^k gives deficit ≤k² β^{k−1} L^{k−1} b_B. Janossy densities (symmetric ordered convention with 1/k! in the law) obey

    j_k = Σ_{q≥0} (−1)^q/q! ∫_{B^q} ρ_{k+q}.

This follows from finite inclusion-exclusion, since each internal state and full band has at most rank P positions; the sums are finite for each fixed rank. Using triangle and summing the integrated density deficits, with 1/2 in the TV formula, yields

    dTV ≤ 1/2 Σ_{k,q≥0,k+q≥1} [(k+q)^2 β^{k+q−1}L^{k+q−1}b_B]/(k!q!)
       = b_B(1+2βL)e^{2βL}.

This proves (TV2), including k=0 Janossy probability. If β=0 the local law of either state is empty; if L=0 all terms vanish. No eigenvector distribution, independence or Wick factorization assumption on the correlated internal state.

## 3. Common-origin circle and Sine₂ in local TV

On the length-N circle use d consecutive Fourier modes, β=d/N, and translate by one independent uniform common origin as before. Let r_out=TrγQ, r_hole=d−TrγP. Average (TV1),(TV2), use c₀≤βL and E a=Lr_out/N, E b_B=Lr_hole/N. By convexity of TV under mixing and Jensen,

    dTV(L(ξ_N|B),L(ξ_P|B))
    ≤ 2L√(β r_out/N)+L r_out/N
      + (Lr_hole/N)(1+2βL)e^{2βL}.              (TV3)

This is uniform in all measurable local events. If d/N,n/N→1 and r_out/N→0, every compact window thus converges in TV to the local CUE_N approximant. The CUE_N projection kernel converges locally uniformly after gauge to Sine₂ and its factorial densities are bounded by (2)^k for large N. Janossy expansion and dominated convergence over k yield convergence in TV of these approximants to Sine₂ on every bounded window (the same absolute exponential majorant as above). Hence **arbitrary many-body states of vanishing excitation density converge to Sine₂ in local total variation**, a strengthening of weak convergence. The statement does not give high moments for arbitrary external excitations.

## 4. Sharp spectral cost and a Fisher variational criterion

Let N=2M+1 be odd, n=d=N, and P span modes k=−M,…,M. The Laplacian ground energy on the antisymmetric N-particle space is

    E₀=(2π/N)^2 Σ_{k=−M}^{M} k² = π²(N−1/N)/3.

For any state ρ of finite kinetic energy E=Tr γ(−∂²), set r=TrγQ=Tr(P−PγP). The occupation numbers 0≤⟨k,γk⟩≤1 and trace N imply by rearranging independently the holes and added particles nearest to the occupied band that the minimum energy excess at integer r is obtained by removing the outermost interior modes and filling the nearest exterior modes. The jth excitation costs

    (4π²/N²)[(M+ceil(j/2))²−(M−floor((j−1)/2))²]
      = (4π²/N)(2ceil(j/2)−1),  1≤j≤N.

The equality includes the final interior zero mode. The optimal cost at integer r is therefore (2π²/N)(r²+(r mod 2)), and at fractional r it is the piecewise-linear interpolation (fractional occupations may be realized by mixtures of the corresponding determinants). The cost is always ≥2π²r²/N. Thus

    r/N ≤ √[(E−E₀)/(2π²N)].                        (K)

In particular (TV3) gives local TV convergence to Sine₂ whenever E−E₀=o(N), with explicit bound to CUE_N of order O_L((excess/N)^{1/4}+(excess/N)^{1/2}). No a priori stationarity of the state is required, beyond choosing the same random origin.

Consider now any symmetric probability density P_N on the N-fold circle, √P_N∈H¹ and with zero Sobolev traces on the coincidence diagonals. Multiplication by σ=∏_{i<j}sign sin(π(x_i−x_j)/N) yields an antisymmetric periodic H¹ wavefunction: σ is periodic in each coordinate for odd N; on each chamber it is constant, and the zero traces allow gluing without a surface derivative. The squared modulus is the original density, and kinetic energy is E=∫|∇√P_N|²=¼ ordinary Fisher information. Thus Fisher per particle asymptotic to 4π²/3 forces TV Sine₂ for every such family, independently of any determinantal or band hypothesis.

This kinetic condition also equals **relative Fisher information** against circular unitary ensemble density q_N=|ψ₀|², where ψ₀ is the normalized filled-sea determinant chosen real up to constant phase. On particle chambers set b_j=∂_j log|ψ₀|=(π/N)Σ_{i≠j}cot(π(x_j−x_i)/N). The ground-state transform gives exactly

    E−E₀ = Σ_j ∫ |∂_j√P_N−b_j√P_N|²
         = (1/4) I(P_N || q_N).                   (F)

For smooth compactly supported chamber functions this follows by integration by parts and the ground eigenfunction equation, or the identities cot²=csc²−1 and cot a cot b+cot b cot c+cot c cot a=1 when a+b+c=0. Extend to H¹ zero traces by chamber H¹₀ approximation and the one-dimensional Hardy inequality in each coordinate between coincidence nodes (for fixed N), which controls cot times the approximating difference in L². The relative score is defined on P_N>0 with the integral form on the left giving the zero convention. The exact ground-state transform and fermionic energy are classical; the dimension-free local TV consequence from normalized excess is the point here. The original deterministic common-origin law has singular full density, so (F) cannot be asserted for it directly. One potential native route is a bona fide Dyson microscopic heat density at a fixed positive time and a proof that its relative Fisher per particle vanishes. The previously independently audited positive-fixed-microtime retrospective theorem would then transfer weak Sine₂ to the original spectrum. This premise is OPEN for the fixed symbol.

### Pair uniform integrability from kinetic energy, not just TV

Let I be a fixed interval of length L≤N. Condition on the coordinates outside I and exactly m inside; restricted to I^m the wavefunction is antisymmetric in those m variables and in the Neumann H¹ form domain. The lowest m single-particle Neumann eigenvalues are (π j/L)², j=0,…,m−1. By the Pauli variational bound, integrating this conditional sector and summing all sectors gives

    E Σ_{i:x_i∈I} local kinetic density ≥ π²/(6L²) E[Z(Z−1)(2Z−1)],

where Z is the position count of I; the left side means the integral of the squared coordinate derivatives over the configurations with x_i∈I. For mixed states use linearity and finite energy. Averaging the common origin, the left side is (L/N)E. Hence

    E_X[Z(Z−1)(2Z−1)] ≤ 6L³ E/(π² N).               (M3)

When E=O(N) this is a uniform third-moment bound for each fixed-window count (use Z³ ≤ C[Z(Z−1)(2Z−1)+Z] and the common-root first moment). Therefore kinetic saturation implies not only local TV but all compact second factorial moment convergence/UI₂. Arbitrary small outside excitation density alone lacks this consequence. To use it for the deterministic unheated model's J₂, an actual comparison transferring its pair moments would still be needed.

A sharper third-order result uses the excess itself. In the kinetic setting h=−∂² commutes with P and Q, and E_Q=Trγ QhQ=E−E₀+Tr(P−PγP)h≤E−E₀+π²r=o(N). The reduced Q Fock state has expected number r=o(N) and energy E_Q=o(N). The previous Neumann estimate applies sectorwise, and averaging the common origin gives E (Z_Q)_l=o(1) for l=1,2,3 (for l=2 use Z(Z−1)≤Z(Z−1)(2Z−1)).

For j≤3 the full j-point factorial amplitude is a(x_j)…a(x_1)ρ^{1/2}; expand a=a_P+a_Q. CAR permits moving P fields to the left of Q fields, and ||a_P(x)||≤√β. The integrated squared HS norm on I^j with common origin of every term with l≥1 Q fields is bounded by (Lβ)^{j−l} E (Z_Q)_l=o(1), by the reduced Q factorial formula. For full rigor take finite P+Q_R plane-wave cutoffs: j-fold annihilation amplitudes are sqrt((n)_j) times the corresponding tensor projection on the first j coordinates of the pure wavefunction. These converge in integrated L² on the full circle; mixed states are dominated by n^j for each fixed N. Each mixed word separately converges by placing fixed P or Q_R projections on those slots; the Q moments are bounded uniformly in the cutoff since r_R≤r and E_QR≤E_Q. The all-P term has uniformly bounded squared norm and is measured in the internal reduced state; its integrated factorial moments converge by the pointwise deficit bound of §2. Triangle in integrated L² thus gives convergence of full factorial integrals up through j=3. In particular compact third moments converge and are uniformly integrable. The controlling mechanism is kinetic energy in the external fermions, not just their number.

No higher fixed-order moments are implied. For a prescribed j>3 choose r=floor(N^a) with 1/j<a<1/3, replace r outer sea modes by r orthonormal packet modes from a common contiguous exterior Fourier block of D≈rN integers beginning at M+1. Use normalized Dirichlet packet centers y_s=sN/D, s=0,…,r−1. They are exactly orthogonal by the D-root Fourier sum, entirely outside P; all centers in a bounded interval, each has mass 1−O(1/r) in an enlarged fixed interval by the Dirichlet kernel tail. Their total kinetic cost is O(r³)=o(N) and removal can only decrease the energy. The resulting Slater DPP satisfies the kinetic saturation premise and the weak Sine₂ conclusion. On a set of common origins of length bounded below the expected local count is ≥c r; Jensen therefore gives jth local count moment ≥c' r^j/N→∞. This also supplies a sharp limitation on the strong moment conclusion.

### Necessary obstacle: globally tiny perturbations cannot realize this state

The construction of a band-saturated law close to the deterministic spectrum is nontrivial. Let θ be any deterministic N-tuple on the length-N circle, and E_δ the event that the measured N positions can be injectively matched to a common translate of θ with displacements ≤δ. In the exact sector with k inside a Fourier projection P of rank d, r=N−k outside, write the normalized antisymmetrization of Φ∈∧^k P⊗∧^r Q as a sum over the binomial(N,r) subsets of outside slots. Pointwise CS bounds its squared modulus by the sum of the corresponding |Φ|². For one term, fix external coordinates and the first inside coordinate x₁. The remaining k−1 internal variables lie in ∧^{k−1}P and the evaluation inequality bounds their squared modulus by the conditional squared norm times β^{k−1}/(k−1)!, β=d/N. After selecting injectively k entries of θ, common translation matching forces the other k−1 coordinates within radius 2δ of x₁+θ_{i_j}−θ_{i₁}. Each box has volume (4δ)^{k−1}. The unconstrained x₁ and external coordinates integrate the conditional norm to one. Union over (N)_k injections, and the sum over outside slots, gives

    Pr(E_δ | exact k sector) ≤ k binom(N,r)^2 (4βδ)^{k−1}.

This estimate is uniform over all normalized vectors in that sector. For the projection Π onto k≥εN, summing sectors by CS gives ||1_{E_δ}Π||² ≤ N²4^N(4βδ)^{εN−1} if 4βδ<1. Hence for any mixed ρ,

    sqrt(Pr_ρ(E_δ)) ≤ ||1_{E_δ}Π|| + sqrt(Tr ρ(I−Π)).

For δ_N→0 and β bounded this forces the outside fraction to be at least α(1−ε)−o(1) if Pr(E_δ)≥α>0. More strongly choose a centered Fourier band β~c/δ with fixed c so small that 4c<exp(−3/ε); then the high-inside sector is exponentially suppressed uniformly in δ, even superexponentially small δ. The outside energy per particle is at least a constant times α/δ². In particular no near-ground Fisher construction can approximate a fixed deterministic spectrum by globally shrinking labeled perturbations with positive probability, even if its common-origin local law is already Sine₂. The native connection must be statistical on finite windows, not globally close matching. This is a quantitative obstruction, not a disproof of BGS.

## 5. Independent finite checks

External TV: seed 20261230, ambient m=2..6, n=1..min(3,m), rank d=1..m−1, 4 cases each, random complex P/ρ; random partition into coordinate outcomes and no-detection. Antisymmetric isometry explicitly by signed permutations, all outcome probabilities by tensor products and traces; 176 cases, max excess 0. Internal adjugate: seed 20261231, d=2…7,n=1…d,k=1…d, 5 independent random complex V each column norm² β=.7; random mixed state rank ≤4. Factorial density via signed annihilation matrices, γ by single-mode annihilations, adj G by cofactors. 695 cases, 112 near-dependent V, max excess 2.94e−16 (roundoff). These are independently reported by the general-relay worker, not a local replay log. Root compound-matrix void inversion replay: 116 external/internal TV/adjugate fixtures, maximum roundoff discrepancy 1.34e−15; exact kinetic integer costs 3600 and fractional chords 32400 PASS. Reconciliation worker independently reports 6935 exact Slater configurations, 3500 rational fractional excitation envelopes, 1096 rational cotangent identities with wrong-sign controls, and 36 exact Fourier ground-state transform fixtures. Lean 4.33.1 PauliTVKineticFinite.lean: seven bounded scalar witnesses compiled; only propext, Classical.choice, Quot.sound. These certificates do not formalize infinite-dimensional CAR, POVM, Sobolev, or Sine convergence. Native BGS remains open.
