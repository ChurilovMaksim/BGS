# Uniform Wiener holonomy readouts and exact spectral transport to the Bloch section bundle

**Registry:** BGS-TRACE-1256.

## Part I: Uniform anisotropic Fourier-Wiener control of native dual holonomy readouts

**Theorem.** The actual unitary dual Bloch stable/unstable holonomies \(S_l,U_l\) and loops \(W_l=S_l^*U_l\) of native_dual_bloch_holonomy_cross_spectral_multiplicity have uniformly summable vector-valued Fourier coefficients in the *global centered Weyl coordinates*, with explicit control of finite holonomy tails. Combine with the complete uniform all-twist marked Weyl Gram of native_uniform_marked_weyl_cross_gram_all_bloch to bound averaged physical marked trace errors with **no N-factor loss** at \(m\ge N\). The key is that one stable holonomy increment has only one expanding base Fourier direction, so its \(O(\tau |l|\lambda^{-j})\) amplitude beats its Fourier Wiener entropy \(O(\lambda^{j/2})\). This is a quantitative improvement over the earlier fixed-N marked transfer with arbitrary resolvent constants. Not a uniform lower frame bound for \(N^2\) independent holonomies or a fixed zero-twist evaluation.

### 1. Physical fractional chart, globally normalized holonomies

Use the exact fractional Weyl chart \(T_b:E_\xi\to E_{\xi+b}\) and bare twist map \(B=S^T\) from the dual holonomy note. In the unwrapped real lift of ξ the local one-step matrix is
\[
   V_{\rm loc}(\xi)=T_{-B\xi} V T_\xi
                   =(T_{-B\xi}K T_{B\xi})\mu_L .
\]
No arbitrary basis interpolation is used. For each fixed finite derivative order r, this function has uniform derivative bounds in all real ξ and odd N; every derivative of positive order is \(O_r(\tau)\). Indeed the translated finite Fourier Hamiltonian coefficient phases have derivatives carrying a factor \(1/N\) per order, uniformly all real ξ. The kick is the unitary exponential at real parameters of \(iN\tau A(\xi)\). Repeated exact Duhamel differentiation inserts derivatives of \(N\tau A\), bounded in order j≥1 by \(C_j\tau N^{1-j}\), between unitary factors. The finitely many product terms thus give uniform \(C_r\tau\) for positive order (fixed literal \(\tau<1\)). In particular every derivative difference \(V_{\rm loc}(\xi+b)-V_{\rm loc}(\xi)\), including order zero, has bound \(C_r\tau |b|\) by one more derivative. The inverse matrix enjoys the same bounds by adjoint unitarity. All derivative statements are on unwrapped local fractional matrices, not on arbitrary global scalar phases of a chosen section.

For \(l\in\mathbb Z^2\) take real stable lift \(b_s=P_s^B l\), unstable lift \(b_u=-P_u^B l=b_s-l\). The exact holonomies map from \(\xi\) to the same fibre \(\xi+b_s\bmod1=\xi+b_u\bmod1\). Define normalized endomorphisms
\[
 A_s(\xi)=T_{-b_s}S_l(\xi),\qquad A_u(\xi)=T_{-b_u}U_l(\xi).
\]
They are globally defined unitary endomorphisms of each Eξ. Their finite approximants \(A_s^{[j]},A_u^{[j]}\), j≥0, start at I. Write
\[
  P_j(\xi)=V_{\rm loc}(B^{j-1}\xi)\cdots V_{\rm loc}(\xi).
\]
In the fractional chart of ξ the stable normalized approximant is exactly \(P_j(\xi+b_s)^* P_j(\xi)\). To check scalar cancellation, the unwrapped actual finite products are \(T_{B^j\xi}P_j(\xi)T_{-\xi}\) and the analogous shifted formula. In the finite stable comparison their middle triple Weyl product
\[
 T_{-B^j(\xi+b_s)}T_{B^j b_s}T_{B^j\xi}
\]
is a scalar determined by \(\omega(b_s,\xi)\) by the Weyl law and B's symplecticity; the initial normalized triple \(T_{-\xi}T_{-b_s}T_{\xi+b_s}\) is precisely its inverse. Thus the stated product has no residual ξ-dependent phase. Backward products with the inverse \(B^{-1}\) and inverse local unitary similarly give \(A_u^{[j]}\). This argument includes j=0 (both are I). The limiting definitions agree with the earlier physical holonomies by unitary geometric tails.

Set \(E_j^s=A_s^{[j+1]}-A_s^{[j]}\). In the fractional chart the exact increment is
\[
  E_j^s(\xi)=
      P_j(\xi+b_s)^*
      [V_{\rm loc}(B^j(\xi+b_s))^*V_{\rm loc}(B^j\xi)-I]\,
      P_j(\xi).
                                                               \tag{1}
\]
Use stable/unstable base directions \(e_s,e_u\) of B, fixed real unit vectors. For any fixed nonnegative derivative orders a,b, the fractional matrix satisfies
\[
  \|\partial_s^a\partial_u^b E_j^s(\xi)\|_{\rm op}
           \le C_{a,b}\,\tau |l|\lambda^{-j}\lambda^{b j}.
                                                               \tag{2}
\]
To verify the mixed derivative bound: a positive directional derivative of a product \(P_j\) is the sum over insertion dates; repeated derivatives bound by fixed constants times \((\sum_{i<j}\lambda^{-i})^a(\sum_{i<j}\lambda^i)^b\), by Leibniz, unitarity of its undifferentiated factors, and the uniform bounds of the one-step derivatives. Thus this costs at most \(C_{a,b}\lambda^{b j}\), without a separate power of j. For the middle difference in (1), factor it as \([V(\cdot+b_j)^*-V(\cdot)^*]V(\cdot)\), \(b_j=B^j b_s\). Derivatives of the bracket of every fixed order cost at most \(C_{a,b}\tau |l|\lambda^{-j}\) before composition with \(B^j\). Directional derivatives after composition add \(\lambda^{-aj}\lambda^{bj}\), of which we may discard the stable saving. Combining all terms proves (2). The same argument for the backward product gives
\[
  \|\partial_s^a\partial_u^b E_k^u(\xi)\|_{\rm op}
           \le C_{a,b}\,\tau |l|\lambda^{-k}\lambda^{a k}.
                                                               \tag{3}
\]
These are literal fixed-\(\tau\) physical matrix estimates. The constants depend only on derivative orders and fixed map, not N,j,k,l,ξ. For large |l| the bounds may exceed the trivial unitary ones; this is harmless.

### 2. Global Weyl coefficient-vector Fourier algebra

Let \(\mathcal R_N\) be the centered residue representatives. For any globally defined endomorphism field E, let
\[
 c_E(\xi)_a=N^{-1}\operatorname{Tr}((V_a^\xi)^*E(\xi)),
       \quad a\in\mathcal R_N,\qquad
 \|c_E\|_{\mathcal W}=\sum_{r\in\mathbb Z^2}\|\widehat c_E(r)\|_{\ell^2(\mathcal R_N)}.
                                                               \tag{4}
\]
Here \(V_a^\xi\) is the global physical Weyl family, and Fourier coefficient is in the ordinary twist torus variable ξ. It is a genuine periodic vector function, irrespective of nontrivial bundle charts, because both the endomorphism and the Weyl field are physical global maps. The normalized HS Parseval norm is \(\|c_E(\xi)\|_{\ell^2}=N^{-1/2}\|E(\xi)\|_{\rm HS}\le\|E(\xi)\|_{\rm op}\).

In the fractional chart, \(T_{-\xi} V_a^\xi T_\xi\) is \(V_a^0\) times a scalar character phase with linear coefficient of size \(O(|a|/N)\le C\) on centered reps, by exact Weyl multiplication. Thus derivative bounds for any fixed orders of a global coefficient vector \(c_E\), in \(\ell^2\), follow from the corresponding op derivative bounds for E's fractional matrix, plus lower orders, by matrix Parseval and the uniform bound on these phase derivatives. This handles transitions without treating the coordinate scalar phases as one global algebra identification. The finite approximants and their increments of §1 are global endomorphisms, so (2),(3) give such periodic coefficient-vector derivative bounds. For a non-centered integer Weyl index \(l=a+Nq\), the physical \(V_l^\xi\) is a fixed scalar times an integer base character \(e(\pm q\cdot\xi)V_a^\xi\) by the same Weyl deck rule; multiplication by this integer character is an exact reindexing in (4), preserving the norm.

The elementary anisotropic coefficient-vector estimate used here is: if a smooth periodic vector \(f\) satisfies
\[
 \|\partial_s^a\partial_u^b f\|_{L^2(\ell^2)}
           \le C_0 \epsilon L_s^a L_u^b,\quad 0\le a,b\le1,\quad
                         L_s,L_u\ge1 ,
\]
then
\[
                       \|f\|_{\mathcal W}
                         \le C C_0\epsilon (L_s L_u)^{1/2}.  \tag{5}
\]
Proof: apply Cauchy–Schwarz over r with weights
\((1+|r\cdot e_s/L_s|^2)(1+|r\cdot e_u/L_u|^2)\), absorbing \(2\pi\) factors. Weighted square sum of Fourier vector norms is controlled by the four derivative Parseval norms. The sum of reciprocal weights is ≤\(C L_sL_u\): these directions form one fixed real invertible coordinate system; on each unit lattice square the reciprocal weights differ from their center value by bounded ratios since \(L_s,L_u\ge1\), and their integral on the plane in adapted dual coordinates equals a constant times \(L_sL_u\). This proof is dimension-independent in the vector value space.

Use (2) for E_j^s with \(L_s=1,L_u=\lambda^j\), and (3) with reversed scales. It follows
\[
             \|c_{E_j^s}\|_{\mathcal W}
                     \le C\tau|l|\lambda^{-j/2},\qquad
             \|c_{E_k^u}\|_{\mathcal W}
                     \le C\tau|l|\lambda^{-k/2}.            \tag{6}
\]
The infinite series converge in this vector-valued Fourier algebra, not only in sup operator norm.

### 3. Actual loop expansion and uniform holonomy tail

By exact multiplication of the two real target Weyls,
\[
          W_l=(A_s)^* T_{-b_s} T_{b_u} A_u
                       =\gamma_l (A_s)^* V_l^\xi A_u ,
                                                               \tag{7}
\]
where \(|\gamma_l|=1\) is the fixed Weyl scalar (orientation can consistently relabel l by its negative; in the stated T_b convention \(T_{-l}=V_l\)). Separate the possible integer base character of \(V_l\) as explained above, leaving its centered Weyl factor. Expand \(A_s=I+\sum_j E_j^s\), \(A_u=I+\sum_k E_k^u\) in (7). The single-increment products with the centered Weyl obey the same estimates as (6) by derivative product bounds. For a double-increment term \((E_j^s)^* V_a^\xi E_k^u\) use (2),(3) and the bounded centered Weyl phase derivatives in the fractional chart. Its vector derivative norms are bounded by
\[
 C\,(\tau|l|)^2\lambda^{-j-k}\lambda^{a k+b j},
                                \quad 0\le a,b\le1 .
\]
Here we used the op derivative estimate for the product before converting to normalized HS and coefficients. Thus (5) costs the factor \(\lambda^{(j+k)/2}\) and bounds the term's Wiener norm by \(C(\tau|l|)^2\lambda^{-(j+k)/2}\). This argument avoids falsely asserting a product-algebra bound for the vector \(\ell^2\) Wiener norm. Summing the two one-series and the double series proves exact global bounds
\[
 \begin{split}
 \|c_{W_l-\gamma_l V_l}\|_{\mathcal W}
                 &\le C\tau|l|(1+\tau|l|),\\
 \|c_{W_l}\|_{\mathcal W}&\le 1+C\tau|l|(1+\tau|l|),\\
 \|c_{W_l-W_l^{[J]}}\|_{\mathcal W}
                 &\le C\tau|l|(1+\tau|l|)\lambda^{-J/2}.
                                                               \tag{8}
 \end{split}
\]
Here \(W_l^{[J]}=\gamma_l(A_s^{[J]})^* V_l A_u^{[J]}\) is the exact finite stable/unstable-loop approximant. All constants independent of large odd N and l,J; for very large l the polynomial bound may be much weaker than a bounded trace estimate, as expected. Infinite expansions agree with the unitary loop by sup convergence; their coefficient series agree in \(\mathcal W\) by the established absolute summability. No analyticity of infinite holonomies is assumed.

### 4. Uniform actual all-twist averaged mark readout without an N-factor loss

The uniform complete Weyl cross Gram theorem in native_uniform_marked_weyl_cross_gram_all_bloch gives, for every coefficient vector b (depending arbitrarily on N but constant in ξ),
\[
 \left(D_m^{-1}\sum_{\xi\in\operatorname{Fix}B^m}
       \left|\sum_{a\in\mathcal R_N}
               b_a\operatorname{Tr}(V_a^\xi U_{\xi,m})\right|^2
                                      \right)^{1/2}
       \le (1+\epsilon_{N,m})^{1/2}\|b\|_{\ell^2},
                                                               \tag{9}
\]
where \(\epsilon_{N,m}\le C N^2\exp(.1N-.14(m-1))\) decays exponentially uniformly at \(m\ge N\). For any globally defined endomorphism field E with \(c_E\in\mathcal W\), use its uniformly convergent coefficient Fourier expansion and Minkowski in the finite twist probability. For each Fourier mode \(r\), the common scalar \(e(r\cdot\xi)\) has modulus one and disappears in its \(L^2\) norm; then apply (9) to the constant coefficient vector \(\widehat c_E(r)\) and sum the norms. This yields the useful actual estimate
\[
  \boxed{\quad
     \left(D_m^{-1}\sum_\xi|\operatorname{Tr}(E(\xi)U_{\xi,m})|^2
                              \right)^{1/2}
              \le (1+\epsilon_{N,m})^{1/2}\|c_E\|_{\mathcal W},
                         \qquad m\ge N. \quad}             \tag{10}
\]
In particular the averaged physical trace difference on replacing the infinite dual holonomy mark by its finite J approximant is bounded by \(C\tau |l|(1+\tau|l|)\lambda^{-J/2}\) uniformly in this band, by (8). This has **no prefactor N**. It is stronger than the elementary op-norm holonomy tail times N trace error, and also bounds the full loop's averaged trace by \(C(1+\tau|l|)^2\). The averaged difference of its trace readout from the physical bare Weyl readout \(\gamma_lV_l\) is bounded by \(C\tau|l|(1+\tau|l|)\). The same applies to products of two readouts by Cauchy–Schwarz and (10), with explicit norm factors.

For example, for a set \(\mathcal A\subset\mathcal R_N\) of |l|≤R, \(\tau R\le1\), combine (9) and the first line of (8) by Cauchy/Minkowski over l. For every coefficient vector on \(\mathcal A\),
\[
 \left\|\sum_{l\in\mathcal A} b_l
        \big(\operatorname{Tr}(W_l U_{\xi,m})
             -\gamma_l\operatorname{Tr}(V_l^\xi U_{\xi,m})\big)
                              \right\|_{2,\rm twists}
                  \le C\tau R\sqrt{|\mathcal A|}\,\|b\|_2 .
\]
Thus there is a strict uniform near-isometry for such actual low-winding holonomy readouts whenever \(C\tau R\sqrt{|\mathcal A|}\ll1\), for example fixed sufficiently small \(\tau R^2\) in a two-dimensional box. This is an all-twist frame for low-winding physical holonomies on the true Heisenberg band, not a lower bound for an N² basis at every individual ξ.

Equation (10) controls average marked *errors* and provides a quantitative mechanism for replacing an infinite holonomy by a finite product with J depending on N without the naive N-factor penalty. It does not itself show convergence of the marked average to the Haar integral of its scalar projection for every field E uniformly at \(m\sim N\), since that stronger equality needs **weighted** Weyl Gram for nonzero scalar Fourier modes, not only (9). Nor does an all-twist average estimate the fixed zero-twist fibre. The aggregate seam/operator and full canonical problem remain open.



### 5. Uniform exponential-window Fourier tails and near-balanced localized holonomy cross Gram

Combine the already audited §§4–6 of native_uniform_marked_weyl_cross_gram_all_bloch, especially the **common-aperture** projected covariance before Fourier extraction, rather than summing pointwise Fourier errors over an exponential set.

First, the estimates of §§1–3 above give a useful quantitative Fourier tail. For \(|l|\) polynomially bounded in N and \(R\) larger than twice the integer base-frequency shift for \(V_l\),
\[
 \sum_{|r|>R}\|\widehat c_{W_l}(r)\|_{\ell^2}
                     \le C\tau |l|(1+\tau|l|)R^{-1/2}.     \tag{11}
\]
In detail the anisotropic derivative proof of (5) works with additional orders: multiplying its square weights by extra powers of \(1+|r\cdot e_s/L_s|^2+|r\cdot e_u/L_u|^2\), controlled by finitely many higher derivatives, gives for the tail a factor \(\min(1,(L/R)^s)\) for any fixed positive integer s, \(L=\max(L_s,L_u)\). Indeed on \(|r|>R\) the extra weight is at least a fixed multiple of \((R/L)^{2s}\), and the original reciprocal weights still have summable lattice total. All derivative orders in (2),(3) were established uniformly. For a single stable increment this bounds the tail by \(C\tau|l|\lambda^{-j/2}\min(1,(\lambda^j/R)^s)\), and analogously unstable; summing over j below and above \(\log_\lambda R\) with \(s>1/2\) gives \(C\tau |l|R^{-1/2}\). A double term has bound \(C(\tau|l|)^2\lambda^{-(j+k)/2}\min(1,(\lambda^{\max(j,k)}/R)^s)\); group by \(\max(j,k)\) and sum the other geometric index to get the second contribution in (11). For a non-centered \(V_l\), an integer frequency translation by q of size \(O(|l|/N+1)\) preserves the same estimate at \(R/2\) when \(R>2|q|\). The bare term itself has no tail there. This proves (11); finite constants absorb the norm convention. In particular truncating global coefficient Fourier series at \(R=e^{cN}\) costs exponentially little uniformly for every polynomial-size winding library. This is stronger than the finite holonomy product tail alone.

We can now obtain the following **localized, matrix-marked, genuinely uniform version of the dual cross spectral density**, for polynomial winding indices. Fix \(A,D>0\). Uniformly \(N\le m\le2N\), there is \(K=K(A,D)\) such that, with positive product Fejér kernel \(\mathcal K\) of degree \(q=\lfloor\lambda^{m/2}N^{-K}/20\rfloor\), for every \(\xi_0\) in the dual torus and every integer pair \(|l|,|k|\le N^A\),
\[
 \begin{split}
 &D_m^{-1}\sum_{\xi\in\operatorname{Fix}B^m}
       \mathcal K(\xi-\xi_0)
          \operatorname{Tr}(W_l(\xi) U_{\xi,m})
          \overline{\operatorname{Tr}(W_k(\xi) U_{\xi,m})}\\
 &\hspace{30mm}
       =\frac1N\operatorname{Tr}(W_l(\xi_0)W_k(\xi_0)^*)
                                      +O_{A,D}(N^{-D}).      \tag{12}
 \end{split}
\]
Increasing D in its proof gives operator-norm control over whole polynomial-size index lists, by the finite matrix Schur bound. This is the exact physical loop mark, not an approximation by its bare Weyl label. It localizes the cross-density identity of native_dual_bloch_holonomy_cross_spectral_multiplicity to the original \(m\sim N\) clocks, down to the common-aperture smoothed scale.

Proof: Use the window radius \(R_F=\lambda^{m/2}N^{-K}\), with K chosen from the common-aperture marked Weyl theorem at any sufficiently larger required error exponent than D. That proof supplies one projected covariance matrix \(F(\xi)\), at one common central block and one cutoff, such that \(\|F(\xi)-I\|_{\rm op}\le C_{D'}N^{-D'}\) uniformly in ξ, and its Fourier coefficients agree exactly with those of the cut true marked covariance matrix for every \(|r|\le R_F\). The uncut-cut covariance error is uniformly small in the same operator norm by its finite path cutoff estimate. Every translate of \(\mathcal K\) has normalized integral and \(L^1\) norm one on the exact finite grid, because its support excludes nonzero annihilator vectors and it is positive. In particular the near-balanced local Weyl matrix frame estimate (5) of the cited note holds with this kernel.

Let \(c_l^{\rm lo}\) and \(c_k^{\rm lo}\) be the centered-Weyl vector Fourier truncations to frequencies \(|r|\le R_F/20\). By (11) the tails in vector Wiener norm are exponentially small uniformly on the winding library. Their truncated and full Wiener norms are \(O_A(N^{2A}+1)\) by (8). The product of the two low band coefficients and of the translated \(\mathcal K\) is supported *inside* \(R_F\) (use the spare factor 20 for any Euclidean versus max norm conversion). Therefore in each entry its exact Fourier contraction with the cut physical matrix equals the contraction with the single common-aperture projected matrix. Combine the pointwise projected sup bound with \(\|\mathcal K\|_{1,\rm av}=1\) and the polynomial coefficient-vector sup norms. The same estimate handles the true cutoff error. Choosing \(D'\) sufficiently larger than \(D+4A\) yields for the two low-band trace readouts the weighted inner product of \(c_l^{\rm lo},c_k^{\rm lo}\) with error \(O(N^{-D})\), where the matrix contraction is \(c_l^T F\overline{c_k}\) consistently with linear trace readouts. This use of a **single** projected matrix is why no exponential Fourier count is paid.

To remove the low-band truncations from the readouts, repeat the Minkowski argument (10) with the local positive probability \(\mathcal K(\xi-\xi_0)/D_m\) instead of the uniform probability; its constant-vector bound is precisely the local Weyl Gram (5). Each scalar integer Fourier modulation still has modulus one, so the \(L^2\) trace error is bounded by the tail vector Wiener norm, exponentially small, with no N-factor. The full readout norms on this probability are polynomial by the same argument and (8). Cauchy–Schwarz controls both cross errors, and the low-band inner product may likewise be replaced by the full coefficient product with exponentially small error using the Wiener sup bound. Consequently the left side of (12) equals the positive local Fejér average of
\[
             \langle c_{W_l}(\xi), c_{W_k}(\xi)\rangle
                                   =N^{-1}\operatorname{Tr}(W_l(\xi)W_k(\xi)^*)
\]
up to \(O(N^{-D})\).

Finally that normalized inner product has modulus ≤1 everywhere (both loop matrices are unitary) and is uniformly Hölder with polynomial winding constants. For example (11) and (8) give the coefficient-vector modulus by splitting at Fourier radius \(T\):
\[
 \|c_l(\xi)-c_l(\xi_0)\|_2
  \le C_A N^{C_A}\big[T\,\operatorname{dist}(\xi,\xi_0)+T^{-1/2}\big]
\]
after taking T larger than the possible polynomial character shift. Take \(T\asymp \operatorname{dist}^{-2/3}\) at small distances; bounded distances can be absorbed into the polynomial constant. Thus exponent \(1/3\) suffices. Use the discrete Fejér tail estimate of the marked Weyl theorem §6 (grid separation \(c\lambda^{-m/2}\), packing and product reciprocal-square tails): normalized Fejér mass outside \(\|\xi-\xi_0\|_\infty\le L/q\) is \(O(1/L)\), uniformly in center. Set \(L=N^{D+10}\). Inside this exponentially small cell the polynomial Hölder error is exponentially small, outside it both normalized inner products have modulus ≤1 so the contribution is \(O(N^{-D})\). This proves (12).

The near-balanced local law (12) is compatible with an exceptional single zero twist, since its smoothed cell retains a polynomial number of physical twists. It supplies uniform **all polynomially many matrix holonomy readout cross correlations**, with their actual limiting fibre Gram, while no inference of an order-one individual unmarked return is made. The full residual step is a mechanism to estimate a singled-out vector within this actual family, not a remaining lack of a finite well-conditioned marked test frame.

## Part II. Exact joint spectral transform and uniform growing-window cross marks

Use the exact N² multiplicity and Gram density proved in [the preceding theorem](native_dual_bloch_holonomy_cross_spectral_multiplicity.md).

## 7. Exact unitary intertwining with the actual global adjoint section transport

With the full-rank result the spectral isometry of §5 is onto the full space \(L^2(\mathbb T²,\operatorname{End}E_\xi,d\xi)\). Denote it Φ. Its defining action is
    Φ(\mathcal U_n v_l)(ξ)=e(n·ξ)W_l(ξ),      Φ1=I .
The corrected homoclinic representation corresponds to multiplication by the dual characters on this space. Moreover the **bare** Koopman \(U_S:f\mapsto f\circ S\) on \(L^2(\nu_h)\) intertwines exactly with the actual dual Bloch section operator \(\mathscr T_N f(\xi)=\operatorname{Ad}V_{B^{-1}\xi}f(B^{-1}\xi)\). Indeed \(U_S\mathcal U_nU_S^{-1}=\mathcal U_{S^{-1}n}\) and \(U_Sv_l=v_{Bl}\). Thus on each dense generating vector, Φ after U_S gives \(e(n\cdot B^{-1}\xi)W_{Bl}(\xi)\). The same formula follows applying \(\mathscr T_N\) to \(e(n\cdot \xi)W_l(\xi)\), by exact holonomy covariance at \(B^{-1}\xi\). Extend by unitarity. This is an exact finite-fibre realization of the bare Koopman in the h-dependent phase equilibrium, and by the independently proved global Weyl section identification it is unitarily equivalent to the infinite unweighted lifted zero-deck matrix on ℓ²(Z²). Its anisotropic weighted version is a distinct Banach-space completion, not a unitary equivalence of that weighted norm. No estimate of point evaluation follows from the L² isometry.

## 8. A uniform low-window marked Gram limit, without a uniform resolvent assumption

There is a useful quantitative addition that does NOT need a new estimate of the Ruelle resolvent norm in N. From the full corrected exponential Fourier bridge, the finite cross measures of §3 for nonzero/growing l,k also satisfy
\[
 \sup_{|n|,|l|,|k|\le R}
   |\widehat\rho_{lk,m}(n)-\widehat\mu_{lk}(n)|
            \le C(1+N)(1+R)^{K} e^{-b m}
\]
for some fixed b,K>0, R≤e^{δm} with δ sufficiently small. Indeed the sole new factors in the proof of that bridge are the fixed/growing character \(e((l-k)\cdot z)\) whose Hölder norm is polynomial in R, and the phase constant \(e(l\cdot a_m(n))\) whose difference from its infinite analogue is O(R² λ^-m). These preserve exactly the polynomial-in-R error estimates, after enlarging K. Both finite and limiting cross measures have total variation at most1. All other estimates in the original bridge already hold uniformly in h and n on this window.

Use the uniform trace-shift identity (6) in both l,k, trace cap N, H2=1+O(ρ^m) and the preceding bridge. This gives for adjusted fixed b,K and δ sufficiently small
\[
 \sup_{|n|,|l|,|k|\le R}
 \left|
    D_m^{-1}\sum_{B^m\xi=\xi} e(n\cdot\xi)
       \operatorname{Tr}(W_l(\xi)V_{\xi,m})
               \overline{\operatorname{Tr}(W_k(\xi)V_{\xi,m})}
    -\int e(n\cdot\xi)\, N^{-1}
                 \operatorname{Tr}(W_l(\xi)W_k(\xi)^*)d\xi
 \right| \le C(1+N)^2(1+R)^K e^{-b m}.                     \tag{A4}
\]
Here the exact density (1) identifies the limiting Fourier coefficient, and the finite uniform error comes from the physical bridge and dual seam, not from rates of the fixed-N marked Ruelle proof. In particular for l=k the main term is δ_(n,0) (unitarity of W_l), uniformly each l within the stated growing list. This is an actual uniform matrix-marked low-window identity. The admitted window δ is small and does not reach the balanced mesh scale R≈λ^{m/2}/poly(N).

**Rank-one obstruction to a uniform full-frame near-balanced sampling assertion.** At any fixed dual point ξ₀ select a matrix basis of N² loops \(W_{l_j}(\xi₀)\); let \(G(\xi₀)\) be their positive definite Gram matrix from (1), and \(t_j(\xi)=\operatorname{Tr}(W_{l_j}(\xi)V_{\xi,m})\) for periodic ξ. When ξ₀=0 is periodic, exact normalized HS Parseval in this basis gives \(t(0)^*G(0)^{-1}t(0)=N²\), because \(t_j=N\langle W_{l_j},V_{0,m}^*\rangle_{\rm HS,norm}\) and \(V_{0,m}\) is unitary. For a positive two-dimensional Fejér kernel \(F_R\) with central value ≥cR², the matrix-valued sampled convolution
    M_R(0)=D_m^{-1} Σ_(Fix B^m) F_R(ξ) t(ξ)t(ξ)*
is positive semidefinite and dominates \(c R² D_m^{-1}t(0)t(0)^*\) in Loewner order. Consequently ANY uniform near-balanced multiplicative upper matrix comparison \(M_R(0)\preceq C G(0)\), with C fixed independent N,m, must obey
    \(c R² N²/D_m≤C\).
This holds regardless of the basis condition number: test with G(0)^−1 t(0). Thus an attempted common full-frame approximation of the finite sampled Gram to its continuum value at scales \(R≫\sqrt{D_m}/N\) cannot be valid in this strong Loewner sense. This is distinct from a scalar comparison for one vector or a more delicate signed correction, neither of which is ruled out. It explains why demanding simultaneous near-balanced control of all N² matrix directions would already contradict the rank-one contribution of the exact zero twist. No claim is made that the remaining single-twist target is impossible.

## Part III: Quadratic physical seam estimate up to the near-balanced winding scale

**Scope.** A pointwise comparison of the full principal finite-period action with the exact infinite homoclinic action, INCLUDING bare quadratic refinement and the actual stationary nonlinear action. This improves the linear Hölder phase error used in the full quantum-corrected Haar bridge. It is not a signed aggregate estimate: controlled individual seam multipliers must still be combined with a common operator sampling bound.

Use the literal physical map and the exact full rank-two convention of native_full_quantum_corrected_joint_homoclinic_exact_haar_phase.md. For integer n set a=−P_s n, v_m=(S^m−I)^−1n, Q_infty(n)=½[ω(a,n)−n_qn_p]. For z∈G_m=Fix S^m define
    Φ_{N,m}(z,n)=e(N[Q_m(v_m)+ω(z,n)+Δ_m V_tau(z)]),
    Φ_{N,∞}(z,n)=e(N[Q_infty(n)+ω(z,n)+C_{V_tau}(z,a)]).
These are exactly the physical relative principal phases in the finite sector autocorrelation and full corrected infinite homoclinic representation, respectively, with no omission of the odd parity refinement. Write χ for the stationary conjugacy, with a fixed positive global Hölder exponent α (the accepted near-critical exponent can be weakened if needed). There are fixed C,δ_0>0 such that for every m,n with |n|≤R, R≥1 and δ=R λ^{−m/2}≤δ_0,
    |Φ_{N,m}(z,n)−Φ_{N,∞}(z,n)| ≤ C N δ^{2α},        (1)
uniformly in z∈G_m and integer odd N. In particular this reaches R comparable to λ^{m/2} N^{−1/(2α)} with bounded error, or a fixed sufficiently small constant times this R with a small relative phase error. The prior direct summation of Hölder potential differences gives only N δ^α; the quadratic improvement is a physical connection-curvature cancellation.

### 1. Calibration: finite and infinite phases are the same actual prequantum holonomies

The exact physical principal action/prequantum dictionary is the same as in the W6 full-phase bridge and physical_native_corrected_prequantum_bridge.md. At level N, the connection has curvature a fixed sign times 2πi N times the symplectic area form; its odd flat deck factor is the Nth power of level one. One-step calibration of the lift may multiply all orbit phases by a common scalar; it cancels in the relative phase. In the S-forward versus inverse physical trace convention the corresponding relative holonomies may be conjugated, consistently on BOTH sides of (1). This does not affect the norm of their difference.

For x=χ(z), y*=χ(z+a) with real homoclinic lift a=−P_s n, choose stable path C_s from x to y* on the real lifted stable leaf and unstable path C_u from x to y*+n on the real lifted unstable leaf. On the torus these have identical endpoints; the stable/unstable properties follow from the conjugacy and a+n=P_u n. Let Θ_{N,n}(x)=PT_N(C_s)^−1 PT_N(C_u). This is a genuine prequantum leaf-loop holonomy including its noncontractible deck winding. The full phase Φ_{N,∞} equals Θ_{N,n}(χ z) in the fixed orientation (or its consistent conjugate). Proof/calibration: at fixed n, exact periodicized action from P5/P6 and H2 converges uniformly to Φ_{N,∞}, because v_m is the exact stable/unstable periodization of a, its bare self-action tends Q_infty(n), and its actual nonlinear difference tends C_{V_tau}. The centered physical connector comparison in §2 below, even with the weaker linear loop-area bound, shows the same actual finite prequantum phase converges uniformly to Θ_{N,n}(χ z) on G_m. The periodic point grids are dense as m→∞, and both limit functions continuous. Thus they agree everywhere. This proves an identity for every individual n, with the same principal phase convention and no approximation in that identity; §2 now supplies uniform estimates as n grows. This is also the leaf-loop identification proved with details in native_full_homoclinic_physical_holonomy_fourier_decay.md, where now the full n-lattice parity factor is that of P5/P6.

### 2. Centered short connectors cost curvature area, not their length

Let J+K=m with J=floor(m/2). On the centered window −J≤j≤K use x_j=F_+^j χ(z), y_j=F_+^j χ(z+v_m), w_j=F_+^j χ(z+a), with F_+=χ S χ^-1 and its chosen connection-preserving lift ℒ covering F_+ (or inverse of the physical lift, consistently). From the exact eigenprojection formula,
    |S^j(v_m−a)| ≤ C R λ^{−(m−|j|)}
                  ≤ C δ λ^{−(min(J,K)−|j|)}
with harmless fixed constants for odd m. Hence by Hölder χ there are short local geodesic connectors P_j:w_j→y_j of length at most
    d_j ≤ C δ^α λ^{−α(m/2−|j|)}.
Choose δ_0 small enough that all these paths and their single-step images lie in uniform local charts; fixed F_+ is uniformly Lipschitz. The connection covariance is exact:
    ℒ(y_j) PT(P_j)=PT(F_+P_j) ℒ(w_j).
Compare PT(F_+P_j) with PT(P_{j+1}), which have the same endpoints. Their concatenation is a contractible small loop of length ≤C(d_j+d_{j+1}). It can be filled inside a uniform local disk by a cone from the basepoint, with area ≤C(d_j+d_{j+1})² (the area estimate holds even if the loop self-intersects, by parametrized cone). Stokes for the unitary connection bounds its phase defect from 1 by C N(d_j+d_{j+1})². All multipliers have modulus one, so telescoping the PRODUCT of the m identities costs at most
    C N sum_j(d_j+d_{j+1})² ≤ C N δ^{2α}.
The last step is a geometric series from the two endpoints, not m times a supremum. No smoothness of the label conjugacy is invoked in obtaining physical short-loop areas.

The remaining endpoint comparison is also quadratic. Define U_-=F_+^{-J} C_u and S_+=F_+^K C_s. These are paths from x_{−J} to w_{−J}, and x_K to w_K, respectively. Their actual lengths are O(δ^α): for the negative endpoint the lifted difference uses S^{-J}(a+n)=S^{-J}P_u n and for the positive endpoint uses S^K a=−S^K P_s n; both have size O(δ) in labels. The corresponding physical real lift endpoint distances are O(δ^α) by Hölder χ; the image paths are the respective global leaf graph segments between those endpoints, whose lengths are bounded by a uniform constant times those endpoint distances because actual physical stable/unstable slopes are bounded. Thus no R factor from a long initial path enters at the endpoints.

The exact stable/unstable parallel-transport covariance gives
    ℒ^m(w_{−J}) PT(U_-)
      = PT(S_+) Θ_{N,n}(χ z) ℒ^m(x_{−J}).
Combine with the preceding m short-connector comparison. The two endpoint paths P_{−J}∘U_- and P_K∘S_+ have the SAME torus endpoints, since x,y are m-periodic. Their lengths are O(δ^α), they lie in the same local disk, and their relative holonomy again differs from 1 by O(N δ^{2α}) by Stokes. Therefore the relative actual finite prequantum phase at y,x differs from the leaf-loop holonomy Θ_{N,n}(χ z) by at most C N δ^{2α}. With the phase calibration in §1 this is exactly (1). Large winding n causes no hidden deck phase: the only potentially noncontractible loop C_u C_s^{-1} is retained exactly in Θ; all comparison loops are small contractible loops with fixed endpoints.

### 3. Consequence for the full exact ground multiplier, and the unresolved sampling step

Let p_h,θ_h be the actual quantum ground modulus/phase potentials, with uniform fixed Hölder exponent α after weakening if necessary. The same periodization estimates, now summed geometrically instead of using m times the largest error, give
    ||Δ_m f−C_f(·,a)||_{∞,G_m} ≤ C δ^α,   f=p_h,θ_h.
Indeed sum the displacement errors from both centered endpoints and the homoclinic tails outside the centered window, each a geometric series. No factor N multiplies these actual ground modulus/phase potentials; θ_h is expressed in radians as in the full exact Haar bridge.

Thus if
    u_{N,n}(z)=Φ_{N,∞}(z,n) exp(i C_{θ_h}(z,a)+C_{p_h}(z,a)/2)
is the exact full quantum homoclinic vector U_n1, and u_{N,m,n} is the finite ground phase/relative-modulus multiplier in its exact periodic autocorrelation formula, then at every periodic label
    u_{N,m,n}(z)=u_{N,n}(z) E_{N,m,n}(z),
    |E_{N,m,n}(z)−1| ≤ C(δ^α+N δ^{2α})              (2)
for δ≤δ_0. This is a RELATIVE estimate (u_{N,n} is never zero); its absolute value can be large, so no unjustified uniform absolute multiplier estimate is made. The exact W6 relative transverse remainder remains separately O(e^{-cm}) after normalization as already proved in the full Haar bridge.

The exact quantum-corrected Haar theorem gives orthonormal vectors {u_{N,n}} in L²(ν_h), including their entire finite rectangular sums. In an ideal common controlled sampling map, the squared norm of a Fejér rectangular sum of ≍R² such vectors would be O(R²), and finite Fourier positivity would bound the distinguished zero fibre energy at size O(D_m/R²). At R≈λ^{m/2}N^{-1/(2α)} this would be O(N^{1/α}), much stronger than the trivial N². But (2) is only pointwise relative closeness for each column, and replacing a whole orthonormal sum by arbitrary column-dependent perturbations incurs a square-root-of-cardinality loss. Also, periodic sampling of these highly oscillatory vectors is not bounded by their equilibrium L² norms by the previously established fixed-test periodic theorem at this aperture size (the sample is at nearly maximal symbolic depth). One still needs a common seam multiplier/operator estimate and a sampling frame estimate preserving the orthogonality or a different direct finite-grid mechanism. No bound on the complete literal zero-twist trace or its canonical statistic is claimed by this lemma.

## Part IV: Uniform marked zero-deck trace for actual dual Bloch Weyl insertions

**Theorem (independently reviewed at its stated scope).** This is a direct quantitative marked extension of the independently audited untruncated lifted zero-deck contraction, valid for all odd N and positive periods m of the literal fixed kick. It also establishes the exact identification of that weighted integer Fourier operator with the global adjoint Bloch-bundle section dynamics. For every pair of integer Weyl labels u,v∈Z², write D_u(ξ),D_v(ξ) for the actual global Weyl endomorphism sections of the twist fibre and V_(ξ,m) for the exact periodic-fibre return. Then
\[
 \left|D_m^{-1}\sum_{B^m\xi=\xi}
      \operatorname{Tr}(D_u(\xi)V_{\xi,m})\,
             \overline{\operatorname{Tr}(D_v(\xi)V_{\xi,m})}
      -\mathbf 1_{u=v}\right|
 \le C \rho^{m-1} e^{\sigma|u-v|_*},                            \tag{1}
\]
where B=S^T, D_m=#Fix B^m, σ=1/10, and \(\rho=e^{-0.14}<1\) (or use the previous e^−.05 without the simple lattice sharpening in §3). All constants independent of u,v,m,N. In particular the all-twist mean square of **every literal Weyl-inserted trace** is \(1+O(\rho^{m-1})\) uniformly even for unbounded integer u; equality of u,v in the main term is as integer labels, not modulo N in a single fibre. A smooth finite base Fourier marker and finite/weighted-analytic Weyl sums have a corresponding explicit estimate below. This is stronger than a fixed-N Ruelle marked limit, but remains the average over all periodic twists, not an estimate of the exceptional zero-twist trace or the whole signed winding grid.

### 1. Exact global section Fourier basis and plane adjoint dynamics

Let E_ξ be the N-dimensional Bloch fibre of the exact odd comb construction, ξ a twist character of the lattice R_n. Let D_l be the plane ordinary Weyl operator with integer Fourier label l=(l_q,l_p):
    D_l = T_{(-l_p/N,l_q/N)}
in the physical plane Weyl convention (here T denotes the genuine plane Weyl displacement, not the modular-half finite matrix). Each commutes with every integer R_n, since its symplectic commutator phase is an integer multiple of 2π, hence it defines a smooth unitary endomorphism section D_l(ξ) of E_ξ. Smoothness in the fractional Weyl charts follows directly by conjugation, which only adds scalar phases. For a choice of l modulo N, the N² D_l are an orthonormal matrix basis in every twist fibre for the normalized Hilbert–Schmidt pairing tr_N(X Y*) (linear first). To verify orthogonality for a nonzero residue difference, conjugate its Weyl by a residue with nontrivial commutator character; invariance of trace forces zero. Orthogonal cardinality N² gives a basis.

For l→l+Ny, exact plane Weyl multiplication expresses
    D_(l+Ny)(ξ) = c(l,y) e(ξ·k_y) D_l(ξ),
where c(l,y) is a fixed unit scalar, including the odd integer-deck sign, and k_y=(-y_p,y_q) is the corresponding integer deck vector. In particular k_y runs bijectively over Z². This follows from the actual R_n eigenvalue on E_ξ and T_integer differing from R_n only by its fixed parity sign. Hence the full set {D_l : l∈Z²} is an orthonormal basis in L²(T²,End E_ξ,dξ), because the fixed N² residue sections form a pointwise basis and ordinary base characters are complete. No globally smooth trivialization of E itself is required.

Define the exact section transport
    \(\mathscr T_N f(\xi)=\operatorname{Ad}V_{B^{-1}\xi} f(B^{-1}\xi)\).
This is the adjoint bundle Koopman transport covering the base map, unitary on the stated L² space. For a plane D_l, its section image is exactly the plane \(\operatorname{Ad}V(D_l)\) evaluated in E_ξ, since the plane V intertwines the two twists. Its lifted Fourier matrix in the global basis is precisely the \(T_N=e^{\tau G_N}D_A\) of the admitted untruncated zero-deck note, \(A=B=S^T\): the bare metaplectic permutes the integer mode by A, the exact finite-symbol Weyl commutator is the finite hopping \(G_N(l+w,l)=2N\widehat g_w\sin(\pi\omega(w,l)/N)\) with the same consistent signs. This also follows directly by differentiating the exact plane kick adjoint series, which is absolutely convergent in constant Fourier ℓ¹ at each fixed N,time. Thus **the global adjoint section Koopman transport has the very same lifted zero-deck matrix**; on anisotropically weighted sequence space it has the uniform contraction and trace estimates, whereas on unweighted L² it remains unitary. No assertion of bounded similarity between these spaces is made.

### 2. Exact marked flat trace identity

Let \(\mathscr D\) be a smooth fibre endomorphism of End E (acting pointwise on sections), such that its integer-mode matrix is bounded on the weighted ℓ¹ space used below. For fixed N,m and each residue l, use the basis functions \(e(k\cdot \xi)D_l(\xi)\), k∈Z². The diagonal coefficient of \(\mathscr D\mathscr T_N^m\) at such a basis function is exactly
\[
 \int_{\mathbb T²} e(k\cdot(B^{-m}-I)\xi)\,
             F_l(\xi)\,d\xi,\quad
 F_l(\xi)=\big\langle
   \mathscr D(\xi)\operatorname{Ad}V^{(m)}_{B^{-m}\xi}
                 D_l(B^{-m}\xi),D_l(\xi)\big\rangle_{\rm HS,norm}.
\]
The basis differs from D_(l+Ny) only by the unimodular constant c from §1, which cancels on the diagonal. For every fixed N,m the matrix-valued bundle map V^(m) is smooth in local fractional Weyl charts (cf. dual Bloch holonomy note §1), so F_l is a smooth, globally defined scalar torus function. Its Fourier coefficients are absolutely summable by ordinary smoothness for this fixed N,m. Summing over k∈Z² is thus justified and selects exactly the lattice \((B^{-m}-I)^T Z²\), giving
\[
 \sum_k \int e(k\cdot(B^{-m}-I)\xi) F_l(\xi)\,d\xi
        =D_m^{-1}\sum_{B^m\xi=\xi}F_l(\xi).
\]
Here exact grid orthogonality is valid at all periodic twists, with no coprime assumption. Sum over the finitely many l residues. At periodic ξ the sum F_l is the ordinary trace on End E of the inserted adjoint return. Therefore
\[
        \operatorname{Tr}_{\rm Fourier}(\mathscr D T_N^m)
        =D_m^{-1}\sum_{B^m\xi=\xi}
                 \operatorname{Tr}_{End}
                       \big[\mathscr D(\xi)\operatorname{Ad}V_{\xi,m}\big].
                                                               \tag{2}
\]
If the left side is evaluated after the diagonal anisotropic weight, its diagonal entries and total trace are unchanged; the full zero-deck operator is nuclear after weighting, so for a bounded weighted insertion the operator trace equals its absolutely convergent diagonal sum. This proves the identity with insertion without relying on unproved individual path sign relifts or on a conditional distribution of a quantum trace.

### 3. Uniform norm and sharper scalar contraction

The independently audited native_zero_deck_untruncated_all_period_trace_contraction note gives weighted \(\ell^1\) via \(Q(l)=e^{-\sigma(|l_u|-|l_s|)},\ \sigma=.1,\ |l|_* =|l_u|+|l_s|=\max(|l_q|,|l_p|/\sqrt2)\). Its kick absolute column cost along the exact full Dyson series is bounded by \(e^{1200|\tau||l|_*}\), and \(|A l|_*≤6|l|_*\). The bare column ratio is exactly
    Q(A l)/Q(l)=e^{−σ c(l)}, c(l)=(λ−1)|l_u|+(1−λ^-1)|l_s|.
Here a small sharpening holds on integer labels:
    min_(l≠0 integer) c(l)=√2 .
To verify, write l=(q,p) with q≥0 by overall sign, \(l_u=(q+p/\sqrt2)/2,\ l_s=(q-p/\sqrt2)/2\). For p=−b≤0 and b≤√2 q, \(c(l)=\sqrt2(2q-b)\), ≥√2 for any such nonzero integer pair. For b≥√2 q, it equals \(2(b-q)\), ≥2 for any nonzero integer pair. For p≥0 and p≤√2q the expression is \(2\sqrt2 q+\sqrt2 p\), and for p≥√2q it is \(2(q+p)\); both ≥√2 for any nonzero allowed pair. Equality occurs at (q,p)=(1,−1). Thus, since also \(c(l)≥(1−\lambda^{-1})|l|_*\), the full weighted absolute column bound of QT_NQ^-1 is
    exp(−σ c(l)+7200|\tau||l|_*) ≤ e^{-0.14}
on every l≠0 at literal τ=10^-80. Retain the summable stronger column bound \(≤e^{-.07|l|_*}\) from the admitted proof. The zero label isolates the scalar exactly and its diagonal entry is1, all nonscalar rows/columns have total column mass summable and absolute \(\ell^1\) norm ≤ρ=e^−.14. These are bounds on the weighted sequence-space matrix, not a self-adjoint operator norm claim on unweighted Koopman.

It follows for any bounded insertion \(\mathscr D\) on this weighted space,
\[
 \left|\operatorname{Tr}(\mathscr D T_N^m)
                -\langle \mathscr D e_0,e_0\rangle\right|
          \le C_0\rho^{m-1}\,\|\mathscr D\|_{Q,\ell^1}.     \tag{3}
\]
Indeed the nonscalar trace diagonal sum is bounded by the sum of absolute column norms of the product, ≤\(\|\mathscr D\|\rho^{m-1}\sum_{l≠0}\|QT_NQ^{-1}e_l\|_1\). The scalar column equals e_0 exactly; any possible off-diagonal component after insertion does not contribute to its trace diagonal. No cyclic trace manipulations with unbounded transformations are used.

### 4. Literal marked Weyl trace and analytic amplitude variants

Take \(\mathscr D_{u,v}(X)=D_u X D_v^*\) on each E_ξ. Its matrix on the full integer section basis sends D_l to an exact unit-modulus multiple of D_(l+u−v), by the plane Weyl rule. Hence its weighted ℓ¹ norm is ≤\(e^{\sigma|u-v|_*}\), since the anisotropic log weight changes by no more than \(\sigma|u-v|_*\). Its scalar diagonal coefficient is δ_(u,v), as the integer labels are orthonormal in the full section space, with phase one when u=v. On the physical periodic fibre the marked trace on End equals \(\operatorname{Tr}(D_u V_{\xi,m})\overline{\operatorname{Tr}(D_v V_{\xi,m})}\) exactly. Substitution of these facts in (2)–(3) proves (1).

In particular even when D_(u+Ny) and D_u differ only by a scalar on one fibre, the **cross** all-twist main term is δ for exact integer u,v; the base character alias in §1 is retained throughout. The diagonal u=v estimate has norm cost one, independent of the size of u or N. This supplies a uniform Weyl-marked second-moment all-period quantum statement.

Optional base Fourier marker \(e(k\cdot \xi)\) simply shifts the integer label by \(Ny\) with k_y=k from §1, up to another unit scalar possibly depending on l residue. Its weighted bound after \(\mathscr D_{u,v}\) is \(e^{\sigma|u-v+Ny|_*}\). The scalar diagonal equals exactly the base average of \(e(k\cdot\xi)\operatorname{tr}_N(D_u D_v^*)\), zero unless u−v+Ny=0, in which case its exact computed unit phase is retained. Thus (2)–(3) give explicit exponential error for these marked modes. The cost of \(N|y|_*\) is essential and in general grows at the same scale as a Heisenberg period even for fixed nonzero marker k; arbitrary sharply localized base tests are not admitted at uniform cost.

For sections \(A(\xi)=\sum_u c_u D_u(\xi), B'(\xi)=\sum_v d_v D_v(\xi)\) with absolutely summable coefficients and finite \(\sum_{u,v}|c_u d_v|e^{\sigma|u-v|_*}\) (sufficient that each has finite anisotropic weighted analytic ℓ¹ norm with symmetric |u|_*), the same formula follows by absolute summation:
\[
 \left|D_m^{-1}\sum_\xi
   \operatorname{Tr}(A(\xi)V_{\xi,m})\overline{\operatorname{Tr}(B'(\xi)V_{\xi,m})}
       -\sum_u c_u\overline{d_u}\right|
 \le C_0\rho^{m-1}\sum_{u,v}|c_u d_v|e^{\sigma|u-v|_*}.       \tag{4}
\]
Here the sum over ξ is always the full invariant twist grid at period m. Absolute section Fourier convergence permits termwise finite averaging; no requirement to assume smoothness of the sum if one uses the elementary proven identities term by term. The scalar main term is its normalized global HS pairing.

**Remaining boundary.** The true homoclinic holonomy loops W_l are continuous/Hölder sections with exact rank N², but no weighted-analytic Fourier coefficient bound of the type in (4) has yet been proved for them uniformly at increasing l,N. Thus (4) cannot replace the fixed-N marked holonomy Gram limit by a uniform N,m estimate without a separate seam/splitting argument. In addition, even uniform all-twist marked limits do not give sharp point evaluation at the single zero twist, whose smallest separation in the dual periodic grid is exponentially small in m. No full winding grid or canonical BGS claim.

## Part V: Polynomial-index homoclinic Gram reconstruction of the literal fixed-twist adjoint dynamics

**Scope.** An actual finite-N quantitative reconstruction, not an evaluation of the original BGS limit. It uses the previously audited exact dual Bloch cross-spectral density/covariance, uniform vector Fourier tails and polynomial tight loop frame. No averaged twist is substituted for the distinguished zero twist. The reconstruction uses polynomially many polynomial-size winding indices and Fourier coefficients, with polynomial accuracy; exponents depend on the desired error and clock band. This may be costly for astronomical N; it is not a claim about efficient computation in log N.

Use the normalized matrix inner product \(\langle X,Y\rangle=N^{-1}\operatorname{Tr}(XY^*)\), linear in X. Let the exact loop matrices be W_l(\xi), the literal zero-twist unitary V=U_0 up to the common irrelevant metaplectic phase, and \(\mathcal V=\operatorname{Ad}V\). Exact covariance gives \(\mathcal V W_l(0)=W_{Bl}(0)\), where B is the fixed integer dual hyperbolic automorphism.

### 1. Polynomial-index input data

Let \(g_{lk}(\xi)=\langle W_l(\xi),W_k(\xi)\rangle\). The exact corrected homoclinic law has cross-spectral coefficients
\[
 a_{lk}(n)=\int e(n\cdot\xi)g_{lk}(\xi)\,d\xi
          =\langle \mathcal U_n v_l,v_k\rangle .
\]
Here all \(\mathcal U_n,v_l\) are the actual phase-corrected homoclinic representation of native_dual_bloch_holonomy_cross_spectral_multiplicity; use its Fourier orientation (the sum at zero is independent of Fourier sign).

For \(|l|,|k|\le C N^A\) and \(R\) greater than four times their possible integer Weyl base-frequency shifts, the global centered-Weyl coefficient vector c_l of W_l has
\[
 \|c_l\|_{\mathcal W}\le P_l,\qquad
 \sum_{|n|>R}\|\widehat c_l(n)\|_2\le P_l R^{-1/2},
 \qquad P_l=C(1+\tau|l|)^2.
\]
These follow from the independently reviewed Wiener tail theorem §5 of this consolidated theorem. Since \(g_{lk}=\langle c_l,c_k\rangle\), its scalar Fourier series is absolutely convergent by convolution/Cauchy-Schwarz, with tail bounded by
\[
 \sum_{|n|>R}|a_{lk}(n)|\le C P_l P_k R^{-1/2}.
\]
Indeed a convolution frequency exceeding R requires one of the two constituent frequencies to exceed R/2; sum the two products of full and tail Wiener norms. Hence for any E>0 a polynomial \(R=N^{C(A,E)}\) suffices to reconstruct every \(g_{lk}(0)\) on such a fixed polynomial winding library within \(O(N^{-E})\) by the finite sum of a_{lk}(n). No point evaluation of an abstract L² function is used.

### 2. Quantitatively stable frame on the actual fixed matrix fibre

Take the positive finite weights \(p_l\), \(\sum_{l\in\Lambda}p_l=1\), on an explicit polynomial box \(|l|\le C N^A\), as in the independently audited polynomial tight holonomy frame at zero ([the polynomial holonomy frame](native_near_balanced_local_weyl_covariance_and_polynomial_holonomy_frame.md), §6). For any fixed prescribed error exponent D, its construction ensures
\[
 \left\|\sum_{l\in\Lambda}p_l\,|w_l\rangle\langle w_l|-I\right\|_{\rm op}
                  \le C_D N^{-D},\qquad w_l=N W_l(0),
\]
where rank-one frame notation uses the normalized HS matrix Hilbert space H of dimension d=N². Indeed the coordinates of w_l in the orthonormal Weyl basis are exactly the unnormalized traces used in that theorem (up to a fixed permutation of inverse labels and unit phases). Define the analysis map \(A:H\to\mathbb C^\Lambda\) by \((AX)_l=\sqrt{p_l}\langle X,w_l\rangle\). Then \(A^*A\) is the displayed frame operator, in particular invertible with spectrum in [3/4,5/4] eventually. The construction of p_l uses only the explicit arithmetic grid and Fejér weights from a chosen even reference clock \(m_0\in[N,2N]\); p_l need not depend on the clocks read out below.

The matrices
\[
 M=AA^*,\quad C=A\mathcal V A^*,\qquad
 M_{lk}=N²\sqrt{p_lp_k}\,g_{kl}(0),\quad
 C_{lk}=N²\sqrt{p_lp_k}\,g_{Bk,l}(0)
\]
are therefore reconstructed from §1, with the winding library enlarged by BΛ (still polynomial size). Approximation of each g entry by error ≤epsilon gives operator error ≤N² epsilon in each matrix, since the weighted entrywise errors have Frobenius norm ≤ \(N²\epsilon(\sum p_l)=N²\epsilon\); no number-of-marks factor beyond this. Symmetrize the approximate M to be Hermitian, retaining the error bound.

### 3. Stable spectral reconstruction and all fixed polynomial clocks

Let \(f(M)\) be inverse square root on its nonzero rank-d range and zero on its kernel, and define \(Q=f(M)C f(M)\). Polar factorization \(A=J(A^*A)^{1/2}\), where J is an isometry onto ran M, gives exactly
\[
 Q=J\mathcal V J^*,\quad Q^m=J\mathcal V^m J^*,\quad
 \operatorname{Tr}_{\mathbb C^\Lambda} Q^m
    =\operatorname{Tr}_{H}\mathcal V^m
    =|\operatorname{Tr}_{\mathbb C^N}V^m|^2\quad(m\ge1).
\]
If the reconstructed Hermitian \(\widetilde M\) has op error \(\delta<1/8\), set \(f(\widetilde M)\) to inverse square root on eigenvalues above 1/2, zero otherwise. This upper cluster has rank d by Weyl's eigenvalue inequality. The standard holomorphic contour formula on one fixed contour surrounding [3/4,5/4] and its \(\delta\)-neighborhood, separated from zero, gives
\[
 \|f(\widetilde M)-f(M)\|\le C\delta
\]
with an absolute constant: subtract the resolvents by resolvent identity, each resolvent norm bounded by inverse fixed contour distance, and integrate the analytic branch \(z^{-1/2}\). No dependence on the ambient dimension. Since \(\|C\|\le5/4\) and \(\|f(M)\|,\|f(\widetilde M)\|\) are bounded, \(\widetilde Q=f(\widetilde M)\widetilde C f(\widetilde M)\) satisfies \(\|\widetilde Q-Q\|\le C\delta\) and \(\|\widetilde Q\|\le1+C\delta\) if both matrix errors are ≤δ. Its range has dimension ≤d. For all integers \(1\le m\le N^b\), telescoping powers gives
\[
 \|\widetilde Q^m-Q^m\|\le Cm\delta e^{Cm\delta},
 \qquad |\operatorname{Tr}\widetilde Q^m-|\operatorname{Tr}V^m|²|
            \le 2d Cm\delta e^{Cm\delta}.
\]
The last step uses rank at most 2d of the difference, not the ambient number of loop marks. For any prescribed b,D>0 choose epsilon≤N^{-b-D-5} in §1 so δ≤N^{-b-D-3}; the absolute error in the full unnormalized form factor is then \(O(N^{-D})\) simultaneously for all such m. Consequently any fixed weighted canonical sum supported in a polynomial clock band, whose total absolute coefficient is at most polynomial in N, may likewise be reconstructed to arbitrary inverse-polynomial accuracy by increasing E.

Finite approximate input coefficients need only absolute error polynomially smaller than epsilon divided by the number \(O(R²)\) of retained frequencies, so the reconstruction is quantitatively stable in the individual input data too.

This exact adjoint readout uses no individual long orbit trace estimate and removes an otherwise exponentially large winding index from the *representation*. It still requires evaluating the corrected homoclinic cross-correlations in the indicated polynomial index families and does not prove any nontrivial form factor bound or BGS asymptotic. In particular no approximate Haar independence across different l,k at ξ=0 is asserted; those off-diagonal correlations contain the missing native spectral information. This is a reconstruction, not a replacement for its asymptotic evaluation.
