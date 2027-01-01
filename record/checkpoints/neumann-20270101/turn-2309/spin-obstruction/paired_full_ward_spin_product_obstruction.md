# An extensive genuine invariant frame despite exact design, all-observable Lie dispersion and arbitrarily many rare-curvature brackets

**Scope: rigorous nonnative sharp control on the same integer tower N=41ⁿ, not a counterexample to BGS.** An exact finite-dimensional compact-group mechanism realizes together the high mixed rank, the rare additive marker with ZERO Ward on the very same frame, exact single-shore first design, a logarithmic all-observable Lie-dispersion lower bound, and nonzero self-bracket energy of the canonical positive covariance. Nevertheless every word of conjugations and brackets of the marker, at any depth, is contained in only N^(.2+o(1)) directions. Thus the abstract inputs of the proposed covariance route cannot yield a true lower spectral tail by weight counting or bare Weyl coverage. A specific missing premise is the **native amplified flux**: this comparator normalizes a visible polynomial rank Lie algebra identically and so violates the native escape theorem, rather than challenging it.

## 1. Exact paired invariant dimension at the physical tower sizes

Let r=⌊3n/10⌋, m=n−3r, d=41^m, q=41, and V the irreducible SU(3) representation of highest Dynkin weight (q−1,q−1). Define

    H=C^d ⊗ V^(⊗r),         G=SU(d) × SU(3)^r,

with defining action on the first factor and the indicated irreducible action independently on every remaining factor. Weyl dimension gives dim V=q³, hence dim H=N. Positive Haar on G acts irreducibly and is an exact one-copy design on H. The paired action is the genuinely correlated (g,g), adjoint on each traceless matrix space; do not replace its Haar by independently sampled coordinates. It can be made base-independent by using the same example at every base.

For completeness calculate the local commutant index K=dim End_SU(3)(End V)=∫|χ_V|⁴. Weyl character formula at (q−1)ρ gives χ a product of the three SU(2)-type strings Σ_{j=−(q−1)/2}^{(q−1)/2}z^j, one string for each positive root of A₂. The Weyl denominator squared in Haar integration contributes (2−z−z⁻¹) at every root, with total 1/6 factor. The three positive roots take characters x,y,xy. Therefore with

    F(z)=(2−z−z⁻¹)(Σ_{j=−20}^{20} z^j)^4=Σ f_t z^t,
    K=(1/6) CT F(x)F(y)F(xy)=(1/6) Σ_t f_t³.

The coefficient f_t is even, equal to 2q−3t for 0≤t≤q and t−2q for q≤t≤2q; it is zero outside. This follows by expanding −z^(−2q+1)(1−z^q)^4/(1−z)^2, including both endpoints. Summing the two cubic progressions gives K=(q⁴+2q²)/3=943041. This exact integer exceeds dim V=68921; ignoring multiplicities in End V would give an incorrect frame bound. The Weyl formula and character inner-product normalization may be checked in P. Woit, *The Weyl Character Formula*, §§1,3–4, author's notes https://www.math.columbia.edu/~woit/LieGroups-2012/weylcharacter.pdf (and standard Weyl torus integration).

For the first defining SU(d) factor, End decomposes as the trivial representation plus one irreducible adjoint, so its commutant has dimension 2 for d≥2. Characters and Haar factor; End H has commutant dimension 2K^r. Its trivial component is one-dimensional by physical irreducibility. The adjoint representation on traceless matrices is self-contragredient (pairing Tr AB), hence the Haar projection onto invariants in End₀(H)⊗End₀(H) has **exact rank 2K^r−1**. The integer K³>41¹⁰ shows this exceeds N^(1+c) eventually for some fixed c>0. All vectors in that space are individually fixed, not merely an almost invariant subspace. Select any c₀N orthonormal columns and purify as in the paired rank inverse. Both the common-vector defect and its square vanish for every g∈G.

## 2. Uniform all-observable Lie dispersion with bounded local generators

Use normalized physical trace and real Hermitians. There is a second label law in G, not depending on the test observable, for which

    E_g ||[A,gAg*]||²₂,N ≥ c (r+1)^−2 ||A||₂,N⁴

for every traceless Hermitian A, including unbounded-operator-norm tests. To sample it choose a uniform site 0,…,r. At site 0 let B be a Haar unitary conjugate of a diagonal d×d Hermitian with equal numbers of +1 and −1 eigenvalues and one zero (d odd); it is traceless, has op norm 1 and tr_d B²≥1/2. At any of the fixed SU(3) sites, draw uniformly among the eight traceless Hermitian generators E_ij+E_ji, i(E_ij−E_ji) (i<j), diag(1,−1,0) and diag(0,1,−1), taken in the representation V. Regard each B as an operator on H by tensoring identities. Its op norm is at most 80: V_(40,40) occurs as the Cartan highest-weight summand of the tensor of 40 defining and 40 conjugate factors. All spectra are integers, since the base generator has exp(2πi B_base)=I. Draw t uniformly on [0,2π] and set g=exp(itB) in G.

Let P_j on physical operator space be the conditional expectation erasing the corresponding local factor (trace there and insert the identity). On the fixed SU(3) rep the mean commutator energy controls c||(I−P_j)A||²₂,N: its one-site kernel is the scalar commutant by irreducibility, so in **this fixed dimension** the complementary gap is positive; tensor with the untouched matrix space using an orthonormal basis. At site 0 the isotropic traceless Haar-conjugate covariance gives a dimension-independent gap, despite d growing: E B X B = t₀(d² tr_d(X)I−X)/(d²−1), t₀=tr_d B², and E B²=t₀ I. Hence E||[B,A]||²≥2t₀||(I−P₀)A||². The P_j commute, their product is scalar erasure, and Σ_j(I−P_j)≥I−∏P_j. Therefore E_B||[B,A]||² ≥ c/(r+1)||A||².

For fixed such B the vector function U(t)=i[A,e^(itB)Ae^(−itB)] has Fourier degree at most 160 independent of N. Parseval and Cauchy on its Fourier derivatives give E_t||U(t)||²≥||U'(0)||²/(Σ_{k=−160}^{160}k²). Trace cyclicity gives |⟨B,U'(0)⟩|=||[B,A]||² exactly. Since ||B||₂≤80 uniformly, E_t||U(t)||²≥c||[B,A]||⁴. Average B and apply Jensen to obtain the displayed all-observable dispersion. The bounded Hermitian generators are used only for this comparison law; no native gate is being engineered. Averaging this law with Haar preserves the extensive invariant space exactly and keeps a fixed fraction of the dispersion.

If finite labels are desired, match the entries of the one- and two-tensor adjoint matrices under each of these laws by a positive finite quadrature: the integral belongs to the convex hull of a compact set of real/imaginary entry vectors in dimension O(N⁸), so Carathéodory gives O(N⁸) support. Those moments determine the one-copy twirl, mixed paired average, curvature second moment, and the dispersion integral for all A simultaneously. The quadrature matrices belong to G. No assertion identifying them with the actual BGS winding labels or their heights is made.

## 3. Truly rare calibration with exact Ward on the same extensive frame

Fix any 0<ε<10⁻⁸. Let s=⌊d N^(−ε)/2⌋. In the first defining factor choose a traceless D_loc with s eigenvalues +N^ε, s eigenvalues −N^ε and all remaining eigenvalues 0. Put D=D_loc⊗I on H. Since d=N^(.1+o(1)), s→∞ and

    tr_N|D|=1+o(1),     tr_N D²=(1+o(1))N^ε,
    ||D||op=N^ε≤N^(10⁻⁸).

Most importantly, iD belongs to the **physical Lie algebra of G**. Thus every selected joint invariant vector from §1 is fixed by the genuine exp(itD) simultaneously in the two adjoint slots, and J(D,D) annihilates it exactly after differentiating, including with a logical reference. The same is true for every joint conjugate (g D g*,g D g*) and all Lie words. This is stronger than showing rarity and large rank on unrelated states.

After Haar conjugation and joint trace-one normalization, S is exactly the normalized orthogonal projection onto

    l_diag={ (A⊗I,A⊗I): A traceless Hermitian on C^d },

of dimension d²−1=N^(.2+o(1)). Schur orthogonality on the defining SU(d) traceless adjoint gives this formula; on one normalized component matrix the physical variance is I, and in the double direct sum each component variance is I/2. Thus h(S)=w(S)=0 and ||S||op=1/(d²−1). Any restart M^j using these genuine correlated group tests leaves S invariant. For the componentwise Hermitian bracket covariance Ω, Schur symmetry and Lie closure imply Ω(S,S)=c_d S, where c_d=d²/(d²−1)≥1. Indeed a one-site isotropic trace-one traceless field B has E B²=I and E B X B=(d² tr_d(X)I−X)/(d²−1); two independent such fields have E||[B,C]||²=2d²/(d²−1). The simultaneous pair embeds a field as (B,B)/√2, supplying the remaining factor 1/2.

Consequently the canonical least positive unary/quadratic completion of S is a positive scalar multiple of S at each iteration and at convergence; after normalization Z=S exactly. There is *identically zero* spectral mass above rank d²−1, for every finite/completely coherent tensor-word depth, despite the extensive traceless–traceless invariant rank, exact Wards on that frame, genuine independent bracket mass and the high-rank rare-rectangle-style numerical scale. This pins down why a universal finite-depth lifting of N^ε directions into N^(1+δ) cannot follow from these data. It does not say that the BGS native calibrated generator or flux has this form. In particular every comparison g exactly normalizes su(d)⊗I, so it violates the verified actual all-compact-Lie-normalizer escape and cannot be substituted for an actual physical winding. The literal cold BGS selection and the native quantitative positive tail remain open.
