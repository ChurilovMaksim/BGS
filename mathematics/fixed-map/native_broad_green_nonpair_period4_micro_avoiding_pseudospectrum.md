# Explicit nonpair period-four trapped orbit and polynomial-rank broad Green quasimodes outside the microscopic channel

**Registry:** BGS-TRACE-1286.

**Theorem.** For the literal native map at \(\tau=10^{-80}\), throughout every sufficiently large actual odd tower dimension \(N=41^n\), the broad hard total Green aperture of radius \(C_G\tau\) in physical difference coordinates (\(C_G\ge240\) as in the project) contains genuinely **nonpair** trapped quantum packets that avoid every fixed sublinear microscopic total and individual-pair radius. More precisely fix any \(0<a<1\) and \(0<\alpha<1\). Let \(P_G\) denote this broad total-residue projection, \(P_R\) the ordinary centered total cutoff with \(R\le N^a\) containing zero, and \(P_{\rm out}=P_G-P_R\) (an exact orthogonal projection for all sufficiently large N). Let A,B be the two genuine hard pairing apertures at any individual radius \(r\le N^\alpha\). For every unit phase \(z\) there are actual subspaces \(E_{N,z}\subset{\rm ran}(P_{\rm out})\), of dimension at least \(cN^{1/16}\), on which uniformly for all unit vectors \(\psi\),
\[
                  \|(Q_N-z)\psi\|\le C/\log N,\qquad
                  \|A\psi\|+\|B\psi\|=O(N^{-c_1}).
\]
Consequently the same pseudospectral bound holds for the genuine broad compression \(P_G Q_N P_G\) and for the entirely micro-removed \(P_{\rm out} Q_N P_{\rm out}\). The vectors stay of norm at least \(1/2\) under either such compression for \(m\le c_2\log N\). They are orthogonal to both exact permutation invariants and remain away from both actual individual pairing monitors in the stated norm sense. This is a direct global obstruction to reducing broad Green near-unit singular behavior to the microscopic sector by a uniform fixed number of geometric observations. It is **not** a lower bound on eigenvalues or spectral radius of either nonnormal compression, nor a Heisenberg survival or BGS trace theorem.

Unlike the prior tangent near-invariants, which live at small relative-product scales and can be in the microscopic total channel, this construction is around an explicit genuinely separated period-four classical configuration whose physical total is bounded away from zero at every date, although inside the broad Green width. No Baire or unquantified genericity is needed.

## 1. Actual period-four physical total, explicitly nonzero at all four dates

Use the verified literal state orientation \(F=\Phi_\tau L\), \(L=\begin{pmatrix}3&-4\\-2&3\end{pmatrix}\), \(\lambda=3+2\sqrt2\). The inverse and fixed bare-conjugated orientations only reverse or linearly relabel the construction below; their broad aperture margins remain valid. Let \(\chi\) be the actual topological conjugacy \(\chi L=F\chi\) near identity, with periodic displacement \(\chi(y)=y+\delta_y\) in its ordinary lift. The established uniform conjugacy bound \(\|\delta_y\|_*\le26\tau\) in the fixed adapted norm implies ordinary displacement at most \(1000\tau\) (a deliberately broad fixed conversion). Write \(B=(\Phi_\tau-\mathrm{id})/\tau\), \(B_0=-J\nabla g/(2\pi)\), \(J(q,p)=(p,-q)\). Use the actual finite Fourier bounds \(\|B-B_0\|_\infty\le10^6\tau\), \(\|D B_0\|_\infty<10^4\) already established, e.g. native_all_fixed_powers_every_chord_regularity §1. The exact lifted conjugacy relation yields
\[
                  \delta_{Ly}=L\delta_y+\tau B_0(Ly)+O(10^9\tau^2)
\]
uniformly at real torus points: the omitted term is bounded by \(\tau\|B-B_0\|+\tau\|DB_0\|\|L\|\|\delta_y\|\); lift integer ambiguities vanish because both actual displacements and errors are tiny and the conjugacy is the near-identity lift. The displayed constant dominates any fixed Euclidean conversion used here.

Choose \(d=(1/3,0)\), \(b=(0,1/3)\) and the bare four-tuple \((d,0,b,d+b)\), a true parallelogram with signed total zero. The reduction of L modulo 3 is \(\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\), so all four points are periodic with period dividing four, and the first point has exact period four. Their actual images under \(\chi\) form a true period-four fourfold orbit. The first and second distinct pairing distances at every date are bounded below by a fixed number (e.g. \(1/4\) in the ordinary torus norm) because the bare differences \(L^j d,L^j b\) are the nonzero signed axial thirds and all conjugacy displacements are tiny.

We record an exact finite calculation of the physical signed total on this tuple. With \(z_j=L^j d,\ t_j=L^j b\), let
\[
   \Delta B_j=B_0(z_j)+B_0(t_j)-B_0(z_j+t_j)-B_0(0).
\]
The literal Fourier symbol is
\[
 g(q,p)=\cos(14\pi q)+\frac{r(q)}{10}
 +\frac{r(q)\sin(2\pi q)}{100}
 +\frac{r(q+1/2)\cos(2\pi p-\alpha_0)}{100}-\frac1{10},\quad
 r(q)=(1-\cos14\pi q)(1+\cos2\pi q),
\]
with \(\cos\alpha_0=-3/5,\ \sin\alpha_0=4/5\) (actual repository definition). Direct differentiation at thirds, using \(\sin(2\pi/3)=\sqrt3/2,\cos(2\pi/3)=-1/2\), gives
\[
\begin{array}{c|cc}
j&(\Delta B_j)_1&(\Delta B_j)_2\\\hline
0&-9/1000+9\sqrt3/4000&3/50+9\sqrt3/200\\
1&-9/1000+9\sqrt3/4000&-3/50-9\sqrt3/200\\
2&-9/1000-9\sqrt3/4000&3/50-9\sqrt3/200\\
3&-9/1000-9\sqrt3/4000&-3/50+9\sqrt3/200 .
\end{array}
\]
For completeness this table was also independently evaluated by exact symbolic rational/surd arithmetic from the displayed g, not a numerical extrapolation at the tiny pin. The leading signed displacement \(s_j\) solves the exact period-four linear recurrence \(s_{j+1}=L s_j+\Delta B_{j+1}\), indices modulo four. Since
\[
 L^4=\begin{pmatrix}577&-816\\-408&577\end{pmatrix},
 \quad (I-L^4)^{-1}=\begin{pmatrix}1/2&17/24\\17/48&1/2\end{pmatrix},
\]
it gives
\[
\begin{array}{c|cc}
j&(s_j)_1&(s_j)_2\\\hline
0&51/2000+123\sqrt3/4000&51/2000+123\sqrt3/4000\\
1&-69/2000-57\sqrt3/2000&-69/2000-57\sqrt3/4000\\
2&51/2000-123\sqrt3/4000&51/2000-123\sqrt3/4000\\
3&-69/2000+57\sqrt3/2000&-69/2000+57\sqrt3/4000 .
\end{array}
\]
Each recurrence/table entry is an exact rational/surd identity. All four vectors have Euclidean max norm between .009 and .1 (elementary bounds \(1.732<\sqrt3<1.733\) suffice), and stay bounded away from zero also after any one fixed invertible bare relabel. Iterating the true displacement recurrence four times and solving with the displayed inverse shows for the actual physical signed total at date j,
\[
          \Sigma_j=\chi(z_j)-\chi(0)+\chi(t_j)-\chi(z_j+t_j)
                            =\tau s_j+O(10^{16}\tau^2)
\]
as a short ordinary lift modulo integers; the error bound includes the four displacement errors, four fixed L powers and the displayed inverse, with considerable margin. Thus \(\operatorname{dist}(\Sigma_j,0)\ge c_*\tau>0\) at every date, and it is far inside the actual broad Green radius (indeed ordinary norm below \(0.2\tau\); even fixed adapted/bare norm conversions cost a small factor). This gives an explicit actual period-four nonpair orbit avoiding exact zero physical total forever. It does not require nontrivial local properties of the structural conjugacy beyond the verified near-identity bound.

## 2. Polynomial packing along actual unstable arc, and logarithmic near-periodic trapped segments

Let \(x_*=\chi(d)\) be the first periodic point. Use a small local oriented unstable arc through \(x_*\) with true adapted arclength parameter \(t\), zero at \(x_*\). The fourth iterate \(F^4\) preserves this local arc while points remain in its local chart, is orientation-preserving there and uniformly expands arclength by a factor greater than two: this follows from the actual uniform unstable expansion (indeed >5.7 per forward step in the adapted metric), and choose the oriented chart of the period-four unstable line. The local graph has bounded slopes because all invariant unstable directions remain in the fixed narrow bare cone; arclength and Euclidean distances along this small arc are uniformly comparable. The four local neighborhoods of the four points \(F^j x_*\), \(0\le j<4\), may be chosen disjoint.

Define \(t_0=N^{-1/8}\), \(K_N=\lfloor N^{1/16}\rfloor\), and choose distinct first coordinates \(x_i\) on the arc at \(t_i=t_0+i N^{-1/4}\), \(1\le i\le K_N\). All belong to \([t_0,1.1t_0]\) for large N. For each let \(y_i=\chi^{-1}(x_i)\), choose the exact bare parallelogram \((y_i,0,b,y_i+b)\), and the physical actual trapped tuple \(Z_i\) given by applying \(\chi\) to each of its four points. For every integer j the bare tuple remains a parallelogram, and its physical orbit is exactly the fourfold actual graph orbit of \(Z_i\).

Choose \(m_N=\lfloor c_0\log N\rfloor\) with sufficiently small fixed \(c_0>0\). Every one of these physical tuples remains uniformly close to the preceding actual period-four tuple throughout \(0\le j\le m_N\). Indeed the first displacement is \(O(N^{-1/8})\), the second and third coincide with their periodic references, and the fourth is within a fixed positive power \(O(N^{-b_*})\) of its reference by the verified bi-Hölder structural conjugacy (the near-one quantitative exponents are available; any fixed positive exponents suffice). The actual fixed uniform Lipschitz bound \(\Lambda=\lambda+10^{-25}\) for the base map and its inverse magnifies these errors by at most \(C\Lambda^{m_N}\). Take \(c_0\log\Lambda<\min(1/8,b_*)/4\). Thus the physical total stays throughout a fixed short annular margin \(c_*\tau/2\le|\Sigma|\le C_*\tau\) inside the broad Green, and both physical pairing distances remain bounded below by a fixed positive constant, for all sufficiently large N; here \(\tau\) is fixed, not scaled with N.

Their first-coordinate centers at every pair of indices \((i,j)\ne(i',j')\), \(0\le j,j'\le m_N\), are uniformly separated by at least \(c N^{-1/4}\). To see this, if the date residues modulo four differ, disjoint periodic-point neighborhoods give a fixed lower bound. If the residues coincide, compare fourth-iterate images of the initial unstable arcs: the whole intervals issued from \([t_0,1.1t_0]\) in consecutive return iterations are disjoint and separated by at least \((2-1.1)t_0\) before further iterates, by orientation preservation and uniform expansion in arclength. Later return iterates increase these separations while the arcs remain local. Within the same date, the initial arclength spacing \(N^{-1/4}\) likewise does not decrease, up to fixed bounded conversions for the other residue steps. The actual local chord/arclength comparison converts the lower bounds to physical distances. All iterates in question stay in the small local neighborhoods by the preceding derivative estimate, so no arc folding or global recurrence of those small segments is involved.

## 3. True torus coherent packet localization, Gram control and microscopic/pair exclusion

Identify the actual Q tensor with the fourfold torus quantization in the physical endpoint convention (negative copies reflected in the positive symplectic coordinates), as in the audited full-diagonal torus HDE proof. Use the exact normalized finite periodically Gaussian grid coherent packets \(\gamma_i\) centered at nearest grid points to \(Z_i\) in these reflected physical coordinates. Their center rounding is \(O(N^{-1})\). Put \(\gamma_{i,j}=Q_N^j\gamma_i\) for \(0\le j\le m_N\). Each has norm one by the exact finite unitarity.

We verify uniform localization at these growing dates using ordinary exotic-symbol finite Egorov, not a plane kernel substitute. Choose fixed \(\nu=3/10\), and further reduce \(c_0\) so \(\nu+c_0\log\Lambda<\nu'<1/2\), for example \(<.34\). At each actual continuous orbit point \(Z_{i,j}\) take a fixed smooth periodic bump equal to one in a centered ball of radius \(N^{-\nu}/2\), zero outside radius \(N^{-\nu}\), with values in [0,1]. Denote its exact positive AW quantization by A_{i,j}. The physical product map and all fixed derivatives of its j-th iterate grow at most \(C_k\Lambda^{k j}\) as in native_complete_green_nearunit_count_trapped_tube_egorov, so their pulled-back bumps through \(|j|\le m_N\) are uniformly in the exotic class \(S_{\nu'}^0\). The exact finite torus Weyl-to-AW norm comparison of that theorem costs \(O(N^{-(1-2\nu')})\) (Gaussian heat comparison), and the actual fixed-generator Egorov commutator and unitary signed telescoping cost \(O((\log N)N^{-(2-3\nu')})\). The constants are uniform over every translated bump here, since only the fixed derivative seminorms enter. The underlying primary finite torus symbol norm is the source already checked there (Nonnenmacher Prop5.2, plane-to-torus norm comparison).

The pulled-back bump equals one on a ball about the initial actual point \(Z_i\) of radius at least \(cN^{-\nu}\Lambda^{-j}\), since the actual iterate is \(\Lambda^j\)-Lipschitz. This is much larger than \(N^{-1/2}\) and contains the nearest initial grid point with margin. Its initial coherent AW expectation is \(1-O(N^{-A})\) for every fixed A, by the exact periodized Gaussian Husimi tail (finite overlap is bounded by \(C e^{-cN\,{\rm dist}(Z,Z_i)^2}+C e^{-cN}\), from the same elementary Gaussian Poisson calculation used in the checked AW heat proof; polynomial number of grid centers is harmless against the displayed tail radius). Hence
\[
                \langle\gamma_{i,j},A_{i,j}\gamma_{i,j}\rangle
                                         \ge1-O(N^{-(1-2\nu')}).
\]
For any other \((i',j')\), the true continuous orbit centers are separated by at least \(cN^{-1/4}\), much larger than the probe radius \(N^{-\nu}\). Pulling the probe back by the other \(j'\) steps puts its support at least \(cN^{-1/4}\Lambda^{-j'}\) away from \(Z_{i'}\), again much greater than coherent radius. The same exact calculation gives \(\langle\gamma_{i',j'},A_{i,j}\gamma_{i',j'}\rangle=O(N^{-(1-2\nu')})\) uniformly. Positivity \(0\le A_{i,j}\le1\) then bounds the offdiagonal inner products by \(C N^{-(1-2\nu')/2}\): insert \(A_{i,j}+(I-A_{i,j})\) between the two states, and use Cauchy-Schwarz and \(A^2\le A,(I-A)^2\le I-A\). With \(\nu'<.34\), this error is \(O(N^{-c_3})\) for fixed \(c_3>0.15\). There are \(K_N(m_N+1)=O(N^{1/16}\log N)\) states. The exact finite Gram of their family is therefore \(I+O(N^{-c_4})\) in ordinary operator norm by the uniform row-sum bound, with fixed positive \(c_4\). No alleged orthogonality of propagated coherent vectors was assumed.

Similarly choose a fixed smooth positive total-residue symbol supported in a short annulus bounded away from zero at radius comparable to \(\tau\), contained strictly inside the broad aperture, and equal to one on a small neighborhood of all four actual periodic signed totals. This is possible by §1, including fixed physical/label norm conversions. It equals one on all actual tracked totals for \(0\le j\le m_N\) by §2. Its exact finite Weyl operator is the diagonal total-residue multiplier (the commuting total Weyl characters), satisfying \(0\le M_{\Sigma}\le P_{\rm out}=P_G-P_R\) for any \(R\le N^a,\ a<1\), eventually since its support has distance \(c_*\tau\) from zero. To see its expectation tends to one on each \(\gamma_{i,j}\) uniformly, use the same signed finite Egorov proof on this fixed symbol (its \(\tau\)-dependent derivatives are fixed constants), whose pullback has seminorms much smaller than the already handled probes; its initial coherent expectation tends to one with an inverse-power error by the fixed positive physical margin and the small j derivative growth. Thus
\[
                  \|(I-P_{\rm out})\gamma_{i,j}\|
                                          \le C N^{-c_3}
\]
after reducing \(c_3\) still to be >0.15 (or directly the stronger exponent for fixed-symbol Egorov with \(c_0\log\Lambda\) small). The two actual pairing chord differences are also bounded below by fixed positive margins. A fixed smooth mask of each outside pairing chord therefore yields the same uniform norm estimates \(\|A\gamma_{i,j}\|+\|B\gamma_{i,j}\|\le C N^{-c_3}\) for any individual pair radius \(r\le N^\alpha\); the first mask quantizes as exact diagonal relative chord multiplier and the second by the actual S endpoint covariance. This claims small mass in the two individual hard apertures, not the ill-conditioned projection onto their joint span at polynomially larger radii. A positive soft OR of those apertures has small norm on these states by its elementary decomposition.

## 4. Exact sine-window quasimodes on polynomial-dimensional subspaces outside every microscopic total channel

For each unit \(z\), define on \(\mathbb C^{K_N}\) the raw isometry candidate
\[
        V_{N,z}f=
          \sum_{i=1}^{K_N} f_i
                \sum_{j=0}^{m_N-1} c_j z^{-j}\gamma_{i,j},\qquad
        c_j=\sqrt{\frac2{m_N+1}}\sin\frac{\pi(j+1)}{m_N+1}.
\]
In the ideal external orthogonal direct sum over all i,j this has exact Gram I because \(\sum c_j^2=1\). The true coherent Gram estimate above therefore gives \(V_{N,z}^*V_{N,z}=I+O(N^{-c_4})\), uniformly in z. Extending the sine coefficients by zero at j=-1,m_N, the actual \(Q_N-z\) difference has coefficient sequence equal up to phases to \(c_{j-1}-c_j\) in the same full external family including j=m_N; its squared sequence norm is \(2-2\cos(\pi/(m_N+1))\le C/m_N^2\). The true Gram bound thus gives \(\|(Q_N-z)V_{N,z}\|\le C/m_N\).

The uniform hard exclusion errors on each coherent vector imply operator bounds for the whole coherent synthesis after \(I-P_{\rm out}\), or A/B, of size at most \(C\sqrt{K_N(m_N+1)}\,N^{-c_3}=O(N^{-c_5})\) by Hilbert-Schmidt summation, since \(c_3>0.15\) and \(K_N=N^{1/16}\). The same holds for V as its external coefficient embedding is isometric. Thus \(P_{\rm out}V\) still has Gram \(I+O(N^{-c_6})\), and polar normalization gives an exact isometric embedding with image \(E_{N,z}\subset{\rm ran}\,P_{\rm out}\) of dimension \(K_N\). Its difference from the raw V is inverse-power small in operator norm, uniformly in z. The approximate-eigenvector defect \(C/m_N=O(1/\log N)\) and small individual-pair output norms follow immediately by contractivity/unitarity. Both known permutation invariants lie in total zero, hence orthogonal to these subspaces.

For \(\psi\in E_{N,z}\), both \(P_G\psi=\psi\) and \(P_{\rm out}\psi=\psi\). Projecting the one-step defect yields the same bound on their respective actual compressed maps. For any contraction C with \(\|C\psi-z\psi\|\le C_1/\log N\), exact power telescope gives \(\|C^m\psi-z^m\psi\|\le C_1m/\log N\); uniformly for \(m\le c_2\log N\) this is at most \(1/2\). The stated pseudospectral and logarithmic survival claims follow. No assertion about actual broad Green eigenvalues, their algebraic multiplicities, or Heisenberg norms/traces follows from these approximate states.

## Part II: nonnative genuine exact one-copy-unitary countermodel, including literal Pell clock

**Theorem (information obstruction, explicitly nonnative).** In every sufficiently large odd dimension \(N\), in particular along the original tower \(N=41^n\), there exists a unitary \(U_N^\circ\) on \(\mathbb C^N\) such that its exact one-copy adjoint \(V_N^\circ=\operatorname{Ad}U_N^\circ\) has the genuine full total-zero tensor compression
\[
 C_N^\circ=P_0(V_N^\circ\otimes V_N^\circ)P_0
\]
with
\[
       \|C_N^\circ-P_\pi\|_{\rm ran P_0}
                        \le C\sqrt{\log N/N}\longrightarrow0 ,
\]
where \(P_0\) is the exact total-zero Weyl label projection, and \(P_\pi\) the usual two identity/swap invariants. Yet \(U_N^\circ{}^4=I\), so the unmarked fourth trace \(|\operatorname{Tr}(U_N^\circ{}^m)|^4=N^4\) at every multiple of four, including infinitely many Heisenberg clocks. The complete microscopic total-zero monitored trace in this comparator tends to two extraordinarily quickly while the untreated unmarked observable has exact macroscopic revivals.

This comparator retains the actual one-copy-unitary adjoint structure and the same odd-tower cyclic Weyl coordinates, rather than choosing an arbitrary substitution for a tensor operator. It does not satisfy the literal native FIO model or purport to disprove the native BGS problem. It rigorously shows that an inference from total-zero uniform singular mixing **alone** (even one-step norm tending to zero) to unmarked Heisenberg phase cancellation is logically impossible. It does not preserve all of the project's additional fixed-power, physical-orbit, or twist information.

### 1. Simultaneously flat block circulant phase transitions

Use the exact ordinary Weyl basis \(W_{a,b}\) of cyclic \(\mathbb Z/N\) position shift a and momentum phase b (fixed ordinary half phases are immaterial to modulus). Let \(D=\operatorname{diag}(e^{i\phi_x})_{x\in\mathbb Z/N}\), initially with independent \(\phi_x\) uniform on \([0,2\pi]\). The one-copy adjoint of D preserves a and acts circulantly in b up to unit phase conventions. Its transition moduli squared are
\[
    p_a(k)=|\widehat f_a(k)|^2,\qquad
    f_a(x)=e^{i(\phi_x-\phi_{x+a})},\qquad
    \widehat f_a(k)=N^{-1}\sum_{x\in\mathbb Z/N}f_a(x)e(-kx/N).
\]
Indeed multiplying the position-shift Weyl \(W_{a,b}\) on left and right by D,D* attaches exactly the phase difference \(f_a(x)\) (an alternative shift convention replaces a by −a and/or conjugates the phases). Expand the diagonal multiplier in discrete Fourier series; the ordinary Weyl product with each frequency carries a unit scalar, so the coefficient modulus at output b+k is precisely \(|\widehat f_a(k)|\). Parseval gives \(\sum_k p_a(k)=1\). For a=0, \(f_0=1\) so \(p_0=\delta_0\).

The Fourier eigenvalues of each probability circulant are the autocorrelations
\[
    \widehat p_a(j)=N^{-1}\sum_x
           e^{i(\phi_x-\phi_{x+a}-\phi_{x+j}+\phi_{x+a+j})},
\]
up to an immaterial sign/conjugation convention (expand the squared Fourier coefficients and sum). For every \(a\ne0,j\ne0\bmod N\) their expectation under the independent phases is zero. Indeed the phase at x appears with positive exponent while neither negative position equals x; even if two plus positions coincide its nonzero exponent persists. Thus the positive and negative multisets are never identical, and independence annihilates that exponential. This needs no prime-order assumption.

Changing one independent phase affects at most four summands, each by at most two, hence changes either the real or imaginary part of the normalized mean by at most \(8/N\). The usual bounded-difference martingale exponential estimate (reveal phases one at a time; each conditional expectation increment has absolute bound \(8/N\), apply the scalar conditional exponential bound and optimize) gives
\[
             \Pr(|\widehat p_a(j)|\ge t)\le4 e^{-Nt^2/256}
\]
using the real and imaginary parts, with a deliberately broad absolute constant. Explicitly the squared increment bounds sum to \(64/N\), yielding the real tail \(2e^{-Nu^2/128}\); take \(u=t/\sqrt2\) and union the two parts. Choose \(t_N=40\sqrt{\log N/N}\); union over fewer than \(N^2\) nonzero pairs \((a,j)\) gives probability at most \(4N^{2-1600/256}<1\) for all sufficiently large N. Therefore there is a deterministic choice of phases, for each N, with
\[
                       \max_{a,j\ne0}|\widehat p_a(j)|\le t_N.
\]
No randomness of the final comparator or inference about the actual native phases is required.

Let \(P_D=|\operatorname{Ad}D|^{\circ2}\) be the exact entrywise squared-modulus matrix in the ordinary Weyl basis. It is the direct sum over a of the probability circulants in b. Let \(B_0\) be the orthogonal projection on Weyl functions that are unrestricted along the row a=0 and constant in b along each nonzero row a. Then \(P_D=B_0\) on the zero row; on each nonzero row its difference from the uniform mean has norm at most \(t_N\) by the elementary discrete Fourier diagonalization of a circulant. Overall
\[
                           \|P_D-B_0\|\le t_N.              \tag{1}
\]
Both P_D and B_0 contract. The actual \(\operatorname{Ad}D^*\) is the unitary adjoint of \(\operatorname{Ad}D\), so its entrywise squared-modulus matrix is exactly \(P_D^*\) (real transpose).

### 2. A genuine Fourier-conjugate periodic unitary, with exact factorization of its unistochastic compression

Take \(F_N\) the ordinary unitary discrete Fourier transform with kernel \(N^{-1/2}e(-xy/N)\), and put \(U_N^\circ=D F_N D^*\). Multiplication by any needed ordinary Weyl phase signs leaves the standard fact that \(\operatorname{Ad}F_N\) permutes the Weyl labels by the coordinate interchange and sign \((a,b)\mapsto(\pm b,\mp a)\), up to unit scalars. Denote this exact unsigned permutation by \(\mathcal T\). For fixed input label (a,b) and output label (c,d), in \((\operatorname{Ad}D)(\operatorname{Ad}F_N)(\operatorname{Ad}D^*)\) there is exactly **one possible intermediate label** joining them: \(\operatorname{Ad}D^*\) preserves a, and the Fourier interchange turns its intermediate second coordinate into the final first coordinate c; \(\operatorname{Ad}D\) then preserves c. All unit signs have no effect on its modulus. Hence the squared modulus of this true one-copy adjoint matrix is exactly the ordinary product
\[
               C_N^\circ= P_D\,\mathcal T\,P_D^*.          \tag{2}
\]
There is no approximation or discarded interference sum here: the unique intermediate-label property is what permits the product of squared moduli.

Identify the true total-zero tensor basis with \(W_v\otimes W_{-v}=W_v\otimes W_v^*\) (ordinary centered convention for odd N). Because any unitary adjoint preserves adjoints, the matrix of \(P_0(V_N^\circ\otimes V_N^\circ)P_0\) in this basis consists exactly of the squared moduli of \(V_N^\circ\), as in the literal problem. Thus it is precisely (2), not an invented Markov operator. By (1) and ordinary contractivity,
\[
                    \|C_N^\circ-B_0\mathcal T B_0\|\le2t_N .          \tag{3}
\]
Both matrices fix the scalar zero-label vector and the normalized uniform vector of all nonzero labels, and their adjoints do too (actual unitary adjoints fix the scalar and the corresponding matrix is doubly stochastic; similarly for the limiting row-mean projection and permutation). These two physical tensor directions span exactly the normalized identity and swap permutation vectors.

It remains to check the limiting deterministic operator on the orthogonal complement. The origin is isolated. On the nonorigin part of the range of \(B_0\), an orthonormal basis consists of the individual zero-row vectors \(e_{0,b}\) for \(b\ne0\) and the normalized constant-row vectors \(f_a=N^{-1/2}\sum_b e_{a,b}\) for \(a\ne0\). Write its coefficient vectors as (x,y), indexed by the nonzero residues, respectively. Orthogonality to the uniform nonzero vector means \(\sum_b x_b+\sqrt N\sum_a y_a=0\). The Fourier label interchange sends \(e_{0,b}\) to \(e_{\pm b,0}\) and hence its projection to \(f_{\pm b}/\sqrt N\); it sends each \(f_a\) to a constant column at a nonzero second coordinate, whose projection has coefficient \(1/\sqrt N\) at the corresponding zero-row basis vector and \(1/N\) at every nonzero constant-row vector. Thus the operator has output of the form
\[
     (x',y')=\left(N^{-1/2}T_1 y,\quad
                N^{-1/2}T_2 x +N^{-1}\mathbf1\sum_a y_a\right)
\]
for fixed permutations \(T_1,T_2\) of nonzero residues. The first direct-swapped term costs \(N^{-1/2}\|(x,y)\|\). The uniform last term costs at most
\[
      N^{-1}\sqrt{N-1}\,|\sum_a y_a|
       =N^{-1}\sqrt{(N-1)/N}\,|\sum_b x_b|
       \le N^{-1/2}\|x\|.
\]
Consequently \(B_0\mathcal T B_0\) on the nonorigin uniform complement has norm at most \(2/\sqrt N\). The input outside ran \(B_0\) is annihilated; this projection preserves both invariant vectors, so the same bound holds on the entire orthogonal complement of those two. Combine (3) to get \(\|C_N^\circ-P_\pi\|\le2t_N+2/\sqrt N\), proving the first assertion.

Finally \(F_N^2\) is the exact position reflection, \(F_N^4=I\), so \(U_N^\circ{}^4=I\) with no approximation and no modular dependence of the scalar phase (the standard normalized Fourier is chosen). Thus for every multiple of four, \(U_N^\circ{}^m=I\) and
\[
      \operatorname{Tr}\big((V_N^\circ\otimes V_N^\circ)^m\big)
                            =|\operatorname{Tr}(U_N^\circ{}^m)|^4=N^4 .
\]
Meanwhile the exact complete total-zero monitored trace is \(2+O(N^2(2t_N+2/\sqrt N)^m)\) by its reducing invariants and the ordinary complementary norm bound. This supplies the stated direct logical obstruction.

The comparator's other powers need not satisfy native fixed-power mixing (indeed its fourth power is exactly identity), so this does not attack a result that additionally controls such unmeasured powers or the genuine long distinct-orbit phases. It shows precisely why the newly proved monitored microscopic norm mixing alone, even in a genuine unitary adjoint and in the same arithmetic dimensions, cannot settle the original untreated canonical BGS statistic; further exact return-phase information is essential.



### 3. The same obstruction at the exact native Pell clock, using its literal bare metaplectic as the finite-order reference

A stronger arithmetic version is available on \(N=41^n\). Instead of the ordinary discrete Fourier transform in §2, take the actual native bare zero-character metaplectic \(M_N\) and put \(\widetilde U_N^\circ=D M_N D^*\) with the same diagonal phase choice of §1. Its exact Weyl label permutation is the native integral matrix \(A\), whose off-diagonal entries are 2 and 4 up to signs or exchanging conventions; in particular the entry \(\beta\) taking the second label coordinate into the first is a unit modulo \(41^n\). More generally for any modular symplectic label permutation
\[
                 (a,b')\longmapsto(\alpha a+\beta b',
                                      \gamma a+\delta b'),
                           \qquad \alpha\delta-\beta\gamma=1,
\]
with \(\beta\) a unit modulo N, exactly the same unique-intermediate factorization and row-column estimate hold. Indeed the input Ad \(D^*\) preserves a, and for any fixed final first coordinate c there is exactly one solution \(b'=\beta^{-1}(c-\alpha a)\) of the intervening modular permutation. Apparent finite Weyl phases remain irrelevant to its squared modulus. Thus the true complete total-zero compression is \(P_D\mathcal T_A P_D^*\) and differs from \(B_0\mathcal T_A B_0\) by at most \(2t_N\).

For its deterministic norm, a zero-row vector \(e_{0,b'}\), \(b'\ne0\), maps to a vector whose first coordinate \(\beta b'\) is nonzero, and its projection is therefore \(f_{\beta b'}/\sqrt N\). For each uniform nonzero row \(f_a\), its image contains exactly one label with each possible first coordinate c. At c=0 the second coordinate equals \(-\beta^{-1}a\ne0\), by determinant one. Therefore its B0 projection has a single zero-row coefficient \(1/\sqrt N\) at an index which is a permutation of the nonzero residues, and coefficient \(1/N\) in every nonzero constant row, exactly the same form as the earlier Fourier case. The orthogonality relation between x,y coefficients and the \(2/\sqrt N\) complement bound are unchanged. In particular \(\|C^\circ_N-P_\pi\|\to0\) also for this bare-metaplectic conjugate.

The actual bare scalar recurrence on the fixed tower is \(M_N^T=\omega_N I\) with \(T=5N/41\), already proved by the exact split Pell order (see native_split_cartans_operator_partial_cancellation §1 and deck_tower_coherent_recurrence_obstruction). Hence \((\widetilde U_N^\circ)^T=\omega_N I\) exactly, with the same coherent revival \(|\operatorname{Tr}(\widetilde U_N^\circ{}^T)|=N\) at the exact target Pell clock, and all its multiples. This countermodel preserves the actual literal bare matrix up to a diagonal-conjugation construction, in the same prime-power dimensions, yet has strong complete one-step total-zero singular mixing. It is still explicitly **not** the actual native fixed nonlinear \(K_NM_N\) (nor does it reproduce the native other phase-based hypotheses). The obstruction is even tied to the original arithmetic clock, not just a fixed period of four.
