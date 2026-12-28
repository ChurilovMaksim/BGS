# Compatible squared-trace and trace-modulus Wasserstein rate

**Companion to BGS-TRACE-1791.** CDF threshold-weighted integral and factorial-moment tails give ordinary Wasserstein-1 O(r^-1/2) for actual compatible squared trace vs Exp and modulus vs sqrt Exp; radial only. No fixed physical pin or complex argument law.

Separate corollary of the already reviewed `native-harmonic-relative-cdf-trace-law.md` SHA256 `9513c1bb53ec4a87cb31c1376430662c3cd25fe40842824c253e4dc40653e3aa`; the source is unchanged. Same actual triangular weak gauge corridor and X/log N→∞, r→∞. Let Z=|Tr V|² from the actual compatible endpoint law, and E an Exp(1) variable. Then, uniformly every compatible deck and m≥aN,
\[
   W_1(\mathcal L(Z),\mathcal L(E))=O(r^{-1/2}),\qquad
   W_1(\mathcal L(|\operatorname{Tr}V|),\mathcal L(\sqrt E))=O(r^{-1/2}).
\]
The second comparator has density 2u e^{-u²} for u≥0; this is a **radial** complex-Gaussian comparator, not a result about the complex trace argument or its joint law. For X=(log N)^2, r=⌊N^γ⌋, every 0<γ<1/6 is allowed. No fixed physical τ, literal pin, or eigenphase process law is inferred.

**Proof.** For real one-dimensional probability measures with finite first moments, W1 equals the integral of the absolute CDF difference. One can verify directly by the monotone quantile coupling: for each threshold t, the two events that the coupled variables lie below t are nested, so their indicator discrepancy probability is the CDF difference in absolute value; integrate over t by the pointwise absolute-distance indicator representation. Every coupling has discrepancy probability at least the CDF difference, giving optimality. Here Z is bounded by N², and E has finite first moment.

Put T=2 log r, eventually 1≤T≤b in the CDF theorem. Its bound gives
\[
 \int_0^T|F_Z(t)-F_E(t)|dt
 \le C r^{-1/2}\int_0^\infty e^{-t}\sqrt t\,dt+ C T/r=O(r^{-1/2}).
\]
For the tails choose k=floor T, eventually 2≤k≤r. The prior relative factorial moment bound yields \(M_k=\mathbb E[Z^k]\le 2k!\). Markov, integration, and Stirling's bound k!≤C√k(k/e)^k give
\[
 \begin{split}
 \int_T^\infty \Pr(Z>t)dt
 &\le M_k T^{1-k}/(k-1)\\
 &\le C \frac{\sqrt{k}\,T}{k-1}(k/T)^k e^{-k}
 \le C\sqrt T\,e^{-T}=o(r^{-1/2}),
 \end{split}
\]
because k≤T<k+1 and T/(k−1) is bounded eventually. Exp's corresponding integral is e^-T. This proves the first bound, uniformly in the chosen actual deck and clock. For the modulus, substitute t=u² in the CDF integral; it becomes ∫_0∞ |F_Z(t)−F_E(t)|dt/(2√t). The part through T is bounded by \(C r^{-1/2}\int_0^\infty e^{-t}dt+C\sqrt T/r\), including the integrable singular power at zero. The remaining part is at most 1/(2√T) times the previous two tail integrals. This proves the second bound. The proof uses the sharper threshold-dependent CDF error, not merely its global uniform sup, in order to avoid a logarithmic loss. ∎

No new approximation or dynamical assumption enters, and no separate finite spectral computation is claimed. Ordinary CDF/quantile and tail integral identities suffice for review.
