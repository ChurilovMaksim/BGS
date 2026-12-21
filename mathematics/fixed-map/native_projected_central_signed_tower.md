# A finite signed certificate for the projected central sector of the fixed-strength tower (BGS-TRACE-995)

This finite projected theorem concerns the original fixed-strength physical family. It does not estimate the full sensor, the connected long-minus-short cut, or the large-$N$ literal signed remainder. A separate exact bare computation applies on the tower.

## Proposition and conventions

Let p=41, N=p²=1681, T=5p=205, h=8T=1640, τ=10⁻⁸⁰, U=exp(iNτA)M be the literal zero-character native map. The bare underlying matrix is S=[[3,4],[2,3]], with M its standard odd-N metaplectic quantization and M^T scalar. On four copies ordered (+,−,+,−), define W₁=Ad_U⊗I, W₂=I⊗Ad_U and W=W₁W₂, with Ad_U represented by U⊗bar U. In coordinate notation (i,j;k,l) with positive positions i,k and negative j,l, D₁ imposes i=j,k=l, D₂ imposes i=l,k=j and D=D₁∨D₂. Denote by T_d simultaneous additive translation of the four positions by d in Z_N. Put Π_c=p⁻¹ Σ_{d∈(N/p)Z_N} T_d, and F=D(I−Π_c)=(I−Π_c)D, viewed as an orthogonal projection inside ran D. The two projections commute because each of the two matchings is translation invariant. On ran D this is exactly the maximal center conductor, i.e. the ordinary common translation Fourier labels not divisible by p; rank F=(1−1/p)(2N²−N)=5,512,040. Free translation orbits in the D basis prove the rank even without Fourier labels.

Use b₁=2101, b₂=2942, q=b₂−b₁=841, and real centered weights w_s=s(9−|s|)/240 for |s|≤8, zero otherwise. Then Σ|w_s|=1. Write B(z)=Σ_s w_s z^s, H_i(z)=z^{b_i}B(z), and the physical full forward terminal X=H₁(W₁)H₂(W₂)(I−W₁^q)(I−W₂^q). E is the exact spectral projector of W onto |λ−1|≤1/(2T); it includes all actual eigenquartets in this fixed chordal tube, not just exact total phase zero. Let C(z)=D(I−zW)⁻¹D on ran D, G=C⁻¹, and R=Re Σ_{j=0}^{h−1}(1−j/h)G_j, where G_j are Taylor coefficients at zero. The projected central contrast is the real number
  Y=h Re Tr(F R F D X E D).
Replacing R inside this definition by the complex Fejér inverse gives the same real answer on the bare tube; the literal complex variant obeys the same finite error guard below (use the complex norm bound throughout). In either variant, Y is within 3·10⁻⁵⁹ of −5,508,019/15. After subtracting all directed opposite label quartets (a,c;c,a), the literal projected central contrast remains <−116,281. No gauge change or alternate positive ensemble is used for U. All displayed traces in this note are unnormalized unless explicitly marked.

## Bare shifted diagonal and exact F chronology

Write S^r=[[a_r,b_r],[c_r,a_r]]; c_r=b_r/2 and a_r²−b_rc_r=1. For r=0,...,T−1 the upper diagonal a_r is a 41-adic unit (residues for r mod 5 are 1,3,17,17,3). For nonscalar r put g_r=gcd(b_r,N). At n=2 it is 1 if 5∤r and 41 otherwise. The general p-depth follows from b_5=4756=41·116 and a_5=3363=1+2·41²: if 5|r, v_p(b_r)=1+v_p(r/5) by binomial lifting in the split unit λ=3+2√2; for other r it is zero by reduction mod 41. Only r=0 is scalar modulo T. For all nonscalar r the quotient (1−a_r)/b_r is p-adically integral with valuation v_p(b_r): for 5|r use (1−a_r)/b_r=−c_r/(a_r+1) with a_r+1 a unit, and otherwise use a_r∈{3,17} mod p.

The standard mixed generating kernel, up to a global scalar phase, is
  M^r(x,y)=e_N(−c_r x²/(2a_r)) N⁻¹ Σ_{ℓ mod N} e_N(b_r ℓ²/(2a_r)+(x/a_r−y)ℓ).
Sign check: for r=1, Gaussian completion yields coefficient −3/8=15 mod 41 on x² and 1/4=31 mod 41 on xy, the native raw chirp. If g=g_r>1, the sum is zero unless x/a_r−y=0 mod g (equivalently x=y mod g, as a_r≡1 mod g); on admissible entries divide by g and complete the resulting quadratic over Z/(N/g). It has modulus √(g/N) and phase, modulo a global phase, equal to
  [−a_r(x²+y²)+2xy]/(2b_r).
The potentially nonunit denominator is legitimate in this combined expression: (x−y)² and (a_r−1)(x²+y²) are divisible by g² for admissible pairs. Use the actual p-adic S^r coefficients, or perform the described completion before reducing. For d in (N/p)Z_N and nonscalar r, all y=x+d are admissible and the phase is exactly
  C_r(x+d/2)²−(a_r+1)d²/(4b_r),  C_r=(1−a_r)/b_r.
Thus M^r(x,x+d) is a common midpoint chirp times a scalar of modulus √(g_r/N), uniformly in d. It follows at d=0 by the elementary odd Gauss-sum identity that |Tr M^r|²=g_r gcd(C_r,N)=g_r².

For clarity the chronological scalar fact on F does not require the mixed-terminal trace calculation. For nonscalar r, in any matrix coefficient of D W₀^r D, the four one-body factors described above have admissibility unchanged under translating only the four output positions by d∈(N/p)Z_N. In the sum of phases, pure output and input squares already cancel because each side is matched and its positive and negative positions are equal as multisets. The remaining cross term changes by (d/b_r) times the signed sum of the input positions, exactly zero when representatives are chosen consistently with their matched positions. Thus output-only translation fixes the coefficient; the same holds for input-only by adjoint or the same argument. This proves F C_{0,r}=C_{0,r} F=0 for nonscalar r. At scalar r the compressed coefficient is the identity on ran D. Consequently F reduces bare C(z), G₀|F=(1−z^T)I, and hR₀|F=T I for h≥T.

## Bare dephased harmonic J(s)

For arbitrary A₁=M^r, A₂=M^{r′}, let f_x=A₁(x,x+d), g_x=A₂(x,x+d). Then exact trace identity on the positional sensor:
  Tr(T_{±d} D W₁^r W₂^{r′}D)
  = (Σ_x|f_x|²)(Σ_x|g_x|²)+|Σ_x f_x bar g_x|²−Σ_x|f_x|²|g_x|².
Here choose the sign on T depending on whether a matrix entry of T shifts its output or input; the averaged formula uses both signs. The first term traces D₁; the second traces D₂; subtract the common all-equal position diagonal. If both r,r′ are nonscalar, every term is independent of d in the averaging group by the common midpoint chirp and its global scalar. Hence its F-trace is zero. If r is scalar, only d=0 contributes, and for r′ nonscalar the right side is N g_{r′}+g_{r′}²−g_{r′}; if both scalar it is 2N²−N. Each scalar case thus acquires factor 1−1/p in the F-trace.

Bare E₀=T⁻¹Σ_{t=0}^{T−1}W₀^t. Define J(s)=Σ_t Tr(F D W_{1,0}^{t+s}W_{2,0}^tD)= T Tr(F D E₀ W_{1,0}^sD). All powers are modulo T. For s=0 mod T only t=0 survives. Otherwise only t=0 and t=−s survive, and g_s=g_{−s}. Consequently
  J(s)=(1−1/p) × {
     2N²−N, s=0 mod T;
     2(Ng_s+g_s²−g_s), otherwise.
  }
At N=1681 the three values are J(0)=J(205)=5,512,040; J(5)=137,680 and J(1)=J(841)=3,280. This is a true phased dephasing trace, not an absolute contact count.

## Exact rational and its sign

On E₀, for a pair phase z=e(α), the second pair phase equals bar z; the anchors are separated by q. Thus on this tube X₀(z,bar z)=|B(z)|²(2 z^(−q)−1−z^(−2q)). If c_ℓ=Σ_s integer_w_s integer_w_{s−ℓ} with integer_w_s=s(9−|s|) for |s|≤8, then |B|²=Σ_{ℓ=−16}^{16}(c_ℓ/57600)z^ℓ. Symmetry gives c_{−ℓ}=c_ℓ, Σ_ℓ c_ℓ=0, c₀=3936, and Σ_{ℓ≡j mod5}c_ℓ=[80,20,−60,−60,20]_j for j=0,...,4. These follow either by 33×17 integer multiplications or by squaring the five residue sums. Set M_j=Σ_ℓ (c_ℓ/57600)J(ℓ+jq). J is real even, so either sign of j gives the same moment. Since q mod T=21 and 2q mod T=42, neither support at j=1,2 contains the scalar. Since q≡1 mod5, one obtains
  M₀=[3936(5512040−137680)+80(137680−3280)]/57600=1837173/5;
  M₁=20(137680−3280)/57600=140/3;
  M₂=−60(137680−3280)/57600=−140.
Therefore Y₀=2M₁−M₀−M₂=−5508019/15. The corresponding transverse sum before taking the full contrast would be M₀+M₂=1836473/5; do not identify it with the current observable. In particular the individual harmonic weights are signed even though the spectral measure before taking a harmonic is positive.

## Literal continuity, with a firm finite budget

Use the conservative unitary bound δ=13448·10⁻⁸⁰ for W−W₀, either two-replica factor and U−M, from the literal kick and unitary telescoping. As both W,W₀ are normal, each eigenvalue of W is within δ of a Tth root, and the given chordal tube is precisely the set nearest the root 1: the minimum distinct root distance is 2 sin(π/T)≥4/T. Use P_T(z)=T⁻¹Σ_{t<T}z^t. For any unit-modulus z within δ of a root ζ, |P_T(z)−P_T(ζ)|≤(T−1)δ/2 by scalar telescoping. Operator telescoping also gives ||P_T(W)−P_T(W₀)||≤(T−1)δ/2. Hence ||E−E₀||≤(T−1)δ. This argument does not assume equality of particular eigenvectors or perturbation of exact accidental eigenphase relations.

The h×h causal triangular Toeplitz matrix Γ_h has C_j=D W^j D on its nonnegative lags and zero on negative lags. Both Γ_h and Γ_{h,0} have Hermitian part ≥I/2: twice the part equals the identity plus the Gram of the clock-translated sensors. Each inverse has norm ≤2. The difference of the two Γ matrices has norm ≤Σ_{j=1}^{h−1}jδ=h(h−1)δ/2. The inverse difference is therefore ≤2h(h−1)δ. Compression of Γ_h⁻¹ by the uniform unit clock vector is exactly Σ_{j<h}(1−j/h)G_j. Taking Hermitian parts costs no extra factor and gives the same continuity bound. Since Σ|w_s|=1 and s degrees of each physical arm are nonnegative, ||X||≤4 and ||X−X₀||≤4·(b₁+b₂+16+2q)δ=26964δ. Thus
  |Y−Y₀|≤h rank(F)[8h(h−1)+2(26964+4(T−1))]δ
           <3·10⁻⁵⁹
(the explicit right side before rounding is about 2.621·10⁻⁵⁹). Here the real and complex frozen Fejér versions both obey this comparison. Crucially F is kept as a fixed positional projector; no assertion that F still reduces the actual Γ is used.

## Actual directed opposite labels may be removed

For any orthonormal eigenbasis u_a of the **actual** U, put p_{xa}=|u_a(x)|², I_{ac}=Σ_x p_{xa}p_{xc}, IPR_a=I_{aa}. The labelwise directed opposite quartet ψ=(a,c;c,a) has exact total phase zero; by the two positional projections and their shared diagonal,
  ||Dψ||²≤ IPR_a IPR_c+ I_{ac}².
I=P^tP is real positive semidefinite and doubly stochastic, hence its eigenvalues lie in [0,1] and Σ I_{ac}²≤Σ IPR_a. Group actual eigenvectors into the T spectral clusters Q_r near the distinct bare roots of M (including its common scalar phase), using the same P_T root polynomial. Completeness and positivity give Σ_{a in r} p_{xa}²≤Q_r(x,x)². With bare E_r, ||Q_r−E_r||≤(T−1)δ, so
  Σ_a IPR_a ≤ Σ_{x,r} E_r(x,x)² + 2NT(T−1)δ.
By exact discrete Parseval for each x, the bare sum is T⁻¹Σ_{t<T}Σ_x |M^t(x,x)|²=(1681+164+40·41)/205=17. This is independent of arbitrary basis rotations inside degenerate clusters.

The matrix element of F R F on Dψ is at most ||F R F||·||Dψ||², and h||F R F||≤T+2h²(h−1)δ. On exact opposite modes the physical terminal has modulus at most 4. Thus subtracting the entire ordered opposite-label contribution can change Y by at most
  4[T+2h²(h−1)δ] [(17+ε)²+(17+ε)],  ε=2NT(T−1)δ.
This is <250920+3·10⁻⁶³; even the weaker allowance 250920+0.001 suffices. The exact bound −5508019/15 plus the preceding errors and this subtraction is strictly below −116281. Labels a=c may be included: the full q contrast at their zero gap is zero, and including their norms is harmless. No removal or nondegeneracy assertion for other accidental sums is used.

## All-n bare scaling and limitation

On N=41^n, n≥2, T=5N/41 and h=8T, take the same fixed-width centered weights and the canonical anchors b₁=(5N−1)/4, b₂=(7N+1)/4, q=(N+1)/2. The rank, chronology and J(s) proof above extends as written. For ℓ in [−16,16] and j=0,1,2, no scalar occurs unless j=ℓ=0: q mod T=(T+5)/10≥21. Every other s=ℓ+jq has g_s=1 unless 5|s, and then g_s=41. For j=0 this uses |ℓ|<41; for j=1 use 2s≡2ℓ+1 mod 41; for j=2 use s≡ℓ+1 mod 41, whose sole zero forces s=N, not divisible by 5. Thus write K=(1−1/p), L_0=2N, L_1=2(Np+p²−p), L_*=(2N²−N). The same exact projected bare full contrast is
  K [20(L_1−L_0)−3936(L_*−L_1)]/57600
  =−(2/15)N²+O(N).
Its bare one-copy diagonal dephasing frame identity is T⁻¹Σ_t Σ_x|M^t(x,x)|²=8n+1: t=0 gives N, the 4T/5 flat terms give one each, and each p-adic depth 1,...,n−1 gives (p−1)p^(n−1) before division by T. These statements are at zero kick, in a fixed-width window and fixed projected central geometry, not broad-window or full-sensor asymptotic statements. Literal fixed τ continuity grows polynomially with N and cannot establish the positive-norm pole phase or signed response at large N. Even the N=1681 finite literal result excludes all lower center conductors and all outside-tube contributions; no implication for V_N or the value 8/3 follows.

## Refined bound for the literal fixed-coupling tower through level 19

### Exact endpoint support and operator-norm continuity

On ran D, Γ_τ is the h×h causal Toeplitz with lower blocks C_{τ,r}=D W_τ^r D. Put Lf=(f,...,f) over h clocks, E_Γ=Γ_τ−Γ_0, U₀=Γ_0⁻¹ L F and V₀=Γ_0^{-*} L F. Both inverses have norm≤2 by accretivity. Since Γ_0⁻¹ on F has Taylor symbol 1−z^T, U₀ consists of first T copies of F and zeros afterwards; V₀ consists of last T copies. Write Δ=S_τ−S₀ where S_τ=F L*Γ_τ⁻¹ L F is the unnormalized projected complex Ward matrix. Resolvent identity gives exactly Δ=−V₀* E_Γ U₀+V₀* E_Γ Γ_τ⁻¹ E_Γ U₀. Taking real parts afterward cannot worsen the bounds below. With δ=8Nτ, block ||E_{Γ,ij}||≤(i−j)δ for i≥j, and ||E_Γ||≤e=h(h−1)δ/2. Summing i−j over last T × first T gives T²(h−T), so ||Δ||≤B=T²(h−T)δ+2Te². If needed, use 2δ² Σ_{i=0}^{h−1} [Σ_{j=0}^{min(i,T−1)}(i−j)]² in place of 2Te², by componentwise norm estimates for E_Γ U₀ and E_Γ* V₀. Universal accretivity cap and bare S₀=T F give ||S_τ||≤K=min(2h,T+B).

With B alone, the original trace norm guard through n=12 is validated but fails n13. The bare E₀ exactly satisfies F E₀ F=F/T: E₀=(1/T)Σ_{t<T}W₀^t and the only surviving compressed chronology on F is at clock zero. Thus ||F E₀ X₀ E₀ F||≤4/T, independent of any common translation invariance of the mixed terminal X₀. This wins a full T in applying the trace bound on Δ.

### One spatial character per Weyl monomial

Let Z_s be the simultaneous signed diagonal modulation on the four replicas (positive legs modulated by +s, negative conjugate legs by −s). It acts as identity on ran D by matching. Conjugation by W₀^r sends it to the common signed Weyl whose position shift is b_r s and modulation is a_r s, by exact Egorov (a possible scalar would not affect the rank). For any tensor product L_ν of four Weyl operators, not necessarily a single nontrivial leg, put C_r^ν=D L_ν W₀^r D. Insert Z_s at its input, transport through W₀^r, and commute through L_ν. Weyl commutation gives a scalar character in s. At the output the common signed modulation acts trivially through D, leaving the identity T_{b_r s} C_r^ν=χ_{ν,r}(s) C_r^ν, with sign conventions absorbed in χ. If χ is not trivial on the kernel of s→b_r s, C_r^ν=0; otherwise its image belongs to one character subspace of the subgroup b_r Z_N. The group acts freely on positional D basis tuples, so each character has multiplicity rank(D)·g_r/N=g_r(2N−1), g_r=gcd(b_r,N). Thus rank C_r^ν≤g_r(2N−1) and operator norm≤1. For a scalar clock g_r=N, this simply recovers full rank(D) and requires no exception.

The full W_τ^r W₀^(−r) is an ordered product of r bare conjugates of the fourfold kick. The absolute coefficient sum over Weyl monomials is a submultiplicative Banach algebra norm (or the explicit formal expansion upper bound), preserved under bare Egorov; projective Weyl multipliers have unit modulus. The scalar part of the one-leg generator cancels between positive and negative legs. The remaining four-leg kick generator has Weyl coefficient sum ≤4·1.151, and collecting nonempty words gives coefficient absolute sum for the difference ≤exp(4·1.151 rNτ)−1≤α r, α=5Nτ, for all n≤20 and r≤h. For example, the exponent is <0.01 by integer arithmetic through n=20, and exp x−1≤x/(1−x) for 0≤x<1. Hence each block of E_Γ at lag r has nuclear norm ≤αr g_r(2N−1), and HS norm ≤αr sqrt[g_r(2N−1)]. No truncation or assumption on actual power sparsity is used.

### Trace-dressed resolvent guard

Set M=F E₀ X₀ E₀ F, with ||M||≤4/T. In the first term trace Tr(M V₀* E_Γ U₀), the T×T pairs (i,j) cover each residue of i−j modulo T exactly T times. Therefore
  |Tr(M V₀* E_Γ U₀)| ≤4 T(8n+1) h (2N−1) α,
using Σ_{r modT} g_r=T(8n+1) computed by the same valuation table as the IPR frame. For the second term, for each fixed output row of E_Γ U₀, the allowed lags are contained in T consecutive values. Counting square roots over a period gives
  T⁻¹ Σ_r sqrt(g_r) ≤ 4/5 + 8/(sqrt(41)−1)+1/5 <3
(the last 1/5 bounds the scalar contribution uniformly n≥2). Thus row-wise HS triangle gives
  ||E_Γ U₀||_HS, ||E_Γ* V₀||_HS ≤3 sqrt(h) T h α sqrt(2N−1).
Hölder with M and Γ_τ⁻¹ yields a second trace error ≤72 h³ T (2N−1) α². These bounds hold as well for the real observable: bare terminal may be replaced by its Hermitian real part when contracting a Hermitian Ward part, with unchanged norm bound; or use the real part of the full complex contraction.

### Terminal and genuine actual eigenbasis cluster perturbations

Write δ_E=(T−1)δ, x=(16N+68)δ; the preceding argument proves ||E−E₀||≤δ_E and ||X−X₀||≤x. Put Y_τ=E F, Y₀=E₀F. Since Y₀ norm=1/√T, by expanding two endpoints and the terminal at bare endpoints,
  ||Y_τ* X_τ Y_τ−Y₀*X₀Y₀||≤x/T+8δ_E/√T+4δ_E².
Therefore terminal change costs at most rank(F)·K times this bound. This uses the actual K cap, not the much larger crude B at higher n.

For opposite labels, round each actual eigenphase of U to the closest bare root (including the bare global phase). Let U♯ be the resulting exactly rounded unitary with actual cluster projectors Q_r; ||U♯−M||≤2δ by spectral inclusion and triangle. With E_r the bare root projectors, Parseval for each position over the root index gives
  Σ_{x,r}|[Q_r−E_r](x,x)|² = T⁻¹ Σ_{t<T} Σ_x|[U♯^t−M^t](x,x)|²
                           ≤4N(T−1)²δ².
It follows by vector triangle and the exact bare IPR cluster frame that any actual orthonormal eigenbasis satisfies Σ_a IPR_a≤I=(sqrt(8n+1)+2sqrt(N)(T−1)δ)^2. The opposite-label subtraction thus costs at most 4K(I²+I), as in the preceding argument. This proof works regardless of exact degeneracies/internal basis choices.

The companion exact verifier gives a normalized post-subtraction upper bound below $-0.041$ for every $2\le n\le19$, and below $-0.09881975$ at $n=19$. The guard does not determine the sign at level 20.

## Why a tempting alternative trace filter is invalid

A single Weyl insertion in a nonscalar quadratic kernel, in the convention L_(u,v)f(x)=e_N(v(x−u/2))f(x−u), has charge v−C_r u under joint position translation in the four-position D compression, with C_r=(1−a_r)/b_r, sign reversed for the negative shore. But the bare mixed terminal after F generally has nonzero common translation charge. Exact fixture: N=41,T=5, F on primitive centre, and bare D E₀W₁D. The crossed→crossed relative coordinates d=e=1 have nonzero centre Fourier matrix element at (k_out,k_in)=(34,−34), value 2/(5N). The flat times t=1,2,3 have C_{t+1}−C_t=34,15,34, respectively, and unit phase at origin; the scalar-arm terms t=0,4 have common charge 40 instead of the selected 27. Thus it is not valid to force insertion common charge zero in the full signed trace. The multileg rank bound above uses the range character produced by a signed diagonal modulation symmetry on a *single chronological block*, not an invariance assumption on the terminal.

This is an exact finite range of dimensions for one central tube, projected to the original maximal common position center and tested at the prescribed rational weights. Neither lower center sectors nor outside-tube contributions are controlled here. No asymptotic fixed-coupling result or conclusion about V_N is implied.

## An all-order character estimate through level 23

These sharper estimates replace the preceding numerical guards but use the same projected observable, the same opposite-label subtraction and the same map with the same coupling. Put $C=2nN$, $b=4.604N\tau$ and $\alpha=5N\tau$. For every $r<h$ the strengthened difference bound is
`||D(W^r-W_0^r)D||_{HS} ≤ 8 sqrt[C g_r (2N−1)] alpha`.
There is no truncation of the kick series.

To see this, diagonalize the bare Cat matrix over $\mathbb{Z}/41^n\mathbb{Z}$ using the two Hensel lifts of $\sqrt 2$. The eigenvalues are $\lambda,\lambda^{-1}$ and $\lambda$ has exact order $T$. The fixed transported modulation vector $S^r(0,1)$ has both coordinates units in this eigenbasis. Each nonconstant frequency of the native kick is also a unit in both coordinates: in the index convention $(\ell,b_*)$ its norm is $\ell^2-2b_*^2$, nonzero modulo 41. For $\ell=0$ the absolute nonzero $b_*$ values are $1,2,5,6,7,8,9$; for $|\ell|=1$ the absolute $b_*$ values are $0,1,6,7,8$, for which $2b_*^2$ has residues $0,2,31,16,5$. Signs or placement on a conjugate leg preserve the unit test. The pullback of a spatial character of a product Weyl monomial with one variable insertion at clock $j$, and all other dates and labels fixed, is therefore of the form $z\mapsto A z+B/z+L$ with $z=\lambda^j$, $A,B$ units, and $L$ independent of $j$. This is the symplectic pairing of the transported modulation with the combined Weyl charge. Noncommutative Weyl phases only multiply individual summands by unimodular scalars.

For completeness, the number of ordered collisions of $Az+B/z$ on all units is at most $C$. Its equality condition is $(z-z')(Azz'-B)=0$ modulo $N$. Put $a=v_{41}(z-z')$, truncated at $n$. The strata $a=0,n$ each contribute at most $N$. For $1\le a<n$ put $z'=z+41^a t$. If $2a<n$, the reduced congruence requires $Az^2=B$ modulo $41^a$, hence at most $2N/41^a$ choices of $z$ and at most $41^a$ choices of $t$ for each. If $2a\ge n$, the requirement is $Az^2=B$ modulo $41^{n-a}$, allowing at most $2\cdot41^a$ choices of $z$ and at most $41^{n-a}$ choices of $t$. The root counts follow by Hensel lifting the at most two nonzero simple roots modulo 41. Summing gives $2nN$. The same bound holds on a subset of one period. Distinct surviving pullbacks lie in orthogonal range character spaces; pullbacks nontrivial on the kernel of the subgroup map have zero term. This includes the scalar clocks: only the trivial pullback survives, and it is still controlled by the collision bound.

The interaction product is the time-ordered exponential of a piecewise constant conjugated kick, with unit clock cells and Weyl coefficient sum at most $b$. In the order-$k$ term fix the raw Weyl label at each slot and all ordered dates except the earliest one. The remaining earliest integration has length at most one per cell. Over at most eight periods, the character-class triangle inequality, then orthogonality and the collision count, bound its Hilbert–Schmidt norm by $8\sqrt{C g_r(2N-1)}$ times the coefficients of the labels. Integrating the other dates contributes at most $r^{k-1}/(k-1)!$. Summing all labels and orders gives $8\sqrt{C g_r(2N-1)}\,b\exp(br)$. The exact guard checks $b\exp(bh)<\alpha$ using $\exp x\le (1-x)^{-1}$. No sign assumption on the Weyl phases is needed.

The first nuclear Ward term retains its old bound. In the second term the two row-wise Hilbert–Schmidt factors are now bounded by $3\sqrt h\,T\,8\sqrt C\,\alpha\sqrt{2N-1}$. As a result the second Ward trace error is at most $72hT(2N-1)\alpha^2\cdot64C$.

### A projection estimate from the uniform bare spectral frame

Write $s=T\delta$, $\delta=8N\tau$. Around the central bare root use the circle of radius $2/T$. It encloses precisely the cluster selected by the original chordal tube, since $s<0.1$, and the other roots at cyclic distance $d$ satisfy chordal distance at least $4d/T$ from the central root. At each point on the circle, the actual resolvent has norm at most $T/(2-s)$. On the right, the bare resolvent applied to $F$ has squared norm at most
`T^(-1) · (T²/4) · [1+2 sum_{d≥1} d^(-2)] < 5T/4`,
because every bare root projector compresses to $F/T$. Indeed the nonzero compressed clocks below $T$ are killed by $F$, and the Fourier formula for the bare projectors then holds for each root, not just for the central root. Integrating one resolvent identity yields $||(E-E_0)F||<2\delta\sqrt T$. Using $||E_0F||=T^{-1/2}$ and $||X||\le4$, the terminal error has operator norm at most $x/T+16\delta+16T\delta^2$, where $x=(16N+68)\delta$. Its trace cost is at most that bound times $16T\,\mathrm{rank}(F)$.

### Opposite labels: two-sided resolvent and diagonal frame

Here use the bare and actual propagators on the one-particle space, with the same safe difference bound $\delta$. For each bare phase $\omega_j$ (including the bare global phase), let $E_j$ and $Q_j$ denote the bare and actual cluster projectors. For a fixed position $x$, put $e_j=\langle x|E_j|x\rangle$. On the circle of radius $2/T$ centered at $\omega_r$, the squared norm of the bare resolvent on $|x\rangle$ is bounded by the cyclic convolution $\sum_j e_j k_{j-r}$, where $k_0=T^2/4$ and $k_d=T^2/(4d^2)$ for nonzero cyclic distance $d$. Its kernel satisfies $\sum_d k_d<5T^2/4$. The diagonal difference of resolvents is bounded by that convolution times $\delta/(1-s/2)$: apply the resolvent identity with the perturbation dressed between two bare resolvents, using that they are normal. Integration and the cyclic ℓ² convolution inequality give, for each $x$,
`||(<x|(Q_r−E_r)|x>)_r||_2 ≤ 3s ||(<x|E_r|x>)_r||_2`.
The inequality $5/[2(1-s/2)]<3$ holds for the stated guard. After summing squared norms over $x$, the exact bare diagonal frame and positivity within each actual spectral cluster give $I\le(1+3s)^2(8n+1)$ for the sum of actual eigenvector IPRs. Thus $4K(I^2+I)$ remains a valid subtraction allowance, with $K=16T$ in the verifier.

### Exact interval and scope

The integer verifier, run in normal and jitless modes, confirms the strict normalized upper bound $-0.125$ for every $4\le n\le23$, with upper bound $-0.125059$ at $n=23$. The level $n=3$ upper bound is below $-0.059$ and the separate exact $N=1681$ computation is below $-0.041$. The combined certified sign is negative for every $2\le n\le23$. The same bound fails at level $24$, where the following refinements instead apply. None of these estimates establishes an infinite-subsequence sign, a sign for the total Heisenberg residual or an asymptotic statement about the original unmarked observable.

## Separate literal sign at level 24

### Chronological nuclear bound

Sharper counting uses the actual raw coefficient masses. For a first insertion at lag $r$ with $g_r>1$, survival of the spatial character requires $Az^2=-B$ modulo $g_r$. Of the possible two simple roots modulo 41 at most one is in the order-five subgroup, since the roots have opposite signs. Lifting therefore leaves at most $N/g_r$ dates per period, including scalar lags. The rank bound cancels $g_r$ in estimating the nuclear mass. Flat lags account for exactly four fifths of the first/last interval lag pairs. For all higher orders use the original nuclear majorant with coefficient mass at most $(br)^2 e^{br}/2$, where $b=4.604N\tau$. Against any normalized terminal with operator norm at most $4/T$, the two bounds for the linear Ward term give respectively $0.028N^2$ and $0.013N^2$.

For the quadratic Ward term, the sharp character collision bound on the subgroup is $C_*=(40n-31)N/41$. If $B/A$ does not lie in the subgroup, the collision count is $T$. Otherwise, for each fixed $z$ with $e=v_{41}(Az^2-B)$, the fiber consists, if $2e<n$, of two disjoint balls modulo $41^{n-e}$, and otherwise of one ball modulo $41^{\lceil n/2\rceil}$. The balls have cardinalities respectively $41^e$ and $41^{\lfloor n/2\rfloor}$. There is one simple critical root in the subgroup; the $e=0$ stratum has $4N/41$ elements, each stratum $1\le e<n$ has $40N/41^{e+1}$, and the tail $e\ge j$ has $N/41^j$. Summing gives $C_*$. Pure position rails have equal projections on the bare split eigenvectors $(\sqrt2,1)$ and $(-\sqrt2,1)$, so their ratio $B/A=-\lambda^{2r}$ (or the inverse under the opposite clock convention) is outside the subgroup. Their injective date count is $T$ at every lag. The one-leg nonaxis raw coefficient mass is $0.04$ exactly (each of the two longitudinal classes contributes $16\cdot5/4000$). Thus the Dyson first-date estimate replaces $\alpha\sqrt C$ by
`e^(br) Nτ (4.444 sqrt(T) + .16 sqrt(C_*))`.
At $n=24$ this is less than $0.1\alpha\sqrt{C_*}$, as $C_*/T=929/5$. The quadratic Ward trace is then less than $0.04173N^2$. The full Ward change has nuclear norm below $0.083N^2\,T/4$, since none of these bounds used more about the test terminal than its operator norm.

Consequently the cross term pairing changed Ward matrix with changed terminal is below $0.008N^2$: multiply this nuclear norm by the actual Riesz operator bound $x/T+16\delta+16T\delta^2$ already proved above. The bare Ward term against the changed terminal still needs the sharper scalar estimate below; using rank times operator norm there would not suffice.

### Exact rounding and the bare Ward term

Since $W_0^T=I$ and $\|W^T-I\|<1$, the principal spectral root is well defined. With $L=W^T-I$, the actual chosen tube projector is exactly
`E = (1/T) Σ_{t=0}^{T−1} W^t (I+L)^(−t/T)`.
Indeed the expression averages powers of the rounded $T$th root of the actual unitary; an actual phase near a bare root is rounded to that root, and the average keeps precisely the cluster rounded to 1. This is a functional identity for the same actual projector, not a phase-averaged observable. The fixed term $X$ commutes with $W$ and $L$. Expand the binomial in the Weyl coefficient norm, after the scalar phases of the individual bare propagators cancel in the adjoint legs. The absolute binomial coefficients for exponent $-t/T$ are bounded by one. The bound $y=4.604N\tau T$ gives $\|L\|_{\rm Weyl}\le e^y-1$, and its remainder after the linear part is bounded by $e^y-1-y$.

For each monomial of $X$ and each $t$, the two bare clocks are $r=a+t$ and $r'=a'+t$, with $a,a'$ from the windows at $b_1,b_2$ and their $q$-shifts. Their sum is bounded by $(9N+35)/2+2T$. The ordered expansions before the binomial factor consequently have total exponent bound $x_*=2.302N\tau[(9N+35)/2+2T]$. Moving the rounding factor past these bare arms conjugates Weyl monomials but does not change coefficient masses. In the combined expansion the full coefficient mass from order two onwards is bounded by
`R = exp(x_*)/(2−exp(y)) − 1 − x_* − y < .00046`
at $n=24$. To see why subtraction of the linear majorant is legitimate, multiply the series with nonnegative coefficient bounds in an auxiliary scaling parameter and use $x_*$ and $y$ as the exact first coefficients of the majorant. This construction does not subtract an estimated physical linear term from a norm.

For a multileg Weyl monomial times the two bare arms the absolute matrix elements in each product are bounded by $\sqrt{g_r/N}$ or $\sqrt{g_{r'}/N}$ on the corresponding legs, also for the scalar clocks with $g=N$. On either of the two positional matching diagonals this gives a trace bound $g_rg_{r'}$, and on their shared diagonal $g_rg_{r'}/N$. Projection by the common-center difference costs at most a factor two (average over simultaneous shifts). The $t$ average of $g_rg_{r'}$ is at most $(42N-37)/5$ by Cauchy–Schwarz and the explicit $g$ valuation table. The absolute terminal coefficient sum is at most 4. Including the bare Ward multiplier $T$, the normalized contribution of orders two and higher is therefore below $0.008$.

The order-one support can be counted separately. In a shifted diagonal term on $D_1$, an insertion in a nonscalar nonflat arm either misses the support, or shifts by $u\equiv0\pmod {g_r}$. For a primitive raw Weyl vector the remaining modulation is a unit modulo 41; the shifted quadratic phase changes the linear frequency by a multiple of 41. Its sum therefore vanishes. A scalar inserted arm also vanishes, by the zero shift and nontrivial modulation. A flat inserted arm has absolute overlap at most one, so the complete averaged $D_1$ bound is $8n+1$ per unit coefficient; the shared-diagonal bound is $(8n+1)/N$. For $D_2$, if the two clocks agree modulo $T$, the same argument gives zero in a nonflat inserted arm and bound one in a flat arm. For distinct clock differences in the specified aperture, the two shifted-diagonal overlaps have common quadratic coefficient difference $C_r-C_{r'}$, where $C_r=(1-a_r)/b_r$. The valuation of this difference is that of $b_{r-r'}$, by the split Cayley identity $C_r=-(\lambda^r-1)/(\sqrt2(\lambda^r+1))$. Each overlap is bounded by the odd quadratic Gauss sum, so their product is bounded by $g_rg_{r'}\gcd(C_r-C_{r'},N)/N$. This remains true if the insertion moves the support to another coset (an empty intersection gives zero). The supported differences are $s=\ell+jq$, $|\ell|\le16$, $j=0,-1,-2$ (or their negatives under exchange of arms). The sole scalar residue is $j=\ell=0$, since $q$ modulo $T$ is $(T+5)/10>16$ and twice that residue is still more than 16 from either endpoint. At nonzero supported differences the conductor is 1 if $5\nmid s$, and 41 otherwise. Indeed among nonzero differences the only possible $41$-divisible value occurs at $j=-2$, $\ell=1$, giving $s=-N$, which is not divisible by 5. Thus $5\mid s$ requires $v_{41}(s/5)=0$. Of the two lags whose difference is such a nonzero multiple of 5, at least one has conductor 41. For scalar-arm exceptions the uninserted scalar forces common shift zero, and if the other arm is nonflat, the required unit modulation kills the overlap; at a flat opposite arm the bound is one. Together the distinct-clock average is bounded by $2\cdot 41^2(8n+1)/N+2/T<1$ at level 24. This uses all four legs including their conjugated signs, not translation invariance of the mixed terminal. With absolute linear coefficient mass at most $x_*+y$, the normalized first order is below $10^{-35}$.

The preceding IPR estimate still applies at level 24 and its normalized subtraction allowance is less than $10^{-30}$. The bare negative margin exceeds $0.13333$ in units of $N^2$. Subtracting the explicit signed error allowances proves a remaining strict margin above $0.033$ at level 24, and hence a uniform negative bound for all $2\le n\le24$. The weaker level-24 threshold is stated to keep the exact integer test and proof transparent. Neither the finite sign nor its proof determines the fixed-strength asymptotic or the full observable.
