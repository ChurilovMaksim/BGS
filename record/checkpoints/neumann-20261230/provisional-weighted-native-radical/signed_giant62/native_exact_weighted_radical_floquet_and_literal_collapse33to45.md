# Exact weighted unmarked Floquet cocycle and the original arithmetic-sector collapse at literal levels 33 through 45

Keep the native Weyl quantization, \(N=41^n\), \(s=N\tau\), the actual return autocorrelations \(C_m(v)=\sum_X\beta_X\overline{\beta_{X+v}}\), the torsion subgroup \(K_m=\operatorname{Fix}(L^m)[N]\), and \(R_N\) of f45cdc7c: the signed sum, with canonical weight \(N^{-2}w(m/N)\), on ordered **different full primitive** orbit pairs with \(Y-X\in K_m\setminus\{0\}\). The original fixed physical \(\tau=10^{-80}\) has the following transition, neither a randomization nor an asymptotic interpolation:
\[
 \boxed{\quad 16.3352308464803835982<R_{41^{33}}<16.3352308464803835984,\qquad
                   |R_{41^n}|<10^{-48}\quad(34\le n\le45).\quad}          \tag{1}
\]
Together with the certified \(R_{41^n}\simeq21.740141044813715\) for \(25\le n\le29\) and its explicit small relative deficit through 32 (f45cdc7c), this locates the actual arithmetic mass loss. These are bounds on the **entire** unmarked primitive radical sector, including the lowest conductors. They do not determine the nonradical sign at 34 or later and do not claim anything about the intermediate literal \(n>45\) or the full native \(V_N\) limit. TRACE899 separately treats eventual suppression at fixed coupling.

For arbitrary real \(s=N\tau_N\) with \(|s|\le5\cdot10^{-8}\), \(b=Ns^2\), uniformly on this tower as \(N\to\infty\),
\[
                 |R_N|\le 24 e^{-b/8}+(3150n+3)/N+O(e^{-cN}).           \tag{2}
\]
In particular erasure holds throughout \(N^{-3/2}\ll|\tau_N|\le5\cdot10^{-8}/N\), including fixed sufficiently small nonzero \(s\). This removes the prior \(Ns^2=o(\log N)\) restriction for strong loss and covers actual \(b\) as large as a constant times \(N\).

## 1. An exact analytic trace-class deformation on the moving, true relative character

The deterministic relative-path translation of 358497db §1 identifies \(C_m(v)\) for \(v\in K_m\) with the closed integer diagonal of the chronological two-sided kicks \(\mathscr L_{\exp(isA)}\mathscr R_{\exp(-isA_j)}\mathcal T\), \(A_j=A_{L^{j+1}v}\), \(\mathcal T E_x=E_{Tx}\). In particular all dates come from the same compatible return character. The bare full-group quadratic chirp is invariant at these displacements; this assumption cannot be dropped. For complex \(s\) the displayed right exponential is the specified holomorphic extension, not an adjoint taken at complex \(s\).

Put \(\lambda=3+2\sqrt2,\ u(x)=x_1+x_2/\sqrt2,\ d(x)=x_1-x_2/\sqrt2,\ r=\max(|u|,|d|)\). Multiply coefficient \(x\) by the weight \(h(x)=\exp[(|d(x)|-|u(x)|)/16]\). Bare \(\widehat{\mathcal T}e_x=h(Tx)h(x)^{-1}e_{Tx}\) has ratio
\[
 e^{-[(1-\lambda^{-1})|d(x)|+(\lambda-1)|u(x)|]/16}.
\]
It fixes \(e_0\). On its orthogonal complement its norm is \(<.841\), since \(|ud|\ge1/2\) for every nonzero integer label and \((1-\lambda^{-1})(\lambda-1)=4\). It is trace class: the same ratio is at most \(e^{-\|x\|_\infty/30}\) on nonzero labels, since \(r\ge\|x\|_\infty/\sqrt2,\ 1-\lambda^{-1}>4/5\). Thus its trace norm is \(\le1+8\sum_{k\ge1}k(30/31)^k=7441\).

Any weighted left or right multiplication by a single plane Weyl of index \(a\) has norm \(\le e^{2r(a)/16}\), irrespective of its twisted product phase and the modulus \(N\). The actual 32 raw generators are Hermitian, centered, have \(\sum|a_d|<1.151,\ r(d)\le9\), and twisting does not change these moduli. Each weighted generator therefore has norm \(<1.151e^{18/16}<3.6\). Define the analytic trace-class step \(F_j(s)\) as the product of those two bounded operator exponentials and \(\widehat{\mathcal T}\), in precisely the original order; weighted multiplications commute on opposite sides. For \(|s|\le\sigma=1/200\),
\[
 \|F_j(s)-\widehat{\mathcal T}\|\le e^{7.2|s|}-1<.037,\qquad
          \|F_j(s)\|_1<1.037(7441).
\]
No formal trace invariance under an unbounded similarity is assumed. First truncate both exponentials to Taylor polynomials. For every closed word the weight ratios telescope to one, and finitely many integer starts close (indeed a fixed word has at most one start). TRACE690 B4–B6's true character rebasing thus gives equality of the ordinary weighted product trace with the physical return average for the polynomial. At fixed \(N,m\), take degrees to infinity: the finite physical matrices converge in norm and each weighted step in trace norm by the estimates just proved. This gives EXACTLY \(\operatorname{Tr}F_{m-1}(s)\cdots F_0(s)=C_m(v)\) at every real \(s\) in the disk. In particular no \(N^2m\) remainder, dense-calendar discarded mass or uncontrolled Hilbert-space change remains.

## 2. A periodic holomorphic vacuum line and its full signed quadratic derivative

Write \(F_j=\begin{pmatrix}a_j & e_j\\ f_j & D_j\end{pmatrix}\) in vacuum plus complement. For \(\|w\|\le1\) the map
\[
       G_j(w)=(f_j+D_jw)/(a_j+e_j w)
\]
has denominator modulus \(\ge.926\), image norm at most \((.841+2\cdot.037)/.926<1\), and the same Lipschitz constant: subtract two outputs as \((D_j-G_j(w)e_j)(w-w')/(a_j+e_j w')\). The cyclic system \(w_{j+1}=G_j(w_j)\), \(w_m=w_0\), admits a unique solution in the ball, holomorphic for \(|s|<\sigma\) by uniform iteration starting at zero. Set \(z_j=a_j+e_jw_j\). Then \(|z_j-1|\le.074,\ |\log z_j|<.08\) with log zero at \(s=0\). In the moving coordinates \((x,y)\mapsto(x,xw_j+y)\) the exact step is upper triangular with blocks \(z_j,\ D_j-w_{j+1}e_j\). The second block has norm \(<.92\) and trace norm \(<8000\). The first and last coordinate transformations in the period agree and are bounded and boundedly invertible. Hence, with no arbitrary initial-state or projective error,
\[
 C_m(v)=\exp\left[\sum_{j=0}^{m-1}\log z_j(s)\right]+r_{m,v},\qquad
                        |r_{m,v}|\le\epsilon_m:=8000(.92)^{m-1}.        \tag{3}
\]
For \(v=0\), the true mixed kick is conjugation, the vacuum is fixed exactly and \(z_j=1\). Thus for every other \(v\), \(|C_m(v)|\le C_m(0)=\|\beta\|^2\le1+\epsilon_m\) by Cauchy–Schwarz on the original finite group.

Write \(H\) for multiplication by \(h\) on finitely supported columns, \(S=\widehat{\mathcal T}|_{e_0^\perp}\), \(\Delta_j=A-A_j\), and \(\mathrm t\) for the identity coefficient. Differentiating the invariant line at zero gives \(z_j'(0)=0\) by centering,
\[
                  w'_j(0)= i\sum_{\ell\ge1} S^{\ell-1}H\Delta_{j-\ell}
\]
with periodic subscripts, norm convergence from \(\|S\|<.841\). The quadratic coefficient of \(\log z_j\) is consequently
\[
       -\mathrm t(\Delta_j^2)/2
             -\sum_{\ell\ge1}\mathrm t(\Delta_j\,\mathcal T^\ell\Delta_{j-\ell}).
\]
Indeed the row derivative on a finitely supported \(w\) is \(i\,\mathrm t(\Delta_j\,\mathcal T H^{-1}w)\); the direct vacuum term is obtained by expanding the two original exponentials and taking the tracial identity coefficient. The displayed sum has only boundedly many nonzero terms since the raw support is finite and \(T\) is hyperbolic; the two aligned nearest-lag pairs were counted in TRACE980. The cyclic date sum has exactly 358497db §2's nonnegative empirical quadratic action. With integer raw orbits \(\mathcal O\), representative \(d_{\mathcal O}\), \(c_{\mathcal O}=|\sum_{d\in\mathcal O}a_d|^2\), define
\[
 \nu=\sum c_{\mathcal O}=(6603300-112)/4000^2,\quad
 x_v=\sum_{\mathcal O}c_{\mathcal O}\operatorname{Re}
       \left[m^{-1}\sum_{j<m}\eta_{d_{\mathcal O}}(L^jv)\right].
\]
The cross coefficients have the SAME transported character whenever the integer labels agree; reversing the common symplectic convention does not affect the real sum. Thus for \(|s|\le\sigma/2\),
\[
       \sum_j\log z_j=-ms^2(\nu-x_v)+E_{m,v},\qquad
                      |E_{m,v}|\le 1280000\,m|s|^3 .                    \tag{4}
\]
This follows from Cauchy's coefficient bound on each \(\log z_j\): the terms of degree at least 3 cost at most \(2(.08)\sigma^{-3}|s|^3\). The bound is on the complex **logarithm**, not an absolute error in the original return multiplied by \(e^{Cms^2}\). The exponent is not asserted real beyond second order.

## 3. All conductor layers and removal of the actual forbidden pairs

When \(5\mid m\), \(K_m\) is the whole \(q\)-torsion plane at \(q=41^{\min(n,1+v_{41}(m))}\). Otherwise there is no nonzero \(v\). Every raw dual label has period \(T_q=5q/41\), dividing \(m\). By finite character orthogonality the normalized \(\ell^2(K_m)\) norm of \(x_v\) is at most \(\nu/\sqrt{T_q}\). This includes \(v=0\) and all shorter orbits; it does not assert pointwise equidistribution. Outside a fraction at most \(4/T_q\) one has \(x_v\le\nu/2\). For \(|s|\le5\cdot10^{-8}\), \(1280000|s|\le.064<\nu/4\). Therefore the all-\(K_m\) mean of the absolute value of the ALREADY coherently summed autocorrelations is at most
\[
                    e^{-\nu ms^2/4}+4/T_q+\epsilon_m .
\]
This is not a bound on all underlying word magnitudes.

There are at most \(N/(2T_q)+1<6N/q\) band clocks for a given \(q\); \(\|w\|_\infty=16\). Hence the weighted exceptional budget, without dropping any low-conductor layer, is \(\le 4(16)(6)(41/5)n/N<3150n/N\). The weighted sum of \(|K_m|\) divided by \(N^2\) is \(<24\) by f45cdc7c. Removing \(v=0\) costs at most \(3(1+\sup\epsilon_m)/N\). For each remaining \(v\) the improper-shore or same-full-orbit deletions have at most \(3m\lambda^{m/2}\) pairs, each of actual product modulus at most \(2e^{2.302|s|m}\lambda^{-m}\) by c55e864c and f45cdc7c. Thus their full canonical cost is at most \(144(7N/4)e^{-.86m_0}\), \(m_0=\lceil5N/4\rceil\). Since \(\nu(5/4)/4>1/8\), (2) follows, with explicit final remainder \(25\epsilon_{m_0}+144(7N/4)e^{-.86m_0}\) on these levels. No primitive diagonal is inadvertently counted. In particular original fixed \(\tau\) yields \(b\ge31911,\ s\le3.77\cdot10^{-8}\) at every \(34\le n\le45\); \(3150n/N+3/N<3\cdot10^{-50}\) there. The exponential terms are \(<10^{-100}\), proving the second part of (1). The \(3/N\) allowance is kept even though the removed diagonal is positive.

## 4. Directed full \(n=33\) transition

Here \(s=41^{33}10^{-80}<1.67\cdot10^{-27},\ b=41^{99}10^{-160}\in(.46302220,.46302221)\). As \(\nu-x_v\ge0\), (3)–(4) differ from the quadratic exponential by at most \(2(1280000)(7/4)b|s|+\epsilon_{m_0}\) per \(v\). Replacing its all-\(K_m\) mean by \(e^{-\nu ms^2}\) costs at most \(\nu m s^2/\sqrt{T_q}\) by the 1-Lipschitz bound on the negative exponential on nonnegative arguments. The weighted cumulative \(1/\sqrt{T_q}\) is \(\le96\sqrt{41/5}\sum_{q=41^i\le N}\sqrt q/N<340/\sqrt N\). Together with the two deletions above, the difference between \(R_N\) and the finite regulator-free scalar
\[
 S_n(b)=\sum_{j=0}^{n-1}41^{-2j}\!
 \sum_{\substack{k\ge1\\41\nmid k\ {\rm if}\ j>0}}
 w(5k/41^{j+1})\,e^{-\nu b(5k/41^{j+1})}
\]
is \(<8.30\cdot10^{-20}\) for \(n=33\), using \(\sqrt N>10^{26}\). The sum has NO conductor-zero/infinite-tail contribution here. For a reproducible directed evaluation, enclose each exponential by its alternating Taylor polynomials of degrees 21 and 22 (\(\nu b t<1\)). The moments \(H_l=\sum_{j,k}41^{-2j}w(t)t^l\) are exact rationals. For \(q=41^{j+1}\) and \(d=5/q\), sum \(256\,(dk)^l(dk-c)^2\) first over \(\lfloor q/4\rfloor<k\le\lfloor3q/10\rfloor,\ c=5/4\), then \(\lfloor3q/10\rfloor<k\le\lfloor7q/20\rfloor,\ c=7/4\). If \(j>0\), subtract the same calculation at \(q/41\). Compute power sums by \((u+1)^{l+1}-1=\sum_{i=0}^l {l+1\choose i}\sum_{k=1}^u k^i\). This gives \(16.33523084648038359830573723657995<S_{33}<16.33523084648038359830573723658001\). Enlarge by the directed error to obtain (1). No gigantic spectrum, raw full \(V_N\), or unproved statistical closure enters this certificate.

**Dependencies.** 358497db true relative Weyl path and raw two-shore character pairing, f45cdc7c actual unmarked radical definition and exclusions, c55e864c uniform affine-word amplitude, TRACE690 true return rebasing, TRACE899/TRACE980 true arithmetic and raw mode census. Hyperbolic weighted escape is related to TRACE501, but the analytic trace-class relative cocycle, periodic holomorphic scalar, log bounds and all explicit constants used here are derived above. No new external scientific contract.
