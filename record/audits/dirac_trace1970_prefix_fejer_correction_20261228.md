# ERR-143 — TRACE-1970 positive prefix sufficiency correction

**Scope and provenance.** Recover the independently re-audited predecessor correction at this exact cumulative reconciliation (main 45456c7d38fde391bd4ab00c33084387f7f4439b, research d48307ca44a0c34c78f736fcf086b675e5f03107). Original maintained note and its canonical TeX had said that a finite-band return bound needs separate tail control. The original source and independent review bytes remain preserved under the Hilbert seventeenth-wave evidence packet, including its original overlap-Abel note. The original registered claim state and its scoped analytic/finite/Lean receipts are unchanged; no new formalization or native prefix estimate is claimed.

**Correction.** In TRACE-1970 write \(\mu_N\) for the positive overlap measure of mass \(N\) and \(T_N(d)=\widehat\mu_N(d)=T_N(-d)\ge0\). Its bounded microscopic weighted cap and normalized central Abel criterion are equivalent to the bounded positive prefix for *one* fixed \(b>0\). The proof below also bounds every late block. This applies to the actual coherent diagonal return, not stochastic powers.

For the prefix equivalence, (3) implies the bound for any fixed \(b>0\) by nonnegativity and the lower bound \(e^{-ad/N}\ge e^{-ab}\) on \(1\le d\le\lfloor bN\rfloor\). Conversely, suppose the prefix bound holds for one such \(b\), and set \(M=\lfloor bN\rfloor+1\). The nonnegative Fejér kernel
\[
  F_M(x)=M^{-1}\left|\sum_{j=0}^{M-1}e^{ijx}\right|^2
       =\sum_{|k|<M}(1-|k|/M)e^{ikx}
\]
satisfies
\[
 \int F_M(\theta-\phi)\,d\mu_N(e^{i\theta})
 \le N+2\sum_{d=1}^{M-1}T_N(d)=:A_M^{\rm pref}=O_b(N)
\]
uniformly in \(\phi\), by the finite Fourier expansion and \(T_N(d)\ge0\). For circular distance \(|x|\le\pi/M\), the sine quotient gives \(F_M(x)\ge4M/\pi^2\), including \(x=0\) by continuity. Hence every such arc has mass at most \(\pi^2 A_M^{\rm pref}/(4M)=O_b(1)\). A bounded number of these arcs covers any fixed microscopic width \(L/N\), proving the weighted cap and therefore (3) for every fixed \(a>0\).

For every integer \(h\) the Fourier coefficient of the positive measure \(F_M(\theta)\,d\mu_N(e^{i\theta})\) has absolute value at most its mass \(A_M^{\rm pref}\). Expanding it and using the nonnegative coefficients \(T_N\) gives
\[
 \sum_{|j|<M}(1-|j|/M)T_N(h+j)\le A_M^{\rm pref},\qquad
 \sum_{|j|\le\lfloor M/2\rfloor}T_N(h+j)\le2A_M^{\rm pref} .
\]
Thus all translated blocks of length comparable to \(bN\) have uniformly bounded \(O_b(N)\) return sums, and a linear cumulative bound follows by covering. These implications do not establish the needed prefix bound for the actual native map.


## Reconciliation provenance

- Maintained Markdown before SHA-256: e92df2663b4b3bab6e4b4a5f196d514828ca90c7dddd296d7f5326a98262a8d6
- Maintained Markdown after SHA-256: 9899a34e694abc5d6d8bd94d9e08625ed7c826c20c56d366d51ecb4ab141e066
- Merged canonical TeX before this correction SHA-256: d7d32b89548554ad956639d8d524e0952eb0fd0cd1ddd8f0d0bc3aefc1cc0fc9
- Merged canonical TeX after this correction SHA-256: ea2fdb0cf8b7c4013dc5fea2a15453d181b146e2be3e2aa5cc95095c405fe61f

The finite trigonometric identity and positive-kernel inequality above were independently analytically rechecked; they strengthen a sufficient reduction, not an actual estimate on its right-hand side. No status promotion, historical record rewrite, BGS closure, or external referee claim follows.

## Independent finite evidence

The [dated manifest](../../evidence/research/dirac_trace1970_prefix_correction_20261228/MANIFEST.json) preserves the independent finite exact controls, replay with normal/optimized Python, and pinned Lean 4.33.1 narrow half-block weighting kernel. The byte-identical maintained [Python verifier](../../computations/verification/verify_trace1970_fejer_prefix_correction.py) and [Lean module](../../formalization/Bgs/Trace1970FejerPrefixCorrectionFinite.lean) are also included in executable discovery and the aggregate Lean import. The independent replay and active-source replay are preserved in that manifest. These are explicit ERR-143 finite controls, not new claim-row verifier/Lean links or formalization of continuous Fejér localization, Fourier positivity, the native prefix estimate, or the Abel asymptotic. The original registered row, epoch and inventory risk/provenance remain unchanged.
