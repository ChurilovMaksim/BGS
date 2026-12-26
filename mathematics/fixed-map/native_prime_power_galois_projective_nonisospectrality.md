# Exact cyclotomic generator and Floquet-power nonisospectrality

**Registry:** BGS-TRACE-1516.

## Cyclotomic twists of the literal generator and Floquet powers

Let $N=41^n$, $n\geq1$, and retain the original raw Weyl quantization $A_N$ and metaplectic matrix $M_N$. Set $\zeta=e^{2\pi i/N}$, $h=2^{-1}\pmod N$, and $q=\zeta^h$. For $t\in(\mathbb Z/N\mathbb Z)^\times$, let $\sigma_t$ be the cyclotomic automorphism $\zeta\mapsto\zeta^t$ fixing $i$, extended to the finite algebraic field containing the entries of $A_N,M_N$. Define $$A_{N,t}=\sigma_t(A_N),\quad M_{N,t}=\sigma_t(M_N),\qquad
 U_{N,t}(s)=e^{isA_{N,t}}M_{N,t}.$$ This construction twists the algebraic data, not the transcendental entries of $U_N(s)$ by a presumed automorphism. We use $\operatorname{tr}_N=N^{-1}\operatorname{Tr}$ and $\|B\|_{2,N}^2=N^{-1}\operatorname{Tr}(B^*B)$.

#### Theorem.

For every $t\not\equiv\pm1\pmod N$, the Hermitian matrices $A_{N,t}$ and $A_N$ are not isospectral. For every nonzero real algebraic $s$ and every nonzero integer $m$, the unitary matrices $U_{N,t}(s)^m$ and $U_N(s)^m$ are not projectively isospectral, that is, their eigenvalue multisets do not agree after multiplication by any unit scalar. In particular this holds at the literal $s=N10^{-80}$, including all Heisenberg clocks. Moreover, for $n\geq2$, more than $4.9\%$ of the cyclotomic units satisfy $$\inf_{V\in {\rm U}(N)}
       \|V A_{N,t} V^*-A_N\|_{2,N}\ \geq\ \frac{10^{-4}}{12}.$$ This quantitative assertion concerns the generators only.

#### Proof.

Write $A_N=\sum_{v}c_vT_N(v)$, with $v=(a,b)$. Let $r_b$ denote the Fourier coefficients of $r(x)=(1-\cos 14\pi x)(1+\cos 2\pi x)$. Explicitly $$r_0=1,\quad r_{\pm1}=1/2,\quad r_{\pm7}=-1/2,\quad
 r_{\pm6}=r_{\pm8}=-1/4,$$ with other coefficients zero. The nonzero raw Weyl coefficients of the centered generator are $$\begin{split}
 c_{0,b}
   &=\tfrac12\mathbf1_{\{|b|=7\}}+\tfrac1{10}r_b
          -\tfrac1{10}\mathbf1_{\{b=0\}}
          +\frac{r_{b-1}-r_{b+1}}{200i},\\
 c_{a,b}&=\frac{r_b e^{-ia\alpha}}{200}\qquad(a=\pm1),
 \qquad e^{i\alpha}=\frac{-3+4i}{5}.
 \end{split}$$ Their support $S$ has $32$ elements, lies in $\{|a|\leq1,\ |b|\leq9\}$, contains the two basis labels, and has minimum nonzero coefficient modulus $1/800$. The sum of coefficient moduli is less than $2$. The automorphism $\sigma_t$ preserves the coefficients and changes $T_N(a,b)$ to $T_N(a,tb)$. Thus $A_{N,t}$ is Hermitian and both generator operator norms are less than $2$.

Since $N\geq41$, the sum of three labels in $S$ is zero modulo $N$ only if it is zero as an integer pair. The exact Weyl trace and cocycle give $$\operatorname{tr}_N A_N^3
   =\sum_{\substack{u,v,w\in S\\u+v+w=0}}
          c_uc_vc_w q^{\det(u,v)}
   =P(q).$$ Here the rational Laurent polynomial is $$P(X)=\frac{-10920+9(X+X^{-1})+3(X^6+X^{-6})
                    -81(X^7+X^{-7})+3(X^8+X^{-8})}{800000}.
 \tag{1}$$ For completeness, every nonzero cocycle exponent comes from shift coordinates $(1,-1,0)$, in some order. For $k\neq0$, its coefficient is $$[X^k]P=\frac6{40000}\operatorname{Re}(c_{0,k})
                           \sum_b r_b r_{k-b}.$$ Indeed the two opposite shift coefficients have cancelling $\alpha$-phases, and the six orders of the three labels split into the two cocycle signs, three each. The two diagonal-leg signs combine conjugate coefficients to give the displayed real part. The zero exponent is obtained from the same triple sum including the purely diagonal triples. Direct substitution yields (1); all coefficients can also be checked by the finite integer triple sum after multiplying each $c_v$ by $4000$.

It follows that $\operatorname{tr}_N A_{N,t}^3=P(q^t)$. Suppose these cubic traces are equal. Reduce $P(X^t)-P(X)$ modulo $X^N-1$ to a rational polynomial $f$ of degree less than $N$. Its support contains at most $18$ monomials. The primitive root $q$ has minimal polynomial $$\Phi_{41^n}(X)=\sum_{j=0}^{40}X^{jL},\qquad L=41^{n-1}.$$ If a nonzero polynomial of degree less than $N$ is divisible by $\Phi_{41^n}$, its quotient has degree less than $L$. The monomials of that quotient produce disjoint $41$-term copies under multiplication by $\Phi_{41^n}$, so the resulting polynomial has at least $41$ nonzero terms. Since $f(q)=0$, the support bound therefore forces $f=0$. The coefficient $-81/800000$ in $P$ occurs only at exponents $7,-7$. Multiplication by the unit $t$ must preserve these two residue labels, whence $7t\equiv\pm7\pmod N$, and $t\equiv\pm1\pmod N$. This contradicts the hypothesis. Thus the cubic traces distinguish the generator spectra.

We next show that this exact distinction survives in the full Floquet power spectra at algebraic time. The algebraic spectral simplicity and nonvanishing-minor theorem for the literal model states that $A_N$ has simple spectrum and that every square minor of $M_N$ in an $A_N$-eigenbasis is nonzero (for odd $N$ with $7\nmid N$). Choose an invertible algebraic eigenvector matrix $E$ of $A_N$. Extend $\sigma_t$ to its finite splitting field. Since $$\sigma_t(E^{-1}M_NE)
       =\sigma_t(E)^{-1}M_{N,t}\sigma_t(E),$$ all these minors remain nonzero in the conjugated eigenbasis. This argument uses inverse coordinates, not commutation of an arbitrary field embedding with complex conjugation on the splitting field. The latter is unnecessary. The matrix $A_{N,t}$ is Hermitian with simple real eigenvalues, so normalizing its distinct eigenvectors, or reordering them, preserves the nonvanishing-minor property. The metaplectic matrix $M_{N,t}$ is unitary since conjugation changes its root phases by the unit $t$ and its algebraic normalization by at most a sign.

Order the generator eigenvalues separately as $$\lambda_1>\cdots>\lambda_N,\qquad
 \mu_1>\cdots>\mu_N.$$ Their multisets differ, so for some $1\leq j<N$, $\Lambda_j=\sum_{a=1}^j\lambda_a\neq\sum_{a=1}^j\mu_a=\mathcal M_j$. Both traces are zero, ensuring that the differing index need not be $N$.

For every positive integer $m$, the exterior trace $$F_{j,m}(s)=\operatorname{Tr}\big[(\wedge^j U_N(s))^m\big]$$ is an algebraic exponential polynomial in $s$. In the generator eigenbasis its frequencies are sums of the $j$-subset eigenvalue sums at the $m$ successive dates. The largest real frequency is $m\Lambda_j$, uniquely obtained by using the top $j$-subset at every date. Its coefficient is the $m$-th power of the corresponding principal $j$-minor of the represented $M_N$, and hence is nonzero. Likewise the twisted trace has uniquely attained largest frequency $m\mathcal M_j$ with nonzero coefficient. Since these largest frequencies differ, no nonzero algebraic scalar multiple can make the two exponential polynomials equal at a nonzero real algebraic $s$, by the Lindemann--Weierstrass theorem applied to their collected, distinct algebraic exponents.

If the spectra of $U_N(s)^m$ and $U_{N,t}(s)^m$ differed only by a unit scalar $c$, their determinants would imply $c^N$ algebraic: the generators are centered, so $\det U_N(s)=\det M_N$ and $\det U_{N,t}(s)=\det M_{N,t}$. In particular $c$ is algebraic. Their exterior traces would then be equal up to $c^j$, a contradiction. Negative powers follow by inversion. At $m=1$, even the scalar traces differ up to any nonzero algebraic rephase, since the unmatched individual generator frequency already has a nonzero diagonal entry of the represented metaplectic matrix as coefficient. The exact kick spectra also differ: equality of two individual phases with distinct real algebraic generator eigenvalues at nonzero algebraic $s$ would contradict the transcendence of $\pi$.

Finally, suppose $n\geq2$ and average over the units $t$. Every nonzero harmonic with $|k|\leq16$ has unit average $\mathbb E_t q^{kt}=0$, by subtracting the geometric sum over multiples of $41$ from the sum over all residues. Indeed such $k$ is not divisible by $L=41^{n-1}$. Thus the mean of $P(q^t)$ is its constant coefficient and its variance is $$\frac{2(9^2+3^2+81^2+3^2)}{800000^2}
       =\frac{13320}{800000^2}.$$ The mean square of $P(q^t)-P(q)$ is at least this variance, and its maximum modulus is at most $384/800000$. It follows that the fraction of units with $|P(q^t)-P(q)|\geq 80/800000=10^{-4}$ is at least $$\frac{13320-80^2}{384^2-80^2}
        =\frac{6920}{141056}>0.049.$$ For every unitary $V$, putting $B=VA_{N,t}V^*$, the cube difference telescopes and normalized Hilbert--Schmidt Cauchy--Schwarz gives $$\big|\operatorname{tr}_N(A_N^3-B^3)\big|
          \leq12\|A_N-B\|_{2,N},$$ using both operator norm bounds $2$. This proves the claimed quantitative generator separation.

#### Restricted Weyl-gauge separation.

For $N\geq1681$ there is also a uniform estimate for every $t\not\equiv\pm1$ in the restricted class of Clifford gauges. If such a unitary gauge $V$ acts on labels by $C\in{\rm SL}_2(\mathbb Z/N\mathbb Z)$, up to label-dependent scalar phases, exact agreement of the two Fourier supports would imply that $C\,{\rm diag}(1,t)$ permutes $S$. Its two columns lift to bounded integer vectors in $S$, since the basis labels are in $S$. All products of this lifted matrix with vectors of $S$ have coordinate moduli at most $90$; subtraction of their designated images has moduli at most $99$, so the modular permutation is an exact integer permutation of $S$. The inverse matrix is integral as well, because the two basis labels have integer preimages. The determinant is therefore $\pm1$, contradicting $t\not\equiv\pm1$. There is at least one missing support label in each direction, and normalized Weyl Parseval gives $$\|V A_{N,t}V^*-A_N\|_{2,N}\geq\frac{\sqrt2}{800}.$$ Scalar shifts or overall unit rephasing cannot remove this support obstruction.

#### Scope.

Cyclotomic averaging genuinely changes the algebraic generator spectra and the projective spectra of the actual nonzero-clock Floquet powers. It cannot be transferred by an exact unitary similarity or common phase of those powers. The generator norm separation does not imply a corresponding metric separation of exponentiated phase spectra; exact nonidentity also supplies no lower bound for their distance at Heisenberg times. In particular neither the scalar intensity of every twisted power nor the original noiseless canonical limit is estimated by this theorem.
