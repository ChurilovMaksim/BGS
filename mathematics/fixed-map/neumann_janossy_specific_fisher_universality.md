# The sine process as the unique minimum of local Janossy Fisher energy; one true marginal heat bound for weak and canonical BGS

## 1. A local functional on point processes

Let P be any stationary locally finite point law on R of finite mean intensity λ. For the restriction to I=[0,L], let p_{I,m} be its symmetric Lebesgue density for the m inside coordinates with a uniform labeling, absorbing the probability of that count: ∫_{I^m}p_{I,m}=Pr(C_I=m). Equivalently p_{I,m} is the usual Janossy density divided by m!. Define

    E_I(P)=∑_{m≥1} ∫_{I^m} |∇√p_{I,m}|².                                 (1)

This is one fourth the **ordinary count-resolved marginal Fisher information**; no derivative with respect to the discrete count. Assign +∞ if a sector is not absolutely continuous, its square root is not in H¹, or it does not have zero Sobolev trace on every coincidence hyperplane x_i=x_j. Vanishing along those *internal* planes encodes fermionic exclusion. There is NO Dirichlet condition on the geometric boundary of I. Including the collision trace condition matters (a Poisson density would not belong to this class). Null sectors have zero cost. Since P is stationary of finite intensity, deterministic interval endpoints are empty almost surely; all restrictions are consistent.

Define the specific local energy ℰ(P)=lim_{L→∞, L integer} E_{[0,L]}(P)/L. This extended limit exists and equals the supremum. Indeed for adjacent intervals I,J, split by counts n,k in the two intervals: the joint labeled densities are R_{n,k}(u,v)=binom(n+k,n)p_{I∪J,n+k}(u,v) restricted to I^n×J^k. Their total kinetic integral in both sets of variables equals (1) on the union by permutation symmetry; ignoring interface measure-zero planes costs nothing. For each n the sqrt of the I-marginal is the norm of the Hilbert-valued function u↦(√R_{n,k}(u,·))_k in ⊕_k L²(J^k). The norm map is 1-Lipschitz and contracts each Sobolev derivative. A zero trace on a coincidence plane is preserved under this norm by continuity of traces (first finitely many sectors, or in the Hilbert-valued H¹ space). This bounds the marginal I-energy by the integral of the u-derivatives. Similarly for J. Therefore energies are superadditive, and Fekete's lemma on integers gives the assertion. The argument works by restriction when the large-box energy is finite; if a smaller one is infinite, the larger must also be infinite.

**Theorem A (sharp variational characterization).**

    ℰ(P) ≥ π² λ³/3.

At unit intensity equality holds **if and only if P is Sine₂**. For 0<λ<∞ equality characterizes its intensity-λ dilation; λ=0 gives the vacuum. Without imposing λ=1 in advance,

    ℰ(P)−π² λ+2π²/3 ≥ (π²/3)(λ−1)²(λ+2) ≥ 0,

and zero singles out unit-intensity Sine₂ among all such stationary processes. This functional is purely marginal: first forget everything outside each box, THEN take Fisher information. It is not the Fisher density of the entire N-particle law, even after common rotation, and its minimum is attained by an actual stationary process. Finite-block marginalization and infinite-volume limit cannot be silently interchanged with total-system Fisher.

## 2. Lower bound and rigidity of the sea

On I, multiply √p_{I,m} by the alternating particle-order sign ∏_{i<j}sign(x_i−x_j). Each result Ψ_m is in antisymmetric H¹: it agrees up to signs on permutation chambers and the zero coincidence traces glue. Take the block-diagonal Fock density with sectors |Ψ_m⟩⟨Ψ_m| and vacuum weight; its total trace is one. The one-body γ satisfies 0≤γ≤I, Trγ=λL, by fermionic exclusion, and Tr γ h=E_I for the one-dimensional Neumann form h=−∂² on [0,L]. Positions have exactly the given box law; no determinantal assumption on P. The Neumann eigenvalues are (πj/L)², j≥0, with constant mode and normalized cosine waves. Sorting the diagonal occupation numbers at fixed trace minimizes energy by filling the first floor(λL) levels then using at most one fractional occupancy. Dividing by L and taking large L proves the lower bound for all λ.

Now take λ=1 and integer L; P_L denotes the one-body projection onto the lowest L Neumann modes, Q_L=I−P_L, r=Tr γQ_L=Tr(P_L−P_LγP_L). Set E₀(L)=π² (L−1)L(2L−1)/(6L²). At integer r, independently filling the lowest r exterior levels and emptying the highest r interior ones costs at least

    (π²/L²) ∑_{j=1}^r ((L+j−1)²−(L−j)²) = (π²/L²)(2L−1)r².

At fractional r the envelope is the linear interpolation of adjacent values, ≥the squared expression. Consequently

    r/L ≤ √[(E_I−E₀(L))/(π²(2L−1))],
    E_Q:=Tr γQ_L h Q_L ≤ E_I−E₀(L)+π² r.                                 (2)

The second inequality uses h commuting with P_L and the maximal internal eigenvalue ≤π². If E_I/L→π²/3, then r/L→0 and E_Q/L→0. Higher order conclusions below will use the latter as well.

Fix a window of length ell. Choose an observation point a uniform in [0,L−ell] and restrict the box to a+[0,ell], relocating it to [0,ell]. Stationarity makes this precisely the original local law for each a. For the reference filled Neumann sea the kernel is

    K_L(x,y)=[D_{L−1}(π(x−y)/L)+D_{L−1}(π(x+y)/L)]/(2L),
    D_j(v)=1+2∑_{k=1}^j cos(kv).

Its diagonal is bounded by 2 uniformly (sum of squared bounded normalized modes). The first term tends uniformly on fixed separations to sin(π(x−y))/(π(x−y)); the reflected term is O(1/dist(window,{0,L})) if the window stays far from the two ends, by the Dirichlet kernel formula. Outside an o(1) fraction of positions, e.g. excluding boundary distances <√L, the local kernel therefore tends uniformly to the sine kernel. The local laws converge in total variation (average over a): use Hadamard's factorial-density envelope 2^k and the finite inclusion-exclusion/Janossy formula, dominated by (2ell)^{k+q}/(k!q!) in the joint order/expansion-index sum. The sine Fredholm/Janossy series has the same domination.

For arbitrary mixed fermions the particle–hole TV comparisons (TV1),(TV2) of [TRACE2621](../../mathematics/fixed-map/pauli_local_total_variation_and_fisher.md) hold on an interval and do not require a constant kernel diagonal. In the notation there the local costs a_Q=Trγ Q_L 1_B Q_L and b_H=Tr(P_L−P_LγP_L)1_B both average to at most ell·r/(L−ell), by Fubini, and c₀≤2ell. Thus the mean distance to the local filled Neumann sea is bounded by

    2√(2ell·ell r/(L−ell)) + ell r/(L−ell) [1+(1+4ell)e^{4ell}],

which tends to zero. The same proof applies to varying particle number: first condition on sector for the external interpolation, average using Cauchy–Schwarz, and take the reduced state on PH for the internal hole estimate. Alternatively the Laplace estimates in the companion of TRACE2621 give the weak conclusion directly. Unbounded sector numbers pose no issue by truncation, since first count and energy are finite. The bulk local distribution of P is therefore Sine₂ on every fixed window, hence P=Sine₂.

Conversely, take finite CUE_N on the length-N circle at unit intensity, whose position density is the squared modulus of the antisymmetric filled Fourier ground state. Its total kinetic is π²(N−1/N)/3. By stationarity and the same marginal norm contraction from §1, the cost E_{[0,L]} of its restriction cannot exceed the integral of full-state kinetic from coordinates in [0,L], i.e. (π²/3)(1−1/N²)L. Here full-state signs do not cause any loss: the norm derivative for the marginal is bounded by the derivatives of the signed amplitudes (or of their absolute values); all collision traces vanish. Finite CUE kernels converge in each fixed window to the sine kernel with uniform determinant bounds, hence Janossy measures converge there. For each sector m with fixed L, bounded L² norms of √p and bounded H¹ seminorm give weak H¹ compactness and strong L² compactness on I^m (Rellich). The limit is the nonnegative square root of the limiting sector by measure convergence, with coincidence-zero traces in the weakly closed trace subspace. Apply lower semicontinuity then sum by Fatou over m. Thus E_{[0,L]}(Sine₂)≤π²L/3 for every integer L; the general lower bound proves equality of the specific energy. For λ>0 use the dilation taking density λ to 1: kinetic per length scales as λ³ (length changes by λ and derivative squared by λ²); the same supremum over integer box lengths works by superadditivity, nonnegativity and monotone interpolation between integers. At λ=0 stationarity gives the empty process. This completes Theorem A.

## 3. A finite-array route which automatically transfers moments

Let μ_N be any stationary N-point law on the circle of length N, e.g. the law of the full Dyson heat of one fixed unitary after common uniform rotation. For an integer L≤N, E_{N,L} is (1) applied to its restriction to [0,L]; mean count exactly L, not a limit assertion. Suppose there are integers L=L_N→∞ with L_N≤N and

    limsup_N E_{N,L_N}/L_N ≤ π²/3 .                                        (3)

Equivalently as a sufficient condition one may use liminf_{L→∞} limsup_{N→∞} E_{N,L}/L≤π²/3 and diagonalize with L independent of dimension at each stage. Even if L_N is chosen sublinear, the true *averaged* marginal enters: E of a mixture is typically strictly smaller than the mixture of the conditional E's. By (2) and the bulk TV comparison in §2, condition (3) implies local TV convergence of μ_N to Sine₂ on each fixed window, without separately postulating uniform component density or any count bound.

Here it gives more than local TV: the first three fixed-window count moments converge, and in particular the third powers are uniformly integrable. We include the details because precisely the third order matters in §4. Trace over the internal Fourier-cosine modes to obtain the reduced external Fock state on Q_L, of mean count r=o(L) and kinetic E_Q=o(L). For a window B=a+[0,ell], the local Neumann variational principle gives

    (π²/(6ell²)) E[Z_Q(Z_Q−1)(2Z_Q−1)] ≤ kinetic of external particles inside B.

Indeed condition successively on exterior coordinates and on the number m of inside particles, and use the free Neumann bound ∑_{j=0}^{m−1}(πj/ell)² on the remaining antisymmetric inside coordinates. Restriction only requires the Neumann H¹ form, not a boundary condition on the restricted wavefunction. Average over a: the integrated kinetic on the right is at most ell E_Q/(L−ell). Similarly the averaged E Z_Q≤ell r/(L−ell). Thus mean external descending factorial moments of orders 1,2,3 all tend to zero.

For j=1,2,3 expand the full j-point annihilation amplitude a(x_j)⋯a(x_1)ρ^{1/2} (integrated squared Hilbert–Schmidt norm gives the jth factorial mass) into 2^j terms using a=a_P+a_Q. A term with l≥1 external fields moves its internal fields to the left by the CAR. Since ||a_P(x)||²=K_L(x,x)≤2, its averaged squared L² norm over B^j is at most (2ell)^{j−l} E_a E[(Z_Q)_l], tending to zero. To justify field notation one may first project all external modes onto finite Neumann cutoffs Q_R that commute with h. They have r_R≤r and E_R≤E_Q, so the exact same bounds hold. For finite N, sectors m≤N here, and the slot-projection formulas on L²(I^m) give convergence of each term in L² as R→∞; summing the sectors is finite. Thus by triangle in L² only the all-internal term remains. Its factorial density is bounded by the filled projection determinant at every tuple (orthonormalized CAR occupation bound of TRACE2621 §2), hence all fixed internal factorial moments are uniformly bounded. Its law averaged over the root tends in TV to the bulk sea by the internal hole comparison, so its fixed factorial moments converge (higher uniform moment bound controls tails). The full factorial integrals up to order three converge to those of the sine law. Since full counts converge in distribution, convergence of their third moments gives the stated uniform integrability. This conclusion is not claimed for arbitrary orders; small amounts of kinetic energy in rare aggregates can affect higher moments.

## 4. Native consequence and remaining obligation

Take μ_N in (3) to be the **genuine full heat** B_{4π²s/N}U_N at one fixed s>0, with the original one common rotation and all eigenvalues retained. The retrospective weak Dyson theorem (TRACE2490 and its positive-time source) gives the raw unheated weak Sine₂ law once the heated weak Sine₂ law is known. The finite-N [whole-bin backward moment transport](whole_bin_replica_free_backward_moment_transport.md) gives original second-count UI from the heated **third**-count UI just proved, using q=3. Thus from the single explicit input (3) one obtains both full local weak Sine₂ **and genuine pair convergence** for the deterministic unheated family. For the canonical second statistic the usual summable-envelope tail bound and second-count control justify ring periodization / removal of the local test cutoff. This yields V_N→8/3 and J₂,N→−4/3 on the native 41-power tower by the established exact direct subtotal.

Condition (3) is a new scalar, quantitative sufficient hypothesis on *marginals*; it is not shown for the frozen input. Theorem A is an exact characterization of stationary limiting processes and shows the variational problem is nonvacuous. It does NOT prove that weak convergence alone controls the corresponding finite-array Fisher upper limit, even after heating. Singular laws can have infinite Janossy costs before heating; rare high-cost features or residual oscillations could affect a sequence with a good weak limit. The earlier finite-age replica obstruction for the full N-particle Fisher gives a reason **not** to substitute the full circle Fisher from a deterministic source for the box marginal in (3).

**Dependencies and boundaries.** The Pauli variational argument, Neumann eigenvalues, CUE/Sine projection limits, convexity of marginal kinetic and the general particle–hole comparison are classical or present in TRACE2621. The thermodynamic Janossy variational characterization, finite-box native interface and 2p−1 backward transfer are the claims here. No priority claim, assumption of an infinite-line pathwise Dyson SDE, merging of nonnative results into a native proof, or replacement of CI/independent audits by finite tests.
