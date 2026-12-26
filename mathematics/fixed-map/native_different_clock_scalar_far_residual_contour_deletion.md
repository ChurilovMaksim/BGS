# Actual different-clock scalar sewing and exponential far-residual deletion

**Registry:** BGS-TRACE-1520.

## Actual different-clock scalar sewing: exponential far residual removal

### 1. Literal full scalar sewing and uniform complex branch data

Use the original $\tau=10^{-80}$, $N=41^n$, zero characteristic, and $L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)$, $\lambda=3+\sqrt8$, $H=\log\lambda<1.8$. For each canonical clock $5N/4\le m\le7N/4$, set $r=\lfloor N/100\rfloor$ and $d=m+r$. Both $d,r$ grow proportionally to $N$, and $d<2N$.

The audited full translated corrected root fields $Z_j(k)$, $j=d,r$, satisfy $$\sum_{k\in(\mathbb Z/N)^2}
       |Z_j(k)-\operatorname{Tr}(W_k U_N^j)|^2=O(1).$$ Here $v=Jk/N$ is the common terminal translation of the actual graph root fields, all roots included and the true geometric denominator and corrected feedback retained. Exact Weyl Parseval for two matrices and Cauchy--Schwarz give the genuine scalar difference-clock sewing $$\operatorname{Tr}(U_N^m)
       =\frac1N\sum_{k\bmod N}Z_d(k)\overline{Z_r(k)}+O(1).
                                                               \tag{1}$$ Indeed the quantum version of the sum is $\operatorname{Tr}(U_N^d(U_N^r)^*)$, and each quantum Weyl coefficient vector has norm $N$. This differs from a fourth moment or a selected pair statistic.

Use the previously audited complex branch and magnetic gauge calculations of the far bare-parallelogram contour theorem, §§1--2,5. They apply to each period $j=d,r$ without change, since the bounds require only $j$ sufficiently large and are independent of its length. Explicitly put $A_j=L^j-I$ and $$\mathcal D_j=\mathbb Z^2/A_j\mathbb Z^2,\quad
 x^0_{j,\ell}(v)=A_j^{-1}(\ell+v),\quad
 x_{j,\ell}(v)=x^0_{j,\ell}(v)+z_{j,\ell}(v).$$ The lifted actual root is the unique solution of $\widetilde F^j x=x+v+\ell$, and $|z_{j,\ell}|_\infty\le10^{-18}$ on each of the two complex strips $$|\operatorname{Im}v_1|\le3.55,\quad |\operatorname{Im}v_2|\le0.01;
 \qquad
 |\operatorname{Im}v_2|\le2.55,\quad |\operatorname{Im}v_1|\le0.01.$$ In fact the cyclic Green inverse has norm at most three; the bare date positions have complex imaginary parts less than 1.813 in sup norm; on strip 1.9 the Fourier Hamiltonian and vertical polynomial ceilings of TRACE765, multiplied by $\tau$, are respectively tiny enough for horizontal and vertical contraction as proved there. The corrected coefficient $c_{j,\ell}^+(v)=C_j\mathcal A_{j,\ell}(v)e^{-2\pi iN S_{j,\ell}(v)}$ includes the constant deck parity in its unit phase. It obeys $$|\mathcal A_{j,\ell}(v)|\le C e^{-Hj/2+10\cdot10^{-9}j},
 \qquad d_v S_{j,\ell}=\sigma(x_{j,\ell}(v)+v/2,dv).$$ On real inputs the action differential has exactly the physical magnetic convention; conjugating that entire convention would only reverse the phase sign. Define $c_{j,\ell}^-(v)=\overline{c_{j,\ell}^+(\bar v)}$, holomorphically.

We recall the two exact gauge identities, necessary also off the physical grid. Changing $x$ by an integer $a$, thus changing $\ell$ by $A_j a$, multiplies $c_{j,\ell}^+(v)$ by $e^{-2\pi iN\sigma(a,v)}$. Changing $v$ by $a$ and $\ell$ by $-a$ while retaining the same lifted root multiplies it by the common factor $(-1)^{Na_1a_2}e^{-i\pi N\sigma(a,v)}$. Negative coefficients receive reciprocal factors. These identities follow from the exact flat-section deck law and $L^j=I\bmod2$; their parity and unit calibrations were checked in the earlier contour proof, and the holomorphic continuation preserves them. All coefficient amplitudes are independent of integer lift choices.

For a fixed ordered pair $(\ell,h)\in\mathcal D_d\times\mathcal D_r$, define its uncentered bare residual $$b_{\ell,h}(v)=x^0_{d,\ell}(v)-x^0_{r,h}(v).$$ The residual modulo $\mathbb Z^2$ is unambiguous. Although the periods differ, the derivative of this residual is exponentially small. Indeed $$A_j^{-1}=\frac{P_u-\lambda^jP_s}{\lambda^j-1},\qquad
 \|A_d^{-1}-A_r^{-1}\|\le C\lambda^{-r}.                     \tag{2}$$ Here $P_u,P_s$ are the fixed real spectral projectors of $L$. The complete balanced pair phase has exact derivative $$d_v(S_{d,\ell}-S_{r,h})
    =\sigma(b_{\ell,h}(v)+e_{\ell,h}(v),dv),
 \qquad \|e_{\ell,h}\|_\infty\le 2\cdot10^{-18},             \tag{3}$$ including the complex domains. Notice that the common $v/2$ terms cancel. This is why the difference-clock, opposite-conjugate sewing is used; a same-sign opposite-displacement sewing would have a quadratic residual term.

### 2. Holomorphic periodic Gaussian selection of residuals at unequal periods

Let $K=10^6$, and fix $u\in[-1/2,1/2)^2$. Introduce the periodized Gaussian $$g_{N,u}(b)=\frac{KN}{\pi}
          \sum_{a\in\mathbb Z^2}e^{-KN|b+a-u|^2}$$ on real residuals modulo the integer lattice. Its integral in the center $u$ over the fundamental square is one for every real residual $b$. For a real residual selection on the literal grid, define the signed masked scalar correlation $$S_{N,m}(u)=\frac1N\sum_{k\bmod N}
       \sum_{\ell\in\mathcal D_d,\ h\in\mathcal D_r}
 c_{d,\ell}^+(Jk/N)c_{r,h}^-(Jk/N)
                 g_{N,u}(b_{\ell,h}(Jk/N)).                  \tag{4}$$ We need an exactly periodic holomorphic extension, not an informal analytic continuation of a centered residual with hard branch cuts. At unequal periods, $b_{\ell,h}$ is not precisely constant as a function of $v$, and a single centered class need not be invariant under relabeling $v\mapsto v+n$. The following lift-summed extension corrects this issue: $$f_u(v)=\frac{KN}{\pi}
  \sum_{\ell,h}\sum_{a\in\mathbb Z^2}
    c_{d,\ell}^+(v)c_{r,h}^-(v)
 e^{-2\pi iN\sigma(a,v)}
       \exp\left(-KN\sum_{j=1}^2
               (b_{\ell,h,j}(v)+a_j-u_j)^2\right).          \tag{5}$$ The squares in the complex formula are holomorphic squares, not absolute squares. Each term corresponds to changing the signed lift difference by $a$. Equation (5) is holomorphic on both strips: the deck sums at fixed dimensions are finite, and the Gaussian lattice sum converges absolutely locally uniformly (its quadratic negative growth dominates the linear growth of the extra magnetic factor).

Independence of representatives is exact: changing the signed lift difference by $a_0\in\mathbb Z^2$ changes $b$ to $b+a_0$ and the coefficient product by $e^{-2\pi iN\sigma(a_0,v)}$; reindex $a$ to $a+a_0$. Under $v\mapsto v+n$, the two deck label sets are each relabeled by subtracting $n$, which keeps both actual and bare lifted roots the same. Their common translation factors cancel between the conjugate signs. The additional factor $e^{-2\pi iN\sigma(a,n)}=1$ for integer $a,n$. Consequently $f_u$ is exactly periodic in $v$ with period lattice $\mathbb Z^2$, including on the complex strips. On the physical grid $v=Jk/N$ the extra magnetic factors equal one, so $$S_{N,m}(u)=N^{-1}\sum_{k\bmod N} f_u(Jk/N).                \tag{6}$$

### 3. Complete contour and alias estimate for the actual scalar correlation

Let $R_1=3.5,R_2=2.5,R_{\max}=3.5$. For a Fourier coefficient $\widehat f_u(Nn)$, $n\in\mathbb Z^2$, shift the single coordinate of greatest weighted gradient with the sign giving decay, i.e. maximizing $R_i |(J^Tu+n)_i|$. The earlier exact phase derivative and the lift factor show that the total phase gradient of the summand in (5), including the Fourier kernel, has leading vector $J^T(b_{\ell,h}(v)+a)+n$, with an error bounded by $2\cdot10^{-18}$ in sup norm. By (2), along such an imaginary segment the real part of $b_{\ell,h}$ is exactly its real input value, and its imaginary part is $O(\lambda^{-r})$. Thus the modulus of the exponential phase is bounded by $$\exp\left(-2\pi N\max_i R_i |(J^Tu+n)_i|
 +2\pi R_{\max}N|b_{\ell,h}(v)+a-u|
 +C10^{-18}N\right)$$ where the residual norm in the middle term is evaluated at the real input. This follows by integration of (3) along the imaginary segment, using the reality of the phase on the real slice. The Gaussian factor has modulus $$\exp\{-KN|b_{\ell,h}(v)+a-u|^2+O(KN\lambda^{-2r})\}.$$ Absorb the linear error by completing a square: $$-K|x|^2+2\pi R_{\max}|x|
       \le -\tfrac12 K|x|^2+
                 \frac{2\pi^2 R_{\max}^2}{K}.$$ The remaining half-Gaussian lattice sum is uniformly bounded in its real center, so the contour integral and amplitude bounds give $$\begin{aligned}
|\widehat f_u(Nn)|&\le C N\#\mathcal D_d\#\mathcal D_r\,
\exp\bigl[-\tfrac H2(d+r)\\
 &\qquad+10\cdot10^{-9}(d+r)
       -2\pi N\max_iR_i|(J^Tu+n)_i|\\
 &\qquad+\frac{2\pi^2R_{\max}^2}{K}N+C10^{-18}N
       +O(KN\lambda^{-2r})\bigr].
\end{aligned}
\tag{7}$$ In particular the amplitude count here is that of *two* unequal period roots, not four. The derivative estimate is independent of the forward orbit Lyapunov factor.

Exact sampling of periodic analytic functions gives $$\frac1{N^2}\sum_{k\bmod N}f_u(Jk/N)
     =\sum_{n\in\mathbb Z^2}\widehat f_u(Nn).$$ For centered $u$, put $D(u)=\max\{2.5|u_1|,3.5|u_2|\}$. The minimum of $\max_iR_i|(J^Tu+n)_i|$ over all $n\in\mathbb Z^2$ equals $D(u)$, since $J$ only permutes and negates coordinates. The bounded set of nearest aliases and the remaining geometric lattice tail yield the uniform sum bound $C e^{-2\pi N D(u)}$. Since $\#\mathcal D_j=|\det(L^j-I)|\le C e^{Hj}$, (6)--(7) prove $$\begin{aligned}
|S_{N,m}(u)|&\le C N^2\exp\bigl[\tfrac H2(d+r)-2\pi N D(u)\\
 &\qquad+10\cdot10^{-9}(d+r)
    +\frac{2\pi^2R_{\max}^2}{K}N\\
 &\qquad+C10^{-18}N+O(KN\lambda^{-2r})\bigr].
\end{aligned}
\tag{8}$$ The factor $N^2$ includes one $N$ from the Gaussian normalization and one $N$ from the scalar $1/N$ grid sewing, which is essential.

In particular, on $$E=\{u\in[-1/2,1/2)^2: D(u)\ge0.27\}$$ we have $|S_{N,m}(u)|\le C e^{-0.08N}$ for all sufficiently large $N$, uniformly every canonical clock and every $u\in E$. Indeed $d+r\le1.77N$, $\tfrac H2(d+r)<1.593N$, $2\pi D(u)N\ge0.54\pi N>1.696 N$, the square-completion loss is less than $0.00025N$, and the other exponential errors are negligible at this margin. No absolute root cancellation has been assumed: the entire exponential unsigned half-density pair count has been explicitly paid.

### 4. A single smooth complement containing the entire actual scalar

Integrate the normalized Gaussian masks in their centers. Define $$g_{N,E}(b)=\int_E g_{N,u}(b)\,du,\qquad
 g_{N,E^c}(b)=\int_{E^c}g_{N,u}(b)\,du .$$ They are smooth periodic nonnegative functions of the real residual, $g_{N,E}+g_{N,E^c}=1$ exactly. Tonelli for finite deck sums and the absolute lattice Gaussians, then (8), give the complete signed far subtotal $$\left|\frac1N\sum_{k\bmod N}\sum_{\ell,h}
 c_{d,\ell}^+(Jk/N)c_{r,h}^-(Jk/N)
                         g_{N,E}(b_{\ell,h}(Jk/N))\right|
       \le Ce^{-0.08N}.                                    \tag{9}$$ Thus (1) becomes an actual scalar sewing supported in this one smooth near-residual complement, with $O(1)$ physical matrix approximation error and the exponentially small deleted subtotal. It holds for every clock in the original canonical band, not just an arithmetic subsequence. It uses no modification or averaging of the physical parameter. When substituting this near sewing into the prescribed canonical energy, the $O(1)$ per unnormalized trace discrepancy costs $O(1/N)$ in squared weighted difference; the cross term tends to zero by the already established $O(N/\log N)$ full canonical bound and Cauchy--Schwarz. Hence the complete weighted canonical energy equals the one computed from the single near complement up to additive $o(1)$. This is an actual scalar residual deletion, though not yet a bound on the retained complement.

For clarity, the geometric size statement can be made without a probabilistic or weighted-mass assumption. For any fixed $h,v$ the bare centers $A_d^{-1}\ell\bmod\mathbb Z^2$ are a uniform finite subgroup, and displacing them by the other bare root and $v$-offset only translates it. Its dual annihilator is $A_d^{\mathsf T}\mathbb Z^2$. Every nonzero vector in that annihilator has Euclidean norm at least $c\lambda^{d/2}$: in a fixed dual eigenframe, the product of the expanding and contracting coordinates of a nonzero integer vector has magnitude bounded below, because it is a nonzero constant multiple of an integral anisotropic quadratic form of nonsquare discriminant. Applying $A_d^{\mathsf T}$ multiplies the product by $|(\lambda^d-1)(\lambda^{-d}-1)|\ge c\lambda^d$, so the lower bound follows. This is the same quadratic norm argument as the exact structural lattice packing estimates.

The Fourier coefficients of $g_{N,E}$ are those of $1_E$ times $e^{-\pi^2|k|^2/(KN)}$. They have modulus at most that Gaussian. Averaging over the finite bare subgroup therefore gives $\operatorname{area}(E)+o(1)$ uniformly over all translations, since all the retained nonzero dual labels have norm at least $c\lambda^{d/2}$ and their total Gaussian tail tends to zero superexponentially. This controls the *unweighted* pair count with the smooth mask exactly through averaging over the larger-period root label. No claim about its fraction of the exponentially weighted absolute half-density mass is needed for (9). In particular $$E^c=\{|u_1|<0.27/2.5,\quad |u_2|<0.27/3.5\},
 \qquad \operatorname{area}(E^c)=\frac{4(0.27)^2}{(2.5)(3.5)}
       <0.034.$$ The smooth selected mask therefore covers a limiting fraction greater than $96.6\%$ of the bare ordered pair labels for every translated fibre, in the unweighted count. The retained root pairs have exponentially many labels and substantial unsigned mass; their signed total is still unestimated. The Gaussian smoothing is part of the exact theorem; replacing it by a discontinuous hard mask is not asserted. The result uses the actual full scalar two-clock sewing and genuine complex phase/gauge, not a fourth-moment proxy.
