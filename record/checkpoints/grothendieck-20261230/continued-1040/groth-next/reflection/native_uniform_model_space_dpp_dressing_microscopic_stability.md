# Uniform microscopic stability under Hardy model-space determinantal dressing of an arbitrary circular spectrum

For the unaltered actual native spectrum (or any N-label circular spectrum, with repetitions), form the genuine ordinary finite Blaschke B_{N,a}(z) of degree N at r=e^{-a/N}, a>0, as in the positive interior-ratio criterion. This note distinguishes the auxiliary determinantal process defined by its Hardy model space from the original point spectrum. We prove that the auxiliary process, after reflection and the same common uniform origin, approximates the original weak local point law uniformly as a↓0, with no count integrability, minimal gap or spectral simplicity. This does not assert a determinantal law for the native point process itself at any fixed width and introduces no surrogate into the original BGS statement.

On the circle of unfolded length N, let \(\mathcal Y^a_N\) be the auxiliary N-point projection DPP given by the reflected boundary values of the rank-N Hardy model space H²⊖B_{N,a}H². In unreflected coordinate x its kernel relative to unfolded Lebesgue measure is
\[
K_{N,a}(x,y)=\frac{1-B_{N,a}(e(x/N))\overline{B_{N,a}(e(y/N))}}
 {N(1-e((x-y)/N))}.
\]
This is the actual finite model-space projection (standard reproducing-kernel subtraction; independent of any generator basis). Continuous diagonal limit is \(K_{N,a}(x,x)=N^{-1}\phi_N'(x/N)\), where φ_N is the phase lift in turns. Reflect x→−x, then translate by the same uniform unfolded origin as the original eigenpoint process Ξ_N. The conditional kernel K^X in that reflected shifted coordinate has diagonal exactly the positive periodized Poisson convolution \((c_a*\Xi_N)(x)\) with circumference understood. Conditional on the fixed spectrum and origin, sample the projection DPP from K^X; the auxiliary noise is solely a comparison tool, not a randomization of the physical map. If eigenvalues repeat, the model space still has degree N and the same reproducing kernel, with derivatives at repeated Blaschke zeros; no inverse Vandermonde is needed.

**Theorem.** For any fixed bounded interval I of unfolded length L>0, any N≥2L+2 and 0<a≤1,
\[
  \mathbb E_{X,\mathcal Y}\big|\mathcal Y_N^a(I)-\Xi_N(I)\big|
  \le C\left(\sqrt{a[1+\log(1+L/a)]}
                       +a[1+\log(1+L/a)]\right).                  \tag{1}
\]
C is an absolute constant, independent of spectrum, L, N and a in the stated range. For finitely many fixed intervals, the probability of any count mismatch is bounded by the sum of these errors. In particular for every sequence a_N↓0, even arbitrarily small relative to N, the original point laws and the auxiliary common-origin determinantal dressing have identical weak subsequential limits. Conversely weak convergence of these auxiliary laws at a_N↓0 implies the same weak law for the original spectrum. A further sufficient route is to approximate Sine₂ in the iterated limit N→∞ then a↓0 by the auxiliary point laws. We do not show such convergence for the actual native map.

**Exact defect structure.** Conditional mean and variance in (1) come from the positive periodized Poisson convolution and the ordinary positive Blaschke degree probability (not from any factorial UI). In particular 
\[
\mathbb E_X\operatorname{Var}(\mathcal Y_N^a(I)|X)
 \le C a[1+\log(1+L/a)] .                                      \tag{2}
\]
The actual finite degree probability \(\mu_{N,a}=\sum_{k\ge0}|\beta_k|^2\delta_{k/N}\) is supported on [0,∞), has mean one and exact mass e^-2a at zero before any limiting operation. Those universal facts are sufficient for (1)–(2).

## Proof
The finite projection model-space formula follows as in the prior native Schur occupation theorem: multiplication by finite inner B is isometric on H², and reproducing kernel of its invariant range is B(z)bar B(w)/(1-z bar w); subtract from ordinary H² kernel and restrict to the continuous boundary (finite degree and all poles strictly outside unit disk). Normalize the measure by N, then reflect and rotate. Diagonal by limit of difference quotient is degree phase derivative per unit unfolded length, equal to positive Poisson convolution by exact finite periodization of the earlier Fourier criterion. 

Let \(M_X=\mathbb E(\mathcal Y(I)|X)=\int_I(c_a*\Xi_N)(x)dx\). With periodization and the same common origin, exact finite intensity one gives
\[
\mathbb E_X |M_X-\Xi_N(I)|
 \le \int_{\mathbb R} c_a(h) \|1_I(\cdot+h)-1_I\|_{L^1(\mathbb T_N)}dh
 \le 2\int_{\mathbb R} c_a(h)\min(L,|h|)dh .
\]
Here indicator translation difference of an arc length L≤N/2 is at most twice its length or twice the translation length, even for large h modulo N. Direct integration of \(c_a(h)=2a/(a^2+4\pi^2h^2)\) on regimes |h|≤a, a≤|h|≤L, |h|≥L (when L<a use the combined bound by the minimum) gives ≤C a[1+log(1+L/a)]. This expectation estimate is uniform over all deterministic spectra, including multiplicity. Random input spectra are also allowed by conditioning; no need to identify an exact random input law.

For fixed X, by projection DPP variance formula
\[
 \operatorname{Var}(\mathcal Y(I)|X)=\int_I\int_{I^c}|K^X(x,y)|^2 dxdy .
\]
Proof: one-, two-point determinantal correlations give \(\int_I K^X(x,x)dx-\int_{I^2}|K^X(x,y)|²\), equal to displayed expression because projection squares to itself. For difference h modulo N use its representative |h|≤N/2. By common-origin averaging, Parseval and the earlier exact ordinary degree correlation,
\[
 \mathbb E_X|K^X(x,x+h)|^2
  =\frac{2[1-\Re\Phi_{N,a}(h)]}{N²|1-e(h/N)|²},\quad
 \Phi_{N,a}(h)=\int e(h y)\mu_{N,a}(dy)
\]
with possible conjugation of Φ after reflection having no effect on the real part. Since μ positive probability on nonnegative degrees with mean one, \(1-\Re\Phi(h)≤|1-\Phi(h)|≤2\pi|h|\). Its finite exact zero atom is e^-2a, so also \(1-\Re\Phi(h)≤2(1-e^{-2a})≤4a\). The chord inequality \(N|1-e(h/N)|≥4|h|\) gives
\[
 \mathbb E_X|K^X(x,x+h)|²\le C \frac{\min(a,|h|)}{h²},\qquad 0<|h|≤N/2.
\]
There is no loss near h=0 because the measure of pairs across the interval boundary with displacement h is at most min(L,|h|). Integrating this bound over h yields
\[
 \mathbb E_X\operatorname{Var}(\mathcal Y(I)|X)\le
 C\int_0^{N/2}\frac{\min(a,h)\min(L,h)}{h²} dh\le C a[1+\log(1+L/a)].
\]
When L≥a, the three pieces give a, a log(L/a), at most a. When L<a, they give L, L log(a/L), at most L, which is at most C a. This proves (2). Conditional Jensen and ordinary Cauchy–Schwarz imply E|Y(I)−M_X|≤sqrt(E Var), and the earlier mean bound proves (1).

Both actual and auxiliary common-origin laws have exact intensity one: for the latter this follows by integrating the Poisson-smoothed intensity, or by stationarity and its exactly N labels. They are tight by expected compact counts. The mismatch bounds identify finite interval counts at all fixed rational endpoints whenever passing to subsequential vague limits (stationarity plus finite limiting intensity ensures no atoms at endpoints). Therefore their weak limits coincide whenever the bound tends zero. A finite list mismatch union bound yields the iterated approximation criterion as well. This proof neither takes a derivative of a weak limit nor assumes independent labels in the original spectrum.

**Boundary and attribution.** The underlying Hardy projection and finite DPP variance identity are standard, also used in the existing Schur Cauchy–Blaschke occupation theorem. The new uniform same-origin microscopic comparison uses the exact zero Fourier mass e^-2a and exact mean to control a continuous determinantal dressing for arbitrary deterministic input, including extreme cluster spectra. The auxiliary common-origin law is generally a mixture of determinantal laws, not a translation-invariant convolution DPP; neither its microscopic convergence nor that of the physical spectrum is proved here. No claim for J₂ or an unbounded statistic follows from (1).
