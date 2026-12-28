# Exact arithmetic-algebra normalizers at one step and all-clock Weyl escape for the literal 41-primary map

**Registry:** BGS-TRACE-1792. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Candidate scope.** The first result is a dimensionwise algebraic-time criterion for any Hermitian algebraic-entry Weyl generator with an algebraic-entry metaplectic implementation. The second and the native primitivity consequence apply to the actual original 32-mode generator, the exact zero-character metaplectic matrix, every \(N=41^n\) with \(n\ge1\), every nonzero real algebraic exponent parameter \(s\) (in particular \(s=N10^{-80}\)), and every nonzero integer clock \(m\), including arbitrary repeated bare cycles. The statement concerns individual Weyl labels and exact algebraic return/escape, not a spectral statistic, a uniform metric gap at the literal coupling, or injectivity of the escaped projection on arbitrary complex linear combinations.

## 1. Conventions and a sharp one-step algebra theorem

We use modulation-first raw Weyl labels, which are the coordinate swap of the shift-first labels in TRACE826/TRACE1516:
\[
 D_v u(x)=e_N(a(x+h_N b))u(x+b),\qquad v=(a,b),\quad
 h_N=2^{-1}\pmod N,\quad e_N(t)=e^{2\pi it/N}.
\]
Odd \(N\ge3\) is understood. The cocycle is \(D_vD_w=e_N(-h_N\det(v,w))D_{v+w}\). The \(D_v\) form an orthonormal basis for matrices with the normalized Hilbert--Schmidt scalar product, and \(D_v^*=D_{-v}\). Fix \(C\in\mathrm{SL}_2(\mathbb Z/N\mathbb Z)\) and an algebraic unitary \(M\) implementing \(M D_vM^*=D_{Cv}\). Let \(A=A^*\) have algebraic entries and expand \(A=\sum_v c_vD_v\), with unique combined modular coefficients. Let \(U(s)=e^{isA}M\), where \(s\) is real.

For an additive subgroup \(L\) of the labels, define
\[
 {\cal A}_L=\operatorname{span}_{\mathbb C}\{D_w:w\in L\},
 \qquad L^\perp=\{v:\det(v,w)=0\bmod N\ \forall w\in L\}.
\]
These are exact Weyl subalgebras, with \({\cal A}_{L^\perp}={\cal A}_L'\): for a linear combination of Weyls to commute with \(D_w\), the distinct resulting labels \(v+w\) imply each nonzero coefficient separately has trivial commutation phase.

**Theorem A (sharp one-step criterion).** Suppose \(CL=L\) and \(s_0\ne0\) is real algebraic. Then
\[
 U(s_0){\cal A}_L U(s_0)^*={\cal A}_L
 \quad\Longleftrightarrow\quad
 \operatorname{supp}(c)\subset L\cup L^\perp .
 \tag{1}
\]
The right condition in fact ensures equality for every real \(s\). No algebraicity of the mixing coefficients of the output in \({\cal A}_L\) is assumed.

There is a stricter label-wise version. For a single \(w\) the matrix \(U(s_0)D_wU(s_0)^*\) is algebraic-entry if and only if \([A,D_{Cw}]=0\), in which event the output is **exactly** \(D_{Cw}\). The same statement holds if the output is merely projectively algebraic (a nonzero scalar times an algebraic-entry matrix). Consequently the normalization of all individual Weyl labels in \(L\), even up to arbitrary phases and an unspecified label permutation, holds if and only if
\[
 \operatorname{supp}(c)\subset L^\perp .
 \tag{2}
\]
In that case their action is precisely the bare action \(w\mapsto Cw\).

*Proof.* Distinct eigenvalues \(\alpha_j\) of the Hermitian algebraic \(A\) are real algebraic, and their full spectral projectors \(P_j\) have algebraic entries by the finite product formula. Thus every matrix coordinate of \(e^{isA}B e^{-isA}\), for algebraic \(B\), is a finite sum of exponentials \(e^{is(\alpha_j-\alpha_k)}\) with algebraic coefficients. The same holds for any fixed algebraic linear functional of its entries. If such a sum vanishes at nonzero real algebraic \(s_0\), the Lindemann--Weierstrass theorem, after grouping identical frequencies, says all coefficients vanish. If its value is algebraic, subtract that constant to obtain the same conclusion for its difference from its value at zero. This uses the exponent \(is\alpha_j\), not \(2\pi is\alpha_j\).

If (1) holds at \(s_0\), every off-\(L\) Weyl coefficient in \(U(s_0)D_wU(s_0)^*\), \(w\in L\), vanishes. The Weyl-coordinate functionals are algebraic; the preceding argument gives vanishing identically for all \(s\). Because \(C\) permutes \(L\), differentiating at zero yields
\[
 [A,D_t]\in{\cal A}_L\quad(t\in L).
\]
For \(v\notin L\), the output label \(v+t\) is outside \(L\). Its coefficient is
\[
 c_v(e_N(-h_N\det(v,t))-e_N(h_N\det(v,t))).
\]
There are no collisions among \(v+t\). If \(c_v\ne0\), its vanishing for all \(t\in L\) is exactly \(v\in L^\perp\). This proves necessity. Conversely decompose \(A=A_{\rm in}+A_{\rm ann}\), assigning the intersection to \(A_{\rm in}\); the two parts have supports in \(L,L^\perp\), respectively, and are Hermitian. The latter commutes with the entire algebra \({\cal A}_L\), including \(A_{\rm in}\). The exponential of the sum therefore has the same adjoint action on \({\cal A}_L\) as the inner algebra unitary \(e^{isA_{\rm in}}\). This action, composed with the bare automorphism, preserves the algebra.

For the label-wise claim, an algebraic matrix output is constant as a function of \(s\) by the same grouped-exponential argument. Its value at zero is \(D_{Cw}\), and its derivative is \(i[A,D_{Cw}]\). Conversely commutation ensures this constant output. If the output is \(\eta B\) with \(B\) algebraic-entry, it is invertible, and its determinant equals the algebraic nonzero determinant of \(D_w\). So \(\eta^N=\det(D_w)/\det B\) is algebraic and hence \(\eta\) is algebraic, reducing to the previous case. Applying this to each \(w\in L\) proves (2). \(\square\)

**Corollary (sharp divisibility boundary).** For an odd prime \(p\mid N\), take \(L=(N/p)(\mathbb Z/N\mathbb Z)^2\); it is invariant under every \(C\). Then \(L^\perp=p(\mathbb Z/N\mathbb Z)^2\). The complete small deck algebra (not just individual Weyl labels) is exactly normalized at algebraic time if and only if the combined support lies in the union of these two subgroups. The individual labels are normalized iff the combined support lies in \(p(\mathbb Z/N\mathbb Z)^2\). For any fixed bounded integer Fourier support of coordinate radius \(R\), if \(N>2R\) and \(N/p>R\), there are no aliases and the first subgroup contains no nonzero supported label. Thus even the *whole-algebra* criterion reduces to exact Fourier divisibility by \(p\). The ordinary sign gauge does not change supports. For the CRT case \(v_p(N)=1\) the small algebra may be nonabelian; for \(p^2\mid N\) it is abelian. Both cases satisfy (1). This supplies a sharp precise boundary for the exact fibre counterexamples in the separate fixed-physical-arithmetic-cover-obstruction draft, not an assertion that all quantum symmetries must be modular Weyl symmetries.

## 2. Literal arithmetic: an isolated invariant-norm orbit with no signed cancellation

Now set
\[
 p=41,\quad N=p^n,\ n\ge1,\qquad
 C=\begin{pmatrix}3&2\\4&3\end{pmatrix},\qquad
 (M_N)_{xy}=N^{-1/2}e_N\big(-8^{-1}(3x^2-2xy+3y^2)\big).
\]
Any scalar phase is irrelevant in the adjoint, so use this algebraic representative. The literal raw covariance has **no label-dependent scalar** in this convention: \(M_N D_v M_N^*=D_{Cv}\). For a direct check, its quadratic kernel \(K(x,y)=-(3x^2-2xy+3y^2)/8\) satisfies
\[
 K(x,y)+y=3(x+2)+K(x+4,y),\quad
 K(x,y-1)=2(x+3/2)+K(x+3,y)\pmod N.
\]
These are the modulation and shift generator identities. Their Weyl product cocycle is preserved by C, proving the full label covariance. This agrees with the actual raw dictionary after the stated coordinate swap.

Write the actual generator in the modulation-first order \(A_N=\sum_{a,b}\gamma_{a,b}D_{(a,b)}\). Its source coefficients (TRACE1516, transposed from shift-first labels) are
\[
 \begin{split}
 \gamma_{a,0}
 &=\tfrac12\mathbf1_{|a|=7}+\tfrac1{10}r_a
       -\tfrac1{10}\mathbf1_{a=0}+(r_{a-1}-r_{a+1})/(200i),\\
 \gamma_{a,b}&=r_a e^{-ib\alpha}/200\quad(b=\pm1),\qquad
 e^{i\alpha}=(-3+4i)/5,\\
 r_0&=1,\quad r_{\pm1}=1/2,\quad r_{\pm7}=-1/2,\quad
 r_{\pm6}=r_{\pm8}=-1/4 .
 \end{split}
\]
All other r coefficients are zero. The support has 32 nonzero elements, \(|a|\le9,|b|\le1\), with the basis labels \(e_1,e_2\) both nonzero (coefficients \(1/20-i/200\) and \((-3-4i)/1000\), respectively). It is nonaliasing at every N on this tower. In particular for
\[
 u=(9,0),\qquad c_u=i/800,\qquad Cu=(27,36),\qquad
 \det(u,Cu)=324,\qquad 41\nmid324.
 \tag{3}
\]

The C-invariant quadratic form is \(Q(a,b)=2a^2-b^2\). Modulo 41 the value \(Q(u)=162\equiv39\) occurs in the entire support rectangle **only at \(u,-u\)**. In fact if \(b=0\) the equation reduces to \(a^2\equiv40\), whose two roots are \(\pm9\); if \(b=\pm1\), it reduces to \(a^2\equiv20\), whose roots are \(\pm15\), outside \([-9,9]\).

Furthermore C has order 5 modulo p, with det(C-I)=-4 a unit. Its higher orders are odd. Here is the full cyclic length for our witness:
\[
 C^5-I=p B,\quad B=\begin{pmatrix}82&58\\116&82\end{pmatrix},
 \qquad T=5p^{n-1}.
 \tag{4}
\]
Modulo p the off-diagonal entries of B are nonzero and \(Bu\) is nonzero. The odd-prime binomial induction gives
\[
 C^{5p^r}=I+p^{r+1}B_r,\qquad B_r\equiv B\pmod p.
\]
Indeed raising \(I+p^kB'\), \(k\ge1\), to the p-th power gives the first term \(p^{k+1}B'\) and all remaining terms divisible by \(p^{k+2}\). Raising to an integer coprime to p multiplies the first nonzero quotient by that integer modulo p. Thus the exact order of C modulo N and the exact orbit length of the primitive \(u\) are both T: the order divides T, nonmultiples of 5 fix no nonzero mod-p vector, and the formula with \(Bu\not\equiv0\) excludes a shorter p-power length. Since T is odd, the C-orbits of u and -u are disjoint (otherwise an odd-order group element sends u to -u, impossible for a nonzero vector in odd modulus). Combining this with the isolated Q class proves that **the only initial literal support point in the full orbit of u is u**, with no other contribution or canceling sign, at every n.

## 3. All clocks: two uniformly nonzero cyclic carriers in the derivative

Let \(A_j=M_N^j A_NM_N^{-j}\) and \(U(s)=e^{isA_N}M_N\). For an arbitrary integer \(m\ne0\) write
\[
 U(s)^m=P_m(s)M_N^m,\qquad
 P_m(0)=I,\qquad
 P'_m(0)=i B_m,
\]
where the exact finite product and derivative are
\[
 \begin{array}{ll}
 P_m(s)=\prod_{j=0}^{m-1}e^{isA_j},&
 B_m=\sum_{j=0}^{m-1}A_j,\quad m\ge1,\\
 P_{-k}(s)=\prod_{j=1}^{k}e^{-isA_{-j}},&
 B_{-k}=-\sum_{j=1}^{k}A_{-j},\quad k\ge1 .
 \end{array}
 \tag{5}
\]
The products are in the written increasing j order. The negative formula follows already from \(U(s)^{-1}=e^{-isA_{-1}}M_N^{-1}\), not by conjugating a claimed result at a nonalgebraic intermediate matrix.

Exact covariance and (3)--(4) show that for \(m\ge2\) the coefficient of \(B_m\) at \(u\) is \(i/800\) times \(1+\lfloor(m-1)/T\rfloor\), and the coefficient at \(Cu\) is \(i/800\) times \(1+\lfloor(m-2)/T\rfloor\). These counts are exact even after arbitrarily many complete cycles: terms at each location arise solely from the single initial coefficient at u with the indicated residue of the date j modulo T. There is no \(-u\) or any same-\(Q\) cancellation. For \(m=-k,\ k\ge2\), the two locations are \(C^{-1}u,C^{-2}u\), with coefficients \(-i/800\) times the analogous two counts for k. Their determinant is a unit (determinant preservation, possibly reversing sign). For \(m=1\) use the two basis labels \(e_1,e_2\) instead, and for \(m=-1\) use \(C^{-1}e_1,C^{-1}e_2\); their coefficient magnitudes exceed \(1/800\). In every case the two designated labels form an invertible 2-by-2 matrix over \(\mathbb Z/N\mathbb Z\).

For every nonzero w, the image \(w_m=C^m w\) is nonzero. At least one of the designated carriers v satisfies \(\det(v,w_m)\ne0\bmod N\), since the carriers form a modular basis. The coefficient of \([B_m,D_{w_m}]\) at \(v+w_m\) is precisely the product of the carrier coefficient and the Weyl commutation factor, with no possible collision. Its latter magnitude is
\[
 |e_N(-h_N d)-e_N(h_N d)|
 = |1-e_N(d)|\ge 2\sin(\pi/N)\ge 4/N,\quad d=\det(v,w_m)\not\equiv0.
\]
The equality uses \(2h_N\equiv1\pmod N\), and the last bound is the sine chord bound. Thus, for \(\|\cdot\|_{2,N}\) the normalized Hilbert--Schmidt norm,
\[
 \left\|\frac{d}{ds}\bigg|_{s=0} U(s)^m D_w U(s)^{-m}\right\|_{2,N}
 =\|[B_m,D_{w_m}]\|_{2,N}
 \ge \frac{b_m}{200N},
 \quad b_m=\begin{cases}
 1,&|m|=1,\\
 1+\lfloor(|m|-2)/T\rfloor,&|m|\ge2.
 \end{cases}
 \tag{6}
\]
For the physical variable \(s=N\tau\), the derivative at \(\tau=0\) is therefore at least \(b_m/200\). No uniform Taylor remainder at the nonzero physical coupling is claimed.

## 4. All-clock literal algebraic Weyl escape

**Theorem B.** For every \(N=41^n,\ n\ge1\), every nonzero real algebraic \(s_0\), every nonzero modular Weyl label \(w\), and every nonzero integer \(m\),
\[
 U(s_0)^mD_w U(s_0)^{-m}
 \ \text{is not even projectively an algebraic-entry matrix}.
 \tag{7}
\]
In particular no nontrivial Weyl operator is transported to another Weyl operator up to scalar at any positive or negative integer clock of the actual native map.

*Proof.* Each entry of the displayed analytic function of s is a finite exponential polynomial with algebraic coefficients, even for negative m, by the spectral projectors and (5) (the analytic inverse of each exponential is also an exponential). If the output at \(s_0\) is algebraic, subtract its corresponding constant entry and invoke grouped-frequency Lindemann--Weierstrass, as in Theorem A. Every entry is then constant for all s, necessarily with value at zero \(D_{C^m w}\). Its derivative must vanish, contradicting (6). Projectively algebraic again reduces to algebraic by taking the determinant; the output determinant equals the algebraic determinant of \(D_w\). This covers negative times directly without any algebraicity hypothesis on an intermediate time evolution. \(\square\)

**Theorem C (exact individual escape from every proper normalized Weyl subgroup).** Let \(L\) be any proper additive subgroup of \((\mathbb Z/N\mathbb Z)^2\) satisfying \(CL=L\). For any \(0\ne w\in L\), every nonzero real algebraic \(s_0\) and every nonzero integer \(m\),
\[
 (I-\Pi_L)\bigl(U(s_0)^mD_wU(s_0)^{-m}\bigr)\ne0 ,
 \tag{8}
\]
where \(\Pi_L\) is the normalized HS projection onto \({\cal A}_L\). In particular \(\operatorname{Ad}_{U(s_0)^m}\) cannot normalize any such nontrivial proper Weyl algebra, even while allowing arbitrary (possibly transcendental) complex mixing coefficients in it. The derivative in (6) satisfies the same lower bound after projection by \(I-\Pi_L\).

*Proof.* Each of the designated carriers in Section 3 is a cyclic vector for C modulo N, meaning that it and its C image span the full label lattice. For u this is the unit determinant in (3); each C translate retains it. For the basis labels used when \(|m|=1\), \(\det(e_1,Ce_1)=4\), \(\det(e_2,Ce_2)=-2\), both units, and the C inverse translates preserve that property. If even one designated carrier were in the proper C-invariant L, its C image would also belong, forcing L to be the entire lattice. Thus every designated carrier is *outside* L.

Since \(w_m=C^m w\in L\), the nonzero coefficient of \([B_m,D_{w_m}]\) exhibited in Section 3 lies at \(v+w_m\notin L\). Its magnitude has the same bound as before. This proves projected derivative nonvanishing. If (8) were false at \(s_0\), every off-L Weyl coefficient of the entire analytic conjugation would vanish at \(s_0\). Those coefficients are algebraic exponential polynomials, because the Weyls are algebraic matrices. Lindemann--Weierstrass makes them vanish identically, contradicting the nonzero projected derivative. \(\square\)

Theorem C applies in particular to the genuine small \(41^a\)-deck algebras \(\Gamma_{41^a}=(N/41^a)(\mathbb Z/N\mathbb Z)^2\) for \(1\le a<n\), and to any other proper C-invariant additive label subgroup. It concerns every individual nonidentity basis Weyl, not just failure of invariance of the whole algebra. It does *not* state that the leakage map is injective on the traceless span of an arbitrary such subgroup: separate nonzero columns can cancel. Nor does the exact exponential-polynomial argument provide a lower bound for the leakage norm at the actual nonzero pin. It cannot alone control the defect energy, the proper-deck Gram singular values, the canonical compact form factor, or the Sine_2 limit.


## 5. A general finite primitivity criterion for the dephased Weyl intensity channel

The derivative-carrier mechanism has a stronger, independent consequence in the actual intensity transition. This theorem uses the general Section 1 odd-N hypotheses, with a nonzero integer m, and the derivative \(B_m\) defined by (5); it does not require the special 41-primary map.

**Theorem D (general finite criterion).** Suppose the Weyl support of \(B_m\) contains two labels \(v_1,v_2\) with \(\det(v_1,v_2)\) a unit modulo N. Let \(s_0\ne0\) be real algebraic. Put \(T_m=C^m\) and \(\ell=\operatorname{ord}(T_m)\) on the finite label lattice. On its \(D=N^2-1\) nonzero labels define the actual traceless Weyl unistochastic matrix
\[
 P_{z,w}=\left|\operatorname{tr}_N
       \big(D_z^* U(s_0)^m D_w U(s_0)^{-m}\big)\right|^2
       \qquad(z,w\ne0).
 \tag{9}
\]
It is doubly stochastic and primitive. More precisely
\[
       P^{(2N-2)\ell}\ \text{has every entry strictly positive}.
 \tag{10}
\]
Consequently at fixed \(N,m,s_0\) its powers tend to the uniform matrix \(D^{-1}\mathbf1\mathbf1^T\). No nonempty proper subspace spanned by a subset of the nonidentity Weyl labels is invariant under \(\operatorname{Ad}_{U(s_0)^m}\). This includes any proper nontrivial Weyl subgroup algebra after removing its scalar line, whether or not its label subgroup was assumed \(C\)- or \(C^m\)-invariant.

*Proof.* The adjoint of a unitary is unitary for the normalized HS scalar product, fixes the scalar line, and leaves its traceless orthogonal complement invariant. Hence \(P\) is the entrywise squared modulus of a \(D\)-dimensional unitary matrix, proving double stochasticity.

First, the support graph of \(P\) has every edge \(w\to T_m w\): that amplitude is 1 at \(s=0\), so its algebraic exponential-polynomial function does not vanish identically, nor at any nonzero algebraic \(s_0\) by LW. In addition for \(v\in\{v_1,-v_1,v_2,-v_2\}\) and \(\det(v,T_m w)\ne0\bmod N\), the derivative of the amplitude at \(s=0\) from \(w\) to \(T_m w+v\) is the nonzero commutator coefficient of \(B_m\) at that shifted label; the calculation is that of (6), without needing its quantitative lower bound. Hermiticity of \(B_m\) ensures that \(-v_1,-v_2\) are also supported. The shifted label is nonzero (otherwise the determinant would vanish). Again LW makes that amplitude nonzero at \(s_0\). These are genuine one-step edges of the actual matrix (9), of possibly extremely small positive weight.

The bare edges form a permutation of the finite nonzero label set. Therefore, from a current vertex \(x\), follow its bare-forward orbit \(\ell-1\) steps to \(T_m^{-1}x\), and then use the shifted edge. This realizes exactly \(\ell\) edges for every elementary move
\[
 x\longrightarrow x\pm v_1 \quad\text{if }\det(v_1,x)\ne0,\qquad
 x\longrightarrow x\pm v_2 \quad\text{if }\det(v_2,x)\ne0 .
\]
This construction is valid also if \(\ell=1\). Express \(x=a v_1+b v_2\) in the modular basis. Since the determinant is a unit, the first move is allowed exactly when \(b\ne0\), and the second exactly when \(a\ne0\). This graph on all nonzero pairs \((a,b)\) modulo N is connected even for composite N and nonprimitive labels, and its elementary moves are reversible. If \(b\ne0\), first change \(a\) to 1 by the shortest cyclic ±1 sequence, then change \(b\) to 1; each leg has length at most \((N-1)/2\). If \(b=0\), \(a\ne0\), first increase \(b\) to 1, then change \(a\) to 1, again with total length at most \(N-1\) for \(N\ge3\). All intermediate points stay nonzero. Thus from any vertex to \((1,1)\) needs at most \(N-1\) moves; reversing a second such path reaches any desired target in at most \(2N-2\) moves. Return to that target by a full \(\ell\)-step bare cycle as often as needed to pad to exactly \((2N-2)\ell\) edges. Each path is a product of strictly positive matrix entries, so (10) follows.

For completeness a strictly positive power of a doubly stochastic finite matrix has a positive minimum entry \(\delta\). It decomposes as \(D\delta J+(1-D\delta)R\), where \(J=D^{-1}\mathbf1\mathbf1^T\) and \(R\) is doubly stochastic if \(D\delta<1\); if equality holds it already is J. Iteration contracts the centered \(\ell^1\) space and gives convergence to J. This proves primitivity directly without an unspecified graph-period argument. Strong connectivity also excludes invariant nonempty proper coordinate subspaces: such a subspace would have no outgoing edge in the support graph of the adjoint, or equivalently of P. \(\square\)

**Native consequence.** The two-carrier hypothesis holds for the literal model at every \(m\ne0\) by Section 3, for both signs of m and including repeated bare cycles. The bare order is T from (4), so \(\ell\mid T\) and
\[
 P^{(2N-2)\ell}>0\quad\text{entrywise},\qquad
 (2N-2)\ell\le(2N-2)(5N/41).
\]
Thus no nontrivial proper Weyl-coordinate subspace, and no nontrivial proper Weyl subgroup algebra whatsoever, is invariant at **any nonzero** integer clock of the actual native algebraic pin. This arbitrary-subgroup conclusion also has a direct first-derivative proof: if an algebra \({\cal A}_L\) is invariant at the pin, LW makes it invariant for all s, including s=0 where \(C^m L=L\). Differentiating as in (1) forces \(\operatorname{supp} B_m\subseteq L\cup L^\perp\). The two carriers with unit pairing cannot be split between L and \(L^\perp\); if both are in L it is the full label lattice, and if both in \(L^\perp\) then L is zero. This argument requires no prior C-invariance. It does not assert (8) for each individual label of an arbitrary L not invariant under C.

**Important boundary.** The operator \(P^k\) describes *dephasing after each application of the fixed m-step adjoint*, not the squared-modulus matrix of the coherent adjoint at clock \(mk\). Although the positivity exponent here is explicitly \(O(N^2)\) on the tower, no uniform lower bound on the positive entries at the nonzero physical coupling is supplied; neither the actual mixing time nor a uniform singular gap at that pin follows. In particular this exact finite criterion is compatible with complete failure of BGS for changed symmetrically degenerate systems; it is not a trace/form-factor estimate or a Sine_2 proof.

## 6. Relation to earlier results and provenance

- The grouped algebraic-exponential identity is standard Lindemann--Weierstrass and is already used in TRACE1164, *Global projective-period rigidity and a two-dimensional noncommuting odd-kick obstruction*, source `mathematics/fixed-map/noncommuting_parity_algebraic_revive_rigidity.md` SHA dd6a24c063f2742c19dc0bce0e635232e49b51ca1b3a292e4712703de3be5c45. That result states an algebraic polynomial identity at a nonzero algebraic pin extends to all s, applies it to scalar projective revival and a different 7-primary model. We explicitly reuse this known mechanism; (1) is a direct one-step Weyl-algebra classification by the first derivative, while (7)--(8) use a different exact isolated *literal* orbit to exclude every individual nontrivial Weyl return into algebraic matrices/subgroups at every nonzero integer clock, not only scalar revival. No novelty claimed for LW itself. A primary source for the standard theorem and form used, checked previously in the project: Sever Angel Popescu, *A simple and self-contained proof for the Lindemann-Weierstrass theorem*, [arXiv:2306.14352v2](https://arxiv.org/abs/2306.14352).
- Literal source coefficients: TRACE1516, `mathematics/fixed-map/native_prime_power_galois_projective_nonisospectrality.md`, SHA 4a5d8e7ea7e84b34cecd623accfdd1003d468673b20ee31d1788aafa706e9b8c; TRACE826, physical raw dictionary and metaplectic kernel. The source uses shift-first labels; the coordinate swap is explicit here. No Galois twist, changed symbol, shrinking coupling, optical approximation or averaging enters the literal conclusion.
- TRACE790, `mathematics/fixed-map/physical_native_macroscopic_coarse_commutant.md`, SHA b8b2f68eab9ab1d9974b38e2457a9b4de7948d45e042164adee081603db2b6b9, proves a quantitative coarse-commutant estimate on a growing but restricted q-range and uses an explicit classical absence of order-41 translation symmetry after five steps. Equations (7)--(8) concern a different exact algebraic exclusion, on all clocks and all proper invariant Weyl label subgroups; do not imply its quantitative operator estimate.
- The separate fixed-physical-arithmetic-cover-obstruction draft supplies real imprimitive examples whose generator commutes exactly with the corresponding modular deck. Formula (1) explains why that reducing-algebra mechanism cannot transfer directly to the primitive literal 32-mode generator, even if a one-step modular algebra normalization is allowed to mix labels arbitrarily. Formula (8) proves its stronger all-clock failure here.
- **Exact overlap with existing one-step mixing:** TRACE659, \`physical_native_raw_uniform_chord_gap.md\`, already proves a stronger uniform one-step singular gap for the physical fixed-kick Weyl transition squares (original nonzero coupling, off the two invariant directions, with the stated dimension exception). TRACE1281 Part II gives an alternative large-N spectral gap at the exact total-zero compression, and explicitly recognizes TRACE659's stronger singular-gap priority. The present algebraic-time graph criterion does **not** improve those one-step quantitative bounds and is not the first native one-step finite mixing theorem. Its additional scope is general finite two-carrier algebraic-time primitivity, exact all nonzero m of the same adjoint, all levels N=41^n, exact algebraic Weyl escape/coordinate noninvariance, and the explicit support positivity exponent without a metric gap. TRACE074 is the general unistochastic two-step barrier; TRACE1452 concerns a different static exterior in ordered generator-energy pair coordinates. The classical chord/tangent gaps of TRACE1281 Part I and the split and holonomy-channel estimates are also different inputs. Repository search at inspected HEAD ca249e3e found the inherited scalar/entrywise LW mechanism, but not the same isolated Q=39 orbit carrier proof, exact all-clock individual Weyl escape, or general two-carrier primitivity with the above explicit positive-power exponent for the actual traceless Weyl adjoint intensity matrix. This is a conservative repository distinction, not a comprehensive outside-priority or external-peer-review assertion.

**Reproducibility.** The companion exact integer/Gaussian-rational replay rebuilds the actual support, checks Q=39 isolation, primitive cycle lengths and no signed overlap, positive and negative repeated-cycle coefficients, finite subgroup/annihilator criteria, normalizer witnesses, and exact finite graph support/padding certificates (including composite moduli). Std-only Lean verifies finite support-rectangle isolation, determinant/unit and clock guards. Full analytic results use the printed mathematical proofs; no claim to formalize LW or the operator calculus in Lean.
