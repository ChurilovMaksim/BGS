# Signed hard contact guard at polynomial stationary-radius width

Companion to root 96b6ccab §1. The original signed mixed lazy-walk algebra, exact discrete divergence/correction terms, genuine marked-word expenses and absolute exp(CN) root mass on compact proportional clocks are assumed exactly as there. This extends the extra compact Gevrey guard from fixed/logarithmic radius to the polynomial stationary radius r=N^-1/2+β. It does not change the original physical q/g history marks or establish their signed correction theorem.

Let L=N^(1-a'), eta=c/√L, ell=(1-a')/2. Choose a'/2<β<1/6 and b=1/2−β, r=N^-b, so g=ell−b=β−a'/2>0. Let G be a fixed nonnegative Gevrey-s plateau bump (1 on unit ball, supported in radius2), periodize G(w/r) on the small contact chart, with s>1 chosen as near 1 as needed. Its Fourier coefficients satisfy

    |g_hat_r(l)| ≤ C r^d exp[-c (r|l|)^(1/s)],

by scaling fixed local Fourier integral (d=2 in contact) and Gevrey optimization, with fixed chart support. For explicit compatible exponents choose s=1+g/4 and K=b+s+g/4. Then

    (K−b)/s>1,
    K(1−1/s)+b/s = b+(s−1)(K−b)/s < ell.

The inequalities are strict since g<1 and (s−1)(1+g/(4s))<g. Truncate g_r to |l|≤N^K. The real uniform tail is exp[-c N^((K−b)/s)] up to polynomial factors, superlinear exponent >1, safely paying unsigned exp(CN) only at this final replacement. On retained labels the external expense eta|l| is absorbed by the Gevrey decay since

    eta |l|^(1−1/s) / r^(1/s) ≤ C N^(−ell+K(1−1/s)+b/s)=o(1).

Summing weighted Fourier moments of the truncated series gives C_D r^-D: apply the r^d prefactor and scaled lattice count; constants depend only on fixed moment D. Since r^-1=N^b≤N^ell=√L, these are bounded by C_D L^{D/2}, identical to the true lazy P0 weighted moment scale. Zero-degree weighted norm is uniformly bounded.

Now P^L=(P0+Δ)^L and retained exact discrete-divergence corrections R_a are as in 96b6ccab. Expand through fixed binomial order B0−1; tail cost O((CL/N)^B0 exp(CL/N)) in mixed norm, and multiplying by 1−g^tr is bounded. For each b0<B0 put f=(1−g^tr)P0^{L−b0}. Its real sup is exp(−c Lr²)+superlinear Fourier-truncation error; Lr²=N^{2g}. Choose any ell<σ<1/2 with σ−ell<2g (e.g. ell+min(g,a'/4)). The weighted Fourier sum for |l|≤N^σ is bounded by the real sup times polynomial label count and exp(eta N^σ); the latter cost exp(CN^(σ−ell)) is dominated by exp(−cN^{2g}). For |l|>N^σ apply the exact convolution bound for the weighted moments of truncated g and lazy positive P0 law, giving <=C_D N^{-Dσ} L^{D/2}=C_D N^{-D(σ−ell)}. Take D and B0 as large fixed constants as needed for arbitrary prescribed inverse powers after the actual polynomial signed prefactor. All finitely retained correction/history Taylor factors are handled by their maintained mixed-norm bounds, as in 96b6ccab (the guard multiplies after divergence, not inside its differentiation). Finally replace g^tr by the actual compact real Gevrey guard using its superlinear truncation tail and the true exp(CN) bound. This proves the genuine signed hard localization to |w|<2r with arbitrary inverse-power signed error, on the full proportional-clock mixed library.

Under the exact inverse joined reindexing and uniform near-bare bilipschitz |u|∼|w|, the surviving stationary extra translation is |u|≤C N^-1/2+β. This is precisely the polynomial inner Taylor range of d9fe77a, and permits the separately verified General truncated-history differential expansion there instead of silently assuming all original growing histories analytic on a fixed complex u chart. If removing this guard again in a fixed patch for the stationary Gaussian evaluation, use 8f6e97ff with its exponents adapted to this polynomial r (see companion proof); it is not legal to delete a polynomially small real guard error by unsigned root mass. No inference to scalar cubic evaluation or BGS universality follows from the localization theorem alone.

### Compatibility with the narrow-core guard removal theorem

If the guard must be removed after exact reindexing into the d9fe77a fixed patch with near-half core strip ρ=N^-a, choose s and K in the same construction but replace g by g_*=min(ell,a)−b>0 (strict positivity follows from β>a'/2 and a>1/2−β). Then K(1−1/s)+b/s<min(ell,a), and the previous signed guard proof is unchanged. Choose a_big strictly between this left side and a. The truncated g^tr is uniformly bounded in the complex w tube of width N^-a_big, since complex weight N^-a_big|l| is absorbed by the same Gevrey decay. This tube is narrower than the plateau r=N^-b yet wider than the complex center perturbation ρ=N^-a. Chebyshev interpolation on the interior plateau and Gaussian complement as in 8f6e97ff thus apply verbatim, with plateau error exp(−cN^((K−b)/s)) superlinear and complementary damping exp(−cN^{2β−a'}+C N^γ). The latter is superpolynomial by d9fe77a's γ<δ<2β−a'. The actual compact real cutoff is again replaced only with a superlinear absolute Fourier tail. This addresses the polynomial radius in both the original signed hard localization and the reindexed stationary guard removal, conditional on their actual marked-word and analytic data hypotheses.
