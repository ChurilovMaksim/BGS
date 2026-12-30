# Geometric concentration forces the polynomial-rank mass at every true physical endpoint to vanish

Use the original zero-twist tower \(N=41^n\), unchanged physical \(U=U_N,\tau=10^{-80}\). Fix any finite balanced degree \(d\), use \(d\) outgoing and \(d\) conjugate incoming endpoints of \(\mathcal Q_d=\mathrm{Ad}(U^{\otimes d})\), and allow arbitrary mixed states \(\Omega\) of this vectorized space. Normalize trace to one. The one-body marginal at a selected endpoint is called \(\sigma\), conjugated back to the physical representation if it was incoming. No assumption on the rank or entropy of the joint state, of this endpoint or of the other legs is made. For an integer \(D\ge1\), put \(K_D(\sigma)=\sum_{j=1}^{\min(D,N)}\lambda_j^\downarrow(\sigma)\), the largest mass visible on **any** \(D\)-dimensional physical subspace.

Observe the **joint** physical Gabor POVM on the endpoints and put \(V=\sum_{i=1}^{2d}\epsilon_i h_i(x_i)\), with true signs \(+1,-1\). Each \(h_i\) is any fixed torus homeomorphism with Hölder inverse (same native dynamical conjugacy \(h\) or all identity are the principal cases). Write \(\rho=\max(N^{-1/2},r)\), \(u=1/\rho,\ n=\log u\), with \(r\) a unit-torus ball radius and \(0<\rho\le a\) for sufficiently small fixed \(a\). For any union \(S\) of \(M\ge1\) arbitrary radius-\(r\) balls let \(\delta=\mathbb P_\Omega(V\notin S)\), and let \(\epsilon=\|U\sigma U^*-\sigma\|_1\) at the endpoint in question. There exist fixed \(A,C>0\) such that, provided \(D\le u^A\),
\[
 \boxed{\quad K_D(\sigma) \le C\left(
    \delta+\epsilon\log N+
      {1+\log(M+1)+\log(1+n)\over n}\right).\quad}                  \tag{1}
\]
Uniform in the other marginals, in both signs and in the location of the library. Therefore if \(\rho\to0\), \(\log M=o(\log(1/\rho))\), \(\delta\to0\), and this actual marginal has defect \(o(1/\log N)\), its mass on every arbitrary \(D\le \rho^{-A}\) dimensional subspace tends uniformly to zero. A genuine near-Heisenberg \(\mathcal Q_d\) phase band of width \(O(1/N)\) supplies this one-step defect at every endpoint: any pure vector there is a phase quasimode, and convexity gives the same bound on all density matrices supported there. This includes the stationary sector. The point is small *partial* Ky Fan mass, rather than only ruling out nearly complete low-rank capture.

There is also a time-dependent, fully unmeasured original result. Start at any \(\Omega_0\), evolve by the actual collective tensor unitary, let \(\sigma_t=U^t\sigma_0U^{-t}\), and allow arbitrary moving libraries \(S_t\) of at most \(M\) balls per date. On **every** interval of \(T\ge L_0=\lceil C_0\log N\rceil\) consecutive dates let \(\bar\delta=T^{-1}\sum_t\mathbb P_{\Omega_t}(V\notin S_t)\). Under \(D L_0\le u^A\), the same estimate holds with \(\delta\) replaced by \(\bar\delta\) and with **no** \(\epsilon\log N\) term. Here \(K_D(\sigma_t)=K_D(\sigma_0)\) identically. Starting dates and moving libraries are unrestricted. \(C_0\) is fixed sufficiently large. None of these conclusions assert small rank of an unrestricted true Heisenberg carrier.

## 1. Entropy budget for a mostly finite-dimensional endpoint

There are \(\alpha>0,\ b>0,\eta>0\) and a fixed one-step trace-defect tolerance \(c_0/\log N\) such that for any normalized pure joint state (also allowing an unmeasured purifying system), if its selected physical marginal is within the tolerance under one \(U\)-step and has at least \(1-\eta\) of its mass in an \(s\)-dimensional space, then its probability exterior to \(M\) balls, even after enlarging each radius to \(4\rho\), is \(\ge b\) when \(s(M+1)\le u^\alpha\). For the normalized true trajectory on an interval \(L\in[L_0,2L_0]\), an analogous average loss \(\ge b\) holds provided \(s L(M+1)\le u^\alpha\), when each date has such a possibly moving \(s\)-dimensional space. These are endpoint versions of the physical word-entropy proof of 2af4bb07, 5e7f6f0c and ef87da9a §1; we verify the interface and the smoothed and time versions together.

Given the other physical Gabor outcomes \(Y\), the conditional endpoint density of a state supported at this endpoint in \(E\) is \(\le P_E\); this remains true with a spectator purifying system unobserved. The physical conditional soft word law for the chosen endpoint is dominated coordinatewise by \(s\) times the word law of \(P_E/s\). Thus its mutual information with \(Y\) is at most \(\log s\) by the scalar relative-entropy chain proof of 5e7f6f0c. In the soft-rank case, project and renormalize the chosen endpoint, removing at most \(\eta\) of the norm squared of the purified state. The half trace distance is at most \(\sqrt\eta\), so 5e7f6f0c's common-part proof for classical conditional entropy adds at most \(2h_2(\sqrt\eta)+2\sqrt\eta\,q\log K\) to the mutual-information bound, irrespective of the cardinality of \(Y\). Here \(K\) is the fixed word alphabet and \(q=\lfloor\kappa n\rfloor\), \(\kappa>0\) small. At multiple dates reveal the date at cost \(\log L\), then apply this same bound conditionally at each date. The normalized left marginal averaged over true dates has one-step defect at most \(2/L\), regardless of the initial marginal. Hence its discrete soft forward word entropy, and that of the stipulated single-date marginal, is \(\ge b_1 q\) by 2af4bb07 (E) for every fixed grid translation of its finite library. Given \(Y\), time and one covering-ball index, the chosen endpoint is in a known ball of radius \(C'\rho^\nu\) where \(\nu\) is its inverse Hölder exponent. Choose the grid by the unconditional endpoint boundary average, and \(\kappa\) small so all predicted iterates through \(q\) stay within its fixed margin. The same Fano estimate as in ef87da9a §1 applies. Choosing \(\eta\) and \(b\) sufficiently small relative to \(b_1\) and the fixed alphabet, and then \(\alpha,a\) small, proves the interface. In particular it applies if the end state's spectrum extends to rank \(N\) but its tail mass beyond \(s\) is \(\le\eta\).

For each date (or in the single-date case), §2 of ef87da9a gives \(1_S\le f\le 1_{S'}\) with \(S'\) at most \(M\) balls of radius \(4\rho\), \(0\le f\le1\), and \(\sum_{l\in\mathbb Z^2}|\widehat f(l)|\le C M\). This last constant is independent of \(M,\rho\) and overlaps. The effect for \(f(V)\) is a positive contraction \(B_f\). It has a Fourier expansion with each term a product of endpoint contractions, one \(A_{l,i}=\sum_x e(\epsilon_i l\cdot h_i(x))G_{x,i}\) for each physical/conjugate POVM; identity on any purification. Thus on the chosen endpoint and all other factors the term is \(A_l\otimes B_l\), \(\|A_l\|,\|B_l\|\le1\). We need no commutation or equalities between the different endpoints' operators, nor any Egorov estimate for a growing winding.

## 2. A trace-stable soft spectral head, without a gap loss in time

Purify \(\Omega\) to a unit vector \(\Psi\) on extra unobserved factors when needed. Fix the selected endpoint in its own quantum representation, conjugating notation for the incoming case. Write \(p=K_D(\sigma)\). The case \(p=0\) is trivial. On this spectrum define, for every \(\lambda>0\),
\[
 g_\lambda(s)=\sqrt{s/(s+\lambda)},\qquad f_\lambda(s)=sg_\lambda(s)^2
    ={s^2\over s+\lambda}=s-\lambda+{\lambda^2\over s+\lambda}.
\]
The unnormalized pure head vector \(\Psi_\lambda=(g_\lambda(\sigma)\otimes I)\Psi\) has marginal exactly \(f_\lambda(\sigma)\). For arbitrary positive matrices \(B,C\), without assuming they commute,
\[
 \|f_\lambda(B)-f_\lambda(C)\|_1\le 2\|B-C\|_1.                      \tag{3}
\]
Indeed the difference is \(B-C+\lambda^2(B+\lambda I)^{-1}(C-B)(C+\lambda I)^{-1}\); both resolvent norms are \(\le1/\lambda\). The estimate is independent of \(\lambda\), dimension and eigenvalue gaps. Thus the normalized head marginal has one-step trace defect \(\le2\epsilon/m_\lambda\), \(m_\lambda=\|\Psi_\lambda\|^2\). No claim that a hard spectral cutoff of \(\sigma\) has such a uniform commutator is made. Along a true trajectory the entire normalized soft-head vector evolves by the very same product unitary, since its filter is covariant and its mass is unchanged; the unobserved purification can stay fixed.

## 3. Multiplicative buffer and coherence from a potentially full-rank tail

Choose a large constant \(J_*\), fixed below by the entropy interface. With \(J=\lceil J_*/p\rceil\), \(L_*=4D/p\), \(B=(C_*(M+1)/p)^4\), put \(L_j=L_* B^j,\ 0\le j\le J\). There is \(j<J\) with total spectral mass \(\sum_{1/L_{j+1}<s\le1/L_j}s\) (multiplicities understood) at most \(1/J\le p/J_*\), since the intervals are disjoint. Let \(t_H=1/L_j,\ t_L=1/L_{j+1}=t_H/B\); split the original vector into its orthogonal endpoint components \(\Psi_H,\Psi_E,\Psi_L\) on \(s>t_H,\ t_L<s\le t_H,\ s\le t_L\), respectively. Then
\[
 \|\Psi_H\|^2\ge p-D/L_*\ge3p/4,\quad
 \|\Psi_E\|^2\le p/J_*,\quad \operatorname{rank}P_H\le1/t_H,\quad
       \rho_L=\operatorname{Tr}_{\rm rest}|\Psi_L\rangle\langle\Psi_L|
                       \preceq t_L I.                                 \tag{4}
\]
The first follows by bounding the omitted part of the top \(D\) eigenvalues by \(D/L_*\), not by an assumption of nearly full spectral capture. For \(\lambda=\sqrt{t_Ht_L}\), high squared attenuation is at most \(B^{-1}\) (that is, \((1-g)^2\le B^{-1}\)), and \(g_\lambda^2\le B^{-1/2}\) on the low tail. Therefore
\[
 m_\lambda\ge {3p\over4(1+B^{-1/2})}\ge p/2,\qquad
 \|\Psi_\lambda-\Psi_H\|^2\le B^{-1}+p/J_*+B^{-1/2},
 \quad {\mathrm{Tr}[(I-P_H) f_\lambda(\sigma)]\over m_\lambda}
             \le {p/J_*+B^{-1/2}\over m_\lambda}.                    \tag{5}
\]
Take \(C_*,J_*\) large so the last fraction is below \(\eta\), and the middle norm squared is at most \(bp/1000\). If \(\epsilon\log N\le c_0p/4\), (3),(5) give the one-step hypothesis for the normalized soft head. If also \((M+1)L_J\le u^\alpha\) (with an extra factor \(L\) on a true time interval), §1 for \(S'\) gives the squared exterior seminorm
\(\|(I-B_f)^{1/2}\Psi_\lambda\|^2\ge b m_\lambda\), or its average version. The very same lower bound up to a fixed factor holds for the **sharp head**, by (5) and the triangle inequality for that seminorm; in the time case use the Hilbert direct sum over dates with uniform weight. In both cases its squared value is at least \(bp/4\).

For the two orthogonal extreme pieces, no such positive lower bound may simply be added without estimating their coherent cross term. Its actual signed control for each Fourier factor is
\[
 \begin{split}
 \big|\langle\Psi_H,(A_l\otimes B_l)\Psi_L\rangle\big|^2
 &\le \|(P_H A_l\otimes B_l)\Psi_L\|^2\\
 &\le \mathrm{Tr}[A_l^*P_H A_l\,\rho_L]\le t_L\operatorname{rank}P_H
 \le B^{-1}.
 \end{split}                                                         \tag{6}
\]
The first uses \(\|\Psi_H\|\le1\); the second \(B_l^*B_l\le I\); the third positivity and Hilbert–Schmidt ideal inequalities. By (3) of ef87da9a, the cross term of \(I-B_f\) has magnitude at most \(CM/\sqrt B\); its identity part is exactly zero. Increase \(C_*\) so this is at most \(bp/64\). The diffuse component itself makes a nonnegative contribution whatever its entanglement. Reintroducing \(\Psi_E\) costs at most \(\sqrt{p/J_*}\) in exterior seminorm, not multiplied by \(M\), before or after averaging in the Hilbert direct sum. Increase \(J_*\) if needed. Since \(1-f\le1-{\bf1}_S\), the actual probability exterior is at least \(c_*p\) for a fixed \(c_*>0\) under the displayed scale and (single-date) stationarity hypotheses. There is no assumption that \(\Psi_H\) and \(\Psi_L\) were physically decohered.

## 4. Checking the uniform rates and implications for actual charge support

For small fixed \(A<\alpha/8\), assume \(D\le u^A\) (or \(D L_0\le u^A\) in the time version). If \(p\le C_1[1+\log(M+1)+\log(1+n)]/n\), the desired conclusion already holds. Otherwise \(\log(1/p)\le\log(1+n)\) for \(n\) large. Then
\[
 \log\big((M+1)L_J\big)
 \le\log D+\log(4/p)+\log(M+1)
     +4(J_*/p+1)\log(C_*(M+1)/p)
 \le \alpha n
\]
by choosing \(C_1\) large relative to fixed \(J_*,C_*,\alpha\); in the time version \(\log L\) is absorbed using \(L\le2L_0\) and the alternative rank budget. Constants allow the fixed-factor radius of \(S'\). Uniformity as \(M\) grows is therefore explicit. If the single-date trace hypothesis fails, \(p\le C\epsilon\log N\) already. Otherwise §3 gives \(p\le\delta/c_*\), proving (1). For arbitrary \(T\ge L_0\), partition into blocks of lengths in \([L_0,2L_0]\), e.g. by absorbing the remainder into the last complete block. Each has the same \(p\) and soft-head mass/spectrum, so the weighted average gives the same rate on the entire interval with arbitrary starting date. This is not a time-to-Cesàro assumption.

For ordinary **raw total Weyl chord** geometry on the equal-copy balanced vectorization, the exact independent-per-pair coherent-ambiguity convolution of TRACE1806 (11) applies (by iteration for any fixed \(d\), and by linearity to mixed states). Each centered Gaussian ambiguity has squared unit-torus second moment \(O(1/N)\). At fixed \(d\), enlarge the ordinary chord library by \(n/\sqrt N\) (using the \(\rho\) above): Chebyshev and the torus triangle give at most \(C_d/n^2\) added failure. The resulting \(\rho'\le(1+n)\rho\) obeys \(\log(1/\rho')\ge n-\log(1+n)\ge n/2\) for \(a\) small, and decreasing \(A\) once ensures the enlarged-rank hypothesis (including \(L_0\) when relevant). Apply (1) at \(h_i=\mathrm{id}\); its bound thus holds with the raw chord error \(\delta\) as well, after changing constants, uniformly through Planck resolution.

For each endpoint an arbitrary \(D\)-dimensional projector has weight at most \(K_D(\sigma)\). Therefore any union of finitely many single-endpoint events ("at least one of these Floquet labels occurs on the corresponding leg") is bounded by the sum of the right-hand sides of (1). In degree two this can treat entire coordinate **stars**, each encompassing order \(N^3\) ordered tuples, including fully distinct nonstationary signatures and stationary tuples with the prescribed index. No restriction on the other three Floquet labels or the coherent amplitudes is needed. Conversely, if a true microscopic-band state has fixed positive mass on these stars, it has fixed geometric exterior once the entropy/scale errors vanish. For a dictionary of \(k\) nonzero degree-\(d\) signatures every tuple in it must use at least one of at most \(dk\) forced outgoing labels, giving a corresponding corollary. At \(h_i=\mathrm{id}\) the normalized identity or permutation can have zero raw total-label exterior but has all single-endpoint marginals exactly \(I/N\), as required. The result is a correlation between spatial concentration and quantum marginal delocalization, not a proof of spectral rigidity or Sine statistics. In particular full-rank, high-entanglement stationary and nonstationary carriers remain possible. TRACE1806 gives near-maximal endpoint flatness under a distinct set of long *monitored* survival hypotheses; here no survival assumption or repeated physical measurements are needed.
