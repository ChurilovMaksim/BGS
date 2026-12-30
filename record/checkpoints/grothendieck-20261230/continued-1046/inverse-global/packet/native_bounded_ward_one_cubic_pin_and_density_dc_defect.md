# One combined signed Abel upper also pins the sine density mixture; exact cubic DC density defect

**Status.** Alternative to the single pair Abel pin in `native_bounded_positive_ward_mixture_and_one_pair_abel_pin.md` (source SHA 1ca6c95fdc85743e0674967d29721f576584b62e0b3058c0edb7b591ead778a2) using the exact combined pair/split–join positive identity of the earlier cubic companion c76becfc0081a7a252b076675004bad983ceda12dc4b7b3e6a390c5cff33a529. All statements are conditional on bounded marked Ward limits and the specified single upper pin. No actual upper pin or native coherent evaluation is proved. The point is that *one* fixed full combined Abel upper suffices; no full cubic profile, density hypothesis, or extra pair cap is needed. The DC calculation shows why ignoring frequencies near zero or using only derivative weights in the unmarked loop cannot by itself pin density.

## 1. Conditional sine cubic moment from the exact finite benchmark

Let $X_a(\xi)=\sum_{x\in\xi}h_a(x)$ with $h_a(x)=2a/(a^2+4\pi^2x^2)$ and $a>0$. For the unit-intensity sine process,
\[
                    E_{\mathrm{Sine}_2} X_a^3=1+3/(2a^2).            \tag{1}
\]
For verification using the exact finite CUE identity already proved in the cubic companion, the periodized finite normalized kernel $h_{a,N}(x)=N^{-1}P_{e^{-a/N}}(2\pi x/N)$ has integral one on the length-$N$ circle and uniformly bounded sup norm at fixed positive $a$. The unfolded finite CUE joint correlation densities of every fixed order are bounded above by one: their determinantal kernel is PSD with diagonal one, and Hadamard's inequality bounds the determinant. Expand the fourth power of the positive linear statistic by partitions of the four label positions, collecting equal labels and then using these correlation densities on distinct labels. For each block of size $j$ the integral $\int h_{a,N}^j\le \|h_{a,N}\|_\infty^{j-1}$, so the total fourth moment is bounded uniformly in $N$. The finite circular CUE local weak limit is the unit sine process (the standard Fourier projection kernel limit, already used in the fixed-model criterion), and the positive Poisson statistics converge in distribution by the integrable-kernel tail argument of the preceding mixture theorem. The uniform fourth moment gives uniform integrability of their cubes. Thus the exact finite identity $E X_{a,N}^3=1+6e^{-2a/N}/[N^2(1-e^{-2a/N})^2]$ tends to (1). This derivation does not assume fixed-dimensional convergence of an unbounded statistic without checking UI.

For density $d>0$, dilate the unit sine configuration $x\mapsto x/d$. The kernel satisfies $h_a(x/d)=d h_{ad}(x)$. Hence the exact conditional cubic benchmark is
\[
                E_{\mathrm{Sine}_{2,d}} X_a^3=d^3+\frac{3d}{2a^2}.    \tag{2}
\]
It also holds for the vacuum $d=0$ with both sides zero. This uses full CUE cubic and scaling; there is no Gaussian approximation or assumption that the first two moments determine the third.

## 2. A single combined Abel upper pins both weak law and pair UI

For the actual finite spectra define $D_{m,N}=N(|p_m|^2-m)+\Re(\bar p_m\sum_{k=1}^{m-1}p_k p_{m-k})$ as in the cubic companion. Assume the bounded marked positive Ward limits (2) of the mixture theorem. Instead of its pair upper condition, suppose just that for some one fixed $a>0$,
\[
 \limsup_{N\to\infty}N^{-3}\sum_{m\ge1}e^{-2am/N}E D_{m,N}\le0.       \tag{3}
\]
The sum uses the **whole** Abel range including all low frequencies, with the exact two/three-clock combination retained. Equivalently by the earlier finite identity $\limsup E X_{a,N}^3\le1+3/(2a^2)$. There is no assumption for other widths. Theorem A of the preceding mixture result gives every weak subsequential limit $P$ as a sine density mixture with parameter $D\ge0$, intensity $ED\le1$. The positive linear statistics $X_{a,N}$ converge in distribution to $X_a(P)$ by the uniform mean tail/smooth truncation argument, with no prelimit moment requirement. Upper cube bound implies their first-moment UI and thus $EX_a(P)=1$, giving $ED=1$. Fatou, the conditional moment formula (2), and Jensen for the strictly convex function $d\mapsto d^3+3d/(2a^2)$ yield
\[
  1+\frac{3}{2a^2}\le E D^3+\frac{3 ED}{2a^2}=E X_a(P)^3
      \le\liminf_N E X_{a,N}^3\le\limsup_NE X_{a,N}^3\le1+\frac{3}{2a^2} .             \tag{4}
\]
All inequalities are equalities, hence $D=1$ a.s. by strict convexity. Every weak subsequential limit is unit sine, so full weak Sine₂ follows. Also $X_{a,N}^3$ converges in law and mean, giving even cube UI at that width; in particular each local count-square is UI by the same positive Poisson lower kernel argument of the mixture theorem, hence the actual canonical pair statistic converges ($V_N=4+J_{2,N}+o(1)$ on the tower). This alternative requires neither a second-moment upper pin separately nor a cubic profile for all widths. For the weak-transferable small diffuse phase ensemble, the same statement applies to its annealed laws and the pin inherits weak Sine₂ by actual TRACE-1953; the ensemble's unbounded pair value still needs a separate transfer/upper pin to conclude the physical canonical pair statistic at the original spectrum.

## 3. Exact cubic DC defect of a density mixture

Suppose only the bounded marked Ward limits, and consider a weak subsequential mixture $P$ of Theorem A. Positivity and Fatou in the full Abel identity give at any fixed width
\[
 \liminf_{N\to\infty}N^{-3}\sum_{m\ge1} e^{-2am/N}E D_{m,N}
          \ge\frac{ED^3-1}{6}+\frac{ED-1}{4a^2},                    \tag{5}
\]
allowing $ED^3=\infty$. This follows by (2), with no scalar moment UI. If the limiting mixture has $ED=1$, the right side is the nonnegative constant $(ED^3-1)/6$, zero iff its density is one. When the positive cubic statistics are uniformly integrable at that width, (5) is equality. Moreover UI at one fixed width supplies it at all other fixed widths, because normalized finite Poisson kernels at two fixed positive radii $e^{-a/N},e^{-b/N}$ compare pointwise with constants depending only on those widths uniformly for large $N$ (use the explicit positive denominator and $N(1-r)\asymp a$). Consequently in the unit-mean case the entire full normalized combined Abel residual of an admitted density mixture, with cube UI, is the **constant DC defect**
\[
                           (ED^3-1)/6,                              \tag{6}
\]
independent of width $a$. In its limiting field moment this is the constant in $E X_a^3=ED^3+3/(2a^2)$. A width derivative of that field moment eliminates the defect and cannot distinguish a nontrivial unit-mean density mixture from unit sine through the unmarked scalar derivative moment alone. The real Poisson same-probe unmarked derivative Ward in the preceding positive hierarchy is exactly such a derivative of the positive cube, up to the deterministic individual-label moment derivative. This observation is about the limiting profile/derivative functional itself; it does not assert arbitrary differentiation of finite limits without additional estimates. It explains structurally why a full-width pin (3), a pair Abel pin, or a separately verified density condition is needed, rather than only testing derivative weights or a punctured positive frequency band. It is not a new claim of a native nonzero DC defect: its actual value depends on the still unresolved native marked residual and the full signed Abel evaluation.
