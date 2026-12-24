# Actual coherent chords forbid a contracting mesoscopic low–low gate

**Claim:** BGS-TRACE-1147.

**Scope.** The original finite midpoint kicked cat \(\tau=10^{-80}\), zero characteristic at odd \(N=41^n\). This is an obstruction in the actual native one-step affine transfer, not a surrogate model. For every physical Weyl center \(w\), a centered aperture of radius \(H\) with \(\sqrt N\ll H=o(N)\) gives a kick compression norm \(\ge1-C_\tau N/H^2\). The conclusion includes every winding macro date, despite the entrywise physical macro-\(N^{-1/21}\) bound. A chain version below shows that the full low-projected short-blank core itself can have norm \(1-o(1)\). It therefore does not suffice to replace the earlier high-persistent-core deletion by a low-core norm bound. This is not a bound for complete signed winding or for a closed trace.

## 1. Exact native chord-preserving classical points

Let \(C=C_\tau\) be the actual classical state-propagation kick lift (with the inverse-flow orientation associated with the chosen Heisenberg convention) of the Hamiltonian flow on \(\mathbb T^2\). For any physical chord \(a\in\mathbb T^2\), the map \(Q_a=C^{-1}T_{-a}CT_a\) is Hamiltonian and \(C^1\)-close to the identity uniformly in \(a\), since \(Q_a(t)=C_t^{-1}T_{-a}C_tT_a\) is a small periodic Hamiltonian path. There is a point \(x\) with \(Q_a x=x\), i.e. \(C(x+a)=C(x)+a\) modulo the lattice. This follows directly by mixed generating coordinates, without invoking a fixed-point theorem on a large Hamiltonian group.

For completeness let \((q,p)\mapsto(Q,P)\) denote the lift of any such small periodic Hamiltonian path at its endpoint. The mixed map \((q,p)\mapsto(q,P)\) is a diffeomorphism preserving lattice translations by the small derivative bound. Let \(\theta=p\,dq\). There is an action primitive \(V\) with \(dV=P\,dQ-p\,dq\): if \(\iota_{X_t}d\theta=-dH_t\), take the integral along the path of \(\theta(X_t)-H_t\). The Hamiltonian \(H_t\) is periodic. Consequently \(V(q+1,p)=V(q,p)\) and \(V(q,p+1)-V(q,p)=Q-q\), by the integral of the q-velocity. Hence \(\mathcal S(q,P)=(Q-q)P-V(q,p(q,P))\) is periodic and
\[
 d\mathcal S=(p-P)\,dq+(Q-q)\,dP.
\]
At a critical point of this real torus function \(Q=q,P=p\), giving the asserted fixed point for \(Q_a\).

## 2. Native coherent Weyl localization

A unit periodized torus Gaussian \(\psi_{x,N}\) of width \(N^{-1/2}\) in both directions, centered at \(x=(q,p)\), satisfies
\[
 \big\|(V_{e_i}-e(x_i))\psi_{x,N}\big\|\le C/\sqrt N,\qquad i=1,2.
\tag{1}
\]
Use the ordinary midpoint convention \(V_d=\operatorname{Op}_N e(d\cdot x)\) of the physical winding proof. For example, on grid \(t\in N^{-1}\mathbb Z/\mathbb Z\) take the normalized periodization of \(\exp[-\pi N(t-q)^2]e(Np(t-q))\); multiplication by \(e(t)\) differs from its value at q by \(O(|t-q|)\), and a shift by \(1/N\) after removing its phase \(e(p)\) costs \(1/N\) times the \(O(\sqrt N)\) normalized derivative of the Gaussian envelope. The estimates are uniform in the translated sampling grid by the Gaussian sums, and folded-copy cross-errors are exponentially small. This avoids requiring a fractional quantum Weyl translation. For any unit \(\phi\) and base center x put \(d_N(\phi,x)=(\sum_i\|(V_{e_i}-e(x_i))\phi\|^2)^{1/2}\). The product law for \(V_d\), two telescoping sums and the midpoint phase show
\[
 \|(V_d-e(d\cdot x))\phi\|\le |d|_1 d_N(\phi,x)+C|d|_1^2/N .
\tag{2}
\]
Negative powers have the same residual since the generators are unitary.

Fixed-time midpoint Egorov for \(K_N\) on the two primitive symbols gives
\(K_N^* V_{e_i} K_N=\operatorname{Op}_N(e_i^{\rm fun}\circ C)+O_\tau(N^{-1})\), where \(e_i^{\rm fun}(x)=e(x_i)\), with \(C\) in the state-propagation convention just specified. One direct justification is the exact sine commutator on the finite Fourier modes: expand \(N\sin(\pi s/N)\) at \(\pi s\), and sum the cubic uniform error against the bounded weighted Fourier norms of the smooth transported primitive symbols over fixed kick time. Unitary Duhamel gives even \(O_\tau(N^{-2})\); retaining \(O(N^{-1})\) suffices here. Thus (2) gives \(d_N(K_N\phi,Cx)\le C_\tau d_N(\phi,x)+C_\tau/N\), uniformly in x. For \(U_N=K_NM_N\) the bare cat Egorov is exact. The same derivation for \(F=CL\) gives the safe numerical bound
\[
 d_N(U_N\phi,Fx)\le20\,d_N(\phi,x)+C_\tau/N.
\tag{3}
\]
Indeed the two symbols \(e_i^{\rm fun}\circ F\) differ from single characters with frequency the rows \((3,-4)\), \((-2,3)\), respectively, by \(O(\tau)\) in the \(\sum |d|_1|\widehat f(d)|\) norm. The bound follows from the uniform analytic strip and the explicitly tiny kick (\(\sum |g_d|<2\), \(|d|<10\), derivative and Fourier bounds from the physical complete-deck note are more than sufficient to make this difference \(<1\)). Their combined coefficient in (2) is therefore \(\le\sqrt{8^2+6^2}=10<20\).

Let \(X=\sqrt N\,|\phi_x\rangle\langle \phi_y|\) be a unit vector for the normalized Hilbert–Schmidt norm. Conjugation by each primitive \(V_{e_i}\) acts on \(X\) to within \(d_N(\phi_x,x)+d_N(\phi_y,y)\) of multiplication by \(e(x_i-y_i)\). The same conjugation is diagonal on the Weyl basis \(V_v\), with the exact primitive character \(e_N(-e_i\cdot Jv)\), in the physical midpoint convention. The resulting coefficient estimate is
\[
 \sum_v \frac{\operatorname{dist}_\infty(v-w,N\mathbb Z^2)^2}{N^2}
                      |\langle V_v,X\rangle_{2,N}|^2
 \le C\big[d_N(\phi_x,x)^2+d_N(\phi_y,y)^2\big],
\tag{4}
\]
where \(w\) is the corresponding possibly nonintegral Weyl center of the physical chord \(x-y\). This uses the exact primitive character at the center and \(|e(s)-1|\ge4\operatorname{dist}(s,\mathbb Z)\). In the conventions of the [dense winding proof](dense_opposite_winding_microscopic_visit_elimination.md), \(w\equiv NJ(x-y)\). Formula (4) also holds when the center is not a lattice point, and moving center by \(O(1)\) increases its numerator bound by at most \(O(1)\).

If working on the non-scalar Weyl subspace, subtract the scalar component before normalizing the packet. Its normalized Hilbert--Schmidt amplitude satisfies \(|\langle I,X\rangle_{2,N}|\le N^{-1/2}\). Actual unitary conjugation preserves this component and all Weyl aperture projections commute with the scalar projection. Removing it changes the squared projection loss by at most the normalization factor \(1/(1-N^{-1})\); hence the same moment-based aperture-loss estimates, and the same chain estimate below, hold in the non-scalar restriction.

## 3. Actual one-step obstruction, including macro windings

Given w, choose classical chord a corresponding to \(w/N\), then use §1 to choose \(x,x+a\) with the same chord after C. The Weyl vector \(X=\sqrt N\,|\psi_{x+a,N}\rangle\langle\psi_{x,N}|\) and its actual \(Y=\operatorname{Ad}K_N X\) have Weyl squared moment \(O_\tau(N)\) about w by (1),(2),(4). For any input and output aperture radii a fixed constant times H about centers within \(O(1)\) of w, the two squared orthogonal projection losses are \(O_\tau(N/H^2)\). The unitary identity for \(T=\operatorname{Ad}K_N\),
\[
 \langle P_{\rm out}Y,T P_{\rm in}X\rangle
  =1-\|(1-P_{\rm out})Y\|^2-\|(1-P_{\rm in})X\|^2
         +\langle (1-P_{\rm out})Y,T(1-P_{\rm in})X\rangle,
\]
now gives
\[
 \|P_{\rm out}\operatorname{Ad}K_N P_{\rm in}\|
 \ge 1-C_\tau N/H^2 .
\tag{5}
\]
The projectors can be fixed bounded-eccentricity affine images of the H-ball. No positive lower bound on any single Weyl entry is inferred.

At any winding date, precisely the recentered input after the bare cat and output before the \(b_j\) coordinate correction have physical centers \(NJa_{j+1}+O(1)\) modulo N (dense note §§1–2). The input shape is sent by A and contains a fixed fraction ball. The finite cutoff and the lifted cutoff entries in these two apertures agree exactly up to row and column unit phases: \(H=o(N)\) so the jump difference is \(O(H)<J_0\) and has a unique cutoff lift representative; mapping basis indices by their exact characters \(V_{\ell-c_j}\) gives the signs. The finite kick and its cutoff differ in operator norm by \(\delta_N\le e^{-cN}\) before these orthogonal compressions. The lifted uncut entries coincide with the lifted cutoff entries on this narrow block, because all retained total jumps are below the cutoff. Thus (5) applies also to the actual cut and uncut recentered blocks, including every macro date. In particular with \(H=N^{1-\varepsilon}\), \(0<\varepsilon<1/2\), their norm tends to \(1\), incompatible with any per-hit constant \(<1\) uniform in this range. This is consistent with all entries being small, because the coherent chord vector uses many labels.

## 4. Optional whole-core version for a controlled short-blank length

This is a norm obstruction for the complementary relative-dip block, not a contribution to a closed trace. Use \(0<\varepsilon\le1/20\), \(H=N^{1-\varepsilon}\), \(b_N=\lceil2\log_4\max(1,R/H)\rceil+3\) as in the [actual high-persistence lemma](dense_opposite_winding_centered_blank_envelope.md). For blanks eligible there, allow an extra fixed \(O_\tau(1)\) trimming at both ends (the eligible-length threshold changes only by that constant). Select a core of \(b_N\) steps inside the remaining blank. The same exact hyperbolic deck decay ensures for all these \(b_N+1\) vertices
\[
 \tau\,\max_j \|a_j\|\le c_* H/N
\tag{6}
\]
where \(c_*>0\) can be arbitrarily small fixed by choosing the extra trimming constant. All norms here can use the fixed adapted coordinates.

Choose any actual physical source trajectory \(X_j=F^jX_0\) for the segment, and look for another whose lifted difference is \(a_j+\delta_j\) at every vertex. Since the digit is exactly zero in the blank and \(F=L+\mathcal G\) globally on the lift, solve
\[
 \delta_{j+1}-L\delta_j=\mathcal G(X_j+a_j+\delta_j)-\mathcal G(X_j)
\]
with its stable initial coordinate zero and unstable final coordinate zero. The finite Green solve with those two conditions has sup norm bounded uniformly in \(b_N\) by the stable forward and unstable backward geometric series. The RHS has derivative \(O(\tau)\), so contraction gives an exact second track from \(Y_0=X_0+a_0+\delta_0\), with \(\sup|\delta_j|\le C_\tau'\tau\max|a_j|\). By choosing \(c_*\) in (6) sufficiently small this keeps every physical center of the trajectory chord in the H/10 sub-aperture about the exact recentered chart center, accounting for the \(O(1)\) deck roundings. No assumption of exact zero kick deck is made.

Start with the actual normalized rank-one Gaussian chord at the two initial points and evolve by \(\operatorname{Ad} U_N\) with no intermediate cuts. At date j both endpoint state localization seminorms are \(\le C_\tau 20^j/\sqrt N\) by (1),(3). Formula (4) and the uniform center margin imply projected-out Hilbert–Schmidt norm \(\le C_\tau 20^{b_N}\sqrt N/H\) at *every* vertex. Sequentially inserting the projectors and telescoping unitary evolution therefore costs \(\le C_\tau (b_N+1)\,20^{b_N}\sqrt N/H=o(1)\): the N-power exponent is \(-1/2+(1+2\log 20/\log4)\varepsilon<0\) throughout the stated epsilon range. The same cut lifted chain follows because all pairs of consecutive H-aperture vertices have unique cutoff jumps and the finite-cut norm loss is \(O(b_N\delta_N)\), with the per-date basis signs coherently conjugated. Consequently the fully **low** aperture product along this actual short core has norm at least \(1-o(1)\), while the all-high core is exponentially small. The larger operator for “some vertex low” is \(Q-S\) of the high-persistence lemma; we have not bounded its trace or asserted a lower bound from a single masked subblock (additional terms may cancel). What fails is a uniform contraction on a chain of all low apertures, even with exact local phases and the actual nearzero deck. Interactions across multiple cores or between different windings require truly new phase or global spectral input.
