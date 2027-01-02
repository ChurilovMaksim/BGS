# Actual generic-ball quantum variance: sharp logarithmic Fejér scale and exact microscopic missing mass

**Native result and exact frontier.** Keep literal U_N, actual soft aperture C=AW(g_N) of 2aaf71fc with fixed generic center and radial majority profile. Let a=tr_N C and τ_g=lim ∫g²/a∈(1/2,1). For original eigenvectors ψ_j define v_j=⟨ψ_j,Cψ_j⟩−a and quantum variance
    V_N(g)=N^-1 Σ_j |v_j|².
The genuine Green–Kubo variance σ_g²=Σ_{j∈Z}Cov(g,g∘F^j) equals (τ_g+o1)a by 2aaf71fc. For every fixed sufficiently small c>0 and T=floor(c logN), we prove the sharper actual finite average identity
    ||T^-1 Σ_{t=0}^{T−1} U^−t(C−aI)U^t||²_{2,N}
         = (τ_g+o1) a/T.
Thus V_N(g)≤(τ_g+o1)a/T, improving the previous a loglogN/T upper bound to actual sharp classical leading logarithmic scale. A uniform positive gap measure Fejér cap holds at every angular center, and the same variance upper bound holds for every fixed bounded smooth scalar phase tilt exp(iφ C)U, uniformly φ. This does NOT establish the conjectured Heisenberg quantum variance σ_g²/N or its parametric CLT.

## 1. Short quantum autocorrelation and sharp finite average

Write C0=C−aI and exact quantum normalized signed autocorrelation
    R_N(t)=tr_N(C0 U^−t C0 U^t), t∈Z.
It is real and even by Hermiticity and cyclicity. For |t|≤T choose c sufficiently small for actual finite-order Weyl/AW Egorov (fixed smooth kick, exact cat metaplectic covariance; fixed seminorms of g polylog and grow exp(C T)). Then
    R_N(t)=Cov_area(g,g∘F^t)+O(N^-c1)
uniformly t, including t=0 with AW product and trace alias comparison. The exact centered rank a differs from area mean by N^-1+o1, absorbed. The same holds for true phase tilt U_φ=exp(iφC)U, |φ|≤C_0 fixed: for smooth symbol f, exact Duhamel gives ||exp(−iφC)Op(f)exp(iφC)−Op(f)||≤C_0||[C,Op(f)]||, O(N^-1) times finite growing seminorms; hence canonical F unchanged and iterate true unitaries through c logN. No large-time semiclassical assumption.

Actual generic support analysis 2aaf71fc gives Σ_{|t|≥1}|Cov(g,g∘F^t)|=o(a) (not merely cancellation of their sum). Also R_N(0)=(τ_g+o1)a. Consequently Σ_{1≤|t|<T}|R_N(t)|=o(a), since T N^-c1=o(a). Exact square of averaged C0:
    ||T^-1 Σ U^-t C0 U^t||²_{2,N}
       = T^-1 Σ_{|t|<T}(1−|t|/T)R_N(t)
       = (τ_g+o1)a/T.
Taking diagonal in any actual Floquet eigenbasis leaves v_j unchanged under averaging; normalized diagonal Hilbert-Schmidt is bounded by the full norm. Thus V_N upper follows even at possible degeneracy. Same for phase-tilted eigenbasis; actual target still untilted.

## 2. Positive gap measure and exact microscopic variance frontier

Define finite positive spectral measure of the actual adjoint U on vector C0:
    μ_N = N^-1 Σ_{j,l}|⟨ψ_j,C0 ψ_l⟩|² δ_{e^{i(θ_j−θ_l)}}.
Fourier moments equal R_N(t) up to harmless sign. Total mass=(τ_g+o1)a. For actual simple spectrum (as established in maintained algebraic projective pin theorem), μ_N({1})=V_N(g); at degeneracy the atomic mass is the whole block variance, an upper bound for any chosen-basis diagonal variance. For every circle center ω, exact Fejér identity and §1 yield
    ∫ |T^-1 Σ_{t<T} (ze^{−iω})^t|² dμ_N(z)
       = (τ_g+o1)a/T
uniformly ω, because the total offzero *absolute* covariance sum is o(a). Hence each atom ≤(τ_g+o1)a/T and every arc of radius c/T has mass O(a/T) uniformly. If one wants rigorous Heisenberg variance scaling, the desired statement is
    (N/σ_g²) μ_N({1}) → 1,
or a microscopic weighted gap measure estimate plus uniform removal of all distinct-phase contributions near 1:
    lim_{s↓0} limsup_N (N/σ_g²) μ_N({z:0<|arg z|≤s/N})=0.
The latter and convergence of scaled local total spectral measure would identify the atom. The verified Fejér scale T~logN gives neither microscopic bound: its arc mass estimate becomes O(N/logN) after target rescaling.

For emphasis this is not a defect of the Fejér inequality. Positive measure concentrated uniformly on Tth roots of unity has exactly vanishing Fourier moments for 1≤|t|<T and atom exactly 1/T, saturating the logarithmic moment estimate. Thus even *exact* available short spectral decorrelation does not force the atom scale 1/N. This is only an information example for moment data, not a counterexample to the actual model.

## 3. Exact Weyl projector and center-averaged variance

On the ordinary finite torus Weyl orthonormal basis D_k, let Γ be the spectral projection of Ad U at eigenvalue 1. By exact native simple spectrum, rank Γ=N and entries
    Γ_{kl}=N^-1 Σ_j overline{⟨ψ_j,D_kψ_j⟩}⟨ψ_j,D_lψ_j⟩
up to consistent Fourier orientation, Γ_{00}=1, Γ_{k0}=0 (k≠0), Σ_k Γ_{kk}=N. This is the static projector of TRACE1506, not an independence model. For centered soft aperture expand C0=Σ_{k≠0} c_k D_k; then exact V_N(g)=c*Γc.

For centers on the complete native N² physical mesh and translated aperture C_x=W_x C W_x*, exact covariance multiplies c_k by distinct Weyl characters, and finite character orthogonality yields
    (1/N²) Σ_x V_N(g_x)=Σ_{k≠0}|c_k|² Γ_{kk}.
Thus even the center-averaged Heisenberg variance requires actual small-frequency stationary projector intensity of order 1/N with appropriate weights. Trace rank identity gives average Γ diagonal N/N²=1/N over the FULL Weyl square, not over the tiny low frequencies of the physical ball. Existing actual subcoherent annular escape (TRACE1105), low-mode commutant gap (TRACE1096), and static Weyl row atom bound (TRACE1506) give logarithmic or iterlog upper control, not this weighted 1/N estimate. Treating the actual Γ as Haar projection would silently assume the missing eigenbasis universality.

One exact Abel variant:
    tr_N(C0 (I−ρ AdU)^−1 (I−ρ²) (I−ρ AdU^*)^−1 C0)
     = ∫ P_ρ(z)dμ_N(z).
At ρ=e^−s/N it reads the same microscopic weighted gap measure, and stationary contribution is exactly P_ρ(1)V_N(g)∼(2N/s)V_N(g). If target a/N holds, this detector has stationary part O(a/s). Existing positive Abel detector results preserve but do not evaluate this weighted Planck mass. Any bound uniform at ρ=e^−s/N with O(a) would give V_N(g)=O(a/N) for fixed s, but the asymptotic constant requires weighted offdiagonal phase information as well. This is a genuine existing unresolved two-shore echo, not a solved consequence of classical mixing.

## Scope

All actual short autocorrelations now have the correct *total absolute* decorrelation and explicit classical diagonal scale, eliminating the extra logarithmic factor in the aperture variance estimate. The remaining factor N/logN is the quantum stationary low-frequency mass (not an issue of a poor estimate of classical Green–Kubo or the local occupation profile). Neither short Egorov, annular Weyl escape, exact commutant rank, roof Bernoulli correlations nor soft occupation pressure evaluate it. A native Heisenberg weighted gap/commutant estimate is needed for Feingold–Peres scale and the proposed central parametric CLT.
