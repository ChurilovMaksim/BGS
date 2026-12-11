# Actual diagonal fields and independent opposite orientations at one clock

**BGS-TRACE-561 (scoped).**

Retain exactly the [literal native one-step map and sheet conventions](physical_native_four_sheet_coordinate_law.md). Two genuine physical coordinate tests require more than the bulk field alone.

1. Choose any integral cyclic shifts \(l_N\) with \(l_N/N\to b\) modulo one, and restrict to the **single cyclic diagonal** \((j,j+l_N)\) with \(j\) uniform. Conditionally on the uniform macroscopic coordinate \(x\), all the four underlying sheet phases are again independent Haar; the local entry field for any fixed neighbor list is (2) of the bulk proof at \((x,x+b)\), with the usual deck gluing. In particular this applies to the actual diagonal \(l_N=0\) used by the trace. Write \(L(b)=\lim N\sum_j|U_N(j,j+l_N)|^4\) and \(L_{\rm bulk}=\lim\sum_{j,k}|U_N(j,k)|^4\). Then
\[
 \left|\frac{L(b)-L_{\rm bulk}}{\tau^4}
       -\pi^4\Re\!\left[\left(\frac{19665133061}{3072000000000000}
                 +i\frac{261206701}{64000000000000}\right)e(b)\right]\right|
            <1.2\cdot10^{-19}.                                             \tag{1}
\]
At \(b=0\) the split is strictly positive even though the previous diagonal **mean** intensity has a negative fourth-order correction. The signed difference (1) is between two fourth powers distributed across coordinates, not two coherent traces.
2. On the full matrix sample both \((j,k)\) and its **transpose** \((k,j)\), with any fixed list of neighbors at each. Given \((x,y)\), the two local fields are independent copies of the four-phase construction with their respective deterministic weights/gradients at \((x,y)\) and \((y,x)\). Thus all eight underlying phases are conditionally Haar, not just orthogonal in one correlation. Coordinates within each orientation still use the same four phases. This describes basis-dependent local reciprocity, not antiunitary-symmetry classification or spectral CUE.

## Restriction to one actual diagonal

Write \(P(X)=\sum n_rX^r\) for any nonzero integer character. If \(P(1)\ne0\), the bare phase restricted to \(y=x+b\) has a nonzero quadratic coefficient; its curvature cannot be canceled identically by a periodic correction. The lifted correction \(R\) has modes of the form \((p-3l/4,l/4)\) with \(p,l\in\mathbb Z\) at **every** order: exact gluing \(R(x+1,y+3)=R(x,y)\) and 4-periodicity force this frequency lattice. Along the line their horizontal frequencies are \(p-l/2\), their \(b\)-factor is \(e(lb/4)\), and a sheet combination multiplies them by \(P(i^l)\).

Suppose now \(P(1)=0\), \(P(i)\ne0\). At the half-integer frequency \(17/2\) only odd \(l\) can participate. Split its coefficient as \(A(t,b)P(-i)+B(t,b)P(i)\) by the residue projections on the four deck translates. At first order the **only** contribution is \(p=8,l=-1\), so \(A=t\,c_{8,-1}e(-b/4)/(2\pi)+O(t^2)\), \(B=O(t^2)\). The competing \(l=+1\) would require the absent oblique \(p=9\). The error bound on either projected coefficient follows separately from the analytic sup norm of the restricted action tail (the normalized deck projection costs at most one), uniformly for all real \(b\). At the literal pin \(|A|>|B|\), and \(|P(i)|=|P(-i)|\) because the integer coefficients are real. Therefore the exact coefficient cannot vanish, however large \(n\) is. If \(P(1)=P(i)=0\) then \(n=a(1,-1,1,-1)\) with \(a\ne0\). For that one remaining sector at line frequency 17, the first nonzero term is the unique order-two product \((8,-1)+(8,-1)\), of magnitude \(35|c_{8,-1}|^2|t|^2/8\) before the deck factor; \(l=+2\) would need horizontal total 18 instead of the maximal 16. The other even class \(l=0\bmod4\) is killed. These literal comparisons use the [same uniform tail](physical_native_four_sheet_coordinate_law.md), at most \(2\cdot10^{-11}(|t|/10^{-12})^d\) at order \(d\), so they are uniform in \(b\). The true combined phase never restricts to an affine function. A one-dimensional version of the lattice gradient argument proves the limit, stable when \(l_N/N\to b\). Real unwrapped \(y=x+l_N/N\) can be used in the WKB sum by its exact deck identities; the four-phase law does not assign physical meaning to an individual sheet label at a seam. The WKB and finite-shift Taylor errors are uniform on this enlarged chart.

## The signed fourth-order split

The diagonal law expresses \(L(b)\) as the line integral of \(V=2W^2-\sum w_r^2\), and the bulk law as its area integral. \(V\) is 1-periodic in \(x,y\) after summing the sheets. For its Laurent modes \((p-3l/4,l/4)\), only \(l\in4\mathbb Z\) survive the sheet sums; evaluation along the line followed by integration in \(x\) retains \(p=l/2\). The bulk integral keeps only \(l=p=0\). Time order \(n\) uses \(|l|\le n\) by the HJ recursion; hence the first possible difference is precisely \((p,l)=(2,4),(-2,-4)\) at order four. A raw singular-value analogy or the lower-order position kernel alone would not give the sign.

Here is a short reproducing algebra over \(\mathbb Q(i)\). In the \(l=n\) portion of \([t^n]R\) factor out \((2\pi)^{n-2}\), write the remaining horizontal Laurent polynomial \(r_n(X)\), and let \(C(X)=\sum_p c_{p,1}X^p\). Put \(D_n X^p=(3n/4-p)X^p\), \(v_n=D_nr_n\), \(u_n=(n/4)v_n\); the top part of \([t^n]w\) before the sheet shifts is \((2\pi)^n u_n(X)\). The HJ equation gives
\[
 r_1=C,\quad r_2=Cv_1/2,\quad r_3=C(v_2+v_1^2/2)/3,\quad
 r_4=C(v_3+v_1v_2+v_1^3/6)/4.
\]
Indeed \(nr_n=C[s^{n-1}]\exp(\sum_{j\ge1}s^j v_j)\), from substituting \(P_0+\partial_x R\) into the \(l=1\) Fourier modes with \(s=2\pi t\). The negative top is the complex conjugate under frequency reversal. Writing \(w_r=1/4+d_r,\ W=1+D\), the whole integrand is \(7/4+(7/2)D+2D^2-\sum d_r^2\); \(D\) starts at order four because the vertical derivative kills \(l=0\). Thus the complex coefficient multiplying \(\pi^4 e(b)\) inside the real part in (1) is
\[
        32[X^2]\{14u_4-4(2u_1u_3+u_2^2)\}.
\]
The replay computes this by **two** independent Taylor methods: the displayed top-harmonic Bell polynomials and the full signed 2D Laurent HJ recursion for 32,145,357,607 nonzero action coefficients at orders 1--4. It simultaneously recovers the [previously published diagonal mean coefficient](coordinate_return_quartic.md) \(-25823/4800000000000\) after dividing by \(\pi^4\). On the same radius \(T=10^{-12}\), the analytic continuations of area and line averages each have modulus \(<3\). The difference's terms of degree at least 5 are bounded by \(12(|t|/T)^5\) at the pin; division by \(\tau^4\) proves the stated uniform remainder (with strict inequality).

## Simultaneous two-orientation nonresonance

For two integer character polynomials \(P,Q\) of degree \(<4\), the combined forward and transposed phase is \(\sum n_rS_r(x,y)+\sum m_s S_s(y,x)\). Since the bare quadratic is symmetric, nonzero \(P(1)+Q(1)\) leaves nonzero mean curvature. On its zero-sum subspace, suppose the combined phase were affine. Write \(\widehat R_{ab}\) for its sheet-zero correction Fourier coefficient at \((a/4,b/4)\). Exact gluing gives \(a\equiv b\bmod4\) for every nonzero coefficient. Testing the combined correction at \((a/4,b/4)\) and its transpose yields the same \(2\times2\) matrix with diagonal \(\widehat R_{ab}\), off-diagonal \(\widehat R_{ba}\) acting on \((P(i^b),Q(i^b))\). Three strict diagonally dominant witnesses suffice:
* \((a,b)=(29,1)\): the diagonal coefficient is \(c_{8,1}t/(2\pi)+O(t^2)\), while the transposed one requires \(l=29\) and has no first-order contribution.
* \((58,2)\): the diagonal is \(-29 c_{8,1}^2t^2/8+O(t^3)\); the transposed one requires \(l=58\), absent through degree two.
* \((36,0)\): the diagonal coefficient is \(c_{9,0}t/(2\pi)+O(t^2)\), \(c_{9,0}=i/800\); the transposed one requires \(l=36\), absent to first order.

All dominance margins hold at the prescribed \(\tau\) by the same Cauchy tail, independent of \(P,Q\). Hence both polynomials vanish at \(1,i,-1\), and by reality at \(-i\), forcing both zero. The 2D lattice alias lemma gives the full eight-phase Haar law with continuous base tests; (4) and Taylor expansion give the conditional independence of the two opposite local fields. This argument does not assert such independence on the very diagonal where the two entries coincide.
