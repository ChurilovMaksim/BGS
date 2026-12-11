# A uniform inverse-dimension kick window and an effective fourth-moment mixing clock

**BGS-TRACE-527 (scoped).**

Let \(a_2(m;t)\) be the actual compatible-grid fourth moment of the [native transfer](physical_native_bloch_higher_moment_floor.md), and put \(\beta=Nt\). In every odd dimension \(N\ge3\), for every real \(0<|\beta|\le10^{-32}\) and every integer \(m\ge1\),
\[
 \boxed{\displaystyle |a_2(m;t)-2|\le7100\,N^2
             \exp\!\left(-\frac{\beta^2(m-1)}{10^6 N^3}\right).}                         \tag{1}
\]
The constants are sufficient, not claimed sharp. For \(t_N=b/N\) with fixed \(0<|b|\le10^{-32}\), this proves actual fourth-moment convergence on all clocks \(m\ge N^{3+\varepsilon}\), jointly as \(N\to\infty\). For the literal fixed \(t=10^{-80}\), it proves convergence in every fixed odd \(N\le10^{48}\) with a quantitative sufficient clock \(m\ge1+10^6 N\,10^{160}\log(7100N^2/\varepsilon)\) for error \(\varepsilon\). These are *extremely late* clocks. This is not a literal-coupling asymptotic in \(N\), a proof at Heisenberg times, a pointwise twist result, or full Haar equidistribution from a single moment.

The improvement over the [qualitative/smaller literal range proof](physical_native_bloch_peripheral_fgr.md) is not a tighter numerical constant: the sufficient dimensionless kick condition is now independent of \(N\) and the true clock estimate is simultaneous. The mechanism is a **relative** Schur error. It needs a uniform coercive comparison controlling every possible initial score by its singleton Fourier-orbit part; a mere finite-dimensional positive gap does not give (1).

## Uniform comparison of native relative-label graphs

Use the parent proof's normalized generator \(K\), constant vector \(g=\sum f_v W_v\otimes W_{-v}\), and unitary bare internal constant action \(D\). Let \(\mathcal S\) be the support of the 32 native modes, \(\mathcal I_1\subset\mathcal S\) those alone on their full \(T^\mathbb Z\)-orbit within the support. The only omissions are the four \((\pm1,\pm1)\). Indeed \(T^2=\left(\begin{smallmatrix}17&12\\24&17\end{smallmatrix}\right)\) sends every nonzero \((k,c)\) in the integer strip \(|c|\le1\) into a same-sign cone with second coordinate of absolute value at least 7, invariant for all future steps. A one-step overlap needs \(|4k+3c|\le1\), whose only nonzero support possibilities are \((1,-1)\mapsto(1,1)\) and their negatives. For \(s(j)=|\sin(\pi j/N)|\), put
\[
 B_n(f)=\sum_v s(\sigma(n,v))^2|f_{v+n}-f_v|^2,\quad
 I(g)=4\sum_{n\in\mathcal I_1}|\widehat g_n|^2 B_n(f),\quad
 b_g^2=\|K g\|_2^2=4\sum_{n\in\mathcal S}|\widehat g_n|^2 B_n(f).
\]
We claim, independently of \(N\),
\[
                                  b_g^2\le D_* I(g),\qquad D_*=2\cdot10^{21}.          \tag{2}
\]
Fix one omitted step \(n=(a,b)\), \(|a|=|b|=1\), and allow the singleton steps \(\mathcal S_0=\{\pm e_1,\pm e_2,(\pm6,\pm1),(\pm7,\pm1)\}\), all with actual Fourier modulus at least \(1/800\). We route each omitted edge \(v=(k,c)\mapsto v+n\) through singletons, with length \(\le800\), displacement from its start \(\le800\) throughout in canonical sup distance, and
\[
   s(\sigma(n,v))\le2500\,s(\sigma(n',v'))
\]
for each used directed edge \((v',n')\). Zero-weight omitted edges need no route. Set \(H=\max(s(k),s(c))\), use the sine triangle inequality and \(|s(j+d)-s(j)|\le\pi |d|/N\).

* For \(H\ge100\pi/N\), if \(s(c)=H\), choose \((j,b)\), \(j=6\) or 7, as first jump. At least one of \(s(6c-bk),s(7c-bk)\) is \(\ge H/2\) since their arguments differ by \(c\). Follow it by horizontal unit steps correcting \(j\) to \(a\); at the new height the weight is \(s(c+b)\ge.99H\).
* If \(s(k)=H>s(c)\ge H/20\), take a horizontal then vertical unit step. The two weights are at least \(H/20\) and \(.99H\).
* If \(s(k)=H\) and \(s(c)<H/20\), take \((7a,1),(-6a,-1),(0,b)\). The first weight is at least \(H-7s(c)\), the second at least \(H-6s(c)-\pi/N\) since its determinant is \(k-6a c+a\), and the last is at least \(.99H\). In all these cases the omitted weight is \(\le2H\).
* If \(H<100\pi/N\) and \(N>400\), centered \(|k|,|c|<50\pi<158\). For a nonzero-cost edge neither endpoint is zero. Join each endpoint to \((1,1)\): travel horizontally at nonzero height and then vertically on column 1, or leave row zero by a vertical step before the horizontal trip. A combined route has length \(<640\) and every edge weight is at least \(2/N\), whereas the omitted weight is \(\le2H<200\pi/N\). For \(N\le400\) the same nonzero-coordinate construction using shortest cyclic paths has combined length \(\le2N\); all used weights \(\ge2/N\) also suffice. All routes have the stated displacement and length safeguards.

Cauchy's inequality along each route costs its length. For any one directed singleton edge there are at most \(1601^2\) possible starting residues, and at most 800 occurrences in a route even if one is revisited. Hence
\(B_n\le 800^2 1601^2 2500^2 \sum_{e\in\mathcal S_0} B_e<10^{20}\sum_{e\in\mathcal S_0}B_e\).
All four omitted Fourier weights have modulus \(1/400\), versus \(\ge1/800\) on \(\mathcal S_0\). This proves (2). In the opposite direction the [punctured-torus weighted gap](physical_native_bloch_peripheral_fgr.md) gives, on the orthogonal complement of the identity and swap,
\[
                             I(g)\ge\frac{\|g\|_2^2}{40000N^3}.                       \tag{3}
\]
The use of the other actual singleton mixed modes is important: axis edges alone are poorly conditioned for some omitted directions near a vanishing axis.

## Relative Schur estimate, with the two endpoint scores preserved

Use the same projections \(P,Q\), weight \(w\), multiplication \(K\) with \(\|K\|_w,\|K\|_{w^{-1}}\le15\), and \(Y=e^{i\beta K}-I\). For any constant \(g\), \(Kg\) has only the 32 native Fourier modes; thus \(\|Kg\|_w,\|Kg\|_{w^{-1}}\le4b_g\). The reciprocal weight realizes the dual through the ordinary Fourier pairing. Consequently
\[
  \|Y g\|_w\le 8|\beta| b_g,\qquad
  \|(Y-i\beta K) g\|_w\le 60\beta^2 b_g .                                           \tag{4}
\]
The analogous bounds hold for the left functionals \(h\mapsto\langle g,Y h\rangle_2\) and their residual after the linear term: take the usual adjoint on the finite Fourier pairing, then apply (4) for \(-\beta\) and the reciprocal weight. The linear left and right terms cost at most \(4|\beta| b_g\). This argument bounds a scalar matrix element by **two** initial score factors rather than using an operator bound times \(\|g\|^2\).

Let \(\eta=\beta^2/(10^6N^3)\). It suffices to exclude an eigenvalue \(1-\eta\le |z|\le1\) on the nonpermanent complement; larger moduli were already excluded by the bounded flat trace. With \(R_0(z)=(z-Q L_0Q)^{-1}\), \(R_\beta(z)=(z-Q L_\beta Q)^{-1}\), the bounds \(\|R_0\|\le30,\ \|R_\beta\|\le50\) follow since \(\|Q L_0Q\|\le20/21\), \(\eta<.01\) and \(\|Y L_0\|\le30|\beta|\). In particular \(\|R_\beta-R_0\|\le45000|\beta|\). For the actual eigenvector take \(f=P f_{\rm full}\ne0\) and \(g=D f\). Its exact Schur difference \(\Delta=zf-g\) consists of \(P Yg+P Y L_0Q R_\beta Q Yg\). In the scalar expectation,
\[
  \big|\langle g,\Delta\rangle_2-\beta^2\langle g,S(z)g\rangle_2\big|
      \le 10^6|\beta|^3 b_g^2,\qquad \|\Delta\|_2\le 20000\beta^2 b_g.                \tag{5}
\]
For the first term's cubic expectation, the ordinary selfadjoint spectral calculus bounds it by \(\|K\|_2 |\beta|^3 b_g^2/6\). For the cross term, (4) on the left, right and the resolvent replacement give coefficients at most \(60\cdot50\cdot8,\ 4\cdot50\cdot60,\ 4^2\cdot45000\), summing to less than the first constant in (5) with the cubic term. For the norm, \(PKg=0\); the first term costs \(\le8\beta^2 b_g\) and the cross term costs \(30\cdot50\cdot8\beta^2 b_g\). All estimates use ordinary unitarity only where it holds.

Put \(\zeta=z/|z|\). The directional estimate (6) of the parent proof gives \(-\operatorname{Re}\langle g,S(\zeta)g\rangle\ge I(g)/2\). The bare resolvent identity in the two-linear-factor term, with (4) for the derivatives at zero, gives
\[
 |\langle g,(S(z)-S(\zeta))g\rangle|\le 4^2\cdot30^2\eta b_g^2<15000\eta b_g^2 .
\]
As \(\|g\|_2=\|f\|_2\), (5) and (2) give
\[
 (|z|^2-1)\|g\|_2^2\le-\beta^2 I(g)+\beta^2(30000\eta+2\cdot10^6|\beta|+4\cdot10^8\beta^2)b_g^2
                      \le-\tfrac12\beta^2 I(g).
\]
Indeed the parenthesized coefficient times \(2\cdot10^{21}\) is \(<1/2\) at the stated cutoff. By (3), \(1-|z|^2\ge\beta^2/(80000N^3)\), contradicting \(1-|z|^2\le2\eta\). Therefore the spectral radius on the complement is at most \(1-\eta\), **uniformly** with these explicit parameters.

## Uniformly control the trace without conditioning eigenvectors

The bare trace norm on the equivariant Fourier space is at most \(N^2\sum_{v\in\mathbb Z^2}e^{-\|v\|_\infty/20}\), since each base Fourier index has internal multiplicity exactly \(N^2\). The sum is \(1+8\sum_{k\ge1} k e^{-k/20}<3529\). Multiplication by \(e^{i\beta K}\) costs at most two, and compression to the reducing complement does not increase this trace norm. Thus \(\|L'_\beta\|_1<7100N^2\).

For clarity, a possibly nonnormal trace-class \(A\) of spectral radius \(\le R\) obeys \(|\operatorname{Tr}A^m|\le R^{m-1}\|A\|_1\) for \(m\ge1\) (using \(R^0=1\)). One can avoid any uniform diagonalization assertion: approximate \(A\) by finite orthogonal compressions in trace norm. For every \(\delta>0\) their spectra are eventually in \(|z|\le R+\delta\) by convergence in operator norm and the resolvent on the complementary compact annulus. Finite Schur triangularization bounds the sum of absolute eigenvalues by their trace norm, and hence bounds the power trace by \((R+\delta)^{m-1}\|A\|_1\). First pass to the limit at fixed \(m\), then decrease \(\delta\). Apply this to \(L'_\beta\), note that the trace of the two constant permutation directions is exactly two, and use the exact native flat trace to obtain (1).

[Exact relative routing and perturbation controls](../../computations/verification/replay_native_fgr_relative_window.py); see also the [separate phase-free Schur guard](../../computations/verification/replay_native_fgr_phase_free.py). The finite experiments do not establish the asymptotic limit on their own.
