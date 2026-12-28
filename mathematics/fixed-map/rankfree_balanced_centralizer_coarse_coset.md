# Rank-free native marked cancellation for arbitrary low-determinant toral centralizer blocks

**Registry:** BGS-TRACE-1916. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Ninth-wave candidate.** The previous actual sparse rank-free network and low-exponent coarse-coset theorems do not need a Laurent-polynomial sparsity bound for their unrestricted root scores. Moreover the genuine primitive distinct conclusion also needs no sparsity when all nonzero row blocks have small determinant: the hyperbolic unit action balances any integral centralizer block before the fused-pair comparison. This removes the prior fixed number of monomials and coefficient-size hypotheses, and removes the sparsity-dependent bound on the allowed physical \(\kappa\). It remains a theorem for marked affine root networks at the literal map, not the full unmarked factorial trace sum.

## 1. Statement and native inputs

Retain the literal W6 map, \(L=S^{-1}\), \(\lambda=3+2\sqrt2\), \(H=\log\lambda\), \(G_m=\ker(L^m-I:\mathbb T^2\to\mathbb T^2)\), positive macroscopic clock band \(a_0N\le m\le b_0N\le5N\), generic native W6 bounds \(\|f_m\|_2=O(1)\), \(\|\widehat f_m\|_\infty=O(N)\), \(|f_m(x)|\le C e^{- (H-\kappa)m/2}\), \(\kappa=3\cdot10^{10}\tau<H/2\), and the actual mixed bounded-order Hellinger energy law of TRACE1901/1904/1908. Root arrays are actual full-root or genuine primitive least-period restrictions, possibly conjugated and multiplied by any fixed character of their root group. Fourier transforms are unnormalized. All constants are for fixed map, positive band and fixed integers r,s≥1.

Let \(C\) be any \(r\times s\) block matrix whose entries \(C_{ij}\in M_2(\mathbb Z)\) commute with L. There is **no** sparsity, coefficient-size, date, global rank, or block-basis assumption; entries may be arbitrarily large integral centralizer blocks and vary deterministically with the complete clock tuple. Assume at least one entry \(D_j=C_{i(j),j}\) in each column is nondegenerate with
\[
                 \log|\det D_j|=o(N/\log(2N))                 \tag{1}
\]
uniformly over all choices and clock tuples. Choose the usual fine threshold \(T_N=\gamma N/\log(2N)\), sufficiently small fixed γ. Let I be the isolated slots in the corresponding gcd graph. Choose any deterministic \(F\subset I\) leaving a visible isolate if I is nonempty, and F empty if I empty. In the actual common carrier \(\Gamma=G_M^r\), \(M=\operatorname{lcm}m_j\), choose any subgroup \(K_0\) of exponent dividing R with \(\log R=o(N/\log(2N))\) uniformly, and put
\[
         K_{\mathrm{tot}}=K_0+\sum_{\ell\in F}C_\ell G_{m_\ell}.
\]
For any affine coset η+K_tot, denote its exact signed actual W6 score by S. Then, without any further condition on the other rows in each column,
\[
 \boxed{\quad N^{-s}\sum_{\mathbf m}|S(\mathbf m,\eta_{\mathbf m})|
   =O\left(\frac{(\log(2N))^{2s-2}}{N}\right).\quad}       \tag{2}
\]
The same bound holds on every exact genuine primitive orbit partition stratum, including all-distinct, if in addition **every nonzero row entry** satisfies (1) (with the row in place of D_j). This stronger row condition is needed for the distinct conclusion proved here. The given literal \(\kappa<H/2\) suffices for all row complexities; no \(K\kappa\) condition is used. Further deterministic finitely many exact affine homomorphism equalities are permitted by first Fourier-conditioning their indicators. Accessibility of exponentially many fine offsets is asserted only when the chosen coset has an admissible tuple, F nonempty and no additional equations restricting the hidden variables, as in TRACE1908. This theorem concerns each fixed finite order, not a growing-order or unrestricted union claim.

## 2. Unrestricted-root marked score: no polynomial complexity needed

The proof of TRACE1908 (low-exponent sparse/hidden-isolate quotient) in its unrestricted-root part uses only commutation of column blocks with L and the chosen nondegenerate determinant bound, not how the blocks are written. We recall the decisive steps to specify the generality. For a visible isolated slot j, multiply one affine row by the scalar R and all other original period annihilators; this kills every other column image, K_0, and every hidden contribution. On G_{m_j}, replace other periods by gcd periods through the integer polynomial Euclidean identities and commute D_j. The resulting affine fiber of a nonsingular integer matrix has cardinal at most
\[
 R^2|\det D_j|\prod_{u\ne j}|\det(L^{\gcd(m_u,m_j)}-I)|
       \le\exp(o(N/\log(2N))+H(s-1)T_N)=\exp(o(N)).
\]
The genuine pointwise modulus makes its restricted actual L1 and Fourier sup exponentially small, and quotient inversion is a probability mean over K_tot^⊥, so all other transforms can simply be bounded above by native O(N) caps. No matrix entry norm appears. On no-isolate tuples F is empty. Condition the uniform K_0^⊥ character on the complete restriction to the sum B_a of other actual component column images. Its pullback to slot j is the uniform extension fiber over \(C_j^{-1}(B_a+K_0)\); this follows by exact finite character extension and includes annihilation of the column kernel. Multiply the pullback relation by R and outside-component period annihilators; gcd replacement and the integer adjugate show every element order divides an integer at most \(\exp(\alpha_1N/\log(2N))\) for small γ, as above. Actual mixed-order Hellinger gives uniform O(1) conditional squared transform. Conditional Cauchy on two distinct slots per component, sup elsewhere, and successive measurable removal gives O(N^{s−2q}) for q components. Fine gcd forest count O(N^q(log(2N))^{2(s−q)}) finishes (2). All these steps use exact actual amplitudes and literal quotient; none uses Laurent support size or coefficient growth. In particular huge matrix entries themselves do not impair this proof when the chosen determinant is small.

## 3. Exact hyperbolic unit balancing of a row block

In the fixed real eigenframe of L, every commuting real matrix is diagonal. Because the characteristic polynomial \(x^2-6x+1\) of L is irreducible over \(\mathbb Q\), every rational commuting matrix is a rational linear combination of I and L. To see the latter, pick a nonzero rational vector v; v,Lv are independent (otherwise L would have a rational eigenvector). A commuting rational matrix is determined by its image on v, which is \(av+bLv\), and then its image on Lv is \(aLv+bL^2v\); the entire matrix is aI+bL. Its two real eigenvalues \(d_u=a+b\lambda,d_s=a+b\lambda^{-1}\) are algebraic conjugates. Hence if one vanishes so does the other and the matrix is zero. Every **nonzero** integral commuting matrix is nondegenerate. A large determinant is possible, but a singular nonzero block is not.

For any nonzero such D, multiplying by L^t changes its two eigenvalue moduli to \(|d_u|\lambda^t\), \(|d_s|\lambda^{-t}\) and preserves determinant and integral commutation. Choose an integer t at distance at most one from \((\log|d_s|-\log|d_u|)/(2H)\). Then the balanced matrix \(\widetilde D=DL^t\) has each eigenvalue modulus at most \(\lambda\sqrt{|\det D|}\). Thus
\[
    D=\widetilde D L^{-t},\qquad
    \max(|\widetilde d_u|,|\widetilde d_s|)
             \le\lambda\sqrt{|\det D|}.                 \tag{3}
\]
This is an exact algebraic change of factorization, not replacement of the actual row map or a numerical eigenbasis approximation. For a low-determinant row the two balanced eigenvalues have magnitude exp(o(N/log N)), uniformly, regardless of the possibly enormous original entries or t. It is the only substitute for largest-gap sparsity compression needed below.

## 4. Fused primitive pairs: shortest lag after balancing

The visible-isolate cases of primitive equality patterns were already handled by the same restriction on that original singleton (all isolated periods differ); all fused L1 sup caps remain bounded, and clock/lag costs polynomial at fixed s. For completeness consider F empty and perform exact primitive partition-lattice equality expansion. Any fused block of size at least 3 has exponentially small L1 by two-factor Cauchy and pointwise bounds; doublet amplitude g has counting \(\|g\|_2\le C e^{-(H-\kappa)m/2}\), and every fused doublet has L1=O(1). We now assume the stronger condition that **all nonzero entries** have small determinant.

For a nonzero fused pair vector map P:G_m→Γ, take any row whose map on G_m is nonzero. Its coefficient is \(D_a L^{\ell_a}+D_b L^{\ell_b}\); a zero term is allowed. Balance each nonzero D_a,D_b independently as in (3) and remove one common invertible L power. Reduce the relative exponent modulo m to \(d\) with \(|d|\le m/2\), permissible since L^m=I on G_m. The resulting row has the same kernel on G_m up to the common automorphism and is represented by
\[
                       B=\widetilde D_a+\widetilde D_b L^d.
\]
It is nonzero as an actual map, so in particular B is a nonzero integral centralizer matrix and is nondegenerate by §3. With \(U=\lambda\max(\sqrt{|\det D_a|},\sqrt{|\det D_b|})\) for the nonzero terms, its two eigenvalues satisfy
\[
 |B_u|\le U(1+\lambda^d),\quad
 |B_s|\le U(1+\lambda^{-d}),\quad
 |\det B|\le4U^2\lambda^{|d|}
          \le \exp(Hm/2+o(N/\log(2N))).                    \tag{4}
\]
The one-term case is even simpler. Consequently \(|\ker P|\le\exp(Hm/2+o(N/\log(2N)))\) by the exact toral kernel size, independently of support count or original coefficient magnitude.

For the quotient map \(\bar P:G_m\to\Gamma/K_0\) (F empty), \(|\ker\bar P|=|\ker P||K_0\cap\operatorname{im}P|\le |\ker P|R^{2r}\) because K_0 consists of R-torsion in the 2r-dimensional torus. Thus normalized quotient-character pullback and Plancherel/Cauchy give
\[
 \mathbb E_{K_0^\perp}|\widehat g(\gamma\circ P)|
 \le\sqrt{|\ker\bar P|}\|g\|_2
 \le C\exp\left[-(H/4-\kappa/2)m+o(N/\log(2N))\right].       \tag{5}
\]
This is exponentially small under the literal fixed \(\kappa<H/2\). It remains true with fixed character shifts by the same absolute L2 bound; all other singleton or merged amplitudes use sup bounds and polynomially many clocks and lags are harmless. If one also wants this pair estimate when F nonempty, the hidden-intersection argument of TRACE1908 multiplies by R and all other period annihilators in a nondegenerate chosen hidden row, giving at most \(\exp(O(N/\log(2N)))\) representing hidden tuples; the same additional index margin in (5) remains small. The simpler visible-isolate argument already handles these tuples.

If a pair's entire fused column vanishes on G_m, at most one residue lag works: two different lags would imply \(D_j(L^d-I)\) kills G_m in a nondegenerate chosen row of the shifted slot, after removing a common invertible L power, with 0<|d|≤m/2. Its determinant is ≤\(\exp(Hm/2+o(N/\log N))<|G_m|\) for all sufficiently large m, impossible. Each such pair yields bounded L1 and no constraint left in the original equation. With p zero fused doublets and u=s−2p remaining singleton columns, the paired periods cost O(N^p) and no lag multiplicity. Intersect η+K_0 with the residual carrier Γ′: empty intersection gives zero; otherwise it is η′+(K_0∩Γ′), exponent still divides R. Remaining singleton cells retain the original one-row hypothesis, so apply §2 uniformly over fixed removed clocks/extra character factors, and gain N^{-p} for their normalized pair contributions. With u=0 use the bounded pairs directly (p≥1). Finite Möbius inversion gives every primitive exact equality stratum, including all distinct. There is no assumption that full-root imprimitive labels have unique geometric reroots.

## 5. Boundaries

The theorem replaces fixed Laurent sparsity and coefficient-size conditions by intrinsic commuting integral row determinant controls. No global rank, basis, support count, or bound on the huge hyperbolic unit powers is required. The unrestricted score requires only one suitable nondegenerate row per column; the richer primitive distinct assertion uses all nonzero rows suitable, because an arbitrary high-determinant fused row cannot be controlled by the shortest-lag argument alone. The visible-isolate and low-exponent quotient rules remain essential in this proof. The accessible hidden-image size bound is now |G_m|/|det D_j|≥exp(Hm−o(N/log N)) for one chosen hidden slot, with primitive root count of same exponential scale; no assertion when coset has no feasible hidden assignment or hidden variables restricted by extra equations. These are exact selected native affine networks, not general unmarked terms, so no pinned canonical scalar, all-order unmarked factorial trace, or weak Sine₂ theorem is claimed.
