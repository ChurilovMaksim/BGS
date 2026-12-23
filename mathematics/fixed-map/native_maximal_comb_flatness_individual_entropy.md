# Maximal-isotropic comb flatness and individual entropy

**Claim:** `BGS-TRACE-1118`.

**Literal scope.** \(U_N=K_NM_N\), \(K_N=e^{iN\tau A_N}\), \(\tau=10^{-80}\), zero character, \(N=p^n,\ p=41\). Set \(d=\lfloor n/2\rfloor\), \(L=p^d\), \(P=N/L^2\in\{1,p\}\). Use the exact modular Weyl group of torsion labels \(K_{d,N}=(N/L)(\mathbb Z/N)^2\) and its joint character projections \(P_\chi\) (each rank P). There exist \(C,\gamma>0\) such that
\[
 \sup_{\chi,\psi}\|P_\chi U_NP_\psi\|_{\rm op}\le C N^{-\gamma}.
\tag{1}
\]
Consequently every normalized actual Floquet eigenstate \(u\) satisfies
\[
 \max_\chi\langle u,P_\chi u\rangle
       \le \frac{1}{1+(1-CN^{-\gamma})^2}
       =\tfrac12+O(N^{-\gamma}).
\tag{2}
\]
The right side is used only for sufficiently large N so \(CN^{-\gamma}<1\). This is an **individual all-eigenstate result only at maximal depth**; it does not extend to one fixed depth or to large unions of these colors. It is not a Pell clock or unmarked spectral limit estimate.

## 1. Exact rank-P comb basis and phases

Write \(e_m(t)=e^{2\pi i t/m}\), and use ordinary Euclidean norm on \(\mathbb C^N\) here; normalized discrete RMS will appear only for the mixed symbol. The generators of the commuting torsion group can be taken as \(T_N(PL,0)\), translation by \(PL=N/L\), and \(T_N(0,PL)\), multiplication by \(e_L(x)\). The full modular group is an honest isotropic commuting group: \((PL)^2/N=P\) is integer, including its half-Weyl multiplier in the modular convention. Define, for \(0\le r,s<L,\ 0\le\ell<P\),
\[
 \phi_{r,s,\ell}(x)
 =L^{-1/2}\mathbf1_{x=x_0+PLj,\ j\in\mathbb Z_L}\ e_L(sj),
 \qquad x_0=r+L\ell.
\]
It has translation eigenvalue \(e_L(s)\) and multiplication eigenvalue \(e_L(r)\). Distinct \(\ell\) have disjoint support, distinct s are the exact Fourier basis on each support, and distinct r lie on disjoint site residues. These \(P L^2=N\) vectors form an orthonormal basis; the P vectors with fixed r,s span the color. Fourier in the normalized plane waves \(N^{-1/2} e_N(xy)\) gives exactly
\[
 \widehat\phi_{r,s,\ell}(y)
       =(PL)^{-1/2}\mathbf1_{y\equiv s\ (L)} e_N(-x_0y).
\tag{3}
\]
The bare \(M_N\) conjugates the isotropic Weyls by the exact linear covariance, hence permutes joint color projections; its action inside a rank-P block is unitary. It therefore suffices to prove (1) with \(K_N\).

Use the actual mixed symbol \(b_N(q,v)\) from the established [one-kick complete Weyl/column proof](physical_full_deck_weyl_matrix_20261208.md), §§2–3:
\[
 \langle x|K_N|\text{plane }y\rangle
 =N^{-1/2}e_N(xy)b_N(x/N,y/N),\quad
 b_N=e^{iN\Phi(q,v)}a(q,v)+E_N(q,v), \quad
 \|E_N(\,\cdot\,,v)\|_{\ell^2_N(q)}\le C/N
\tag{4}
\]
uniform at all grid momenta, with \(a\) smooth and the real phase \(\Phi\) analytic periodic. This is the ordinary midpoint actual \(A_N\) and not a raw-symbol approximation. In particular \(\|\Phi/\tau-g\|_{.17}<10^{-59}\) in that proof, and the \((1,0)\)-Fourier coefficient of \(g\) has real part \(1/20\); hence \(\partial_q^3\Phi\) is not identically zero. This uses only the one-kick graph and zero boundary convention, no long propagation.

For a target \((r',s',\ell')\) set \(x'_0=r'+L\ell'\). Insert (3) and (4) and write \(x=x'_0+PL j,\ y=s+Lh\) with \(0\le j<L,\ 0\le h<PL\). The combined cross quotient \((PLj)(Lh)/N=jh\) is integer, and the remaining phase is exactly separated:
\[
 \langle\phi_{r',s',\ell'},K_N\phi_{r,s,\ell}\rangle
 =\frac{e_N((x'_0-x_0)s)}{PL^2}
  \sum_{h=0}^{PL-1} e_{PL}((x'_0-x_0)h)
  \sum_{j=0}^{L-1} e_L((s-s')j)
      b_N(q'_0+j/L,v_0+h/(PL)),
\tag{5}
\]
where \(q'_0=x'_0/N,\ v_0=s/N\). All vectors and factors are Euclidean-normalized. For instance the prefactor from the two amplitudes and (4) is \(L^{-1/2}(PL)^{-1/2}N^{-1/2}=1/(PL^2)\); no additional Gauss or ordinary half phase is inserted in (5). The raw modular torsion projectors were used for the comb basis; (4) uses the ordinary midpoint representation of the same original operator.

The average error from \(E_N\) is \(O(L^{-3/2})\) uniformly: at each fixed grid momentum, the q subgrid RMS is at most \(\sqrt{N/L}\,C/N\) by restriction of the full q RMS, and absolute average is bounded by subgrid RMS. This remains true after either separated phase.

## 2. Uniform quantitative cancellation on the rectangular comb grid

Put \(F_0=\partial_q^3\Phi\), a nonzero analytic function on the real torus. It has a quantitative small-ball estimate
\(\mathrm{area}\{|F_0|\le t\}\le Ct^{\beta_0}\) for some \(\beta_0>0\): if all directional derivatives of every order vanished at one point, analytic continuation would give \(F_0\equiv0\), so compactness produces a uniform finite order and positive derivative lower bound on finitely many local boxes, and one-dimensional divided differences along those directions give the estimate. The same proof is uniform on a fixed sufficiently small compact finite-Fourier neighborhood if desired, because the Fourier witness persists and the fixed-time analytic graph and its derivatives depend continuously on the coefficients.

Choose threshold \(\delta=L^{-1/100}\). For each \(v=v_0+h/(PL)\) subdivide q into \(O(\delta^{-1})\) intervals of length comparable to a small fixed multiple of \(\delta\). Mark good intervals if \(|F_0(q_{\rm mid},v)|\ge\delta\). Bounded real fourth derivatives of \(\Phi\) ensure that all points on a good interval have \(|F_0|\ge\delta/2\) and the same sign, and all points on a bad interval satisfy \(|F_0|\le2\delta\). The fraction of bad points in the full translated q,p grid is uniformly \(O(\delta^{\beta_0})\): each bad point's attached rectangular fundamental grid cell is contained in the enlarged fixed smooth sublevel \(|F_0|\le 2\delta+C/L\), by its uniform Lipschitz bound and \(P\le p\); the cells are disjoint up to boundaries and have equal normalized area \(1/(PL^2)\). This holds uniformly over all r,s offsets without claiming a separate small sublevel along every p row.

On a good q interval and fixed v the real phase of the inner j-sum is
\(f(j)=N\Phi(q'_0+j/L,v)+(2\pi(s-s')/L)j\). It has a constant-sign third derivative with
\[
 c\delta/L\le |f'''(j)|\le C/L,
\]
since \(N/L^3=P/L\) with \(1\le P\le p\). Linear detuning does not enter. For explicit uniform dependence, apply the elementary finite Weyl differencing inequality with \(H=\lfloor L^{1/3}\rfloor\), or the trivial bound for intervals shorter than H. For each \(h\le H\), the differenced phase \(f(j+h)-f(j)\) on the intersection subinterval has second derivative with one sign between \(c h\delta/L\) and \(C h/L\). The elementary second derivative bound, for interval length \(T\le L\), is
\[
 O\!\left(\delta^{-1/2}\big(T\sqrt{h/L}+\sqrt{L/h}\big)\right).
\]
One proof: the first derivative is monotone, crosses \(O(1+T h/L)\) multiples of \(2\pi\); delete derivative bands of width \(\asymp\sqrt{h\delta/L}\), whose lengths are controlled by the second derivative lower bound. On complementary monotone derivative intervals apply the first derivative geometric-sum estimate with that distance from \(2\pi\mathbb Z\). Summing the deleted integer counts and complementary estimates yields \(O((1+T h/L)/\sqrt{h\delta/L})\), as displayed. The finite Weyl inequality therefore bounds the original j-sum by \(C\delta^{-1/4}L^{5/6}\) on each good interval and each partial subinterval: the squared bound is at most \(C[L^2/H+\delta^{-1/2}(L^{3/2}H^{1/2}+L^{3/2}H^{-1/2})]\). Inserting the amplitude \(a\) has fixed bounded variation and norm on each interval uniformly in v, so partial summation preserves the estimate. At most \(O(\delta^{-1})\) good intervals occur per v row, and the last p-row average in (5) costs nothing after taking absolute values. Consequently
\[
 \big| (5) \big|
 \le C\left(L^{-3/2}+\delta^{\beta_0}
                  +L^{-1/6}\delta^{-5/4}\right)
 \le C' L^{-\gamma_0}
\tag{6}
\]
for fixed \(\gamma_0>0\). There is no assumption of random independent phases or a Riemann-sum approximation of the oscillatory function \(e^{iN\Phi}\). The Riemann-grid step bound is applied only to the nonnegative bad-set count.

Each block is \(P\times P\) with \(P\le p\) fixed, so its op norm is at most P times the largest absolute entry estimate (6). As \(N=PL^2\), this proves (1), and the bare permutation transfers it to U. If \(u\) is an eigenstate, write \(c_\chi=\|P_\chi u\|^2\) and use
\[
 \sqrt{c_\chi}=\|P_\chi Uu\|
 \le \|P_\chi U P_\chi\|\sqrt{c_\chi}
        +\|P_\chi U(I-P_\chi)u\|
 \le C N^{-\gamma}\sqrt{c_\chi}+\sqrt{1-c_\chi}.
\]
Rearrangement proves (2). For lower depth the same individual comb entries would not yield a block norm without paying an unbounded internal dimension; in particular this is not the fixed p-torsion (depth 1) individual problem.


## 3. Uniform individual uncertainty in a polynomial number of maximal colors

Let \(c_N=\sup_{\chi,\psi}\|P_\chi U_NP_\psi\|_{\rm op}\le C N^{-\gamma}\), and write \(x_\chi=\|P_\chi u\|\) (\(\sum_\chi x_\chi^2=1\)) for one actual normalized eigenstate. For a set \(\mathcal S\) of colors, the block row/column sum estimate gives \(\|P_\mathcal S U P_\mathcal S\|\le|\mathcal S|c_N\) (\(P_\mathcal S=\sum_{\chi\in\mathcal S}P_\chi\)). The same eigenvector inequality as in (2) then shows
\[
 \sup_{|\mathcal S|\le N^\sigma}\sum_{\chi\in\mathcal S}x_\chi^2
       \le\tfrac12+o(1)\qquad(0<\sigma<\gamma),
\]
uniformly for every eigenstate. A stronger Shannon entropy bound uses the direct-sum block norm interpolation: as an operator from \(\ell^1\) direct sum of the color Hilbert spaces to \(\ell^\infty\) direct sum, \(U_N\) has norm at most \(c_N\); between the \(\ell^2\) sums it is unitary. By finite-dimensional vector-valued Riesz–Thorin (or its usual scalar analytic proof using the normalized blocks and scalar weights), for \(0<t<1\)
\[
 \|x\|_{2/(1-t)}\le c_N^t \|x\|_{2/(1+t)}
\]
because input and output amplitudes agree for an eigenstate. Put \(v_\chi=x_\chi^2\). The derivative of \(\log\|x\|_r\) at \(r=2\) is \(\tfrac14\sum_\chi v_\chi\log v_\chi\), including zeros by continuity. Since the two exponents have derivatives \(+2\) and \(-2\), taking \(t\downarrow0\) gives
\[
 \boxed{-\sum_\chi v_\chi\log v_\chi\ \ge\ -\log c_N
             \ \ge\ \gamma\log N-O(1).}
\]
This holds for **every** eigenstate at maximal depth. More generally the conjugate Rényi orders \(\alpha=1/(1+t),\beta=1/(1-t)\) satisfy \(H_\alpha(v)+H_\beta(v)\ge-2\log c_N\). This entropy conclusion alone does not force any bound on a depth-1 color, nor does it mean the largest individual maximal-depth weight has a polynomial decay rate.


## 4. Every fixed clock has maximal-comb block flatness; individual maximum weight tends to zero

This strengthens (2) to \(\sup_{u,\chi}\langle u,P_\chi u\rangle=o(1)\), where the supremum is over **all actual eigenstates** and maximal-depth colors. There is no quantitative growing-clock assertion; the entropy rate in Section 3 already follows from the one-step power bound.

We use the exact [fixed-power plane-comb formula](fixed_power_plane_comb_flatness.md), all three sections. For completeness, with \(\hbar=(2\pi N)^{-1}\), \(F=S^{-1}\) in that note for the bare linear factor, its literal full plane kernel has exact one-step form
\(C_\hbar e^{i(F_0+G_\tau)(Q,q)/\hbar}B_\hbar(Q,q)\).
The one-step action \(F_0+G_\tau\) is the generating function of the actual classical map (we use its inverse/forward convention as in the source), and the amplitude and perturbation are analytic and uniformly bounded on a fixed strip, with the perturbing second derivatives tiny at the literal coupling. The exact fixed-\(r\) plane composition has phase
\[
 S^{\rm int}_r(Q,q;u)=\sum_{j=0}^{r-1}(F_0+G_\tau)(q_{j+1},q_j),
 \quad q_0=q,\ q_r=Q,\ u=(q_1,\ldots,q_{r-1}).
\]
Its internal Hessian is uniformly strictly negative definite on the real slice, so there is a unique real critical point \(u_*(Q,q)\), real analytic in the endpoints by the implicit function theorem. Let \(S_r(Q,q)=S^{\rm int}_r(Q,q;u_*)\) be the reduced action. For fixed r, endpoints in any fixed compact set, the exact contour identity in that proof gives the uniform stationary expansion
\[
 K_r(Q,q)
 =\hbar^{-1/2}e^{i S_r(Q,q)/\hbar}
          \big(A_{r,\hbar}(Q,q)+O_r(\hbar^{1/5})\big),
 \qquad \sup_\hbar\|A_{r,\hbar}\|_{C^1}<\infty .
\tag{7}
\]
Here is a direct check from its contour, avoiding any uniform long-time theorem. The contour is \(u_*+t-i\psi(t)\) with \(\psi(t)=t\) near zero; the centered imaginary phase is \(\ge c\sum_j \min(t_j^2,|t_j|)\). The part where some \(|t_j|>\hbar^{2/5}\) contributes an exponentially small \(O_r(e^{-c'\hbar^{-1/5}}\hbar^{(r-1)/2})\) to the internal integral, after keeping a fixed fraction of that contour bound for the other integrations. Inside all these inequalities, Taylor expand at \(u_*\), writing \(H_r\) for the real negative internal Hessian. The phase remainder after the quadratic term is \(O_r(\hbar^{6/5})\) and thus exponent error \(O_r(\hbar^{1/5})\). The amplitude product differs from its \(u_*\) value by \(O_r(\hbar^{2/5})\), by uniform complex Cauchy bounds for \(B_\hbar\); the contour Jacobian is exactly \((1-i)^{r-1}\) there. The quadratic exponent is \(t^{\mathsf T}H_r t/\hbar\) since \(i(1-i)^2/2=1\). Extend that Gaussian tail and integrate, obtaining the leading factor \((1-i)^{r-1}(\pi\hbar)^{(r-1)/2}/\sqrt{\det(-H_r)}\) times the stationary amplitude product. Restoring \(C_\hbar^r\) with \(|C_\hbar|\asymp\hbar^{-1/2}\) proves (7); the leading factor after extracting \(\hbar^{-1/2}\) is uniformly \(C^1\) on fixed compact endpoint domains from analytic stationary \(u_*\), the determinant gap, and the same amplitude derivative bounds. For \(r=1\) use the exact one-step formula.

There is at least one third directional derivative of \(S_r\) that is not identically zero on the connected real \((Q,q)\) plane. Indeed matching the internal momenta at the stationary path and differentiating the reduced action show that \(S_r\) generates the actual r-fold plane map: endpoint momenta are \(\partial_Q S_r,-\partial_q S_r\) in the source convention. Every physical initial q,p yields such endpoints by following the actual map; its internal path satisfies the stationary equations and hence is the unique real critical point of the action for those endpoints. If \(S_r\) were quadratic, its \(Qq\) coefficient would be nonzero (otherwise the input momentum with fixed q could not vary), and the generated plane map would be affine. Its torus homology forces its linear part to be the bare \(S^{\pm r}\), so it would conjugate every translation to a translation. This contradicts the actual all-shift mixed classical nonconjugacy of TRACE-1076 for nonzero r. Thus \(S_r\) is nonquadratic. One may choose \(e\in\{(1,0),(0,1),(1,1),(1,-1)\}\) such that \(D_e^3 S_r\not\equiv0\): if all four vanished, the four coefficients of the symmetric cubic derivative tensor would vanish identically, forcing a quadratic action. For any one of the finite input images in the exact periodization, this derivative remains a nonzero analytic function of the endpoints on its compact rectangle, since the image translates q by a fixed integer.

The exact finite quotient states
\[
 (U_N^r)_{xy}=\zeta_N^r N^{-1}
    \sum_{\ell=0}^{b_r-1}K_r(x/N,y/N+\ell),
\]
with \(b_r\) fixed for fixed r. Insert (7) and the position comb bases from §1 on **both** endpoints. Each \(P\times P\) block entry is a finite sum of normalized \(L\times L\) comb-grid sums with mesh \(1/L\) in q and Q, unit linear phases from the basis positions, amplitude uniformly bounded in \(C^1\), and real exponent \(2\pi N S_r\) on the corresponding image rectangle. Precisely, the scalar before the \(L^2\)-term sum is \(L^{-1}N^{-1}\hbar^{-1/2}=O(1/(\sqrt P L^2))\), since \(N=PL^2\); the error of (7) thus contributes only \(O_r(\hbar^{1/5})\) after summation. The selected primitive integer direction e parametrizes \(O(L)\) discrete lines on the rectangle, each with \(O(L)\) points, and the phase along each has third derivative comparable to \(P D_e^3 S_r/L\). On each fixed image use exactly the two-dimensional analytic sublevel bound and grid-cell fattening of §2 (now on a fixed compact rectangle rather than a torus). Along a line, subdivide into \(O(\delta^{-1})\) intervals using the bounded next derivative, and apply the same third-derivative estimate to each good interval. Unit basis phases are linear along that line. With \(\delta=L^{-1/100}\), each normalized sum is \(O_r(N^{-\gamma_r})\) for some \(\gamma_r>0\). This proves
\[
 \sup_{\chi,\psi}\|P_\chi U_N^r P_\psi\|_{\rm op}\le C_r N^{-\gamma_r}
       \qquad\text{for each fixed }r\ne0 .
\tag{8}
\]
Negative r follows by adjunction. No uniformity in r is asserted; in particular this proof does not give a log number of flat maximal-color blocks.

Finally fix any integer \(H\ge1\). For any normalized eigenstate \(u\) and any \(\chi\) with \(p_\chi=\|P_\chi u\|^2>0\), let \(v=P_\chi u/\sqrt{p_\chi}\), a unit vector in the color. The H vectors \(U^jv,0\le j<H\), have Gram norm \(1+o_N(1)\), uniformly in \(v,\chi\), since their offdiagonal entries are bounded by (8) at the finitely many fixed differences. Their overlaps with the actual eigenstate have common squared modulus \(p_\chi\). Bessel gives \(H p_\chi\le1+o_N(1)\), with uniform error for fixed H. Thus \(\limsup_N\sup_{u,\chi}p_\chi\le 1/H\) for each fixed H, and taking H arbitrarily large proves the uniform \(o(1)\) statement and uniform divergence of the maximal-color min entropy. No inference is made for depth 1, any predetermined growing H, or terms at the Pell time.


The same fixed-\(H\) Bessel argument is uniform for a union \(\mathcal S_N\) of subpolynomially many maximal-depth colors, not just for a single color. Indeed \(\|P_{\mathcal S_N} U^r P_{\mathcal S_N}\|\le |\mathcal S_N| C_r N^{-\gamma_r}\) for each fixed nonzero r by the block row/column sum. If \(|\mathcal S_N|\le B_N=N^{o(1)}\), this tends to zero uniformly in the chosen set. Use the normalization of \(P_{\mathcal S_N}u\) as v, then let fixed H grow after N. Thus \(\sup_{u,\ |\mathcal S|\le B_N}\sum_{\chi\in\mathcal S}p_\chi=o(1)\). Equivalently, for any fixed tolerance \(\epsilon>0\), pick one fixed \(H>2/\epsilon\) and a positive \(\sigma<\min_{1\le r<H}\gamma_r\); for all large N no set of at most \(N^\sigma\) maximal colors captures more than \(\epsilon\) of any actual eigenstate. The exponent in this last statement is allowed to depend on the target tolerance.

## 5. Every vector in a shrinking Floquet spectral subspace also spreads over maximal colors

Let \(M_N=N^{o(1)}\) and \(\delta_N\to0\) be arbitrary, and \(P_I(U)\) the spectral projection for a moving arc \(I\) of angular length at most \(\delta_N\). At maximal isotropic depth, for all changing color sets \(|\mathcal S|\le M_N\),
\[
 \sup_{I,\mathcal S}\|P_{\mathcal S}P_I(U)\|_{\rm op}\ \longrightarrow\ 0.
\tag{11}
\]
To see this take a unit \(u\in\operatorname{ran}P_I(U)\), and let \(\lambda\) be the center of the arc, so \(\|U^{\pm j}u-\lambda^{\pm j}u\|\le j\delta_N\) for each fixed j by the spectral theorem. Set \(p=\|P_{\mathcal S}u\|^2\); if \(p>0\), \(v=P_{\mathcal S}u/\sqrt p\) is a unit color-supported test. For each fixed \(H\), (8) and the block sum bound \(\|P_\mathcal S U^r P_\mathcal S\|\le M_N C_r N^{-\gamma_r}\) make the Gram norm of \(U^jv,\ 0\le j<H\), at most \(1+o_N(1)\), uniformly. The overlap with u of each has magnitude at least \((\sqrt p-H\delta_N)_+\), since \(|\langle v,u\rangle|=\sqrt p\). Bessel gives \(H(\sqrt p-H\delta_N)_+^2\le1+o_N(1)\). Take N→∞ and then arbitrarily large fixed H. Empty spectral subspaces contribute zero.

For every such \(u\), its color Shannon entropy is at least \(\gamma\log N-o(\log N)\), with \(\gamma\) from the one-step block estimate. Write \(p_\chi=\|P_\chi u\|^2\), \(q_\chi=\|P_\chi Uu\|^2\). The same block Riesz–Thorin argument, without assuming these amplitudes equal, gives
\((H(p)+H(q))/2\ge-\log c_N\). Their total variation is at most \(\|Uu-\lambda u\|\le\delta_N\) by block Cauchy applied to the difference of squared norms. The entropy difference is at most \(h_2(t)+t\log(k-1)\) with \(t\) that total variation, using maximal coupling/conditioning on disagreement. This is \(o(\log N)\). Thus the entropy bound holds uniformly on the whole shrinking spectral subspace, even for superpositions of eigenstates and possible repeated levels. This corollary has no implication for a fixed-depth color or the unscaled number of levels in the arc.
