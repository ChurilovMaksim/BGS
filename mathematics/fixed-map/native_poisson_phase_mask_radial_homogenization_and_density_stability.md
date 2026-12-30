# Native Bernoulli phase-mask radial homogenization and exact coarse-density stability under Poisson generator phases

**Scope.** This is a companion to `native_positive_ratio_poisson_phase_anova_and_exact_influence.md`. It retains the literal actual generator eigenbasis, unchanged physical spectrum and the same exact auxiliary harmonic representation. We prove that a Bernoulli reset mask in that representation converges, uniformly in its probability, to scalar radial damping and a smaller Poisson phase noise. We then prove a universal finite positive coarse-density variance bound for this heavy-tailed phase noise, without assuming bounded microscopic phase perturbations. Neither statement evaluates the needed physical single projected unmatched upper pin; all density-mixture and microscopic caveats are kept.

Use the same notation $r,t,F_z,\nu_t,h_B$ as in the companion. For $0\le q\le1$, put $t_1=t^q$, $t_2=t^{1-q}$ (at exponent zero the Poisson law is the point mass at one). The nonnegative support generating function has the exact mask representation
$$
 W_N(q)=\sum_B h_B q^{|B|}
 =\int E|F_z(w)|^2\,dz,
 \quad w_i\stackrel{\rm ind}{\sim}q\nu_t+(1-q)\delta_t.
 \tag{1}
$$
Indeed select the coordinates reset to $t$ independently with probability $1-q$; the squared norm of the conditional expectation is the sum of those orthogonal support weights avoiding the reset set. Average the masks to obtain (1).

The actual native radial homogenization is
$$
 \boxed{\sup_{0\le q\le1}\left|W_N(q)-
       \int E_{w_i\sim\nu_{t_1}\ {\rm ind}}
                  |F_z(t_2 w)|^2\,dz\right|\longrightarrow0.}  \tag{2}
$$
The second quantity is always at most the first, at each dimension. In it the scalar effective radial parameter is $(1-q)b$, while the auxiliary generator phase Poisson noise has parameter $qb$. The rational inner form of $F_z$ is valid even when the new numerator radius exceeds one: the denominator stays strictly interior, and the determinant contraction proof applies unchanged. No continuation of the earlier ratio expansion outside its admitted domain is used.

## 1. Exact one-coordinate comparison

Hold the other coordinates at any values in the closed polydisk. The section $f(w)=(u_0+u_1w)/(1-\mu w)$ has $|\mu|\le r$. Its mean is $f(t)$ under both the mask law $q\nu_t+(1-q)\delta_t$ and the law $t_2\nu_{t_1}$, by analyticity and $t_1t_2=t$. The variance in the first law is $q\operatorname{Var}_{\nu_t}f$. Apply the exact geometric-series variance formula of the companion to the second law, by replacing the section with $f(t_2 w)$. The variance ratio to $\operatorname{Var}_{\nu_t}f$ is
$$
 \rho_{N,q}(\mu)=\frac{t_2^2(1-t_1^2)}{1-t^2}
                      \frac{1-|\mu|^2}{1-t_2^2|\mu|^2}.       \tag{3}
$$
If the full variance vanishes, both conditional variances vanish; (3) still defines the comparison coefficient. The first factor is $(t^{2(1-q)}-t^2)/(1-t^2)\le q$, by convexity of the exponential in $1-q$, and the second is in $[0,1]$. Thus $0\le\rho_{N,q}\le q$. This proves the claimed finite direction by replacing the coordinate laws one at a time, retaining all other coordinates and their independence.

There is a uniform integrated variance bound even when the other coordinates are interior. Write the same section uniquely as $f(w)=u+v B_\mu(w)$, where $B_\mu(w)=(w-\bar\mu)/(1-\mu w)$ is the degree-one disk automorphism. Since $|f|\le1$ and $B_\mu$ maps the disk onto itself, $|u|+|v|\le1$. Consequently the section variance in the full Poisson law satisfies
$$
 \operatorname{Var}_{\nu_t} f
  =|v|^2\frac{(1-t^2)(1-|\mu|^2)}{|1-t\mu|^2}.
$$
With the other coordinates fixed, $\mu(z)=rz c_i(rz)$ is analytic in $z$ with $\mu(0)=0$ and $|\mu|\le r$. The harmonic-mean argument of the companion therefore gives
$$
               \int\operatorname{Var}_{\nu_t} f\,dz\le1-t^2,  \tag{4}
$$
uniformly in every other allowed-coordinate configuration. The multiplier $v$ need not be analytic or constant in $z$; its pointwise modulus bound alone proves (4).

## 2. Uniform native good configurations across all mixed coordinate laws

In the sequential comparison, the other coordinates have independent laws of either mask or scaled-Poisson type, in any arrangement, possibly depending on the chosen coordinate and on $N,q$. All these laws are supported in the closed disk and have
$$
 E|w_j-1|^2\le C_b/N
$$
uniformly. For the mask law this follows from $E_{\nu_t}|w-1|^2=2(1-t)$ and $|t-1|^2$. For the scaled-Poisson law $Ew=t$ and $E|w|^2=t_2^2$, so $E|w-1|^2=1-2t+t_2^2\le2(1-t)$. Set the selected coordinate to one when forming the matrix $V^{(i)}=W^{(i)}U$ of its true auxiliary first-return section.

Here is a rowwise version of the fixed-date transfer which ensures uniformity even for different other-coordinate laws at different comparison steps. For a fixed $d$ and deterministic coordinate vector $e_i$, use the contraction telescoping identity
$$
 ((V^{(i)})^d-U^d)e_i
 =\sum_{j=0}^{d-1}(V^{(i)})^{d-1-j}(W^{(i)}-I)U^{j+1}e_i .
$$
Each first factor is contractive; the remaining deterministic unit vector before multiplication by $W^{(i)}-I$ gives squared expected norm at most $C_b/N$. Thus the total squared expected norm is bounded by $d^2 C_b/N$, simultaneously in the chosen label and every arrangement of coordinate laws. This relies on no averaging of the laws across comparison steps.

Combine this with the literal actual fixed-date diagonal-return result (9) in the companion. Uniformly over these mixed-law arrangements, the averaged label/phase probability that any of the first $K$ selected diagonal return coefficients exceeds a given fixed tolerance tends to zero. The first-return identity and finite Schur recursion are also valid for $V^{(i)}$ contractive rather than unitary: the same underlying unitary colligation with the other row contractions proves that $c_i$ is Schur. The continuity argument in that companion yields, for fixed $K$ and $\eta>0$, a good label/phase probability tending to one uniformly in the mixed laws and in $q$, where each of the first $K$ parameters has modulus at most $\eta$. On this event the bound on the **whole** origin circle is
$$
 1-|\mu(z)|^2\ge(1-r^2)\left(1+\sum_{\ell=1}^K
       \left(\frac{1-\eta}{1+\eta}\right)^\ell r^{2\ell}\right)
       =(1-r^2)L_{N,K,\eta}.                                 \tag{5}
$$
This is exactly the finite recursive gap proof already given there.

Uniformly for $q\in[0,1]$, the first factor of (3) differs from $q$ by $O_b(1/N)$, by the uniform second-order exponential Taylor bound. On a good event,
$$
 0\le 1-\frac{1-|\mu|^2}{1-t_2^2|\mu|^2}
   \le\frac{1-t_2^2}{1-|\mu|^2}
   \le\frac{1-t^2}{(1-r^2)L_{N,K,\eta}} .
$$
For each fixed good configuration these estimates hold for all $z$. Therefore the integrated error of replacing one coordinate is at most $(1-t^2)$ times
$$
 O_b(N^{-1})+\frac{1-t^2}{(1-r^2)L_{N,K,\eta}}
$$
on the good event, using (4), and at most $1-t^2$ on the bad event. Sum the $N$ sequential comparison steps. The averaged bad probability tends to zero uniformly as just proved. Take $N\to\infty$ at fixed $K,\eta$, then $\eta\downarrow0$, then $K\to\infty$, using $N(1-t^2)\to2b$ and $(1-t^2)/(1-r^2)\to b/a$. The resulting upper error is at most $2b^2/[a(K+1)]$ in the ordered limit for every finite $K$, and therefore zero. This proves (2). The bound is uniform but not quantitative in $N$, and it does not justify differentiating (2) twice at $q=1$.

## 3. Universal finite coarse-density variance under the heavy-tailed Poisson phase family

This additional statement does not require the native return suppression and is valid for any unitary in any chosen basis. It avoids estimating the expected absolute sizes of all phase angles, which can grow logarithmically.

For $R,\delta>0$ put $s=e^{-R/N}$, $u=e^{-\delta/N}$ and take independent boundary variables $w_j\sim\nu_u$. Define the normalized positive circular Poisson density
$$
 X_R(U',z)=2\Re\frac1N\operatorname{Tr}(I-szU')^{-1}-1,
 \qquad U'=WU.
$$
The exact conditional mean at each common origin is
$$
 E_w X_R(WU,z)=X_{R+\delta}(U,z)                              \tag{6}
$$
by holomorphic polydisk mean-value and scalar radial multiplication. Moreover the following finite estimate holds:
$$
 \boxed{\int E_w|X_R(WU,z)-X_{R+\delta}(U,z)|^2\,dz
    \le \frac{4(1-u^2)s^2}{N(1-s^2)^2}
       \longrightarrow \frac{2\delta}{R^2}.}                \tag{7}
$$
For fixed $N$ the bound is stated explicitly; the displayed limit is that of its upper bound with $R,\delta$ fixed. The same formula may be used directly for varying parameters.

To prove it, let $H_z(W)=N^{-1}\operatorname{Tr}(I-szWU)^{-1}$. With all other phases fixed on the boundary, write the one-row determinant factor as $d_0(z)(1-w_i\mu(z))$, $\mu(z)=sz c_i(sz)$. The analytic trace identity $H_z=1-N^{-1}z\partial_z\log\det(I-szWU)$ gives the section
$$
 H_z(W)=\text{term independent of }w_i+\frac{z\mu'(z)}N
                                               \frac{w_i}{1-w_i\mu(z)} .
$$
Use the exact one-variable variance formula, now with Poisson center $u$:
$$
 \operatorname{Var}_{\nu_u}H_z
 =\frac{(1-u^2)|z\mu'(z)|^2}
       {N^2|1-u\mu(z)|^2(1-|\mu(z)|^2)}.
$$
The Schur function $v\mapsto v c_i(v)$ maps the disk into itself. Schwarz--Pick, obtained by composing disk automorphisms at the evaluation point and applying Schwarz's lemma to the resulting function vanishing at zero, gives
$$
 |z\mu'(z)|\le\frac{s(1-|\mu(z)|^2)}{1-s^2}\qquad (|z|=1).
$$
Hence its variance is bounded by $(1-u^2)s^2/[N^2(1-s^2)^2]$ times $(1-|\mu|^2)/|1-u\mu|^2$. As before this last function has $z$-mean at most one by the harmonic kernel $(1-u^2|\mu|^2)/|1-u\mu|^2$ and $\mu(0)=0$. This estimate is uniform over the other boundary phases. Integrate and sum all $N$ terminal conditional variances; the variance under the full independent product is at most this sum by the orthogonal support decomposition (or Efron--Stein). Finally $|2\Re(H_z-EH_z)|^2\le4|H_z-EH_z|^2$. Together with (6) this proves (7).

For the ratio itself, the exact logarithmic identity, valid also after swapping its two positive radial parameters, is
$$
 \log|F_z(t\mathbf1)|^2=-\int_{b-a}^{b+a} X_y(U,z)\,dy
 \quad(b>a).
$$
It follows by differentiating $\log|D_U(e^{-y/N}z)|^2$ with respect to $y$, whose derivative is $X_y(U,z)-1$, and including normalization $-2a$. For two arbitrary positive parameters the identity is obtained by swapping $a,b$ if needed, since $|r-t z\lambda|^2=|t-r z\lambda|^2$ for every unit eigenvalue $\lambda$. Thus for $b>a$, applying (7) for each width and the 1-Lipschitz exponential on nonnegative exponents gives the exact comparison consequence
$$
 \left|E_{w,z}Z_{a,b}(WU,z)-E_z Z_{a,b+\delta}(U,z)\right|
       \le\int_{b-a}^{b+a}
            \sqrt{\frac{4(1-e^{-2\delta/N})e^{-2y/N}}
                           {N(1-e^{-2y/N})^2}}\,dy .             \tag{8}
$$
It controls actual auxiliary noise, including its rare large angles, without a microscopic eigenangle coupling. At fixed parameters the limiting upper bound on the right is $\sqrt{2\delta}\log((b+a)/(b-a))$. In particular when $b\to\infty$ with fixed $a$, and $\delta=O(b)$, this error tends to zero in the ordered large-dimension limit.

Taking (2) with $q<1$ fixed and $b\to\infty$, use (8) at parameter $(1-q)b$ and noise parameter $qb$. It gives the explicit ordered-scale consequence
$$
 \lim_{b\to\infty}\limsup_{N\to\infty}
       |W_N(q)-E_z Z_{a,b}(U,z)|=0,\qquad a>0,\quad 0\le q<1.
 \tag{9}
$$
For sufficiently large $b$ the condition $(1-q)b>a$ holds. This consequence and the terminal influence limit $2b$ allow nontrivial density mixtures: in a sine density mixture, the physical wide-probe Laplace response tends to $E e^{-2aD}$; it need not equal $e^{-2a}$. Neither (2), (7) nor (9) supplies that missing upper pin. In particular the uniform $o(1)$ in (2) at fixed radii does not imply a native second factorial support moment bound or convergence of its endpoint derivatives. Those require finer estimates. The actual density remains the main unresolved input, and no assertion is made that this heavy-tailed noise preserves the full microscopic point process.
