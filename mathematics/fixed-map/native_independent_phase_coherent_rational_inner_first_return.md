# Exact rational-inner coherent return law for the independent-phase comparison

**Registry:** BGS-TRACE-1355.

## Exact coherent first-return coefficients for the independent-phase comparison {#sec:native-independent-phase-inner-return}

The following identity concerns an independent-phase comparison of the actual kick-eigenbasis scattering matrix. It is not an identity with the literal common-coupling family.

::: theorem
[]{#thm:independent-phase-coherent-return-inner label="thm:independent-phase-coherent-return-inner"} Let $M$ be an $N$-dimensional unitary such that $P_{ij}=|M_{ij}|^2$ is irreducible, and let $D(z)=\operatorname{diag}(z_1,\ldots,z_N)$. Put $${\cal P}(z)=\det(I-D(z)M),\qquad
 -\log{\cal P}(z)=\sum_{|n|>0}L_n z^n
               =\sum_{m\ge1}\frac{\operatorname{Tr}(D(z)M)^m}{m}.$$ Here $n$ runs over nonnegative integer occupation vectors. At the site $i$, write ${\cal P}(z)={\cal P}_{i,0}(z_{\hat i})(1-z_i c_i(z_{\hat i}))$. For the rational-inner first-return Schur function $c_i$, set $$c_i(d)^k=\sum_{u\ge0}\gamma_{i,k}(u)d^u,\qquad
 H_{i,k}(\ell)=\sum_{|u|=\ell}|\gamma_{i,k}(u)|^2,\quad k\ge1.$$ Then $\sum_\ell H_{i,k}(\ell)=1$ and $\sum_\ell \ell H_{i,k}(\ell)=k(N-1)$. With independent uniform phases $z$, $$\mathbb E|\operatorname{Tr}(D(z)M)^m|^2
       =m\sum_{i=1}^N\sum_{k=1}^m \frac{H_{i,k}(m-k)}{k}.$$ The exact mean return degree is therefore $kN$ including the $k$ marked-site visits. The identity applies to the actual kick-eigenbasis matrix by its proved irreducible stochastic transition, but the averaging in the statement is over independent phases.
:::

::: proof
*Proof.* Multiaffinity and the Schur determinant formula give $$c_i(d)=M_{ii}+M_{i,\hat i}(I-D_{\hat i}M_{\hat i,\hat i})^{-1}
                                   D_{\hat i}M_{\hat i,i}.$$ Inside the polydisk the inverse exists by contractivity. Put $u=M_{\hat i,i}+M_{\hat i,\hat i}x$, $x=D_{\hat i}u$. Unitarity gives $1+\|x\|^2=|c_i|^2+\|u\|^2$. Thus $|c_i|\le1$ in the polydisk. On the distinguished boundary where the inverse exists, $\|x\|=\|u\|$, so $|c_i|=1$. The inverse fails only on a null torus set, since its determinant is a nonzero polynomial with constant coefficient one. Hence $c_i$ is rational inner and Hardy Parseval gives $\sum_\ell H_{i,k}(\ell)=1$.

In fact ${\cal P}$ is irreducible. Otherwise multiaffinity forces nonconstant factors in disjoint nonempty variable sets $S,S^c$ (all variables occur by the unit full determinant coefficient). Normalize their constants to one. The coefficients of the full $S$- and $S^c$-monomials in ${\cal P}$ are its signed principal minors. Their product must equal the full coefficient of modulus one. Each principal compression is contractive; its determinant can have modulus one only when the compression is unitary. Thus the off-block entries of the full unitary vanish, contradicting irreducibility of $P$.

Writing ${\cal P}={\cal P}_{i,0}-z_i{\cal P}_{i,1}$, the two affine coefficients are therefore coprime. Generically for $d$ on the $(N-1)$-torus, the polynomials ${\cal P}_{i,0}(wd),{\cal P}_{i,1}(wd)$ in $w$ remain coprime. Indeed substitution $d_j\mapsto w d_j$ is an automorphism of the Laurent ring with $w$ invertible; coprimality persists on localizing at nonzero polynomials in $d$, and $w=0$ is excluded as a common root by ${\cal P}_{i,0}(0)=1$. Thus their univariate resultant is nonzero and its torus exceptional set is null. On the complement, the scalar inner function $c_i(wd)$ has numerator degree $N-1$ by the full monomial coefficient, denominator degree at most $N-1$, and no cancellation. The corresponding unitary colligation is obtained by multiplying the internal rows of $M$ by $d$. Consequently $c_i(wd)$ is a finite Blaschke product of degree exactly $N-1$.

For these $d$, $c_i(wd)^k$ is inner of degree $k(N-1)$. Its one-variable degree-weighted squared coefficient sum equals its boundary winding: for a finite Blaschke function $F$, $(2\pi i)^{-1}\int_{|w|=1}\overline F\,dF=\sum_{\ell\ge0}\ell|\widehat F(\ell)|^2$. Average over $d$ and use character orthogonality of the degree-$\ell$ coefficient $\sum_{|u|=\ell}\gamma_{i,k}(u)d^u$. Nonnegative summation proves $\sum_\ell \ell H_{i,k}(\ell)=k(N-1)$.

Finally the logarithmic determinant identity gives, whenever $n_i=k>0$, $$L_n=\gamma_{i,k}(n_{\hat i})/k,$$ since $-\log{\cal P}_{i,0}$ does not involve $z_i$. Independent phase averaging makes different occupations orthogonal. If $C_n=mL_n$ at $|n|=m$, then using $\sum_i n_i=m$, $$\begin{split}
 m\,\mathbb E|\operatorname{Tr}(D(z)M)^m|^2
 &=m\sum_{|n|=m}|C_n|^2\\
 &=\sum_i\sum_{k=1}^m
        \sum_{\substack{|n|=m\\n_i=k}}k|C_n|^2
  =m^2\sum_i\sum_{k=1}^m\frac{H_{i,k}(m-k)}{k}.
 \end{split}$$ This proves the formula. ◻
:::

For $k=1$, the distribution $H_{i,1}$ is the squared Fourier coefficient law of coherent first-return paths avoiding $i$ at internal dates. Its mean total return time $N$ agrees with the classical stationary Kac mean, but need not identify the full distribution. The Heisenberg-scale shape of these coherent degree laws, and the further common-parameter interference of different occupation vectors, remain distinct open estimates.
