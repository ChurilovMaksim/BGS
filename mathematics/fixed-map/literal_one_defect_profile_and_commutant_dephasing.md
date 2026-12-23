# Deterministic literal one-defect profile and the quantum-radius endpoint

**Claim:** `BGS-TRACE-1083`.


Use the actual fixed U=KM, \(\tau=10^{-80}\), zero characteristic at N=41^n, and the original translated midpoint symbol. Write \(B_{N,z}=K_zK^*\), with \(K_z=D_z^*KD_z\) on the grid, and q_m=tr_N U^m. A single global interaction-frame defect at date j has trace exactly tr_N(B_{N,S^{-j}\delta} U^m), by cyclicity. The following holds uniformly in all signed integer m:
\[
 \sup_{z\in G_N,\,m\in\mathbb Z}
 \left|\operatorname{tr}_N(B_{N,z}U^m)
       -\operatorname{tr}_N(B_{N,z})\,q_m\right|
 \longrightarrow0.                                             \tag{1}
\]
In particular a single deterministic defect with \(N d(z)\to\infty\) has trace \(o(1)\) uniformly across all clocks, even without sparsity, orientation randomness, or bias. On the other hand, at one fixed grid-scale shift z=k/N the response is a known nonzero multiplier of the original coherent trace (e.g. for unit k at the literal tiny coupling), up to a uniform \(o(1)\). This provides an exact phase-sensitive endpoint bridge, but not a smallness estimate at that quantum radius. It shows the observed strong-defect suppression cannot be extrapolated to that radius on the available information.

## 1. No relative translated kick commutes with any classical power

Let F be the actual torus Anosov map of U in its Egorov direction, topologically conjugate to S and ergodic with all powers. For real nonzero z, the relative short product \(K_zK^*\) has an analytic canonical map \(R_z\) isotopic to identity, nonidentity and with a fixed point. These properties for \(K^*K_z\) were proved in the sparse-soft theorem via the coordinate fundamentals and the extremum of a periodic mixed generating phase; the present order is its conjugate by K, so has the same properties.

Then \(R_z\) cannot commute with \(F^r\) for any fixed nonzero integer r. To prove this without assuming that the centralizer of a power is the centralizer of F, transport \(R_z\) by the topological conjugacy to an isotopic-to-identity homeomorphism C commuting with \(S^r\). A lift has form \(x+w(x)\) with w periodic bounded and satisfies \(w(S^r x)-S^r w(x)=\ell\) for a constant integer \(\ell\). Subtract \(v=(I-S^r)^{-1}\ell\). Hyperbolicity and boundedness of \(w-v\) over both forward and backward iterations force \(w=v\), so C is a translation. The fixed point forces this translation to be the identity, contradiction. It follows that the classical map of the mixed trace
\[
        T_{N,r}(z)=\operatorname{tr}_N(B_{N,z}^* U^r B_{N,z} U^{-r})
\]
is an analytic nonidentity commutator for all real nonzero z. Its fixed set has area zero, from real analyticity and connectedness of the torus. For \(d(z)\ge\eta>0\), compactness gives uniform vanishing of the fixed-set sublevel areas. The finite-stage, uniform Egorov plus square-partition trace proof of the soft theorem therefore gives \(T_{N,r}(z)\to0\) uniformly there. In detail the tail term of the partition is supported within \(O_r(\text{patch diameter})\) of the fixed-set sublevel, and every disjoint-image patch contributes \(O_{r,\mathrm{patch}}(N^{-1})\) by the Egorov product formula. First send N large at fixed patch scale, then the patch scale to zero.

## 2. Small physical shifts and the nontrivial infinitesimal commutator

For \(z=d\alpha\), \(d=d(z)\) on a shortest real lift, \(\|\alpha\|_\infty=1\), differentiate in d using the actual finite Hamiltonian \(A_{d\alpha}=\operatorname{Op}_N(g_{d\alpha})\). Duhamel gives
\[
 (\partial_d B_d) B_d^*
 =iN\tau \int_0^1 e^{isN\tau A_{d\alpha}}\,
           \operatorname{Op}_N(\alpha\cdot\nabla g_{d\alpha})\,
           e^{-isN\tau A_{d\alpha}}\,ds .
\]
Fixed-time Egorov puts this in the form \(iN\operatorname{Op}_N(b_{d,\alpha})+O_\tau(1)\) in operator norm, uniformly on the small compact parameter region, where \(b\) is the corresponding real analytic time-averaged translated derivative, including the factor \(\tau\). At d=0 it is \(\tau\alpha\cdot\nabla g+O(\tau^2)\) in the same fixed analytic norm, using the explicit short-stage bounds for the literal symbol. The nonzero coordinate fundamentals in the known derivative certificate ensure this is nonconstant for every \(\alpha\) of max norm one. The O(1) follows from the \(O(N^{-1})\) symbol Egorov remainder before multiplication by N.

Conjugating this derivative equation by a fixed U^r gives the same law with generator symbol \(b_{d,\alpha}\circ F^{-r}\) (or the inverse convention, which has no effect on the argument), with uniform \(O_{r,\tau}(1)\) remainder. Thus both families are approximated in operator norm to \(O_{r,\tau}(d)\) by exact unitary propagators of the stated time-dependent symbols over the short interval [0,d]. This is Duhamel with unitary stability: it does not approximate the long product U^m. Their relative product is the mixed near-identity WKB problem, even for large fixed r, because the two generators have fixed finite seminorms and d is small. Its initial mixed phase derivative is
              \(b_{0,\alpha}\circ F^{-r}-b_{0,\alpha}\)
(up to the conventional sign and an irrelevant constant), since its two flows start at the identity. Both terms have equal area mean; this difference is nonconstant since otherwise it is zero, contradicting nonconstant b and transitivity of \(F^r\).

The normalized family of initial derivatives is analytic, compact in \(\alpha\), and nonconstant in every direction. For every base point some derivative of positive order is nonzero, or analytic continuation on the connected torus would make that directional phase constant. Compactness in base point and \(\alpha\), and polarization, give a finite directional differential order and uniform margin on finitely many local patches. The actual commutator mixed phase divided by d inherits this on a smaller fixed parameter region by its analytic Taylor expansion. The fixed-stage mixed WKB trace formula now has smooth uniformly bounded amplitudes and \(O_{r,\tau}(N^{-1}+d)\) error. This can be obtained by the same finite-shift transport expansion as the soft proof; alternatively the two analytic symbols above have exponentially summable Fourier seminorms, so summing the Taylor residual over all harmonics gives the same O(N^-1) Duhamel bound. Phase gradient is small for d small, so noncentral grid aliases are harmless by repeated integration by parts. Directional van der Corput or first-order integration by parts then gives \(o(1)\) if \(Nd\to\infty\). This establishes for every fixed \(r\ne0\)
\[
 \sup_{z:\,N d(z)\to\infty}|T_{N,r}(z)|\longrightarrow0.
\]
The sequential meaning is uniform over any imposed lower threshold tending to infinity. It covers both macroscopic z and all small z not at a bounded quantum displacement.

## 3. Projection onto the full Floquet commutant

Let \(\Pi_U\) be normalized-HS orthogonal projection onto the full commutant, no simplicity assumption. For any fixed H, the conjugation average of B over h=0,…,H−1 projects to \(\Pi_U B\), so its squared norm dominates \(\|\Pi_U B\|_2^2\). The squared norm is 1/H from equal h plus the fixed r mixed traces above. Therefore
\[
 \limsup_{Nd(z)\to\infty,\ N\to\infty}\|\Pi_U B_{N,z}\|_2^2\le 1/H.
\]
Send H to infinity only after taking N large; no growing-time Egorov enters. As U^m is in the commutant and has norm one in normalized HS, both \(\sup_m|\operatorname{tr}_N(B_{N,z}U^m)|\) and \(|\operatorname{tr}_N B_{N,z}|\) tend to zero uniformly in this regime. This proves true deterministic one-defect suppression for every high-conductor shift, without any soft or orientation averaging. Small scalar trace in this regime does not distinguish an absent coherent q from one masked by its small profile coefficient.

## 4. Quantum-radius recovery and full profile interpolation

For any fixed signed integer grid k, put z=k/N. Use the same derivative formula with u∈[0,1] and generator \(N\cdot b_{u/N,k}\). After the chain rule, this is a fixed bounded symbol generator \(b_{0,k}\) plus O_{k,\tau}(N^-1), uniformly in u. Thus
\[
 B_{N,k/N}=e^{i\operatorname{Op}_N(b_{0,k})}+O_{k,\tau}(N^{-1})
          =\operatorname{Op}_N(e^{ib_{0,k}})+O_{k,\tau}(N^{-1})
\]
by unitary Duhamel and fixed-symbol Weyl product calculus. The actual fixed-observable Egorov/mixing dephasing at logarithmic times gives
 \(\|\Pi_U(\operatorname{Op}_N(e^{ib_{0,k}})-\operatorname{tr}_N\operatorname{Op}_N(e^{ib_{0,k}})I)\|_2
   =O_{k,\tau}((\log N)^{-1/2})\);
one may also use its weaker fixed-H version and ordinary classical mixing. Consequently uniformly over m,
\[
 \operatorname{tr}_N(B_{N,k/N}U^m)
  =\operatorname{tr}_N(B_{N,k/N})q_m
      +O_{k,\tau}((\log N)^{-1/2}).
\]
The multiplier is exactly the literal deck character \(\widehat p(k/N)\) with the appropriate sign. In particular for unit k its nonzero limit follows from \(\|b_{0,k}\|_\infty\ll\tau\), so it is near 1. This is a well-conditioned recovery formula from a measured deterministic quantum-radius defect trace. No current soft estimate controls that trace: (rather the formula shows it carries precisely the coherent literal value). Along an arbitrary grid subsequence with \(Nd(z)\) bounded, the shortest representative k belongs to a finite set and the bound is uniform. Every remaining subsequence with \(Nd(z)\to\infty\) is covered by §3; hence (1).

This result uses the actual absence of a common classical centralizer with the translated relative map, and the exact literal shift derivative, not only the soft/positive moment method. It determines the actual whole one-defect profile in terms of its scalar endpoint. It provides no independent size estimate for that endpoint or for the unmarked V_N limit.
