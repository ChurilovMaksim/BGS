# Mixed-conjugation extension of arbitrary-endpoint two-edge contraction (working companion)

**Exact source:** `native_uniform_two_edge_permuted_endpoint_stationary_contraction_working.md`, SHA256 eddd46e508d2b16036aa8d7d5f53e952c7a1a3c5ca0cbd5e25f3bf3fd9d222a5. This companion does not modify that source. It uses precisely its same literal all-odd four-branch phase and error, not a phase-averaged matrix.

For a complex scalar z, let z^[+]=z and z^[-]=conj(z). Let pi be any map on physical row labels, and assign arbitrary signs sigma_i,eta_i in {+1,-1} to each row. Then

\[
 B_{iv}=U_{iv}^{[\sigma_i]}U_{v,\pi(i)}^{[\eta_i]},\qquad
 \sup_{\pi,\sigma,\eta}\|B\|_{2\to2}\le C N^{-c}.
\]

This is the opposite-orientation product: internal label v is the column of the first factor and the row of the second. The bound extends the unconjugated case to every sign choice, including row-dependent choices. It must not be confused with same-orientation products such as U_iv conj(U_iv), whose bistochastic matrix has norm one exactly. No sign version of that false same-orientation assertion is claimed.

**Proof.** Partition rows into at most four sets according to their two signs. It suffices to prove a uniform estimate on each rectangular submatrix with a fixed pair sigma,eta, since stacking them costs at most a factor two in operator norm. In the exact phase calculation of the source §1, the signed phase is sigma S_r(x,z)+eta S_s(z,y). Its bare z-dependent polynomial is

\[
 -3(\sigma+\eta)z^2/8+(\sigma X+\eta Y)z/4,
 \qquad X=x-3r\pmod4,\quad Y=y+s\pmod4.
\]

The quadratic term cancels between rows within the fixed sign group. The perturbation is sigma G_1(X,z)+eta G_2(Y,z), with identical deck gluing and fixed-strip bounds. Its derivative Fourier coefficient at 35/4 is

\[
 H_{\sigma,\eta}(X,Y)=\eta\tau h_0 e(-Y/4)+E_{\sigma,\eta}(X,Y),
 \qquad \|E_{\sigma,\eta}\|_{C^1}\le 10^{51}\tau^2.
\]

Indeed the first factor has no Fourier coefficient at this frequency at linear order and the second has the same unique anchor as the source §1, multiplied by eta. For two rows set delta=delta_X+delta_Y as there, and d=dist_4(sigma X+eta Y,sigma X'+eta Y'). The mean alias bound is d/4. The reverse triangle inequality on the circle yields |delta_X-delta_Y|<=d because the signs preserve distances. If d>=delta/4 the derivative separation is at least delta/16; otherwise delta_Y>3delta/8 and the anchor separation is at least tau|h_0|delta_Y-10^51 tau^2 delta. Thus for every integer sampling alias the same c_tau delta lower bound on the phase-difference derivative supremum follows. The high aliases have bare slope magnitude <=delta/4 as before. All subsequent compactness/finite-type, cutoff Poisson and row-Gram Schur steps of source §2 are unchanged, with the same uniform derivative bounds (conjugation preserves flat amplitude size, and fixed signs preserve common-strip analytic phase bounds). The entrywise product approximation error is unchanged. For a fixed sign group one simply sums over fewer row indices; distinct x still hold. This proves the claimed all-sign estimate.

**Exact signed injective application.** For L distinct predecessors x_i, arbitrary successors y_i, and arbitrary signs on the two opposite-orientation edges of each selected internal vertex, condition all other labels and an available set J. The corresponding complex sum over injective v_i in J remains the permanent subset sum of the above rectangular B matrix, exactly as in source §3. Hence it is bounded by

\[
 C^L N^{-cL}\sqrt{\binom{|J|}{L}}.
\]

This covers mixed-conjugation coordinate graphs with actual degree-one vertices incident to an incoming and an outgoing edge (regardless of shore). If a selected vertex has both edges incoming or both outgoing, or its predecessor assignment is not distinct, this stated argument does not apply. Likewise it provides no estimate for a complete dense two-hole weighted character sum: fixed-support conditioning, selected-vertex restrictions, and remaining graph counting remain necessary. No J2 or BGS claim follows.
