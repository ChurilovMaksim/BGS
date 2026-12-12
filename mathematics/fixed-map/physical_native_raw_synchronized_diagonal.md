# A raw diagonal law for synchronized products in the true Heisenberg band

Registry: **BGS-TRACE-652**. Independently checked internally; no external refereeing.

12 December 2026. Scoped project proof after R = **bgs_20261212_raw_synchronized_analytic.md** (R1)–(R15), using the same physical inputs OT, EA, GC, D0, W, I. The single-root pure-state argument and parts of the transfer were also independently proposed during the audit. The leading contribution is now evaluated, not just bounded.

## D1. Result and scope

Retain all notation and hypotheses of R1, and suppose first
\[
                    D a_j(z,z)=0\quad\text{for every }z,j.    \tag{D1}
\]
This denotes the **full** differential in both variables. All real-valued masks in R1 satisfy it automatically. In particular R3, with any fixed \(0<\epsilon<1/4\), applies. The masks may vary arbitrarily with \(N,m,j\) subject to the common strip bound and damping constant. Let \(D\) be any fixed function on the bare four-torus with absolutely summable Fourier coefficients. Then, uniformly in the original odd-dimensional Heisenberg band,
\[
 \boxed{\displaystyle
 \sum_{X,Y\in Z_m}\beta(x)\overline{\beta(y)}D(X,Y)
                 \prod_{j=0}^{m-1}a_j(x_j,y_j)
      = \int_{\mathbb T^2} D(H^{-1}z,H^{-1}z)\,dz+o(1) .}
                                                               \tag{D2}
\]
The same sum on **distinct primitive orbits** is \(o(1)\). In (D2) the leading term is carried by the actual coincident rooted pairs. The contribution of **all other pairs** is \(o(1)\), without any deletion of encounters or sign selection. The conclusion is uniform for D in compact subsets of the Fourier algebra; an arbitrary sequence in its unit ball is not asserted.

For \(D=1\) one may take any relative clock offset \(\ell\), replacing \(y_j\) by \(y_{j+\ell}\), uniformly including all \(0\le\ell<m\). The main pairs are then the corresponding rotations. Summing all m offsets gives \(m+o(m)\), and distinct primitive orbits give \(o(m)\), in this **weighted** pair observable. This last summation counts with the sum of synchronized weights over offsets; it is not a Boolean union. The result is not an unweighted trace-square or Sine₂ law. In particular the damping constant is fixed, and we make no passage \(\epsilon\to0\) in the resulting asymptotic.

The proof below also isolates the one possible first-order obstruction if (D1) is omitted. The operator estimates in D2–D4 and all error bounds in D5–D7 require only R1; the vanishing test for the leading local correction in D5 is where (D1) will be used.

## D2. Nearly Weyl insertions and the identity line on equal fibres

For the two-root proof use (R5) with its Gaussian changed to
\[
                      \exp(-h^2 |n|^2).                       \tag{D3}
\]
This has every exponential displacement moment at fixed h and costs only \(O(h^2)\) on uniformly bounded analytic symbols on a narrower strip. It preserves all proof steps in R2–R3 including (R6)–(R11); the amplitudes of R7 have the same leading term. On **every** fibre the new inserted matrices differ from R's anti-Wick matrices by \(O(h)\) in operator norm by the absolutely summable Fourier series. Thus their norms are at most \(1+Ch\). For a block of \(b=\lceil C_0\log N\rceil\) consecutive masks the second singular value is still \(\le1-\frac12 N^{-9/10}\) by the telescoping error \(O(bh)\) relative to R6's block. The product over at most m dates of the norm bounds is \(O(1)\). In particular, exactly as in R6, the absolute trace on **all** return fibres is \(\le C\) if at most \(m/(3b)\) masks are omitted: take \(\ge m/(2b)\) full blocks in Schatten Hölder; the first singular value per block is at most \((1+Ch)^b\), not necessarily 1. With arbitrary omissions the bound is \(CN^2\). Via (R11) this same pair of bounds holds on the original physical coefficients multiplied by the product of the **retained physical masks** and an arbitrary weight of Wiener norm at most 1, allowing at most \(m/(5b)\) omissions in the first assertion. The additional omitted indices in (R11) beyond this margin cost \(O(N^2 2^{-m/(10b)})\) by (R10).

Now work on the equal, zero-character fibres and write \(e_0=I_N/\sqrt N,\ P=|e_0\rangle\langle e_0|,\ Q=I-P\) on the Hilbert–Schmidt space. These symbols are local to this section; P here is not pressure. Put \(T_j=\mathcal V A_j\) with (D3), or \(T_j=\mathcal V\) at an omitted site. For every j,
\[
 \|QT_j P\|+\|PT_jQ\|\le Ch,\qquad
                  \|PT_jP-P\|\le Ch^2.                       \tag{D4}
\]
Indeed \(\mathcal V e_0=e_0\). A Fourier term \(e(n\cdot x+r\cdot y)\) acts on a matrix as \(W_n(\cdot) W_r\), up to its scalar (D3). On \(e_0\) the Weyl phase is \(e([n,r]/(2N))\). Dropping that phase costs \(O(h)\) in the whole analytic sum, and dropping (D3) costs \(O(h^2)\). The frequency convolution without them is exactly \(e_0\) since \(a_j(x,x)=1\). The same holds for the adjoint. In the scalar entry only \(n+r\in N\mathbb Z^2\) contributes, by the Weyl trace, and except for an exponentially small Fourier tail one has \(n+r=0\) so that the phase is **exactly** 1. This proves (D4).

For any uninterrupted retained interval of length
\[
                          N^{.97}\le l\le m
\]
the ordered product satisfies, in the trace norm of the \(N^2\)-space,
\[
                  \|T_{j+l-1}\cdots T_j-P\|_1=o(1).          \tag{D5}
\]
To see this put \(\delta_N=N^{-.9}\). On each full b-block the operator made with \(PT_jP+QT_jQ\) in place of \(T_j\) is within \(Cbh=o(\delta_N)\) of the original block. Its P entry has modulus at least \(1-Cbh^2\), so the Q block must have norm \(\le1-\delta_N/3\) by the second singular value bound. It follows that products of \(QT_jQ\) of length u on Q have norm \(\le C e^{-c u\delta_N/b}\), including shorter remainders, with the uniform prefactor valid since \(bh=o(1)\). For a unit input write its evolving vector as \(p_u e_0+q_u\); the total norm stays bounded. Iterating the Q recursion with forcing \(O(h)\), then summing the P recursion from (D4), gives
\[
 \|q_u\|\le C e^{-c u\delta_N/b}+C h b/\delta_N,\qquad
 |p_l-p_0|\le C(lh^2+h b/\delta_N+ l h^2 b/\delta_N)=o(1).
\]
This proves operator-norm convergence. Also the norm of the second exterior power of the entire product is at most \(C e^{-c l\delta_N/b}\) by multiplying the bounds for the first two singular values on each b-block. The top singular value tends to 1, hence all other singular values are bounded by \(C e^{-c l\delta_N/b}\). Dropping them costs \(o(1)\) in trace norm; the resulting rank-one operator differs from P by rank at most two and \(o(1)\) in operator norm. This proves (D5). A fixed number of omissions can always be placed in the short observation windows used below.

## D3. Finite-window scalar tests on the actual inserted coefficients

Consider \(B_J\) of R with (D3), having a bounded number of omissions. For any fixed number of dates carrying extra **physical trigonometric polynomials** \(g_j(x_j,y_j)\), uniformly over their positions and over fixed finite families of such polynomials,
\[
 \sum_{X,Y} B_J \prod_{j\in I} g_j(x_j,y_j)
    = \operatorname{Tr}\prod_{j=m-1}^{0}\mathcal V A(\widetilde a_j)+o(1),
 \quad
 \widetilde a_j=b_j g_j,\quad
 b_j=\begin{cases}a_j&j\in J,\\1&j\notin J,\end{cases}        \tag{D6}
\]
where \(g_j=1\) outside I, \(A\) uses (D3), and the trace is at **zero character**. There is no common unit factor on two copies at zero character: the scalar of the first cancels its conjugate. This is not a pointwise Taylor approximation multiplied by the exponentially large positive mass.

Here is a uniform justification. The kernel at a modified slot differs from \(g_j K^{b_j}_j\) by \(O(\sqrt h)\) in the trace-class Wiener norm by (R8). Expand the difference between the exact trace products on the two sides into finitely many terms containing at least one such defect kernel. At the dates outside I expand \(K^{b_j}_j=b_j K_j+\Delta_j\) as in (R9), with zero defect at omitted dates. After division by the unmasked transverse trace, each nonempty local-error term has the form
\[
   B \sum_{S\subset I^c} C'_S\prod_{j\notin I\cup S} b_j,
                  \qquad \sum_S 2^{|S|}\|C'_S\|_{\mathcal A_m}
                                                   \le C\sqrt h. \tag{D7}
\]
Indeed on each intervening arc the product of the normalized operators \((K_j+\varepsilon_j\Delta_j)/\Gamma_j\) from R3 has bounded norm in the squarefree algebra **even before closing the trace**. To verify this use the same moving line \(E'_j\) and kernel of \(\ell_j\) as for (R10), with the omitted sites' \(\Delta_j=0\). The diagonal line multipliers over any arc have product bounded by \(e^{Cmh}\). After dividing by these multipliers, the complement blocks have exponentially decreasing products by the fixed-block argument of R3. The single off-diagonal block in the upper triangular product is thus a geometric sum of bounded terms. Both changes of splitting have bounded norm. This gives the arc bound in operator norm. At the exceptional positions divide their kernels by the corresponding \(\Gamma_j\); they are bounded in trace-class norm and at least one has norm \(O(\sqrt h)\). Take a trace and divide by the unmasked trace normalized by \(\prod\Gamma_j\), whose inverse is bounded by the proof of (R10). This proves (D7), including arbitrary consecutive modified positions. Sum (D7) using the retained **physical-mask** bounds in D2 on each term, with the \(CN^2\) bound only on the exponentially small tail of \(2^{|S|}\). The error is \(O(\sqrt h)\). This proves (D6).

Now suppose all extra probes and omissions lie in a bounded number of windows of fixed lengths separated cyclically by gaps at least \(N^{.97}\), one empty product of probes being allowed. By (D5) each gap can be replaced by P at \(o(1)\) cost in the trace. Every window now contributes the scalar
\[
             \int_{\mathbb T^2}
                      \prod_{j\ {\rm in\ window}}
                     g_j(F^{j-j_0}z,F^{j-j_0}z)\,dz+o(1),    \tag{D8}
\]
where \(j_0\) is any fixed time in that window. To prove this formula, on bounded matrix frequencies \(E_\rho\) in the zero-character basis the matrix of \(A(\widetilde a_j)\) tends to multiplication by \(\widetilde a_j(z,z)=g_j(z,z)\) in the classical embedding of R5. Indeed for each fixed Fourier pair the input-output shift is \(n+r\) with Weyl phase tending to 1 and smoothing tending to 1; the absolute coefficient tails are uniformly summable. The unmasked \(\mathcal V\) tends there to pullback by \(F^{-1}\) by (R14). Extend this convergence successively to the fixed number of factors by density of trigonometric polynomials and the uniform operator bounds, beginning and ending at the constant vector. The limiting functions at intermediate stages are fixed by the chosen probes and F, not the variable masks. Area invariance gives (D8). A window containing only omissions contributes 1. With no windows at all use (D5) directly.

## D4. The class of local coefficients

The conclusion (D8) for the unrounded scalar tests extends to fixed **bare Wiener functions** at a bounded number of sites in the same windows. In such a test evaluate its diagonal at \(H^{-1}F^{j-j_0}z\) in place of \(F^{j-j_0}z\). Indeed (R6) and D2 give a uniform \(C\|D\|_{\mathcal A_m}\) bound for tests on \(B_J\). It suffices to approximate any fixed bare Wiener function by products and sums of trigonometric tests of finitely many physical iterates, in the bare Wiener norm.

For one copy let \(\mathcal C\) be the closed subalgebra of the ordinary Fourier Wiener algebra generated by \(e(n\cdot H L^j X)\) for integer n and arbitrary integer j. These are Wiener by D0 §2. Put \(H=\mathrm{id}+u,\ F=L+f\) on the standard lifts. Then
\[
                     u\circ L-Lu=f\circ H.
\]
The lift identity follows by closeness to the identity conjugacy; a constant integer, if present, also suffices. The right side belongs to \(\mathcal C\) by the analytic strip of f and the small Wiener norm of u, as in D0 §2. The inverse of the operator on the left preserves \(\mathcal C\): on the two constant eigendirections of L, use convergent past or future geometric series of pullbacks by \(L^{\pm1}\), isometric in the Wiener norm. Hence \(u\in\mathcal C\), and \(e(n\cdot X)=e(n\cdot HX)e(-n\cdot u)\) belongs to it by the exponential series. Trigonometric density proves the assertion; take products for two copies. Fixed enlargements of the windows can be accommodated by initially taking separations \(2N^{.97}\). Uniformity holds for compact families of Wiener functions by finite approximation. In particular, for compact families \(f_i\) on the bare four-torus at centers \(j_i\) separated this way and containing all omissions within a bounded distance,
\[
 \sum_{\mathbf X} B_J(\mathbf X)
                       \prod_i f_i(L^{j_i}\mathbf X)
     = \prod_i\int f_i(H^{-1}z,H^{-1}z)\,dz+o(1).             \tag{D9}
\]
Here \(L^{j_i}\) acts in both coordinates. All the estimates hold for fixed cardinality, uniformly in the actual positions. This limited uniformity is sufficient below.

## D5. The only surviving local obstruction

Here are the squarefree coefficients needed in (R11); K = **bgs_20261212_raw_geometric_skew_cancellation.md**, §§K1–K3 gives a complementary intrinsic evaluation, not needed for the restricted case (D1). For any fixed \(t>1\) in (R9), the logarithm with zero constant term satisfies
\[
 \begin{split}
  \log {\cal M}
   &= h\sum_j \varepsilon_j\,L_{a_j}(L^j\mathbf X)
     +h\sum_j\sum_{r\ge1}\varepsilon_j\varepsilon_{j-r}
           Q_{a_j,a_{j-r},r}(L^j\mathbf X)+o_t(1),             \tag{D10}\\
   \|L_a\|_{\mathcal A}&\le C,\qquad
          \|Q_{a,b,r}\|_{\mathcal A}\le C\vartheta^r,\quad 0<\vartheta<1 .
 \end{split}
\]
Formal index subscripts are cyclic; terms with \(j\equiv j-r\pmod m\) vanish. Coefficients before group restriction are on the infinite bare four-torus. The L family and each fixed-r Q family have compact closure in that Wiener norm. Under (D1),
\[
                L_a(X,X)=0,\qquad Q_{a,b,r}(X,X)=0.          \tag{D11}
\]

For clarity we verify the expansion and the vanishing without differentiating the invariant foliations. Use normalized transfer and line sections of R3. Write
\[
 D_j=E_{j+1}\ell_j+Q_j+s W_j+s^2 V_j+O_t(s^3),\quad
 W_j=W_j^0+\varepsilon_j W_j^a,\quad
 V_j=V_j^0+\varepsilon_j V_j^a.
\]
Here the superscript a designates the inserted **defect**, and \(Q_j\) is the operator complement, distinct from the scalar lag coefficient in (D10). This is one further term of (R8). On the straight contour the centered phase divided by \(s^2\) uses the integral Hessian formula with bounded third real-s derivative times a fixed polynomial by spatial Cauchy; its exponential keeps the Gaussian majorant at the intermediate Taylor parameters. Expand the amplitude in h through degree one with \(O(h^2)\) by EA and in space through the required order. In (R7) all frequencies incur only fixed polynomial costs in the quadratic Taylor remainder in h: along the real shift the integral of \(-\mathcal S_q\) is bounded in imaginary part by the reserved margin, and its positive-order h derivatives are polynomial in the frequencies. The same bounds hold with fixed spatial derivatives on narrower strips. The nonstraight tails and pullback are as in R3. These arguments give the asserted \(O_t(s^3)\) and compactness of the operator-coefficient families by Fourier truncation in a fixed intermediate strip.

By substitution in the cyclic recurrence of R3,
\[
 E'_j=E_j+s\sum_{r\ge1}Q_{j-1}\cdots Q_{j-r+1}W_{j-r}E_{j-r}+O_t(s^2).
\]
The empty product at \(r=1\) is the identity. The order-s residual is zero by oddness and the remainder follows from the bounded linear recurrence inverse. Since \(\ell_j(E'_j-E_j)=0\), no unknown second-order section contributes to the scalar:
\[
 \log g_j=h\left(\ell_{j+1}V_jE_j+
    \sum_{r\ge1}\ell_{j+1}W_jQ_{j-1}\cdots Q_{j-r+1}
                              W_{j-r}E_{j-r}\right)+O_t(s^3).
\]
Subtract the same expression at zero formal variables and sum over j; the complementary logs cost \(O_t(e^{-cm})\). Since \(mh^{3/2}\to0\), this proves (D10), anchoring each linear term at its unique defect date and each quadratic term at the later date. The estimates on unperturbed complement products from R3 hold on the infinite torus and give convergence in the Wiener norm even before restriction. Thus the coefficients are fixed functions of the indicated shifted variables. For the singleton a convergent geometric tail of compact families is again precompact; the lag estimate is immediate.

At a diagonal pair the linear inserted defect \(W_j^a\) vanishes by (D1): at this order only the first variation of \(a((q,p),\ldots)\) in the transverse displacements survives subtraction of \(a_j(\mathbf x_j)K_j\). This proves the two-site assertion and leaves only \(\ell_{j+1}V_j^a E_j\) for the singleton. To see its vanishing explicitly, the order-h amplitude correction in (R7), divided by \(h\) and apart from the factor \(e(\xi q+\eta p)\), is
\[
       -2\pi\eta\,\partial_q B_0+
              2\pi^2 i(\eta^2\mathcal S_{qq}-\xi\eta)B_0
\]
relative to the unchanged factor \(B_h\) times the mode. In the second copy take the Schwarz conjugate at opposite frequency. Thus its first-derivative terms vanish on the diagonal and its second-derivative terms cancel between the two copies: at a real diagonal base their kernels agree at order zero, while their second-derivative coefficients are opposite. Indeed the diagonal Hessian blocks \(D_{11}a,D_{22}a\) are equal by differentiating the two zero gradients along the diagonal. The smoothing (D3) makes no order-h contribution.

The remaining quadratic term is spatial variation of the leading symbol itself. Its two transverse linear displacements are \(c_+=1-i\) and \(c_-=1+i\) times the same real linear map into the \((q,p)\) plane at the same base, using \(p=-\mathcal S_q\). The mixed Hessian term pairs to zero against the left and right zero-parameter sections: it is odd under reflection of just one copy. The pure second derivatives pair identically apart from the factors \(c_+^2,c_-^2\) whose sum is zero. The second displacement and variation of the other scalar factors multiply the vanishing first derivatives. This proves (D11), including complex masks satisfying (D1).

## D6. Summation and general complex masks

Only the following weaker form of (D11) is needed:
\[
      \int L_a(H^{-1}z,H^{-1}z)\,dz=0,\qquad
              Q_{a,b,r}(X,X)=0.                              \tag{D12}
\]
For a fixed bare Wiener test D, apply to a squarefree element \(\sum C_S\varepsilon_S\) the linear functional
\[
             \sum_{S}\sum_{\mathbf X}
                D(\mathbf X) C_S(\mathbf X) B_{[0,m)\setminus S}(\mathbf X).
\]
Its norm on (R9) is bounded by \(C_t\|D\|_{\mathcal A}\) by D2, since \(N^2 t^{-m/(3b)}=o(1)\). Applied to \({\cal M}^{-1}\) it is exactly the left side of (D2) by (R11). Replace \({\cal M}^{-1}\) by the exponential of minus the two displayed sums in (D10), at cost \(o(1)\) since both sums have bounded norm by \(mh=O(1)\). Truncate r at a fixed A and the exponential series at a fixed p. The incurred norm errors are bounded by \(C_t\vartheta^A\) and a convergent exponential-series tail, uniformly. For a term of degree \(d\le p\) in this exponential series the d centers carry \(h^d\). Tuples of centers with some mutual cyclic distance less than \(2N^{.97}\), or within that distance of the fixed D-window at zero, cost at most \(C_{A,p} h^d m^{d-1}N^{.97}=o(1)\) if \(d\ge1\). No such exclusion is needed at \(d=0\).

On the other tuples the squarefree support sets are disjoint, and every omission is within A of its center. Apply (D9) to the d local coefficients and D. Each nonconstant term gives zero in the leading product by (D12). The uniform errors sum to \(o(1)\) since \(h^d m^d=O(1)\). The constant term is the right side of (D2) by (D9), including a test at zero. Undo the two cutoffs after taking \(N\to\infty\). This proves (D2). Compact-test uniformity follows by the uniform Wiener bound and finite approximation.

**Extension dropping (D1).** The independent geometric calculation K (K1)–(K9) proves (D12) under R1 alone, with the weaker smoothing there (\(\sigma=0\)). More explicitly the mixed two-site term still vanishes by opposite normal gradients, separate reflection and \(c_+^2+c_-^2=0\). The singleton is now
\[
        L_a(X,Y)=-\frac1{2i}\big[(\mathcal D_1-\mathcal D_2)a\big](HX,HY),
 \qquad
        \mathcal D f=\operatorname{div}(P_s J\nabla_{\rm flat} f)
\]
with \(P_s\) the stable projection along the unstable line and \(J\) the standard Hamiltonian matrix. The skew part of \(P_s J\) is constant, so \(\mathcal D\) is bilinearly self-adjoint for area and the singleton integral is zero by tensor approximation. Thus, using K, **the whole result holds for every mask in R1**, including nonzero imaginary normal derivative. The proof under (D1) above is independent of K. In both cases the exact comb interface is (D9) at separation \(2N^{.97}\); no \(\sqrt m\)-scale separation is required.

## D7. Every off-diagonal family claimed in D1

By the positive estimate I (1) and area Gibbs periodic convergence, for any continuous D on the bare torus,
\[
       \sum_X|\beta(HX)|^2 D(X,X)
                   \longrightarrow \int D(H^{-1}z,H^{-1}z)\,dz .
\]
This is an absolute-weight calculation. At equal roots the product of all masks is exactly 1. Nontrivial primitive rotations are exponentially small by R7; the proper-period part of the squared diagonal is also exponentially small. We still have to delete pairs containing an imprimitive root at the \(o(1)\) scale, not just \(O(1)\).

For an arbitrary fixed target orbit use the single-root anti-Wick construction of R with masks \(a_j(\cdot,y_j)\) or the reversed slices. We claim its raw one-root bound improves to
\[
                 C N \exp(-c N^{.1}/\log N)
                                      \|D\|_{\mathcal A_m}. \tag{D13}
\]
Indeed a near-isometric input v on a fully retained b-block would give a pure-state vector in the equal-fibre matrix space. More precisely, if \(v_{j+1}=V_j A_jv_j,\ \|v_0\|=1,\ \|v_b\|\ge1-N^{-.9}\), put \(w_j=v_jv_j^*\) so \(\|w_j\|_{\rm HS}=\|v_j\|^2\). With \(d\mu_j=\langle v_j,dM v_j\rangle\) and \(b_j=\|v_j\|^2-\|A_jv_j\|^2\), the slice loss gives \(\int d(x,y_j)^2 d\mu_j(x)\le C b_j\) and \(\|(A_j-I)v_j\|\le C\sqrt{b_j}\) by R1. The product-frame expectation of \(V_0(x,x')\) from R4 on \(w_j\) is \(\int V_0(x,x')\,d\mu_j(x)d\mu_j(x')\le C b_j\) by the triangle inequality. By (R12)–(R14) the same low-frequency cutoff and propagation estimates apply to the \(w_j\): each tail is \(O(N^{-1/20})\), and the error replacing \(w_{j+1}\) by \(\mathcal V w_j\) is \(O(\sqrt{b_j})\). The telescoping argument of R6 would give
\(\|P_R^{\rm cl}\mathscr U^{b-1}P_R^{\rm cl}\iota_0 w_0\|\ge1-o(1)\).
But now the twist **difference** is zero at all dates. The constant vector is mapped exactly to itself by this classical compression and exhausts (R15), so its orthogonal complement has operator norm \(o(1)\). The constant component of \(\iota_0 w_0\) has magnitude \(1/\sqrt N\). This contradiction bounds even the **first** singular value of every full one-root b-block by \(1-N^{-.9}\). Multiply block bounds, including omissions and the squarefree inverse tail exactly as in R6, to obtain (D13) for all character fibres and hence every Wiener test.

The single-root imprimitive absolute mass is \(O(1)\). Hence pairs with the **first** root imprimitive and arbitrary second root, and the reversed condition, each cost \(o(1)\) in signed total by slicing D and applying (D13). For their intersection one cannot use a signed inclusion estimate without checking the overlap. In fact it has absolute mass \(o(1)\) after damping. The imprimitive absolute measure is bounded by a constant times the positive area-Gibbs periodic measure of period \(m/2\) if m is even, plus an exponentially small remainder, by I §1. This bound holds after shifting any date by periodic invariance; for odd m only the remainder occurs. The half-period measures converge to nonatomic area, hence their integrals of \(\exp(-cm d(x,z)^2)\) tend to zero uniformly in z, by compactness (first use fixed-radius balls, then let the radius decrease). By the arithmetic-geometric mean,
\[
               \prod_j |a_j(x_j,y_j)|
                    \le m^{-1}\sum_j e^{-cm d(x_j,y_j)^2}.
\]
Integrating with both imprimitive measures gives the claim. Inclusion–exclusion is now legitimate. This proves the restrictions and all raw conclusions in D1. In particular for \(D=1\) the sole main term at each offset really is the corresponding rotation of the same primitive orbit, up to \(o(1)\).
