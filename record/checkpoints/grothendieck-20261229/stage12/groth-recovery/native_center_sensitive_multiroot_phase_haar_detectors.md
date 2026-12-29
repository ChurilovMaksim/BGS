# Native joint phase Haar even with center-sensitive correlated detectors and long soft physical records

Use the original actual all-odd W6 phases and moduli, G=Fix L^m, N<m<2N, b_X=|β_X|, z_X=β_X/b_X, D=Σ b_X², and an arbitrary list of k roots X+v_i with v_0=0. Unlike the displacement-only theorem 396b90df7eee358a477673135421041fcb5670ec222a9c39a628af62a4779f6e, let the detector a(X,\mathbf v) be **nonnegative and center-dependent**, with
\[
 Z_a=\sum_{X,\mathbf v}a(X,\mathbf v)\prod_i b_{X+v_i}>0,\qquad
 A_\chi(\mathbf v)=|G|^{-1}\sum_X a(X,\mathbf v)\overline{\chi(X)},\qquad
 \mathcal W(a)=\sum_{\chi\in\widehat G}\|A_\chi\|_{\ell^2(G^{k-1})}.
\]
This is an exact mixed center-Fourier and displacement-counting norm on the genuine finite group, not a phase-regularity assumption. Define Q_a=Z_a/[N D^{(k-1)/2}\mathcal W(a)]. All conditional laws below are with the positive actual detector weight normalized by Z_a.

**Theorem 1.** For every nonzero charge vector h (any integer charges on the root list), put h_* equal to the smallest nonzero |h_i|. The mean absolute conditional harmonic given the entire displacement data is bounded by
\[
          \mathbb E_a\left|\mathbb E_a[\prod_i z_{X+v_i}^{h_i}\mid\mathbf v]\right|
                   \le h_* e^{C h_*}/Q_a.                            \tag{1}
\]
Consequently for any fixed d selected roots, the same joint circle-box discrepancy bound as 7e1f70f271ae96dbc35b767ad1713cf6a149e5447d46d1794d706c845515e176 holds with Q_a in place of Q_s. In particular any center-dependent detector satisfying Q_a→∞ gives actual joint independent Haar angular replacement conditional on arbitrary displacement observations. This is not a bound for unrestricted arbitrary base-sensitive detectors: their mixed Fourier cost and positive mass occur explicitly.

**Proof.** Expand a(X,\mathbf v)=Σ_χ A_χ(\mathbf v)χ(X) exactly. Multiply by any unit-bounded complex displacement test and form the signed coefficient for one χ. Reroot at a charged index i_0 of absolute charge h_*, with X'=X+v_{i_0}. Then χ(X)=χ(X')\overline{χ(v_{i_0})}; the second factor has modulus one and may be absorbed into the detector coefficient. Its counting l2 norm remains ||A_χ||₂ under the bijective coordinate change. The base harmonic is now f_{h_*}(X')χ(X') (sign as appropriate); multiplication by χ is an exact translation of its finite Fourier transform. The checked TRACE625 (W2) all-character cap is therefore unchanged, while multiplication by χ also leaves the modulus D unchanged. All other factors have squared counting norm D as before. Exact multi-displacement Parseval, as in 396b90df, gives l2 of the signed coefficient ≤h_*N e^{C h_*} D^{(k-1)/2}. Cauchy per χ and the sum over χ give the claimed bound after division by Z_a. Optimizing the bounded displacement test by the conditional coefficient sign proves the integrated absolute value. The Selberg product bracketing and choice L~log Q_a in 7e1f70f2 use only this bound and thus apply unchanged. No FUP, Fourier regularity of h, or randomization is used.

## 2. Arbitrary soft physical itinerary records, with explicit record length cost

Take a displacement-only positive foreground s(\mathbf v) as in 396b90df, and let Q_s=Z_s/(N D^{(k-1)/2}||s||₂). At arbitrary dates t_l∈Z and arbitrary root indices i_l, l=1,...,L (they can repeat or be much later than all logarithmic clocks), make **auxiliary soft observations of actual root positions** by a positive partition of unity
\[
  R_{l,j}\ge0,\qquad\sum_{j\in\mathcal A_l} R_{l,j}=1,
  \qquad R_{l,j}\in\mathcal A(\mathbb T^2)
\]
on the bare torus, pulled back through the fixed physical conjugacy if the desired physical symbols have this Wiener regularity. At a given true tuple the full label word w=(w_1,...,w_L) has probability
\[
              \prod_{l=1}^L R_{l,w_l}(L^{t_l}(X+v_{i_l})).
\]
This auxiliary probability is only a way of reporting a coarse positive observation of each actual trajectory; the phases are the original ones. Let \(M_L=\prod_l \sum_j\|R_{l,j}\|_\mathcal A\), where the Wiener norm is unnormalized Fourier l1 on the bare torus. This cost can be finite for very long records and is independent of the actual dates even for huge t_l, because L is an integral torus automorphism.

**Theorem 2.** For the original positive s-foreground, measure the observation word and the entire displacement data. The mean absolute conditional harmonic given **both** equals at most
\[
                       h_* e^{C h_*}M_L/Q_s .                          \tag{2}
\]
For fixed d selected phases the integrated conditional d-box discrepancy is at most min(1,C_d/log(2+Q_s/M_L)). Thus when Q_s/M_L→∞ those selected orbit phases may be replaced by independent Haar variables jointly with arbitrary functions of the full observation record and displacement data. The number of soft words is never paid as a separate cardinality factor; the cost is exactly the product of Fourier norms of the positive partitions, irrespective of how those words are used. If Q_s≥e^{c m} and all ∑_j||R_{l,j}||_A≤C_0 with C_0 fixed, this allows L≤c' m whenever c' log C_0<c, with arbitrary nonseparable use of the resulting word. This is a linear-length record of actual positions, not a statement about repeated quantum Lüders measurements or arbitrarily sharp hard partitions.

**Proof.** For each word take a_w(X,\mathbf v)=s(\mathbf v)∏ R_{l,w_l}(L^{t_l}(X+v_{i_l})). Expand each observation in its absolutely convergent Fourier series. Pullback by L^{t_l} relabels the frequency by an integral invertible map. A joint Fourier term factors as a single χ_total(X) times a unit-modulus displacement phase and the product coefficient. On restriction to finite G coincidences of characters can only decrease the triangle-bound sum. Thus
\[
 \mathcal W(a_w)\le||s||_2\prod_l||R_{l,w_l}||_\mathcal A,qquad
 \sum_w\mathcal W(a_w)\le||s||_2 M_L.
\]
The weights are positive and sum pointwise over w to s; their actual masses sum to Z_s. Apply the unnormalized center Fourier/harmonic estimate in the proof of Theorem 1 to each a_w and sum. There is no need to divide by a possibly tiny individual word mass; the total mean conditional coefficient is exactly the sum of those absolute numerator coefficients divided by Z_s. This proves (2). The same Selberg boxes and harmonic cutoff prove the rest. Hard partitions with discontinuous or N-dependent observations can only be substituted after separate Wiener approximation and error bounds in the **actual** foreground; no such unrestricted substitution is claimed.

**Scientific boundary.** This is an exact finite-group estimate plus the physical all-harmonic sup bound, providing a verifiable criterion for center-sensitive phase statistics of true orbit-term populations. The generic translated thermal sensor with base-dependent costs may or may not satisfy it: neither a nonzero phase itself nor any arbitrarily fine center readout is automatically Haar. All phase cancellation is relative to the detector's positive mass; it is not the signed native trace-scale pair evaluation, −4/3, or BGS.
