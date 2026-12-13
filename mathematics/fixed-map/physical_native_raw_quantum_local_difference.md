# The unmasked one-date difference at the quantum length: coherent covariance and flat local contrasts

12 December 2026. Working proof for independent audit. Use B = **bgs_20261212_raw_annular_bessel.md** and its inputs, especially R = **bgs_20261212_raw_synchronized_analytic.md**, with the original zero-character Floquet unitary \(U=U_N\), literal positive coupling \(10^{-80}\), odd \(N\to\infty\), and \(aN\le m\le bN\), \(0<a<b<\infty\) fixed. Write \(\varphi_z\) for R2's projected plane coherent state at the zero character. No time-dependent product damping, changed coupling or averaging over boundary conditions enters the one-date observable below.

## L1. Law and scope

Let \(K\) be a Schwartz function on \(\mathbb R^2\) with **compactly supported Fourier transform**, using \(\widehat K(\xi)=\int K(v)e(-\xi\cdot v)\,dv\), \(e(u)=e^{2\pi i u}\). Define
\[
 \begin{split}
   K_N(z)&=\sum_{l\in\mathbb Z^2}K\big(\sqrt N(z+l)\big),\\
   A_{N,m}(z)&=\langle\varphi_z,U^m\varphi_z\rangle,\qquad
   C_{N,m}(d)=\int_{\mathbb T^2}A_{N,m}(z+d)\overline{A_{N,m}(z)}\,dz .
 \end{split}
\]
In the original rooted physical coefficients, uniformly in \(d\in\mathbb T^2\),
\[
 \boxed{\displaystyle
 \frac1N\sum_{x,y\in\operatorname{Fix}(F^m)}
          \beta(x)\overline{\beta(y)}\,K_N(x-y-d)
      =\widehat K(0) C_{N,m}(d)+O_K(1/\log N).}                             \tag{L1}
\]
The same formula holds on distinct primitive orbits. Either date can be shifted by any integer because the coefficients and root populations are invariant under cyclic reindexing. The corresponding assertion for the full sum holds with a **supremum** over d as displayed; no summation over m offsets is implicit.

The scalar satisfies
\[
 |C_{N,m}(d)|\le C_{N,m}(0)\le1+O(e^{-cN}),\qquad
             C_{N,m}(0)\ge |\operatorname{Tr} U^m/N|^2 .                    \tag{L2}
\]
At every clock, every zero-integral K has raw signed sum \(O_K(N/\log N)=o(N)\). In particular this holds for differences of nonnegative windows with equal integral, at the same center, or for the contrast of a fixed window at two centers within \(O(1/\sqrt N)\) of each other, by translating K. Nonnegative windows themselves are allowed in (L1), for example \(K=|\check\psi|^2\) with \(\psi\) smooth compactly supported. There is **no assertion** of pointwise \(o(N)\) for an individual nonnegative window with nonzero integral.

On any interval I of D consecutive clocks in the stated band,
\[
 \frac1D\sum_{m\in I} C_{N,m}(0)
                   \le C\left(\frac1{\log N}+\frac1D\right),               \tag{L3}
\]
so the same bound up to \(C_K\) holds for the mean of the supremum over d of the absolute left side of (L1), including for individual nonnegative windows. The estimate for the coherent average itself actually holds on **every** interval of consecutive integer clocks. In particular the local law with zero right-hand limit holds in density on the band. The normalization in (L1) is N, not the exponentially large positive mass. These assertions do not estimate the full form factor at scale N or prove a spectral point-process limit.

## L2. The annular comparison of squared responses

Put
\[
       a_n=N^{-1}\sum_x\beta(x)e(n\cdot x),\qquad
       b_n=N^{-1}\operatorname{Tr}(U^m W_n),
                   \qquad n\in\mathbb Z^2
\]
with the common scalar chosen as in R. Thus \(a_0=b_0\); changing the common unit phase of all \(\beta\)'s has no effect on (L1). In a square of Weyl representatives \(\sum |b_n|^2=1\) by unitarity and Weyl orthogonality. The annular estimates (B1)–(B2) give \(O_A(1/\log N)\) for the squared norms of either vector in each dyadic layer \(R\le |n|\le2R,\ 1\le R\le A\sqrt N\) at fixed A.

We need the sharper cumulative comparison
\[
     \sum_{|n|\le A\sqrt N}\big||a_n|^2-|b_n|^2\big|
                              \le C_A/\log N .                            \tag{L4}
\]
Here are the details so that a logarithmic number of annuli is not lost. The low regime of B4 gives \(\|(a_n-b_n)_{|n|\le 2N^{1/5}}\|_2=O(N^{-3/10})\); its squared-norm comparison follows by Cauchy–Schwarz. On each layer \(N^{1/5}\le R\le A\sqrt N\), set \(t_R=R/\sqrt N\). In B4–B6 use \(\exp(-P_2)-1\) instead of \(\exp(-P_2)\), thus estimating the difference from \(b_n\). Since \(P_2\) is homogeneous quadratic in \(\nu=\sqrt h\,n\), the bound on the weighted coefficient sum in (B11) for this difference is \(C_A t_R^2\), also with the supremum over \(|n|\le2R\) inside the sum. This follows immediately by the algebra exponential starting at degree one in \(P_2\). Take \(K_{\rm cut}=C_2\log\log N\) in B5 as there. The truncation costs \(O_A(t_R^2(\log N)^{-2})\), the analytic ratio error from (B10) costs \(O_A(N^{-1/2})\) by (B6), and the side insertions cost \(O_A(t_R^2 N^{-1/2}e^{C_AK_{\rm cut}})\). Each retained monomial vector has norm \(O_A(1/\sqrt{\log N})\) by B6. Thus on this layer
\[
      \|(a_n-b_n)\|_2
               \le C_A(t_R^2/\sqrt{\log N}+N^{-1/2}).
\]
Multiply by the sum of the two norm bounds on that annulus, then sum: \(\sum_R t_R^2=O_A(1)\) for dyadic R. This proves (L4), including truncated boundary annuli. It implies \(\sum_{|n|\le A\sqrt N}|a_n|^2\le1+O_A(1/\log N)\), but not that this total tends to zero.

## L3. Exact coherent Fourier normalization and the local formula

The frame identity R (R5) states
\[
     N\int e(n\cdot z)\,|\varphi_z\rangle\langle\varphi_z|\,dz
                         =e^{-\pi^2h|n|^2} W_n
\]
for every integer n, including all aliases. Thus the coefficient of \(e(-n\cdot z)\) in \(A_{N,m}(z)\) is \(e^{-\pi^2h|n|^2} b_n\). Parseval gives
\[
            C_{N,m}(d)=\sum_{n\in\mathbb Z^2}
                     |b_n|^2 e^{-\pi|n|^2/N} e(-n\cdot d).                  \tag{L5}
\]
Outside the square of representatives the sum of the absolute values is \(O(e^{-cN})\) since \(|b_n|\le1\) for every n. The statements (L2) follow. The same formula for \(A_{N,0}=\|\varphi_z\|^2\) gives \(\|\varphi_z\|^2=1+O(e^{-cN})\) uniformly: the only nonzero trace frequencies are in \(N\mathbb Z^2\) and the nonprincipal terms are exponentially small. There is no extra factor of N in (L5).

The Fourier series of the periodized K has coefficient \(N^{-1}\widehat K(n/\sqrt N)\) at \(e(n\cdot z)\), by changing variables. Thus the complete left side of (L1) is
\[
                \sum_n |a_n|^2\widehat K(n/\sqrt N)e(-n\cdot d).
\]
Replace \(|a_n|^2\) by \(|b_n|^2\) by (L4). Subtract the proposed main term using (L5). The remaining scalar multiplier
\[
           \widehat K(\xi)-\widehat K(0)e^{-\pi|\xi|^2}
\]
vanishes at zero, is \(O_K(|\xi|)\) on \(|\xi|\le1\), and has rapidly decreasing size outside that ball. Its suprema on dyadic annuli at \(\xi=n/\sqrt N\) sum to \(O_K(1)\). Apply (B1) up to \(N^{3/4}\); beyond that radius compact support leaves only the exponentially small Gaussian tail \(O(e^{-c\sqrt N})\), using \(|b_n|\le1\). This proves the full (L1) uniformly in d.

## L4. Distinct primitive orbits

The discarded imprimitive one-copy mass obeys \(\sum_{x\ {\rm imprimitive}}|\beta(x)|=O(1)\) by R7. Hence its normalized Fourier vector on \(|n|\le A\sqrt N\) has entries \(O(N^{-1})\), giving \(\ell^2\) norm \(O_A(N^{-1/2})\). Since the complete vector has bounded norm by (L4), deleting these roots on either shore changes (L1) by \(O_K(N^{-1/2})\), also uniformly in d.

For pairs on the same primitive orbit use \(\sum_x|\beta(x)|^2=O(1)\) and the pointwise comparison to the area Gibbs weight in R7. A choice of rotation j costs at most \(O_K(1)\) before the normalization by N, since \(K_N\) is uniformly bounded. If \(\min(j,m-j)\ge C\log N\) for a large fixed C, then for every d
\[
  \sum_{x:\ \operatorname{dist}(x-F^j x,d)\le N^{-1/4}}
                  |\beta(x)|^2=O(N^{-1/2}).                                 \tag{L6}
\]
Indeed choose two disjoint coding windows of radius \(C_1\log N\) centered at the two dates, each determining its position to \(N^{-1/4}\) or better by the cone bound. The weighted geometric periodic mass for any union of prescribed pairs of such words is bounded by a fixed constant times the independent stationary area-word mass by R7's single-seam argument (put the seam outside the two intervals). The possible pairs lie within the enlarged difference ball of radius \(3N^{-1/4}\); its independent area probability is \(O(N^{-1/2})\). This proves (L6) without a boundary exception. Outside that ball at the original tolerance the Schwartz bound on the periodization is \(O_K(N^{-2})\), by using sufficiently many powers of decay. Thus all rotations together cost \(O_K((\log N)/N+N^{-1/2})\) after division by N. This proves the stated restriction.

## L5. Consecutive clocks via quantum coherent frames

We prove (L3) without an assumption on the multiplicity or spacings of eigenphases. First, uniformly over z and \(l\in\mathbb Z^2\),
\[
         \|(W_l-e(l\cdot z))\varphi_z\|
                         \le C N^{-1/2}(1+|l|).                            \tag{L7}
\]
For \(|l|\le\sqrt N\), apply R5's frame formula to \(\langle\varphi_z,W_l\varphi_z\rangle\). Only \(n+l\in N\mathbb Z^2\) contribute to its Fourier expansion. The principal term \(n=-l\) is exactly \(e(l\cdot z)e^{-\pi^2h|l|^2}\) since \(W_l W_{-l}=I\); all other terms have total modulus \(O(e^{-cN})\). Expand the squared norm using the normalization after (L5). For the other l use unitarity.

For \(l=e_1,e_2\), the one-step Weyl comparison of C §C2, telescoped using its \(C^8\) chain bound as in B6, gives
\[
       U^{-j}W_l U^j
                 =\operatorname{Op}\big(e(l\cdot F^j)\big)
                              +O(N^{-2} C_0^{j})
\]
in operator norm for positive j, with a fixed \(C_0>1\). The weighted absolute Fourier sum with weight \(1+|n|\) of the classical symbol is bounded by \(C C_0^j\) after increasing \(C_0\), by its \(C^8\) norm. Apply (L7) termwise. Then
\[
 \|(W_l-e(l\cdot F^jz))U^j\varphi_z\|\le C N^{-1/2} C_0^j .
\]
Applying the same unitary \(W_l\) to both entries of the overlap and comparing their approximate eigenvalues yields
\[
    |\langle\varphi_z,U^j\varphi_z\rangle|
           \le C N^{-1/2} C_0^j /\operatorname{dist}(F^jz,z),             \tag{L8}
\]
off the coincidence set; take the better of the two coordinate tests. The trivial bound is \(1+O(e^{-cN})\).

Here is the needed uniform area estimate near the coincidence set. In the **fixed expanding-first eigenbasis of L** every derivative \(DF_z\) has matrix entries \(a\ge5.7,\ |b|,|c|\le.01,\ |d|\le.2\). These very coarse bounds follow from \(DF_z=D\Phi_g^{-t_*}(Lz)L\) and the literal tiny kick: \(\|D^2g\|\le(2\pi)^2\,100(6/5)\) by E's Fourier bounds, so the variational equation gives \(\|D\Phi_g^{-t_*}-I\|\le\exp(t_*\|D^2g\|)-1\), and the normalized eigenvectors of L have bounded condition number (less than 3). Both each matrix and its transpose preserve the forward cone \(|v_2|\le.1|v_1|\) and expand the positive first coordinate there by at least 5. Thus the product over j steps has entries \(a_j\ge5^j,\ |c_j|,|b_j|\le.1 a_j\), by applying this argument to the first column and to the transposed product. Its determinant is 1, so \(d_j=(1+b_jc_j)/a_j\ge-.01 a_j\). Consequently
\[
           |\det(DF^j_z-I)|=\operatorname{Tr}(DF_z^j)-2
                                   \ge\tfrac12\,5^j ,\qquad j\ge1,          \tag{L9}
\]
where \(DF_z^j\) means \(D(F^j)_z\). The torus map \(z\mapsto F^jz-z\) is a local diffeomorphism of constant negative orientation. Its covering degree in absolute value is \(|\det(L^j-I)|\le C\lambda^j\) by the homotopy to L. Equivalently the number of preimages is constant by compactness and local inversion, and equals the absolute topological degree since all Jacobians have the same sign. Change of variables gives
\[
   \mathrm{area}\{z:\operatorname{dist}(F^jz,z)\le r\}
                               \le C(\lambda/5)^j r^2 .                     \tag{L10}
\]
Choose \(q=\lfloor c_1\log N\rfloor\) with \(c_1>0\) so small that \(C_0^q\le N^{1/10}\) and \((\lambda/5)^q\le N^{1/10}\). In (L8) and (L10) use \(r=N^{-1/10}\) to get
\[
            \int |\langle\varphi_z,U^j\varphi_z\rangle|\,dz
                                  \le C N^{-1/10},\quad 1\le j\le q .
\]

Finally at any z and any initial integer M the Gram matrix of the q vectors \(U^{M+j}\varphi_z,\ 0\le j<q\), has norm bounded by
\(\|\varphi_z\|^2+2\sum_{j=1}^{q-1}|\langle\varphi_z,U^j\varphi_z\rangle|\)
by unitarity and the row sums. Its integral is \(O(1)\). Bessel against \(\varphi_z\), which has uniformly bounded norm, and integration give \(\sum_{j=0}^{q-1} C_{N,M+j}(0)\le C\). Split any D consecutive clocks into such blocks and use nonnegativity on the last incomplete block. This proves (L3).
