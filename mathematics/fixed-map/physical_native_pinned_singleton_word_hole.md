# Exact word-hole determinant and the three-site threshold

**BGS-TRACE-759.** 15 December 2026. A uniform separation of fully matched and very short partial matches in the original signed band. This is separate from the fine-bin dephasing proof: the alphabet here consists of the individual sites, and the detector is the exact Schur/cluster logarithm. Inputs are the pinned zero-character physical unitary on every sufficiently large odd N, the elementary entry bound \(\max|U_{ij}|\le3/\sqrt N\) from fixed_power_plane_comb_flatness.md §§1,3 and the one-step analytic amplitude, plus physical_native_full_position_frame.md (TRACE-750). All traces below are ordinary unless explicitly divided by N.

## G1. Uniform signed law

Use \(\mathscr T_m\) as in [fine matching E1](physical_native_pinned_fine_matching.md). Fix any one x start (possibly depending on m,N). Let \(A_r\) mean that the chronological **site** word of length r there occurs anywhere on the y circle. Put \(Z_r=A_r^c\). Uniformly over all simultaneous choices of r in the following range,
\[
 \sum_{5N/4\le m\le7N/4}
   \sup_{3\le r\le m}
     \left|\mathscr T_m(A_r)-\frac m{N^2}\right|=o(1).              \tag{G1}
\]
Thus \(\sum_m w(m/N)\mathscr T_m(A_r)=4+o(1)\), and
\(\sum_m w(m/N)\mathscr T_m(Z_r)=V_N-4+o(1)\)
for the squared tent, even for an adaptive deterministic choice of the lengths per clock (not after observing a microscopic path). If L is the longest y match at this x start, \(0\le L\le m\), the same proof by summation by parts gives leading mass \(m/N^2\) at \(L=m\) for uniformly bounded-variation tests vanishing on \(L<3\), in the summed error sense of (G1). In particular the entire range \(3\le L<m\) has negligible signed mass. This is not a statement about variation of the signed measure itself or about the remaining three values \(L=0,1,2\).

## G2. Exact cyclic word-hole formula

Write \(r=R+1\ge2,\ w=(w_0,\ldots,w_R),\ a=w_0,\ b=w_R\). Let \(c_{w,g}=\prod_{j=1}^g U_{w_j,w_{j-1}}\), \(c_w=c_{w,R}\). Put \(t_m=\operatorname{Tr}U^m\) and
\[
 a_w=c_w(U^{m-R})_{a,b},\qquad \sum_w a_w=t_m.
\]
Let \(H_m(w)\) be the ordinary y trace omitting every path in which w occurs at any start, using U (conjugate the result in \(\mathscr T_m\)). For a formal indeterminate z put
\[
 C_w(z)=\sum_{\substack{1\le g<R\\w_i=w_{i+g}\ (0\le i\le R-g)}}
           c_{w,g}z^g,\qquad
 D_w(z)=c_w z^R[(I-zU)^{-1}]_{a,b}.
\]
Then
\[
 H_m(w)=t_m-m[z^m]\log(1+C_w(z)+D_w(z)).                           \tag{G2}
\]
Indeed expand the product of the complements of all occurrence indicators. For k marked distinct cyclic starts order them from a distinguished one; the m choices of this root overcount each k-set exactly k times. Conditional on the positive gaps \(g_1+\cdots+g_k=m\), a gap \(g<R\) requires precisely the self-overlap in the C sum, and contributes the product of the first g edges. For \(g\ge R\) one has the R prescribed edges and then a free connector from b to a of length \(g-R\), giving D. This includes \(g=R\), when the zero-step connector requires \(b=a\). Adjacent consistency suffices even for multiple overlaps since the prescribed intervals containing any lifted date are consecutive in the periodically repeated list and therefore agree transitively. Every edge is counted from its latest preceding prescribed start, using the corresponding prefix or free segment. Thus the nonempty intersection terms give \(\sum_{k\ge1}(-1)^k(m/k)[z^m](C_w+D_w)^k\), proving (G2).

Equivalently the formal hole determinant is
\[
 \det(I-zU)(1+C_w+D_w)
 =(1+C_w)\det(I-zU)+c_w z^R\operatorname{adj}(I-zU)_{a,b}.
\]
No zero-free radius or positivity of a nonunitary determinant is assumed.

## G3. A coefficient estimate uniform in the word length

Set \(P_j=(|(U^j)_{uv}|^2)_{uv}\), \(P=P_1\), and \(\rho=3/\sqrt N\). All \(P_j\) are doubly stochastic and \((P^R)_{ba}=\sum_{w:\,w_0=a,w_R=b}|c_w|^2\le9/N\) for \(R\ge1\). In particular \(\|a\|_{\ell^2(w)}^2=\operatorname{Tr}(P^R P_{m-R})\le9\), where here a in the norm denotes the vector \((a_w)\). We claim
\[
 \sup_{5N/4\le m\le7N/4,\ 2\le R<m}
 \left\|\Big([z^m]\log(1+C_w+D_w)-a_w\Big)_w\right\|_{\ell^2(w)}=o(1).
                                                                         \tag{G3}
\]
Split the logarithm as
\[
 \log(1+C_w)
  +\sum_{p\ge1}\frac{(-1)^{p+1}}p\,D_w^p(1+C_w)^{-p}.
\]

* Pure short gaps: every term at degree m in the first log needs at least two gaps since \(R<m\); one of them is at most \(m/2\). Hence its word has a period \(g\le m/2\), leaving at most \(mN^{m/2}\) words in the support. The absolute coefficient at each word is at most \((2\rho)^m\) by counting ordered compositions, making the resulting \(\ell^2\) cost superpolynomially small.
* Denominators: all coefficients of \(C_w\) are majorized in modulus by those of \(C^+(z)=\sum_{j\ge1}\rho^j z^j\). Thus \((1+C_w)^{-p}\) has common nonnegative coefficient majorant \((1-C^+)^{-p}\), of sum at z=1 at most \(2^p\) for large N. Its positive-degree sum is \(O_p(\rho)\) for fixed p. At \(p=1\) the denominator's constant term gives exactly \(a_w\); the other terms cost \(O(\rho)\) in \(\ell^2\) since every coefficient vector of D has norm at most 3 by the stochastic bound above.
* For \(p\ge2\), at any fixed composition \(j_1+\dots+j_p=n\) in the p free resolvent factors, put \(\varphi_j=\sum_{a,b}|(U^j)_{ab}|^4\le N\). Then
\[
 \left(\sum_w\left|c_w^p\prod_{i=1}^p(U^{j_i})_{a,b}\right|^2\right)^{1/2}
 \le 3\rho^{R(p-1)}
     \left(\frac{\varphi_{j_1}+\varphi_{j_2}}{2N}\right)^{1/2}.        \tag{G4}
\]
Indeed use \(|c_w|^{2p-2}\le\rho^{2R(p-1)}\), sum the remaining \(|c_w|^2\) at fixed endpoints, keep the first two matrix entries, and use \(2u^2v^2\le u^4+v^4\). The number of compositions at each residual degree \(0\le n\le m-pR\) is \(\binom{n+p-1}{p-1}\le m^{p-1}/(p-1)!\). With the denominator bound the total cost at p is at most
\[
     \frac{3\cdot 2^p}{p!}(m\rho^R)^{p-1}.                          \tag{G5}
\]
This is summable uniformly for \(R\ge2\) since \(m\rho^2\le63/4\). It sums from \(p=2\) to \(O(N^{-1/2})\) for \(R\ge3\).

At \(R=2\), for each fixed p we can discard the positive-degree denominator terms at cost \(O_p(\rho)\) by the same estimate, leaving \(n=m-2p\asymp N\). For a uniform composition of n into p nonnegative parts,
\(\Pr(j_1=j)\le(p-1)/(n+p-1)\) for every \(0\le j\le n\), likewise for \(j_2\). The interval conclusion of TRACE-750, applied to each initial site matrix unit in HS norm one and averaged over the N units, gives
\[
 \frac1{n+1}\sum_{j=0}^n\frac{\varphi_j}{N}=o(1).
\]
Indeed the centered diagonal output norm squared on the initial unit at b equals \(\sum_a |(U^j)_{a,b}|^4-1/N\), and the convergence is uniform in the unit inputs; use the corresponding unit rescaling in normalized HS. Consequently the last square root in (G4) averages to \(o(1)\) for fixed p by Cauchy. The summable (G5) gives (G3) also for \(R=2\).

## G4. From the coefficient estimate to the signed measure

By (G2),
\[
 \mathscr T_m(A_r)=\frac{m}{N^2}\sum_w a_w
              \overline{[z^m]\log(1+C_w+D_w)}
   = \frac{m}{N^2}\left[\operatorname{Tr}(P^R P_{m-R})+o(1)\right]   \tag{G6}
\]
uniformly as in (G3), by Cauchy. It remains to control the baseline without treating P as exactly flat. Let J denote the \(N\)-square matrix with all entries \(1/N\). From TRACE-750's fixed first-gap compression, \(\|P-J\|_{\rm op}\le1/2\) for large N. Moreover \(\|P-J\|_{\rm HS}^2\le9\), hence
\[
 \|P^R-J\|_{S_1}\le9\cdot 2^{2-R}\qquad(R\ge2).                    \tag{G7}
\]
For each fixed R the mean over the band of
\(\left|\operatorname{Tr}[(P^R-J)(P_{m-R}-J)]\right|\) tends to zero: take the singular value decomposition in (G7) and apply TRACE-750's uniform interval mean to the deterministic input unit vectors on the centered position-diagonal space, followed by Cauchy. These operators act on ordinary position vectors; the common HS normalization does not change the matrix norm. The trace equals \(\operatorname{Tr}(P^R P_{m-R})-1\). The absolute bound (G7) and \(\|P_j-J\|_{\rm op}\le1\) permit summing over **all** R, even though only finitely many fixed R use the interval estimate at any chosen precision. Thus the mean of the supremum also tends to zero, proving (G1).

## G5. The residual sign and the shorter detectors

For a fixed \((m,r)\) with \(r\ge3\), the remaining exact problem at the aggregate scale is visible as
\[
 N^2\mathscr T_m(Z_r)
   = a^*(\mathbf1\mathbf1^*-mI)a+o(m)
\]
uniformly by (G3), writing \(a=(a_w)_w\) and \(\mathbf1\) for the all-ones vector on site words. In particular neither a positive-semidefinite hole mass nor termwise positivity is available: the form has one positive direction and is negative on its orthogonal complement. The summed scalar projection \(\mathbf1^*a=t_m\) still decides the sign. A flat Fourier matrix of order four up to phase (the normalized discrete Fourier transform) has exactly flat one-step entries and perfect two-step equality transfer for singleton labels, yet \(|z_m|=1\) at \(4\mid m\). This last comparison is only a warning about insufficient one-step information, not a physical counterexample or an assertion of TRACE-750 for Fourier matrices.

At \(r=2\) the detector becomes the exact rank-one edge deletion
\[
 \det(I-zU)\bigl(1+z U_{ba}[(I-zU)^{-1}]_{a,b}\bigr)
   =\det\bigl(I-z(U-U_{ba}|b\rangle\langle a|)\bigr).
\]
Here (G5) no longer gives a uniform tail: \(m\rho^R\asymp\sqrt N\). Deleting an individual off-diagonal entry is not a unitary or necessarily contractive operation. At \(r=1\), in contrast, avoiding one site a gives the proper compression determinant
\[
 \det(I-zU_{\widehat a,\widehat a})
       =\det(I-zU)[(I-zU)^{-1}]_{aa}.
\]
It is contractive but the single-site return process remains at full strength on the \(1/N\) angular scale. Thus (G1) localizes the unknown part to *at most two* initially prescribed letters, not to an arbitrary mesh of growing comparisons. No estimates of the three shorter maximum lengths \(L=0,1,2\) separately, the full V, or the primitive-orbit complement follow.
