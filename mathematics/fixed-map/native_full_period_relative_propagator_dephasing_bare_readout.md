# Native full-period relative-propagator dephasing and all-clock bare spectral readout

**Registry:** BGS-TRACE-1513.

## Full bare-period dephasing of relative propagators and long-time arithmetic fidelity

Let $U=U_N=e^{iN\tau A_N}M_N$ denote the literal zero-characteristic propagator, $N=41^n$, and write $M=M_N$, $T=5N/41$. Throughout, $\operatorname{tr}_N=N^{-1}\operatorname{Tr}$, $\langle X,Y\rangle_N=\operatorname{tr}_N(X^*Y)$, and $Q=\operatorname{Ad} U$. The periodic raw Weyl operators $D_u$, $u\in(\mathbb Z/N\mathbb Z)^2$, are an orthonormal basis for this matrix Hilbert space; $D_u^*=D_{-u}$ and $\operatorname{Ad}M(D_u)=D_{Cu}$ with exact arithmetic covariance.

::: theorem
There are positive constants $c,d,C$ such that, with $H_N=\lfloor c\log N\rfloor$ and $B_r=U^rM^{-r}$, the exact spectral projections $\Pi_\zeta$ of $\operatorname{Ad}M$, $\zeta^T=1$, satisfy $$\sup_{\substack{\zeta^T=1\\1\le |r|\le H_N}}
       \|\Pi_\zeta B_r\|_{2,N}^2\le C N^{-d}.$$ There are sets $G_N\subset\{0,\ldots,T-1\}$ with $$\frac{\# G_N^c}{T}\le C H_N N^{-d/2}$$ such that, simultaneously for every $l\in G_N$, every integer $m$, and every angular arc $I$ of length at most $H_N^{-1}$, $$\left|\operatorname{tr}_N(M^{-l} U^m)\right|
       \le \frac{C}{\sqrt{\log N}},
 \qquad
 \|E_Q(I)M^l\|_{2,N}^2\le\frac{C}{\log N}.$$ Here $E_Q$ denotes the spectral resolution of $Q$. In particular, if $u_i$ is any Floquet eigenbasis with eigenangles $\theta_i$, and $P_\eta$ are the distinct bare eigenphase projectors, then $$\sup_{|I|\le H_N^{-1}}\frac1N
    \sum_{\theta_i-\theta_j\in I}\sum_\eta
             |\langle u_i,P_\eta u_j\rangle|^2
       \le \frac{C}{\log N}.$$ This estimate concerns the complete positive intensity, including all eigenphase multiplicities.
:::

::: proof
*Proof.* *Arithmetic subgroup.* The integer cat $C$ has characteristic polynomial $x^2-6x+1$; $C^5=I+41D_1$ with $D_1$ invertible modulo $41$. The established arithmetic lifting law gives $C^{5j}-I=41^{1+v_{41}(j)}D_j$, $D_j$ invertible modulo $41$. Also $\operatorname{Ad}M^T=I$ exactly on the Weyl basis. By the logarithmic-clock mixed-Weyl estimate, for fixed $\gamma,c>0$ and $0<\kappa<1/2$, $$|\langle D_u,Q^rD_v\rangle_N|\le C N^{-\gamma}
 \quad
 (1\le |r|\le H_N,\ \max(|u|,|v|)\ge N^\kappa),$$ where the label norm is the centered residue length. Ordinary and raw Weyl gauges differ only by unit scalars.

Put $p=41$, $d=\min(\gamma/4,1/8)$, $q=p^{\lfloor dn\rfloor}$, $a=N/q$, $s=T/q$, and $R=M^s$. For all sufficiently large $n$, $q\mid a$, and $$C^s=I+aB\pmod N,\qquad
 C^{st}=I+atB\pmod N,\qquad p\nmid\det B .$$ The second identity follows since $a^2=0\bmod N$. Each $R^t$ commutes exactly with all $D_{qv}$. The Weyl commutation relation and its nondegenerate pairing give that the commutant of these operators consists exactly of matrices supported in the Weyl subgroup $$\mathcal L=a(\mathbb Z/N\mathbb Z)^2,\qquad \#\mathcal L=q^2.$$ Indeed a label $u$ pairs to zero modulo $N$ with all $qv$ precisely when its two coordinates are divisible by $a$. In particular $R^t$ has support in $\mathcal L$ and its Weyl coefficient $\ell^1$ norm is at most $q$, since its normalized Hilbert--Schmidt norm equals one. The subgroup $\mathcal L$ is invariant under $C^{\pm1}$, and every nonzero centered $\mathcal L$-label has length at least $a$.

For matrices $X,Y$ supported in $\mathcal L$, the mixed estimate and Cauchy--Schwarz give $$\label{eq:bare-relative-sparse-mixing}
 \left|\langle X,Q^r Y\rangle_N
   -\overline{\operatorname{tr}_N X}\operatorname{tr}_NY\right|
 \le Cq^2N^{-\gamma}\|X\|_{2,N}\|Y\|_{2,N},
 \qquad 1\le |r|\le H_N .$$ The pair of zero Weyl labels contributes the displayed scalar product exactly. Every other pair has a nonzero label of length at least $a\ge N^\kappa$; each coefficient sum is bounded by $q$ times the corresponding normalized Hilbert--Schmidt norm.

*Full relative-propagator character projection.* By cyclicity and the support invariance, $$\operatorname{tr}_N(B_r^*X^*B_rY)
 =\operatorname{tr}_N\!\left(U^{-r}X^*U^r
               \operatorname{Ad}(M^{-r})(Y)\right).$$ Consequently [\[eq:bare-relative-sparse-mixing\]](#eq:bare-relative-sparse-mixing){reference-type="eqref" reference="eq:bare-relative-sparse-mixing"} bounds the difference of this expression from $\overline{\operatorname{tr}_N X}\operatorname{tr}_NY$ by the same right side. Taking $X=Y=R^{-t}$ proves $$\label{eq:bare-relative-subgroup-echo}
 \left|\langle B_r,\operatorname{Ad}R^t B_r\rangle_N
                 -|\operatorname{tr}_NR^t|^2\right|
          \le Cq^2N^{-\gamma}.$$ The identity $\operatorname{Tr}(\operatorname{Ad}V)=|\operatorname{Tr}V|^2$, applied to the exact Weyl permutation, gives $$|\operatorname{tr}_NR^t|^2
   = \left(\frac{\gcd(t,q)}q\right)^2 .$$ In fact $atBu=0\bmod N$ is equivalent to $tu=0\bmod q$, because $B$ is invertible modulo $q$. In each coordinate there are $\gcd(t,q)$ solutions modulo $q$ with $a$ lifts per solution. Including the zero date, $$\frac1q\sum_{t=0}^{q-1}\left(\frac{\gcd(t,q)}q\right)^2
    =\frac{1+p^{-1}(1-q^{-1})}{q}\le\frac2q .$$ For $q=p^k$ this follows by counting $p^{k-j}-p^{k-j-1}$ dates of valuation $j<k$.

The range of the full bare character projection $\Pi_\zeta$ is contained in the subgroup character space of $\operatorname{Ad} R$ with character $\chi=\zeta^s$. Its exact orthogonal projection is $q^{-1}\sum_{t=0}^{q-1}\chi^{-t}\operatorname{Ad}R^t$; hence [\[eq:bare-relative-subgroup-echo\]](#eq:bare-relative-subgroup-echo){reference-type="eqref" reference="eq:bare-relative-subgroup-echo"} yields $$w_{r,\zeta}:=\|\Pi_\zeta B_r\|_{2,N}^2
       \le 2q^{-1}+Cq^2N^{-\gamma}\le C N^{-d}.$$ Here the subgroup projection quadratic form is real nonnegative, and the bound uses the triangle inequality. The estimate holds simultaneously over the entire bare period and the full signed nonzero logarithmic clock range.

*Long-time bare readout.* Set $c_l(r)=\langle M^l,Q^r M^l\rangle_N$. Cyclicity gives $$c_l(r)=\overline{\langle B_r,\operatorname{Ad}M^l B_r\rangle_N}.$$ Indeed the unconjugated expression is $\operatorname{tr}_N(U^{-r}M^l U^r M^{-l})$, whose conjugate becomes $c_l(r)$ on cycling. The character expansion has the weights $w_{r,\zeta}\ge0$, summing to one. Finite Parseval therefore proves $$\frac1T\sum_{l=0}^{T-1}|c_l(r)|^2
      =\sum_{\zeta^T=1} w_{r,\zeta}^2\le C N^{-d}.$$ Let $G_N$ consist of all $l$ such that $|c_l(r)|\le N^{-d/4}$ for all $1\le r\le H_N$. Markov's inequality and the union bound give the claimed exceptional fraction; negative dates follow by conjugation.

For $I$ centered at $\theta$ and of radian length at most $H_N^{-1}$, the positive normalized Fejér multiplier $${\mathcal F}_{H_N,\theta}(Q)=
 \frac1{H_N^2}\left(\sum_{j=0}^{H_N-1}e^{-ij\theta}Q^j\right)^*
 \left(\sum_{j=0}^{H_N-1}e^{-ij\theta}Q^j\right)$$ is bounded below on $I$ by an absolute positive constant. For $l\in G_N$ the zero-date coefficient is $H_N^{-1}$, and the sum of absolute nonzero coefficients is at most one. Thus $$\|E_Q(I)M^l\|_{2,N}^2
 \le C\langle M^l,{\mathcal F}_{H_N,\theta}(Q) M^l\rangle_N
 \le C(H_N^{-1}+N^{-d/4}).$$ Every signed power $U^m$ is in the stationary space of $Q$, with normalized Hilbert--Schmidt norm one. Cauchy--Schwarz against the projection at phase zero gives the stated all-clock mixed trace bound. Intersecting $G_N$ with $-G_N\bmod T$, if needed, gives both choices of sign with at most twice the exceptional proportion.

Averaging the arc bound over the complete bare period and using the trivial bound one on bad dates proves $$\label{eq:bare-relative-participation}
 \sup_{|I|\le H_N^{-1}}\frac1T\sum_l
                   \|E_Q(I)M^l\|_{2,N}^2\le C/\log N .$$ After removing a common scalar from $M$, its distinct eigenvalues $\eta$ satisfy $\eta^T=1$. Expand the left side in the matrix units of the Floquet eigenbasis, each of normalized Hilbert--Schmidt norm $N^{-1/2}$. Orthogonality of the bare characters over the full period gives the exact identity $$\frac1T\sum_{l=0}^{T-1}\|E_Q(I)M^l\|_{2,N}^2
  =\frac1N\sum_{\theta_i-\theta_j\in I}
                     \sum_\eta|\langle u_i,P_\eta u_j\rangle|^2 .$$ No choice of eigenbasis at a multiplicity changes the projection identity. Applying [\[eq:bare-relative-participation\]](#eq:bare-relative-participation){reference-type="eqref" reference="eq:bare-relative-participation"} completes the proof. ◻
:::

#### Consequences for exact eigenspaces and coarse arithmetic phases.

Retaining just $i=j$ at the stationary phase, the theorem gives $$\frac1N\sum_i\sum_\eta \langle u_i,P_\eta u_i\rangle^2
       \le C/\log N .$$ Another exact Parseval identity, followed by the density-one bound and the trivial bound at exceptional dates, yields $$\sum_\eta|\operatorname{tr}_N(P_\eta U^m)|^2
 =\frac1T\sum_{l=0}^{T-1}
            |\operatorname{tr}_N(M^l U^m)|^2
 \le C/\log N$$ uniformly over all integers $m$. The analogous centered estimate follows by subtracting $\operatorname{tr}_N(U^m)I$ and applying the same stationary projection.

Let $P_{\mathcal L}^0$ denote the orthogonal projection onto traceless matrices of Weyl support $\mathcal L$. Equation [\[eq:bare-relative-sparse-mixing\]](#eq:bare-relative-sparse-mixing){reference-type="eqref" reference="eq:bare-relative-sparse-mixing"} gives $\|P_{\mathcal L}^0 Q^r P_{\mathcal L}^0\|\le Cq^2N^{-\gamma}$ at every nonzero logarithmic date. The same positive Fejér argument now gives the collective estimate $$\sup_{|I|\le H_N^{-1}}\|P_{\mathcal L}^0E_Q(I)P_{\mathcal L}^0\|
       \le C/\log N .$$ In particular every centered matrix in the abelian $*$-closed $\mathcal L$-supported Weyl algebra, including every centered function $X$ of $M^s$, obeys $$\sup_{m\in\mathbb Z}|\operatorname{tr}_N(X^*U^m)|
       \le C(\log N)^{-1/2}\|X\|_{2,N}.$$ For orthogonal spectral projectors $A$ of $U$ and $B'$ of $M^s$, set $a_0=\operatorname{tr}_N A$ and $b_0=\operatorname{tr}_N B'$. The centered $A$ is stationary and the centered $B'$ is $\mathcal L$-supported. Thus $$|\operatorname{tr}_N(AB')-a_0b_0|
  \le C(\log N)^{-1/2}
           \sqrt{a_0(1-a_0)b_0(1-b_0)} .$$ The same variance bound holds for positive contractions in these respective algebras.

#### Heisenberg-band relative fidelity.

Since $T=5N/41$, each residue class occurs a bounded number of times in the canonical band $5N/4\le m\le7N/4$. The complete exceptional fraction is therefore $O(H_NN^{-d/2})$ in that band. If $m\bmod T\in G_N$, the theorem with the actual clock $m$ gives $$|\operatorname{tr}_N(U^m M^{-m})|\le C/\sqrt{\log N}.$$ Consequently on a density-one set of literal Heisenberg clocks, $$\min_{|\zeta|=1}\|U^m-\zeta M^m\|_{2,N}^2
     =2-2|\operatorname{tr}_N(U^mM^{-m})|
     =2+O((\log N)^{-1/2}).$$ For every fixed nonnegative bounded clock weight $w$ supported in the canonical band, $$\frac1N\sum_m w(m/N)|\operatorname{tr}_N(U^m M^{-m})|^2
       \le C_w/\log N .$$ This controls the relative fidelity of the two actual propagators throughout the canonical band in weighted mean, without averaging the physical coupling. At every coarse subgroup date $l=st$, the centered algebra estimate also gives $$\begin{split}
 \big|\operatorname{tr}_N(M^{-l}U^m)
     -\overline{\operatorname{tr}_NM^l}\operatorname{tr}_NU^m\big|
 &\le C(\log N)^{-1/2}\\[-2mm]
 &\quad{}\cdot
   \sqrt{(1-|\operatorname{tr}_NM^l|^2)
                   (1-|\operatorname{tr}_NU^m|^2)} .
 \end{split}$$ At the exact bare scalar dates, however, $l=0\bmod T$, the observable is a scalar. Its central correlation has not been bounded by these arguments, and neither the individual scalar revival amplitudes nor the complete canonical form-factor limit follow. The theorem is a quantitative relative-propagator and bare-spectral spreading result, distinct from fixed small-time kick dephasing or split-position mixing.
