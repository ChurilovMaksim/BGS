# The half-density prequantum mark is polarized, not anti-Wick: exact bare transfer and critical dilation trace norm; actual run-root normalization barrier

**Scope.** The first two calculations are exact diagnostics for a proposed mechanism of controlling the literal nonlinear insertion shores: the exactly soluble bare linear component and its local polarized critical dilation. They are NOT substituted for the actual fixed nonzero tau dynamics, and no spectral comparison or BGS result is inferred from them. The third statement is an exact root-normalization obstruction for the genuinely actual multiple-insertion shore families, independent of semiclassical approximation. It identifies what a future literal W6 marked-transfer theorem would have to prove rather than assuming it.

## 1. Exact polarized marked transfer for the bare component

Use the unchanged ordinary odd midpoint convention, bare cat L with positive expanding multiplier lambda=3+2sqrt2, zero characteristic, bare M_N, physical Darboux eigenframe e_u,e_s of TRACE765 §B. Here only for the exact soluble bare calculation turn off the kick. Set h=(2pi N)^-1, epsilon=N^-1/2, and for ordinary integer Fourier label k write alpha=k·e_u, beta=k·e_s. The exact Zak/guiding split of the prequantum space from TRACE765 §B gives

  M_{e_k}=W_N(k) tensor B_k,  B_k=exp(epsilon S_k),
  S_k=i sqrt(2pi)(alpha z+i beta partial_z),

and the bare half-density-normalized prequantum evolution is E_N=M_N tensor T, with T psi(z)=psi(z/lambda). (The unweighted horizontal bare pullback has lambda^-1/2 times this dilation; the real half-density weight multiplies it by sqrt(lambda).) The calibrated guiding scalar is the same bare M_N. On the anisotropic packet realization the bare outer transverse ground has right vector 1, left evaluation delta_0, and eigenvalue 1. This follows directly by dilation and its fixed evaluation, in the bare rank-one splitting of TRACE765. The opposite stable/unstable orientation exchanges left/right ordering; below retain this convention.

Let c=sqrt(2pi). Since [i epsilon c alpha z,-epsilon c beta partial_z]=i epsilon² c² alpha beta is scalar, the central BCH identity gives the exact displacement

  (B_k psi)(z)=exp(i epsilon c alpha z-i pi alpha beta/N) psi(z-epsilon c beta).

Hence its outer-band projected mark is

  delta_0(B_k 1)=exp(-i pi alpha beta/N),                                (1)

of absolute value ONE for every ordinary label k, including high frequencies. This is not the isotropic coherent-state overlap exp(-pi|k|²/(2N)). The bare outer projection is nonorthogonal (constant/evaluation), and applying an orthogonal coherent Gaussian overlap in its place would be a different model.

In fact there is an exact all-clock expression. For m>=1 let Lambda=lambda^m. The transverse operator T^m B_k acts by

  psi(z) -> exp(i epsilon c alpha z/Lambda-i pi alpha beta/N)
                    psi(z/Lambda-epsilon c beta).

Its regularized flat trace is obtained at the unique fixed point z_*=-epsilon c beta/(1-Lambda^-1) of the real argument map, with reciprocal Jacobian (1-Lambda^-1)^-1. Thus

  Tr_flat(T^m B_k)=(1-Lambda^-1)^-1
              exp[-i pi alpha beta/N · (1+Lambda^-1)/(1-Lambda^-1)].      (2)

One may use the same fixed-N heat regularization of the packet trace as in TRACE765 §G: a smooth approximate identity transverse to the affine graph yields the reciprocal absolute Jacobian and the phase at the fixed point. At each fixed N,k,m the displacement is bounded on the packet realization, and the nuclear dilation composition admits that regularized trace; there is no need to estimate the heat regularization uniformly in k. The scalar in (2) also follows directly by integrating the real delta kernel delta(z-z/Lambda+epsilon c beta). Consequently the bare marked prequantum trace has guiding factor Tr(M_N^m W_N(k)) times precisely (2), without AW smoothing.

In the true bare fixed-point action formula its half-density prequantum scalar weight is sqrt(Lambda)/|det(I-L^m)| = Lambda^-1/2/(1-Lambda^-1)^2, whereas the exact bare Gaussian/metaplectic physical scalar has amplitude 1/sqrt(|det(I-L^m)|)=Lambda^-1/2/(1-Lambda^-1). The actions and characteristic scalar are the same calibrated ones. Thus multiplying this bare marked flat trace by 1-Lambda^-1 removes exactly the extra denominator of the flat prequantum trace. In particular with a single Fourier character evaluated at the genuine bare fixed points, the physical-weighted **bare marked orbit sum** equals the pure phase in the numerator of (2) times Tr(M_N^m W_N(k)). This statement concerns the bare model only, not a transfer of an exact classical mark to the nonlinear physical U_N. The equivalent trace-side statement already establishes the key obstruction without using bare physical weight conventions.

For m asymp N and labels bounded polynomially in N, the difference between the phases in (1) and (2) is exponentially small, since it is at most C |alpha beta| Lambda^-1 /N. Thus the bare outer-band transfer of these oscillatory marks is a unit-modulus ordering multiplier on ordinary Weyl characters, not Gaussian suppression, even at |k|~N. In the adapted Darboux coordinates q=u,p=s, ordinary left quantization of a Fourier character is e^(2pi i alpha Q)e^(2pi i beta P); its Weyl counterpart differs by e^(-i pi alpha beta/N) by the same scalar commutator [Q,P]=ih. This identifies the bare projected mark as a polarized/ordered quantization. It is not generic AW quantization at critical aperture width.

## 2. Critical dilation marker has true order-one trace norm in the correct flat polarization

For clarity this local planar calculation uses canonical flat symplectic coordinates u,s, fixed smooth compactly supported real apertures chi_u,chi_s on R, and the *appropriate left quantization* Op^L_h. Define

  b_r(u,s)=lambda^(-r/2) chi_u(u) chi_s(s) exp(i(lambda^-r-1)us/h),
  (Op^L_h(b)f)(u)=(2pi h)^-1 integral exp(i(u-v)s/h) b(u,s) f(v) dv ds .

The local phase sign in a true physical chart depends on the connection orientation; the opposite choice is accompanied by the opposite polarization, not by using AW. The amplitude and phase displayed here are precisely of the flat dilation form. Inserting b_r gives an exact operator identity on the Schwartz core, extending by boundedness:

  Op^L_h(b_r)=M_{chi_u} D_r chi_s(hD),   D_r f(u)=lambda^(-r/2) f(lambda^-r u),   D=-i partial_u .

The phase combines to exp(i(lambda^-r u-v)s/h), so the identity is exact by Fourier inversion. D_r is unitary by the change of variables. In particular with apertures omitted the oscillatory symbol lambda^-r/2 exp(i(lambda^-r-1)us/h) quantizes to a unitary despite its small scalar amplitude. This is a concrete obstruction to bounding a polarized high-frequency mark in operator norm just by its scalar sup, as positive AW would permit.

With apertures present, M_{chi_u}D_r=D_r M_{chi_u(lambda^r ·)}, and therefore

  ||Op^L_h(b_r)||_1=||M_{chi_u(lambda^r ·)} chi_s(hD)||_1 .

Rescale u=h x by a unitary L² scaling. The right side becomes ||M_{chi_u(t x)} chi_s(D_x)||_1 with t=h lambda^r. At the critical r=ceil(log_lambda N)+b, t is in a fixed positive compact interval, so this trace norm is O(1), uniformly in dimension. Here is a direct trace-class proof, not a Weyl-law heuristic at the critical area. Put w(x)=(1+x²)^-1, f_t(x)=chi_u(t x). Factor on Schwartz functions

  M_{f_t} chi_s(D)= [M_{f_t}(1+D²)^-1 M_{w^-1}] [M_w(1+D²)chi_s(D)].     (3)

The first bracket has kernel f_t(x) R(x-y) w(y)^-1, where the resolvent convolution kernel R is a fixed exponentially decaying multiple of exp(-|x-y|). Because x stays in a uniformly bounded support and y carries only a quadratic weight, this kernel has uniformly bounded Hilbert-Schmidt norm. The second bracket has HS norm proportional to ||w||_2 ||(1+xi²)chi_s(xi)||_2, finite and fixed by Plancherel. Their product is trace class with uniformly bounded norm by the trace-ideal inequality, and equality (3) extends from the dense core. In particular the correct-polarization critical localized flat dilation has order-one effective trace norm, although neither an isotropic collapsed AW mark nor a low-order Weyl/AW replacement identifies it at this scale.

This calculation suggests the right kind of microlocal estimate for the actual phase, but is NOT such an estimate yet. In the literal nonlinear local chart with true density q_p, the area action has exact mixed-coordinate form

  Delta_r(u,s)=±[S_p(u,s)-S_p(u/lambda_p^r,s)],
  S_p(u,s)=integral_0^u integral_0^s q_p(v,t) dt dv .

Moreover the physical unstable relative amplitude simplifies by the exact frame telescope of TRACE1139 §1 (same argument with r consecutive fixed-point dates):

  a_r(x)=sqrt(q_p(u/lambda_p^r,s)/q_p(u,s)).                              (4)

Indeed its middle unstable-frame product telescopes from A_p(y_r) to A_p(z_r), with factor lambda_p^r; incoming/outgoing source-frame tails give A_x(y_r) and 1/A_x(z_r); the overlap has separated coordinates f(u),g(s), with q_p(u,s)=f'(u)g'(s) since the source-centered axis density is one. Their ratio is q_p(u,s)/q_p(u/lambda_p^r,s), as in TRACE1139's one-date proof. The closed-orbit choice of unstable metric coboundary cancels on the relative infinite splice by the decaying tails. This recovers exp(-D_r/2) in the preceding multiple-insertion theorem and is uniformly C^(3/4) in the fixed chart (TRACE1141). Under q_p(0,s)=1 its limit is q_p(u,s)^(-1/2). Thus the critical physical rapid phase and this density ratio are genuinely of polarized mixed-generating-function/Van-Vleck type, not a positive collapsed indicator. But q_p is not asserted flat, and the true nonlinear transfer outer projection at these ordinary high frequencies cannot be inferred just by replacing q_p by one: O(1) area variation is O(N) phase. Similarly the exact corrected prequantum band comparison TRACE765 at O(N^-2) does not by itself identify the literal exact W6 marked trace for this rough fast marker. The standard transverse packet mark norm at |k|~N is of order upper bound exp(C|k|/sqrt N)=exp(O(sqrt N)), so an ordinary small outer-band perturbation estimate gives no usable marked norm from that bound alone. A nonlinear polarized projection and an actual marked W6-to-quantum trace theorem are missing.

## 3. Exact normalization barrier even if a literal order-one chronological mark bound is proved

For the true fixed-k insertion family, let Gamma_m be its set of actual geometric primitive targets of full period m. Its signed contribution to the UNMARKED physical trace is

  p_m^shore=m sum_{gamma in Gamma_m} beta_gamma,

because each geometric primitive has exactly m roots in the trace formula. A geometric run-start marker that is 1 exactly at its k intrinsic insertion runs (and zero elsewhere) instead reads the true signed orbit subtotal

  R_m^mark=k sum_{gamma in Gamma_m} beta_gamma .                         (5)

This uses the actual deterministic intrinsic run-start count in the genuinely recovered target of fixed-k multiple insertion, and precisely the same full W6 monodromy beta per root. There may be further source-global eligibility filters required to isolate precisely Gamma_m; assume the most favorable hypothetical transfer handles all of them. Even if it establishes a genuine quantum chronological marked operator and trace estimate |R_m^mark|<=C for every Heisenberg clock (for instance by a correct critical rank/trace-norm estimate), (5) gives only

  |p_m^shore/N|<=C m/(kN)=O_k(1),
  N^-2 sum_m w(m/N)|p_m^shore|² <= O_k(N).

This is not a Planck-scale pair bound or even a vanishing shore energy. More generally, if |R_m^mark|<=epsilon_N uniformly on the band, the normalized complete shore energy is <=C_k N epsilon_N². Thus bounded shore energy needs epsilon_N=O(N^-1/2) from such a bound, and vanishing shore energy needs o(N^-1/2). To delete its interference with the whole actual trace via Cauchy and the presently known V_N=O(N/log N), one needs the stronger N epsilon_N²=o(log N/N), i.e. epsilon_N=o(sqrt(log N)/N). These are sufficient target scales for the respective norm argument, not claims that exact phases never permit deletion at weaker individual norms.

Cyclically averaging a root mark gives k/m at each root of these targets and preserves the same marked trace; summing all cyclic shifts multiplies its trace and norm budget by m, exactly restoring the root factor. Thus rank O(1) of a correctly squeezed critical run effect, even if true and even if an exact physical transfer is proved, cannot on its own remove the normalization cost. Crucially this issue is independent of the failure of isotropic AW approximation: it remains after solving the quantization ordering and critical trace-norm problem. A useful global result would additionally control the marked quantum trace over Heisenberg times at scale N^-1/2 (or the weighted L²/cross correlation equivalent), e.g. through actual spectral diagonal weights and phase coherences, and handle the source-global eligibility filters. Neither operator rank alone, positive area pressure, nor the bare polarized model supplies this on the literal nonlinear map. No evaluation of J2 or BGS is claimed.
