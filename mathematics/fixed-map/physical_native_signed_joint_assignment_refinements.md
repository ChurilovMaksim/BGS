# Deterministic labels and shrinking radius slack for signed assignment records

**BGS-TRACE-622 supplement.** Either may be used separately. The deterministic-label option still uses polynomial counts and soft binomial records; the *bins* are not hard.

## 1. Deterministic labels in the joint switch-deficit certificate

In [the joint certificate](physical_native_signed_joint_assignment_certificate.md) §3 the entire tentative-label construction can be removed. Recall \(G_m=\operatorname{Fix}(L^m)\), \(\log|G_m|=O(m)\). Partition the **bare** torus into a half-open product grid of mesh \(1/\lceil m^C\rceil\). Assign each bare square to the physical fine-grid cell containing the image of its center under \(\chi\), with the established half-open convention. By Hölder continuity, choose \(C\) so large that every image point in a square is within \(m^{-30}\) of its assigned physical cell. This gives one deterministic label per date on every pair. It agrees with the hard physical assignment away from the seam neighborhoods of §4.

Each coordinate projection of \(G_m\) is a cyclic grid of order \(Q\le|G_m|\). The normalized discrete Fourier coefficient of an interval on this grid is at most 1 at zero and, at \(k\ne0\), at most
\[
           (Q|\sin(\pi k/Q)|)^{-1}
                    \le [2\min(k,Q-k)]^{-1}
\]
by the geometric sum. Its Wiener norm is \(O(1+\log Q)=O(m)\). Pulling back to \(G_m\) preserves the bound, and the product bound gives \(O(m^2)\) for any bare square. Each physical cell label indicator is a union of at most polynomially many bare squares, hence has polynomial Wiener norm. Composition with \(L^i\) is an isometry of that norm.

Run the same zero-subtracted Jackson approximation on the actual deterministic core-word counts and the same block Jackson approximation on the actual raw counts. The errors in the two scores are uniformly \(O(m^{-b})\) before and after the affine shift and normalization to \([0,1]\). In the norm calculation there is no expectation: a cell count has polynomial Wiener norm and a core-word count at most \(m\) times a product of \(\ell\) such bounds. The stated Wiener exponents remain valid. Equation (7) of the joint note now holds with **\(C_0,S_0\) themselves** in place of their expectations, and (1) holds with **1 rather than 4** in both terms (after enlarging the fixed \(C\) in \(e_m\)). The positive typicality argument is unchanged. This option is advantageous for deterministic geometry, while the Fejér version additionally has a small exact ambient Fourier support; interval indicators generally do not.

## 2. Radius slack tending to zero in the unrestricted deficit record

In [the original signed soft estimate](physical_native_signed_soft_assignment_variation.md) §4 fix \(c>0\). Replace the block side count \(l\) by \(\lceil m^{b+c}\rceil\), the fine side \(s\) by \(1/(lH)\) with \(H=\lceil C_0m^c/(l\delta)\rceil\), and the Jackson order \(d\) by \(\lceil m^{1/2+b+c}\rceil\). Then \(s\asymp\delta m^{-c}\) and \(4\sqrt2\,s\le\delta m^{-c}\), taking \(C_0\) sufficiently large. The total fine-cell count \(K\asymp m^{1+2c}\). In the original proof each projected matching edge now spans \(O(m^c)\) cells, hence the averaged cut fraction is \(O(m^c/l)=O(m^{-b})\). The upper matching radius is \(\delta(1+m^{-c})\). The capacity error divided by \(m\) is still \(O(\sqrt K/d+K/d^2)=O(m^{-b})\), and the Jackson normalization ratio differs from one by \(O(m^{-2b})\). The Fejér exponent can be taken arbitrarily large, so it remains negligible in this deterministic comparison. Thus uniformly on all pairs
\[
 \frac{J_{\delta(1+m^{-c})}}m-Cm^{-b}
       \le p_J\le\frac{J_\delta}m+Cm^{-b},\qquad
 \sum_{r=0}^{\lceil m^a\rceil}|Z_r|
       \le N^2\exp(Cm^{1/2+3(b+c)+a}\log m).
\]
Choose \(3(b+c)+a<1/2\), for instance \(a=b=c=1/16\). The unsupported-date construction similarly permits an \(m^{-c}\) relative transition layer without changing its stated exponent, since it only increases the polynomial Lipschitz constant of the initial cutoff. All constants are uniform on compact positive ranges of \(R=\delta\sqrt N\). In particular averaging the normalized injective score over such a range approximates the corresponding average of the hard normalized deficit to \(O(m^{-b}+m^{-c})\) pointwise on every pair by monotonicity in \(R\). This is not a signed replacement estimate: the approximation error must not be multiplied by the entire absolute pressure mass and treated as negligible.
