# Actual open determinant winding and bounded induced ratio physical-clock reflection

**Native signed theorem candidate (independent review required).** Use caf44741 true orthogonal moving aperture P=r≈Nδ², Q=I−P, A_o=QU_NQ on Q, and unchanged literal physical native U_N. Then

  Σ_{m≥1}|Tr A_o^m|²=o(N²).

Consequently the inner determinant of the exact hard induced V(z) has Fourier winding concentrated at physical N with normalized second-frequency defect o(1). This gives a rigorous **bounded** determinant-ratio physical-clock reflection for the induced field, and a forced near−N Fourier mass in its pure Ward phase. It does NOT transport arbitrary unbounded raw secular operands or evaluate J₂/Sine₂. The distinction between bounded ratios and raw Hardy factors is essential (575147c4 obstruction).

## 1. Actual hard open trace square estimate via smooth deep comparison
The aperture P of caf44741 thresholds the thin smooth AW profile f_η at t_N=log^-4, η=(logN)^−B with B fixed sufficiently large. Its normalized trace-norm difference obeys ||P−AW(f_η)||₁/N≤2t_N^-1 tr_N(A−A²)=O(t_N^-1(δ η+h polylog)). Choose B arbitrarily large fixed here; all original relative QE/open gap proofs stay valid. For the scalar graph use an **analytic** heat-majority bump g from the same thin profile (positive real [0,1]), with actual inner plateau and exterior margins η; moving heat-majority construction of ef6d1d7f allows any inverse-polylog margin with fixed polylog derivative/strip moments and deep error E_N. Its observing hole still contains fixed relative inner ball of radius comparable δ. Then f_η and g differ outside a boundary annulus of area O(δ η) only by E_N. Exact positive AW trace norm contraction gives ||AW(f_η−g)||₁/N≤∫|f_η−g| (or uniform finite-frame mean with negligible alias), hence

 η_N:=||P−AW(g)||₁/N

can be made smaller than any chosen fixed inverse-polylog power by increasing B. Define the actual smooth open D=(I−AW(g))U_N, a contraction. By the previously proved direct deep moving-hole FUP, its actual guide block norm at J=O(logN) is ≤N^-β_N for a suitable β_N=(logN)^-o(1) (reduce the exponent to absorb ordinary AW comparison error). Thus every eigenvalue of D has modulus≤exp(−cβ_N), even though D is nonnormal. It follows directly from trace of eigenvalues that

 Σ_{m≥c_0 logN}|Tr D^m|² ≤ C N² β_N^-1 exp(−c' β_N logN)=o(N²)        (1)

for any fixed c0>0. This uses the per-eigenvalue radius inferred from full block contraction, not a long product norm with growing prefactor.

For m≤c_0 logN use actual TRACE765 corrected scalar graph transfer T=M_{1−g} E_N and ordinary guiding Y=Op_N(1−g). The derivative moments of analytic g are fixed polylog. Its leading composition is (Y⊗I)E_0 and odd first correction and norm remainder are O(√h polylog) across the same positive radius gain (TRACE1521 §§1–3). Reserve a fixed final positive packet/vertical radius inclusion, nuclear with norm CN from the fixed Hilbert spaces and N guiding dimension. The leading Y matrix has norm≤1+O(h polylog) by its real contraction symbol. Thus the leading part maps to that intermediate gain uniformly and the perturbation there is o(1), so the entire **nuclear** norm of T is ≤CN uniformly; the same fixed final radius factor is used here as in the actual marked nuclear estimate (one does not multiply a separate growing Fourier norm into the leading uniformly bounded Y). The true Q_0 inner contraction in the equivalent packet norm remains ≤ρ<1 fixed. Exact zero connected return polarization and odd first correction yield the connected return estimate O(h polylog) times ℓ²ρ^{max(ℓ−4,0)}; actual P-vacuum one-step equals Y U_N+O(h polylog) (P in this paragraph denotes packet vacuum, not the physical aperture). The complete vacuum recurrence as in TRACE1521 compares P T^m P to (Y U_N)^m in norm O(m h polylog exp(Cm h polylog)); at m≤c0logN the trace error on the N vacuum dimension is polylog. The closed Q_0-start/Q_0-end trace terms other than the all-inner path have exactly one wrapped connected return across the trace seam: choose first and last vacuum date, cyclically rotate the two exterior inner segments into one connected return of length ℓ. For each ℓ there are at most ℓ choices; middle vacuum propagator bounded uniformly on the logarithmic corridor, so sum trace error ≤CN h polylog Σ ℓ³ρ^{max(ℓ−4,0)}=polylog. The all-inner path has trace norm≤CN ρ^{m-1} by extracting one uniformly nuclear step just established. This gives on this corridor

 |Tr T^m−Tr (Y U_N)^m| ≤ polylog + CNρ^{m-1}.

The exact corrected scalar graph trace has absolute bound Ce^{C_3 m} at these clocks: actual root count ≤Cλ^m, geometric half-density amplitude ≤C 5^-m/2 times e^{Cm/N}, vertical contracting determinant uniformly bounded because fixed dimension and contraction <.2^m; the product real mark 1−g≤1. This bound includes all repeated roots. No rootwise polynomial error is multiplied by orbit entropy. Ordinary AW-vs-Weyl physical guide difference O(h polylog) per date and uniformly near-contractive powers give the same additional polylog trace error over logarithmic m. Consequently

 |Tr D^m|≤Ce^{C_3 m}+polylog+CNρ^{m-1},    1≤m≤c0logN.               (2)

The crude all-inner term at very short m is handled separately, not summed from m=1. Choose L_0→∞ so slowly that L_0=o(logN) and a² L_0³→0 (e.g. L_0≈a^-1/4), where a=r/N≈δ². For m<L_0, physical trace telescope against original U_N gives |Tr D^m−Tr U_N^m|≤m||AW g||₁=O(m r), as both are contractions; actual short trace TRACE113 gives |Tr U_N^m|≤Cρ_1^m with fixed ρ_1>1. Squared sum on this range divided N² is o(1) by choice L_0. For L_0≤m≤c0logN, choose c0 sufficiently small in (2) that exp terms squared sum=o(N²); polylogs harmless, and Σ_{m≥L0}N²ρ^{2m}=o(N²). Along with (1),

 Σ_{m≥1}|Tr D^m|²=o(N²).                                           (3)

Finally Tr A_o^m=Tr((Q U_N)^m) for m≥1. Both QU and D contractions and |Tr A_o^m−Tr D^m|≤mN η_N. On m≤M=ceil(log^K N) with fixed K>5 choose B large enough to have η_N² M³=o(1). For m>M, the true hard aperture no-dark-state block estimate caf44741 gives spectral radius A_o≤exp(−c/log³N); tail squared trace sum≤C N² log³N exp(−cM/log³N)=o(N²). Thus (3) and trace difference yield the asserted hard open estimate. No global W6/corrected ratio was used for this short positive open trace comparison, which is on the physical finite U_N throughout.

## 2. Exact inner determinant winding and physical clock commutator
By hard Schur and reciprocal coefficient identity, on |z|=1,

 det V(z)=e^{iγ_N} z^N W(z),
 W(z)=overline{D_0(z)}/D_0(z),    D_0(z)=det(I−zA_o).

The constant unit phase e^{iγ_N} depends on det U and parity only; W unimodular, winding zero, and smooth since ρ(A_o)<1. Its genuine log germ is L(z)=log D_0(z)=−Σ_{m≥1} Tr A_o^m z^m/m, convergent across the unit circle at each finite N. With z=e^{iθ}, W=exp(bar L−L), exact derivative and scalar Fourier Parseval give

 ||∂θ W||²_{L²(T)} = 4||Re Σ_{m≥1}Tr A_o^m z^m||²₂
                  =2 Σ_{m≥1}|Tr A_o^m|²=o(N²).                 (4)

Thus W Fourier mass outside |m|≤εN tends0 for every fixed ε, equivalently det V Fourier winding concentrated about N on relative scale, in L² probability-mass sense.

Write D_θ=−i∂θ and v any fixed smooth compactly supported real or complex physical clock test. Its periodic multiplier v(D_θ/N) has convolution kernel K_N(t)=Σ_{m∈Z} v(m/N)e^{imt} with normalized Haar. Standard discrete summation by parts (or scalar Poisson summation) yields ∫ |t| |K_N(t)| dt/(2π)≤C_v/N for principal t∈[−π,π]; e.g. |K_N(t)|≤C_M N(1+N|t|)^−M with M>2 from fixed derivative bounds. For any bounded boundary operand f, exact commutator and translation Sobolev estimate imply

 ||[v(D_θ/N),W] f||₂ ≤ ||f||∞∫ |K_N(t)| ||W(·−t)−W||₂ dt/(2π)
                  ≤ C_v ||f||∞ ||W'||₂/N=o(1)||f||∞.          (5)

This controls bounded operands; an arbitrary unbounded numerator/reciprocal Hardy factor cannot be substituted without further estimates.

## 3. Bounded actual induced determinant ratios and forced Ward phase mass
For 0<u<1 real define

 F_u(z)=det[(uI−V(z))(I−uV(z))^-1],
 G_u(z)=overline{det(I−uV(z))}/det(I−uV(z))  on |z|=1.

The matrix V is analytic contraction inside disk and unitary on boundary. Scalar Möbius map promotes to contraction by the usual accretive/contractive identity (or direct positive defect), so F_u is analytic bounded and inner scalar with |F_u|=1 on boundary. G_u likewise unimodular there. Actual return V(0)=0, so F_u(0)=u^r. Full exact unitary reciprocal identity gives

 F_u(z)=(-1)^r det V(z) G_u(z)=unit phase·z^N W(z)G_u(z).         (6)

In particular no growing raw numerator partial projection is being declared bounded; these are FULL determinant ratios. Apply (5) with f=G_u and use |G_u|=1; for any other 0<v'<1 and any fixed smooth compactly supported clock test q,

 <q(D_θ/N)F_u,F_{v'}> = <q(1+D_θ/N)G_u,G_{v'}>+o(1),            (7)

uniformly in u,v' including microscopic u=e^{-s/r}. Common unit factor cancels. This is a genuine physical-clock weighted shift/reflection of bounded cross-Gram operands, not a termwise simultaneous physical/rank ceiling.

There is a forced Heisenberg Ward Fourier effect. Analytic F_u has only nonnegative Fourier frequencies. From (6), G_u=z^-N bar W times phase·F_u. Its Fourier tail m<−(1+ε)N is bounded in L² by that of bar W at m<−εN, since remaining frequencies and F_u cannot enter the tail, and ||F_u||∞=1 bounds multiplication of the tail. By (4) this is o(1). Also the constant coefficient F_u(0)=u^r and convolution in (6) imply

 u^r=|widehat{W G_u}(−N)| ≤ ||P_{|m+N|≤εN}G_u||₂ + ||P_{|m|>εN}W||₂,

by scalar Cauchy--Schwarz and ||W||₂=||G_u||₂=1. Hence

 Σ_{|m+N|≤εN} |widehat G_u(m)|² ≥ u^{2r}−o(1).                 (8)

At u=e^{-s/r}, fixed s>0, the lower mass is e^{-2s}−o(1). This is an actual bounded phase Ward mass at original physical Heisenberg clock −N, without any uncontrolled switched-clock multiplication. It does not evaluate the rest of the phase Fourier mass, nor transfer raw secular projected coefficients.

## 4. General exact Poisson energy and native damped signed lower (not band plateau)
For K_u=(Q+uP)U_N, strict contraction spectrum follows from no-dark-state (unit-modulus eigenvector would have PUψ=0 and hence be a dark U eigenstate). Exact hard Schur gives

 F_u(z)=u^r det(I−z (Q+u^-1P)U_N)/det(I−z K_u)
       = unit phase · det(zI−K_u^*)/det(I−z K_u),

because (Q+u^-1P)U=(K_u^*)^-1. Thus F_u is a finite Blaschke product of degree N with zeros the conjugate K_u eigenvalues (including algebraic multiplicity, no cancellation since inside disk). Its Fourier probability mass |widehat F_u(m)|², m≥0, sums1 and has first moment N (winding). Its phase derivative is the sum of N scalar Poisson kernels of these zeros; exact Fourier expansion gives

 ||(D_θ−N)F_u||²₂ = 2 Σ_{m≥1}|Tr K_u^m|².

The sharp general convex clock floor is ALREADY proved in `native_positive_integer_blaschke_schur_ward_and_convex_clock_floor.md` §4; we only apply it to this induced aperture interpretation. In the equivalent inverse-branch formulation, set c=u^r and B=(F_u−c)/(1−cF_u), inner of degree N with B(0)=0. B pushes Haar to Haar exactly (analytic nonnegative moments), so conditioning on its phase, the N inverse branches with positive phase velocities q_i have Σ1/q_i=1 and Σq_i≥N² by Cauchy. The phase derivative of F_u=(B+c)/(1+cB) is q times the scalar Poisson kernel P_{−c}(B). Thus its square mean is at least N²∫P_{−c}²=N²(1+c²)/(1−c²); subtract its exact mean-square N² and use the exact derivative trace identity. The previously proved sharp floor therefore gives for this genuine induced-aperture damped physical matrix

 N^-2 Σ_{m≥1}|Tr K_u^m|² ≥ u^{2r}/(1−u^{2r}).                   (9)

At u=e^{-s/r} this is 1/(e^{2s}−1), sharp in the abstract inner clock class. No new priority claim on the general floor. From (3) the same lower asymptotically holds for trace difference Tr K_u^m−Tr A_o^m by ℓ² triangle. Equivalently log D_V(u)=log det(I−zK_u)−log D_0(z) gives ||G_u'||²₂=2Σ|Tr K_u^m−Tr A_o^m|². This is actual damped full pair-energy lower, not an evaluation: clock sum over all m and damping by local soft/hard aperture, no claim of equality to original CUE Laplace form factor or band J₂. The native signed cross-return terms inside the induced central contour remain uncomputed.
