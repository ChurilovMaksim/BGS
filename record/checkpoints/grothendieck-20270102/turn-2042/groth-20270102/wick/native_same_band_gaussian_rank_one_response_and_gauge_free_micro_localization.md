# Actual same-band physical Gaussian rank-one response at detector scale

This companion to Half's fixed-origin q-port and broad aperture QE sources distinguishes a random rank-one pulse drawn from a broad physical aperture from the deterministic broad pulse itself. It proves an actual microscopic local response comparison at the normalized rank-one detector scale (no lost factor aN). The surviving scalar fields are intrinsic to the fixed spectrum; this is not their stationarity or cancellation.

## 1. Actual relative aperture compression

Let P=P_N be the admitted native positive AW aperture with a=Tr P/N, ||P||op≤C, aN→∞, and the actual known short-time relative QE

    P_T=T^-1 Σ_(t=0)^(T−1) U^-t P U^t,
    ||P_T−aI||_(2,N)≤aη_N, η_N→0, T=o(N).

Define Π_Θ onto the exact microscopic angular window dist(θ_i,Θ)≤L/N, fixed L, and let C_Θ=Π_Θ P Π_Θ/a, J_Θ=Π_Θ. In the U eigenbasis, |D_T(θ_i−θ_j)|≥1−2LT/N on that window; integrating their joint window inclusion over uniform Θ gives the exact consequence

    E_Θ ||C_Θ−J_Θ||HS² ≤ C L η_N².                            (1)

This is the actual broad compression premise proved in the maintained Half source; the same proof works with arbitrary multiplicities. There is no assumption of independent absolute origin or of pair count UI. One may average the aperture over physical Weyl center translations if the verified relative QE rate is uniform, or mean-square over those centers; no such uniformity is silently assumed. Fix any common-origin good event Ω on which rank Π_Θ≤K and the specified normalized target satisfies |m_w|≤C_0. Ω need not be invariant by shifts or independent of the aperture.

## 2. Microscopic random rank-one detector, exact second-order response

Draw a complex Gaussian direction x with covariance P/(aN), on the actual physical aperture (equivalently x=P^1/2 g/sqrt(aN) with standard independent complex Gaussians g). It is not necessarily a unit vector; its mean squared norm is one and variance of squared norm is Tr P²/(a²N²)≤C/(aN). A rank-one pulse exp((−ε+iφ)xx*) is passive for ε≥0 without needing unit norm. Let b_i be any commuting spectral multiplier supported on Π_Θ with ||b_i||op≤C_i (possibly Hermitian, real or complex). Put B_i=N b_i. The exact conditional Gaussian identities are

    E_x x*B_i x = Tr(C_Θ b_i),
    E_x[(x*B_i x)(x*B_j x)] = Tr(C_Θ b_i)Tr(C_Θ b_j)+Tr(C_Θ b_i C_Θ b_j).    (2)

For the fully isotropic Gaussian covariance I/N the corresponding right sides have C_Θ replaced by J_Θ, i.e. Tr b_i and Tr b_i Tr b_j+Tr(b_i b_j). With E=C_Θ−J_Θ, expansion and Cauchy on the rank-K good event bound the difference of the quadratic responses in (2) by C_(K,i,j)(||E||HS+||E||HS²). Thus (1) proves

    E_Θ 1_Ω | E_x[(x*B_i x)(x*B_j x)]−Tr b_i Tr b_j−Tr(b_i b_j)|
           =O_(L,K,i,j)(η_N+η_N²)=o(1).                         (3)

The bound holds for every prescribed bounded multiplier on Ω, including the imaginary or real part paired against the actual target m_w there. It is an actual response comparison at normalized rank-one detector scale, not a fourth-moment premise on native eigenvectors. The joined one-cycle Tr(b_i b_j) is retained explicitly. In particular with B_i=B_j equal to the compressed ordinary B_z=zU(I−zU)^−1 (norm O(N) at fixed positive microscopic height), (3) compares the true quadratic-in-rank-one pulse term of the fixed-origin logdet response. The normalization is exactly that of the local field m_z and no effective aperture rank is lost. For the literal physical pulse restricted to the spectral window, take y=Π_Θ x: the untruncated B_z paired with y gives exactly these compressed terms. This window projection is an analytical spectral localization of the probe, not asserted to be a purely phase-space operation on the unprojected pulse.

The same-site term for the unprojected direction satisfies the exact Gaussian formula

    E_x [||x||² x*B_i x]=Tr(C_Θ b_i)+Tr(P² B_i)/(a²N²).

Since P²≤||P||P and b_i is diagonal in the U eigenbasis, the magnitude of the final term is at most (||P||/(aN))Tr(C_Θ |b_i|). On Ω, (1) and rank K bound its average by O((aN)^−1)(1+η_N). Hence the same-site term agrees with Tr b_i up to O(η_N+(aN)^−1) in the averaged normalized response. For the *projected* direction y, the same-site term is the exact Gaussian product with ||y||², hence has an extra N^-1 factor: E||y||² y*B_i y = (Tr C_Θ Tr(C_Θ b_i)+Tr(C_Θ² b_i))/N; it is O(1/N)(1+η_N+η_N²) on Ω. One must distinguish these two normalizations; no same-site term of a projected port is identified with that of an unprojected port. Both are explicitly controlled.

Thus rank-one Gaussian directions drawn from a broad physical aperture do not suffer the loss of factor aN in the deterministic broad-pulse quadratic estimate. Their correct local second-moment response is precisely the scalar quadratic plus joined term, not zero. After subtracting the explicit single-cycle terms in the fixed-origin detector, what remains is the actual scalar product of the microscopic eigenphase fields. No signed bound on that quantity follows from (3).

## 3. Coupling of complete finite bounded rank-one probe tests

Conditionally on Θ, on the window one may couple sqrt(N)Πx=C_Θ^1/2 ξ and the isotropic reference ξ in the same eigenspace using a standard complex Gaussian ξ of dimension rank Π. For λ≥0, (sqrt λ−1)²≤|λ−1|. On Ω,

    E_ξ ||sqrt(N)Πx−ξ||² ≤ ||C_Θ−J_Θ||_1 ≤ sqrt(K)||C_Θ−J_Θ||HS.

Consequently the averaged squared coupling cost is O_(L,K)(η_N). For any bounded Lipschitz function of finitely many local quadratic forms x*B_i x, truncating to the event where the two coupled scaled norms are at most R gives a Lipschitz error O_R(η_N^1/2); the complement is O_K(R^-2) by the uniform mean squared norms averaged on Ω. Then take N→∞ and R→∞. This yields actual same-band local Gaussian probe equivalence for bounded continuous finite tests (via compact approximation), all fixed orders, at arbitrary good events. It does NOT furnish unbounded higher polynomial moments from only second-order relative QE: for those, retain a norm/response cutoff or prove stronger native covariance moment estimates. No independent Haar spectral process is introduced; only the conditional pulse vector is compared.

## 4. Gauge-invariant local fields need only microscopic spectral windows

For z=e^{-s/N}e^{-i(Θ+u/N)}, fixed s>0,u real, set B_z as above. Write the real centered Poisson kernel R_z=Re(B_z+I/2) and the imaginary kernel I_z=Im B_z. For s,t in fixed positive compact height interval and u,v bounded, elementary circle differentiation gives, at dist(θ,Θ)>L/N with L above a fixed bound on offsets,

    |R_z(θ)| ≤ C N/(1+N dist(θ,Θ))²,
    |I_z(θ)−I_w(θ)| ≤ C N/(1+N dist(θ,Θ))².

The first follows from (1−r²)/(2|1−r e^(iθ)|²); the second follows integrating in the height/offset parameter along the fixed compact path, since the resolvent derivative is O(N^-1)/|1−r e^(iθ)|². These bounds hold pointwise on the actual finite spectrum. For any deterministic U, uniform common-origin integration gives the exact intensity upper bound

    E_Θ (N^-1 Σ_(i:dist(θ_i,Θ)>L/N) |kernel(θ_i)|) ≤ C/L.        (4)

No local pair UI is needed: integrate each of the N individual eigenphase kernels over a translated full circle. In particular normalized scalar traces of R_z and every I_z−I_w can be truncated to their exact Π_Θ window in L¹ uniformly in N. The corresponding truncated b_i=Π kernel Π/N obey uniformly bounded op norms, so (2)–(3) apply to their true local physical Gaussian quadratic responses. For finite bounded Lipschitz tests of these local field values the tail error is O(1/L) by (4). On a compact good event, polynomial test errors can be controlled by clipping the truncated field coordinates to a larger compact set: on the event that the total tail is ≤ε the unmodified coordinates are compact and polynomial Lipschitz, while its complement has probability O(1/(Lε)). No bound on unclipped higher polynomial tails is asserted. The rank cutoff probability can be made small at fixed L by the exact mean window count L/π, then K→∞. Thus all these gauge-invariant local field probes admit a genuine microscopic-window formulation before any angular cutoff, unlike the slow mesoscopic gap filter for the absolute imaginary field. The latter is not covered: its bare imaginary kernel has a 1/dist tail, and the absolute gauge needs a distinct argument.

This exhibits an actual native microscopic rank-one response comparison for gauge-invariant local fields without the broad-pulse rank loss. It can be inserted into a criterion that independently controls such a physically prepared rank-one probe's signed response or stationarity. It does not derive stationarity of the actual frozen U under these pulses; nor does it substitute the deterministic broad aperture response for their fluctuation response. The numerical value of the remaining intrinsic same-band signed scalar and J2 remains open.

## 5. Stronger actual full physical response: no spectral projection, no quadratic tail UI

For the integrable gauge-invariant kernels of §4 the microscopic projection can in fact be removed even from the averaged quadratic Gaussian detector, not merely from bounded tests. Let b_i=B_i/N now be the FULL spectral multipliers from those kernels, and choose a common positive envelope q_l(Θ)=C/(1+(N dist(θ_l,Θ))²) for all their eigenvalues in absolute value (bounded fixed offsets absorbed into C). For each eigenphase, ∫ q_l dΘ≤C'/N. Assume Ω includes a fixed good bound Q(Θ)=Σ_l q_l(Θ)≤C_1. This is equivalent up to fixed constants to bounding one reference centered Poisson scalar trace, since the finite circle Poisson kernel at a fixed positive height divided by N is comparable to this q profile. Such a cutoff causes no additional spectral-rank assumption and is among the usual gauge-invariant local field compact controls.

Set E=P/a−I, E_T=P_T/a−I. In the U eigenbasis, E_T,ij is E_ij multiplied by the mean time phase D_T(θ_i−θ_j). In particular Σ_l |E_ll|²≤Nη_N² exactly. Then for each full b on Ω,

    |Tr(E b)|² ≤ Q Σ_l |E_ll|² q_l,
    E_Θ 1_Ω |Tr(E b)|² ≤ C η_N².                              (5)

Since |Tr b|≤Q on Ω, the product of first moments in the Gaussian Wick identity differs from Tr b_i Tr b_j by O(η_N+η_N²) in averaged absolute value there. For the connected trace term, expand

    Tr((I+E)b_i(I+E)b_j)−Tr(b_i b_j)
           = Tr(E b_i b_j)+Tr(b_i E b_j)+Tr(E b_i E b_j).

The first two diagonal traces have averaged absolute bound O(η_N) by (5) or by ∫ q_l≤C/N. For the last term use |Tr(E b_i E b_j)|≤Σ_(l,h)|E_lh|² q_l q_h. Split the exact angular gap into dist(θ_l,θ_h)≤1/(2T) and its complement. On the first region |D_T|≥1/2, so the exact relative QE norm and ∫q_lq_h≤C/N give an integrated bound Cη_N². On the other region at least one of the distances to Θ is at least 1/(4T). Hence q_l q_h≤C(T/N)^2(q_l+q_h) and its integral is at most CT²/N³. The true broad aperture bound supplies

    ||E||HS²=Tr(P²)/a²−N ≤ C N/a,

so the entire far region contributes O(T²/(aN²)). No high-frequency Egorov or microscopic count UI is used in this estimate. Under the actual short T=O(log N) and aN→∞, the far error tends to zero.

The full unprojected actual physical Gaussian x has the exact Wick formula (2) with C=P/a and b_i full. Combining the estimates yields

    E_Θ 1_Ω | E_x[(x*B_i x)(x*B_j x)]−Tr b_i Tr b_j−Tr(b_i b_j)|
          ≤ C_(Ω,i,j)[η_N+η_N²+T²/(aN²)]=o(1).                (6)

There is no spectral projector in (6) and no local covariance cutoff. The same-site identity for ||x||² x*B_i x has error O(η_N+1/(aN)) averaged on Ω, since the positive P² bound in §2 and ∫q_l≤C/N give ∫Tr((P/a)|b_i|)≤C. The true unprojected Gaussian rank-one pulse can therefore be used in (6). Its linear probe x*B_i x is a finite linear combination of the actual first logdet directional derivatives at the chosen z values, their complex conjugates, and the known norm term for the real centered Poisson field. Their quadratic products are physical signed two-direction response probes. In general they are not asserted to be the second derivative of ONE analytic logdet at only one z: cross-height and conjugate terms are separate true directional products.

For arbitrary bounded probe tests the projection-free extension is even simpler: by positivity of the covariance and exact origin integration,

    E_(Θ,x) |x*(B_i−Π_Θ B_i Π_Θ)x|
       ≤ (aN)^−1 Σ_l P_ll ∫_(dist>L/N) |B_i(θ_l)| dΘ ≤ C/L.

The same bound for the isotropic reference is identical. Thus the bounded local Gaussian coupling of §3 extends to the actual FULL physical x on these gauge-free fields. A compact continuous probe test is handled by truncating the coordinate values and approximating uniformly there, with the tails controlled by the preceding L¹ bounds and the analogous full first-moment intensity bounds. This extension also retains arbitrary original common-origin good-event multipliers. It does not extend (6) to the nonintegrable absolute imaginary kernel or to arbitrary unbounded high-order response products without additional estimates.

Formula (6) is a native short-QE phase/absorption second-response evaluation at the exact fluctuation scale for a physically prepared Gaussian rank-one direction. It identifies the remaining response with the intrinsic same-band spectral scalar, not with zero; actual spectral stationarity/cancellation remains a separate input.

## 6. Actual first-order native phase stationarity (not second order)

There is also a genuine signed infinitesimal stationarity result for the physical Gaussian directions, at first rather than second order. Let U_φ=exp(iφ xx*)U for x drawn from P/(aN) as above. Take the normalized local spectral coordinates m_j(U,Θ)=N^-1 Tr K_(j,Θ)(U) where K is any one of the real or imaginary Herglotz coordinate kernels at fixed positive microscopic heights/offsets (or their finite real linear combinations). Here even the absolute imaginary coordinate is allowed: its bare tail is not integrable, but its angular derivative satisfies

    |∂_θ K_(j,Θ)(e^(iθ))| ≤ C_j N²/(1+(N dist(θ,Θ))²).

This follows from the same resolvent derivative estimate, now without the N^-1 microscopic parameter factor. Let F be a fixed C¹ real function of finitely many real coordinates m_j with globally bounded gradient (in particular a bounded smooth compact field test). Trace differentiation of the smooth spectral functions at φ=0 gives

    ∂_φ m_j(U_φ,Θ)|0 = N^-1 Σ_l |<ψ_l,x>|² ∂_θ K_(j,Θ)(e^(iθ_l)).

This formula needs no simple spectrum: expand the smooth analytic circle kernel in its Fourier series and differentiate the cyclic trace, or choose any orthonormal eigenbasis and take the trace of the directional functional derivative. Conditional expectation in x replaces |<ψ_l,x>|² by P_ll/(aN)=(1+E_ll)/N. The uniform part of that expected field derivative is exactly −N^-1 ∂_Θ m_j(U,Θ), since each kernel is a function of θ−Θ with a fixed offset. For the residual, Σ_l |E_ll|²≤Nη_N² by actual QE and the preceding derivative bound give

    E_Θ | E_x[∂_φ m_j(U_φ,Θ)|0] + N^-1 ∂_Θ m_j(U,Θ) |
       ≤ C_j N^-1 Σ_l |E_ll| ≤ C_j η_N.

Chain rule for F at the fixed unperturbed spectrum, bounded gradient, and full-circle origin integration then give the actual signed statement

    | E_(Θ,x) [∂_φ F(m_1(U_φ,Θ),...,m_d(U_φ,Θ))|0] |≤C_F η_N→0.     (7)

The global shift part integrates to zero exactly by periodicity of the **whole** test F. Differentiation for each finite N and Gaussian expectation is justified by finite analytic kernels and finite E||x||². An arbitrary external nondifferentiated good-event multiplier would leave the global-shift boundary term; (7) permits a smooth compact cutoff as part of the complete F, not a tacit removal of that term. This is actual native first-order phase stationarity with respect to the physically prepared rank-one probe and the fixed common origin, independent of microscopic pair UI. It is not a finite-angle stationarity law, not a uniform-in-N Taylor remainder for nonzero φ, and not the second-order or reflection generator condition needed for universality. The latter remains open.
