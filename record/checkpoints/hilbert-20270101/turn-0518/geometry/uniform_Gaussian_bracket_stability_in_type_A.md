# A dimension-free inverse for Gaussian bracket defects on the compact Lie algebra of type A

Let $L_d$ be the real space of traceless Hermitian $d$-by-$d$ matrices, $d\ge3$, $n=d^2-1$, with $\langle X,Y\rangle=\operatorname{tr}_d(XY)$ (normalized trace) and bracket $b(X,Y)=i[X,Y]$. Write $\|S\|_{2,n}^2=\operatorname{Tr}(S^*S)/n$ for maps on $L_d$. Independently draw centered real Gaussians $X,Y$ of covariance $I_L/n$. For every real orthogonal $T:L_d\to L_d$, put
$$D(T)=\mathbb E\|T b(X,Y)-b(TX,TY)\|_{2,d}^2.$$
There is an absolute constant $C$ such that
$$\min_{u\in U(d),\,s\in\{0,1\}}\|T-\mathrm{Ad}_u\circ\vartheta^s\|_{2,n}^2\le C D(T),\qquad \vartheta(X)=-X^{\mathsf T}.\tag{1}$$
There is **no factor of $d$** in (1). Input errors are averaged squared bracket errors, not operator-norm errors for each bracket pair. The conclusion recovers a genuine automorphism. The Gaussian tests are mathematical probe variables and do not replace any deterministic gate or curvature by a Gaussian. We also obtain a physical reconstruction from Grassmann near-invariance of an irreducibly represented type-A Lie subspace, without an a priori physical compact-neighborhood hypothesis (§4).

## 1. Extract the symmetric cubic without a dimension loss

For Haar $U\in SU(d)$ choose a conjugation-equivariant traceless Hermitian logarithm $H$ a.s., $e^{iH}=U$, $\|H\|_{op}\le3\pi$. Indeed take the principal eigenangles; if their sum is $2\pi k>0$ subtract $2\pi$ from the $k$ largest, and for $k<0$ add it to the $-k$ smallest. Haar-a.s. the spectrum is simple. By conjugation invariance and irreducibility of the real adjoint of the simple Lie algebra, $\mathbb E|H\rangle\langle H|\le 9\pi^2 I_L/n$. For $B_H Y=b(H,Y)$ a skew endomorphism, the definition of $D$ consequently gives
$$\mathbb E_U\|T B_H T^*-B_{TH}\|_{2,n}^2\le 9\pi^2D(T).$$
Integrating the derivative of the product of exponentials, left/right by orthogonals, yields the same bound for $TU_{ad}T^*-V_{ad}$ with $U_{ad}=\mathrm{Ad}_U$ and $V=e^{iTH}$. In particular the comparison $V$ is a genuine inner automorphism even though $U\mapsto V$ need not be a homomorphism.

In $\operatorname{Sym}^3(L_d)$, the real invariant subspace of the full inner group is a **single line**: by the spectral theorem every invariant cubic polynomial is determined by a symmetric cubic on eigenvalues of sum zero, hence is proportional to $\operatorname{tr}_d X^3$, which is nonzero for $d\ge3$. Polarize to identify the symmetric tensor. Let $F$ be either unit vector spanning that line. Every one-leg reduced density of $F$ is $I_L/n$, since it commutes with the inner group. On a three-tensor with these flat marginals, two product actions $S^{\otimes3},S'^{\otimes3}$ of orthogonals differ in norm by at most $3\|S-S'\|_{2,n}$: telescope on the three legs, stripping unchanged factors by unitarity, and use the flat marginal in the changed slot. Since $V_{ad}^{\otimes3}F=F$, Haar integration for $U$ implies
$$2\|(I-P_{\mathbb RF})(T^*)^{\otimes3}F\|^2
=\mathbb E_U\|(U_{ad}^{\otimes3}-I)(T^*)^{\otimes3}F\|^2\le C D(T).$$
Thus the latter unit real tensor is within squared distance $CD(T)$ of $F$ or $-F$.

Let $a_0(X,Y)=XY+YX-2\operatorname{tr}_d(XY)I$. Its fully symmetric trilinear array is proportional to $F$. Its Gaussian squared output is exactly $2-6/n$: $\mathbb EX^2=I$, $\mathbb E XZX=(d^2\operatorname{tr}_d Z I-Z)/n$, $\mathbb E(\operatorname{tr}_d XY)^2=1/n$. The Gaussian contraction computes exactly the squared tensor Frobenius distance divided by $n^2$. Multiplying the preceding unit-tensor bound by $2-6/n$ therefore gives
$$\mathbb E\|T a_0(X,Y)-s\,a_0(TX,TY)\|_{2,d}^2\le CD(T),\qquad s\in\{1,-1\}.\tag{2}$$
For $s=-1$ replace $T$ by $\vartheta T$: $\vartheta$ preserves $b$, reverses $a_0$, and is orthogonal. We may assume the plus sign in (2).

## 2. Recover the genuine matrix multiplication

Extend $T$ by fixing $I$, then complex-linearly to the full $M_d$ as a Hilbert-space unitary $S$. Its restriction to Hermitians preserves the trace inner product and scalar. Therefore (2) also bounds the full anticommutator error on traceless Hermitians: their scalar output is exactly matched. Combining with the bracket gives multiplication error $O(D(T))$ in squared mean. Scalar input directions have exactly zero multiplicative error. Splitting independent normalized Ginibre matrices into Hermitian real and imaginary parts now yields
$$\mathbb E_{Z,W}\|S(ZW)-(SZ)(SW)\|_{2,d}^2\le CD(T),\tag{3}$$
where $Z,W$ are independent isotropic complex Gaussian in $M_d$, $\mathbb E\|Z\|_{2,d}^2=1$, $\mathbb E ZZ^*=\mathbb E Z^*Z=I$. Indeed each independent real-part pair or imaginary-part pair from the different variables is an isotropic Gaussian pair on full Hermitians up to a bounded common scale; discard scalar directions and apply the Hermitian bound. No claim about the multiplication error on adversarially chosen inputs is needed.

## 3. Round an approximate left-action normalizer in operator space

Left multiplication $A\mapsto L_A$ on the $d^2$-dimensional matrix Hilbert space is a normalized-HS isometric embedding. Equation (3) is
$$\mathbb E_Z\|S L_Z S^* - L_{SZ}\|_{2,d^2}^2\le CD(T);$$
test on the independent isotropic vector $SW$. Thus the left factor $L(M_d)=M_d\otimes I_d$ in the vectorized physical matrix space has normalized squared Grassmann leakage at most $CD(T)$ under $S$. We recall the elementary one-factor inverse. For a unitary $S$ on $\mathbb C^d\otimes\mathbb C^t$, reshape its unit vector $S/\sqrt{dt}$ by grouping the two $d$-indices and the two $t$-indices. If $\lambda_a$ are its squared Schmidt coefficients, the overlap of the transported left-factor projection with itself divided by $d^2$ equals $\sum_a\lambda_a^2$ (expand in the units $e_{ij}\otimes I_t/\sqrt t$; the resulting sum is precisely squared Gram purity). The best one-product operator approximation to $S$ therefore has normalized squared HS error $1-\lambda_{\max}\le1-\sum_a\lambda_a^2$. Its polar unitaries can be taken as a product, including on kernels, and yield a unitary product within at most twice its unsquared error by nearest-unitary optimality. This is the single-block case of the exact matrix-unit identity in the companion `native_survivor_tangent_excludes_all_associative_plateaux.md`, SHA `fc04716234b98d30b2beda7d93435885e5f8fd16cdd7e238f4b06be823c2e9c7`.

Consequently $S$ is within squared operator-space normalized HS distance $CD(T)$ of $Q(Z)=uZv$ for unitaries $u,v$. It matters that the near-unitary phase cannot be left uncontrolled. The product $ZW$ is isotropic in second moment, with $\mathbb E\|ZW\|_{2,d}^2=1$, by independent left/right unitary invariance. Hence $\mathbb E\|(S-Q)(ZW)\|_{2,d}^2\le CD(T)$. Similarly
$$\mathbb E\|(SZ)(SW)-(QZ)(QW)\|_{2,d}^2\le CD(T)$$
by replacing one factor at a time; the other independent factor is Ginibre (both $S,Q$ are complex Hilbert-unitaries). Inserting in (3) gives
$$\|I-vu\|_{2,d}^2=\mathbb E\|Z(I-vu)W\|_{2,d}^2\le CD(T).$$
Thus $S$ is within squared distance $CD(T)$ of $Z\mapsto uZu^*$. Restriction to real traceless Hermitians changes the normalized bound by at most $d^2/(d^2-1)$, using a Hermitian orthonormal basis for the complex matrix space. Restore $\vartheta$ in the negative case; it normalizes inner automorphisms. This proves (1).

## 4. Physical reconstruction for irreducible type A

Let $\rho:SU(d)\to U(N)$ be any nontrivial continuous irreducible representation, and let $\pi:L_d\to M_N{}_{sa}$ be its Hermitian infinitesimal action, $\rho(e^{iX})=e^{i\pi X}$, $b(\pi X,\pi Y)=\pi b(X,Y)$. Its Hilbert form has scale $c^2>0$: $\|\pi X\|_{2,N}=c\|X\|_{2,d}$ by adjoint irreducibility. Put $P$ for the physical HS projection onto $\pi L_d$. Then for every actual $g\in U(N)$ with Grassmann leakage $y=\|(I-P)\mathrm{Ad}_g P\|_F^2/n$,
$$\operatorname{dist}_{2,N}^2\big(g,\mathcal N_{U(N)}(\rho(SU(d)))\big)\le C c^2(1+c^2)y.\tag{4}$$
If the pointwise right side is large the bound is vacuous with an enlarged absolute constant. If $c$ is bounded, this is a dimension-free linear squared-error recovery of a **physical** group normalizer from a Lie-subspace measurement.

Indeed the identification $X\mapsto Z_X=\pi X/c$ is isometric and $\mathbb E Z_X^2=I$ by irreducibility and trace. The real orthogonal polar $T$ of $P\mathrm{Ad}_g|_P$ yields $\mathbb E\|g Z_Xg^*-Z_{TX}\|_{2,N}^2\le2y$ since each compression singular value $s\in[0,1]$ obeys $(1-s)^2\le1-s^2$. Both unprojected and rounded Gaussian samples have the same unit second moment. By independently drawing $X,Y$, replacing a factor at a time in each product shows
$$\mathbb E\|b(gZ_Xg^*,gZ_Yg^*)-b(Z_{TX},Z_{TY})\|_{2,N}^2\le Cy.$$
Here $b(Z_X,Z_Y)=Z_{b(X,Y)}/c$; the covariance of $b(X,Y)$ is isotropic by adjoint irreducibility and its squared mass is $2+2/n$. Applying the polar estimate also to this last vector gives $D(T)\le C(1+c^2)y$. Equation (1) now supplies a genuine inner or outer automorphism $\theta$ with
$$\mathbb E_X\|g\pi Xg^*-\pi(\theta X)\|_{2,N}^2\le C c^2(1+c^2)y.$$
The same holds up to $9\pi^2$ for the bounded traceless Haar logarithm in §1. Integrate the Duhamel error of the two physical exponentials to find
$$\mathbb E_U\|g\rho(U)g^*-\rho(\Theta U)\|_{2,N}^2\le Cc^2(1+c^2)y,$$
where $\Theta$ is the genuine group automorphism exponentiating $\theta$ (outer action is complex conjugation). Haar-averaging the isometric action $g\mapsto\rho(\Theta U)g\rho(U)^*$ is the orthogonal projection onto its intertwiner space, and the displayed left side is twice squared distance to that space. If the error is small this space is nonzero; by Schur it is one-dimensional and spanned by a unitary implementing $\Theta$. Its nearest scalar-phase unitary lies at at most twice the unsquared distance to the span. Otherwise (4) follows from the trivial squared-distance bound four. This proves (4). It does not assert analogous fixed-constant stability for all simple Lie types, arbitrary reducible representations, unknown non-Lie tangent spaces, or arbitrary approximate brackets without the orthogonal hypothesis.
