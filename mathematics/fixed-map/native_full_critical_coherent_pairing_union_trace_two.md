# Full critical coherent hard pairing union has monitored trace two

**Registry:** BGS-TRACE-1277.

**Theorem.** Fix any \(C_0<\infty\) and any \(0<a<1\). For the literal native fixed-coupling map, let \(Q_N=(\operatorname{Ad}U_N)^{\otimes2}\), \(P_A=P_{N,r}\otimes P_{N,r}\) its individual hard centered Weyl-pair aperture at radius \(0\le r\le C_0\sqrt N\), \(P_B=\mathcal S_R P_A\mathcal S_R\) the exact right-swap pairing, and \(P_U\) the exact orthogonal projection onto the span of their ranges. Then for all sufficiently large N the full genuine coherent hard compression \(D_U=P_UQ_NP_U\) has precisely two algebraic eigenvalues in \(|z|\ge1-N^{-a}\), namely its exact permutation invariants at z=1. Consequently for every fixed band \(m\asymp N\),
\[
                         \operatorname{Tr}D_U^m
                         =2+O(N^4e^{-c N^{1-a}}).
\]
All radii up to any fixed multiple of the uncertainty-limited scale \(\sqrt N\) are allowed, even where the two pairing ranges have nonvanishing mutual angle and cross norms. Arbitrary coherent switches inside the true union compression are included. No operator norm convergence at those times and no evaluation of trajectories outside this selected union or of the full unmarked native BGS statistic is claimed. This is an extension of the independently audited subcritical union theorem and the critical Gram/mixed-size overlap estimates.

The new ingredient is a uniform free endpoint escape for the exact *cross ranges themselves* at a short logarithmic clock, based on the true critical relative cotangent limit with **scaled total derivatives**, followed by invariant-Schur-subspace estimates. This does not concatenate hard projectors into free evolution or into a soft HDE by monotonicity.

## 1. Hybrid critical-scale quantitative cotangent sampling

Use the exact integral ordinary Weyl coordinates \(u=v_1,w=v_1+v_2\), and reference scale \(s=\lfloor\sqrt N\rfloor\), irrespective of the aperture radius r. The paired generator and limiting cotangent pullback are those of native_bounded_product_tangent_lift_and_low_total_near_invariants §§1–2:
\[
 \begin{split}
 (A_N^{(2)}F)_{w,u}=2iN\sum_k g_k\,[&
 \sin(\pi[k,u]/N)(F_{w-k,u-k}-F_{w-k,u})\\
 &+(\sin(\pi[k,u]/N)+\sin(\pi[k,w-u]/N))F_{w-k,u}].
 \end{split}
\]
This is the exact ordinary central-chart identity; globally the Hermitian generator has norm \(\le C N\), including finite aliases. Write \(f(\theta,x)=\sum_w f_w(x)e(w\cdot\theta)\), with \(x=u/s\) the real relative variable, and \(J_{N,s} f\) for the exact centered sampling \(s^{-1}f_w(u/s)\). Let
\[
 \mathfrak h_{D,s}(f)^2=
   \sum_{w\in\mathbb Z^2}(1+|w|/s)^{2D}
       \sum_{|\gamma|\le D}\|\langle x\rangle^D
                         \partial_x^\gamma f_w\|_{L^2(\mathbb R^2)}^2 .
\]
This is equivalent, uniformly in s, to a finite collection of weighted \(L^2\) norms of \(s^{-|\alpha|}\partial_\theta^\alpha\partial_x^\gamma f\) with \(|\alpha|,|\gamma|\le D\), weight \(\langle x\rangle^D\), by Fourier Parseval. We will use sufficiently large but fixed D, allowing enlargement of D to absorb all fixed weight/derivative factors. Unlike the earlier seminorm this one permits total Fourier frequencies proportional to s without a polynomial-in-N penalty.

For any smooth compact-x family with every support lying in radius \(N/(100 C s)\), where fixed C accommodates the bare step and kick, there is fixed sufficiently large D such that the exact one-step estimate is
\[
 \|Q_N^\pm J_{N,s}f-J_{N,s}\mathcal Q_\infty^\pm f\|
       \le C s^{-1}\left[\mathfrak h_{D,s}(f)
                   +\sup_{t\in[-\tau,\tau]}\mathfrak h_{D,s}(f_t)\right].       \tag{10}
\]
Here \(f_t\) includes the appropriate single fixed classical bare pullback and intermediate kick pullbacks in the signed step; \(\mathcal Q_\infty\) is the exact native cotangent-lift pullback before the earlier fixed low-total truncation. We justify the stronger seminorm explicitly.

For relative sampling, the elementary cell Sobolev bound gives \(\sum_u s^{-2}|g(u/s)|^2\le C\|g\|_{H^2}^2\). Indeed rescale each square cell of side \(1/s\) to a unit cell, estimate the center point by the local order-two Sobolev norm in dimension two, and sum. This also gives the piecewise-constant interpolation estimate
\[
 \|I_s J_s g-g\|_{L^2(\mathbb R^2)}
                                 \le C s^{-1}\|g\|_{H^2(\mathbb R^2)} ,
\]
where \(I_s J_s g\) equals \(g(u/s)\) on the square centered there. Apply the unit-cell Sobolev bound to the difference from the cell average and Poincaré on each cell: the error per cell is bounded by \(C(s^{-1}\|\nabla g\|_{\rm cell}+s^{-2}\|D^2g\|_{\rm cell})\). Weighted versions used below follow by the uniform comparability of fixed polynomial weights within a cell. These estimates apply in squared sum over w, with no dimension factor. All relevant compact x supports lie inside the sampled fundamental cell.

Restrict first to a central w Fourier cutoff \(|w|\le N/C'\) for fixed C' large enough to accommodate bare and elementary shifts. For each generator k, replace \(N\sin(\pi[k,u]/N)\) by \(\pi s[k,x]\) in the first grouped term. The sine error is at most \(C s(s/N)^2|x|^3\), multiplied by the difference of samples in x by \(k/s\), which is \(O(s^{-1})\) times the averaged first derivative. The difference itself equals its first derivative term with error \(O(s^{-2})\) times averaged second derivatives. Thus the first grouped continuum differential error is bounded after sampling by \(C(s^{-1}+(s/N)^2)\) times the weighted relative derivative norms. Shifted samples are controlled by the same cell bound uniformly in the bounded fractional cell shifts and by the ordinary integral Taylor remainder. For the second grouped term the improved, crucial estimate follows from \(\sin t+\sin(v-t)=2\sin(v/2)\cos(t-v/2)\):
\[
 \left|N\big(\sin(\pi[k,u]/N)+\sin(\pi[k,w-u]/N)\big)
                 -\pi[k,w]\right|
                      \le C |w|(|u|+|w|)^2/N^2.
\]
This uses the cubic sine and quadratic cosine remainders, valid with a uniform inequality also at the edges of the retained central region. In the scaled norm its coefficient is at most
\[
       C(s^3/N^2)(|w|/s)(|x|+|w|/s)^2=O(s^{-1})
                         (|w|/s)(|x|+|w|/s)^2,
\]
since \(s\asymp\sqrt N\). Thus the continuum generator (2) in the earlier note has sampled error \(O(s^{-1})\mathfrak h_{D,s}(f)\), without paying derivatives of size s in an unscaled total norm. All sums over k are fixed finite, and the w shift by k changes the scaled weights by bounded constants.

For the discarded large w Fourier tail the same sampling estimate and the factor \((1+|w|/s)^{-D'}\) on \(|w|\ge N/C'\) give an ordinary norm loss \(O((s/N)^{D'}\mathfrak h_{D,s}(f))\) for any needed fixed D' by taking D large. Multiplying such a tail by the true globally finite generator costs only \(C N\), hence fits the \(O(s^{-1})\) error; the continuum differential generator has at most first w and relative derivatives with polynomial x weights and its high-w sampled tail is handled by choosing D larger once. The bare linear permutation and its inverse are exact on the central chart and all seam-related tail errors are likewise covered by this bound. Finite unitarity and Duhamel along the exact complete cotangent kick flow prove (10), with the same argument for the inverse ordering/time. This compares the true finite native step, not an independently chosen scalar map.

For future use, if the initial compact relative support is bounded independently of N, the continuum iterates \(f^{(j)}=\mathcal Q_\infty^j f\) have support radius at most \(Ce^{C|j|}\), including the fixed intermediate kick flows, and for each fixed D
\[
                 \mathfrak h_{D,s}(f^{(j)})
                   \le C_D e^{C_D |j|}\mathfrak h_{D',s}(f)                 \tag{11}
\]
for one larger but fixed D'. Indeed the base map \(\mathscr F^j(\theta)\) has each fixed derivative bounded exponentially in \(|j|\); its cotangent matrix \(M_j(\theta)=(D\mathscr F^j(\theta))^{-T}\) is linear in the entries of \(D\mathscr F^j\) in dimension two with determinant 1, so its fixed derivatives obey the same type of bound. Chain rule for \(f(\mathscr F^j(\theta),M_j(\theta)x)\) and its signed version costs an exponential times fixed powers of x. Importantly a relative x derivative never hits the base argument \(\mathscr F^j(\theta)\), and a total derivative of order p can produce a total derivative of f of order at most p; the factor \(s^{-p}\) is no larger than \(s^{-t}\) for t≤p. Thus no extra s power enters the hybrid norm. Change variables by the volume-preserving cotangent transformation to bound weighted \(L^2\) norms and enlarge D' for the finitely many weights. This proves (11) without a derivative loss at each iteration.

## 2. Exact cross source: critical relative band and controllable hard boundary smoothing

Let \(\widetilde r=C_*(1+r)+C_{**}\log N\) be the independently audited one-step enlargement, valid for \(Q_N,Q_N^{-1}\), with true outside norm \(O(N^{-10})\) from either pairing. Both r and \(\widetilde r\) are \(O(s)\) uniformly. For an arbitrary unit input v it suffices to analyze
\[
                            Y=P_A\mathcal S_R P_{A,\widetilde r}v .        \tag{12}
\]
Indeed static cross PA PB has this form with smaller right aperture, followed by the exact unitary S. Dynamic cross PA \(Q_N^\pm\) PB is within \(O(N^{-10})\) of \(P_A P_{B,\widetilde r} Q_N^\pm P_B\), also of form (12) with a right contraction. B-left cross sources are the exact S conjugates, and S commutes with Q and the union projection, so it is enough to control (12) at both output pairings.

Fix total w, where the left aperture is \(D_{r,w}=\{u:|u|_*\le r,|w-u|_*\le r\}\), so \(|w|\le C s\). The exact ordinary swap formula from the audited double-near and critical localization notes is \(S_w=J_w M_w^*\mathcal F_J M_w J_w\). Both seam signs equal1 on the retained apertures. Round the outer \(M_w^*\) to a nearest actual grid modulation \(\overline M_w^*\), with \(O(s/N)=O(s^{-1})\) norm error on the left compact support. Before applying the left hard aperture the vector
\[
      y_w=\overline M_w^*\mathcal F_J M_w E_{\widetilde r,w}v_w
\]
has exact centered relative discrete Fourier support \(|\ell|\le C s\), because the input relative support is \(O(s)\), \(\mathcal F_J\) is the finite symplectic Fourier, and the modulation shifts the band by \(O(|w|)\). Keep only \(|w|\le C s\) as necessary (the other left apertures vanish). This y has norm ≤1. Thus (12) equals \(P_A y+O(s^{-1})\) in ordinary vector norm uniformly.

For \(d_N=N^{-d}\) with fixed small d>0 to be chosen, approximate each ordinary scaled set \(D_{r,w}/s\) by a scalar \(0\le q_w(x)\le1\) obtained by convolving its indicator with a fixed smooth probability bump of radius \(d_N\). All these q_w have support in a fixed square, and derivatives of order k are \(O_k(d_N^{-k})\) uniformly, including if the set is empty or its width is small. Take the real adapted-ball intersection to define the set before convolution; the exact finite centered left aperture is its lattice sampling. The difference between its sampled indicator and \(q_w(u/s)\) is supported in a boundary strip containing at most \(C(d_N s^2+s+1)\) relative lattice points, uniformly in w and even for radii much smaller than s. This is the same elementary fixed-ball boundary neighborhood count as in critical cross localization §1 (intersections cost the union of the two boundary strips; use unit cell padding). The exact Fourier band projector of y_w has rank \(O(s^2)\) and constant diagonal rank/\(N^2\); the resulting difference acting on this band has Hilbert–Schmidt and thus operator norm
\[
                           O((d_N+s^{-1})^{1/2})
\]
on each total block, since \(s^4/N^2=O(1)\). No sum over w in the operator norm. This bound avoids demanding an untrue small commutator for an arbitrary hard-boundary state.

Use the exact relative Fourier interpolation of the band vector:
\[
   f_w(x)=q_w(x)\frac{s}{N}\sum_{\ell}
                   \widehat y_{w,\ell}\,e(\ell\cdot s x/N),
                 \qquad f(\theta,x)=\sum_w f_w(x)e(w\cdot\theta),
\]
where the finite relative transform is normalized \(N^{-1}\sum_u e(-\ell\cdot u/N)y_{w,u}\). The periodic interpolation before q_w has period \(N/s\) in x, Fourier frequencies bounded by a fixed constant in scaled x, and \(L^2\) norm on one period equal to \(\|y_w\|\) by exact Parseval. Therefore multiplying by the compact q_w and taking fixed derivatives gives \(\mathfrak h_{D,s}(f)\le C_D d_N^{-D}\) (enlarge the fixed power if needed), since \(|w|\le Cs\). The interpolant is smooth in θ and x, irrespective of q_w's dependence on the discrete w. By exact Fourier inversion \(J_{N,s}f\) equals the q_w-multiplied finite y. Thus
\[
                         \|Y-J_{N,s}f\|
                                  \le C(d_N+s^{-1})^{1/2}.                \tag{13}
\]
This is uniform over the whole finite unit sphere. Its \(\theta\)-scaled Sobolev bound, rather than an ordinary large w derivative bound, is precisely what is needed at critical total aperture.

## 3. Free cotangent escape from either critical pairing, including swapped output

By hyperbolicity in a uniformly bounded invariant covector basis and determinant one, each \(M_j(\theta)\) has one singular value at least \(c\rho^{|j|}\) and the other at most \(C\rho^{-|j|}\), with fixed \(\rho>1\), uniformly for both signs. This follows by applying the uniformly expanding covector direction, then area preservation. The images of fixed bounded x balls under \(M_j\) and under \(M_j^{-T}\) are contained in strips of width \(O(\rho^{-|j|})\) with orientation possibly depending on θ.

For any \(g\in H^1(\mathbb R^2)\), the squared \(L^2\) mass in any such strip of half-width h is at most \(C h\|g\|_{H^1}^2\), uniformly in its orientation: in orthogonal coordinates take the one-dimensional Sobolev sup bound along the narrow variable for almost every value of the other variable and integrate. For the exact continuum cotangent pullback \(f^{(j)}(\theta,x)=f(\mathscr F^j\theta,M_j(\theta)x)\), determinant-one change of variables in x and invariant area in θ consequently give
\[
 \|\mathbf1_{|x|\le C_1} f^{(j)}\|_{L^2}
             \le C_{C_1}\rho^{-|j|/2}\|f\|_{L^2_\theta H^1_x}.
                                                                         \tag{14}
\]
Similarly its partial Euclidean Fourier transform in x satisfies
\[
 \widehat{f^{(j)}}(\theta,b)
             =\hat f(\mathscr F^j\theta,M_j(\theta)^{-T}b),
\]
exactly, with no determinant factor. The same strip estimate therefore gives
\[
 \|\mathbf1_{|b|\le C_1}\widehat{f^{(j)}}\|_{L^2}
           \le C_{C_1}\rho^{-|j|/2}\|\hat f\|_{L^2_\theta H^1_b}.           \tag{15}
\]
Both initial right norms are bounded by \(C d_N^{-1}\) by the compact smooth interpolation above (the second even has uniform bound from compact x support). These estimates exploit both conjugate bounded outputs rather than incorrectly assuming that a small x aperture implies a small dual aperture.

We verify their finite output counterparts. If the continuum relative support radius is \(o(N/s)\), the exact \(P_A J_{N,s} f^{(j)}\) is obtained by removing some samples, all with \(|u/s|\le C_2\), and some centered w. Apply the cell interpolation estimate in §1 to each Fourier component. Its norm is bounded by the continuum \(L^2\) norm of \(f^{(j)}\) within \(|x|\le C_2+1\), plus \(C s^{-1}\mathfrak h_{D,s}(f^{(j)})\). The total w summation only increases that continuum norm.

For the B output use \(\|P_B J f^{(j)}\|=\|P_A \mathcal S_R J f^{(j)}\|\). Left support forces centered \(|w|\le C_2 s\), and \(J_w=1\) there and throughout the central relative support of the sampled profile. The outside M phase is harmless. The inner \(M_w\) is exactly multiplication by a fixed ordinary real-frequency modulation \(e([w,sx]/(2N))\) of the continuum profile before sampling, shifting its relative Euclidean Fourier argument by \(O(|w|s/N)=O(1)\). No rounding or half-phase is discarded. The \(1/N\) finite Fourier followed by sampling factor \(1/s\) is precisely
\[
 \frac1{Ns}\sum_{u\in\mathbb Z^2}
      e([u,\ell]/N+[w,u]/(2N)) f^{(j)}_w(u/s)
        =\frac{s}{N}\sum_{k\in\mathbb Z^2}
                       \widehat{f^{(j)}_w}(\xi_{w,\ell}+s k),
                                                                         \tag{16}
\]
by ordinary Poisson summation (appropriate fixed J/sign in \(\xi\)); extension to all integer u is exact by central compact support. The leading sampled frequency \(\xi_{w,\ell}\) has a w-dependent bounded shift and mesh \(s/N\), and is contained in a fixed bounded box on the left aperture \(|\ell|\le C_2 s\). For all nonzero k the ordinary Fourier bound
\(|\hat g(\xi+s k)|\le C_D(1+s|k|)^{-D}\|g\|_{W^{D,1}}\) holds uniformly here. Its summed aliases after the \(s/N\) factor and \(\#\ell=O(s^2)\) have norm at most \(C_D s^{-D}\mathfrak h_{D',s}(f^{(j)})\), by weighted \(L^2\) Cauchy-Schwarz controlling \(W^{D,1}\) and squared sum over w. The shifted-grid leading terms in (16) are compared by the same cell interpolation estimate, now of mesh \(s/N\asymp s^{-1}\), applied to \(\widehat{f^{(j)}_w}\) on the bounded frequency box. Its order-two derivatives correspond to weights in x and are controlled by the hybrid seminorm. Summing in w and discarding unnecessary output components gives
\[
  \|P_B J f^{(j)}\|\le
        \|\mathbf1_{|b|\le C_3}\widehat{f^{(j)}}\|_{L^2}
                      +C s^{-1}\mathfrak h_{D,s}(f^{(j)}).
\]
This checks the finite dual endpoint, including chirps, ordinary signs, grid offsets and normalization, without imposing an extra total cutoff at intermediate times.

Now choose \(j_N=\lfloor c_0\log N\rfloor\) with fixed sufficiently small \(c_0>0\). From (11) guarantee central support \(s e^{C|j|}\ll N\) throughout \(|j|\le j_N\). Sum the true one-step (10) for those continuum iterates using finite unitarity to obtain
\[
 \|Q_N^{\pm j_N}J f-J f^{(\pm j_N)}\|
       \le C j_N s^{-1} e^{C_D j_N} d_N^{-D'}
\]
with one fixed D' and similarly the just-proved finite endpoint comparison errors. Choose \(c_0\) first so \(C_D c_0<1/8\), then d>0 so \(D'd<1/8\) and \(d<c_0\log\rho/4\). This makes the accumulated native error \(O(N^{-\eta_1})\) for some \(\eta_1>0\), while the continuum (14),(15) bound \(C\rho^{-j_N/2} d_N^{-1}\) is also inverse-power small. The hard boundary error (13) is inverse-power small as well. We have proved the exact uniform actual free-cross operator bound
\[
 \|P_A Q_N^{\pm j_N}Y_{\rm op}\|
    +\|P_B Q_N^{\pm j_N}Y_{\rm op}\|=O(N^{-\eta}),
            \quad Y_{\rm op}=P_A\mathcal S_R P_{A,\widetilde r},
                                                                         \tag{17}
\]
with fixed \(\eta>0\). This was a single smooth approximation of the cross entry followed by genuine free evolution, not a growing chain of smoothed hard projectors. The exact critical Gram estimate from native_critical_pairing_cross_full_diagonal_localization §4 gives uniformly bounded \(G^{-1}\) for every fixed \(C_0\), hence
\(\|P_U v\|^2\le C_{C_0}(\|P_A v\|^2+\|P_B v\|^2)\). Combining with the initial cross reduction and S commutation yields
\[
      \boxed{\ \|P_U Q_N^{\pm j_N} X\|=O(N^{-\eta})\ }                   \tag{18}
\]
for every actual cross operator \(X=P_A P_B,P_B P_A,P_A Q_N^\pm P_B,P_B Q_N^\pm P_A\) (and any fixed enlargement used in the proof). This is the complete free-cross escape needed below. It does not say \(Q_N^{j_N}\) takes the whole union outside itself.

## 4. Near-unit Schur subspace forces negligible cross coupling

Set \(\varepsilon_N=N^{-a}\), and let E be the orthogonal projection onto the generalized invariant spectral subspace of the true \(D_U\) for \(|z|\ge1-\varepsilon_N\), algebraic rank \(M\). Exactly as in the global Green near-unit Schur argument,
\(\|E Q_NE\|_{\rm HS}^2\ge(1-\varepsilon_N)^2 M\) by triangularization on this invariant subspace and \(E\le P_U\). Unitarity gives both forward and inverse one-step leakage \(\|(I-E) Q_N^\pm E\|_{\rm HS}\le\sqrt{2\varepsilon_N M}\) (adjoint compression has the same HS norm). Induction yields \(\|(I-E) Q_N^{\pm j} E\|_{\rm HS}\le j\sqrt{2\varepsilon_N M}\). Equivalently
\[
              \|Q_N^j E Q_N^{-j}-E\|_{\rm HS}
                                     \le2|j|\sqrt{\varepsilon_N M}
\]
by expanding the squared HS distance of the two orthogonal projections (twice the squared leakage).

For any of the actual cross blocks X above, its adjoint is also one of them. Using (18) gives
\[
 \begin{split}
 \|X E\|_{\rm HS}
   &\le\|XQ_N^{j_N}E Q_N^{-j_N}\|_{\rm HS}
                         +2\|X\| j_N\sqrt{\varepsilon_N M}\\
   &\le \sqrt M\,\|X Q_N^{j_N}P_U\|
                         +2j_N\sqrt{\varepsilon_N M}\\
   &\le C(N^{-\eta}+j_N N^{-a/2})\sqrt M
      =:\delta'_N\sqrt M .                                  \tag{19}
 \end{split}
\]
Here the free endpoint in the middle is exactly the adjoint of \(P_U Q_N^{-j_N}X^*\), so its norm bound is legitimate. This is an averaged, algebraic-rank-uniform statement even for a highly nonnormal D_U. In particular \(\delta'_N\) is inverse-power small up to a logarithm, not just o(1).

To pass this to the exact coherent union rather than treating the two ranges as orthogonal, on their external direct sum use synthesis \(\mathcal E(x,y)=x+y\), \(G=\mathcal E^*\mathcal E\), \(K=G-I\), \(J=\mathcal E G^{-1/2}\) the exact isometry onto union, and
\[
    D_0=\operatorname{diag}(P_A Q_NP_A,P_B Q_NP_B),\quad
    C=\mathcal E^*Q_N\mathcal E-D_0,\quad
    Z=J^*D_UJ .
\]
Here K and C consist of the static and dynamic off-diagonal cross restrictions respectively; all auxiliary operators and \(G^{\pm1/2}\) have uniformly bounded ordinary norm by the strict fixed-critical Gram estimate. Let \(P=J^* E J\), orthogonal projection of rank M with Z-invariant range. Since \(\mathcal E^* E J=G^{1/2}P\), the two components of \(K G^{1/2}P\) are precisely the two static cross projections applied to E J, and the components of \(C G^{1/2}P\) the dynamic cross restrictions applied to E J. Thus each HS norm is \(O(\delta'_N\sqrt M)\) by (19). Commutation of K with G and uniform inverse bounds give \(\|K P\|_{\rm HS}=O(\delta'_N\sqrt M)\). Functional calculus yields \(G^{1/2}-I=(G^{1/2}+I)^{-1}K\), so \(\|(G^{1/2}-I)P\|_{\rm HS}\) has the same bound. Therefore \(\|C P\|_{\rm HS}\le\|C G^{1/2}P\|_{\rm HS}+\|C(I-G^{1/2})P\|_{\rm HS}\) is also that small.

The exact synthesis identity \(D_0+C=G^{1/2} Z G^{1/2}\) gives
\[
               Z-D_0=C-(G^{1/2}-I)Z-G^{1/2}Z(G^{1/2}-I).
\]
Since \(ZP=PZP\) and Z contracts, its first G correction on P is bounded in HS by \(\|(G^{1/2}-I)P\|_{\rm HS}\); the other correction is bounded by uniform ordinary G norm times the same HS bound. Thus
\[
                           \|(Z-D_0)P\|_{\rm HS}
                                   \le C\delta'_N\sqrt M.                \tag{20}
\]
Crucially this is only required *on the true near-unit invariant subspace*, not a small global operator perturbation (which can fail at the critical radius).

## 5. Exact count two and Heisenberg monitored signed trace

The audited scalar classical compressed comparison and projection-loss telescope in native_critical_pairing_hard_chord_monitors_exact_trace §5.1–2 gives, at every fixed \(r\le C_0\sqrt N\), a length \(L=O(\log^2(2+r))\) at which the two individual pairing blocks in the external orthogonal direct sum have nonscalar/swap norm at most any chosen fixed \(\zeta>0\). In fact the central comparison error is \(O((1+r)^3/N^2)=O(N^{-1/2})\) and tends to zero even multiplied by L, while each classical block gap can be iterated a larger fixed multiple to attain \(\zeta\). The two exact scalar/swap invariants give an external orthogonal rank-two projector \(P_0\).

Both Z and \(D_0\) contract. Their Lth-power difference **on P** is bounded in HS by
\[
 \|(Z^L-D_0^L)P\|_{\rm HS}\le L\|(Z-D_0)P\|_{\rm HS}
                                      \le C L\delta'_N\sqrt M ,
\]
using the exact difference-of-powers telescope with \(D_0\) on the left and \(Z^jP=P Z^jP\) on the right. This is why only the restricted cross bound (20) was needed. The Schur lower bound on the actual invariant subspace gives
\[
    (1-\varepsilon_N)^L\sqrt M
           \le\|Z^L P\|_{\rm HS}
           \le \sqrt2+\zeta\sqrt M+C L\delta'_N\sqrt M .
\]
Here \(L\varepsilon_N=o(1)\) and \(L\delta'_N=o(1)\) uniformly; choose e.g. \(\zeta=1/20\). For any \(M\ge3\) this inequality is impossible eventually since \((1-\zeta-o(1))\sqrt3>\sqrt2\). The two exact invariant physical directions are independent and lie in the actual union (the identity pairing scalar and its exact right-swap invariant), so \(M\ge2\). Hence precisely \(M=2\), with both algebraic eigenvalues equal 1. This conclusion uses neither normality of the compression nor just the number of approximate eigenvectors.

Finally the signed trace of any finite matrix power is the sum of its algebraic eigenvalue powers, irrespective of Jordan blocks. All noninvariant eigenvalues have modulus \(<1-N^{-a}\); their number is at most \(N^4\). On any fixed \(m\asymp N\) band the trace is exactly two plus an error bounded by \(N^4(1-N^{-a})^m\le N^4e^{-cN^{1-a}}\). Thus the complete true critical hard pairing-union monitored statistic is rigorously evaluated, including direct and alternating coherent transitions. The proof does not show an ordinary operator norm estimate for that high power, nor that the full native unmarked tensor transfer visits/stays in this critical union.



## 6. Supercritical logarithmic enlargement: exact count two through \(\sqrt{N\log N}\) with a small fixed coefficient

The preceding theorem extends beyond every fixed critical multiple. For each fixed \(0<\nu<1/2\), all radii
\[
                              r\le \sqrt N(1+\log N)^\nu
\]
have the same exact count two in \(|z|\ge1-N^{-a}\) and resulting trace conclusion, for every fixed \(0<a<1\). In fact for every such a there exists \(c_a>0\) sufficiently small that the conclusion holds uniformly at
\[
                              r\le c_a\sqrt{N\log N}.                    \tag{21}
\]
No polylog factor loss occurs in the final trace estimate. The additional argument is an explicit quantitative strict Gram angle and tracking of its conditioning; no external uncertainty theorem or unverified time-bandwidth asymptotic is needed.

### 6.1. Elementary quantitative square-compressed Fourier uncertainty

For any \(R\ge1\), let \(F(x)=\int_{-R}^R f(t)e(-xt)\,dt\) with \(\|f\|_2=1\). Put \(\epsilon=\int_{|x|>R}|F(x)|^2\,dx\), so \(\int_{\mathbb R}|F|^2=1\). There is a universal \(C_2<\infty\) such that \(\epsilon\ge e^{-C_2 R^2}\). To prove it, compact support and Cauchy-Schwarz give for every real x
\[
                  |F^{(k)}(x)|\le \sqrt{2R}(2\pi R)^k .
\]
Take an integer \(D=\lceil C_3R^2\rceil\) with a sufficiently large universal \(C_3\). Choose \(D+1\) disjoint subintervals of \((R,2R)\), each of length \(h=R/[3(D+1)]\), with gaps at least h. In each pick a point \(x_j\) such that \(|F(x_j)|\le(\epsilon/h)^{1/2}\), by its squared integral bound; continuity allows this (or an arbitrarily small increase in the bound). Ordered points then satisfy \(|x_j-x_i|\ge h|j-i|\). Let \(P_D\) be the ordinary complex interpolation polynomial at these points. For \(|x|\le R\), each numerator factor in its Lagrange basis is at most \(3R\), and the denominator product at \(x_j\) is at least \(h^D j!(D-j)!\). Hence the sum of absolute Lagrange basis factors is at most
\[
       (3R/h)^D\, 2^D/D!\le C_4^D ,
\]
by \(D!\ge(D/e)^D\). Thus \(\sup_{[-R,R]}|P_D|\le C_4^D(\epsilon/h)^{1/2}\). The standard real-variable polynomial interpolation remainder, applied separately to real and imaginary parts of F (or equivalently the integral divided-difference remainder), is bounded for \(|x|\le R\) by
\[
  2\sqrt{2R}\frac{(2\pi R)^{D+1}(3R)^{D+1}}{(D+1)!}
       \le 2\sqrt{2R}\left(\frac{6\pi e R^2}{D+1}\right)^{D+1}.
\]
Choose the universal \(C_3\) so this is less than \(1/(4\sqrt R)\) for all \(R\ge1\). If \(\epsilon\ge1/2\), the asserted lower bound is automatic after increasing \(C_2\). Otherwise Plancherel implies \(\sup_{[-R,R]}|F|\ge1/(2\sqrt R)\). Therefore
\[
          \frac1{4\sqrt R}\le C_4^D
                                   \sqrt{3(D+1)\epsilon/R},
       \qquad
          \epsilon\ge \frac{C_4^{-2D}}{48(D+1)}
                           \ge e^{-C_2 R^2}
\]
for a universal \(C_2\), proving the claim. This applies to arbitrary \(L^2\) supported f: its compact support is \(L^1\), all the stated derivatives exist by the elementary integral formula, and complex interpolation is handled exactly as above.

Consequently the one-dimensional normalized Euclidean Fourier compression to \([-R,R]\) has squared norm at most \(1-e^{-C_2R^2}\). The two-dimensional symplectic Fourier on a square is, up to a signed interchange of coordinates preserving the square, the tensor product of the two ordinary one-dimensional Fourier transforms, so its square-compressed **norm** is at most \(1-e^{-C_2 R^2}\).

We make the discrete conversion uniform for growing R. In the actual fixed-w kernel comparison of critical cross localization §4, enclose both relative apertures in the square \(|u|_\infty\le R\sqrt N\) with \(R=C_5\max(1,r/\sqrt N)\), fixed adapted-norm equivalence \(C_5\). Outer modulations commute with the exact coordinate apertures and do not change their norm; the exact swap Fourier entries are still \(N^{-1}e([u,u']/N)\). Embed the finite square into \(L^2(\mathbb R^2)\) by unit-normalized step functions on cells of side \(h=N^{-1/2}\), as before. Compare its piecewise constant kernel with the Euclidean compressed Fourier kernel on \([-R,R]^2\). On the common interior their phase difference is \(O(Rh)\) (by the linear symplectic form and the cell deviations), and the four-dimensional pair domain has volume \(O(R^4)\); this contributes \(O(R^3h)\) in HS norm. The embedded coordinate-square symmetric boundary difference has area \(O(Rh)\); the pair-domain boundary difference has volume \(O(R^3h)\), contributing \(O(R^{3/2}h^{1/2})\) in HS norm. Thus
\[
 \sup_w\|E_{r,w}S_w E_{r,w}\|
 \le 1-e^{-C_2R^2}
               +C_6(R^3 N^{-1/2}+R^{3/2}N^{-1/4}).                   \tag{22}
\]
All constants here depend at most on the fixed adapted coordinate norm and universal Fourier estimates, not on w or growing radius.

If \(r\le\sqrt N(1+\log N)^\nu\), \(\nu<1/2\), the negative exponential in (22) is \(N^{-o(1)}\), much larger than the displayed positive error. If \(r\le c_a\sqrt{N\log N}\), take \(c_a\) small enough that \(C_2 C_5^2 c_a^2<1/8\), and likewise the exponential dominates the error. In both ranges the Gram is invertible and with \(B_N=\|G^{-1}\|\),
\[
                 \|G\|\le2,\qquad B_N\le2e^{C_2 R^2}.                 \tag{23}
\]
For the fractional logarithmic power, \(B_N=N^{o(1)}\). In the square-root logarithmic case \(B_N\le C N^{C_7 c_a^2}\) for fixed \(C_7\), after absorbing bounded-radius cases.

### 6.2. Uniform polynomial free-cross estimates at growing normalized radius

We explicitly track the earlier free-cross proof when the normalized radius
\(W=\max(1,r/s)\) is allowed to grow, but \(W=O(\sqrt{1+\log N})\), with \(s=\lfloor\sqrt N\rfloor\). The original hybrid estimate (10) holds unchanged: its weighted seminorm controls every x and scaled w polynomial factor in the exact sine errors, and the central support condition is still fulfilled by choosing the logarithmic free time sufficiently small. The cotangent derivative bound (11) likewise holds for initial support radius \(O(W)\), with future support \(O(W e^{C|j|})\); all weights are controlled by the cotangent linear fibre coefficients and the weighted initial seminorm, exactly as in its chain-rule proof. If desired this introduces only a fixed polynomial W factor, which is harmless below.

The enlarged aperture \(\widetilde r=O(1+r+\log N)\) is \(O(sW)\). In §2, for all nonzero w blocks \(|w|\le CsW\) and the relative Fourier band of the pre-hard y likewise has radius \(CsW\). The outer half-frequency rounding error on the left aperture is \(O(sW/N)=O(W/s)\). Smooth the rescaled hard ball-intersection indicator at the same width \(d_N=N^{-d}\); \(q_w\) is supported in radius \(O(W)\) and has derivatives \(O_k(d_N^{-k})\) uniformly. The padded boundary difference now has at most \(C W(d_N s^2+s)\) lattice sites: the two boundaries each have length \(O(sW)\), padding thickness \(O(d_N s+1)\), and the squared padding contributes less since \(d_N\le1,W\ge1\). The actual relative Fourier band rank is \(O(s^2W^2)\), with exact constant position diagonal rank/\(N^2\). Thus the hard-boundary error is at most
\[
                          C W^{3/2}(d_N+s^{-1})^{1/2}
\]
by the same blockwise Hilbert–Schmidt calculation, plus the rounding error. The interpolation \(f_w\) still has exact Parseval norm on its single period cell, but now its scaled relative Fourier frequencies are \(O(W)\) and its scaled total Fourier frequencies also \(O(W)\). Multiplication by the compact q_w and weighted derivative estimates therefore bound every fixed hybrid seminorm by \(C_D W^{C_D}d_N^{-D'}\) for a fixed D'. The initial \(L^2_\theta H^1_x\) and \(L^2_\theta H^1_b\) norms of f and its partial Fourier transform have the same polynomial-in-W and \(O(d_N^{-1})\) dependence from a single relative derivative or x weight.

At the future output P_A only \(|x|\le C W\) is retained. Its image under the hyperbolic cotangent matrix lies in a strip of width \(O(W\rho^{-|j|})\), rather than a fixed-radius strip. Thus (14) gains only \(W^{1/2}\) in its bound. Likewise the exact P_B output selects dual sampled frequencies in a box of radius \(O(W)\), including its real modulation shift \(O(|w|s/N)=O(W)\). The leading Poisson term is handled by the same shifted-cell \(L^2\) estimate on this moderately growing box; its continuum image under the reciprocal fibre matrix has strip width \(O(W\rho^{-|j|})\). All nonzero alias frequencies satisfy \(|\xi_{w,\ell}+s k|\ge c s|k|\) because \(W=o(s)\). Their norm estimate pays at most one additional factor \(O(W)\) from the \(O(s^2W^2)\) number of retained relative Fourier samples with prefactor \(s/N\); rapid ordinary Fourier decay and the weighted seminorm still dominate. Both actual endpoint errors are therefore bounded by fixed polynomials in W times the errors already proved in §§1–3. No uncontrolled w sum or relative smoothing occurs: everything is in the squared Fourier-component norm or blockwise supremum.

Use the same choices of sufficiently small fixed \(c_0,d>0\), \(j_N=\lfloor c_0\log N\rfloor\), as in §3, decreasing them once if necessary to leave strict exponent margins. Since every fixed polynomial in \(W=O(\sqrt{\log N})\) is \(N^{o(1)}\), all former continuum, hard-boundary, rounding, sampling and exact free-step telescope estimates remain inverse-power small uniformly for these growing radii. In particular for one fixed \(\eta_*>0\) independent of W in the stated range and all radii under it we obtain
\[
     \|P_A Q_N^{\pm j_N}X\|+\|P_B Q_N^{\pm j_N}X\|
                               \le C N^{-\eta_*}                  \tag{24}
\]
for every static or dynamic cross operator X of §3, using the unchanged one-step aperture enlargement and S commutation. This is the estimate **before** the Gram factor, so no circular conditioning assumption entered its proof.

### 6.3. Conditioning of the invariant spectral-subspace argument

The exact union projection is \(\mathcal E G^{-1}\mathcal E^*\), so (24) implies
\(\|P_U Q_N^{\pm j_N} X\|\le C B_N^{1/2}N^{-\eta_*}\). Repeat the free Schur HS argument with its actual Gram bound. In place of (19) it gives
\[
       \|X E\|_{\rm HS}\le
          C[B_N^{1/2} N^{-\eta_*}
                         +j_N N^{-a/2}]\sqrt M=:\delta_N''\sqrt M .
\]
The two products \(K G^{1/2}P\) and \(C G^{1/2}P\) have the same bound as before since they are precisely the two physical cross restrictions on E J; no G inverse is used here. Passing to K P costs at most \(\|G^{-1/2}\|=B_N^{1/2}\); passing to \((G^{1/2}-I)P\) costs no extra inverse (its factor \((G^{1/2}+I)^{-1}\) has norm ≤1). The C P and the restricted similarity difference in (20) then cost only uniform ordinary upper bounds on \(\|G^{1/2}\|\le\sqrt2,\|K\|,\|C\|,\|Z\|\). Thus the complete restricted difference satisfies
\[
           \|(Z-D_0)P\|_{\rm HS}
                       \le C B_N^{1/2}\delta_N''\sqrt M
          \le C[B_N N^{-\eta_*}
                         +B_N^{1/2}j_N N^{-a/2}]\sqrt M .               \tag{25}
\]
These explicit conditioning factors are the only ones used.

Individual diagonal block comparison still holds through \(r=O(\sqrt{N\log N})\): its one-step error is \(O((1+r)^3/N^2)=O(N^{-1/2}(1+\log N)^{3/2})\), negligible at \(L=O(\log^2(2+r))\). Classical mixing and the genuine projection loss telescope give the same fixed diagonal bound \(\zeta=1/20\). For the \(r\le\sqrt N(1+\log N)^\nu\) case, (23) gives \(B_N=N^{o(1)}\), so L times the brackets in (25) tends to zero. For (21), decrease \(c_a\) until \(C_7 c_a^2<\min(\eta_*/2,a/2)\); the same conclusion holds, with room for the logarithmic factors. The exact invariant restricted-power telescope and Schur estimate of §5 again force \(M=2\) and exactly the stated trace. This proves the supercritical logarithmic enlargement without an operator-norm-small unconditional cross perturbation.

At a genuinely polynomial supercritical radius \(r=N^{1/2+\delta}\), the present quantitative Gram estimate would in general give inverse condition number only \(e^{O(N^{2\delta})}\); it cannot be multiplied by our inverse-power short-log free-cross errors. Also the elementary cell-kernel comparison error may dominate the exponentially small Euclidean uncertainty gap. Thus no polynomial-supercritical conclusion follows from this argument. A further route would require exploiting conditioning only on a true invariant subspace or a qualitatively stronger coherent cross argument, not just increasing the existing error exponents. The theorem remains a statement about the selected hard pairing union, not the full wide Green or unmarked BGS observable.

**Additional independent audit requested:** elementary quantitative Fourier gap constants and product; moving finite cell HS kernel comparison; all W-polynomial hybrid/free-cross costs and exact Poisson shifts; conditioning factors (25) and choice of \(c_a\). This is grouped as an extension to the same critical theorem; no separate claim of full BGS.


## 7. Actual exponential ill-conditioning beyond the logarithmic critical scale

The limitation in §6 is not merely an artifact of our estimate for \(G^{-1}\): the exact literal synthesis Gram has exponentially bad conditioning for polynomial-supercritical radii. Specifically for \(\sqrt N\ll r=o(N)\),
\[
                     \|G^{-1}\|\ge c\,\exp(c' r^2/N).                    \tag{26}
\]
If \(G\) were singular the obstruction is stronger; in the present contiguous small apertures it is in fact invertible for all sufficiently large N, as noted below.

Indeed work on the actual total block w=0. Here the relative hard A aperture contains the centered adapted ball \(|u|_*\le r\) exactly (the complementary label is \(-u\)). The exact ordinary swap signs and modulations are identically one and \(S_0=\mathcal F_J\). Choose the exact normalized two-dimensional periodized radial Gaussian
\[
                 \gamma_N(u)=c_N\sum_{n\in\mathbb Z^2}
                                   e^{-\pi |u+Nn|^2/N}.
\]
Its finite symplectic Fourier transform is **exactly itself** by Poisson summation at reciprocal width \(\sqrt N\), as in the independently checked swap covariance. The relative tail outside the hard adapted ball satisfies
\(\|(I-E_{r,0})\gamma_N\|^2\le C e^{-c' r^2/N}\) when \(r=o(N)\) and \(r\ge\sqrt N\). This follows directly from the fixed norm equivalence and Gaussian radial lattice tail, dividing by its squared norm comparable to N; the periodization images cost \(O(e^{-cN})\) on centered residues, absorbable for the stated r. Let \(b=(I-E_{r,0})\gamma_N\), \(v=E_{r,0}\gamma_N=\gamma_N-b\), and \(\epsilon=\|b\|^2\). By exact Fourier symmetry, the selfadjoint unitary \(\mathcal F_J\) fixes \(\gamma_N\), so
\[
       \langle v,\mathcal F_Jv\rangle
            =1-2\epsilon+\langle b,\mathcal F_J b\rangle\ge1-3\epsilon,
         \qquad \|v\|^2=1-\epsilon .
\]
For large r/√N this implies the true static overlap norm
\(\|P_AP_B\|\ge\|E_{r,0}\mathcal F_J E_{r,0}\|\ge1-2\epsilon/(1-\epsilon)\).
The smallest eigenvalue of the two-range synthesis Gram equals \(1-\|P_AP_B\|\) (on the external direct sum this follows by a pair of singular vectors of the off-diagonal overlap block; the reverse inequality is the ordinary norm bound). This proves (26).

For completeness, for small contiguous centered apertures with \(r=o(N)\) their intersection with the Fourier/transformed aperture actually contains no nonzero vector, even when N is composite. At every w, central seam signs vanish on both coordinate supports. Absorb \(M_w\) on the coordinate vector; the exact right-swap formula then reduces a putative common-range nonzero vector to a vector supported in a coordinate square of side \(O(r)=o(N)\) whose finite symplectic Fourier transform is also supported in such a square. Undo the signed coordinate permutation in the transform. For every first Fourier frequency outside the latter interval, the transform vanishes for all second Fourier frequencies, so inversion in the second variable gives a vanishing first-coordinate Fourier polynomial for each fixed second input coordinate. Its support in a contiguous ordinary integer interval of length \(O(r)<N/2\) makes this a Laurent polynomial of degree range \(<N/2\), which vanishes at more than \(N/2\) distinct N-th roots of unity, hence is identically zero after multiplying by a monomial. This holds for each slice, proving the assertion and invertibility (without any prime-only full-spark assumption).

For \(r=N^{1/2+\delta}\), (26) forces \(B_N\ge \exp(cN^{2\delta})\). Our algebraic restricted difference argument (25), based on uniform inverse-power free-cross estimates, genuinely cannot absorb this growth. This is not evidence that the critical pairing trace two theorem is false at polynomially larger radii: it demonstrates an exact obstruction to treating the entire nonorthogonal union via a uniformly conditioned synthesis. Any further proof must bypass the near-coincident Gram directions rather than assuming a sharper upper norm bound.
