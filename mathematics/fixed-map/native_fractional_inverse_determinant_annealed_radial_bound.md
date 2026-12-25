# Fractional inverse determinant moment and the radial annealed bound

**Registry:** BGS-TRACE-1417.

# Fractional negative moments in the radial disk {#sec:fractional-inverse-radial}

Let $D(z)=\operatorname{diag}(z_1,\ldots,z_N)$, with the $z_i$ independent Haar phases, and define $f_z(w)=\det(I-wD(z)M_N)$. Suppose $p_N=\max_{ij}|(M_N)_{ij}|^2\to0$, as in the preceding annealed principal-minor estimate. For every fixed $0<r<1$ and $0<\gamma\le (1-r^2)/(2r^2)$, we have $$1\le\mathbb E|f_z(r)|^{-2\gamma}
 \le e^{2\gamma r N\sqrt{p_N}/(1-r^2)}(1+Z_N(1))
 =\exp(o(N)). \tag{1}$$ If the entry cap is polynomial, the logarithm of the upper bound is $O_{r,\gamma}(N(\log\log N)^2/\log N)$.

For each fixed $z$, the zeros of $f_z$ lie on the unit circle, so $u_z(t)=\log|f_z(e^{it})|$ is integrable with circle mean zero. The scalar logarithmic Fourier series, applied to each unitary eigenvalue factor, gives its Poisson extension at $r$ as $\log|f_z(r)|$ and gives $$\int\cos t\,u_z(t)\,\frac{dt}{2\pi}
   =-\tfrac12\operatorname{Re}\operatorname{Tr}(D(z)M_N).$$ The last trace has absolute value at most $N\sqrt{p_N}$, uniformly over the phases. As a function of $x=\cos t$, the Poisson kernel $P_r(t)=(1-r^2)/(1-2rx+r^2)$ is convex. Its affine secant on $[-1,1]$ is $$L_r(t)=\frac{1+r^2}{1-r^2}+\frac{2r}{1-r^2}\cos t .$$ Hence $K_r=L_r-P_r\ge0$, with circle integral $a_r=2r^2/(1-r^2)$. The preceding first Fourier estimate yields $$-\log|f_z(r)|
 \le \int K_r(t)u_z(t)\frac{dt}{2\pi}
    +\frac{r}{1-r^2}N\sqrt{p_N}.$$ Jensen's inequality for the probability kernel $K_r/a_r$ gives $$|f_z(r)|^{-2\gamma}
 \le e^{2\gamma r N\sqrt{p_N}/(1-r^2)}
     \int \frac{K_r(t)}{a_r}|f_z(e^{it})|^{2\gamma a_r}
                  \frac{dt}{2\pi}.$$ Averaging over $z$, invoking common-phase invariance and $x^{\gamma a_r}\le1+x$ for $x\ge0$ and $\gamma a_r\le1$, and applying Parseval proves the upper bound in (1), because $\mathbb E|f_z(1)|^2=Z_N(1)$. The lower bound follows from Jensen and the zero mean of $\log|f_z(r)|$. Boundary logarithmic singularities are integrable.

The exact symmetric-power generating identity at $|w|<1$ gives $$\det(I-wD(z)M_N)^{-1}
  =\sum_{m\ge0}w^m\operatorname{Tr}\operatorname{Sym}^m(D(z)M_N).$$ For fixed $N,r<1$, convergence is uniform in $z$ by the symmetric-power dimension bound. The normalized occupation basis vectors, indexed by $\mathbf n\in\mathbb N_0^N$ with $|\mathbf n|=m$, acquire the distinct phase monomials $z^{\mathbf n}$ under $\operatorname{Sym}^m D(z)$. Phase Parseval yields $$\mathbb E|f_z(r)|^{-2}=
 \sum_{m\ge0}r^{2m}\sum_{|\mathbf n|=m}
 \left|\left\langle\mathbf n,
       \operatorname{Sym}^m(M_N)\mathbf n\right\rangle\right|^2 .
 \tag{2}$$ Thus the full positive bosonic return series (2) is subexponential at every fixed $r\le1/\sqrt3$. For any fixed $r<1$ and $c>0$, (1) also gives $$\mathbb P\{-N^{-1}\log|f_z(r)|\ge c\}
 \le \exp(-2\gamma cN+o(N)).$$ The corresponding positive logarithmic tail is at most $\exp(-2cN+o(N))$ by $\mathbb E|f_z(r)|^2=Z_N(r^2)\le Z_N(1)$. These bounds use independent phases and fixed radii. They are neither an inverse-square assertion for all radii nor an estimate for the Heisenberg-scale unmarked statistic.

#### A limitation of positive-moment interpolation.

The squared principal-minor estimate alone does not extend to arbitrary higher positive determinant moments. Indeed, consider the normalized real symmetric Sylvester Hadamards $H_N$ for $N=2^\ell$, $\ell\ge1$. They satisfy $H_N^2=I$, $\operatorname{Tr}H_N=0$ and maximum squared entry $1/N$. Tilt each independent phase by the Poisson kernel whose mean is $ia$, with $0<a<1$. Every positive analytic moment of one phase is then $(ia)^k$; thus, including repeated label indices, $$\mathbb E_{\mu}\operatorname{Tr}((D(z)H_N)^k)
     =(ia)^k\operatorname{Tr}H_N^k .$$ The uniformly convergent trace logarithm at fixed $r<1$ gives $$\frac1N\mathbb E_\mu\log|\det(I-rD(z)H_N)|
       =\tfrac12\log(1+r^2a^2).$$ The relative entropy of a Poisson kernel with center $b$, $|b|=a$, with respect to Haar is $-\log(1-a^2)$: its log density is $\log(1-a^2)-2\log|1-\overline b z|$ and the expectation uses the harmonic Poisson identity. Entropy is additive under products. Jensen under the tilted law therefore gives, for $q>1$, $$\frac1N\log\mathbb E_{\rm Haar}
       |\det(I-rD(z)H_N)|^{2q}
 \ge q\log(1+r^2a^2)+\log(1-a^2).$$ For $qr^2>1$, the right-hand side is strictly positive for a sufficiently small fixed $a>0$. Higher positive moments can therefore grow exponentially despite a flat doubly stochastic transition matrix and subexponential squared principal-minor sum. This example concerns only an abstract comparison matrix, not the actual map or an inverse-determinant lower bound.
