# Cyclotomic rigidity of the pinned canonical observable on the whole 41-power tower

Candidate mathematical result; no statement about a value or existence of a microscopic limiting law. The proof below separates a metric estimate on generators from exact specialization at the physical time.

## 1. Statement

Let \(p=41\), \(N=p^n\), \(G=(\mathbb Z/N\mathbb Z)^\times\), \(\zeta=e^{2\pi i/N}\), \(h=2^{-1}\pmod N\). Use the literal zero-boundary matrices \(A_u,M_u\) of TRACE-1516: apply \(\zeta\mapsto\zeta^u\) fixing \(i\) to their algebraic input data; sign choices for \(\sqrt N\) have no effect here. Set \(U_u(s)=e^{isA_u}M_u\). For real \(s\) write
\[
I_{u,m}(s)=|\operatorname{Tr}U_u(s)^m|^2,\qquad
C_u(s)=N^{-2}\sum_{m\ge1}w(m/N)I_{u,m}(s),\quad
w(z)=16(1-4|z-3/2|)_+^2 .
\]
Then, for every \(n\ge3\) and every nonzero real algebraic \(s\), in particular the literal \(s=10^{-80}N\):

1. **The complete canonical orbit is free:** the \(\varphi(N)\) numbers \(C_u(s)\) are pairwise distinct. No rational convex combination which gives positive weight to a twist distinct from \(u\) equals \(C_u(s)\).
2. Given any common algebraic filter \(F_u(s)=\sum_{m=1}^H c_m I_{u,m}(s)\), \(c_H\ne0\), \(F_u(s)\ne F_v(s)\) if \(v\ne\pm u\). This includes every nonzero individual clock (replace a negative clock by its absolute value). For every individual clock \(5\nmid m\), even \(v=-u\) is excluded; for these clocks the result in fact holds for \(n\ge2\). We do not exclude the negative twist at every individual resonant clock.
3. **Uniform metric statement, in the conjugate-generator ensemble only:** with \(D(u)=\operatorname{diam}A_u\) and the uniform probability measure on \(G\),
\[
 n\ge152,\quad t\ne\pm1
 \ \Longrightarrow\
 \|D(\cdot)-D(\cdot\,t)\|_{L^2(G)}\ge 1/560000.
\]
At every \(n\ge3\), the exact multiplicative period group of \(D\) is \(\{1,-1\}\).

### Dependencies and comparison

- BGS-FM-001: literal model and Weyl convention. BGS-FM-008: simple spectrum of \(A_1\) and nonzero eigenbasis minors for \(M_1\), transferred algebraically to each twist as in BGS-TRACE-1516.
- [BGS-TRACE-1516](../fixed-map/native_prime_power_galois_projective_nonisospectrality.md): the raw 32 Weyl coefficients, algebraic twist convention, and sparse prime-power cyclotomic argument. Its conclusions are projective *spectral* nonisospectrality, not all-twist scalar clock separation.
- [BGS-TRACE-1519](../fixed-map/native_galois_diameter_all_clock_exact_intensity.md): the raw Jacobi entries, derivative estimates, and the proved bound \(D(u)<2.009\) when \(1/3<(7u\bmod N)/N<2/3\), \(n\ge3\). Its exact scalar intensity and weighted conclusions compare the literal sample with this roughly one-third subset only.
- External input: [S. A. Popescu, *A simple and self-contained proof for the Lindemann-Weierstrass theorem*, Theorem 3.2](https://arxiv.org/abs/2306.14352). We use algebraic **linear** independence of exponentials of distinct algebraic numbers. Characters of cyclic groups, elementary one-variable Fourier series and the prime-power cyclotomic polynomial otherwise suffice. The calculation of the bare Weyl trace below is supplied rather than imported. No claim of external priority is implied.

## 2. Passing an exact equality to all algebraic conjugates

For possibly complex \(s\), use the holomorphic extension \(I_{u,m}(s)=\operatorname{Tr}U_u(s)^m\operatorname{Tr}U_u(s)^{-m}\). This is the physical intensity on the real axis. The spectral projectors of the algebraic Hermitian generators are algebraic, so each extension is a finite sum \(\sum_\nu b_\nu e^{is\nu}\) with algebraic coefficients and real algebraic frequencies. At nonzero algebraic \(s\) equality of two such expressions implies equality of their *formal* collected coefficient lists by Lindemann-Weierstrass. An automorphism extending \(\zeta\mapsto\zeta^g,\ i\mapsto i\) can be applied to the coefficients **and their frequency labels** of that identity. Projectors are algebraic rational functions of a matrix and its roots; inverses, not antiholomorphic conjugation, give the second factor. A sign from \(M\)'s algebraic normalization cancels between a trace and its inverse. Thus an equality at indices \(u,v\) transfers to an identity at \(gu,gv\) with the correspondingly transformed filter coefficients. No automorphism is applied to numerical entries of \(e^{isA}\), and no extension is assumed to commute with complex conjugation on arbitrary splitting fields.

By FM-008/TRACE-1516, the top and bottom \(A_g\) eigenvalues are simple and the respective diagonal entries of \(M_g\) in its orthonormal eigenbasis are nonzero. The same holds for \(M_g^{-1}=M_g^*\). In the \(m\)-step trace, frequency \(m\max\operatorname{spec}A_g\) arises only by retaining the maximal state at every step and has nonzero coefficient. In the inverse trace the highest is \(-m\min\operatorname{spec}A_g\) in the same manner. Hence the top frequency of the filtered sum is exactly \(H D(g)\): no lesser clock can reach it and its coefficient is nonzero even after transformation of \(c_H\). An equality at distinct samples therefore implies
\[
D(g)=D(gt)\quad\text{for **all** }g\in G,\qquad t=v/u .
\tag{1}
\]
This inference does not assert that \(D(u)\ne D(v)\) already in the original embedding.

## 3. Two open sets for the generator diameter

The small-diameter set \(J=\{u:(7u\bmod N)/N\in(1/3,2/3)\}\) has \(D(u)<2.009\) by TRACE-1519. For the other side define \(\delta=1/2000\) and \(I=\{g:|(hg\bmod N)/N-1/2|<\delta\}\). Then \(g\) has an odd integer representative \(g'=2(hg\bmod N)-N\) with \(|g'|<N/1000\). We claim
\[
                         D(g)>2.023\qquad(g\in I,\ n\ge3).              \tag{2}
\]
Write \(d(q)\) for the actual diagonal and \(r(q)\) for the actual positive coupling envelope. At \(q_0=3/7\), \(d(q_0)=0.9,\ d'(q_0)=0,\ r(q_0+1/2)>3.798\). We use \(\|d''\|_\infty<2500,\ \|r'\|_\infty<102,\ \|d'\|_\infty<56\) from TRACE-1519. Since \(g\) is a unit, choose \(x_0\) so \(g x_0/N\) is within \(1/(2N)\) of \(q_0\) on the circle. On five consecutive positions \(x_0-2,\ldots,x_0+2\), the diagonal is greater than \(0.9-1250(2/1000+1/(2N))^2>0.8949\). The four raw midpoints lie within \(1.5/1000+1/(2N)<0.00151\) of \(q_0+1/2\): here \(g'h/N=g'/2+g'/(2N)\) and oddness is essential. Thus each internal \(r\) exceeds \(3.64\). A five-site flat vector with successive phase ratio \((-3+4i)/5\) aligns the bonds \((-3-4i)r/1000\); its Rayleigh quotient exceeds \(0.8949+(4/5)(3.64/100)>0.924\). A single site whose \(g x/N\) is closest to \(1/2\) bounds the bottom by \(-1.1+28/N<-1.09959\). These strict rational comparisons hold for all \(N\ge68921\), proving (2).

## 4. Inverse arithmetic of the diameter period

The units modulo an odd prime power are cyclic. A period \(t\) with \(p\mid\operatorname{ord}(t)\) generates a subgroup containing all \(1+kN/p\). But \(g=1\) is in \(I\) and the index \(1+38N/p\) is in \(J\), since \(7(1+38N/p)/N\bmod1=20/41+7/N\). This contradicts (1). If \(p\nmid\operatorname{ord}(t)\), its order divides \(40\). Unless \(t=\pm1\), its subgroup contains the subgroup of order \(d=4\) or \(d=5\). It suffices to find, for one generator \(z\) of each, a \(g\in I\) for which \(gz\in J\).

For n≥22 here is an exact low-frequency equidistribution argument. Let \(f(x)=(1-\|x-1/2\|/\delta)_+\), \(b(y)=(1-6\|y-1/2\|)_+\), where norms are distance to the nearest integer; apply them to \(x=hg/N,\ y=7zg/N\pmod1\). Their means are \(\delta\) and \(1/6\). The triangular function of radius \(a\) has Fourier coefficients \((-1)^k a\,\mathrm{sinc}^2(\pi ak)\) with \(\mathrm{sinc}(x)=\sin(x)/x\). Their absolute sum is one by evaluating at \(1/2\); absolute sum for \(|k|>K\) is at most \(2/(\pi^2a K)\). The mean over units of \(e_N((hk+7zl)g)\) vanishes unless \(p^{n-1}\mid k+14zl\): subtract the geometric sum over multiples of \(p\) from the sum over all residues. With \(K=10^7\), no nonzero pair \(|k|,|l|\le K\) satisfies this condition. Indeed \(z\) has order \(d\) mod \(p\), hence \(\Phi_d(z)=0\bmod N\) (use geometric factorization; the complementary factors are units). It follows that \(p^{n-1}\mid\Phi_d^{\rm hom}(-k,14l)\). The latter is a nonzero integer (no rational root; if \(l=0\) use the leading term), with modulus at most \(5(14K)^4<41^{21}\). Consequently
\[
\mathbb E_g f(x)b(y)\ \ge\ {1\over12000}-{2(2000+6)\over\pi^2 K}
 \ >\ {1\over40000}.                                             \tag{3}
\]
Thus a positive proportion is in the two required arcs. The same calculation gives (3) for any multiplier for which no such low-frequency congruence holds.

For \(3\le n\le21\), take \(z_d=(6^{41^{n-1}})^{40/d}\bmod 41^n\); \(6\) has order \(40\) mod \(41\), so this is a generator of the unique order-\(d\) subgroup at level \(n\) (Euler, and reduction mod 41). The following witnesses give \(g_4,g_5\), respectively. Check oddness, \(41\nmid g_d\), \(1000g_d<N\), and \(N<3(7g_d z_d\bmod N)<2N\):
\[
\begin{array}{c|rrrrrrrrrr}
n&3&4&5&6&7&8&9&10&11&12\\
g_4&3&5&3&1&5&45&1&25&5&1\\
g_5&1&7&19&9&9&1&1&5&11&15\\ \hline
n&13&14&15&16&17&18&19&20&21\\
g_4&5&3&9&5&1&5&3&1&35\\
g_5&5&7&1&5&1&11&5&189&15
\end{array}
\]
This excludes every period outside \(\{\pm1\}\). In fact \(-1\) really preserves \(D\): if \(P\) reverses position, the literal Jacobi entries give \(A_{-g}=\overline{P A_g P}\); in the upper bond this uses \(-x-1+h\equiv-x-h\). This is an antiunitary equivalence of generators, not a Floquet intensity symmetry. This proves part 2 up to the extra nonresonant claim.

## 5. Exact first response of the scalar intensity (including the sign)

Use raw Weyl labels \(v=(a,b)\), \(T_g(a,b)\psi(x)=e_N(gb(x+ha))\psi(x+a)\). They have cocycle \(e_N(gh\det(v,w))\), \(M_gT_g(v)M_g^{-1}=T_g(Sv)\) directly from its quadratic kernel, and \(A_g=\sum c_{a,b}T_g(a,b)\), with \(c\)'s independent of \(g\). Write \(S^m=\left(\begin{smallmatrix}A&2B\\B&A\end{smallmatrix}\right)\), \(A^2-2B^2=1\). At \(p=41\) take the lifted root \(r=\sqrt2\) with residue 17 and put \(\lambda=3+2r\). Mod 41, \(\lambda=-4\) has order 5. Moreover \(A_5=3363,\ B_5=2378\), so \(\lambda^5-1=(3362+2378r)\) is divisible by \(41\) exactly once. Binomial expansion shows that the order at level \(n\) is \(T=5p^{n-1}\). If \(5\nmid m\), then \(\lambda^m-1\) and \(\lambda^m+1\) are units, so \(I-S^m\) is invertible and \(\kappa_m=B/[4(A-1)]=(\lambda^m+1)/[4r(\lambda^m-1)]\) is a unit.

Let \(w_0=(I-S^m)^{-1}v\). Conjugating \(M_g^m\) by \(T_g(w_0)\), and using the cocycle, gives
\[
{\operatorname{Tr}(T_g(v)M_g^m)\over\operatorname{Tr}M_g^m}
=e_N\big(g\det(w_0,S^mw_0)/2\big)
=e_N\big(g\kappa_m(2b^2-a^2)\big).
\]
To justify division, the trace identity before division shows all \(N^2\) Weyl coefficients have the same modulus; Weyl Parseval for the unitary gives \(|\operatorname{Tr}M_g^m|=1\). For the second equality use \(Q_0(w)=w_a^2-2w_b^2\), \(\det(w,S^mw)=B Q_0(w)\), \(Q_0((I-S^m)w)=2(1-A)Q_0(w)\). Ordinary cyclic differentiation now gives
\[
 I'_{g,m}(0)= i m\sum_{j\in E} d_j
 \big(\zeta^{g\kappa_m j}-\zeta^{-g\kappa_m j}\big),
\quad
\begin{array}{c|rrrrrrr}
j&2&72&98&128&71&97&127\\ \hline
1000d_j&100&-50&900&-50&3&6&3
\end{array}                                                     \tag{4}
\]
Indeed aggregate \(\sum c_{a,b}X^{2b^2-a^2}\) in the Weyl formula of TRACE-1516. The four real diagonal contributions produce the first four terms. The \(a=\pm1\) bonds give \(-3/500\) at each of \(j=-1,+1\), which cancel upon antisymmetrization, and the last three displayed terms. The paired imaginary diagonal coefficients cancel.

For \(5\mid m\), \(S^m=I\bmod41\). All translations with label \((N/41)w_0\) then commute exactly with \(M_g^m\). For each of the 32 nonzero generator labels \(v\), \(v\ne0\bmod41\), choose \(w_0\) with \(\det(w_0,v)\not\equiv0\bmod41\). Conjugation of \(T_g(v)M_g^m\) multiplies its trace by a nontrivial 41st root of unity, so its trace vanishes and \(I'_{g,m}(0)=0\).

For \(5\nmid m\), reduce the difference of (4) at two twists to the group algebra \(\mathbb Q[X]/(X^N-1)\) after omitting the common \(im\). Its support is at most \(28<41\). Any nonzero polynomial of degree \(<N\) divisible by \(\Phi_{41^n}(X)=\sum_{j=0}^{40}X^{jN/41}\) has at least 41 nonzero terms, because a quotient of degree \(<N/41\) produces disjoint 41-term copies. Thus equality after evaluation at \(\zeta\) would force equality in the group algebra. The unique coefficient \(+900/1000\) sits at \(98g\kappa_m\), as within one set the small exponents \(\pm E\) do not wrap for \(n\ge2\). Since 98 and \(\kappa_m\) are units, the two twists must be equal. Different derivatives imply different formal functions, and Lindemann-Weierstrass implies different physical values at every nonzero real algebraic \(s\).

## 6. The negative twist for the entire physical canonical window

Let \(T'=T/41\) (\(n\ge2\)), and for residues \(a\bmod T\) define the real rational fold
\[
 W(a)=\sum_{m\equiv a\bmod T}m\,w(m/N)
\]
where the summand is zero off the positive support. The map \(a\mapsto\kappa_a\) is injective for \(5\nmid a\) mod \(T\), \(\kappa_{-a}=-\kappa_a\), and \(\kappa_a\equiv\kappa_b\bmod N/41\) iff \(a\equiv b\bmod T'\). Indeed the displayed fractional linear map has unit determinant up to unit denominators there, and \(\lambda\)'s orders at the two levels are \(T,T'\). In the rational coefficient space on \(G\), take \(v_{\kappa_a}=W(a)-W(-a)\) on these four classes of residues mod 41, zero elsewhere. For each unit \(j\) use \(P_j e_k=e_{jk}\), and let \(L=\sum_{j\in E}d_j P_j\). Write \(\mathrm{ev}(v)=\sum_{k\in G}v_k\zeta^k\). Then \(C'_1(0)=iN^{-2}\mathrm{ev}(Lv)\). The kernel \(K_0\) of \(\mathrm{ev}\) on this **rational** space consists exactly of coefficient vectors constant on each lift fiber mod \(N/41\), by the same cyclotomic polynomial argument. This would not be a description of the numerical complex kernel on arbitrary real coefficient vectors. Every \(P_j\) preserves the rational kernel and acts isometrically on its quotient with the distance to the rational fiber-constant subspace in sup norm. This is a genuine norm on the rational quotient: fiberwise oscillation/2 computes the distance and is attained by rational midranges. Since \(0.9=|d_{98}|>\sum_{j\ne98}|d_j|=0.212\), the reverse triangle inequality on this quotient implies \(Lv\in K_0\) iff \(v\in K_0\).

The latter fails for an explicit reason specific to the **full stated tent**. Set \(a_j=1+jT'\), \(j=0,1,2,3\): these are all 1 mod 5 and their four \(\kappa_{a_j}\) lie in one lift fiber. For \(x=a_j/T\), all \(0<x<0.1\), including \(n=2\). In fact for all \(|x|<0.1\), at the integer sampling points,
\[
 W(xT)/N=h_0(x)=
 \sum_{q=11,12} F_{\rm L}((5/41)(q+x))
 +\sum_{q=13,14} F_{\rm R}((5/41)(q+x)),
\]
where \(F_{\rm L}(z)=16z(4z-5)^2\) and \(F_{\rm R}(z)=16z(7-4z)^2\). The support in \(q+x\) is \((10.25,14.35)\) with the kink at \(12.3\). Therefore \(h_0(x)-h_0(-x)\) is a cubic with leading coefficient \(2048(5/41)^3\ne0\). Four distinct \(x\)'s cannot give the same value of this cubic. Thus \(v\notin K_0\), and \(C'_1(0)\ne0\). The same holds at every twist, since \(\mathrm{ev}(P_g Lv)\) simply substitutes \(\zeta^g\) and all raw coefficients here are rational. Equation (4) also gives \(C'_{-g}(0)=-C'_g(0)\). Hence the full canonical filters at \(g,-g\) are distinct exponential polynomials, and their physical values differ by Lindemann-Weierstrass. Together with (1)–(3) this proves freeness of the complete canonical orbit.

If \(C_1(s)=\sum_t b_t C_t(s)\) with nonnegative rational \(b_t\) summing to one, formal specialization and transport give \(C_u(s)=\sum_t b_t C_{ut}(s)\) for every \(u\) at the same physical time: all filter and mixing coefficients are rational. Summing \(\sum_t b_t|C_u-C_{ut}|^2\) over \(u\) then gives zero by permutation invariance. Thus any \(t\) of positive weight fixes the value, and freeness forces \(t=1\). Relabel for any starting twist. This does not claim that arbitrary signed or embedding-dependent coefficients cannot represent the value.

## 7. Quantitative conjugate-generator rigidity

Fix \(K=10^7\) and \(n\ge152\). If at time multiplier \(t\) no nonzero pair \(|a|,|b|\le K\) satisfies \(p^{n-1}\mid a+14bt\), (3) gives a proportion \(>1/40000\) with \(g\in I,gt\in J\). Otherwise \(a,b\ne0\), \(d=v_p(a)=v_p(b)\le4\), and in lowest terms \(t\equiv A/B=-a/(14b)\bmod p^{n-1-d}\) with \(A,B\) prime to \(p\) and \(\max(|A|,|B|)\le14K\). If \(A/B\ne\pm1\), take \(k=28\). A second small alias \(p^{n-1}\mid a'+14b't^{28}\) would imply
\[
 p^{n-1-d}\mid a' B^{28}+14b'A^{28}.
\]
This integer is nonzero: the reduced fraction \(A^{28}/B^{28}\) has height at least \(2^{28}>14K\), whereas \(-a'/(14b')\) has height at most \(14K\). Its modulus is at most \(15K(14K)^{28}<41^{147}\le p^{n-1-d}\), impossible. Thus (3) applies to \(t^{28}\).

If \(A/B=\varepsilon=\pm1\) and \(t\ne\varepsilon\bmod N\), write \(t=\varepsilon+c p^{n-L}\bmod N\), \(1\le L\le5,\ p\nmid c\). Among unit residues \(b\bmod p^L\), at least \(1/10\) have \(z=(7cb\bmod p^L)/p^L\in(2/5,3/5)\): the count is at least \(\varphi(p^L)/5-2\). In each such class \(u\equiv b\), the grid \(x=(hu\bmod N)/N\) has spacing \(p^{-(n-L)}\), so at least \(1/2000\) of it lies within \(\delta\) of \(1/2\). Then \(7tu/N=14\varepsilon x+z\bmod1\) belongs to \((1/3,2/3)\), since \(\|14x\|<0.007\). This supplies the two arcs at \(k=1\) on a proportion greater than \(1/40000\).

In every case \(k=1\) or 28 gives \(\|D-D(\cdot\,t^k)\|_2 \ge0.01/200\) from (2) and the bound on \(J\). Telescoping and translation invariance bound the left side above by \(k\|D-D(\cdot\,t)\|_2\), which proves the advertised estimate. It is an \(L^2\) bound over the **entire conjugate orbit of the algebraic generator diameters**. Neither it nor the exact physical nonidentities lower-bounds \(|C_1(s)-C_t(s)|\) at a pinned embedding, excludes convergence of arbitrarily many orbit values to the same limit, nor determines the literal canonical limit or weak Sine-2.

