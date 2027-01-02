# Actual entangled coherent-center parity frame with exact scalar mean and explicit signed swap covariance

**Native companion to fc9a9df6 (positive product obstruction) and 0cc3268a (actual joint common-band signed root recovery).** Construct a physically defined entangled two-copy frame by averaging over ALL Weyl coherent center translations and then selecting swap parity with its exact Born probability. This frame does preserve the exceptional scalar mean exactly, is swap-commuting, and is a contraction in HS. Its actual corrected signed matched orientation tends to zero at the natural framed normalization using the genuine native joint reconstruction. However its scalar product of means differs by an explicit, order-one covariance in the identity/swap span; at the exact quantum level that covariance's imaginary part is *identically minus the scalar orientation*. Thus even this successful entangled center twirl does not prove scalar stationarity. This both realizes a permitted physical mean-preserving frame (unlike positive product histories) and isolates exactly why the original scalar cannot be inferred. No literal first-entry/W6 replacement or J₂/Sine₂ claim is made.

## 1. Physical entangled parity sampling preserves the scalar mean

On the exact native coherent Weyl grid, let ψ_c be normalized states satisfying Σ_c |ψ_c><ψ_c|=N I (N² centers). Independently sample c,d uniformly from ALL grid centers and put v=ψ_c⊗ψ_d. Let S=Swap on H⊗H and P_±=(I±S)/2. Choose a parity sign ε with its actual probability

    w_±(c,d)=||P_± v||²=(1±|⟨ψ_c,ψ_d⟩|²)/2.

Omit events of probability zero. The test matrix on the tensor physical Hilbert space is

    Y=N |P_ε v⟩⟨P_ε v| / w_ε.

Each Y≥0 is rank one, has Tr Y=N, ordinary HS norm N, and Y S=S Y= ε Y exactly. Let e=I_(H⊗H)/N, s=S/N, both normalized in ordinary HS. Product coherent resolution gives E |v><v|=I/N²; hence cancellation of the sampling probability with the normalization gives

    E Y=N Σ_(ε=±) P_ε (I/N²) P_ε=e.

This is exact scalar mean preservation. Probability of each parity is (1±1/N)/2 by taking the trace of P_ε/N² or using E |<ψ_c,ψ_d>|²=1/N. The frame is physically defined from all translations and actual coherent vectors, not a selected symmetric subgroup; it includes antisymmetric entangled superpositions, which is essential in view of fc9a9df6.

## 2. Bounded actual commuting frame, not arbitrary HS replacement

Let P=E |Y⟩⟨Y| on tensor operator HS space, J(X)=X S. Each Y is a J-eigenvector with its chosen parity, so P commutes with J exactly. Moreover

    0≤P≤I.                                                  (1)

Indeed for any X, with rank-one unit state w=P_ε v/sqrt(w_ε), |⟨Y,X⟩|²=N² |⟨w,Xw⟩|²≤N² ⟨w,X*X w⟩. The exact mean E |w><w|=I/N² then gives E |⟨Y,X⟩|²≤Tr X*X. This proves (1) without a Haar-design assumption or any eigenphase/eigenvector premise.

Trace normalization gives ⟨e,Y⟩=1 for each sample; hence P e=e. By commutation P s=s. Thus on the two-dimensional span L=span{e,s} (⟨e,s⟩=1/N), P is EXACTLY identity, not merely a frame upper bound. P has invariant orthogonal complement and commutes J there too. In particular P−|e⟩⟨e| retains an exact eigenvalue one in the direction d=(s−e/N)/sqrt(1−1/N²).

## 3. Actual matched signed root recovery and orientation estimate

Let A=T_m⊗T_n denote the actual corrected ordinary-root source matrix, and K=K_{m,n} the actual joint translated-target root matrix of 0cc3268a (or true ordinary-root product recovery of f94ef517). On proportional clocks its common-band estimates give

    ||A||HS=O(N),      ||K−A S||HS=O(N^-1/2).

Use the actual root readouts a(Y)=Tr(Y A), b(Y)=Tr(Y K) on the physical entangled marks; these are exact matrix coefficient sums of the corresponding corrected signed root libraries, with the physical ordinary Weyl labels. Because Y≥0, these are also HS pairings ⟨Y,A⟩ and ⟨Y,K⟩. For each sample parity ε, cyclicity gives Tr(Y A S)=ε a(Y). Hence by Cauchy and (1),

    |Im E[a(Y) overline{b(Y)}]|
       ≤ (E|a(Y)|²)^1/2 (E|b(Y)−ε a(Y)|²)^1/2
       ≤ ||A||HS ||K−A S||HS = O(sqrt N).                   (2)

After division by N this vanishes, uniformly in proportional clocks. This is a genuine complete matched scalar mark average of the physically sampled entangled probes, not a formal Hilbert-space cancellation without marked recovery. The crucial frame bound removes the factor N from their individual trace norms in the averaged signed error. No arbitrary literal W6 ratio correction is absorbed here; use the actual corrected conventions of the underlying joint reconstruction.

But the original scalar product of the source and target means is

    (E a(Y)) overline{(E b(Y))}
       = Tr(A) overline{Tr(K)}/N²
       = ⟨e,A⟩ overline{⟨e,K⟩}.

Its corrected mixed cubic at the standard N^-3 normalization is this quantity divided by N. This is not the quantity averaged in (2).

## 4. Exact signed covariance, not an innocuous correction

Put C=P−|e⟩⟨e|≥0. Then

    E[a(Y) overline{b(Y)}]−(E a(Y)) overline{(E b(Y))}
       = ⟨K,C A⟩.

For the exact quantum model K=A S=J A, P commutes J and is self-adjoint, so ⟨J A,P A⟩=⟨A,J P A⟩ is real. Therefore the exact identity

    Im ⟨J A,C A⟩ = − Im[⟨e,A⟩ overline{⟨e,J A⟩}]          (3)

holds for arbitrary A, including arbitrary deterministic spectra. This is not a dynamical bound: the matched sign cancellation has shifted the unknown original scalar orientation into the covariance, with exactly opposite sign. For the actual corrected root A,K the same identity holds up to O(sqrt N) by (2) and the reconstruction, since ||P||,||C||≤1. This is the natural framed error, not a bound for the individual uncut scalar clock sum.

More explicitly on L=span{e,s}, the frame is identity. Removing the mean e leaves the eigenvector d with eigenvalue one. On L^⊥ the covariance equals P and commutes J, so its contribution ⟨J A_⊥,P A_⊥⟩ is real. Hence the entire imaginary covariance comes **from the same exceptional two-dimensional scalar identity/swap span**, not generic physical off-diagonal frame directions. The original scalar orientation is cross-coherence of the symmetric/antisymmetric projections of A on this span (for A=U^m⊗U^n, their traces are (p_m p_n±p_(m+n))/2). No amount of additional conjugation averaging which still preserves the scalar mean and commutes swap will attenuate these two fixed directions.

This answers the physical average question constructively and sharply: full coherent-center averaging plus actual entangled parity sampling CAN give a matched tight-on-scalar commuting frame with exact mean and recovery; it CANNOT be substituted for the scalar product of means without evaluating (3). The actual frozen determinant rather than an arbitrary complete frame is needed precisely to control this cross-parity scalar coherence. No full-history literal split-source K transfer or native scalar J₂/Sine₂ convergence is inferred.
