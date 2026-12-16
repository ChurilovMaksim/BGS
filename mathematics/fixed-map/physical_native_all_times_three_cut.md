# All relative times of the native pure three-cut reversal

**BGS-TRACE-793.** Fix the original odd zero-character operator at \(\tau=10^{-80}\). Let \(\beta_{N,m}(x)\) denote its exact unmarked coherent/comb coefficient for a primitive rooted classical point and \(w(t)=16(1-4|t-3/2|)_+^2\). For any pair weight \(f\), use the actual band functional
\[
 W_N(f)=N^{-2}\sum_m w(m/N)\sum_{x\ne y}\overline{\beta_{N,m}(x)}\,\beta_{N,m}(y) f_m(x,y),
\]
where the distinct-primitive condition excludes roots of the same primitive orbit.

## Theorem

Fix any constant \(K>0\). Take the genuine raw forward three-cut relinking \(A,B,C\longmapsto A,C,B\), each copied track having exactly its source length, all three cut positions \(K N^{-49/100}\)-close, with good primitive shores and genuine periodic shadows. There is a pair weight \(0\le f\le1\) on the original band such that:
1. \(f=1\) on this whole raw class, apart from a set with absolute coefficient weight \(o(1)\).
2. \(W_N(f)=o(1)\).
3. Any raw presentation in this class with two track lengths bounded by \(C\log N\) (fixed \(C\)) has total absolute band weight \(O((\log N)^2N^{-33/800})+o(1)\).

This concerns all relative times in **one** close-track topology. It does not assert that the unweighted raw hard subset has signed \(o(1)\), that arbitrary subsets have small signed weight, or that the full form factor tends to \(8/3\).

## Proof and agreement of the three scales

Choose the common goodness window \(J=\lceil C_J\log N\rceil\) first. Then choose the all-long cutoff \(L_{\rm all}\gg J\) and the all-long cylinder approximation and separation constants as in the [all-long comparison](../../evidence/research/20261216_native_all_times_three_cut/all_long_three_cut_umbrella.md); all these cutoffs are fixed multiples of \(\log N\). Put \(H=L_{\rm all}-1\), and choose the one-short separation \(L_{\rm wall}\gg H+J\) and the required polynomial mark precision as in the [one-short comparison](../../evidence/research/20261216_native_all_times_three_cut/one_short_log_wall.md). The good-exception estimate is not circular in \(H\): at fixed schedule the actual whole clip pins its centre on the shore being tested, and the other centre contributes at most \(h\) phases. Fixed centre phases give injectivity, and \(\sum_{h\le H}h=O(H^2)\).

* If every length is \(\ge L_{\rm all}\), use the all-long weight. Intrinsic recovery of the individual lengths from cyclic long-track offsets, the leftmost phase orientation, the exact TRACE-773 homogeneous flattening, and the relative comparison at logarithmic gaps give \(W_N=O(N^{-41/200})\). The weight is one on the raw class except negligible absolute span/ratio or goodness exclusions. This covers tied lengths and a cut across the cyclic seam, with no largest-gap assumption.
* If the shortest length is \(h\le H\) and the other two are \(\ge L_{\rm wall}+J\), use the one-short hard selection. With a fixed chart dilation \(\delta_{\rm out}=C_K N^{-49/100}\), each ordered physical pair is selected once. Its two matched long arcs differ by the exact short clock \(h\); the short word removed and reinserted lies on the same actual periodic orbit. The hard annuli and sine-integral bound give signed \(o(1)\), including the scalar, phase, transport and marking errors at this dilation.
* Otherwise the pair admits a presentation with two lengths \(\le L_{\rm wall}+J\). The [two-short comparison](../../evidence/research/20261216_native_all_times_three_cut/two_short_arithmetic_wall.md) gives the absolute bound in item 3 through intersecting transverse half-clip rectangles and the finite nonzero subgroup packing estimate for distinct period centres. Counting all presentations is safe here because this estimate is positive; double-short presentations need not be disjoint from other presentations.

The first two envelope supports themselves are disjoint, including their inverse ordered orientations. Each one-short long interval has length \(\gg J\), so an overlap with the three intervals of an all-long description would identify its offset on a \(J\)-long common run. But the two one-short offsets have positive cyclic difference \(h<L_{\rm all}\), whereas all three gaps of the all-long cyclic offset set are its three lengths, each at least \(L_{\rm all}\). A negative orientation just reverses the cyclic order. The sum of the first two weights is therefore between zero and one and its signed value is \(o(1)\). The two-short estimate and the absolute raw collars establish the unit-weight claim without any monotonicity of signed sums.

[Finite verification and independent checks](../../evidence/research/20261216_native_all_times_three_cut/README.md).
