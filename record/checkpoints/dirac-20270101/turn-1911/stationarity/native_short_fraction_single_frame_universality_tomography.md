# An arbitrarily early fixed fraction of clocks and a single frozen native frame identify the complete unheated spectrum law

**Theorem (quenched shared-origin two-sensor frame tomography).** Fix ANY ε>0, however small, and any TWO distinct fixed phase settings η,ζ∈S¹, neither of which need be 1. On the literal fixed-coupling tower N=41^n, prepare just ONE true subpower-length closed-pulse Y_N of TRACE2011, independently of the observer's origin. Use all columns of Y_N in any predetermined orthonormal input basis. For every column v_j perform the separate-readout convention U_{η,j}=(I+(η−1)v_jv_j*)U_N and U_{ζ,j} similarly. The two settings share this column; no product of the different columns' gates is performed. Retain ONLY their raw unmarked traces at positive clocks m<εN, or only their complex differences for each m. There is an explicit, fixed, two-real-coordinate sensor using those data, one complex number S_j(s) per column and one common uniform origin s for every column/phase. Form the unordered empirical probability measure Γ_{N,s}=N^−1Σ_j δ_{S_j(s)} on C.

For EVERY spatially stationary finite-intensity point law P with mean intensity ≤1, the common-origin unheated spectra X_N⇒P iff the **origin-only laws** of Γ_{N,s} for the one frozen native frame converge weakly almost surely to the explicit law of K(X), X∼P, below. This holds simultaneously for subsequences on one event for each fixed sensor, even for arbitrarily coupled pulse draws across dimensions. Weak convergence means vague point measures on input, and bounded-Lipschitz weak topology on probability measures on C on output. There is no initial simplicity, unit component density, second count moment, Hilbert gauge, eigenbasis delocalization, or old determinant knowledge. The old weak law is actually reconstructible from the limiting *law of histograms*, including arbitrary random intensities, clusters, empty components and true atom multiplicities. One needs the histogram law across common origins, not its mean histogram alone. For unit Sine₂ its targets are explicit Fredholm series §4. This yields an alternative full unheated native universality criterion, not proof that this physical family attains those target values. Numerical conditioning is not assumed or asserted for an N-dependent noisy input.

## 1. Two compact-band real sensors and finite extraction without eigenvectors

Use turns x on the unfolded circle of circumference N, Fourier transform exp(−2πiξx), and sinc₀(t)=sin(t)/t, continuously at 0. Choose 0<ω<πε/3. Take

 g(x)=sinc₀(ωx)^6+sinc₀(ωx−π/2)^6,       h(x)=x g(x).

These are real, g>0 everywhere (the zero sets do not intersect), and |g|+|h|≤C_ω(1+|x|)^−5. Both are supported in FOURIER frequency [−3ω/π,3ω/π] strictly inside the budget: sinc₀(ωx) is the inverse transform of a constant multiple of a compact interval indicator, six powers are sixfold convolution, translations do not enlarge support, and multiplication by x differentiates in Fourier frequency distributionally with no support growth. Both transforms are ordinary continuous functions since g,h∈L¹. Periodize separately g_N(x)=Σ_l g(x+lN), h_N likewise (not x g_N). With old eigenangles x_i in unfolded turns and an arbitrary orthonormal resolving eigenbasis ψ_i, put W_{ij}=N|⟨ψ_i,v_j⟩|². The finite scalar is

 S_j(s)=Σ_i W_{ij}[g_N(x_i−s)+i h_N(x_i−s)].                             (1)

Periodization gives an exact Fourier polynomial, with Fourier coefficients N⁻¹ ĝ(m/N), N⁻¹ ĥ(m/N). At a repeated old angle only the weight of the entire eigenspace matters.

One does NOT need the old eigenangles or these weights to compute (1). In the ordinary positive-moment orientation put G_j(z)=v_j*(I−zU_N)^−1v_j=1+Σ_{m≥1} a_{jm}z^m, a_{jm}=Σ_i (W_{ij}/N)e^{2πi m x_i/N}. The scaled Fourier coefficients of (1) use these a_{jm} and a_{j,−m}=bar a_{jm}, a_{j0}=1. Set

 Q_j(z)=exp(−Σ_{m≥1} [p_m(U_{η,j})−p_m(U_{ζ,j})] z^m/m).

The determinant lemma gives Q=(1−η B)/(1−ζ B), B=1−1/G, and therefore

                 G=(η−ζ Q)/(η−1+(1−ζ)Q).                                (2)

Q(0)=1 and both constant numerator and denominator are η−ζ≠0. Power-series exponentiation, division and the conjugate negative coefficients recover all (1) using **only the strict prefix** m<εN, with no tail approximation or extra zero clock. All computations are in the same global orientation and same true common origin. A separate unknown rotation of each output destroys the method. If η=ζ no information is observed. A spectral-projected return a_{jm} itself can be used instead when available.

## 2. Why two real numbers at fixed bandwidth can see all spatial scales

For a locally finite integer measure X with Σ_{x∈X}(1+|x|)g(x)<∞ (automatic a.s. under finite stationary intensity), give each label an independent Exp(1) variable E_x, including multiple labels at the same x. Define the probability distribution on C

          K(X)=Law_E(Σ_{x∈X} E_x [g(x)+i xg(x)] | X).                    (3)

This map on such configurations is Borel by summable truncations. It is **injective**, with no frequency-resolution or separation condition on the atoms. For σ=K(X), its ordinary 2D characteristic function, using t=(t₁,t₂), is

 φ_X(t)=prod_{x∈X}(1−i(t₁+t₂x)g(x))^{−1}.

Absolute summability for fixed X ensures a locally uniformly converging nonzero product; its first real-coordinate logarithmic derivative is well-defined independently of any logarithm branch. The finite positive measure

 Σ_X=Σ_{x∈X}g(x)∫₀∞ e^(−s) δ_{(s g(x), s x g(x))} ds

has Fourier transform in the positive-sign convention exactly (1/i)(∂_{t₁}φ_X)/φ_X. Indeed differentiate the product, integrate the scalar geometric resolvent by the exponential density, and use Σ g<∞. Fourier uniqueness of finite measures gives Σ_X from σ. It is supported in x-coordinate strictly positive (zero mass on the boundary, countable sum). Its pushforward by (a,b)↦b/a is **Σ_x g(x)δ_x**, including repetitions; division by the known positive function g on compacts reconstructs X. The vacuum gives σ=δ_0 and Σ=0 correctly. The set of summable locally finite integer measures is a standard Borel subset of the Polish point-measure space, e.g. by monotone continuous nonnegative compact approximants to (1+|x|)g(x). Hence a Borel injection has a Borel inverse on its image (Lusin–Souslin). Alternatively construct the inverse directly: use rational derivative limits and standard Gaussian approximate identities for finite measures to recover integrals of compact continuous tests, then recover the weighted slope measure by a sequence of bounded continuous compact approximants supported on a>0, and divide by g. Thus equality of *laws* of K(X) implies equality of the old point laws. There is NO assertion that one random scalar draw from σ determines X. The full histogram of the scalar over columns, all at the same root, is essential.

## 3. One frozen physical pulse; complete eigenframe averaging, not postulated independent marks

For clarity write X_{N,s}=Σ_{i,k}δ_{x_i−s+kN}. We prove the strong approximation, for d_BL the bounded-Lipschitz probability metric on C,

  ∫ d_BL(Γ_{N,s},K(X_{N,s})) ds/N → 0 almost surely along N=41^n.       (4)

(a) First truncate the line sensors to |x|≤R and set both histograms to δ_0 when more than L labels occur there; at N>2R at most one translate per circular label is used. Deterministic tail control: for every realized unitary frame, ∑_j W_{ij}/N=1 exactly. Coupling each column's truncated and untruncated reading and integrating s, the average absolute tail error over columns is ≤∫_{|x|>R} (1+|x|)g(x) dx. The iid comparison K(X_{N,s}) has the same expected bound. The set of rejected roots has fraction ≤2R/L by the exact unweighted origin mean count; replacing either law there costs at most two in d_BL. No maximum multiplicity or higher count estimate appears.

(b) For fixed R,L each kept local tuple has ≤L labels, with uniformly bounded complex sensor values c_i=g(x_i)(1+i x_i). For each fixed real-coordinate polynomial P on C, consider

 A_{N,s}=N⁻¹Σ_j P(Σ_i c_i W_{ij}),    a_{N,s}=E_E P(Σ_i c_i E_i).

For every such tuple, uniformly in its positions, eigenbasis, and indices,

                  E_Y |A_{N,s}−a_{N,s}|² ≤ C_{R,L,P}/N.                  (5)

Here are the source and rate details. For at most two distinct columns of a Haar unitary, fixed monomials in N|Y_{ij}|² on fixed distinct rows agree with the corresponding independent Exp moments up to O_d(1/N), including shared rows but not treating the two columns as identical. A derivation avoiding a Weingarten normalization assumption: take the first Haar column u uniform on sphere. Conditionally on u, a second column v is a complex Gaussian in u^⊥ divided by its norm. For b ordered selected row slots (including repeats), its balanced squared moment equals Σ_{π∈S_b}∏_{l=1}^b (I−uu*)_{i_l,i_{π(l)}} / [(N−1)N⋯(N+b−2)]. This follows from expanding complex Gaussian exponential moments (or elementary Gaussian integration) and the independent squared Gamma(N−1) radius. The terms with all δ give ∏_i b_i!, and every remaining term includes at least one pair of u coordinates, with magnitude bounded after averaging against the first-column monomial by C_d/N times its natural N^{-a} scale (Hölder and exact sphere fixed moments). The factor N^b over the denominator is 1+O_b(1/N). The first-column moments are the exact Dirichlet expression N^a∏_i a_i!/[N(N+1)⋯(N+a−1)]. This proves the claimed uniform rate, also for the one-column case. TRACE2011 Eq. (2) is a genuine balanced tensor operator norm comparison with Haar for each fixed degree and any inverse power, not only a distributional limit of one chosen column. Testing it on the basis tensors of *both* columns simultaneously transfers the monomial estimates, with prefactor only N^{a+b}. No increasing-degree design is invoked. For A² the N diagonal column pairs have bounded moments and the N(N−1) off-diagonal pairs differ from independent pairs by O(1/N); the same estimate bounds the bias and gives (5). For a real P use the usual square; for complex polynomials use modulus square. The same proof works for a Haar rather than native frame.

(c) Integrate (5) over s. Summability of 1/N on the 41 tower and Markov/Borel–Cantelli show ∫|A−a|ds/N→0 almost surely simultaneously for each fixed monomial degree and integer R,L; no independence across dimensions. This yields (4) for the truncated histograms. Detail: if their integrated d_BL stays >ε_0, since d_BL≤2 a positive fraction of s has distance >ε_0/2. For every fixed finite list of monomials its discrepancies tend to zero in s-probability by the integrated estimate, so by diagonal extraction choose such bad s_N with discrepancies for an increasing initial monomial list tending to zero. Pad the at-most-L bounded coefficient tuples with zeros and take convergence of that tuple along a subsequence. The corresponding iid comparison laws converge in all moments and are moment determinate, since Σ_i c_i E_i for L bounded has a finite exponential moment for |S| in a fixed neighborhood of zero. The actual empirical laws are tight from their second-moment bound; for each moment the next higher even moment bound makes that order uniformly integrable. Any subsequential weak limit thus has the iid limiting moments and equals that unique law, contradiction to the distance. Rejected roots were identical on both sides. Finally remove the compact and count cutoffs by (a), sending L→∞ for fixed R, then R→∞. This proves (4), a statement about one actual frozen N-column frame; it is not an unjustified simultaneous high-degree or N-dimensional Haar approximation.

(d) The full unmarked arrays are tight vaguely by their exact mean intensity one. If X_N⇒X, then K(X_{N,s})⇒K(X): for a fixed continuity window restrict to finitely many labels and couple their iid marks with the labels sorted at convergent positions; repeated labels add, so coalescing points cause no discontinuity. A stationary finite-intensity weak law puts no points at a preset endpoint a.s. The periodized tail can be removed in integrated expectation by (a), and finite first intensity of the weak law likewise controls its tail. No UI of prelimit counts is needed. Equation (4) then gives the forward claim at any weak subsequence. Conversely if histogram laws converge to the specified target, any subsequential unheated weak limit X must satisfy Law(K(X))=Law(K(P)); by (3)'s injectivity it has exactly law P. The same full-probability event (4) works for all subsequences and targets. This handles weak collapse to a lower-intensity limit rather than silently disallowing it.

## 4. Explicit bounded tests for the actual unheated BGS target

For fixed r and t_j∈Q² use the observable on the ONE histogram σ

   F(σ)=prod_{j=1}^r ∫ exp(i[t_{j1} Re S+t_{j2} Im S])dσ(S).

Allow all r and sign changes in t (conjugates). These bounded continuous tests determine laws on probability measures on C when combined with tightness supplied above: finite lists of characteristic function evaluations live in a compact polydisk and their mixed moments determine their joint law; rational frequencies identify σ. Their Sine₂ values are absolutely convergent integrals. Put

 h_*(x)=prod_j [1−i(t_{j1}+t_{j2}x)g(x)]^(−1)−1,
 K_s(x,y)=sin(π(x−y))/(π(x−y)).

Then E_Sine F(K(X))=Σ_{k≥0}(1/k!)∫ prod_l h_*(x_l) det[K_s(x_l,x_j)]_{l,j≤k} d x_1...d x_k. This is the ordinary multiplicative functional expansion: |h_*| is integrable by the fixed sensor decay, |det|≤1 by positive Gram/Hadamard, giving absolute convergence ≤exp(||h_*||_1). It is therefore an explicit hierarchy of bounded **early-clock physically extractable** observables sufficient and necessary for the complete common-origin Sine₂ law. Weighted prelimit factorial moment equality and the separate canonical J₂ target are NOT inferred from this weak theorem.

**Sharp boundaries and adverse controls.** For ε<1/2, deterministic flat weights in an identical frame on the unit clock and a doubled half-size clock give identical bandlimited lowpass scalars at every origin (all nonzero modes below εN vanish on both), although multiplicities and weak laws differ. Hence it is not legitimate to remove the physical gamma mark fluctuations. Conditional use of the SAME origin in all columns is essential to reconstruct a law of conditional laws, as distinct from the unconditional mixture. Fixed ε can be arbitrarily small, but a stable inverse uniform as ε→0 is not proved: broad normalized sensors b g(bx), b(bx)g(bx) at b↓0 on unit and doubled-clock inputs have the same limits in probability (mean grid quadrature and mark variance O(b)); the old laws remain different. Traces with unknown independent overall phase for different gates are not compatible input. Earlier TRACE434/2011 already reconstructed the weak law from the FULL exponentially weighted point process of one column and all compact test functions; the difference here is the fixed two-bandlimited-coordinate readout, arbitrarily early fixed fractional prefix, and access through rank-one differential spectra plus the same single physical preparation. Ordinary first-return coefficient and full characteristic-ratio inversions are also prior. No assertion that this physical early prefix has passed the Sine tests yet.
