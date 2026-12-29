# Finite periodic phase resonance: exact half-Bloch microscopic transport and genuine same-pin separation

Use the native ordinary-Weyl pullback \(F=S\circ\Phi_g^{\tau/(2\pi)}\),
\(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), \(\tau=10^{-80}\), and its isotopy lift \(\widetilde F=S\widetilde\Phi\). Throughout \(N\ge3\) is odd. The four physical boundary fibres \(\alpha=(\alpha_1,\alpha_2)\in\{0,\frac12\}^2\) are the four actual descendants of the **same** plane unitary of TRACE610, with one common metaplectic phase, not independent changes of quantization. In the winding convention \(\xi=(u,w)\) of that source use \(\alpha=(w/2,u/2)\). The bare operator \(U_{N,0}\) on the zero fibre is the given \(U_N\). For any smooth circle-valued \(w=\chi_m e^{ib}\), \(m\in\mathbb Z^2\), \(b\) real smooth, \(\chi_m(x)=e^{2\pi i m\cdot x}\), take the definite **uncorrected** unitary \(U_{N,\alpha}[w]=W_m e^{i\operatorname{Op}_{N,\alpha}(b)}U_{N,\alpha}\).

**Theorem.** Given two such fixed phases \(w,w'\), put \(v=w'/w\), \(\mu=\deg v\). Suppose there exist an integer \(p\ge1\) and a phase \(\eta\) such that at every period \(d\) and every \(F^d x=x\),
\[
                  \prod_{t<d} v(F^t x)^p=\eta^d.                         \tag{1}
\]
Here and below orbit products run from \(t=0\). Put \(k=(I-S^T)^{-1}\mu\in\frac12\mathbb Z^2\). There are a constant \(e^{ic}\), with \(e^{ipc}=\eta\), and a fixed smooth real periodic \(f\) such that, on the lifted plane,
\[
 q(x)=e^{2\pi i k\cdot x+if(x)},\qquad
 v(x)=e^{ic}\,q(x)/q(\widetilde F x).                                     \tag{2}
\]
If \(k\) is integral this is the ordinary untwisted class. Otherwise \(p\) must be even, all squared periodic data are scalar, and the first powers have a genuine binary winding sign; odd powers cannot satisfy (1) with *any* scalar. In particular **cyclic obstructions of order exceeding two do not exist** in this finite-resonance problem. This does not claim that every smooth phase is resonant.

Write \(\alpha'=\alpha+(-k_2,k_1)\bmod1\), let \(m=\deg w\), and \(\sigma((a,b),(c,d))=cb-ad\). For every one of the four physical fibres, all eigenangles of \(U_{N,\alpha}[w]\) and \(e^{-ic}U_{N,\alpha'}[w']\) admit a cyclic-order-compatible lifted matching of unfolded angles \(u_i,u'_i\), with multiplicity and one unfolded turn of length \(N\), such that
\[
 \begin{split}
 j_m(k)&=\tfrac12\{\sigma(k,S^Tk)+\sigma(m,(I+S^T)k)\}\in\tfrac14\mathbb Z,\\
 \max_i|u'_i-u_i|&=O(1),\qquad
 \left(\frac1N\sum_{i=1}^{N}|u'_i-u_i-j_m(k)|^2\right)^{1/2}
                      =O((\log N)^{-1/2}).                                \end{split}\tag{3}
\]
The term \(j_m(k)\) is a calculated physical quarter-spacing, not an arbitrary scalar fitted to the spectrum. For integral \(k\) it agrees with the integer of TRACE2256. The four fibres are not averaged. After the indicated deterministic rotations the two common-origin microscopic processes can be coupled to have the same subsequential weak laws. If the full all-fixed-order factorial criterion holds at one member of a pair on a given subsequence, it holds at the other; no unbounded moment follows from weak convergence alone.

**A genuine failure at the identical zero pin.** Set \(k=(0,\tfrac12)\) and take the fixed smooth phase
\[
       v_*(x)=\exp\!\left(2\pi i k\cdot(x-\widetilde F x)\right).
                                                                            \tag{4}
\]
All products of its square on every actual periodic orbit are exactly one, while its winding is \((-1,-1)\). The zero-fibre \(U_{N,0}[v_*]\) matches the **actual bare** half fibre \(\xi=(0,1)\) with unfolded correction \(+1/4\) and the RMS error in (3). Nevertheless, writing \(W_{1,N}^{\rm proj}\) for the rotation-optimized circular Wasserstein distance in *unfolded* units between normalized eigenangle measures,
\[
 \liminf_{\substack{N\to\infty\\N\ {\rm odd}}}
     W_{1,N}^{\rm proj}\big(U_{N,0}[v_*],\,U_{N,0}[1]\big)
                 \ \ge\ 28\tau\ >0 .                                      \tag{5}
\]
Thus equality of all **squared** classical orbit phases is insufficient for microscopic projective matching on a single fixed physical fibre, even for these two concrete unmarked zero-fibre quantizations of the same smooth native dynamics. On the correct half fibre it suffices with the explicit scalar. This separates a microscopic transport class, *not* necessarily local limiting point laws.

## 1. Classical finite order and the actual primitive sign

By multiplicative circle Livšic applied to \(v^p/\eta\) and (1), there is a continuous transfer \(q_p\) with \(v^p/\eta=q_p/(q_p\circ F)\). It is smooth here: remove its integral winding character, take the continuous real lift of the nullhomotopic transfer, and use scalar smooth Livšic regularity as in TRACE2256. The hyperbolic, transitive, smooth hypotheses hold for the same fixed small Hamiltonian perturbation. For the circle step the target metric is translation-invariant (de la Llave and Windsor, Theorem 3.1 and Remark 3.2, [original paper](https://arxiv.org/abs/0711.3229)); for the scalar regularity see de la Llave, Marco and Moriyón, [Annals 123 (1986), 537–611](https://annals.math.princeton.edu/1986/123-3/p03). Write \(q_p=\chi_K e^{ih}\), \(h\) real smooth. The degree equation gives \(K=p k\), since \(I-S^T\) is nonsingular and is twice an integral unimodular matrix. Let \(f=h/p\). Then \(q^p=q_p\) on the lifted plane. The ratio \(q/(q\circ\widetilde F)\) is periodic because \(k-S^Tk=\mu\) is integral. Dividing \(v\) by this ratio gives a continuous \(p\)th root of \(\eta\) on a connected torus; it is constant. This proves (2). For half-integral \(k\), \(q^2\) is already a single-valued smooth transfer. If \(k\notin\mathbb Z^2\), the integrality of \(pk\) forces \(p\) even for *every* possible scalar in (1).

In fact the signs are physically visible on the actual classical orbits, not just abstract winding classes. For \(F^d x=x\), define \(n_x=\widetilde F^{\,d}\widetilde x-\widetilde x\). The normalized product in (2) is \(s_d(x)=\exp(-2\pi i k\cdot n_x)\in\{\pm1\}\), independent of the lift. In the nonintegral case the lattice \(\Gamma=\{h\in\mathbb Z^2:k\cdot h\in\mathbb Z\}\) has index two and is preserved bijectively by \(S\). The lift of \(F\) to \(\mathbb R^2/\Gamma\) fixes both preimages of each positive-sign rooted point of \(F^d\), and neither over a negative-sign point. On base and cover the maps are topologically conjugate, on their respective tori, to their hyperbolic linear parts. For instance the near-identity structural conjugacy along the native isotopy on the base lifts with identity action on the lattice; its lift conjugates the isotopy lift of the nonlinear map to the linear lift, since the lattice translation in the lifted equation is continuous along the isotopy and is zero at time zero. Equivalently use structural stability separately on the finite cover. Thus both total fixed-point counts equal \(H_d=|\det(S^d-I)|\), and
\[
       \sum_{F^d x=x}s_d(x)=0,\qquad
       \#\{F^d x=x:s_d(x)=\pm1\}=\tfrac12H_d .                           \tag{6}
\]
In particular a constant times an ordinary periodic transfer cannot realize this nonintegral case.

There is also a signed exact-period correction, in rooted counts, with no stability or action weights included. If \(X_d\) is the sum of \(s_d\) over points of least period \(d\), and \(\mu_{\rm M}\) is the Möbius function, then
\[
 X_d=0\quad(d\ {\rm odd}),\qquad
 X_d=-\sum_{\substack{e\mid d\\e\ {\rm odd}}}\mu_{\rm M}(e)\,H_{d/(2e)}
       \quad(d\ {\rm even}).                                             \tag{7}
\]
Indeed an odd repeat preserves a primitive sign, whereas every even repeat has sign \(+1\). The even-repeat rooted mass in clock \(d\) is \(H_{d/2}\) if \(d\) is even and zero otherwise. Möbius inversion on the odd divisors proves the formula. Thus for \(\lambda=3+2\sqrt2\), \(X_d=-\lambda^{d/2}(1+O(d\lambda^{-d/3}))\) at even clocks, from \(H_d=\lambda^d+\lambda^{-d}-2\) and \(e\ge3\) in the nontrivial remainder. Formula (7) concerns unweighted signed primitive *counts* and is not an estimate of weighted quantum interference.

## 2. Intertwining the actual four boundary fibres

No half-index Weyl operator is postulated on the zero fibre. On the plane use, for real \(s=(a,b)\),
\[
 (W_s\psi)(y)=e^{\pi i ab/N}e^{2\pi i a y}\psi(y+b/N),\qquad
 W_sW_t=e^{\pi i\sigma(s,t)/N}W_{s+t}.                                   \tag{8}
\]
The fibre consists of combs with \(W_{(N,0)},W_{(0,N)}\) eigenvalues \(e^{2\pi i\alpha_1},e^{2\pi i\alpha_2}\); thus it has \(N\) coefficients on the grid \((j+\alpha_1)/N\) and the full-period shift contributes \(e^{2\pi i\alpha_2}\). These are exactly the grid shift and the integer position sign of TRACE610. For integral \(s\) at \(\alpha=0\), \(W_{(a,b)}=(-1)^{ab}T_N(b,a)\), so the native ordinary-symbol correction in \(g\) is retained. Equation (8) shows **exactly** that \(W_k\) maps \(\mathcal H_\alpha\) unitarily onto \(\mathcal H_{\alpha'}\). The common plane metaplectic has \(M W_s M^*=W_{S^Ts}\) for real \(s\); it preserves the four fibres because \(S^T\equiv I\bmod2\) and each column product is even, giving no extra central odd-comb sign on the two generators (as in TRACE610). No interpolation between unrelated finite metaplectic phases is used.

For precision about semiclassical calculus off one fibre, a smooth symbol with multiplier \(e^{2\pi i r\cdot n}\) under a deck translation \(n\) has Fourier support \(r+\mathbb Z^2\); use the sum of its Fourier coefficients times the plane kernels (8), restricted from the appropriate source to the target. For a fixed half-integral class, the norm is bounded by the coefficient \(\ell^1\) norm. Products follow by (8): expanding its scalar exponential to first order costs \(O(N^{-2})\) times two finite weighted Fourier sums even for half indices. In a commutator with the periodic Hamiltonian, the central factor is the difference of the two opposite exponential phases; after multiplication by \(N\) its first-order Hamiltonian symbol has error \(O(N^{-2})\) from the cubic sine bound. Duhamel along the fixed smooth Hamiltonian time gives the ordinary Egorov pullback with \(O(N^{-2})\) remainder, now between the two fibres: the potentially nonperiodic Fourier class of \(a\circ\widetilde\Phi^s\) stays the same since the lifted flow commutes with all deck translations, and the required weighted seminorms stay bounded on a compact time interval. The plane linear pullback takes Fourier indices to \(S^Tr\). Composition of symbols of matching source and target is therefore legitimate. For periodic \(a\), \(\exp(i\operatorname{Op}(a))=\operatorname{Op}(e^{ia})+O(N^{-2})\) for real \(a\) by the same product expansion and Duhamel (the first bracket of \(a\) with \(e^{ita}\) vanishes). All remainders here are in operator norm, smooth first-order coefficients fixed independently of \(N\). Normalized traces on each physical fibre integrate fixed smooth periodic symbols up to \(O_B(N^{-B})\) for all \(B\): only labels divisible by \(N\) survive the trace and their phases have modulus one. These arguments require no assumption on a finite-grid half Weyl basis.

Fix the identification \(J=W_k e^{i\operatorname{Op}_{N,\alpha}(f)}:\mathcal H_\alpha\to\mathcal H_{\alpha'}\). Set \(V_0=J U_{N,\alpha}[w]J^*\), \(V_1=e^{-ic} U_{N,\alpha'}[w']\). By (2) the periodic order-zero symbols of the factors before the common background unitary coincide: \(q\,w/(q\circ\widetilde F)=e^{-ic}w'\). The expansions above give
\[
 R_N=V_1V_0^*=I+iN^{-1}\operatorname{Op}_{N,\alpha'}(r)+O(N^{-2}),
 \qquad L_N=-i\log R_N=N^{-1}\operatorname{Op}_{N,\alpha'}(r)+O(N^{-2}).  \tag{9}
\]
The symbol \(r\) is fixed, real and smooth: unitarity kills its nonreal first-order part by the normalized Hilbert--Schmidt/trace product limit on the target fibre. The principal logarithm exists for all sufficiently large \(N\).

The mean of \(r\) is not presumed integral on different fibres. To compute it, take the path \(F_s=S\widetilde\Phi^{s\tau/(2\pi)}\) in lifted notation, \(0\le s\le1\), source \(w_s=\chi_m e^{isb}\), \(q_s=\chi_k e^{isf}\), and target \(w'_s=w_s q_s/(q_s\circ F_s)\) already stripped of the original scalar. Its periodic real lift after removal of \(\chi_{m+k-S^Tk}\) is
\[
     b'_s=sb+sf-sf\circ F_s-2\pi k\cdot(F_s-Sx).
\]
Its integral equals \(\int sb\): area invariance cancels the \(f\) difference and the mean displacement of a Hamiltonian isotopy is zero by integration of its periodic Hamiltonian vector field against invariant area. Use the same plane metaplectic and fixed ordinary kick symbol \(g\) throughout. The determinants of the bare metaplectics on the two fibres and of the two fixed integral Weyl factors need not agree, but are constant along this path; the determinant of \(J_s\) cancels from the conjugation. Thus the quotient \(\det R_N(s)/\det R_N(0)\) is exactly the exponential of \(i\) times
\[
 \operatorname{Tr}_{\alpha'}\operatorname{Op}(b'_s)
 -\operatorname{Tr}_{\alpha}\operatorname{Op}(sb)
 +Ns\tau\{\operatorname{Tr}_{\alpha'}\operatorname{Op}(g)
                       -\operatorname{Tr}_{\alpha}\operatorname{Op}(g)\}.
\]
It tends to one by the trace rule, including the factor \(N\) multiplying the kick difference. Equation (9) holds continuously along the whole path, with \(\operatorname{Tr}L_N(s)\to\int r_s\). Therefore \(\int(r_s-r_0)\in2\pi\mathbb Z\) at every \(s\), and continuity gives \(\int r_s=\int r_0\). At \(s=0\) put \(v_0=S^Tk\). The two operators are \(W_{m+k-v_0}M\) and \(W_k W_m W_{-v_0}M\), on the same target fibre, in the order \(V_1,V_0\). The exact plane cocycle (8) now gives \(R_N(0)=e^{2\pi i j_m(k)/N}I\), with \(j_m(k)\) as in (3). The computed mean is \(2\pi j_m(k)\). Since \(\frac12\sigma(k,S^Tk)=k_2^2-2k_1^2\) and \((I+S^T)k\) is integral, it belongs to \(2\pi\,\frac14\mathbb Z\) after multiplication by \(2\pi\). This is why simply importing the *integer* determinant index of a single fibre would be incorrect.

## 3. From first-order comparison to the full unmarked spectra

We give the quantitative argument to specify that the full matching, rather than a fixed-clock trace, is being compared. The background \(V_0\) has the original classical pullback at principal order: each smooth-symbol gauge in the conjugation changes the action on a periodic observable only by \(O(N^{-1})\) with fixed finite smooth seminorms, by (8) and the product expansion. For \(r_c=r-\int r\), take the average of \(V_0^{-t}\operatorname{Op}(r_c)V_0^t\) for \(0\le t<T=\lfloor\epsilon\log N\rfloor\). Its normalized Hilbert--Schmidt norm is \(O(T^{-1/2})\). Indeed logarithmic Egorov costs \(O(e^{CT}/N)\) by telescoping the finitely many derivative norms; the normalized trace-product and Fourier alias errors obey the same kind of bound. Choose \(\epsilon>0\) small. The classical \(L^2\) time-average bound \(O(T^{-1/2})\) is from summability of smooth correlations of the fixed area Anosov map, the same native input used in TRACE416 and TRACE2256.

On the exact path \(e^{is L_N}V_0\) each normalized eigenvector is a quasimode of \(V_0\) with error \(O(1/N)\). Hence its expectation of \(\operatorname{Op}(r_c)\) differs from its expectation of the time average by \(O(T/N)\), uniformly in \(s\). The average squared diagonal in any orthonormal basis is at most the normalized Hilbert--Schmidt norm squared. Locally order the lifted eigenangle branches continuously through multiplicities, or use Hermitian logarithms on local cuts. Their almost-everywhere angular velocities are eigenvalues of the compression of \(L_N\) on the instantaneous eigenspaces; an orthonormal basis can be chosen accordingly at each such parameter. The exact velocities are \(O(1/N)\) in radians. After unfolding, their RMS difference from \(\int r/(2\pi)\) is \(O((\log N)^{-1/2})\). Integration proves (3). Equivalently this is the spectral-flow argument of TRACE2256, now on the common target fibre where the comparison (9) has actually been proved. A compactly supported smooth common-origin test changes by at most its derivative \(L^1\) norm times the mean absolute matched displacement after centering. This gives weak-process comparison by tightness from unit intensity. For full factorial tests, bounded maximum displacement and the all-order unit-bin moment implication and transport argument of TRACE2256 apply without change; conditional all-order moment bounds on one member are essential.

For (4), the source is \(\alpha=(1/2,0)\), \(w=1\); the target is \(\alpha'=0\), \(w'=v_*\), \(c=0\), \(f=0\). Formula (8) fixes this choice; \(S^T(0,1/2)=(1,3/2)\) gives \(\mu=(-1,-1)\), \(j_0(k)=1/4\). TRACE1784 (2) proves \(W_{1,N}^{\rm proj}(U_{N,0}[1],U_{N,(1/2,0)}[1])>28\tau\) for all sufficiently large odd \(N\), from the signed physical one-step energy separation; here the half fibre is \(\xi=(0,1)\). The RMS matching (3) after its calculated rotation bounds the projective cost of the other side by \(o(1)\). The triangle inequality in the rotation quotient now proves (5).

**Scope and priority.** TRACE610 constructs the four physical combs and TRACE1784 separates two unmodified boundary classes. TRACE2256 treats *ordinary* periodic characters at the same pin with an integer winding correction. The new conclusions combine finite-power exhaustion, the distinct-fibre half-index intertwiner and its quarter-spacing correction, and the resulting insufficiency of all squared orbit phases for same-pin unfolded matching. Formula (7) is for unweighted rooted signs, not the physical Euler amplitudes. No conclusion that different smooth phases have different Sine laws, that the bare half/zero spectra themselves satisfy (3), or that the native BGS/plateau holds is being made.
