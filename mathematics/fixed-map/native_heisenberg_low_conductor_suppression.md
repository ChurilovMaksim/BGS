# Suppression of growing arithmetic layers at fixed coupling

**BGS-TRACE-1003.** This is an actual fixed-strength asymptotic result about a specified subset of the one-body fourth-entry transport, not a result about the complete statistic or the canonical signed form factor.

Let \(N=41^n\), \(T=5N/41\), \(h=8T\), and use the exact literal physical \(U_N\). Set \(P_m=|U^m|^{\circ2}\), the positional transition matrix. Let \(Z_a\), \(a\in\mathbb Z_N\), be the orthonormal diagonal Fourier modulations for the normalized Hilbert--Schmidt product. Under \(V=\operatorname{Ad}_U\) the compressed entries are \(c_{ba}(m)=\langle Z_b,V^m Z_a\rangle\). They satisfy
\[
 \sum_{x,y}|U^m_{xy}|^4=1+\sum_{a,b\ne0}|c_{ba}(m)|^2
\]
because the compression is bistochastic, its trivial Fourier component has value one, and mixed constant entries vanish. Let \(H=H_N\to\infty\) be the actual short-frame length of TRACE-996, shortened if necessary below \(\sqrt{\log N}\). For every \(h'\asymp N\), for its ordinary time average or normalized triangular Fejér average, and for any sets \(A_N\subset\mathbb Z_N\setminus\{0\}\) of cardinality \(o(H)\),
\[
 \operatorname{Avg}_{m}\sum_{\substack{a,b\ne0\\a\in A_N\ \text{or}\ b\in A_N}}
       |c_{ba}(m)|^2=O(|A_N|/H)=o(1).
\]
In particular one may take every \(41\)-adic conductor at most \(\lfloor\tfrac12\log_{41}H\rfloor\), when the bound is \(O(H^{-1/2})\).

## Exact spectator embedding

The centered positional-diagonal one-body space embeds isometrically by \(f\mapsto f\otimes I\) in the two-body positional space \(Q\), with normalized Hilbert--Schmidt products in both spaces. Its contractions against identity and the swap both equal the trace of \(f\) and therefore vanish. The spectator identity ensures that the second positional matching outside the first gives no new entries. Thus the restriction of the physical \(QW^rQ\) to this subspace is the centered positional compression of \(V^r\). The actual short clock Gram of TRACE-996 gives
\(\|\sum_{j\in I}V^{-j}D_{\rm pos}^0 V^j\|\le C\) on any contiguous block of length at most \(H\), since off-diagonal clock compressions have uniformly bounded total norm. Moving the block is unitary conjugation. Partition the Heisenberg window into \(O(h'/H)\) blocks. For each fixed \(a\ne0\) this gives \(\operatorname{Avg}_m\sum_{b\ne0}|c_{ba}(m)|^2\le C/H\); adjoint symmetry provides the same for fixed \(b\). Fejér weights are bounded by \(1/h'\). A union bound over the selected rows and columns completes the proof.

## Bare reference and exact residue-return consequence

For \(c_a=c_{aa}\), displacement Parseval gives
\[
 \sum_a |c_a(m)|^2=N^{-1}\sum_d\left(\sum_x |U^m_{x,x+d}|^2\right)^2.
\]
The remaining terms are the nonnegative within-displacement variance. For the bare map the diagonal echo modulus is one when the conductor of \(a\) divides \(g_m\), zero otherwise. Here \(g_m=1\) if \(5\nmid m\), and \(g_m=41^{\min(n,1+v_{41}(m/5))}\) otherwise, from the exact metaplectic support and entry modulus. A fixed nonzero conductor \(k\le n\) has \(40\cdot41^{k-1}\) labels and bare resonance density \((5\cdot41^{k-1})^{-1}\), so contributes exactly 8 in a period, and also in the normalized triangular average at \(h=8T\) (uniform weights by residue modulo \(T\)). These are genuinely present bare contributions removed on the actual map in the long average.

For \(C_j\) the projection to operator blocks by position residue modulo \(41^j\), let \(\delta_j(m)=\|(I-C_j)U^m\|_2\) with normalized norm. The actual probability \(B_j(m)=1-\delta_j(m)^2\) of returning to the same residue is \(41^{-j}\sum_{\mathrm{cond}(a)\mid41^j}c_a(m)\) by orthogonality. Jensen and the frame yield \(\operatorname{Avg}|B_j-41^{-j}|^2=O(1/H)\) for every \(j\). Since \(B_j\) decreases with \(j\), split at \(k=\min(n,\lceil\tfrac12\log_{41} H\rceil)\) to obtain the simultaneous estimate
\[
 \operatorname{Avg}\max_{0\le j\le n}|B_j(m)-41^{-j}|^2
       =O((1+\log H)/H).
\]
For \(j\ge k\) use \(0\le B_j\le B_k\), and for earlier indices sum the squared errors. This is a true typical-time absolute probability estimate, not a relative estimate for small residues. The high-conductor bulk and rare exceptional clocks are open; no signed far-sector or limiting canonical form factor follows.
