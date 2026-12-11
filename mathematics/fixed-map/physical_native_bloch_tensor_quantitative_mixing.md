# A degree-explicit mixing theorem on the actual compatible tensor cover

**BGS-TRACE-529 (scoped).**

The operator and all gauges are those of the [native equivariant-cover moment theorem](physical_native_bloch_higher_moment_floor.md). Set \(\beta=Nt\), \(s\ge1\) an integer and \(C_s=10^4(s+1)^{2s+1}\). If \(N\ge3\) is odd and \(0<s|\beta|\le10^{-12}\), the spectral radius on the complement of the constant Haar-invariant vectors of the true \((\operatorname{Ad})^{\otimes s}\) transfer is at most
\[
        1-\eta_s,\qquad \eta_s=\frac{\beta^2}{100 C_s^2 N^{8s}}.                       \tag{1}
\]
In addition one may replace the explicit (1) rate by the **polynomial in tensor order and dimension** rate \(\eta_s^{\rm poly}=c\beta^2/(s^2N^{12})\) for some absolute \(c>0\), by the [one-parameter native Lie coercivity estimate](physical_bloch_polynomial_lie_coercivity.md), as detailed below.

Consequently, for the full compatible average at a single integer clock,
\[
 \left|\frac1{|\Theta_m|}\sum_{\theta\in\Theta_m}|\operatorname{Tr}V^{(t)}_{\theta,m}|^{2s}
       -\int_{U(N)}|\operatorname{Tr}V|^{2s}\,dV\right|\le7100N^{2s-2}e^{-(m-1)\eta_s}.     \tag{2}
\]
More generally (2) holds with \(|\operatorname{Tr}V|^{2s}\) replaced on **both** sides by any product \(\prod_i\operatorname{Tr}(V^{p_i})\prod_j\overline{\operatorname{Tr}(V^{q_j})}\) for positive powers with \(\sum p_i=\sum q_j=s\). There is no assumption \(s\le N\); when \(s>N\) one must retain the actual Haar invariant projector rather than inserting \(s!\). The [separate fourth-moment estimate](physical_native_bloch_uniform_fourth_mixing.md) has a better loss in \(N\) at degree two. Formula (1) is designed to treat arbitrary degree, even \(s\) proportional to \(N\), and is not an efficient mixing-time estimate.

## The eigenvector relation prevents the sole native two-seed cancellation

Use the weighted transfer and all-base-zero Schur split of the [peripheral calculation](physical_native_bloch_peripheral_fgr.md); abbreviate \(V_n=[\sum_{j=1}^s W_n^{[j]},\cdot]\), \(D=(\mathrm{Ad}\, M_N)^{\otimes s}\) on constants, and \(L_\beta=e^{i\beta K}L_0\). Here \(G=8s\) bounds \(K\) on either reciprocal Fourier weight, and \(\|V_n\|\le2s\). The parent [relative Schur estimate](physical_native_bloch_uniform_fourth_mixing.md) works before any use of its \(s=2\) graph. Specifically, if a complementary eigenvalue satisfies \(1-\eta_s\le |z|\le1\), put \(f=P f_{\rm full}\ne0\), \(g=D f\), \(a=\|Kg\|_2\), \(\Delta=zf-g\), and \(\zeta=z/|z|\). Then
\[
 \|\Delta\|\le1000G\beta^2 a,\qquad
 |\langle g,\Delta\rangle-\beta^2\langle g,S(z)g\rangle|\le10^5G|\beta|^3 a^2,\qquad
 |\langle g,(S(z)-S(\zeta))g\rangle|\le15000\eta_s a^2.                             \tag{3}
\]
For explicit dependence in these bounds: the two weights cost at most \(4a\) at \(Kg\); they give \(8|\beta|a\) at \(Yg\), \(4G\beta^2a\) at \((Y-i\beta K)g\), and the same for the dual functionals, where \(Y=e^{i\beta K}-I\). The bare and perturbed complementary resolvents have norms \(\le30,50\); their difference is at most \(3000G|\beta|\). In the cross-term scalar error these bounds give \((4\cdot50\cdot8+4\cdot50\cdot4+4^2\cdot3000)G|\beta|^3a^2\), plus at most \(G|\beta|^3a^2/6\) from the primary cubic scalar term. In the full difference norm the coefficients sum to at most \(G/2+2G\cdot50\cdot8<1000G\). The radial comparison uses only the two linear endpoints, \(4^2\cdot30^2\eta_s\). Here \(G|\beta|\le8\cdot10^{-12}\) and \(\eta_s<10^{-7}\).

Define \(g_n=\widehat g_n V_ng\). The exact orbit-square expression for \(-2\operatorname{Re}\langle g,S(\zeta)g\rangle\) is a sum of \(\|g_n\|^2\) over singleton seed orbits and \(\|g_{n'}+\zeta^{-1}D g_n\|^2\) for each doublet \(n'=Tn\). Indeed at a frequency \(T^j n\) away from the endpoints of the finite Cesàro sum in the parent identity (5), the two terms share the unitary prefactor \(\zeta^{-(j-1)}D^{j-1}\). The [entire native support](physical_native_bloch_uniform_fourth_mixing.md) has only two doublets, \((1,-1)\mapsto(1,1)\) and their negatives. For each, the coefficient moduli are \(10/4000\) while \(\widehat g_n+\widehat g_{n'}=12/4000\), by the literal numerator table. This is the sum with the **actual** metaplectic relabeling \(M_N W_n M_N^*=W_{Tn}\) on integer lifts; apparent residue-alias phases must not be inserted again.

What matters is that \(g\) belongs to an actual near-peripheral Schur eigenvector, not an arbitrary constant vector. Since \(D f=g\), \(\|g\|=\|f\|\), one has
\[
 \|Dg-\zeta g\|\le \|D(g-zf)\|+|z-\zeta|\|g\|\le2\|\Delta\|.                    \tag{4}
\]
The second inequality uses the reverse triangle inequality on \(zf,g\). Write \(h=2s(10/4000)\cdot2\|\Delta\|\le80s^2\beta^2 a\). For a doublet, \(D V_n=V_{n'}D\); hence the aligned vector differs from \((\widehat g_{n'}+\widehat g_n)V_{n'}g\) by at most \(h\) in norm. Also \(|\|g_n\|-\|g_{n'}\||\le h\). If \(B\) is the aligned norm, then \(\|g_{n'}\|\le B+h,\ \|g_n\|\le B+2h\) since the coefficient-sum ratio is \(12/10\ge1\). Their combined squared norms are at most \(4B^2+10h^2\). Since \(a^2=\sum_n\|g_n\|^2\), the total aligned sum of squares is at least \((a^2-20h^2)/4\ge a^2/5\). In particular
\[
                -\operatorname{Re}\langle g,S(\zeta)g\rangle\ge a^2/10.                 \tag{5}
\]
The phase in (4) makes the same raw comparison work in **every** tensor degree without assuming a general graph inequality for arbitrary constants. From (3), (5) and \(s|\beta|\le10^{-12}\) it follows that
\[
          (1-|z|^2)\|g\|^2\ge\tfrac1{10}\beta^2 a^2.                                   \tag{6}
\]
Indeed the combined relative correction is at most \(30000\eta_s+2\cdot10^5 G|\beta|+10^6 G^2\beta^2<1/10\) against the leading \(1/5\). To use this quantitatively we next control the size of the raw score itself.

## A local Vandermonde inequality recovers site-resolved matrix units

We prove, with \(P_{\rm Haar}\) the collective-unitary invariant orthogonal projector, that every constant vector \(g\) satisfies
\[
          \|g-P_{\rm Haar}g\|\le C_s N^{4s}\|K g\|_2 .                                 \tag{7}
\]
Throughout \(V_A=[\sum A^{[j]},\cdot]\) is the true Lie representation and \(\|V_A\|\le2s\|A\|\). The native axis coefficients give \(\|V_{W_{(1,0)}}g\|,\ \|V_{W_{(0,\pm1)}}g\|\le200 a\) because all three are individual summands in \(a^2\). The commutator of \(W_{(1,0)}\) with \(W_{(k-1,\pm1)}\) has modulus factor \(2\sin(\pi/N)\ge4/N\). Repeatedly applying the Lie relation to the **same input** \(g\), with operator norm \(\le2s\) on its other factor, gives for \(0\le k<2s\)
\[
                \|V_{W_{(k,\pm1)}} g\|\le200(1+sN)^k a .                              \tag{8}
\]
This is only \(2s-1\) commutators, not a walk through all \(N\) horizontal residues.

In the original coordinate basis the one-vertical-step Weyls, up to unit scalar phases, are discrete Fourier combinations of the adjacent matrix units \(E_{b+1,b}\) (or \(E_{b-1,b}\)) with coefficients \(e(\pm k b/N)\); the sign of the clock convention merely conjugates the interpolation nodes. For fixed input and output coordinate \(s\)-tuples, the corresponding scalar entries of \(V_{E_{b+1,b}}g\) can be nonzero at **at most \(2s\) distinct sites \(b\)**: at least one of the recorded output coordinates must be \(b+1\) or one of the input coordinates \(b\). The same statement holds on the other orientation. Write \(d\le\min(N,2s)\) for the actual number of possible sites for this entry. On these distinct \(N\)-th roots \(\omega_j\), the degree-\(d-1\) Lagrange polynomial isolating \(\omega_j\) has coefficient \(\ell^1\) norm at most \(2^{d-1}(N/4)^{d-1}\le N^{d-1}\), by the chord separation \(2\sin(\pi/N)\ge4/N\) between distinct roots. Thus the squared moduli of all site-resolved entries sum to at most \(2s\, N^{4s-2}\) times the sum of the squared moduli of the first \(2s\) Fourier entries. The entrywise unit phases in (8) are common for that Fourier equation and do not affect its norm. Summing over input/output tuples, with any uniform Hilbert–Schmidt normalization, gives for each orientation
\[
 \left(\sum_b\|V_{E_{b\pm1,b}}g\|^2\right)^{1/2}
              \le 200(2s)(s+1)^{2s-1}N^{4s-2} a .                                    \tag{9}
\]
The interpolation takes only the needed first \(d\) rows, also when \(2s>N\); it never inverts a matrix of duplicate residue nodes.

Let \(H_0\) denote the right side of (9). Every embedded adjacent \(SU(2)\) rotation is an exponential of \(iA\) for a traceless Hermitian two-site matrix \(A\) of norm \(\le\pi\). Its off-diagonal directions have scores at most \(H_0\) each, and \(\|V_{[E_{b+1,b},E_{b,b+1}]}g\|\le4sH_0\). Thus \(\|V_Ag\|\le20(s+1)H_0\), also bounding the displacement of \(g\) under this rotation by the unitary integral formula. Every \(U\in SU(N)\) is a product of at most \(N^2\) such adjacent rotations: eliminate subdiagonal entries column-by-column from the bottom using neighboring row rotations (at most \(N(N-1)/2\)); the resulting unitary upper triangle is diagonal and its determinant-one phases are a product of at most \(N-1\) adjacent diagonal rotations. Unitary telescoping on the fixed vector \(g\) and then Haar integration on \(SU(N)\), whose invariant subspace is the same here as that of \(U(N)\), prove (7) with the stated \(C_s\).

Alternatively the independent [adjacent-gap Gram argument](physical_bloch_polynomial_lie_coercivity.md) proves \(\|g-P_{\rm Haar}g\|\le C s N^6 a\) with an **absolute** \(C\). Its single diagonal Hermitian combination of native axes has separated adjacent gaps, whose Fourier Gram on an interval of length \(N^4\) controls all site-resolved neighbor generators. The same adjacent unitary decomposition gives the stated polynomial loss. Accordingly the contradiction following (6) works with \(\eta_s^{\rm poly}=c\beta^2/(s^2N^{12})\), where, for instance, take any \(0<c\le\min(10^{-8},1/(100C^2))\). This also ensures the radial neighborhood needed in (3). The proof of (3) and (5) did not use the magnitude of the raw coercivity constant. Thus the remainder of this paragraph and (2) apply with **either** rate.

On the nonpermanent complementary space \(P_{\rm Haar}g=0\). Thus (6), (7) contradict \(1-|z|^2\le2\eta_s\). There are no larger-than-unit eigenvalues by bounded flat trace, so this proves (1). The trace norm of the restricted transfer is \(\le7100 N^{2s-2}\) by the same weighted-permutation count as in the fourth-moment note, using the exact internal multiplicity at each Fourier index and \(e^{8s|\beta|}\le2\). The [finite-compression trace bound](physical_native_bloch_uniform_fourth_mixing.md) then proves (2); invariant tensors contribute their exact Haar trace.

For the stated mixed powers, view \((\operatorname{Ad} U)^{\otimes s}\) as \(U^{\otimes s}\otimes\overline U^{\otimes s}\). Insert the tensor product of permutations with cycle lengths \((p_i)\) and \((q_j)\) in the two slots. Its trace times this tensor operator is the required product, by summing the indices around each cycle. This unit-norm constant insertion commutes with **every** fiber map, the endpoint gauges and the invariant projection. Consequently the twisted-cover trace with this insertion is exactly the compatible average of the mixed product. To bound its complementary weighted trace, decompose into the orthogonal eigenspaces of the insertion; the restricted traces obey the same spectral-radius bound, and the sum of their trace norms equals the total trace norm. The invariant contribution is the Haar mixed product by integrating this exact representation identity.

[Finite relabeling/phase controls](../../computations/verification/replay_native_fgr_phase_alignment.py) and [site interpolation controls](../../computations/verification/replay_native_sparse_commutant_bound.py). They guard the algebraic interfaces; the degree-uniform transfer bound is analytic.
