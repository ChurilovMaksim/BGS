# Uniform onset of transverse logarithms, down to flat density

**BGS-TRACE-636**. Independently reviewed analytic source.

12 December 2026. **Independent working proof for audit**, after [physical_native_transverse_gaussian_leading_constant.md](physical_native_transverse_gaussian_leading_constant.md) (G). This concerns the *analytic integral* and G7's ordered-limit positive-law observable, not an actual signed trace phase. In particular the density exponent here may not be assigned to shadow relinks, for the reason in G §7. Upper and lower constants may depend on the fixed nonsingular matrix, with no uniformity at a change of zero pattern.

## 1. Uniform relative law

Write \(A\in GL_d(\mathbb R), B=A^{-1}, K\ge2,\ \lambda=t\log K\) and use \(I_A(K)=I_{A,t}(K)\) in G. Define on \(w\in[0,\infty)^d\)
\[
 \mathcal M_B(w)=\exp\left[-\sum_{j=1}^d \max_{i:B_{ji}\ne0} w_i\right],\qquad
 H_B(\lambda)=\int_{[0,\lambda]^d}\mathcal M_B(w)
     \prod_{i=1}^d[\delta_0(dw_i)+e^{w_i}\,dw_i].
\]
There are \(t_d>0,C_A<\infty\) such that, **uniformly** on \(0<t\le t_d\) and all \(K\ge2\),
\[
 \boxed{\quad K^d I_{A,t}(K)
  =\frac{(2\pi)^d}{|\det A|} e^{d\lambda} H_B(\lambda)
                    \left[1+O_A(t+K^{-2})\right].\quad}
 \tag{U1}
\]
In particular no boundedness restriction on \(t\log K\) is required. At \(t=0\) the corresponding \(O_A(K^{-2})\) follows directly from the exact Gaussian formula in G §7. For monomial \(B\), \(H_B(\lambda)=(1+\lambda)^d\); if every entry of \(B\) is nonzero, \(H_B(\lambda)=1+d\lambda\) by integrating against the law of the maximum, whose cumulative mass up to \(w\ge0\) is \(e^{dw}\).

## 2. Uniform one-dimensional comparison

The transform \(F_t\) in G §2 obeys, for \(0<t\le t_d\), say \(t_d=1/(4d+4)\), and \(F_0(v)=\sqrt{2\pi}e^{-v^2/2}\),
\[
 \begin{split}
 c_t&=\pi t(1+O(t)),\\
 \|F_t-F_0-c_t 1_{\{|v|>1\}}|v|^{t-1}\|_{L^1(\mathbb R)}&\le C t,\qquad
 0\le F_t(v)\le C\big(e^{-c v^2}+t 1_{\{|v|>1\}}|v|^{t-1}\big).
 \end{split}
 \tag{U2}
\]
The two nonintegrable tails in the difference are subtracted before taking the norm. Here are details. On \(|v|\le1\) use the ordinary Fourier integral and the \(L^1\) bound on the derivative of \(|x|^{-t}e^{-x^2/2}\) with respect to \(t\). On \(|v|>1\) use the positive Gamma mixture of G §2 with prefactor \(\sqrt{2\pi}/(2^{t/2}\Gamma(t/2))\). In \(1<a<2\), write \(a=1+y\); replacing \(a^{-1/2}e^{-v^2/(2a)}\) by its value at 1 gives \(F_0(v)(1+O(t))\), since \(\int_0^1 y^{t/2-1}dy=2/t\). The error is \(O(t(1+v^2)e^{-v^2/4})\) by the mean value theorem. In \(a\ge2\), replace \((a-1)^{t/2-1}\) by \(a^{t/2-1}\) with relative error \(O(1/a)\), extending the main term down to \(a=0\). The extended integral is \(c_t|v|^{t-1}\); the two errors are \(O(t|v|^{t-3}+te^{-c v^2})\) by \(u=v^2/(2a)\). This proves (U2), including the scalar expansion by G's Gamma formula.

Put \(w(v)=t\log_+|v|\) with value 0 for \(|v|\le1\). Fix the other coordinates of \(\mathcal M_B\), and denote its function of one coordinate \(z\) by \(g(z)\). This is positive and nonincreasing, with \(d\)-Lipschitz logarithm. In particular
\[
 D(g)=g(0)+\int_0^\lambda e^z g(z)\,dz
    \ \ge\ \max\{g(0),e^\lambda g(\lambda)\}.
\]
For any fixed \(c,c'>0\), use \(V(v)=e^{-c' v^2}+t1_{\{|v|>1\}}|v|^{t-1}\). Then
\[
\begin{split}
 \int_{\mathbb R} V(v)e^{-c v^2/K^2}g(w(v))\,dv&\le C D(g),\\
 \int_{|v|>K} V(v)e^{-c v^2/K^2}g(w(v))\,dv
  +\int_{|v|\le K} V(v)(v/K)^2g(w(v))\,dv
             &\le C(t+K^{-2})D(g).
\end{split}
\tag{U3}
\]
Indeed the Gaussian part uses \(g(0)\) and its second moment. For the power on \(1<|v|\le K\) use the change to \(z=w(v)\), so its one-sided mass element is \(e^z dz\). For the second moment use also \(g(w(v))\le g(\lambda)(K/|v|)^{dt}\). Then its upper bound is \(C t K^t g(\lambda)\), since \(2+t-dt>1\). Above \(K\) the same bound follows by monotonicity and the Gaussian cutoff, after scaling by \(K\). The first inequality holds as well on \(|v|\le K\) with the Gaussian cutoff omitted.

A sharper comparison without the cutoff, on \(|v|\le K\), is
\[
 \int_{|v|\le K} F_t(v)g(w(v))\,dv
      = 2\pi D(g)\left[1+O_d(t+K^{-2})\right].
 \tag{U4}
\]
By (U2) the integrated remainder costs \(O(tg(0))\); the power gives \(2c_t/t\) times the continuous term of \(D(g)\). The Gaussian contributes \(2\pi g(0)+O((t+K^{-2})g(0))\) by the finite logarithmic and second moments and \(0\le g(0)-g(w)\le d w g(0)\). Equations (U3)–(U4) are uniform in all other coordinates and therefore iterate against the product measures by positivity. For (U4) one may take \(t\) small and \(K\) large so both bounds are positive; for bounded \(K\) the stated relative error follows on increasing the constant from the uniform upper bounds alone.

## 3. Linear cancellations inside dyadic boxes

Fourier transformation and \(v=K A u\) give the identity
\[
 K^d I_{A,t}(K)=\frac{e^{d\lambda}}{|\det A|}
     \int e^{-|Bv|^2/(2K^2)}
             \prod_j |(Bv)_j|^{-t}\prod_i F_t(v_i)\,dv.
 \tag{U5}
\]
We may replace \(\prod_j |(Bv)_j|^{-t}\) by \(\mathcal M_B((w(v_i))_i)\) at additive cost \(O_A(t H_B(\lambda))\) **inside the integral**, even for unbounded \(\lambda\).

For detail, partition each axis into \(|v_i|\le1\) and \(R_i<|v_i|\le2R_i\) for dyadic \(R_i\ge1\), writing \(R_i=1\) also on the central interval. On a product box let \(M_j=\max_{i:B_{ji}\ne0}R_i\) and \(L_j=(Bv)_j/M_j\). With normalized uniform volume on the box, \(|L_j|\le C_A\) and
\[
 \Pr_{\rm box}(|L_j|<u)\le C_A u .
\]
Indeed condition on all coordinates but a maximizing \(i\) with \(B_{ji}\ne0\); the remaining coordinate divided by \(R_i\) has bounded density. Hence \(Z=\sum_j|\log |L_j||\) has tail \(\le C_Ae^{-z/d}\) at \(Z>z\), and
\[
 \mathbb E_{\rm box}\left|\prod_j |L_j|^{-t}-1\right|
       \le t\,\mathbb E_{\rm box} Z e^{tZ}=O_A(t).
\]
Replacing \(\prod_j M_j^{-t}\) by \(\mathcal M_B(w)\) costs a further uniform relative \(O_d(t)\) on that box. Thus the integrated absolute error in replacing the linear forms on the box is bounded by \(C_A t\) times the box volume times \(\inf_{\rm box}\mathcal M_B\).

The supremum of \(F_t(v_i)\) on each interval is at most \(C V(v_i)\) for every \(v_i\) in it, using (U2) with suitably decreased \(c'\) in (U3). The supremum of the Gaussian in (U5) on the box is at most \(C_A\prod_i e^{-c_A v_i^2/K^2}\) throughout the box by invertibility and dyadic comparability (central intervals cost a bounded factor). Multiply the preceding box estimate by these suprema and sum, then use (U3) successively. This proves the claimed error. No conditional lower density estimate for \(F_t\) is required.

After this replacement, change the Gaussian in (U5) into the indicator of \(\max_i|v_i|\le K\). Outside the cube use the Gaussian upper bound and the tail in (U3) on at least one coordinate. Inside, use \(1-e^{-|Bv|^2/(2K^2)}\le C_A\sum_i v_i^2/K^2\) and the other error in (U3). Both errors cost \(O_A((t+K^{-2})H_B(\lambda))\). Finally apply (U4) in turn to every coordinate. This proves (U1).

## 4. A finite formula and the matching of leading constants

For \(S\subset [d]\) write
\[
 N_B(S)=\{j:\ B_{ji}\ne0\text{ for some }i\in S\},
 \qquad d_B(S)=|N_B(S)|-|S|\ge0
\]
by independence of the columns. For an ordered list \(\mathbf i=(i_1,\ldots,i_k)\) of distinct indices write \(S_l=\{i_1,\ldots,i_l\}\). Then exactly
\[
 H_B(\lambda)=
  \sum_{\mathbf i}\int_{x_1,\ldots,x_k\ge0,\ \sum x_l\le\lambda}
          \exp\left[-\sum_{l=1}^k d_B(S_l)x_l\right]\,dx ,
 \tag{U6}
\]
including all lengths \(0\le k\le d\), with the empty contribution 1. In fact the list orders the positive \(w\)'s strictly decreasingly, the other coordinates being at their zero atoms. Set \(x_l=w_{i_l}-w_{i_{l+1}}\) with \(w_{i_{k+1}}=0\). The Jacobian is one; the number of row maxima reaching each height is the size of the neighbor set there. This proves (U6).

The largest number of zeros among the successive \(d_B(S_l)\) is precisely the \(r\) of G. To see the correspondence without assuming a nonzero diagonal of both matrices at once, if \(d_B(S)=0\), the coordinate subspace supported on \(S\) maps by \(B\) *onto* the coordinate subspace on \(J=N_B(S)\). Thus \(A_{S^c,J}=0\) and A's rows \(S^c\) span the coordinate forms \(J^c\). Conversely any such common span gives \(B\mathbb R^S=\mathbb R^J\) in coordinate-subspace notation, hence \(J=N_B(S)\). This is an inclusion-reversing bijection between the tight subsets of \([d]\) for \(B\) and the equal spans for \(A\). Including the empty and total subsets on both sides, a longest strict chain has \(r+1\) members by G §2. Every such increasing chain of coordinate subsets extends to an ordered list by adding one index at a time. Every list with \(r\) nonempty tight prefixes must have length \(d\), since otherwise it could append the full tight set.

Consequently
\[
 \begin{split}
 H_B(\lambda)&=T_B\lambda^r+O_d((1+\lambda)^{r-1}),\\
 T_B&=\frac1{r!}
  \sum_{\substack{\pi\in S_d:\\
   \#\{l:\ d_B(S_l(\pi))=0\}=r}}
       \prod_{\{l:\ d_B(S_l(\pi))>0\}}\frac{1}{d_B(S_l(\pi))}>0 .
 \end{split}
 \tag{U7}
\]
For a list with \(a\) zeros, integrate the zero-rate coordinates first. They give a simplex volume \((\lambda-\sum_{d_B>0}x_l)^a/a!\) on the permitted domain. For \(a<r\) the remaining exponential integral is bounded by an absolute constant. For \(a=r\) replace that volume, extended as zero off the domain, by \(\lambda^r/r!\) at cost \(O_d((1+\lambda)^{r-1})\) after integration: use the finite first moment of the remaining positive-rate exponentials. This gives (U7).

Comparing the large-\(K\) limits of (U1) and G1 at each small *fixed* \(t>0\), using \(\lambda=t\log K\) and then taking \(t\downarrow0\), yields
\[
 \boxed{\quad
 \prod_C J_C(t)=
       \frac{2^d}{|\det A|}\frac{r! T_B}{e_A}
                    t^{r-d}(1+O_A(t)).
 \quad}
 \tag{U8}
\]
In particular this also computes each individual irreducible block divergence by applying the theorem to that block. For a dense inverse and \(r=1\), \(T_B=d\). For the triangular form in G §1 one gets \(H_B(\lambda)=1+2\lambda+\lambda^2/2\), consistent with half the leading coefficient of the two independent diagonal factors. At a three-cycle with \(B\) having only its diagonal and the three cyclic successor entries nonzero, direct integration of (U6) gives \(H_B(\lambda)=6\lambda-2+3e^{-\lambda}\). The transition need not be polynomial in \(\lambda\).

For the literal model the natural onset variable in **this test only** is \(t_\sharp\log K\), not \(\log K\) alone. G7 is a theorem for each fixed \(K\) after the sampling limit in \(m\); neither (U1) nor (U8) supplies the high-frequency convergence of a dynamical zoom. Nothing here changes the area tilt of genuine shadow relinks or proves an estimate for the signed form factor.
