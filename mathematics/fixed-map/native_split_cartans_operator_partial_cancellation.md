# Native split Weyl orbit averages, temporal Fourier bounds and functional calculus

**Stable claim:** BGS-TRACE-1167.

**Scope.** Native \(N=p^n,\ p=41,\ n\ge1\), zero-character bare \(M_N\), actual fixed finite-Weyl-support centered Hermitian generator \(A_N\). Let \(T=5N/41\), \(A_j=M_N^jA_NM_N^{-j}\). We prove an improved uniform norm of the full bare conjugation average, and a uniform partial-sum bound over arbitrary contiguous stretches:
\[
 \left\|\frac1T\sum_{j=0}^{T-1}A_j\right\|_{\rm op}\le C N^{-1/4},\qquad
 \left\|\sum_{j=b}^{b+L-1}A_j\right\|_{\rm op}
     \le C N^{5/6}(\log(2N))^2\quad(0\le L\le T).
\]
The untwisted estimate follows from an exact kernel \(TT^*\) argument with simple stationary roots; the twisted estimate generalizes the separate existing finite n=33 Cartan-eigenbasis calculation of TRACE-1107 §1 to all Fourier blocks and all n. This is cancellation in ordered **linear generator sums**, not in the product of exponential kicks at \(t_N=N10^{-80}\); it does not bound the complete canonical statistic.

## 1. Exact split coordinates

Use raw modular midpoint Weyls
\[
 D_{q,p'}f(x)=e_N(q(x+p'/2))f(x+p'),\qquad e_N(s)=e^{2\pi i s/N}.
\]
All fractions are modular. The symbol \(p'\) here denotes a Weyl coordinate, not the prime p. Bare conjugation is exact \(M_ND_vM_N^{-1}=D_{Cv}\), \(C=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\), in the established zero-character normalization. Let \(s^2=2,\ s=17\bmod41\) denote the compatible square root mod N. The columns \((1,s)^t,(1,-s)^t\) are eigenvectors with eigenvalues \(\lambda=3+2s,\lambda^{-1}=3-2s\); their determinant \(-2s\) is a unit. Scale the second column by its inverse determinant to obtain \(S\in SL(2,\mathbb Z/N\mathbb Z)\). Thus \(S^{-1}CS=\mathrm{diag}(\lambda,\lambda^{-1})\). The Weyl product and orthonormal matrix basis give an exact unital *-automorphism \(D_v\mapsto D_{Sv}\) for symplectic S, hence it is implemented by a unitary (innerness of full matrix-algebra automorphisms). In these coordinates the bare M is, up to scalar, the dilation \(P_\lambda f(x)=f(\lambda x)\), whose Weyl covariance is exactly \(D_{a,b}\mapsto D_{\lambda a,\lambda^{-1}b}\). No ordinary half-phase is inserted in these identities.

The order of \(\lambda\) on this tower is \(T=5p^{n-1}\), the inherited exact Pell order. Its cyclic subgroup \(H=\langle\lambda\rangle\) of \((\mathbb Z/N\mathbb Z)^\times\) is precisely the full inverse image of the order-five subgroup modulo p: the latter set has size \(5p^{n-1}\), and contains H. This description holds at each reduced conductor as well, with respective exact order \(5p^{l-1}\). Thus testing membership in a coset of H requires only the residue mod p.

Every nonzero actual generator support label \((q,p')\) has both split coordinates units. Indeed the product of its two eigenline coordinates is a unit exactly when \((p')^2-2q^2\ne0\bmod41\). The inherited literal support has \(|q|\le9,\ p'=0,\pm1\). For \(p'=0,q\ne0\) this is immediate, and for \(p'=\pm1\) any failure requires \(q=\pm12\bmod41\) since \(12^2=21=2^{-1}\bmod41\), impossible. The scalar coefficient is zero as in the literal symbol. It suffices to prove all bounds for a single Weyl \(D_{a,b}\) with a,b units and then take the triangle inequality over fixed finite coefficients.

## 2. Improved complete average: direct kernel stationary phase and Schur

Put
\[
 B=\frac1T\sum_{u\in H}D_{au,b/u},\qquad \gamma=ab/2\quad(\text{a unit}).
\]
Each admissible position pair \(x,z\) determines at most one \(u=b/(z-x)\). Its exact kernel in split position space is
\[
 B_{xz}=T^{-1}\mathbf1_{\{z-x\in bH\}}e_N\!\left(\gamma\frac{x+z}{z-x}\right).       \tag{1}
\]
The diagonal \((BB^*)_{xx}\) equals \(1/T\) exactly, since there are T unit displacements and all phases have modulus one. For distinct \(x,y\bmod N\), let \(r=v_p(x-y)<n\), \(k=n-r\), \(P=p^k\), and \(d=(x-y)/p^r\) a unit modulo P. The two coset constraints in the \(z\)-sum depend only on \(z\bmod p\); the denominators \(z-x,z-y\) are units there. The phase difference is
\[
 \gamma\left(\frac{x+z}{z-x}-\frac{y+z}{z-y}\right)
      =2\gamma(x-y)\frac{z}{(z-x)(z-y)} .
\]
It therefore reduces exactly to a function modulo P with p^r lifts in the original grid:
\[
 (BB^*)_{xy}=\frac{p^r}{T^2}\sum_{\substack{z\bmod P\\ z-x,z-y\in bH\bmod p}}
     e_P\!\left(F(z)\right),
 \qquad
 F(z)=2\gamma d\,\frac{z}{(z-x)(z-y)},\quad
 F'(z)=2\gamma d\,\frac{xy-z^2}{(z-x)^2(z-y)^2}.                   \tag{2}
\]
All algebra here is in the residue ring (formal derivative of rational functions with unit denominators).

For k≥2 put \(h=\lceil k/2\rceil\), \(j=k-h=\lfloor k/2\rfloor\ge1\), write \(z=z_0+p^h v\) with \(z_0\bmod p^h,\ v\bmod p^j\). Taylor expansion of inverse unit denominators, modulo \(p^k\), gives \(F(z)=F(z_0)+p^h v F'(z_0)\) since \(2h\ge k\). The fixed domain mod p stays unchanged. Summing v forces \(z_0^2=xy\bmod p^j\). On the allowed domain any stationary root is simple mod p: if x or y is nonunit then z is unit (because the corresponding difference is unit), while xy is nonunit, so there are no roots; if both x,y units then a root is nonzero mod p and derivative of \(z^2-xy\) is \(2z\), a unit. Thus at most two residues mod \(p^j\) solve this equation, lifted uniquely from mod p, and each has exactly \(p^{h-j}\) possible \(z_0\)'s. The total absolute sum in (2) is at most \(2p^j p^{h-j}=2p^h\le2\sqrt p\sqrt P\). For k=1 (where the high digit would be empty) its trivial bound p is also \(\sqrt p\sqrt P\). Hence uniformly
\[
 |(BB^*)_{xy}|\le C N^{-3/2}p^{r/2}\quad(x\ne y).
\]
For each x at most \(Np^{-r}\) residues y have difference valuation exactly r; Schur's row bound for the Hermitian matrix \(BB^*\) gives
\[
 \|BB^*\|_{\rm op}
 \le \max_x\sum_y |(BB^*)_{xy}|
 \le C/N+C N^{-1/2}\sum_{r=0}^{n-1}p^{-r/2}
 \le C' N^{-1/2}.
\]
Taking the square root proves \(\|B\|_{\rm op}\le C N^{-1/4}\). Therefore the same rate holds for the actual full average \(\bar A=T^{-1}\sum_j A_j\), with constants depending only on its fixed coefficients. In particular every compression \(P_\theta A_NP_\theta\) to a bare M-eigenspace has this operator bound, because the full conjugation average equals \(\sum_\theta P_\theta A_NP_\theta\). This controls all first-order within-bare-eigenspace splitting simultaneously, not the actual strong-\(t_N\) splitting.

## 3. All temporal Fourier projections, by the bare eigenbasis

For \(0\le k<T\) put
\[
 B_k=\frac1T\sum_{j=0}^{T-1}e_T(-kj)\operatorname{Ad}(M^j)D_{a,b}.
\]
We prove \(\sup_k\|B_k\|_{\rm op}\le C(8n+1)N^{-1/6}\), a uniform growing-tower statement extending the n=33 entry calculation of TRACE-1107. This is a stronger bound for nonzero twists than a direct quadratic stationary count on the twisted \(BB^*\), but is weaker than §2 for k=0.

At valuation \(r=0,\ldots,n-1\), the nonzero position grid is \(x=p^r u\), \(u\) a unit mod \(p^{n-r}\). Bare dilation orbits are exactly eight cosets of \(\langle\lambda\rangle\) there, each of length \(T_r=5p^{n-r-1}\), and the remaining position is zero. Choose the orthonormal eigenbasis of each cycle permutation consisting of normalized multiplicative characters (a character of the cyclic subgroup transported through that coset). A character on a coset can be represented by a fixed unit factor times a character of the whole unit group restricted to the coset, by extending the subgroup character; extension is elementary for finite abelian groups (the unit group here is cyclic). The coset indicator is unchanged under all variations of x which fix its residue \(u\bmod p\). Bare eigenbasis multiplicity per eigenvalue is at most \(8n+1\), because each cycle permutation has simple roots and one extra fixed point is possible.

We bound every matrix entry of \(D_{a,b}\) between these basis vectors, without imposing any relation between the two eigencharacters. Since the shift b is a unit, both position arguments \(x,x+b\) cannot be nonunits. By adjoint if necessary take output x of valuation r and input \(x+b\) in the unit shell (the case r=0 has both unit); fixed-point entries are bounded by \(T_0^{-1/2}\). If \(r\ge n/3\), a trivial overlap bound gives modulus \(\sqrt{T_r/T_0}=p^{-r/2}\le N^{-1/6}\). Otherwise put
\[
 \ell=\lceil (n+r)/2\rceil,\quad K=n-\ell=\lfloor(n-r)/2\rfloor,\quad \ell-r\ge K.
\]
The case K=0 is harmless with a fixed constant (then n≤2 under \(r<n/3\)). For K≥1 split \(x=x_0+p^\ell t\), \(x_0\bmod p^\ell,\ t\bmod p^K\), and \(u=x_0/p^r\) a unit modulo \(p^{\ell-r}\). The two orbit-coset conditions (and \(u,x_0+b\) unit) hold or fail independently of t. The character of the shell-r argument changes under t by a character on \(1+p^{\ell-r}\mathbb Z/p^{n-r}\mathbb Z\), and that of the unit argument on \(1+p^\ell\mathbb Z/p^n\mathbb Z\). Both linearize exactly, because \(2(\ell-r)\ge n-r\) and \(2\ell\ge n\); hence the first character contributes an additive exponent \(c t/u\bmod p^K\) (c incorporates conjugation sign) and the second \(\widetilde c\, t/(p^r u+b)\). The Weyl modulation contributes \(a t\bmod p^K\). The t-average vanishes unless
\[
 a+c/u+\widetilde c/(p^r u+b)=0\bmod p^K.
\]
The numerator polynomial \(Q(u)=a p^r u^2+(ab+c p^r+\widetilde c)u+cb\) has content valuation \(d\le r\) (or use content truncated at K if \(r\ge K\)), because a is a unit. A primitive polynomial of degree ≤2 modulo \(p^j\) has at most \(2p^{\lfloor j/2\rfloor}\) roots: if its quadratic coefficient is unit complete the square and count roots by valuation, if just the linear coefficient is unit all roots simple, otherwise its constant coefficient is unit and there are none. Factoring content d therefore gives at most \(2p^{(K+d)/2}\) stationary roots mod \(p^K\), also valid for d=K by the trivial count. Here the degree-zero nonzero case has no roots. Since \(u\) ranges over residues mod \(p^{\ell-r}\), each stationary class mod \(p^K\) occurs at most \(p^{\ell-r-K}\) times. Thus the unnormalized sum over x has modulus at most \(2p^{n-r-(K-d)/2}\). Normalizing by \(\sqrt{T_rT_0}=(5/p)p^{n-r/2}\) gives the bound
\[
 |\langle\phi,D_{a,b}\psi\rangle|\le (2p/5)p^{-K/2}p^{(d-r)/2}
 \le C N^{-1/6}
\]
because \(r<n/3\) implies \(K\ge n/3-1\). Restricting cosets and taking normalized eigencharacters does not increase this bound; character extensions only determine the additive c values.

In this same bare eigenbasis the matrix entry of \(B_k\) equals the corresponding entry of \(D_{a,b}\) if the ratio of the two bare M-eigenvalues is \(e_T(k)\), and zero otherwise. It maps each bare eigenspace to at most one other eigenspace and distinct source spaces to distinct target spaces. Each rectangular block has both ranks ≤\(8n+1\), so its matrix Hilbert-Schmidt norm, bounding operator norm, is at most \((8n+1)C N^{-1/6}\). The operator norm of the whole block permutation is the maximal block norm. This proves the uniform temporal Fourier estimate stated above, including all twists independent of k.

## 4. Uniform partial-sum consequence and boundary

The exact Fourier inversion is \(\operatorname{Ad}(M^j)D_{a,b}=\sum_{k=0}^{T-1}e_T(kj)B_k\). For any consecutive window of L≤T clocks the sum of the absolute Dirichlet coefficients is at most
\[
 L+\sum_{k=1}^{T-1}\min(L,|\sin(\pi k/T)|^{-1})\le C T\log(2T),
\]
by the elementary bound \(\sin(\pi k/T)\ge 2k/T\) for \(1\le k\le T/2\), and symmetry. The initial clock b changes only coefficient phases. Applying §3 and taking the same fixed finite coefficient triangle for A_N proves the claimed
\[
 \sup_{b,\ 0\le L\le T}\left\|\sum_{j=b}^{b+L-1}A_j\right\|_{\rm op}
    \le C N^{5/6}(\log(2N))^2 .
\]
For a full period, use instead the improved §2 bound \(T C N^{-1/4}=O(N^{3/4})\). Counts above a full period may be divided into complete periods and a remainder exactly. In particular average of any contiguous bare generator stretch of length \(L\gg N^{5/6}(\log N)^2\) tends zero in operator norm.

**Prior work and scope.** TRACE-1107 ("n33_early_signed_and_undressed_deficit.md") proved a numerical-size Cartan operator norm bound for n=33 using the shell-character entry method in §3 with cutoff r=11. The present explicit all-n argument treats arbitrary eigencharacters and all Fourier blocks, giving general uniform temporal cancellation. The direct rational-kernel \(BB^*\) bound in §2 improves the rate beyond the \(O(nN^{-1/6})\) obtained by adapting that method and requires neither simultaneous character eigenfunctions nor rank factor. The repository also has distinct native Kloosterman **echo** and signed readout estimates (TRACE-678/1079), not interchangeable with this operator average. All stationary counting here is elementary prime-power arithmetic, not a novelty claim for general Kloosterman sums. No stronger existing all-n operator rate was located in the targeted repository search.

The actual physical kick strength \(t_N=N10^{-80}\) grows with N. Small linear sums alone cannot control their ordered noncommuting exponential product: the bound does not cover commutator terms, nor imply small \(\|T^{-1}\sum \operatorname{Ad}(M^j)e^{it_N A_N}\|\). This is not a proof of the native full trace-square sign or the canonical \(8/3\) value.


## 5. General mixed valuations: all fixed Weyl labels and continuous functional calculus

There is a useful extension to **every** nonzero integer Weyl label \(v=(q,p')\) of radius \(\|v\|_\infty\le R\), even when its split coordinates are not units. Uniformly for \(R\ge1\),
\[
 \left\|\frac1T\sum_{j<T}\operatorname{Ad}(M^j)D_v\right\|_{\rm op}
       \le C\min\big(1,(R^2/N)^{1/4}\big).                            \tag{3}
\]
For \(2R^2\ge N\) the trivial bound one suffices after a constant factor, so assume \(2R^2<N\). The integer norm \((p')^2-2q^2\ne0\) for nonzero v, of magnitude at most \(2R^2<N\). In exact split coordinates its product \(ab\) equals a fixed modular unit times that norm; hence the sum of split coordinate valuations is exactly the integer norm valuation, strictly less than n. By a symplectic swap and inversion of \(\lambda\) if needed (H is unchanged), write \(a=p^d a',b=p^d b'\), with \(d=v_p(b)=\min(v_p(a),v_p(b))\), \(b'\) unit, \(e=v_p(a')\ge0\). Because the split change is invertible, \(d=\min(v_p(q),v_p(p'))\). Thus
\[
 e+2d=v_p((p')^2-2q^2)<n,\qquad p^{e+2d}\le 2R^2.                \tag{4}
\]
These valuations are independent of residue representatives: their sum is strictly below n.

The orbit average preserves each position coset \(x=x_0+p^dX\), \(0\le x_0<p^d\), with new modulus \(Q=p^{n-d}\). Reduction \(H_N\to H_Q\) is onto with \(p^d\) lifts (full inverse images of the same mod-p order-five subgroup). Both shift and modular Weyl phase on this coset only depend on the reduced u mod Q. In fact its exact kernel is
\[
 B^{(x_0)}_{XZ}=T_Q^{-1}\mathbf1_{\{Z-X\in b'H_Q\}}
    e_Q\!\left(a'b'\frac{p^d(X+Z)/2+x_0}{Z-X}\right),
 \qquad T_Q=5Q/p.                                                \tag{5}
\]
Here one solves \(u=b'/(Z-X)\) modulo Q in the shift \(p^d b'/u\) and uses \(e_N(p^d a'u\, x)=e_Q(a'u\,x)\). Thus no multiplicity factor is missing in (5), because the \(p^d\) lifts and ratio \(T/T_Q=p^d\) cancel exactly.

To bound \(BB^*\) on each block write \(m=n-d\), \(r=v_p(X-Y)<m\) for distinct positions. Its phase difference is
\[
 a'b'(X-Y)\frac{p^d Z+x_0}{(Z-X)(Z-Y)}.
\]
Set \(s=\min(d,v_p(x_0))\), taking \(v_p(0)=+\infty\). Put \(c=x_0/p^s\), including c=0 for \(x_0=0\). Because of the chosen representative of x0, if s=d then x0=0, while if s<d then c is a unit. Factor \(p^{r+e+s}\) from the phase. If \(r+e+s\ge m\), use the trivial entry bound \(C/Q\); at most \(p^{e+s}\) such Y occur in each row. Otherwise reduce modulus to \(P=p^{m-r-e-s}\), with \(p^{r+e+s}\) lifts and the primitive rational phase, up to a unit common factor,
\[
 F(Z)=\frac{p^{d-s} Z+c}{(Z-X)(Z-Y)},\qquad
 F'(Z)=\frac{p^{d-s}(XY-Z^2)+c(X+Y-2Z)}
              {(Z-X)^2(Z-Y)^2}.
\]
All stationary roots are **simple mod p** in the allowed domain. If s<d, the numerator reduces to the nonconstant linear polynomial \(c(X+Y-2Z)\) with unit derivative. If s=d then c=0 and the numerator is \(XY-Z^2\), with the same simple-root/no-root alternatives as in §2: on the allowed domain a nonunit X or Y forces Z a unit, forbidding a root, and unit X,Y imply a stationary Z is a unit with derivative \(-2Z\) a unit. Hence at most two simple roots mod p in every case and at most two lifts to any positive modulus. The same high-digit splitting for even/odd conductor as §2, including trivial conductor p, gives the absolute sum over P bounded by \(C\sqrt P\), uniformly in all coordinates and valuations. There is no degeneracy loss \(p^{d/2}\).

Thus for \(r+e+s<m\) the normalized entry is bounded by
\[
 C Q^{-2}p^{r+e+s}\sqrt P
     =C Q^{-3/2}p^{(r+e+s)/2}.
\]
The diagonal is \(1/T_Q\). Summing entries in a row, using at most \(Qp^{-r}\) others at valuation r and the deep trivial block noted above, gives
\[
 \|BB^*\|_{\rm op}\le C/Q+
 C Q^{-1/2}p^{(e+s)/2}\sum_{r\ge0}p^{-r/2}
        +Cp^{e+s}/Q
 \le C' Q^{-1/2}p^{(e+s)/2},
\]
since \(e+s\le e+d<m\) by (4) and \(p^{e+s}/Q\le (p^{e+s}/Q)^{1/2}\). Taking square roots, uniformly in the position coset, yields \(C Q^{-1/4}p^{(e+s)/4}=C N^{-1/4}p^{(d+e+s)/4}\le C N^{-1/4}p^{(e+2d)/4}\). Equation (4) proves (3). In particular it recovers the unit-pair result, and preserves the exponent \(N^{-1/4}\) for every fixed nonzero integer label.

For a fixed polynomial \(P\) in the actual generator, \(P(A_N)\) is a finite Weyl polynomial of bounded support radius (depending only on degree), and its coefficient Wiener norm is bounded uniformly N by multiplication of the fixed generator Wiener norm. For sufficiently large N no nonzero such label aliases the scalar, so its scalar coefficient is exactly \(\operatorname{tr}_N P(A_N)\). From (3),
\[
 \left\|T^{-1}\sum_{j<T}P(A_j)-\operatorname{tr}_N P(A_N) I\right\|_{\rm op}
    \le C_P N^{-1/4}.
\]
All \(A_N\) have spectra in a common compact real interval by the fixed finite Weyl coefficients. For every fixed continuous complex test f on this interval, choose a polynomial within any given uniform error ε by Weierstrass. Both the conjugation average and normalized trace contract the operator norm, so the same left-hand expression for f is at most \(2\epsilon+C_PN^{-1/4}\) eventually. Thus
\[
 \boxed{\quad
 \left\|T^{-1}\sum_{j<T} f(A_j)-\operatorname{tr}_N f(A_N) I\right\|_{\rm op}
      \longrightarrow0\quad\text{for every fixed continuous }f .
 \quad}                                                           \tag{6}
\]
Since the averaging is projection onto the bare M commutant, this is also uniform over **all** vectors in any one bare eigenspace (and over all these eigenvalues), for their spectral measure of A tested by f. Neither f nor its approximation needs analyticity; f must be fixed to conclude (6).

## 6. Improved bounded-Weyl-band map and explicit subcritical oscillatory range

The individual estimate in §5 in fact retains the integer norm valuation \(\nu(v)=v_p((p')^2-2q^2)\) for every nonzero label of radius R with \(2R^2<N\):
\[
 \|\bar D_v\|_{\rm op}\le C N^{-1/4}p^{\nu(v)/4},
 \qquad \bar D_v=T^{-1}\sum_j\operatorname{Ad}(M^j)D_v .
\]
We can sum these weights efficiently. For all real \(R\ge1\),
\[
 \sum_{0<\|v\|_\infty\le R} p^{\nu(v)/2}\le C R^2.                  \tag{7}
\]
To see this first restrict to primitive mod-p labels. If \(p^k\mid (p')^2-2q^2\) for \(k\ge1\), both q and p' are units mod p (otherwise both nonunits, contrary to primitivity), so the congruence gives \(p'=\pm s_k q\bmod p^k\), with the two compatible square roots of 2 mod \(p^k\). For every q in the interval there are at most \(2(2R/p^k+1)\) choices of p' up to a fixed absolute rounding factor. Hence the count with valuation at least k is bounded by \(C R(R/p^k+1)\); k=0 has the trivial \(C R^2\) bound. No valuation exceeds \(\lfloor\log_p(2R^2)\rfloor\) by the nonzero integer norm. Upper bound the weighted sum by the sum over k of \(p^{k/2}\) times this count (each individual weight occurs among these terms). For \(p^k\le R\) the resulting sum is ≤\(C R^2\sum_{k\ge0}p^{-k/2}\). For \(p^k>R\) it is ≤\(C R\sum_{p^k\le2R^2}p^{k/2}\le C R^2\). For arbitrary labels divide \(v=p^d v'\) with \(v'\) primitive mod p, radius \(R/p^d\ge1\). Its valuation is \(2d+\nu(v')\), so the primitive weighted bound, times \(p^d\), gives \(C R^2 p^{-d}\); sum d geometrically to prove (7).

For any operator B with Weyl support radius R and \(2R^2<N\) (no aliases), let \(b_v\) be its raw coefficients. Cauchy--Schwarz and Weyl orthonormality now give the stronger band bound
\[
 \boxed{\quad
 \left\|T^{-1}\sum_{j<T}\operatorname{Ad}(M^j)B-\operatorname{tr}_N B\,I\right\|_{\rm op}
 \le C N^{-1/4} R\|B\|_{2,N}.
 \quad}                                                           \tag{8}
\]
Indeed the triangle inequality with the individual label estimate gives \(CN^{-1/4}\sum_{v\ne0}|b_v|p^{\nu(v)/4}\), bounded by \(CN^{-1/4}\big(\sum_v|b_v|^2\big)^{1/2}\big(\sum_{v\ne0}p^{\nu(v)/2}\big)^{1/2}\), to which (7) applies. This is a uniform bound on the entire space of Weyl-polynomial operators with bounded support radius, not just a fixed symbol.

For real t and \(|t|\le N^{1/4}\), approximate \(e^{itA_N}\) by its Taylor polynomial of degree \(D=\lceil 2\mathrm e\, C_A|t|+C_1\log(2N)\rceil\), where \(\|A_N\|\le C_A\) fixed and C_1 large fixed. The tail is \(O(N^{-2})\) uniformly (the bound \(k!\ge(k/\mathrm e)^k\) makes the successive absolute series a geometric tail once \(k>D\)). Polynomial Weyl support radius \(R\le C(1+|t|+\log N)\) satisfies \(2R^2<N\) eventually in this range. The approximating polynomial has operator norm \(\le1+O(N^{-2})\) and hence normalized HS norm bounded by the same. Apply (8) to it and account for the Taylor approximation both in the average and trace, obtaining
\[
 \left\|T^{-1}\sum_{j<T}e^{itA_j}-\operatorname{tr}_N(e^{itA_N})I\right\|_{\rm op}
 \le C N^{-1/4}(1+|t|+\log(2N))+O(N^{-2}).                         \tag{9}
\]
In particular the centered average tends zero uniformly for \(|t|\le N^{1/4-\epsilon}\) for each fixed \(0<\epsilon<1/4\). This is stronger than using the maximum valuation over all support labels separately. It quantifies one bare operator averaging mechanism; it does not cover the original \(t_N=N10^{-80}\) asymptotically, does not evaluate the scalar trace on the right, and does not control the ordered product of the kicks.
