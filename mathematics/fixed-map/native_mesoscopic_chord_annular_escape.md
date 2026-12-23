# Literal native mesoscopic chord annular escape for the full commutant

**Claim:** `BGS-TRACE-1100`.

For \(U_N=e^{iN\tau A_N}M_N\) with the literal \(\tau=10^{-80}\), zero characteristic at \(N=41^n\), any \(Y\) commuting with \(U_N\) and normalized HS norm \(1\), put \(p_Y(v)=|\mathrm{tr}_N(D_v^*Y)|^2\). For any fixed \(0<a<b<\infty\), there are constants \(C,\kappa,d_0>0\) (depending on the actual map and \(a,b\), not on \(Y,N,d\)) such that uniformly for \(N^{-1/10}\le d\le d_0\),
\[
 \sum_{aNd\le |v|_\infty\le bNd}p_Y(v)
 \le C\left(\frac1{\log N}+\frac1{1+\log(1/d)}+N^{-\kappa}\right).
\tag{1}
\]
The bound is deterministic at the actual fixed map and uniform at all long clocks. At any polynomial radius \(d=N^{-\alpha}\), \(0<\alpha\le1/10\) fixed, each fixed log-scale annulus therefore has \(O(1/\log N)\) mass. At every \(d_N\to0\) in the admitted corridor it has \(o(1)\). This does **not** prevent a nonscalar residual from distributing its weight across a diverging set of log-scale annuli, nor does it estimate a pinned Pell trace.

## 1. Uniform classical annulus occupation

Let \(F\) be the actual map in its chosen Egorov direction. The proven tiny \(C^1\) difference between the lifted actual map and its bare linear cat \(S\) (or \(S^{-1}\) in the other orientation) permits constant cones in the bare expanding and contracting coordinates. Precisely, write \(w=(u,s)\) in the two real eigenlines of that orientation, use their max norm, and let \(L\) be a common global Lipschitz bound for \(F,F^{-1}\) on the torus in the associated quotient metric. For any consistent lift with chord \(w=y-x\) of norm \(<\varepsilon_0\), integrating \(DF\) along the segment shows
\[
  w^+=F(y)-F(x)= A_{x,w} w,\qquad A_{x,w}=S+O_\tau(1)
\]
with difference as small as the actual uniform \(DF-S\), not just an unspecified bounded error. Choose \(\varepsilon_0\) small enough that this output chord uses a unique small lift in each pair of successive nearby dates (\(L\varepsilon_0\) below the injectivity radius). In the diagonal real eigenbasis \(\lambda>5,\lambda^{-1}<1/5\); the known literal tiny perturbation makes the coordinate error \(<1/10\). Consequently if \(|u|\ge|s|\), the image stays in the strictly unstable cone with \(|u^+|\ge 2|u|\). If the output is strictly stable-dominated, the corresponding reverse step has \(|s|\ge 2|s^+|\) and is stable-dominated; this also follows from the same argument for the inverse map, uniformly close to \(S^{-1}\). Thus every consecutive finite run with chord norm \(<\varepsilon_0\) consists of one (possibly empty) stable-dominated block followed by one (possibly empty) unstable-dominated block. A chord identically zero never visits a nonzero shell.

In either block the dominant component changes monotonically by factor at least 2 per step in its expanding direction. Thus the chord shell \(a' d\le d(x,y)\le b' d\) can be visited in at most \(C_{a',b'}\) dates within a run. Equivalent torus norms only change these two constants. Two distinct such runs containing a shell visit are separated after the earlier visit by at least \(c(1+\log(1/d))\) dates: before the next run the chord exceeds \(\varepsilon_0\), and global Lipschitz bounds force that to take \(\log(\varepsilon_0/(b'd))/\log L\) steps from the earlier shell visit. Choose \(d_0\) small so this lower bound is positive and comparable to \(1+\log(1/d)\). Hence for every pair of starting phase-space points and all \(H\ge1\),
\[
 \frac1H\sum_{t=0}^{H-1}
  \boldsymbol 1_{\{a'd\le d(F^t x,F^t y)\le b'd\}}
 \le C_{a',b'}\left(H^{-1}+(1+\log(1/d))^{-1}\right).
\tag{2}
\]
This handles any number of reentries to the small neighborhood without assuming they never occur.

## 2. Positive pair state and growing test Egorov

For the periodized Gaussian at position width \(\sqrt N\), choose the usual phase-space Weyl coherent states \(\chi_z=D_z\chi_N\) in the symplectically matched coordinates, \(z\in(\mathbb Z/N)^2\); \(\sum_z|\chi_z\rangle\langle\chi_z|=NI\). Let \(AW_{N,2}\) be the tensor anti-Wick quantization on the pair torus, with complex conjugation on the second Hilbert factor so that for a product \(f(x)g(y)\) it acts on \(Y\) by \(AW_N(f)Y AW_N(g)\). Its expectation in the normalized HS state \(Y\) is the positive probability measure
\[
 \Gamma^N_Y=N^{-3}\sum_{z,w}|\langle\chi_z,Y\chi_w\rangle|^2
                      \delta_{(z,w)}.
\tag{3}
\]
A direct expansion shows the mass is one. On tensor symbols the symbol dynamics of conjugation by \(\operatorname{Ad}(U_N)\) are \(F\times F\), in the corresponding sign convention. Indeed conjugating left and right multiplication sends both \(A,B\) to \(U_N A U_N^*,U_N B U_N^*\). Both orientations give (2).

Choose a fixed smooth cutoff, between 0 and 1, equal to one on a suitably enlarged inner shell and supported on a further enlarged shell. Regard \(\Phi_d(x,y)=\psi((y-x)/d)\) with consistent centered lifts inside the small support, and zero otherwise. Use a smooth Euclidean cutoff compatible with the indicated max-norm inclusions by slightly enlarging the fixed constants. For any integer \(r\), \(\|\Phi_d\|_{H^r}\le C_r d^{-r}\). For \(r=4,6\) the same after composition with \((F\times F)^t\) costs \(C e^{Ct}\), by the chain rule, norm equivalence and volume preservation.

For completeness a standard fixed Gaussian coherent-state estimate suffices to control all scaled symbols in norm. On a single torus Fourier mode \(AW_N(e_k)=\gamma_N(k)D_k\), with \(\gamma_N(k)\) an expectation of a Weyl shift against \(\chi_N\) up to the conventional phase matched with \(D_k\). The single-step modulation and shift satisfy \(\|(D_{e_i}-I)\chi_N\|=O(N^{-1/2})\): for modulation use the position second moment \(O(N)\) and \(|e^{iv}-1|\le |v|\); for shift use the finite difference norm of the periodized sampled Gaussian, estimated by differentiating it or summing its Fourier transform. Telescoping products of the generators and the Weyl phase \(e^{\pm i\pi k_1k_2/N}\) gives \(|\gamma_N(k)-1|\le C |k|/\sqrt N\), first for \(|k|\le\sqrt N\) and then trivially for larger \(|k|\). Thus for both torus factors, termwise comparison and Cauchy--Schwarz in Fourier dimension four give
\[
 \|AW_{N,2}(\Phi)-\operatorname{Op}_{N,2}(\Phi)\|_{\rm op}
 \le C N^{-1/2}\|\Phi\|_{H^4}.
\tag{4}
\]
Here the weighted Fourier \(\ell^1\) norm of one derivative is bounded by \(H^4\), since the coefficient Cauchy--Schwarz auxiliary series decays as \((1+|(k,l)|)^{-6}\) in dimension four. Right multiplication is on the conjugate tensor factor: the same unit-norm bounds and absolute sums apply.

In the same pair space the exact finite Weyl sine commutator for the Hamiltonian on either factor leaves error \(C N^{-2}\) times weighted Fourier \(\ell^1\) of three derivatives. (The right factor has opposite operator product order and matched conjugate sign; for product modes one can simply use the separate left and right generator dynamics, which are both pullbacks by \(F\).) This is \(C N^{-2}\|\Phi\|_{H^6}\) by the same dimension-four Cauchy--Schwarz calculation. Duhamel over the actual fixed kick time, exact cat Egorov, and telescoping as in the low Weyl band note yield
\[
 \|\operatorname{Ad}(U_N)^t\operatorname{Op}_{N,2}(\Phi)
            \operatorname{Ad}(U_N)^{-t}
       -\operatorname{Op}_{N,2}(\Phi\circ(F\times F)^t)\|_{\rm op}
 \le C N^{-2} e^{Ct}\|\Phi\|_{H^6}.
\]
Thus (4) makes the same anti-Wick error \(\le C e^{Ct}(N^{-1/2}d^{-4}+N^{-2}d^{-6})\) for the wanted test \(\Phi_d\). For \(d\ge N^{-1/10}\) this is \(O(N^{-\kappa})\) uniformly \(0\le t\le H=\lfloor c_\tau\log N\rfloor\) on choosing \(c_\tau>0\) sufficiently small.

Since \(Y\) commutes exactly with \(U_N\), \(\int\Phi_d\,d\Gamma^N_Y\) equals the integral of each composed test up to this uniform error. Average in \(t\), and apply (2) inside the positive probability integral. It follows that
\[
 \int\Phi_d\,d\Gamma^N_Y
 \le C(H^{-1}+(1+\log(1/d))^{-1})+O(N^{-\kappa}).
\tag{5}
\]

## 3. Exact relation to the Weyl chord probability

The characteristic function of the \((y-x)\)-marginal in (3), for any torus lattice frequency \(k\), is
\[
 |\gamma_N(k)|^2\,\mathrm{tr}_N(D_k^*Y D_kY^*)
    =|\gamma_N(k)|^2\sum_v p_Y(v)\,e^{\pm2\pi i\sigma(k,v)/N}.
\]
The absolute-square factor is itself exactly the characteristic function of the positive grid probability \(\varpi_N(z)=N^{-1}|\langle\chi_N,D_z\chi_N\rangle|^2\) in matched phase-space coordinates. Indeed expand \(\rho=|\chi_N\rangle\langle\chi_N|\) in Weyl coefficients in \(\operatorname{Tr}(\rho D_z\rho D_z^*)\) and use finite Fourier orthogonality. Therefore this marginal is the Weyl chord probability, with the fixed symplectic-coordinate relabeling, convolved with \(\varpi_N\). Moreover \(1-|\gamma_N(e_i)|^2\le2(1-\Re\gamma_N(e_i))=\|(D_{e_i}-I)\chi_N\|^2=O(N^{-1})\) for both primitive coordinates. As centered circle coordinate squared is bounded by \(C(1-\cos 2\pi x)\), the centered second moment of \(\varpi_N\) is \(O(N^{-1})\). Thus its probability outside any radius \(c_{a,b}d\) is \(O((Nd^2)^{-1})\). On the complementary event, adding this independent Gaussian-Gram noise to a chord in the original shell \(aNd\le |v|\le bNd\) lies in the enlarged region where \(\Phi_d=1\); choose that region in advance using norm equivalence. Hence original shell mass is at most \((1-O((Nd^2)^{-1}))^{-1}\int\Phi_d\,d\Gamma^N_Y\). Combining (5) with \(d\ge N^{-1/10}\) proves (1).

## 4. Qualitative tangent interpretation and limitation

Equivalently, blow up phases by \(w=(y-x)/d_N\) in the positive pair state for any shrinking admissible radius. Every vaguely convergent positive subsequential state is invariant under \((x,w)\mapsto(Fx,DF_xw)\) by the same scaled-Egorov estimate for smooth compactly supported tests in \(w\) and the uniform Taylor expansion. The derivative map is proper on the tangent bundle and this vague measure has mass at most one. A finite invariant measure gives almost-everywhere recurrence on each compact set, yet any nonzero vector either eventually grows due to a nonzero unstable component, or decays to zero in its stable direction, and is not recurrent. Thus the limiting measure is supported on the zero section. This qualitative view explains why no single true mesoscopic scale can carry residual mass.

Neither (1) nor this limit controls accumulation across all scales simultaneously. For \(d=N^{-\alpha}\) fixed \(\alpha>0\), the estimate allows \(O(1/\log N)\) per shell across \(O(\log N)\) shells. For a fixed range \(0<\alpha_1\le\alpha_2\le1/10\), summing geometrically spaced shells simply gives \(O_{\alpha_1,\tau}(\alpha_2-\alpha_1+1/\log N)\), an upper density bound for the logarithmic radial measure in that slice, not its elimination. This is a true native dynamical constraint on a hypothetical diagonal-joining nonscalar sequence. Extending it to a whole-logarithmic-range scalar conclusion requires an additional mechanism.

## 5. Stronger corridor: all radii \(d\ge N^{-1/2+\eta}\) using exact chord multiplier
For every fixed \(0<\eta<1/2\), the same estimate (1) holds uniformly for \(N^{-1/2+\eta}\le d\le d_0\), with \(C,\kappa\) now depending on \(\eta\). This removes the Gaussian-Gram comparison altogether from the sharper proof. The primary torus \(S_\delta\) operator norm and sharp Gårding input is Semyon Dyatlov and Malo Jézéquel, [*Semiclassical Measures for Higher-Dimensional Quantum Cat Maps*](https://link.springer.com/article/10.1007/s00023-023-01309-x), AHP 25 (2024), §2.2, Lemma 2.6 and (2.48); take \(\rho=\rho'=\delta<1/2\) in their anisotropic notation. One obtains uniform boundedness for bounded \(S_\delta\) seminorms and a lower error \(O(N^{-1+2\delta})\) for pointwise nonnegative symbols. The statements are uniform in the torus characteristic; no parity requirement from any later metaplectic factorization is used here.

For \(L_k(Y)=D_kY\), \(R_l(Y)=YD_l\), the pair Weyl quantization of \(e_k(x)e_l(y)\) is precisely \(L_kR_l\). Its Weyl law has symplectic form \(\sigma\oplus(-\sigma)\), since right multiplication reverses order. Change one momentum sign on the second torus to put this into the standard pair symplectic convention (unitary Hilbert-space vectorization is normalized by \(N^{-1/2}\)). Thus the cited \(S_\delta\) norm and Gårding estimates apply on this \(N^2\)-dimensional HS space. For the cutoff \(\Phi_d(x,y)=\psi((y-x)/d)\), its exact pair Weyl decomposition uses \(L_{-k}R_k\); each acts diagonally on the basis \(D_v\) by the character \(e^{\pm 2\pi i\sigma(k,v)/N}\). Summing the Fourier series gives the exact eigenvalue \(\psi(\pm Jv/(Nd))\) with the shortest representative and the fixed integral symplectic relabeling \(J\). The smooth cutoff can be chosen even and to equal 1 on the required shell after this fixed relabeling. In particular its expectation in \(Y\) is at least the Weyl shell probability. This step has no positivity remainder or aliases: frequencies lift to characters of the finite grid automatically.

For a fixed \(L>\max(1,\|DF\|_\infty)\), chain rule induction gives \(\|D^m F^t\|_\infty\le C_m L^{mt}\) for all \(m\ge1\). In the derivative recurrence at order \(m\ge2\) the top derivative is multiplied by \(\|DF\|_\infty\), and all other terms have a product of derivatives of total order \(m\), bounded from the lower-order induction by \(C_m L^{mt}\). Summing the geometric recurrence proves the displayed bound. The same applies in the other orientation and to the pair map, whose derivative is block diagonal. Thus \(\|\partial^m(\Phi_d\circ (F\times F)^t)\|_\infty\le C_m (L^t/d)^m\). With \(H=\lfloor c_\eta\log N\rfloor\) and \(c_\eta>0\) small, all these symbols and their fixed intermediate kick pullbacks have uniformly bounded \(S_\delta\) seminorms for \(\delta=1/2-\eta/2\).

The exact pair Egorov along those symbols admits a direct symbol remainder. For a finite Hamiltonian Weyl mode \(e_q\) on either factor, the exact generator acts in symbol space by \(N e_q(x)[a(x+Jq/(2N))-a(x-Jq/(2N))]\) times the conventional constant or sign, with the right factor sign matched as above. This is equivalent mode by mode to the usual exact Weyl sine commutator. Subtract the matched first derivative. Taylor with integral remainder and all derivatives shows the resulting symbol is in \(N^{-2+3\delta}S_\delta\), uniformly along the fixed Hamiltonian flow, since every differentiated third derivative of \(a\) is bounded by the \(S_\delta\) seminorm with corresponding power \(N^\delta\). Multiplication by the fixed finite Fourier modes costs bounded derivatives. The primary \(S_\delta\) norm bound then gives one-kick Egorov error \(O(N^{-2+3\delta})\) in operator norm by Duhamel; exact cat Egorov follows from each Weyl-mode covariance. Telescoping costs \(H\), still \(O(N^{-\kappa})\) for some \(\kappa>0\). This is only the short logarithmic number of conjugations of the test, not of the unknown long power.

By exact commutation, the shell probability is bounded by the expectation of the Weyl quantization of \(H^{-1}\sum_{t=0}^{H-1}\Phi_d\circ(F\times F)^t\), up to that error. By (2) this averaged symbol is pointwise bounded above by \(B=C(H^{-1}+(1+\log(1/d))^{-1})\); its \(S_\delta\) seminorms are uniform. Apply sharp Gårding to the nonnegative symbol \(B-H^{-1}\sum_t\Phi_d\circ(F\times F)^t\). This gives a further error \(O(N^{-1+2\delta})\) and proves the improved corridor. At or below \(d\asymp N^{-1/2}\) this argument gives no vanishing Gårding error. And, as before, summing over \(O(\log N)\) distinct shells does not force the entire mesoscopic residual to vanish.
