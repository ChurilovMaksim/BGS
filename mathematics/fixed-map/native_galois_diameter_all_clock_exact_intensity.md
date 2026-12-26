# Uniform generator diameter separation and exact all-clock cyclotomic intensity distinction

**Registry:** BGS-TRACE-1519.

## A uniform generator diameter gap and exact all-clock intensity distinction

Let $N=41^n$, $n\geq3$, and use the literal algebraic generator and metaplectic matrix, together with the cyclotomic twists $A_{N,t},M_{N,t},U_{N,t}(s)$ defined above. Let $${\cal T}_N=\{t\in(\mathbb Z/N\mathbb Z)^\times:
                 N/3 < (7t\bmod N) < 2N/3\},$$ where the residue is chosen in $\{0,\ldots,N-1\}$. Multiplication by $7$ permutes the units. Counting all residues and subtracting the multiples of $41$ shows $$\frac{|{\cal T}_N|}{\varphi(N)}=\frac13+O(N^{-1})>0.33
 \qquad(n\geq3).
 \tag{1}$$ For the last inequality, each of the two interval counts differs from its length by less than two, so the absolute error in the count is less than four, whereas $\varphi(N)\geq40\cdot41^2$.

#### Theorem.

Writing $\operatorname{diam} B=\lambda_{\max}(B)-\lambda_{\min}(B)$ for a Hermitian matrix, one has $$\operatorname{diam}A_N>2.030,\qquad
      \operatorname{diam}A_{N,t}<2.009 \quad(t\in{\cal T}_N).
 \tag{2}$$ In particular the generator diameter gap is strictly greater than $0.021$, uniformly on this positive-fraction twist family throughout the tower from $n=3$.

For every $t\in{\cal T}_N$, every nonzero real algebraic $s$, and every nonzero integer $m$, $$\big|\operatorname{Tr}U_N(s)^m\big|^2
             \ne
             \big|\operatorname{Tr}U_{N,t}(s)^m\big|^2 .
 \tag{3}$$ More generally, any nonzero finitely supported nonnegative algebraic clock weights on positive integers yield distinct weighted squared-trace sums for these two operators at the same $s$. In particular this holds for the full canonical window, including its normalization, at $s=N10^{-80}$.

#### Proof.

Use the exact raw Jacobi entries. Put $c(x)=\cos(14\pi x)$ and $$d(x)=c(x)-\tfrac1{10}
               +(1-c(x))(1+\cos2\pi x)
                       \left(\tfrac1{10}+\tfrac{\sin2\pi x}{100}\right).$$ Then the diagonal of $A_N$ is $d(x/N)$, and its upper cyclic nearest-neighbor bond is $$(A_N)_{x,x+1}=\frac{-3-4i}{1000}\,r((x+h)/N),
 \qquad h=(N+1)/2.$$ The lower bond is its adjoint. Under $\sigma_t$ the diagonals become $d(tx/N)$ and the upper bonds use $r(t(x+h)/N)$, with the same complex coefficient. Since $0\leq r\leq4$, every bond has modulus at most $0.02$, and the hopping matrix has operator norm at most $0.04$ by its row and column sums. The diagonal has the pointwise bounds $$c(x)-0.1\ \leq\ d(x)\ \leq\ 0.78c(x)+0.12,\qquad
 -1.1\leq d(x)\leq0.9 .
 \tag{4}$$

First fix $t\in{\cal T}_N$. The consecutive site phases of $c(tx/N)$ differ modulo $2\pi$ by $14\pi t/N$, a phase in the open interval $(2\pi/3,4\pi/3)$. Thus no two adjacent cyclic sites both have $c(tx/N)>1/2$: such two phases would both lie in the same open arc of length $2\pi/3$ about zero. Similarly no two adjacent sites both have $c(tx/N)<-1/2$.

Let $P_+$ be the orthogonal position projector onto the first set of sites and $Q_+=I-P_+$. The $P_+$-block of $A_{N,t}$ is diagonal and at most $0.9 I$. Its complementary block is at most $0.55 I$, since the diagonal there is at most $0.51$ by (4), and the hopping norm is at most $0.04$. The off-block operator norm is at most $0.04$. For any unit vector decomposed into its two block components, with component norms $a,b$, the quadratic form is therefore bounded above by $$0.9 a^2+2(0.04)ab+0.55b^2.$$ The symmetric two-by-two comparison matrix has largest eigenvalue less than $0.905$: subtracting it from $0.905 I$ gives positive diagonal entries and determinant $$0.005\cdot0.355-0.04^2>0.$$ This proves $\lambda_{\max}(A_{N,t})<0.905$.

For the projector $P_-$ onto the sites with $c(tx/N)<-1/2$, the corresponding diagonal block is at least $-1.1 I$, and the complementary block is at least $-0.64 I$ by (4) and the hopping bound. The off-block norm is again at most $0.04$. The lower form comparison matrix with off-diagonal entries $-0.04$ and diagonals $-1.1,-0.64$ is strictly above $-1.104 I$, since $$0.004\cdot0.464-0.04^2>0 .$$ Thus $\lambda_{\min}(A_{N,t})>-1.104$, proving the twisted upper bound in (2). All decimal inequalities here and below are rational finite inequalities.

For the literal generator we exhibit a deterministic position packet. The derivative estimates $$\|r'\|_\infty<102,\quad
          \|d'\|_\infty<56,\quad
          \|d''\|_\infty<2500
 \tag{5}$$ follow by differentiating the displayed trigonometric expressions and using $2\pi<7,\ 14\pi<44$. In detail, $\|r''\|_\infty<2\cdot44^2+2\cdot44\cdot7+2\cdot7^2=4586$; the product rule then gives $\|d''\|_\infty<44^2+0.11\cdot4586+2(0.07)\cdot102+4(0.01)\cdot7^2<2500$. Take $L=\lfloor\sqrt N\rfloor$ consecutive positions centered as closely as possible at $x/N=3/7$, and on them a unit vector of constant modulus $L^{-1/2}$ with consecutive phase ratio $(-3+4i)/5$. It vanishes elsewhere. This phase ratio makes every internal hopping contribution positive. Since $N\geq41^3=68921$, one has $L\geq262$, and all packet positions satisfy $$\left|\frac{x}{N}-\frac37\right|
               \leq\frac1{2\sqrt N}+\frac1N<0.002 .$$ At $3/7$, $d(3/7)=0.9$ and $d'(3/7)=0$, so Taylor's inequality and (5) give $$d(x/N)>0.895 .$$ The modular midpoint on each internal bond is within $0.00201$ of $3/7+1/2$ on the circle. At that reference midpoint, $$r(3/7+1/2)=2(1+\cos(\pi/7))>3.798,$$ using $\cos(\pi/7)\geq1-\tfrac12(\pi/7)^2>0.899$. Its nearby bond values therefore exceed $3.798-0.206=3.592$ by (5). The Rayleigh quotient of the chosen packet proves $$\lambda_{\max}(A_N)
   >0.895+\frac{3.592}{100}\frac{261}{262}
   >0.93078 .$$ For the lower extreme choose the single position site nearest to $1/2$. Since $d(1/2)=-1.1$, its diagonal value is less than $-1.1+56/(2N)<-1.09959$ by (5). Hence $$\lambda_{\min}(A_N)<-1.09959 .$$ The literal diameter is thus greater than $2.030$, completing (2).

To pass from the quantitative generator statement to the exact scalar clock distinction, fix a positive integer $m$. The previously established algebraic spectral simplicity and nonvanishing-minor theorem supplies a simple real eigenvalue list of $A_N$, and nonzero diagonal entries of $M_N$ in its algebraic eigenbasis. The same holds for the Galois-twisted pair by applying the automorphism to the inverse-basis identities, as established above. Expanding the physical complex trace in the generator eigenbasis gives an algebraic exponential polynomial $$p_m(s)=\operatorname{Tr}[(e^{isA_N}M_N)^m].$$ Its largest real frequency is $m\lambda_{\max}(A_N)$, uniquely attained by using the top eigenlabel at every date. Its smallest is $m\lambda_{\min}(A_N)$, uniquely attained by using the bottom eigenlabel at every date. Both coefficients are nonzero powers of the corresponding diagonal entries of the represented $M_N$.

For real $s$, the squared trace intensity $p_m(s)\overline{p_m(s)}$ is also an algebraic exponential polynomial. Its largest real frequency is exactly $m\operatorname{diam}A_N$, and its coefficient is the nonzero product of the top coefficient of $p_m$ with the conjugated bottom coefficient of $p_m$. It is uniquely attained before collecting different frequencies. The twisted squared trace has maximal real frequency $m\operatorname{diam}A_{N,t}$, strictly smaller by (2). Consequently the difference of these two exponential polynomials has a nonzero highest-frequency term. The Lindemann--Weierstrass theorem implies that their values cannot coincide at a nonzero real algebraic $s$: after equal frequencies have been collected, their exponents $is\nu$ are distinct algebraic numbers and their coefficients algebraic. This proves (3). Negative clocks have the same intensities as their positives by unitarity.

For a nonzero finite set of nonnegative algebraic weights on positive clocks, let $m_*$ be the largest clock with positive weight. Since both diameters are positive (both generators have simple spectra), the largest frequency of each weighted sum comes uniquely from the term at $m_*$. The literal highest frequency still strictly exceeds the twisted one, with nonzero coefficient. Apply the same Lindemann--Weierstrass argument. The sampled canonical tent weights are rational, have compact support on positive clocks, and include positive values for these dimensions. This gives the claimed exact distinction of the entire canonical weighted squared trace.

#### Scope.

The diameter gap is a genuine uniform Archimedean estimate on the generators; the resulting frequency gap grows at least as $0.021m$. Its conversion to distinct physical intensities uses an exact transcendence theorem, not a quantitative bound on an exponential polynomial at the literal argument. We make no claim of a uniform positive intensity difference, nor of a limiting difference in the two canonical statistics. The original fixed-map, unmarked limit is not evaluated.

#### Finite algebraic nonrecovery corollary.

Fix a finite nonzero system of nonnegative algebraic literal clock weights $w_m$ on positive integers, with $m_*$ the largest supported date. At any nonzero real algebraic $s$ there is no equality $$\sum_m w_m\,|\operatorname{Tr}U_N(s)^m|^2
       =a_0+\sum_{\ell=1}^{J}a_\ell
                    |\operatorname{Tr}U_{N,t_\ell}(s)^{r_\ell}|^2,
 \tag{6}$$ where $J<\infty$, all $a_\ell$ and $a_0$ are algebraic (arbitrary signs or complex values are allowed), $t_\ell\in{\cal T}_N$, and $1\leq |r_\ell|\leq m_*$. Indeed every term on the right, with a negative clock replaced by its positive counterpart, has maximal real frequency at most $2.009m_*$. The literal left side has a uniquely maximal frequency greater than $2.030m_*$, with nonzero coefficient by the preceding argument. Thus its highest frequency survives in the difference of the two algebraic exponential polynomials, and Lindemann--Weierstrass excludes (6). In particular no such finite algebraically weighted arithmetic average exactly recovers the original canonical weighted squared trace. The coefficients in (6) may depend on $N$ and on the chosen finite system; the assertion is exact at each admitted dimension, not a quantitative approximation bound.
