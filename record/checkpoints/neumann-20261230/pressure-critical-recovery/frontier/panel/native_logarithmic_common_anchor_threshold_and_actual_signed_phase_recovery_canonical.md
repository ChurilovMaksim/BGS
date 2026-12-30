# A logarithmic number of equal-clock displacements resolves the actual signed W6 pair phase

Put \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), \(\lambda=3+2\sqrt2\), \(H=\log\lambda\), and \(\Gamma_m=\mathrm {Fix}(S^m)\) in the structural torus. These are geometric stationary roots through the actual fixed conjugacy, **not eigenangles**. Write \(\beta(x)=\beta_{N,m}(x)\) for the original complex W6 rooted coefficient, including the actual feedback and winding phase, and let \(\zeta(x)=\beta(x)/|\beta(x)|\). For \(t=1/2,1\) let \(p(x)=|\beta(x)|^{2t}/Z_t\) on the whole group. Independently sample \(r\ge2\) rooted points \(Y_j\) from \(p\) and observe all the exact ordered differences
\[
 D=(D_2,\ldots,D_r),\qquad D_j=Y_j-Y_1,\qquad D_1=0.
\]
This is the **same clock** on every copy. In the primitive distinct version condition on \(B_r\): all roots are primitive and their geometric \(S\)-cycles are pairwise distinct. Throughout \(N\) is odd, \(N,m\to\infty\) and \(m\le B N\) for fixed \(B\). Constants can depend on that corridor and the fixed literal potential and temperature, not on \(N,m,r\). For conditioned asymptotics assume \(\log r=o(m)\); the unconditioned bounds below need no upper bound on \(r\).

**Theorem.** There is an estimate \(\widehat Y_1(D)\) using only the actual positive root law and the observed displacements, no action phases, such that in the full experiment
\[
 \Pr[\widehat Y_1\ne Y_1]\le Cm e^{-c(r-1)}.                       \tag{1}
\]
In the opposite direction every estimate, even optimized with full knowledge of the law, satisfies the uniform conditional bound
\[
 \max_x\Pr[Y_1=x\mid D=d]\le(1+e^{-Kr})^{-\lfloor m/2\rfloor}       \tag{2}
\]
for all \(d\) and all sufficiently large \(m,N\). The constants in (1),(2) need not match. Thus order \(\log m\) is both sufficient and necessary for identification: \(r\ge C_A\log m\) gives failure \(O(m^{-A})\) for each fixed \(A>0\), whereas \(r=o(\log m)\) gives success \(o(1)\) (indeed \(\le\exp[-m^{1-o(1)}]\)). Both conclusions survive \(B_r\): divide the error in (1) or the *averaged success bound* in (2) by \(\Pr(B_r)=1-O(r^2m e^{-c_0m})\). We do not claim (2) pointwise after this deletion.

There is an entropy-rate consequence even with fixed \(r\). Write \(\phi\) for the structural unstable log expansion, \(\pi_t\) for the Gibbs equilibrium of \(-t\phi\), and \(\sigma_{r,t}\) for the law of \((x_2-x_1,\ldots,x_r-x_1)\) when the \(x_j\) are independently distributed as \(\pi_t\). Then the specific residual entropy
\[
 L_r=rh_S(\pi_t)-h_{S^{\times(r-1)}}(\sigma_{r,t})
     =\lim_{N,m}m^{-1}\operatorname{Ent}(Y_1\mid D)
\]
is strictly positive for every finite \(r\), yet for all sufficiently large fixed \(r\) it satisfies
\[
 \tfrac12\log(1+e^{-Kr})\le L_r\le C r e^{-cr}.                  \tag{3}
\]
The limit also holds after the stated primitive distinct conditioning. No uniform error in the fixed-\(r\) entropy limit is being used in (1)–(2).

Most importantly, for **the true signed relative W6 phase** \(P=\zeta(Y_1)\overline{\zeta(Y_2)}\) at \(t=1/2\), on a fixed positive Heisenberg band \(aN\le m\le bN\) within the maintained TRACE1962 band, the same joint law given \(B_r\) obeys
\[
\begin{split}
 E_{B_r}|E_{B_r}(P\mid D_2)|&\le C N e^{-\kappa_2m}+C r^2m e^{-c_0m},\\
 E_{B_r}|E_{B_r}(P\mid D)|&\ge 1-2Cm e^{-c(r-1)}/\Pr(B_r),
 \qquad \kappa_2=2P_S(-\phi/2)-H/2>0.                            \tag{4}
\end{split}
\]
Consequently the optimal complex conditional predictor changes from nearly zero to nearly unit modulus for **one and the same original signed pair** by resolving its ordered displacements to logarithmically many additional independent positive half-density roots. Its squared predictable norm increases by \(1-o(1)\) if \(r\ge C_A\log m\) within the indicated growth range. Equivalently, almost all normalized absolute mass of the signed sum survives *within* the refined displacement classes, whereas nearly all cancels when they are aggregated into their single original pair-displacement classes. The feedback that rectifies a fine class is constructed from (1), not from its signed sum. No unmasked two-root interference has been eliminated: the coarse signed observable remains small in the precise sense of (4). In particular there is no value of the original microscopic form factor asserted here.

## 1. Uniform physical estimates and angular determination

From TRACE625, TRACE651 (L6 and its cited per-orbit inputs), TRACE1249, and the per-root comparison in the companion pair-displacement entropy theorem (SHA 62f6057d), uniformly in the above corridor,
\[
 p(x)=\frac{e^{-t S_m\phi(x)}}{\sum_z e^{-t S_m\phi(z)}}\exp O(m/N^2+e^{-c_1m}).           \tag{5}
\]
Here \(S_m\phi(x)=\sum_{j=0}^{m-1}\phi(S^jx)\). Changing from the forward to backward convention leaves the periodic sum and root orbits unchanged; an invariant measure for \(S^{-1}\) is invariant for \(S\). The classical normalized law in (5) is **exactly invariant**. It tends weakly to \(\pi_t\) by periodic Gibbs equidistribution. Both the exact cyclic Gaussian monodromy modulus (TRACE1910) and, independently, applying the uniform multiplicative comparison (5) after *any one common date*, give
\[
 \sup_{0\le i<m}\left| E_p e^{2\pi i k\cdot S^iY}-\int e^{2\pi i k\cdot y}\,d\pi_t(y)\right|=o(1)
\]
for every fixed \(k\). We use (5) on one root, not a \(1+o(1)\) replacement on the entire growing product. Also \(\max p(x)\le e^{-(H-o(1)-O(10^{-58}))m}\) by the same uniform periodic modulus and pressure bound; see the companion §2. There are at most \(Cm e^{Hm/2}\) proper roots, and at most \(m\) same-cycle partners per root. Thus a union bound gives the stated \(1-\Pr(B_r)\) bound. In particular no claimed independence survives the conditioning: it is imposed only at the end of the estimates.

TRACE1921 §1 proves, for each fixed nonzero temperature used here, that the character frequencies with nonzero \(\pi_t\) coefficients generate the integer lattice. Choose a finite generating list \(\mathcal K\) among them and write \(v_k=\int e^{2\pi i k\cdot y}\,d\pi_t(y)\); the positive exponent is intentional. The map
\[
 F(y)=(v_k e^{-2\pi i k\cdot y})_{k\in\mathcal K}
\]
is injective. For \(\eta=1/100\) its minimal \(\ell^\infty\)-separation \(\delta\) on pairs at flat sup distance \(\ge\eta\) is strictly positive by compactness, independently of \(m,N,r\). At date \(i\), form
\[
 M_i=( (r-1)^{-1}\sum_{j=2}^r e^{2\pi i k\cdot S^iD_j})_{k\in\mathcal K}.
\]
Given \(Y_1=x\), each coordinate is an average of independent bounded complex random variables, and its mean is within \(o(1)\) of \(F(S^ix)_k\), uniformly in both \(x,i\). The usual elementary bounded-average inequality applied to its real/imaginary parts gives \(\Pr(\|M_i-F(S^i x)\|\ge\delta/3\mid Y_1=x)\le C e^{-c(r-1)}\). In detail a real variable in \([-1,1]\) has tilted variance \(\le1\) at every real tilt, so integration of its centered log moment generating function gives \(\log E e^{u(X-EX)}\le u^2/2\); multiply these bounds across independent roots, optimize \(u\), and take a finite union. No independence of dates or temporal mixing is imposed.

Choose a minimizer \(z_i\) of \(\|M_i-F(z_i)\|\). All data at any \(m\) have finite range, so choices can be made deterministically without any selection issue. Off the last failure event, \(d_\infty(z_i,S^ix)<\eta\) by the two residuals and separation. Given just the \(z_i\), choose a root \(x'\) with \(d_\infty(S^ix',z_i)<\eta\) at every date, or any fixed root if there is none. There is at most one candidate: the centered difference lifts \(u_i\) of two candidates have \(\|u_i\|_\infty<2\eta\) and obey \(Su_i-u_{i+1}\in\mathbb Z^2\). The lifted difference has norm at most \((7+1)2\eta<1\), hence vanishes. The cyclic lifts then give \(S^m u_0=u_0\), forcing \(u_0=0\). A union bound over the \(m\) dates proves (1).

## 2. A whole binary family of finite-cost alternatives on the same true fiber

Set \(w_m=(S^m-I)^{-1}(1,0)^{\mathsf T}\bmod\mathbb Z^2\in\Gamma_m\). With projections \(P_u,P_s\) onto the two real eigenlines of \(S\), the actual flat distance at any \(0\le i<m\) is at most
\[
 C(\lambda^{i-m}+\lambda^{-i}).
\]
Indeed the real representative is \(\lambda^i(\lambda^m-1)^{-1}P_u e_1+\lambda^{-i}(\lambda^{-m}-1)^{-1}P_s e_1\). For the Hölder exponent \(\alpha>0\) of \(\phi\) this implies \(\sum_{i<m}d_\infty(S^i w_m,0)^\alpha=O(1)\). By (5), for every \(v=S^j w_m\) and \(y\in\Gamma_m\),
\[
                    p(y+v)\ge e^{-K}p(y)                              \tag{6}
\]
with fixed finite \(K>0\), including the two endpoint errors of (5). This applies uniformly after moving the starting \(y\): it can be composed along many pulse positions without assuming independence.

Put \(L=\lfloor m/2\rfloor\). For all sufficiently large \(m\) the \(2^L\) elements \(\sum_{i\in I}S^i w_m\), \(I\subset\{0,\ldots,L-1\}\), are distinct. A collision would give
\[
 z=(S^m-I)^{-1}\sum_{i<L}\epsilon_i S^i e_1\in\mathbb Z^2,\qquad
 \epsilon_i\in\{-1,0,1\}
\]
with some nonzero digit. Its stable projection is uniformly bounded by a geometric series; its unstable projection is \(O(\lambda^{L-m})\). Thus \(z\) lies in one fixed bounded finite set of lattice points. None of its nonzero members has \(P_u z=0\), since the stable eigenline has irrational slope. For all sufficiently large \(m\) this forces \(z=0\). But the largest nonzero \(\epsilon_i\lambda^i\) dominates the sum of all earlier terms in modulus as \(\lambda>2\) and \(P_u e_1\ne0\). This contradiction proves the cardinality.

For a fixed \(d\) the exact posterior weight of \(x\) is proportional to \(W_x=\prod_{j=1}^r p(x+d_j)\). By (6), the translate labeled by \(I\) has weight \(\ge W_x e^{-Kr|I|}\). Summing these **distinct** alternatives gives total fiber weight at least \(W_x(1+e^{-Kr})^L\), for every \(x,d\). This is (2). Restricting to \(B_r\) can remove alternatives, but the best conditional success averaged over its data is at most the unconditioned optimal success divided by \(\Pr(B_r)\): apply the same conditional estimator to the full input, then discard the complement of the event only in the numerator. The identical argument for the error of our fixed estimator proves the other conditioning statement. At the flat temperature \(p\equiv1/|\Gamma_m|\) the full posterior stays exactly uniform for every \(r\); it is the nonzero-temperature character signal, not the mere availability of many differences, that yields (1).

## 3. Specific entropy of the complete displacement factor

For fixed \(r\) apply the companion's general factor equipartition theorem (62f6057d §1) to the mixing product \((S^{\times r},-t\sum_j\phi(x_j))\) and the displacement factor \((x_j)\mapsto(x_j-x_1)_{j\ge2}\). Its equilibrium is \(\pi_t^{\otimes r}\) (Gibbs uniqueness on the product), and both source and target are expansive. The \(r\) fixed multiplicative tilts (5) and conditioning on \(B_r\) obey its subexponential density assumption. Hence source and image specific entropies tend respectively to \(rh(\pi_t)\) and \(h(\sigma_{r,t})\). The exact identity \(\operatorname{Ent}((Y_j)\mid D)=\operatorname{Ent}(Y_1\mid D)\) proves the asserted limit in both ensembles. Inequality (2) gives the lower bound on \(L_r\) from the full ensemble.

The upper bound cannot be obtained by taking \(r\) fixed in the \(m\)-date union bound. Rather, given \(D\) report one bit per date distinguishing \(d_\infty(z_i,S^iY_1)\ge\eta\), and only at bad dates report the cell of \(S^iY_1\) in a fixed partition into \(K_0\) cells of diameter \(<2\eta\). The information and \(D\) determine \(Y_1\) exactly: any two consistent candidates are \(<2\eta\) apart at all dates, so use the exact finite expansivity computation in §1. Each bit has probability of one at most \(\varepsilon_r=C e^{-c(r-1)}\). For large \(r\) this is below \(1/2\), and the entropy cost per date is at most \(H_2(\varepsilon_r)+\varepsilon_r\log K_0\), using subadditivity over dates. Here \(H_2\) is binary entropy in nats. Its elementary bound \(H_2(\varepsilon)\le\varepsilon(1+\log(1/\varepsilon))\) proves (3). The positive lower bound applies at small fixed \(r\) as well.

## 4. Corrected physical phases and the two levels of signed cancellation

Use \(t=1/2\) and \(d_1=0\). For any unit-modulus phase observable \(A\) of the entire rooted tuple write its actual signed array
\[
 C_A(d)=\sum_{x\in\Gamma_m}1_{B_r}(x+d_1,\ldots,x+d_r)
                  \prod_{j=1}^r|\beta(x+d_j)|\,A(x+d_1,\ldots,x+d_r).
\]
Then \(W(d)=C_1(d)\ge0\), \(\sum_d W(d)=Z_{1/2}^r\Pr(B_r)\), and \(C_A(d)/W(d)\) is exactly the conditional expectation under \(B_r\) on nonzero-weight classes. This includes every full corrected W6 charge \(A=\prod_j\zeta(Y_j)^{k_j}\), even \(m\)-dependent charges and signed or opposite orientations. Predict the mark by \(a(d)=A(\widehat Y_1+d_1,\ldots,\widehat Y_1+d_r)\) using (1) and the true mark on the predicted tuple (define arbitrarily if inadmissible). Whenever the root is correct the unit phases agree; on failure their real overlap is at least \(-1\). Thus
\[
 1\ge\frac{\sum_d|C_A(d)|}{\sum_d W(d)}
 \ge\frac{\Re\sum_d\overline{a(d)}C_A(d)}{\sum_d W(d)}
 \ge 1-2Cm e^{-c(r-1)}/\Pr(B_r).                                  \tag{7}
\]
In fact the mean total-variation distance of the conditional law of *all* corrected phases to the predicted point mass is at most \(Cm e^{-c(r-1)}/\Pr(B_r)\), by the same coupling. This does not claim uniform pointwise recovery in every displacement class.

Specialize to \(P=\zeta(Y_1)\overline{\zeta(Y_2)}\). At the coarser displacement \(D_2\) alone, the normalized conditional phase norm is exactly the supremum of \(|E[\psi(D_2)P]|\) over \(|\psi|\le1\). For the two-root primitive distinct law this is at most \(CNe^{-\kappa_2m}\) by TRACE1962 (9), using its true feedback choice \(\ell=k=(1,-1)\); the nonvarying common scalar cancels in \(P\). For unconditioned extra spectators the answer is unchanged on conditioning the first pair on \(B_2\) alone. Since \(B_r\subset B_2\), changing from \(B_2\) to \(B_r\) in a test of modulus at most one changes its expectation by at most \(2(1-\Pr(B_r)/\Pr(B_2))\le C r^2m e^{-c_0m}\), with smaller \(c_0\) if necessary. This proves (4). Finally \(L^2\) projection onto the finer data increases the squared norm by \(E|E(P\mid D)-E(P\mid D_2)|^2\). Its lower bound is the square of the fine mean modulus less the coarse mean modulus, since \(|P|=1\); it is at most one. Under the indicated schedules this increase tends to one. Necessity for exact root identification in (2) does **not** by itself prove a low-copy upper bound on any particular phase; the coarse signed upper in (4) uses the separate physical oscillatory theorem.

**Prior work and precise scope.** Native inputs: FM001/FM006, TRACE625, TRACE651, TRACE1249, TRACE1910, TRACE1921 §1 (already proves the finite character anchors at each nonzero temperature), TRACE1962 (2),(9) (already proves the small coarse law). The extrapolation of per-root moduli to the stated corridor and the fixed-\(r\) factor argument use 62f6057d's §§1–2. The generic-clock winding-coordinate decoding of TRACE1915/1921 has a different observation map and unequal denominators. In contrast, (1)–(7) address the equal-clock complete ordered displacement array of TRACE1962 itself, including the opposing fine/coarse laws for one true signed pair. They are information and interference statements for W6 orbit sums, neither a proposal about an unknown microscopic eigenvalue distribution nor an evaluation of the unweighted pin. No independent quantization, conditional Haar phases, sharp threshold constant or efficient complexity of the finite minimization is assumed.
