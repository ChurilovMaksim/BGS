# Dimension-free nonnormal soft-return boundary count from one analytic mean

**General theorem.** Let U be unitary on dimension N, $0\le C\le I$ a positive contraction, $r=\operatorname{Tr}C$, and $\rho((I-C)U)<1$. Use the exact soft Schur return S(z) and its boundary Cayley operator $K_C=I-C+iH_C$ from 08984e0f. With a single uniform circle angle Θ and $z=e^{-i\Theta}$, every eigenvalue count below includes algebraic multiplicity. For all t≥2,
$$E_\Theta\,\#\{\kappa\in\operatorname{spec}K_C(\Theta):|\kappa|\ge t\}\le C_0 r/t.\tag{1}$$
There is no normality assumption, no QE premise, no dimension loss and no logarithmic weak-type prefactor.

## 1. Analytic mean and subtraction of the exact real-part baseline

Inside the unit disk define the matrix Herglotz function
$$F(z)=C^{1/2}(I+zU)(I-zU)^{-1}C^{1/2},\qquad K(z)=I-C+F(z).$$
It is accretive, since the middle Cayley factor has positive real part for |z|<1 (spectral theorem for U followed by scalar calculation). Moreover $K(0)=I$. For t>0 the Cayley transform
$$R_t(z)=(tI-K(z))(tI+K(z))^{-1}$$
is analytic and contractive: for every v, $\|(tI-K)v\|^2\le\|(tI+K)v\|^2$ by accretivity, and the denominator is invertible. It has boundary limit outside the finite U spectral angles, where the middle Cayley factor becomes purely imaginary and K equals the soft-return Cayley operator $K_C$. Bounded analytic mean (radial mean plus dominated convergence) gives the exact identity
$$E_\Theta\operatorname{Tr}(I-\Re R_t(e^{-i\Theta}))=2N/(t+1),\tag{2}$$
since $R_t(0)=(t-1)/(t+1)I$.

Write every boundary eigenvalue κ of $K_C$ as x+iy. Nonnegativity and upper bound of $\Re K_C=I-C$ imply $0\le x\le1$ by testing an eigenvector. The trace identity gives $\sum x=N-r$ exactly, including algebraic multiplicities. Rational spectral mapping for R_t and the real trace (no eigenbasis conditioning needed) allows us to subtract the scalar baseline per eigenvalue:
$$f_t(\kappa)=1-\Re\frac{t-\kappa}{t+\kappa}-\frac{2x}{t+x}
=\frac{2t y^2}{(t+x)((t+x)^2+y^2)}\ge0.\tag{3}$$
If t≥2 and |κ|≥t, then $y^2\ge t^2-1$ and (3) is bounded below by an absolute positive constant (e.g. 1/5). Furthermore $2x/(t+x)\ge2x/(t+1)$, so (2) and the exact ∑x give
$$E_\Theta\sum_\kappa f_t(\kappa)
\le 2N/(t+1)-2(N-r)/(t+1)=2r/(t+1).$$
This proves (1). Crucially one must subtract the exact real-part baseline; a direct trace of the Cayley loss without this cancellation would give N instead of the soft dimension r.

A useful exact bracket on the same rational test is
$$2r/(t+1)-2N/t^2\ \le E\sum_\kappa f_t(\kappa)\ \le2r/(t+1).$$
Indeed the correction $2x/(t+x)-2x/(t+1)=2x(1-x)/[(t+x)(t+1)]$ is nonnegative and at most $2/t^2$. Thus at fixed microscopic reciprocal scale t~r with $N/r^2\to0$, the total rational intensity has its scalar area value up to o(1). This is only first intensity and does not control pair-count UI.

## 2. Native strengthened cusp and boundary layer count

For the actual positive moving-ball soft return C=AW(g) with the buffered half plateau, use the physical hard-to-soft gap of 9cb55550 §1:
$$\|([(I-C)+e^{i\phi}C]U_N)^J\|\le1-c\sin^2(\phi/2),\qquad J=O(\log N).$$
Alternatively obtain this directly from the robust spectral-midpoint cutoff construction of fa1479c6 by the same two-sided loss argument as 6a97ed5f §1: if B=AW(χ) there and $P_{mid}$ is the spectral range C∈[1/4,3/4], then $\|B Q_{mid}\|=\varepsilon_N=N^{-1+o(1)}$. For the forward soft pre-step u, $\langle D_wu,B D_wu\rangle\le C\|P_{mid}u\|^2+C\varepsilon_N\|u\|^2$ because $D_w$ commutes with P_mid and has norm≤1. Exact loss controls the first term by loss /sin²(φ/2). Backward hard suffixes of $(I-B)D_w U$ control $\sum\langle w_i,Bw_i\rangle$ by one. The two-sided telescope thus gives soft norm at most hard norm + $\sqrt{C E/\sin^2(\phi/2)+C J\varepsilon_N}$, yielding the displayed gap with no J loss. The hard comparator norm <1/4 is precisely the already verified direct complex deep-hole guide. This alternative uses no product-law division by the small phase difference.

If ξ=ρ_ξ e^{iψ}≠0 is any boundary eigenvalue of S(z), its reciprocal w=ρ e^{-iψ} has ρ≥1 and the exact Schur determinant gives an eigenvalue of modulus 1 of $[(I-C)+w C]U_N$. Compare this matrix to w0=e^{-iψ}; the J-fold telescope gives norm difference at most $J(\rho-1)\rho^{J-1}$. If $\rho-1\le1/J$, use $\rho^{J-1}\le e$ and the preceding block gap; otherwise the desired bound is trivial. Converting $\rho-1$ to $1-|\xi|$ (treat ρ≥2 separately) yields the improved actual nonnormal cusp
$$1-|\xi|\ge c\,\sin^2(\arg\xi/2)/J.\tag{4}$$
This improves the denominator J² in fa1479c6, without changing its spectral meaning.

If $|\xi|\ge1-\varepsilon$ with $0<\varepsilon\le c_1/J$ for fixed sufficiently small c1, (4) gives $|1-\xi|\le C\sqrt{J\varepsilon}$ and hence its Cayley eigenvalue $\kappa=(1+\xi)/(1-\xi)$ has $|\kappa|\ge c/\sqrt{J\varepsilon}\ge2$. The spectral correspondence is algebraic; ξ=1 cannot occur except at the finite original U eigenangles (a Θ null set, by (1) of 08984e0f). Apply (1):
$$E_\Theta\,\#\{\xi:|\xi|\ge1-\varepsilon\}\le C r\sqrt{J\varepsilon},\qquad 0<\varepsilon\le c_1/J.\tag{5}$$
Thus the expected number of spectral points in the natural high-return boundary skin $\varepsilon\asymp1/r$ is at most $C\sqrt{rJ}$, in the soft dimension rather than N.

## 3. Complete boundary trace L¹ cap

Since S(z) is a contraction,
$$|\operatorname{Tr}S(z)^k|\le\sum_\xi|\xi|^k
=\int_0^1 k(1-\varepsilon)^{k-1}\#\{\xi:|\xi|\ge1-\varepsilon\}\,d\varepsilon,$$
where endpoint conventions do not affect the integral. Take expectation, split at $c_1/J$, use (5) on the first part and N on the second. For k≥2 the first integral is at most $C r\sqrt{J/k}$ by the elementary Gamma bound, and the second is at most $N e^{-c k/J}$. Therefore
$$E_\Theta|\operatorname{Tr}S(e^{-i\Theta})^k|\le C r\sqrt{J/k}+N e^{-c k/J}.\tag{6}$$
In the native proportional induced window $k\asymp r=Na$, with a the explicit slowly shrinking moving-ball area, this is $O(\sqrt{r\log N})$. This is a genuine bound on the **full boundary** soft-return signed trace, unlike the coefficientwise natural bound of 9cb55550. It is an L¹ upper bound; it neither gives the L² form factor nor evaluates the phases inside the boundary skin. No signed plateau or Sine₂ closure follows from first-intensity cusp alone.
