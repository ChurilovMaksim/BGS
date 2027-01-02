# Exact discrete contact centering by a bounded amplitude ratio

This companion corrects an important distinction in 61e313f6: the true one-grid forward phase difference at a stationary point is generally O(N^-1), not exactly zero. It provides exact contact centering without discarding that finite difference. It presupposes the actual branch reindexing at a fixed target reference and the verified localized analytic ratio bounds; it does not prove them.

Let h=N^-1, L=N^{1−a'} with a'>0. In the fixed mixed affine-seam-holomorphic valued Wiener algebra assume exact normalized centered physical action S(X,u) is analytic on a fixed parameter box, vanishes to degree two, and has bounded coefficient norms and exponentially localized exterior-date dependence. By 61e313f6 this may be enforced via an off-root Taylor projection after authenticating the on-root critical values. For a unit label shift e_j suppose the actual reindexed branch increment phase, up to a known scalar folding angle and the exact magnetic characters, is

    φ_j(X,u) = [S(X,u+h e_j)−S(X,u)]/h

in the chosen ordinary physical normalization (2π absorbed). This is an exact finite difference at the same target root, not its derivative. Its constant φ_j(X,0)=O(h) by centered S, and φ_j−D_j S=O(h) in the analytic norm on a smaller fixed parameter box; these bounds follow by integrating the fixed second derivative. Derivatives and exponential date-tail bounds persist by bounded analytic operations. More general corrections to the exact phase increment of analytic norm O(h), and exact modulus-ratio corrections of analytic norm O(h), are permitted in the formula below.

Define φ_j,c(X,u)=φ_j(X,u)−φ_j(X,0). Then φ_j,c=O(u), exactly centered in the algebra, with derivative near the correct nondegenerate bare matrix when the actual centered S Hessian has that property (fixed τ small and h→0). Put d_j^0=e^{i φ_j,c}−1 and let d_j be the actual relative branch ratio minus one, including any verified O(h) amplitude correction. Thus d_j^0=O(u), Δ_j=d_j−d_j^0=O(h) in the fixed mixed algebra, with the corresponding localized exterior-date bounds. If the true contact uses scalar phase angles only, the same statement is immediate with d_j=e^{iφ_j}−1. Use the actual real-slice analytic involution # (conjugate coefficients and opposite Fourier indices, along with conjugation of complex parameters) and the true contact constant c_*>0:

    c=1−c_* Σ_j d_j d_j^#,   c0=1−c_* Σ_j d_j^0 (d_j^0)^#.

Both c,c0 are in the near-one algebra on a sufficiently small fixed complex box. Exactly

    c−c0 = −c_* Σ_j [d_j^0 Δ_j^# + Δ_j (d_j^0)^# + Δ_j Δ_j^#]
          = O(h|u|+h²).

The bound holds as analytic coefficient norm (separately the constant O(h²), all other terms with at least one u factor O(h)); it also holds with the exterior Fourier-tail projection at corresponding localized rates, by comparing with exterior-frozen data and using the product difference identity. This uses full algebraic ratio control, not a hard indicator or pointwise real estimate.

Define ψ=−log c0 by the near-one algebra series, and

    G_L=(c/c0)^L = exp[L(log c−log c0)].

Then c^L=G_L exp(−Lψ) exactly, including all true finite-grid corrections. The exponent in G_L has coefficient/analytic norm O(Lh|u|+Lh²), with localized tail bound of the same form by analytic difference series. Since Lh=N^-a' and Lh²=N^-1-a', G_L is a uniformly bounded actual analytic amplitude factor with all fixed coefficient norms and localized date dependence; it does not carry a large carrier. The guard ψ vanishes identically to degree two in independent-date variables, has uniformly positive real Hessian if the actual centered full derivative matrix is uniformly nondegenerate, and satisfies the stationary expansion data hypothesis on a sufficiently small real box by near-bare derivative control. The original contact is retained exactly; no assertion that φ_j(0)=0 mod2π is used.

The amplitude G_L may be multiplied into the actual stationary amplitude A prior to the discrete complex-center theorem d9fe77a, retaining the original literal action and true contact. If correction marks contain powers or derivatives of the actual contact, the same factorization can be differentiated as a finite analytic identity with their precise polynomial costs. The genuine actual branch relabeling must ensure the one-grid increment is computed at the same joined target reference, and all deck parity constants must be accounted for before the O(h) increment assumption is invoked. This lemma does not authorize applying a centered guard when a genuine non-small on-root phase jump remains; no exceptional scalar/BGS conclusion follows.
