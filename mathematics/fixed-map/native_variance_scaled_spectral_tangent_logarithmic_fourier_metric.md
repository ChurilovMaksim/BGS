# Variance-scaled Gaussian phase metric and actual logarithmic Fourier correspondence

**Registry:** BGS-TRACE-1386.

## Variance-scaled spectral perturbations and the logarithmic Fourier metric

We refine the preceding tangent Gaussian theorem even for shrinking spectral ranks. Keep its notation, with $q_B=\|B-\operatorname{tr}_N(B)I\|_{2,N}^2$. Uniformly on a fixed sufficiently small complex disc, the isolated mixed-transfer root satisfies $$\log\lambda(s)=-i\operatorname{tr}_N(B)s-\frac12 v_N(B)s^2
                         +O(q_B|s|^3).
 \tag{*}$$ In particular the cubic error scales with the full centered Hermitian variance, not merely with the operator-norm bound.

To prove this, factor the scalar exponential exactly and take $B$ centered. Use the scalar/centered block matrix of $K(s)$ in label space, denoted by $a_s,\beta_s,\gamma_s,D_s$ (scalar, row, column, centered block respectively). Unitarity gives three exact identities: the total entry sum of $K(s)$ divided by $N$ equals $\operatorname{tr}_N e^{-isB}$; its row sums are the diagonal of $e^{-isB}$; and its column sums are the diagonal of $M^*e^{-isB}M$. These hold for the analytic extension because $\bar B=B^T$. The exponential series and diagonal contraction give $$\begin{split}
 a_s&=1-\frac12q_Bs^2+O(q_B|s|^3),\\
 \beta_s&=s\beta_1+O(\sqrt{q_B}|s|^2),\qquad
 \gamma_s=s\gamma_1+O(\sqrt{q_B}|s|^2),\\
 \|\beta_1\|+\|\gamma_1\|&\le2\sqrt{q_B}.
 \end{split}$$ Indeed $\operatorname{tr}_N|B|^j\le C^{j-2}q_B$ for $j\ge2$, while $\|B^j\|_{2,N}\le C^{j-1}\sqrt{q_B}$. The Euclidean row and column norms above are exactly in normalized matrix units because the unit scalar vector is $N^{-1/2}\mathbf1$. The centered resolvent $R_s=(\lambda(s)-D_s)^{-1}$ is uniformly bounded on a fixed smaller disc, and $\|R_s-R_0\|=O(|s|)$, by the uniform gap and analytic root bound. Insert these estimates into the exact scalar Schur equation $\lambda(s)=a_s+\beta_sR_s\gamma_s$. The quadratic coefficient is the previously evaluated $-v_N(B)/2$; replacing $R_s$ by $R_0$ costs $O(q_B|s|^3)$, as do all higher block remainder terms. Since $v_N(B)\le Cq_B$, taking the logarithm gives $(*)$. The other eigenvalues remain in a uniform strictly smaller disc by the same Riesz argument as before, even after factoring back the scalar on a sufficiently small complex disc.

For a true spectral direction $H=H^*$ commuting with $U=ZM$, set $B=Z^*HZ$ and $q_H=\|H-\operatorname{tr}_NH\,I\|_{2,N}^2=q_B$. Its gauge-orthogonality gives $q_H\le v_N(B)\le C_\rho q_H$. Therefore for real $|s|\le s_0$ with a fixed sufficiently small $s_0$, $$e^{-Cm q_Hs^2}\le|\lambda(s)|^m\le e^{-cm q_Hs^2}.$$ Its actual word overlap differs from this root power by $O(N\rho_0^m)$, $\rho_0<1$. Shrinking $s_0$ if necessary, this error is exponentially small relative to the root modulus as well. For any spectral projection of rank $r\le N/2$, $q_H=(r/N)(1-r/N)$; consequently its factorized word overlap attenuates by $\exp[-\Theta(rs^2)]$ at $m\asymp N$, even for rank one and fixed small $s$. If $r\to\infty$, the phase-removed crossover at $s=u/\sqrt r$ has Gaussian scale $mv_N(B)/r\in[c,C]$ and error $O(r^{-1/2})+O(N\rho_0^m)$, for bounded $u$.

#### Actual logarithmic phase Fourier metric.

Let $D$ be the generator-diagonal projection on Hilbert--Schmidt matrix space, and retain the proved logarithmic energy-bin return bound $$\|DU^h\|_{2,N}^2\le C(e^{-c|h|}+N^{-\eta}),
 \qquad 1\le |h|\le a\log N$$ for fixed $a,c,\eta>0$. For every fixed nonzero $h$, the left hand side tends to zero. In fact $g-g\circ F^{\pm h}$ is a nonzero nonconstant real analytic function: a constant difference has zero mean and invariance of the centered nonconstant $g$ under this iterate contradicts mixing. Its small sublevel has area $O_h(d^{\beta_h})$ for some $\beta_h>0$, by the finite-direction derivative covering argument. In the exact positive energy-bin estimate, the sum of classical overlapping cutoff products is bounded by $25{\bf1}_{|g-g\circ F^{\pm h}|\le4d}$, and the fixed-clock quantum error is $O_h(N^{-1}d^{-C})$. Choosing a sufficiently small inverse-power $d$ proves the assertion. Thus the finite clocks converge individually, while the summed tail for $H\le|h|\le a\log N$ is at most $Ce^{-cH/2}+C\log N\,N^{-\eta/2}$ after taking square roots. Sending first $N$ and then $H$ to infinity yields $$\sum_{1\le |h|\le a\log N}\|DU^h\|_{2,N}=o(1).
 \tag{**}$$

Let $f_N$ be any real trigonometric polynomial on the phase circle with degree at most $(a/3)\log N$, and $\|f_N\|_\infty\le C_f$ fixed; its coefficients and those of $f_N^2$ are bounded by $C_f$ and $C_f^2$, respectively. Define the exact spectral direction $H_N=f_N(U)$ by Laurent polynomial calculus. Equation $(**)$ and $|\operatorname{tr}_N U^h|\le\|DU^h\|_{2,N}$ give, uniformly over this whole growing class, $$\|D H_N-\widehat f_N(0)I\|_{2,N}=o(1),\quad
 \operatorname{tr}_NH_N=\widehat f_N(0)+o(1),\quad
 \operatorname{tr}_NH_N^2=\widehat{f_N^2}(0)+o(1).$$ For $B_N=Z^*H_NZ$, both tangent diagonal vectors $a,b$ equal the centered generator diagonal of $H_N$, hence have norm $o(1)$; the fixed stochastic inverse bound gives $\|h\|_\pi=o(1)$ as well. The exact tangent metric is therefore $$\boxed{\quad
 v_N(B_N)=\int_{\mathbb T}\left|f_N-\int_{\mathbb T}f_N\,d\vartheta/(2\pi)\right|^2
                  \frac{d\theta}{2\pi}+o(1).
 \quad}$$ It coincides with Haar spectral variance uniformly in this logarithmically growing bandwidth. This is a true spectral-direction result for the fixed map and exact eigenprojectors, not an estimate at Fourier bandwidth comparable to $N$ or an evaluation of the unmarked canonical trace.
