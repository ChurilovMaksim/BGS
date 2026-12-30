# Global anti-reciprocal secular Gram reduction and condition-number obstruction

Use the original literal physical unitary $U_N$, zero characteristic, $\tau=10^{-80}$, $N=41^n$, and the unchanged canonical weight $w$. All algebra below applies to any finite $N\ge2$ unitary, including multiplicities. It uses no random spectra, change of coupling or boundary average. The exact physical centered determinant ratio is the maintained TRACE1210/1212 ratio. The **global** simplification here deletes its artificial angular poles, cancels all numerator-seam derivatives, gives a single finite diagonal-polynomial channel for the *complete* physical CUE form-factor deficit, and establishes an obstruction to near-isometry of the associated true secular Gram. It does not assert smallness of the remaining coefficients or the BGS limit.

## 1. Exact removal of the raw angular poles

Write $D(z)=\det(I-zU)=\sum_{j=0}^N c_j z^j$, with $c_j=c_N\overline{c_{N-j}}$ and $|c_N|=1$. Write $D(uT)/D(u)=\sum_{p\ge0} u^p F_p(T)$, $F_0=1$, $F_p(1)=0$ for $p>0$. As in TRACE1210 the exact center-averaged actual germ is
$$
 Z(x,T,T')=\sum_{p\ge0}x^p F_p(T)\overline{F_p}(T'),\qquad
 R=\frac{(1-xT)(1-xT')}{(1-x)(1-xTT')}.
$$
The bar conjugates coefficients only. For each fixed $|x|<1$, $Z$ is a polynomial of bidegree at most $N$ in $T,T'$ with analytic $x$-coefficients. The exact one-source margins are $Z(x,T,1)=Z(x,1,T')=1$.

Set $A=(1-T)(1-T')$, $B=(1-xT)(1-xT')$, $C_0=(1-x)(1-xTT')$ and define the raw, divided normalized error
$$
 C_{\rm act}=\frac{Z/R-1}{A}.
$$
For $0<x<1$, the physical center ratio at $u=\sqrt x$ uses the variables $C=\sqrt x\,T$, $D'=\sqrt x\,T'$. Reflecting both determinant numerators by the exact self-inversive relation gives
$$
 Z(x,T,T')=x^N(TT')^N Z(x,1/(xT'),1/(xT)).                    \tag{1}
$$
It first holds for $T,T'\ne0$, hence polynomially everywhere; analytic continuation in $x$ gives the identity wherever the displayed substitution is defined. In particular at $T=1/x$ the reflected negative argument is 1, so the exact one-source identity gives $Z(x,1/x,T')=T'^N$, and similarly $Z(x,T,1/x)=T^N$.

The product $B C_{\rm act}=(C_0 Z-B)/A$ is polynomial of bidegree at most $N$: the numerator vanishes on $T=1,T'=1$, allowing division by $A$. At $T=1/x$ its value is
$$
 (B C_{\rm act})(x,1/x,T')=\frac{(1-x)(1-T')T'^N}{(1-1/x)(1-T')}
                            =-xT'^N,
$$
and similarly in the other variable. Thus adding $x^{N+1}(TT')^N$ cancels both entire linear-factor residues. Dividing by $B$ leaves the exact identity
$$
\boxed{\quad C_{\rm act}(x,T,T')=
 P_N(x,T,T')-\frac{x^{N+1}(TT')^N}{(1-xT)(1-xT')},\qquad
 \deg_T P_N,\deg_{T'}P_N\le N-1.\quad}                          \tag{2}
$$
Here $P_N$ has analytic coefficients for $|x|<1$ including zero: the left germ and added universal tail are analytic there, and for every $0<|x|<1$ the degree bound just proved kills all higher Taylor coefficients in $T,T'$. In particular (2) is also a formal series identity. Every positive $x$-degree $p$ of $P_N$ has $r,s\le p-1$ in $T^rT'^s$, by the original support of $Z,R$, division by $A$, and support of the universal tail. The raw pole at $xT=1$ (and the companion line) is genuine; (2) removes it **exactly**, not by assuming an enlarged-radius analyticity of the raw normalized error. Its universal tail has $r,s\ge N$, invisible to the boundary calculation below.

## 2. Anti-reciprocal finite polynomial and complete one-channel deficit

Set $h=N-1$. Under $S:(T,T')\mapsto(1/(xT'),1/(xT))$ we have $A^S=B/(x^2TT')$, $B^S=A/(TT')$, $C_0^S=-C_0/(xTT')$. Insert (1) into the exact polynomial formula $P_N=(C_0Z-B+x^{N+1}(TT')^N A)/(AB)$ from (2). Its numerator acquires the common factor $-x^{-N-1}(TT')^{-N-1}$, and its denominator acquires $x^{-2}(TT')^{-2}$. Consequently
$$
             P_N(x,T,T')=-x^h(TT')^h
                                P_N(x,1/(xT'),1/(xT)).           \tag{3}
$$
For $C_L(x)=[t^L]P_N(x,t,t)$ this gives $C_h=0$ and
$C_{2h-L}(x)=-x^{h-L}C_L(x)$. Write $C_L(x)=\sum_p c_{p,L}x^p$; these lowercase coefficients are distinct from the original secular coefficients $c_j$. The complete deficit identity is
$$
\begin{split}
 \sum_{m\ge1} x^m\bigl(|\operatorname{Tr}U^m|^2-\min(m,N)\bigr)
   &=P_N(x,1,1)\\
   &=\sum_{L=0}^{N-2}(1-x^{N-1-L})C_L(x).
\end{split}\tag{4}
$$
Indeed the mixed derivative of $Z$ at $T=T'=1$ is $\sum_m x^m|\operatorname{Tr}U^m|^2$, from $F_p'(1)=-\operatorname{Tr}U^p$. The mixed derivative of $R$ is $x/(1-x)^2=\sum_m m x^m$. Since both germs equal one on either margin, $C_{\rm act}(x,1,1)$ is their mixed derivative difference. The pole subtraction in (2) contributes $x^{N+1}/(1-x)^2=\sum_{m>N}(m-N)x^m$, giving the first equality in (4). The second is exactly (3), pairing complementary coefficients on the finite diagonal. This does not depend on primitive-marker selection or on a matched-sector approximation.

In particular the complete literal canonical deviation from the CUE reference is the single-channel coefficient sum
$$
 V_N-N^{-1}\sum_m w(m/N)
 =N^{-2}\sum_{p\ge1}\sum_{L=0}^{N-2}
       [w(p/N)-w((p+N-1-L)/N)]c_{p,L}.                         \tag{5}
$$
The canonical support is above 1. Only $N/4<p<7N/4$ can contribute. By TRACE1210 the selected physical matched value differs from this reference by $O(N^{-1})$, so (5) controls the actual triangular unmatched remainder up to that error. No mixed derivative, numerator seam, or independent $T,T'$ coefficient array needs to be bounded in (5).

For perspective, the exact general unmatched boundary formula extends the TRACE1212 wedge identity. If $E=(Z-Z_{\rm match})/R$, then by its one-source margins $E=(1-T)(1-T')C$. In this paragraph set $c_{p,L}=[x^p t^L]C(x,t,t)$ and $b_{p,L}=[x^p t^L](T\partial_T T'\partial_{T'} C)(x,t,t)$ for this *unmatched* $C$. Put $w_p=w(p/N)$, $W_p^+=\sum_{m>p}w_m$. Double forward differences of the TRACE1210 monomial response give its exact weighted unmatched value multiplied by $N^2$ as
$$
\sum_{p\ge1}\left\{\sum_{L\le N-2}(w_p-w_{p+N-L-1})c_{p,L}
                         +W_p^+ S_p+w_p T_p\right\},
$$
where
$$
\begin{split}
 S_p={}&b_{p,N}-2b_{p,N-1}+b_{p,N-2}
             +(N-1)c_{p,N-2}-(N-2)c_{p,N-1},\\
 T_p={}&b_{p,N}-b_{p,N-1}-(N-1)c_{p,N-1}.
\end{split}
$$
Indeed for $p<m$, the min kernel $h(L)=\min(m-p,(N-L)_+)$ has second forward difference ${\bf1}_{L=N-1}-{\bf1}_{L=N-(m-p)-1}$. The separate seam $rs{\bf1}_{L=N}$ contributes $rs$ at $L=N$, $-2rs-L$ at $L=N-1$, and $(r+1)(s+1)$ at $L=N-2$. For $p=m$, the kernel $rs{\bf1}_{L\le N}$ has mixed forward difference 1 on $L\le N-2$, $-rs-L$ at $L=N-1$, and $rs$ at $L=N$. This gives the formula including all seams. In the actual normalized-reference case replace $C$ by $C_{\rm act}$, whose universal tail is invisible here. The exact symmetry (3) makes $c_{p,N-1}=b_{p,N-1}=0$ and
$$
 b_N(x)=-x[b_{N-2}(x)+(N-1)C_{N-2}(x)].
$$
Thus $S(x)=(1-x)D_*(x)$, $T(x)=-xD_*(x)$, $D_*=b_{N-2}+(N-1)C_{N-2}$, and the entire weighted seam term telescopes to zero (as does the individual-clock seam). This is an explicit alternate derivation of the no-seam identity in (5), not an assumption of unmatched coefficient smallness.

## 3. Exact finite Gram, further factorization and directional criterion

Let $G=(Z-1)/A$. Its coefficient matrix for fixed real $0<x<1$ is positive semidefinite because
$$
 G(x,T,T')=\sum_{p\ge1}x^p G_p(T)\overline{G_p}(T'),\qquad
 G_p(T)=F_p(T)/(1-T).
$$
In fact $G$ has bidegree at most $h$. Its coefficients are the Gram of physical secular prefix tails: with $D_{\le r}(z)=\sum_{j=0}^r c_j z^j$, $z=\sqrt x e^{i\theta}$,
$$
 G_{rs}(x)=\int\left(\frac{D_{\le r}(z)}{D(z)}-1\right)
              \overline{\left(\frac{D_{\le s}(z)}{D(z)}-1\right)}
                                     \frac{d\theta}{2\pi},
 \qquad 0\le r,s\le h .
$$
This follows simply by Parseval in $z$; the coefficients of the analytic tail at positive degree $p$ are the cumulative coefficients of $F_p$. Equivalently they are the signed Schur hook characters $(-1)^r s_{(p-r,1^r)}(U)$ when $r\le\min(p,N)-1$, zero otherwise, by the already maintained TRACE1231 hook identity. In particular for the lower diagonal channel $L\le N-2$ no universal tail is present and
$$
 C_L(x)=[t^L]\left(G(x,t,t)-\frac{x Z(x,t,t)}{(1-x t)^2}\right).    \tag{6}
$$
This uses $R^{-1}=1-xA/B$ and retains the actual signed Gram difference rather than replacing mixed hooks by unsigned dimensions.

By (3), $P_N$ vanishes identically on $xTT'=1$, so $P_N=(1-xTT')\mathcal L_N$ with $\mathcal L_N$ polynomial of bidegree at most $N-2$. To see divisibility directly for $x\ne0$, substitute $T'=1/(xT)$ into (3); zero on that hypersurface implies divisibility by the irreducible linear-in-$T'$ factor. At $x=0$ the analytic-coefficient extension follows from division by a constant-one germ and the degree bound. The resulting polynomial is self-reciprocal of degree parameter $N-2$. The identity $B=xA+(1-x)C_0/(1-x)=xA+(1-x)(1-xTT')$ yields the particularly simple exact Gram formula
$$
 \mathcal L_N(x,T,T')=
 \frac{(1-x)G(x,T,T')-x\sum_{j=0}^{N-1}(xTT')^j}
              {(1-xT)(1-xT')}.                                \tag{7}
$$
The numerator, and the quotient as kernel on $T'=\overline T$, are differences of two positive semidefinite Gram kernels, not generally positive. Indeed the Hermitian coefficient matrix of $P_N$, scaled on both sides by $\operatorname{diag}(x^{-r/2})$, is equal to minus its transpose conjugated by the coordinate-reversal matrix, by (3). Its positive and negative inertia are equal (an antiunitary involution sends a real eigenvalue to its negative), so it cannot be positive semidefinite unless it vanishes. For odd $N$ it has a null direction. No sign inequality for the complete signed deficit is implied.

Define the positive Gram matrix
$$
 {\cal G}_N(x)=\frac{1-x}{x}\operatorname{diag}(x^{-r/2})G(x)
                                \operatorname{diag}(x^{-r/2}),\quad 0\le r\le h .
$$
Here $G(x)$ means its coefficient matrix $(G_{rs}(x))$, not the evaluation $G(x,T,T')$. Evaluation of the numerator in (7) at $T'=1/x$ gives the exact eigenvector
$$
 {\cal G}_N(x)v=v,\qquad v_r=x^{-r/2}.
$$
Indeed $G(x,T,1/x)=x/(1-x)\sum_{j=0}^{h}T^j$. Set $u_r=x^{r/2}$. Evaluation of (7) and (4) gives the exact scalar criterion
$$
 \sum_m x^m(|p_m|^2-\min(m,N))
       =\frac{x}{1-x}\,u^*({\cal G}_N(x)-I)u .                   \tag{8}
$$
Thus at $x=e^{-a/N}$, $a>0$, its normalized absolute deficit is at most
$b_N(a)\|{\cal G}_N(x)-I\|_{\rm op}$ where
$b_N(a)=x(1-x^N)/(N^2(1-x)^2)\to(1-e^{-a})/a^2$.
A directional estimate $N^{-1}u^*({\cal G}_N-I)u\to0$ at every $a>0$ would give full positive Abel convergence to the CUE reference. Positivity of the actual scaled form-factor measure then gives convergence against compact continuous weights: after multiplication by $e^{-a t}$, finite measures have their Laplace transforms converging, including total mass, and these transforms determine the measure. In particular this would imply the canonical scalar limit. Merely controlling the radius of a physical transfer operator does not bound this distinguished Gram direction.

A stronger directional test than the scalar, but far weaker than Gram near-isometry, is $N^{-1}\|({\cal G}_N-I)u\|^2\to0$. Its individual row coordinates have a direct physical finite formula with no two-hook sum. Let $S_r(x)=\sum_{p\ge1}x^p [T^r]G_p(T)\,\overline{p_p}$. Since $\sum_r[T^r]G_p(T)=p_p$ and the scalar series converges for $x<1$,
$$
S_r(x)=\sum_i \left(\frac{D_{\le r}(x\overline{\lambda_i})}
                            {D(x\overline{\lambda_i})}-1\right),\qquad
[({\cal G}_N-I)u]_r=x^{-r/2}\left(\frac{1-x}{x}S_r(x)-x^r\right).
$$
The first identity is the generating function of the actual secular prefix tail evaluated at each actual radially contracted eigenangle. For a simple spectrum its partial fraction expansion is $D_{\le r}(z)/D(z)=\sum_j a_{rj}/(1-\lambda_j z)$ with $a_{rj}=-\lambda_j D_{\le r}(\overline{\lambda_j})/D'(\overline{\lambda_j})$. These complex weights obey both exact margins $\sum_j a_{rj}=1$ (evaluate at zero) and $\sum_r a_{rj}=1$ (use $\sum_{r=0}^{N-1}D_{\le r}(z_j)=-z_jD'(z_j)$ at every root $z_j$). Hence $S_r(x)=\sum_j a_{rj}\sum_i x\lambda_j\overline{\lambda_i}/(1-x\lambda_j\overline{\lambda_i})$. At each fixed simple dimension, $(1-x)S_r(x)\to1$ as $x\uparrow1$ by the exact row margin. Uniform control of the non-diagonal radial contributions and of these secular-prefix weights as $x=e^{-a/N}$ is not provided by fixed-dimensional simplicity or this residue identity.

The distinguished direction can itself be projected onto $v^\perp$ in (8) since $({\cal G}_N-I)v=0$. Without any norm assumption positivity gives the exact universal Abel lower $\sum_m x^m|p_m|^2\ge N^2x^N/(1-x^N)$, by retaining the $v$-component of $u$; indeed the full Abel sum equals $x u^*{\cal G}_N u/(1-x)$, $\langle v,u\rangle=N$, and $\|v\|^2=x^{1-N}(1-x^N)/(1-x)$. A strictly positive dimensional estimate on the remaining directional component is not supplied by this lower.

## 4. The Gram near-isometry condition is impossible over two radii

The tempting sufficient condition $\kappa({\cal G}_N(e^{-a/N}))\to1$ for every $a>0$ is actually impossible for **any** sequence of unitary matrices, including this native map. Here $\kappa$ is the condition number of the positive Gram; singular matrices have $\kappa=+\infty$.

To show this, the prefix tails $(D_{\le r}/D-1)=-\sum_{j>r} c_j z^j/D$ are obtained from the $N$ functions $z^j/D(z)$, $1\le j\le N$, by a triangular coefficient matrix of determinant of absolute value $\prod_{j=1}^N|c_j|$. The Gram of the latter functions has determinant $x^{N(N+1)/2}$ times the order-$N$ Toeplitz determinant of $|D(\sqrt x e^{i\theta})|^{-2}$. By Heine's determinant integration formula and the ordinary Schur Cauchy identity, this Toeplitz determinant is exactly
$$
 \prod_{i,j=1}^N(1-x\lambda_i\overline{\lambda_j})^{-1}
                  =\exp\left(\sum_{m\ge1}\frac{x^m|p_m|^2}{m}\right),
$$
where $p_m=\operatorname{Tr}U^m$, $\lambda_i$ are its eigenvalues. For clarity, write $a_i=\sqrt x\,\lambda_i$, expand $\prod_{i,j}(1-a_i z_j)^{-1}$ into Schur polynomials over $N$ unit-circle variables, integrate the product with its conjugate using Schur orthogonality in the Heine integral, and apply Cauchy again. Absolute convergence holds since $|a_i|<1$. The two diagonal rescalings in ${\cal G}_N$ cancel the powers of $x$, giving the exact Gram determinant
$$
 \det{\cal G}_N(x)=(1-x)^N\left|\prod_{j=1}^N c_j\right|^2
                      \exp\left(\sum_{m\ge1}\frac{x^m|p_m|^2}{m}\right).
                                                                    \tag{9}
$$
If any $c_j=0$, this Gram is singular at every radius and the asserted near-isometry already fails. Otherwise put $f_N(a)=N^{-1}\log\det{\cal G}_N(e^{-a/N})$ and $\mu_N(a)=N^{-2}\sum_m e^{-am/N}|p_m|^2$. All sums converge absolutely and may be differentiated on compact positive $a$-ranges at fixed $N$. Then (9) implies
$$
 f_N'(a)=\frac{e^{-a/N}}{N(1-e^{-a/N})}-\mu_N(a).
$$
Let $K_N=\max(\kappa({\cal G}_N(e^{-1/N})),\kappa({\cal G}_N(e^{-2/N})))$. The exact eigenvalue 1 shows that, when finite, all Gram eigenvalues at both radii lie between $K_N^{-1}$ and $K_N$, hence $|f_N(1)|,|f_N(2)|\le\log K_N$. Equation (8) and the upper eigenvalue give $\mu_N(1)\le K_N b_N(1)$. Because $\mu_N(a)$ is decreasing,
$$
 \log(1+e^{-1/N})-2\log K_N
       \le\int_1^2\mu_N(a)\,da\le\mu_N(1)\le K_N b_N(1).          \tag{10}
$$
The first term follows by integration of $f_N'$. Since $b_N(1)\to1-e^{-1}$ and $\log2>1-e^{-1}$, (10) precludes $K_N\to1$; for example $\liminf K_N\ge1.01$ (use $\log 2>.69$, $1-e^{-1}<.64$, $2\log(1.01)\le.02$). More generally for any fixed $0<a<b$, putting $K_N(a,b)=\max(\kappa({\cal G}_N(e^{-a/N})),\kappa({\cal G}_N(e^{-b/N})))$, the same argument gives the exact necessary inequality
$$
\log\frac{1-e^{-b/N}}{1-e^{-a/N}}\le 2\log K_N(a,b)+(b-a)K_N(a,b)b_N(a).
$$
For each arbitrarily large fixed $M>1$, choose sufficiently large fixed $a$ and $b=a^{3/2}$. The left limiting value $\frac12\log a$ exceeds $2\log M+(b-a)M(1-e^{-a})/a^2$, so $\liminf_N K_N(a,b)\ge M$. Thus no fixed condition bound can hold simultaneously over all positive fixed Abel radii. If instead the full positive Abel CUE law were established, (9) would imply $f_N(b)-f_N(a)\to\int_a^b[1/t-(1-e^{-t})/t^2]dt$; monotonicity bounds the integrated positive transforms on the compact radius interval. This is a geometric-mean spectral determinant variation, not a result inferred from the canonical compact statistic alone.

Thus Gram near-isometry is not even a possible necessary surrogate for BGS. The directional scalar in (8) can vanish while other Gram modes retain a nontrivial spread. What is required is a genuine bound on that direction, not the full condition number.

**Exact remaining global target.** A sufficient non-tautological coefficient budget for the compact canonical limit is $(\sum_{L\le N-2}\sum_{N/4<p<7N/4}|c_{p,L}|^2)^{1/2}=o(N)$, directly from (5) and Cauchy. It would follow for instance from an $o(N)$ Hardy $L^2$ norm of the lower diagonal polynomial channel on $|x|=e^{-a/N},\,|t|=1$ for one fixed $a>0$. The exact pole removal (2) makes the angular polynomial entire rather than assuming a false contour extension, but supplies no such norm bound. The transfer radius by itself cannot give it: the actual complete adjoint restricted off its commutant is normal with radius 1 and condition number 1, its eigenvalues are the true unit-modulus phase differences, and trace cancellation depends on their arguments. Nor does ordinary transfer conditioning imply the much stronger, actually impossible two-radius Gram near-isometry (10). No signed inter-source compensation estimate yielding (5) tending to zero, canonical BGS conclusion, or Sine law is asserted.
