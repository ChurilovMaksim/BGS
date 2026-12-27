# Exact monitored critical pairing sectors at native Heisenberg clocks

**Registry:** BGS-TRACE-1271.

**Proposed theorem (independently audited).** For the literal fixed map, the actual physical hard individual-chord aperture \(P_{N,r}\) on normalized-HS matrices, retaining the centered finite Weyl labels \(|l|_*\le r\) for any \(0\le r\le N/100\), has a full **monitored finite** adjoint trace tending to the scalar value one at every Heisenberg band. Its ordinary operator convergence to the scalar is proved in the uniform band \(m\ge N/20\), or under the more precise margin in (4). The two actual four-copy pairing monitors \(P_{N,r}\otimes P_{N,r}\) and its exact right-swap conjugate have the respective trace value one and corresponding operator convergence in those same scopes. This closes both **entire selected hard-monitored pairing sectors**, not the coherent histories that enter or leave them, arbitrary pairing switches, or the unobserved full trace; §4 separately controls their microscopic coherent union. No Heisenberg trace claim for the unrestricted original map is made.

Use the independently validated untruncated lifted zero-deck contraction from [the consolidated zero-deck weighted contraction](native_exact_quantum_modulus_pressure_zero_bloch_transfer.md). Its exact lifted Weyl generator \(G_N\) on \(\ell^2(\mathbb Z²)\) has finite shifts \(|u|_*\le9\), matrix entries \(2N\widehat g_u\sin(\pi\omega(u,l)/N)\) up to the fixed global adjoint sign. The bounded generator is skew-adjoint by real g and skewness of the sine, with direct norm \(\le4N\), and \(D_Ae_l=e_{Al}\) is an exact lattice permutation, \(A=S^T\) in that convention. Its full lifted operator \(T_N=e^{\tau G_N}D_A\) is unitary on unweighted \(\ell²\). Recall the adapted norm \(|l|_*=\max(|l_q|,|l_p|/\sqrt2)\), \(|Al|_*\le6|l|_*\), weight \(Q(l)=e^{-\sigma(|l_u|-|l_s|)},\ \sigma=0.1\). On the nonscalar labels the entrywise weighted matrix has column sums \(\le e^{-.07|l|_*}\), hence total column sum \(\le C_0\) and operator \(\ell^1\) norm \(\le \rho=e^{-.05}<1\), uniformly N. This is an existing rigorous full untruncated Dyson majorant, not a new estimate relying on a finite approximate symbol.

## 1. Exact central comparison between the actual finite matrix and the lifted one

Write \(V_N=\operatorname{Ad}U_N\) for the ACTUAL finite unitary on the N²-dimensional normalized-HS space, with its orthonormal centered ordinary Weyl basis. Let \(P=P_{N,r}\) be exact orthogonal projection onto all centered Weyl labels \(|l|_*\le r\), \(r\le N/100\), including scalar l=0. Let \(\widehat P\) be the corresponding finite set projection on the honest integer lattice; identify these ranges by their identical label set. The exact ordinary Weyl multiplication gives the same elementary adjoint kick generator coefficients as \(G_N\) on all paths of labels that stay away from the residue seam; the metaplectic act is \(l\mapsto Al\) exactly there. Possible finite unit alias signs only appear on actual residue wrapping. The generator norm on the finite space is also \(\le 2N\|A_N\|\le4N\), independently of alias phases.

For any retained input label, the bare output has \(|Al|_*\le.06N\), hence each ordinary coordinate has magnitude <.09N. A kick path of length less than \(L_0=\lfloor N/100\rfloor\), with each coordinate jump ≤10, stays in ordinary centered magnitude <.19N in each coordinate. It never meets the centered boundary at N/2. Thus every such Dyson term in the central compressed finite step and compressed lifted step agrees exactly, including the full signs and allowed paths (even if intermediate labels leave the retained aperture, the entire kick is evaluated before the physical projection). The exact full operators differ on these retained ranges only by the two tails of their kick exponential expansions. Their global unweighted operator norms bound those by
\[
            \sum_{k\ge L_0}\frac{(4|\tau|N)^k}{k!}
                                    \le C e^{-cN}.
\]
Indeed \(k!\ge(k/e)^k\), \(4e|\tau|N/L_0\) is smaller than a fixed positive constant less than 1 by dozens of orders, and \(L_0\ge N/200\) eventually. The normalized finite scalar phases cancel in the adjoint. Consequently, as identified operators on the retained finite label space,
\[
             \|P V_N P-\widehat P T_N\widehat P\|
                                      \le C e^{-cN}.        \tag{1}
\]
This is an actual finite-to-lifted **hard monitored step** comparison. It does not make any assertion about unprojected labels far from the central aperture.

The two compressed operators \(D_N=P V_NP\), \(\widehat D_N=\widehat P T_N\widehat P\) are contractions in ordinary Hilbert norm, since the underlying maps are unitary and the projections orthogonal. They both leave the scalar label \(I=W_0\) exactly fixed and isolate it from other columns and rows (a unitary conjugation preserves identity and trace; the lifted sine likewise vanishes at input and output zero). Thus exact telescoping gives
\[
             \|D_N^m-\widehat D_N^m\|\le C m e^{-cN}.
                                                               \tag{2}
\]
This comparison costs no anisotropic weight loss, because it was made in the **ordinary operator norm before** taking powers.

## 2. Weighted contraction and complete monitored trace on the small aperture

The compressed lifted operator on nonzero retained labels has the same column majorant bounds as the full lattice operator, since deleting rows or input columns only decreases them. In the weighted similarity its ordinary \(\ell^1\) norm is at most \(\rho\), and the sum of all weighted absolute column sums is at most \(C_0\), including when r grows. Closed path weights telescope to one. Applying the same nonnegative matrix estimate as in the cited untruncated theorem to this compressed set therefore gives immediately
\[
   |\operatorname{Tr}_{\mathrm{ran}\widehat P} \widehat D_N^m-1|
                                  \le C_0\rho^{m-1}
                              \quad\hbox{for every }m\ge1 .
\]
Indeed the absolute nonscalar closed weight is bounded by the sum of nonscalar columns of the mth majorant power, at most \(\rho^{m-1}C_0\). This is a bound for the complete monitored signed trace, not a selected path count. Equation (2) and retained dimension ≤N² then yield
\[
       \boxed{\quad
          |\operatorname{Tr} D_N^m-1|
            \le C_0\rho^{m-1}+C N² m e^{-cN}.\quad}          \tag{3}
\]
Here and below one can regard a compression as an operator on the full space with zero action on the orthogonal complement; the trace of any positive integer power is the same. In particular (3) is uniform all \(r\le N/100\) and all \(m\asymp N\). There is no condition number or number-of-words loss in this trace estimate.

There is additionally ordinary Hilbert norm convergence on the monitored space. If \(P_I\) is the rank-one scalar projection, \(\widehat D_N\) restricted to the remaining labels has weighted \(\ell¹\) contraction \(\rho\), and the ratio of the largest to smallest weights on this aperture is at most \(e^{2\sigma r}\). Converting input 2→1 and output 1→2 with \(\sqrt{\dim P}\le N\) gives
\[
  \|D_N^m-P_I\|
       \le N e^{2\sigma r}\rho^m+C m e^{-cN}.               \tag{4}
\]
This is genuine operator convergence on the whole small hard-chord monitor for Heisenberg times. With the explicit \(\sigma=.1,\rho=e^{-.05}\) and \(r\le N/100\), the first term is exponentially small for every fixed band \(m\ge N/20\), since \(2\sigma r\le .002N\) whereas \(.05m\ge.0025N\) (and N is only a polynomial factor). In particular it covers the literal \(m\sim5N/41\) and \(m\sim N\) clocks. More generally the quantitative threshold is \(.05m> .2r+\log N\) with a diverging margin. This lower-time threshold does not contradict the logarithmic tangent-lift near-invariant subspaces in a monitor radius of order N; their norm statement concerns much shorter blocks and, in the four-copy near-diagonal setting, an actual different soft monitor.

## 3. The two genuine four-copy pairing monitors

The actual tensor map is \(Q_N=V_N\otimes V_N\) under the fixed normalized-HS identification. The identity pairing of physical endpoints is the joint hard aperture \(P_{\mathrm{pair}}=P\otimes P\), which restricts each doubled Weyl label to small physical chord (the physical chord is a fixed symplectic rotation of \(l/N\), as in the prior exact Weyl multiplier identity). Its exact hard-monitored compressed map factorizes:
\[
                P_{\mathrm{pair}} Q_N P_{\mathrm{pair}}
                         =(P V_N P)\otimes(P V_N P).
\]
Therefore the full monitored trace at positive integer m is exactly \((\operatorname{Tr}D_N^m)^2\). By (3) it tends to **one**, with exponentially small error at \(m\asymp N\), uniformly the entire retained paired sector and all coherence inside its monitor. By (4), on the same band its true operator also tends exponentially in norm to the rank-one projection onto \(I\otimes I\); use the ordinary tensor product triangle bound and \(\|D_N^m\|,\|P_I\|\le1\).

For the alternative pairing let \(\mathcal S_R\) be the exact right-Swap unitary on \(\operatorname{End}((\mathbb C^N)^{\otimes2})\), as proved in the double-near rescaled swap note (§6). It commutes with the actual full tensor adjoint exactly, and maps \(I\otimes I\) to the normalized swap vector. Define the exact second hard monitor by \(P_{\mathrm{swap\,pair}}=\mathcal S_R P_{\mathrm{pair}}\mathcal S_R^*\). Its physical classical aperture is the other endpoint pairing under literal negative-endpoint exchange. Pure exact unitary conjugation thus gives the identical trace and norm estimates for this second complete hard-monitored product, converging to one and to the other rank-one invariant respectively.

These two results do not sum to the full unmarked tensor form factor: the monitored histories can overlap, can leave both pairing apertures, or switch between them. In particular the product of arbitrary intermediate hard projectors selecting pieces of either aperture is not bounded by the separate estimates simply by operator monotonicity. The broad total-only trapped conjugated parallelogram contains genuine nonpair configurations outside these monitors. No inference is made to the full all-twist tensor trace or the fixed zero-twist BGS law. The established contribution is that each *entire* selected genuine hard critical-pair monitor is already evaluated, with exact scalar/swap limit one and true norm contraction in the literal Heisenberg regime.


If one also insists on the literal hard total Green aperture at every monitored date, choose \(r\le c_{\rm G}\tau N\) with fixed sufficiently small coefficient so that both individual chord bounds imply their total lies in that aperture (triangle inequality and the fixed physical J/adapted norm constants). Then \(P_{\mathrm{pair}}\le P_{\rm G}\) exactly; its swap-pair counterpart also lies there because right swap preserves total character. Inserting \(P_{\rm G}\) adjacent to each of these pairing monitors has no effect. The fixed positive radius proportional to \(\tau N\) grows eventually, and the preceding proof applies even more strongly. There is still no assertion that the unrestricted Green transfer spends time in either hard pairing subspace.


## 4. Coherent union of the two microscopic pairing apertures: full trace 2

There is a genuine **union** extension when the individual chord radius is microscopic. Fix any \(\delta>0\) (if \(\delta\ge1/3\) the growing-radius statement is vacuous or bounded; use \(0<\delta<1/3\) for interest). Suppose \(0\le r\le N^{1/3-\delta}\). Put \(P_A=P_{N,r}\otimes P_{N,r}\), \(P_B=\mathcal S_R P_A\mathcal S_R^*\), and let \(P_U\) be the **exact orthogonal projection onto the span of their ranges**, not their sum. Let \(D_U=P_U Q_N P_U\). Then for all \(m\asymp N\),
\[
      \operatorname{Tr} D_U^m = 2+o(1),\qquad
      \|D_U^m-P_{\rm perm}\|=o(1)                         \tag{5}
\]
uniformly r, where \(P_{\rm perm}\) is the exact orthogonal projection onto the two-dimensional span of \(I\otimes I\) and Swap. This is the hard monitor of the entire span/union of the two microscopic pairing apertures and includes coherent switching; it does not assume an incoherent decomposition into histories or orthogonality of the two monitors. It is still not the full Green aperture, nor a claim for larger radii comparable to \(\sqrt N\) or N.

### 4.1. Small overlap and small one-step cross blocks

The exact fixed-total right-swap matrix from the double-near rescaled note §6 has entries of magnitude \(1/N\), for all relative labels u,u′ including possible unit alias signs. In each fixed total w, the relative label subset of \(P_A\) consists of u and \(w-u\) both in the retained chord ball. Its cardinality is at most \(C(1+r)^2\), independently of w. This projection is diagonal and block-separated by total w, as is S. Thus the Hilbert–Schmidt bound of each **finite block** of \(P_A \mathcal S_R P_A\) gives
\[
       \|P_A P_B\|=\|P_A\mathcal S_R P_A\|
                         \le C(1+r)^2/N =:\epsilon_r .       \tag{6}
\]
The first equality uses right multiplication by the unitary \(\mathcal S_R\). There is no sum over w in the operator norm; blocks have orthogonal input and output. The same estimate, with the product of the square-root relative cardinalities, holds for differently sized centered individual apertures. In particular \(P_{A,R'}\) versus \(P_{B,r}\), \(R'\le C'(1+r)\), has overlap \(O((1+r)^2/N)\).

We also need cross blocks with the actual step Q, not just the overlap of two static ranges. Take for definiteness a fixed \(C_*=30\) and a slightly **N-dependent** enlargement
\(\widetilde r=C_* (1+r)+C_{**}\log N\), with fixed \(C_{**}\) sufficiently large. For the present r upper bound this is \(o(N)\), so its whole starting/short-path range stays central. The individual actual step obeys
\[
            \|(I-P_{N,\widetilde r})V_N P_{N,r}\|\le N^{-10}
\]
for all sufficiently large N, uniformly r. Here is a direct bound robust even for small r. On retained start labels the bare-expanded \(|Al|_*\le6r\). A path reaching the complement of the enlarged ball or any ordinary residue seam must use at least \(s_0=\lfloor\widetilde r/20\rfloor\) elementary kick shifts (as long as fewer have occurred, the total displacement is ≤9s_0, and all intermediate labels remain ordinary central). The exact generator sine inequality on lifted/intermediate labels gives absolute unweighted column sum per elementary step at most \(600|l|_*\), the weaker version of the previously admitted weighted Dyson bound. It also bounds a finite wrapped path by the unwrapped lifted intermediate norm since sine absolute values are periodic modulo N. Thus for a starting ordinary label with \(|l|\le6r\), the absolute per-column Dyson tail of length \(s\ge s_0\) is bounded by
\[
 \sum_{s\ge s_0}\frac{(600|\tau|)^s}{s!}
                          \prod_{j=0}^{s-1}(6r+9j)
           \le \sum_{s\ge s_0}(C|\tau|)^s .
\]
Indeed \(s_0\ge c(1+r)\) for the chosen enlargement, so the product is ≤\((C' s)^s\), and \(s!\ge(s/e)^s\). The literal \(\tau\) gives \(C|\tau|\ll1\). Increasing \(C_{**}\) makes the tail ≤\(N^{-12}\). This estimate is valid for all actual finite jump lists, even those wrapping, by the absolute sine bound above. The 2→2 norm is at most \(\sqrt{\dim P_{N,r}}\le N\) times the uniform absolute column sum, so the stated \(N^{-10}\) follows. Similarly tensor factorization and the triangle inequality yield \(\|(I-P_{N,\widetilde r}^{\otimes2})Q_N P_A\|\le2 N^{-10}\).

Use the mixed-size overlap bound from (6), now with \(\widetilde r\) and r. Since \(Q_N\) commutes with S, we obtain both
\[
      \|P_B Q_NP_A\|,\ \|P_A Q_NP_B\|
                 \le C(1+r)(1+r+\log N)/N+O(N^{-10})
                   =:\widetilde\epsilon_r .                \tag{7}
\]
In particular this is genuinely an estimate on the cross blocks of the unitary itself, not an unsupported inference from small static overlap. It is uniform for \(r\to0\) or bounded r as well as growing r.

### 4.2. Exact synthesis polar identification and one-block gap

On the external orthogonal direct sum \(\mathcal H_A\oplus\mathcal H_B\) of the two finite ranges define \(\mathcal E(x,y)=x+y\) in the physical tensor space. Its Gram operator is
\[
 G=\mathcal E^*\mathcal E
               =\begin{pmatrix} I & P_A|_{\mathcal H_B}\\
                                  P_B|_{\mathcal H_A} & I
                 \end{pmatrix},
              \qquad \|G-I\|\le\epsilon_r=o(1).
\]
For large N it is positive invertible, so \(J=\mathcal E G^{-1/2}\) is an exact isometry onto the union range, \(JJ^*=P_U\). Its orthogonalized compression is
\[
 J^*D_U J=G^{-1/2}\mathcal E^*Q_N\mathcal E G^{-1/2}.
\]
The operator in the middle has diagonal blocks \(D_A=P_AQ_NP_A|_{\mathcal H_A},D_B=P_BQ_NP_B|_{\mathcal H_B}\), and off-diagonal blocks bounded by (7). Hence, with \(D_0=\operatorname{diag}(D_A,D_B)\),
\[
                       \|J^*D_U J-D_0\|=O(\widetilde\epsilon_r).
\]
This uses \(\|G^{-1/2}-I\|=O(\epsilon_r)\) and bounded middle matrix norm. Both actual union compression and D_0 are ordinary Hilbert contractions, so their Lth powers differ by \(O(L\widetilde\epsilon_r)\).

Let the abstract two-dimensional invariant subspace \(E\) of this direct sum be generated by the scalar invariant in \(\mathcal H_A\) and swap invariant in \(\mathcal H_B\), each unit and orthogonal in the external sum. Their physical sum under \(\mathcal E\) spans exactly the actual two invariants. Therefore in the J-coordinate representation, the actual invariant subspace is \(G^{1/2} E\), whose orthogonal projection differs from that onto E in norm by \(O(\epsilon_r)\) (normalize the map \(G^{1/2}|_E\) by its positive Gram, which is I+O(\epsilon_r)). For any unit vector orthogonal to \(G^{1/2} E\), its component in E has norm \(O(\epsilon_r)\).

By (4) and the factorization/S symmetry, \(D_0^L\) is within \(o(1)\) of the projection onto E if
\(L=\lceil C_L(r+\log N)\rceil\) with sufficiently large fixed \(C_L\). Indeed the weighted term \(N e^{2\sigma r}\rho^L\) then decays at least \(N^{-2}\) by choice of \(C_L\), and the folded-step error is negligible on these lengths. Combining with the preceding two bounds proves the union compression has Lth-power norm at most
\[
       o(1)+O(\epsilon_r)+O\left(
              \frac{(r+\log N)(1+r)(1+r+\log N)}{N}\right)
                            =o(1)
\]
on the actual invariant complement when \(r\le N^{1/3-\delta}\), uniformly. It is ≤1/2 for all sufficiently large N. The actual invariant directions and their orthogonal complement reduce the union compression: \(Q_N\) is unitary and fixes them, and P_U contains both invariants.

Iterate this exact L-block bound using contractivity at all remaining dates. On the complement, \(\|D_U^m\|\le (1/2)^{\lfloor m/L\rfloor}\). In a Heisenberg band \(m\asymp N\), \(m/L\) grows as a positive power of N uniformly over the prescribed r-range, which dominates the polynomial tensor dimension \(N^4\). This proves both (5) by the absolute trace bound on its complementary finite dimension. The entire microscopic union monitor including arbitrary coherent transitions is thus genuinely controlled, not just the two diagonal blocks separately. If desired every such union monitor is contained in the true Green aperture eventually for fixed literal τ, because each P_A/P_B total physical radius \(O(r/N)\to0\) and S preserves it. None of this implies arbitrary trajectories are localized in that microscopic union, the corresponding result for r near or exceeding \(N^{1/3}\), or the full unmonitored higher-moment statistic.


## 5. Stronger sub-\(\sqrt N\) coherent union by a classical monitored comparison

The union threshold improves from \(r\le N^{1/3-\delta}\) to
\[
                         r\le N^{1/2-\delta},
                              \qquad 0<\delta<1/2
\]
with the same complete coherent monitored trace 2 and norm convergence (5). The improvement concerns the mixing time of each **individual hard monitored pairing block**, not the one-step cross estimate (7). It uses ordinary classical exponential mixing plus an exact finite projection telescope, and an actual classical-vs-quantum compressed one-step comparison of size \(O(r³/N²)\). In particular no unjustified inequality bounds a measured product by its unobserved endpoint.

### 5.1. Actual finite-vs-classical central compressed comparison

On the honest integer Fourier lattice let \(G_\infty\) be the same signed real skew generator as \(G_N\) with the exact sine \(2N\sin(\pi\omega(k,l)/N)\) replaced by \(2\pi\omega(k,l)\). This is exactly the scalar classical Koopman generator of the actual nonlinear Hamiltonian kick, with the consistent observable orientation: it follows by taking the Fourier Poisson derivative of the real symbol \(g\) (with the same global sign as (1), the first-order term of the native Weyl commutator sine identity). It generates the unitary classical pullback group on torus \(L²\) because the actual kick is a smooth area-preserving diffeomorphism. Write \(T_\infty=e^{\tau G_\infty}D_A\), the exact classical one-step Koopman of the literal full map in that orientation. There is no linearization in the coupling; the exponentiated first-order operator is the true nonlinear pullback.

The elementary inequality \(|\sin t-t|\le C|t|³\) for all real t, together with the finite k-support, gives
\[
            \|(G_N-G_\infty)f\|_{\ell²}
                    \le C N^{-2}\|f\|_{H^3(\mathbb T²)}
\]
by summing the finitely many ordinary shift operator norms; \(|\omega(k,l)|\le C|l|\). The true fixed-time classical Hamiltonian pullback preserves the order-3 Sobolev domain with norm bounded by a fixed constant for \(|t|\le\tau\), by the smooth compact flow and ordinary derivatives. Duhamel between the actual unitary lifted \(e^{\tau G_N}\) and this classical unitary group therefore gives
\[
     \|(e^{\tau G_N}-e^{\tau G_\infty})f\|
                      \le C N^{-2}\|f\|_{H^3}.
\]
This may first be justified on smooth inputs by differentiation and the integral formula, then extended to the indicated domain by density. For input in \(\widehat P\) at radius r, its bare permutation \(D_Af\) has H³ norm ≤\(C(1+r)^3\|f\|_2\). Thus using (1) we have the compressed ordinary Hilbert norm comparison
\[
  \|D_N-D_{\rm cl}\|
       \le C (1+r)^3 N^{-2}+C e^{-cN},\qquad
             D_{\rm cl}=\widehat P T_\infty\widehat P       \tag{10}
\]
on their identical finite label spaces. All operators in this argument before and after compression are actual unitaries or contractions; no N-dimensional matrix-entry error factor is paid. The scalar is identical in both.

### 5.2. Classical monitored block contraction using actual free mixing

The fixed area-preserving analytic map is a mixing Anosov diffeomorphism; physical Haar is its SRB equilibrium and is exponentially mixing for Hölder observables. This is precisely the already admitted scalar Ruelle/Gibbs correlation property used for the actual physical area measure in native_homoclinic_multiplicative_gauge_and_spectral_type (and weighted_periodic_equidistribution): pullback by the Hölder structural conjugacy gives the inverse-unstable-potential mixing Gibbs equilibrium on the bare coding. A mixing finite Markov coding with Hölder potential has the usual scalar transfer spectral gap, hence for fixed Hölder exponent the correlation bound with the product of the two Hölder norms and a fixed exponential decay. The physical-coordinate Hölder norm of an input composed with that conjugacy is bounded by a constant times its ordinary Lipschitz norm; use the fixed conjugacy Hölder exponent in the scalar mixing theorem. The same bound holds for the inverse orientation, interchanging the two observables.

For any two mean-zero unit vectors in the Fourier aperture \(\widehat P\), the sup norm is \(O(1+r)\) and the first derivative sup is \(O((1+r)^2)\) by finite Fourier Cauchy–Schwarz in dimension two. Thus the classical **free endpoint** compression on nonscalars satisfies
\[
       \|\widehat P T_\infty^M\widehat P|_{\perp I}\|
              \le C(1+r)^4 e^{-cM}.
\]
Choose \(M=\lceil C_1\log(2+r)\rceil\) with fixed C_1 large enough that this is ≤1/2. This is a genuine operator norm bound by taking the sup of all bandlimited test pairs.

We next derive, not assume, a bound for the monitored product \(D_{\rm cl}^M\). For any unit mean-zero f in the aperture, let \(v_0=f,v_j=\widehat P T_\infty v_{j-1}\), discarded vector \(e_j=(I-\widehat P)T_\infty v_{j-1}\), and total loss \(\delta=1-\|v_M\|²=\sum_j\|e_j\|²\). True unitary telescoping gives \(\|T_\infty^M f-v_M\|\le\sum_j\|e_j\|\le\sqrt{M\delta}\). Project onto the final aperture (v_M already lies there) and use the free endpoint bound:
\[
                        \sqrt{1-\delta}\le \tfrac12+\sqrt{M\delta}.
\]
If \(\delta<1/(16M)\) the right side is <3/4 while the left is >3/4, a contradiction. Thus \(\|D_{\rm cl}^M|_{\perp I}\|\le\sqrt{1-1/(16M)}\). Both T_\infty and the projection preserve the mean-zero space, so by iterating a fixed sufficiently large multiple of \(M\) such monitored blocks, obtain a length \(L=O((1+\log(2+r))^2)\), independent of N apart from r, with \(\|D_{\rm cl}^L|_{\perp I}\|\le1/4\). This is an ordinary norm result using no assertion about preserving a free-trajectory phase under projection.

By (10) and contractivity,
\[
      \|D_N^L-D_{\rm cl}^L\|
            \le C L[(1+r)^3/N^2+e^{-cN}]=o(1)
\]
uniformly for \(r\le N^{1/2-\delta}\). Thus the actual finite hard individual pairing has nonscalar norm ≤1/3 at this polylogarithmic length for large N (adjust 1/4 to a smaller constant by more monitored blocks if desired). The tensor diagonal blocks \(D_A,D_B\) of §4 factor/swap as before and have the same off-their-invariant norm ≤1/3 at this length. Unlike the anisotropic condition number bound (4), this argument provides a uniform short logarithmic-square contraction of the exact finite near-pair monitor in this sub-\(\sqrt N\) regime. The scalar/swap invariants remain exact.

### 5.3. The actual coherent union at this enlarged radius

The cross bound (7) holds unchanged for \(r\le N^{1/2-\delta}\), since the fixed enlargement \(C(1+r+\log N)\) still lies centrally far from the finite seams and its Dyson tails are as before. The static overlap (6) likewise tends to zero. Use precisely the same synthesis Gram polar representation of the actual union and the \(O(\epsilon_r)\) invariant-subspace angle bound proved in §4.2. Telescope now for the shorter length \(L=O(\log^2(2+r))\) just established. Its cross-perturbation cost is
\[
      O(L\widetilde\epsilon_r)
          =O\left(\log^2(2+r)\frac{(1+r)(1+r+\log N)}N\right)
          =o(1)
\]
uniformly over \(0\le r\le N^{1/2-\delta}\). Thus the actual union compression on the invariant complement has Lth power norm at most 1/2 eventually. Iterate at \(m\asymp N\), costing at most \((1/2)^{\lfloor m/L\rfloor}\) in norm and the polynomial tensor dimension in trace. This proves (5) for the enlarged sub-\(\sqrt N\) radius, indeed with exponentially small \(e^{-c N/\log²N}\) error. The whole hard coherent union, not just its separate pairing traces, is controlled.

This uses neither a claim about r right at \(\sqrt N\) (where the static cross bound need not vanish), nor about a broad fixed physical chord radius in the union (individual pairing traces at that radius were proved separately). It gives a concrete microscopic regime in which arbitrary coherent switching of the two pairings is rigorously harmless for the exact Heisenberg monitored trace. The full native transfer can stay outside this microscopic union; no access or total-wide contraction is inferred.



**Direct primary verification of the scalar mixing input in §5.2.** D. Ruelle, *A measure associated with Axiom A attractors*, American Journal of Mathematics 98 (1976), 619–654, author-hosted preprint [Theorem 1.5(f), printed page 10 / PDF page 11](https://www.ihes.fr/~ruelle/PUBLICATIONS/%5B46%5D.pdf#page=11), visually verified. The theorem directly bounds the covariance of two C¹ observables by their C¹ norm product times an exponential of their integer time separation (for the cyclic return map on a connected component of the attracting hyperbolic set). For our compact area-preserving mixing Anosov diffeomorphism the whole connected torus is the attracting hyperbolic set. Structural stability gives topological transitivity and dense periodic points from the bare cat, hence by Theorem 1.5(a) and Remark 1.6(a′) it has a single attractor and one connected cyclic component. Invariant smooth physical area equals the theorem's invariant probability by Remark 1.6(b′), printed page 11 / PDF page 12, because the pushforward of that already invariant continuous-density probability is constant in time. Thus Theorem 1.5(f) applies directly to the physical area, with the C¹ band estimate used in §5.2. There is no need to use the symbolic Hölder formulation, although it gives the same conclusion. Complex observables follow by taking real and imaginary parts. Bibliographic metadata is confirmed in the author's [publication list, entry 46](https://www.ihes.fr/~ruelle/Publications.html).
