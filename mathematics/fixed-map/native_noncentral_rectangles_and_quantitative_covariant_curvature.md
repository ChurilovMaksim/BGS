# Actual noncentral rectangle mass and quantitative negative-Sobolev curvature lower bound

Use the literal native map and fixed $\tau=10^{-80}$, odd prime-power tower $N=41^n$, and the exact dual Bloch stable/unstable holonomies of TRACE1253. Put $K=1+10^{-62}$ and $R=\lfloor b_*N^K\rfloor$, with sufficiently large fixed $b_*$ in the **all-base** one-copy channel gap of 12cfb51d §4, equation (3). Write $s_l,u_l$ for the two real leaf increments corresponding to $l=s_lv_s-u_lv_u$, as in b1ea4272. All rectangle paths below use actual unwrapped real leaf lengths, and all their endpoint fibres agree on the torus.

Use the actual balanced one-adjoint bundle $\mathcal H_b=\operatorname{End}(E_b)$ with its physical Hilbert–Schmidt structure. Its rank is $D=N^2$. Normalize the HS norm on endomorphisms of this bundle by $D^{-1/2}$; denote it by $\|\cdot\|_{2,D}$. The flat fractional-Weyl translations are exactly commuting in this balanced representation. By e9a4ea26 §§3–4 its actual leaf generators are $A_s=D_s+K_s(b), A_u=D_u+K_u(b)$ with $\|K_i\|_{\rm op}\le C\tau$ and intrinsic modulus $C|x|\log(2/|x|)$ under short flat translation. Here $D_i$ are the commuting flat translation generators, not the physical dimension D. Its curvature is the actual distributional multiplication endomorphism
$$
 \mathcal C=[A_s,A_u]=i\partial_{v_s}K_u-i\partial_{v_u}K_s+[K_s,K_u]
$$
in local fractional charts. Derivatives are distributional. Define its $H^{-1}$ norm as the dual of the norm $(\|\phi\|_2^2+\|D_s\phi\|_2^2+\|D_u\phi\|_2^2)^{1/2}$ on sections of $\operatorname{End}(\mathcal H)$ (using the induced flat translations and the normalized matrix HS metric).

**Theorem.** There is a fixed nonzero integer anchor k and constants $c,c_0>0$ such that at every large tower level, uniformly for **every** base b, at least a fraction $c_0$ of the actual winding labels $l\in Q_R$ have a genuinely noncentral projective contractible rectangle with one real side of size at most $C_BR$ and the other one of the two fixed real side lengths $s_k,u_k$. Its projective normalized HS distance from scalars is at least c. This is actual curvature of the physical stable/unstable connection, not just a noncommuting loop at unspecified winding.

Let $K_i^{(\ell)}$ be the intrinsic flat mollification at scale $\ell$ by the fixed smooth normalized convolution of e9a4ea26 §3. Its smooth curvature is $\mathcal C^{(\ell)}=[D_s+K_s^{(\ell)},D_u+K_u^{(\ell)}]$. For every sufficiently small fixed $a>0$, set $\ell=a/(R\log(2R))$. Then
$$
 \|\mathcal C^{(\ell)}\|_{L^2(db;2,D)}\ge c/R,\qquad
 \|\mathcal C\|_{H^{-1}}\ge c_a/(R^2\log(2R)).                     \tag{1}
$$
In particular this proves a genuine inverse-polynomial lower bound for the actual native curvature **distribution norm**, not solely its qualitative nonvanishing. The first bound also holds at smaller scales, e.g. $\ell=N^{-K-2}$. These are norm lower bounds of the curvature as an endomorphism-valued distribution; they do not supply a lower bound of its action on every tensor vector or a uniform high-rank balanced gap.

## 1. One-copy gap and two exact rectangle decompositions

By TRACE1297 the actual structural law $\nu=h_*\mathrm{area}$ is not Haar and has full support. Choose fixed $k\ne0$ with $0<|m_k|<1$, $m_k=\int e(k\cdot x)d\nu(x)$. By TRACE1308 fixed-winding all-base HS symbol comparison and the uniform shifted mesh cell comparison, $\operatorname{tr}_N W_k(b)\to m_k$ uniformly in b (any common fixed-k phase tends to one). Thus its modulus is uniformly bounded away from 0 and 1. The actual all-base one-copy channel of 12cfb51d (3), with its dyadic interpolation and sufficiently large fixed box inflation, has $\|\Phi_b-\Pi\|_{2\to2}\le1/2$ on the ordinary HS traceless complement. Consequently for $Z=W_k(b)$,
$$
 \mathbb E_l\|W_l(b)ZW_l(b)^*-Z\|_{2,N}^2
       \ge 2(1-|\operatorname{tr}_N Z|^2)(1-1/2)\ge c_1>0 .
$$
Here the traceful part is fixed and its complement has squared norm $1-|\operatorname{tr}_N Z|^2$. For any unit scalar $p$, trace Cauchy–Schwarz gives
$$
 |1-p|\,|\operatorname{tr}_N Z|
         \le\|W_l ZW_l^*-pZ\|_{2,N}.
$$
Hence the mean squared projective defect $d_{\rm pr}(W_l W_k,W_k W_l)^2$, where $d_{\rm pr}(A,B)=\inf_{|p|=1}\|A-pB\|_{2,N}$, is bounded below by a fixed positive number, uniformly in b. This use of a nonzero trace anchor rules out a purely scalar commutator.

For clarity write $S_l=S_{s_l}(b)$, $U_l=U_{u_l}(b)$ and $b_l=P_s^B l\bmod1$. The actual same-leaf composition gives $W_{l+k}=S_l^*W_k(b+b_l)U_l$. Its projective difference from $W_k(b)W_l(b)$ is, after unitary multiplication, the projective difference between $W_k(b+b_l)S_l$ and $S_l W_k(b)$. Cancel the common last stable transport of length $-s_k$, using same-leaf composition also on the shifted base. Exactly the remaining two paths are
$$
 U_{u_k}(b+b_l)S_{s_l}(b)
      \quad\text{and}\quad S_{s_l}(b+b_k)U_{u_k}(b).
                                                                    \tag{2a}
$$
They are the opposite orders of the same stable-$s_l$, unstable-$u_k$ rectangle. The cancellation is exact: the alternative stable segment from the end of $U_{u_k}(b)$ has total real length $s_l-s_k$, equal to the concatenation of $s_l$ and $-s_k$.

Similarly the projective difference between $W_{l+k}$ and $W_lW_k$ is that between $W_k(b+b_l)U_l$ and $U_l W_k(b)$. Multiply on the left by the stable transport of length $s_k$ from $b+b_l$ and on the right by $U_{u_k}(b)^*$; use same-leaf unstable composition to exchange the two increments $u_l,u_k$. The resulting comparison, after restoring the common initial stable leg on the right, is between
$$
 U_{u_l}(b+b_k)S_{s_k}(b)
      \quad\text{and}\quad S_{s_k}(b+b_l)U_{u_l}(b).
                                                                    \tag{2b}
$$
Thus the two projective distances to $W_{l+k}$ are exactly the projective distances of these pairs of real paths with common source and target. No commutation of stable and unstable maps is assumed; only same-leaf composition is used. Each pair followed by the reverse of the other is a closed contractible rectangle on the real cover, hence also on the torus, even when its long side winds many times. Scalar Weyl changes of chart cannot alter the projective distance. This reasoning applies to signed lengths of either sign.

The projective triangle inequality bounds the loop commutator distance by the sum of the two rectangle distances. Therefore the sum of their squared projective distances has uniform positive mean over $l\in Q_R$. Each distance is at most 2, so a fixed fraction of l must have one of the two distances bounded below by a fixed constant. This proves the claimed pointwise-in-base assertion. On the adjoint bundle, the normalized HS distance of a rectangle circuit $C$ from the identity obeys
$$
 \|\operatorname{Ad}C-I\|_{2,D}^2=2(1-|\operatorname{tr}_N C|^2)
                  \ \ge\ 2(1-|\operatorname{tr}_N C|)
                  =d_{\rm pr}(C,I)^2.                             \tag{3}
$$
It follows that the mean over l and Haar base b of the sum of the squared adjoint rectangle distances is at least a fixed $c_2>0$. This proof does not infer a quantitative bound from exact group density.

## 2. Transfer to smooth actual generator curvature at a controlled scale

Mollify each Hermitian $K_i$ using the intrinsic flat translations on endomorphism sections (conjugation of the values in their actual fibres) and the smooth nonnegative normalized compactly supported product convolution of e9a4ea26. It preserves Hermitian values and smoothness in the actual charts. By its true uniform modulus,
$$
 \|K_i^{(\ell)}-K_i\|_\infty\le C\ell\log(2/\ell).
$$
The corresponding self-adjoint generators $D_i+K_i^{(\ell)}$ define true parallel transport along the real lines of a smooth connection on this same bundle: after the fixed flat chart translation the remaining finite-dimensional evolution is a Hermitian-matrix ODE. Unitary Duhamel for bounded difference of the two generators (or directly its one-dimensional relative ODE) bounds the operator-norm difference of transport on any real side of length t by $C|t|\ell\log(2/\ell)$. This is an operator-norm bound on each fibre transport, by the fibrewise ODE with uniform coefficients; it is not just an L² bound evaluated at a single point. Telescoping the four sides gives a uniform rectangle difference at most $CR\ell\log(2/\ell)$, since the non-anchor real sides in (2a)–(2b) are at most $C_BR$. For $\ell=a/(R\log(2R))$ and sufficiently small fixed a this is smaller than a fixed sufficiently small fraction of $\sqrt{c_2}$. Hence the smoothed rectangle circuits retain positive mean-square normalized HS distance from identity (use the reverse triangle inequality in the joint $L^2(l,b)$ norm). This also works for the smaller stipulated scale.

For a smooth connection the two-path rectangle defect at b has the elementary bound
$$
 \|\mathcal R^{(\ell)}_{s,u}(b)-I\|_{2,D}
   \le \int_0^{|s|}\int_0^{|u|}
     \|\mathcal C^{(\ell)}(b+\operatorname{sgn}(s)x v_s+
                              \operatorname{sgn}(u)y v_u)\|_{2,D}\,dy\,dx .              \tag{4}
$$
To verify this without assuming an Abelian Stokes formula, fix the unwrapped rectangle in the flat chart. Gauge by the unitary parallel transport along its vertical sides, taking the bottom row as reference. In this gauge the vertical connection coefficient is zero; differentiating the horizontal coefficient in the vertical direction gives (up to the fixed factor i) precisely the curvature conjugated by the same gauge, since the mixed differential commutator transforms by unitary conjugation. This identity follows by expanding the two commuting coordinate derivatives and differentiating the gauge unitary, a smooth finite-dimensional ODE calculation. Thus the difference of the horizontal coefficients at the top and bottom is bounded in normalized HS by the integral of the normalized HS curvature along that vertical coordinate. Comparing the two horizontal parallel products by unitary Duhamel along x proves (4). Both side signs merely reverse their parameterizations. The use of the unwrapped flat chart covers arbitrarily long paths; chart transitions are constant conjugations in the balanced representation, preserving all norms. The area in (4) is the leaf parameter rectangle, so fixed eigenvector normalization constants, if used, are harmless.

Taking $L^2(db)$ in (4), Minkowski and Haar translation invariance bound its norm by $|s u|\,\|\mathcal C^{(\ell)}\|_{L^2(2,D)}$. For each of (2a)–(2b) this product of real side lengths is at most $C_k R$. Their joint positive mean-square lower bound proved above therefore yields $\|\mathcal C^{(\ell)}\|_{L^2}\ge c/R$. This is the first assertion of (1). No pointwise uniform curvature bound in b or rank of its action on arbitrary X has been obtained.

## 3. From smooth curvature to the genuine distribution

Write $J_\ell$ for the same intrinsic convolution on endomorphism sections. It commutes with the two flat distributional derivatives because the flat translation group commutes. The only difference between $\mathcal C^{(\ell)}$ and $J_\ell\mathcal C$ is the commutator of the mean fields versus the mean commutator. If $K_i^x(b)$ denotes the flat transported value at $b-x$, the difference is
$$
 J_\ell[K_s,K_u]-[J_\ell K_s,J_\ell K_u]
   =\int \chi_\ell(x)[K_s^x-J_\ell K_s,K_u^x-J_\ell K_u]\,dx .
$$
This exact covariance identity follows by expanding the bracket and using total kernel mass one. By the uniform intrinsic modulus its operator norm is $O(\ell^2\log^2(2/\ell))=O(R^{-2})$, and so is its normalized HS $L^2$ norm. Therefore
$$
 \|J_\ell\mathcal C\|_{L^2(2,D)}\ge c/(2R)
$$
for large N, since the difference is lower order than $R^{-1}$. The distribution $\mathcal C$ is in the defined $H^{-1}$ space: its derivative terms are derivatives of bounded fields, and its bracket is bounded. For arbitrary $L^2$ test matrices $\phi$, the smooth convolution adjoint satisfies $\|J_\ell^*\phi\|_{H^1}\le C\ell^{-1}\|\phi\|_{L^2}$ by differentiating its two scalar compact kernels against the commuting flat translations. Duality gives $\|J_\ell\mathcal C\|_{L^2}\le C\ell^{-1}\|\mathcal C\|_{H^{-1}}$. The preceding lower bound implies the second assertion of (1).

**Scope.** This is quantitative nontriviality of the **actual native** adjoint connection curvature, derived from broad true winding loops and exact two-path relations, not from an arbitrary nonlinear comparison or transversely differentiating a merely log-Lipschitz field. In the bare problem the adjoint connection is flat, so such a bound would fail; the true nonzero-coupling all-base one-copy gap and nonzero structural Fourier anchor are essential inputs. It does not bound the curvature energy of a particular high-rank near-parallel section from e9a4ea26: an endomorphism-valued distribution can have large norm and still annihilate nontrivial vectors. In particular neither a uniform full balanced pairing gap nor a fixed-physical canonical BGS/Sine2 value follows. Direct scientific inputs: TRACE1253, TRACE1297, TRACE1308, 12cfb51d §4 all-base gap, and e9a4ea26 §§3–4 (the latter directly uses b1ea4272).
