# Uniform one-step actual kick-basis Markov singular gap by normalized quantum commutators

**Registry:** BGS-TRACE-1363.

## A uniform singular gap in the kick eigenbasis {#sec:uniform-kick-singular-gap}

The preceding exact joint-energy geometry admits a direct quantum consequence. In particular, the stochastic transition in the generator eigenbasis has a uniform singular gap, without a construction of semiclassical eigenbases. The proof uses a bounded normalization of the quantum commutators before their comparison with classical Hamiltonian derivatives.

::: theorem
[]{#thm:uniform-kick-singular-gap label="thm:uniform-kick-singular-gap"} Let $A_N=\operatorname{Op}_N(a)$ be the literal generator and $M_N$ its bare cat propagator. In any orthonormal generator eigenbasis $(\psi_i)_{i=1}^N$, set $$P_{ij}=|\langle\psi_i,M_N\psi_j\rangle|^2,\qquad
 \Pi_{\mathbf 1}=N^{-1}\mathbf 1\mathbf 1^* .$$ There exist $\rho<1$ and $N_0$, independent of the choice of eigenbasis, such that $$\|P_N|_{\mathbf 1^\perp}\|\le \rho,\qquad
 \|P_N^h-\Pi_{\mathbf 1}\|\le \rho^h
 \quad(N\ge N_0,\ h\ge1).$$ Consequently $|\operatorname{Tr}P_N^m-1|\le N\rho^m$. In particular, uniform entrywise flattening to any prescribed inverse-power accuracy takes $O(\log N)$ steps.
:::

::: proof
*Proof.* Set $B_N=M_N A_N M_N^*$, with classical symbol $b=a\circ L^{-1}$ in the joint-energy conventions above, and write $\phi_j=M_N\psi_j$. The eigenvalues of $A_N$ on $\psi_i$ and of $B_N$ on $\phi_i$ are denoted by $E_i$. Both $a$ and $b$ are fixed trigonometric polynomials. Use ordinary Hilbert--Schmidt norms on matrices throughout this proof.

#### 1. Common invariants.

Suppose the claimed uniform gap fails. Along a sequence $N\to\infty$, with arbitrary choices of eigenbases, take centered unit vectors $f,g\in\mathbf 1^\perp$ such that $\langle f,P_Ng\rangle\to1$, choosing the phase of $f$ to make this real. Define $$X=\sum_i f_i|\psi_i\rangle\langle\psi_i|,\qquad
 Y=\sum_j g_j|\phi_j\rangle\langle\phi_j|.$$ Thus $X,Y$ have Hilbert--Schmidt norm one and trace zero, and $$[A_N,X]=[B_N,Y]=0,\qquad
 \|X-Y\|_{\rm HS}^2
 =2-2\operatorname{Re}\langle f,P_Ng\rangle=o(1).$$ In particular $X$ is invariant under $\operatorname{Ad}e^{isN A_N}$ and differs from its image under $\operatorname{Ad}e^{isN B_N}$ by at most $2\|X-Y\|_{\rm HS}$.

Extract a doubled positive Husimi semiclassical probability $\mu$ of the vectorized $X$. Fixed-symbol product calculus and fixed-time Egorov for the two Hamiltonian flows apply to the doubled space $\mathcal H_N\otimes\overline{\mathcal H_N}$, using the opposite symplectic form on the conjugate leg. In particular, $$\operatorname{supp}\mu\subset
 \{(z,w):a(z)=a(w),\ b(z)=b(w)\}.$$ For the second equation use $\|[B_N,X]\|_{\rm HS}\le
2\|B_N\|\|X-Y\|_{\rm HS}=o(1)$. The same calculus and the adjoint invariances show that $\mu$, and hence its closed support, is invariant under both diagonal Hamiltonian flows, with the same physical flow on the two coordinates. Differentiating the equality of the $b$-values along the $a$-flow gives $\{a,b\}(z)=\{a,b\}(w)$ on its support. This is also equality of the logarithmic-coordinate Jacobian $J$ of the preceding exact branch-separation theorem, since the latter is a fixed nonzero scalar multiple of the physical bracket.

#### 2. Exclusion of exceptional energies.

Let $\nu$ be the first physical marginal of $\mu$. For every continuous $G$ on the common bounded spectral square, $$\label{eq:kick-gap-energy-bilinear}
 \int G(a(z),b(z))\,d\nu(z)
  =\lim_N\sum_{i,j}\overline{f_i}g_jP_{ij}G(E_i,E_j).$$ First, for $G(E,E')=c(E)d(E')$, fixed spectral functional calculus (by uniform polynomial approximation) and product calculus give the left side as the limit of $\langle X,c(A_N)d(B_N)X\rangle_{\rm HS}$. Replace the right $X$ by $Y$ at cost $o(1)$. Expanding in the indicated bases, this pairing equals exactly the sum on the right of [\[eq:kick-gap-energy-bilinear\]](#eq:kick-gap-energy-bilinear){reference-type="eqref" reference="eq:kick-gap-energy-bilinear"}, because $\operatorname{Tr}(|\psi_i\rangle\langle\psi_i|\,|\phi_j\rangle\langle\phi_j|)=P_{ij}$. Now approximate any $G$ uniformly by finite sums of products. The approximation error in the matrix sum is bounded by the uniform error times $\sum_{ij}|f_i||g_j|P_{ij}\le1$, since $P$ is a stochastic contraction. This proves [\[eq:kick-gap-energy-bilinear\]](#eq:kick-gap-energy-bilinear){reference-type="eqref" reference="eq:kick-gap-energy-bilinear"}.

Choose a nonzero exception polynomial $F(E,E')$ containing the degeneracies of the exact generic bracket-separation theorem, including its transversality exceptions. For any $\epsilon>0$, the preceding exceptional joint-energy deletion theorem supplies fixed bands containing a neighborhood of $F=0$, such that the matrix $P^{\rm bad}$ retaining the removed entries has $\limsup_N\|P^{\rm bad}\|<\epsilon$. Take $0\le G\le1$ continuous, equal to one on $F=0$ in the bounded energy square and supported in the deleted union. By entrywise domination, the matrix sum in [\[eq:kick-gap-energy-bilinear\]](#eq:kick-gap-energy-bilinear){reference-type="eqref" reference="eq:kick-gap-energy-bilinear"} has absolute value at most $\|P^{\rm bad}\|$. Hence $\nu\{z:F(a(z),b(z))=0\}\le\epsilon$; let $\epsilon\downarrow0$. In particular $\nu$ charges no point of the nontransverse set $\{J=0\}$. On the remaining joint-energy fibres, distinct points have distinct $J$-values. Equality of $a,b,J$ on the doubled support therefore forces $z=w$ for $\mu$-almost every pair. It follows that $\mu$ is supported on the diagonal, with $$\label{eq:kick-gap-nu-transverse}
                         \nu\{J=0\}=0 .$$

#### 3. Macroscopic Weyl frequencies disappear.

Use ordinary Weyls $W_\ell$ indexed by the centered representatives $\mathcal I_N=[-(N-1)/2,(N-1)/2]^2\cap\mathbb Z^2$. Write $X=N^{-1/2}\sum_{\ell\in\mathcal I_N}x_\ell W_\ell$ and identify it isometrically with $u_N(z)=\sum_\ell x_\ell e_\ell(z)$ in $L^2(\mathbb T^2)$, with the matching physical Fourier convention. Thus $\|u_N\|_2=1$ and $\int u_N=0$. For every fixed integer $k$, the exact adjoint Weyl character gives $$\langle X,W_kXW_k^*\rangle_{\rm HS}
     =\sum_\ell |x_\ell|^2 e^{2\pi i\sigma(k,\ell)/N}.$$ By fixed-symbol semiclassical calculus, the left side has limit one, since its doubled symbol is one on the physical diagonal. For the two primitive $k$'s, the nonnegative real deficits have a positive lower bound away from the zero centered coordinate. Consequently $$\label{eq:kick-gap-low-fraction}
       \sum_{|\ell|\ge\eta N}|x_\ell|^2=o(1)
       \qquad\text{for each fixed }\eta>0 .$$ This argument uses an exact finite character, rather than a semiclassical approximation of high-frequency chords.

For fixed smooth $c$, left multiplication by $\operatorname{Op}_N(c)$ corresponds asymptotically, in $L^2$ norm under the Weyl identification, to ordinary multiplication of $u_N$ by $c$. Indeed for a fixed monomial $e_k$, the left Weyl shift has phase $e^{\pm\pi i\sigma(k,\ell)/N}$, with no representative wrap on $|\ell|\le\eta N$ for fixed $\eta<1/4$ and large $N$. The phase differs from one by $O_k(\eta)$; the complementary vector has vanishing norm by [\[eq:kick-gap-low-fraction\]](#eq:kick-gap-low-fraction){reference-type="eqref" reference="eq:kick-gap-low-fraction"}, and both shift operators are isometries. Then let $\eta\downarrow0$. Smooth $c$ follows by absolute Fourier summability and the uniform operator norm bound by the Fourier tail. In particular fixed-symbol products give $$\label{eq:kick-gap-spatial-mass}
                 \|c\,u_N\|_2^2\longrightarrow
                       \int |c|^2\,d\nu .$$

#### 4. Bounded normalization of commutators.

Put $R=(1-\Delta)^{-1/2}$, with Fourier multiplier $r(\ell)=(1+4\pi^2|\ell|^2)^{-1/2}$, and let $R_N$ denote that restriction to the centered Weyl basis. For $c=a,b$, define $$C_{c,N}=N R_N\operatorname{ad}(\operatorname{Op}_N(c)).$$ These are uniformly bounded on matrix Hilbert--Schmidt space. For each fixed Fourier label $k$ of $c$, the exact ordinary midpoint Weyl product gives a shift-permutation whose multiplier is, in modulus, $$2N r(k+\ell\bmod N)|\sin(\pi\sigma(k,\ell)/N)|
 \le C_k.$$ The centered distance of $k+\ell\bmod N$ to zero differs from that of $\ell$ by at most $|k|$, and the sine is at most $C|k||\ell|/N$. Any representative sign is immaterial for norms. There are only finitely many $k$'s. Thus $C_{a,N}X=0$, and $C_{b,N}X=C_{b,N}(X-Y)\to0$.

Under the Weyl identification these operators on $X$ differ by $o(1)$ from a fixed nonzero scalar multiple of $R H_c u_N$, where $H_c$ is the classical Hamiltonian derivative. On $|\ell|\le\eta N$ this follows from the no-wrap product and the linearization of $2iN\sin(\pm\pi\sigma(k,\ell)/N)$, whose leading coefficient is proportional to the classical Fourier Poisson coefficient. The Taylor error after $r(k+\ell)$ is bounded by $C_k N^{-2}|\ell|^3r(k+\ell)\le C'_k\eta^2$. Both finite and limiting normalized operators are uniformly bounded, so the high-fraction input contributes $o(1)$ by [\[eq:kick-gap-low-fraction\]](#eq:kick-gap-low-fraction){reference-type="eqref" reference="eq:kick-gap-low-fraction"}. Letting $\eta\downarrow0$ proves $$\label{eq:kick-gap-normalized-derivative}
                      R H_a u_N\to0,\qquad R H_b u_N\to0
                      \quad\text{in } L^2.$$

#### 5. Local compactness and common-flow accessibility.

Take a weak $L^2$ subsequential limit $u$. Equation [\[eq:kick-gap-normalized-derivative\]](#eq:kick-gap-normalized-derivative){reference-type="eqref" reference="eq:kick-gap-normalized-derivative"} implies $H_au=H_bu=0$ distributionally. For a smooth divergence-free vector field this implies invariance under its smooth flow: test against pulled-back smooth functions, differentiate their pairings, and use the distributional equation. Hence $u$ is invariant under both flows. Where $J\ne0$, the two vector fields span the tangent plane; solving for the coordinate derivatives shows that $u$ is locally constant. At any point where at least one field is nonzero, its nonconstant small flow orbit must meet $J\ne0$. Otherwise both Hamiltonian values would remain constant along an entire nonconstant arc, contrary to finiteness of every joint-energy fibre. Pulling back a neighborhood of a transverse point by that flow shows that $u$ is locally constant around the original point as well. The common critical set is finite: both Hamiltonians have finitely many critical values, and each joint-energy fibre is finite. The torus minus finitely many points is connected, so $u$ is constant almost everywhere. Its centered integral forces $u=0$.

Let $\chi$ be any smooth cutoff supported compactly where $J\ne0$. Inverting the two-vector coefficient matrix on its support gives smooth $c_j,d_j$ with $\chi\partial_j=c_jH_a+d_jH_b$ for $j=1,2$, extending by zero. Hence $$R\partial_j(\chi u_N)=
 (R c_j R^{-1})(R H_a u_N)
 +(R d_j R^{-1})(R H_b u_N)
 +R((\partial_j\chi)u_N).$$ For any smooth coefficient $c$, the operator $R c R^{-1}$ is bounded: a Fourier shift $k$ has multiplier $r(\ell+k)/r(\ell)\le C(1+|k|)$, summable against the smooth Fourier coefficients. The first two terms tend to zero by [\[eq:kick-gap-normalized-derivative\]](#eq:kick-gap-normalized-derivative){reference-type="eqref" reference="eq:kick-gap-normalized-derivative"}, and the last by compactness of $R$ and weak convergence $u_N\rightharpoonup0$. Likewise $R(\chi u_N)\to0$. The exact Fourier identity $$\|v\|_2^2=\|Rv\|_2^2+\sum_{j=1}^2\|R\partial_jv\|_2^2$$ gives $\|\chi u_N\|_2\to0$. By [\[eq:kick-gap-nu-transverse\]](#eq:kick-gap-nu-transverse){reference-type="eqref" reference="eq:kick-gap-nu-transverse"}, choose such a $\chi$ with $\int|\chi|^2d\nu>1/2$. This contradicts [\[eq:kick-gap-spatial-mass\]](#eq:kick-gap-spatial-mass){reference-type="eqref" reference="eq:kick-gap-spatial-mass"}.

The contradiction establishes the uniform singular gap, including uniformity over eigenbasis choices. Since $P_N$ is doubly stochastic, its centered subspace reduces it, yielding the power and trace claims. ◻
:::

The uniform gap concerns the actual incoherent transition matrix, which is unchanged by any real common kick parameter. It does not identify the coherent distinct-path contribution to the unmarked spectral form factor. It uses neither a Bohr--Sommerfeld quantization construction nor a stationary-phase approximation of individual transition entries.

### Consequences for exact conditional dephasing and long path segments

Let $D$ denote kick-basis diagonal projection, $E=I-D$, and $Q_t=\operatorname{Ad}U_N(t)$ on the traceless matrix space. For $|z|\le1$, put $T_z=(D+zE)Q_t$. The projection is orthogonal and the adjoint step is unitary, so $$\|T_z^2X\|^2=\|X\|^2-(1-|z|^2)
   \left(\|EQ_tX\|^2+\|EQ_t T_zX\|^2\right).$$ The centered compression $D Q_t D$ is the same $P$ with uniform singular norm at most $\rho<1$. Put $a_0=\|EQ_tX\|$, $b_0=\|DQ_tX\|$ and $c_0=\sqrt{1-\rho^2}$. Then $a_0^2+b_0^2=\|X\|^2$, and since $DQ_tX$ is centered diagonal, $$\|EQ_tT_zX\|\ge (c_0 b_0-a_0)_+ .$$ In fact $\|EQ_t DQ_tX\|\ge c_0b_0$ by unitarity, and the remaining summand has norm at most $|z|a_0\le a_0$. If $a_0\ge c_0\|X\|/4$, the first squared loss is at least $c_0^2\|X\|^2/16$; otherwise $b_0\ge\sqrt{1-c_0^2/16}\|X\|$, and the second loss is also at least this amount. Hence with $c=c_0^2/16>0$, $$\|T_z^2|_{\mathbf1^\perp}\|^2\le1-c(1-|z|^2).$$ Here $\mathbf1^\perp$ abbreviates the traceless matrix space. For every fixed noise fraction $w\in[0,1)$, this proves a genuine uniform conditional-dephasing gap, with two-step contraction deficit proportional to $1-w^2$. The bound extends to every fixed complex disk $|z|\le r<1$. It is not a bound for the unmarked map ($z=1$); in particular compensating a strong dephasing trace by $z^{-m}$ is not licensed by this estimate.

The preceding exact path-cancellation results improve quantitatively. In the complete once-counted long oriented rewiring theorem, the minimum unchanged segment length may be chosen $H=\lceil B\log N\rceil$, with the protected substring length $L=\lceil A\log N\rceil$ and $B$ sufficiently large relative to $A$. Indeed every centered transition suffix of length at least $H-L-O(1)$ now has relative flatness error at most $N\rho^{H-L-O(1)}$, so it is bounded by an arbitrary prescribed inverse power of $N$ with fixed $B$. The exact multiplicative endpoint cancellation, Möbius selector and collision bounds in that proof are unchanged. Thus the same complete signed union vanishes for up to $\lfloor m/H\rfloor$ genuine changed successors, now of order $N/\log N$. Likewise the fixed-alignment matching-run proof needs only $H=C_D\log N$: every centered connected mask component contracts by $\rho^{H-1}$, which can absorb its $O(m^2)$ choices. In the disjoint loop moment theorem one may take $H\ge C K\log N$ for a prescribed range $1\le k\le K$. These improved parameters still exclude arbitrary dense short-block rearrangements and the unrestricted correlated cross-alignment overlap union.
