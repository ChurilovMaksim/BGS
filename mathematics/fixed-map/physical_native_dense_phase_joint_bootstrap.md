# The unrestricted matrix-only exponent: reconstructing both unknown orbits by bootstrap

**BGS-TRACE-638**. Independently reviewed analytic source.

12 December 2026. **Independent working proof for audit**, after [physical_native_dense_phase_joint_reconstruction.md](physical_native_dense_phase_joint_reconstruction.md) (J), [physical_native_dense_phase_sharp_information_exponent.md](physical_native_dense_phase_sharp_information_exponent.md) (F), and global assignment I, III–V, XIV. The observer sees only the binary matrix, not either orbit. This is not an evaluation of the unselected trace sum.

## 1. Statement

Use the exact physical map at \(\tau=10^{-80}\), odd \(N\to\infty\), \(m\asymp N\), the rooted law \(w=|\beta|/Z_m\) and two independent samples \(x,y\). Write \(\mathcal E\) for their complete labelled binary comparison matrix at \(\delta=m^{-\alpha+o(1)}\), \(1/D_1\le\alpha<1/D_{1/2}\). In the notation of F and J, \(g=2G_*-1=1-2d\), \(0<g<G_*<1\), and \(\mathcal J\) is unique reconstruction of the **ordered pair of rooted period-\(m\) points jointly** from \(\mathcal E\) alone, among all physical roots. We claim
\[
 \boxed{
     \Pr(\mathcal J)=\exp[-m^{g+o(1)}].
 }
 \tag{K1}
\]
Consequently, for any fixed \(A>0\), uniformly for all integer pairs \(0<\max(|k|,|l|)\le N^A\),
\[
 \sup_{|G|\le1}
    |\mathbb E[\zeta(x)^k\zeta(y)^l G(\mathcal E)]|
                     =\exp[-m^{g+o(1)}].
 \tag{K2}
\]
In particular
\[
 \boxed{
 \sup_{|G|\le1}
    \left|\sum_{x,y}\beta(x)\overline{\beta(y)} G(\mathcal E)\right|
                     =Z_m^2\exp[-m^{g+o(1)}].
 }
 \tag{K3}
\]
The notation is logarithmic in the sense of F; no leading multiplicative constant in the stretched exponential is asserted. The upper bound in (K1) holds since joint uniqueness implies uniqueness of the first root given the matrix and the other root. For (K2) absorb the other phase in that same larger test space and use F (F2) and its extension G (G1), reversing lists when needed. The lower bound follows by aligning phases on uniquely realized matrices. The same conclusion holds for any frequency range \(\log(2+K_m)=m^{o(1)}\) using H (H1) for the upper bound, and for distinct primitive orbits as in J §1.

Thus it remains to prove \(\Pr(\mathcal J)\ge \exp[-m^{g+\epsilon}]\) for arbitrarily small fixed \(\epsilon>0\). The deterministic catalogue of J §2–5 is retained but **not** the list of all heavy centers in J §6. Instead a much smaller initial list calibrates some positions in the random free word. These in turn calibrate others, up to a final threshold near the one in F. We need not arrange successful trials for every desired word: a sparse list of missing words can still be included deterministically. We do not require perfect matching; with that requirement the exponent is \(G_*\) by J.

## 2. Expansion budgets, local scores and word dictionaries

Put \(L=\log m,\ R=\log(1/\delta)\), \(P=p(1/2)\), \(\chi=\chi_{1/2}\), \(D=D_{1/2}=1+2P/\chi\), and write \(t_0=t_\alpha\), so \(D_{t_0}=1/\alpha\), \(1/2<t_0\le1\). For a time interval \(J'\), let
\[
 E(J')=\sum_{i\in J'}(\chi-\phi(x_i)).
\]
Subscripts on \(E\) below refer to this real additive observable, not to the matrix \(\mathcal E\). For any fixed very small \(a>0\) define the nonnegative score
\[
 \mathfrak D(J')=\max_{\text{disjoint subintervals }B_i\subset J'}
                          \sum_i (E(B_i)-aL)
 \tag{K4}
\]
including the empty family. On the \(O(L)\) windows below, an optimizing family can always be taken of **bounded** cardinality depending only on \(a\): discard nonpositive summands, and each remaining interval has length at least \(aL/(1+\|\chi-\phi\|_\infty)\). This score has bounded distortion on a common word by I §1 applied to each interval, and is monotone and superadditive on disjoint subintervals. In particular \(E(J')\le \mathfrak D(J')+aL\). If a central word is flanked by a bounded number of pieces, say at most four, on each of which every subinterval has \(E\le \xi L\), \(4\xi<a\), the total score on the concatenation is at most the central score plus \(4\xi L\). Indeed any profitable interval must meet the center; the disjoint portions added at either end cross each exterior piece at most once. This penalty for *each piece* avoids a growth in the number of permitted intervals when passing from one calibration stage to the next.

For a real parameter \(\lambda\) near the indicated range set
\[
 n_\lambda=\left\lceil \frac{2R+\lambda L}{\chi}\right\rceil,\quad
 v(\lambda)=\alpha D+(P/\chi)\lambda,\quad
 \lambda_*=\frac{\chi}{P}(1-\alpha D)
                    =2\alpha(\chi/\chi_{t_0}-1)>0.
\]
Then \(v(\lambda_*)=1\). For \(0<\lambda\le\lambda_*\) let \(t_\lambda\) be defined by
\[
 \chi_{t_\lambda}=\frac{2\alpha\chi}{2\alpha+\lambda},\qquad
 d(\lambda)=\frac{2\alpha+\lambda}{\chi} I_{t_\lambda},
 \qquad I_t=P-p(t)-(t-1/2)\chi_t .
\]
As \(\lambda\uparrow\lambda_*\), \(t_\lambda\to t_0\) and \(d(\lambda)\to d\) by (F1). All window lengths \(n_\lambda\) used below lie in \((.56L,.58L)\) for large \(m\), by I §1 and the numerical bounds in §3.

Choose large fixed constants \(C_0,C_1,C_2\) as specified below. A centered word at budget \(\lambda\), on dates \([-u,v]\), has \(u+v\le n_\lambda+C_2\) and some extension with each of \(S_u^-\phi,S_v^+\phi\) in
\[
                 [R+C_1,R+C_1+\log6].
\]
Include the central offset as part of the word label. By III (17) with the two endpoints allowed to differ, any two realizations of that word have their central positions within \(\delta/10\), on taking \(C_1\) large. Indeed apply (17) with the qualifying extension and use the triangle inequality. Each word has stationary half-Gibbs probability at least \(c e^{-R-n_\lambda P}=m^{-v(\lambda)+o(1)}\). There are therefore at most \(m^{v(\lambda)+o(1)}\) such words, counting all \(O(L^2)\) endpoint choices. The **full dictionary** at \(\lambda\) consists of these words. Its **regular dictionary** requires in addition that some extension has \(\mathfrak D([-u,v])\le\lambda L\); the separate extension choices affect other realizations only by bounded distortion. Only positive \(\lambda\) will be used for regular dictionaries.

Call a dictionary calibrated if in **each** list every word in it has a copy whose alternative central position is within \(C5^{-D_0}\) of the true position, for every alternative pair realizing the observed matrix; \(D_0=\lceil2L\rceil\) as in J. Copies and their true dates can be fixed before examining the alternative. Calibration of the full seed dictionary will be supplied by the deterministic catalogue, and later dictionaries by either that catalogue or the successful free trials below.

The following are two ways of recovering a date \(i\) from a calibrated dictionary. Consider its adjacent disjoint half intervals
\[
        I^-_\lambda(i)=[i-n_\lambda,i),\qquad
        I^+_\lambda(i)=[i,i+n_\lambda).
\]
It suffices that **one** of the two halves \(I\) satisfy
\[
 \begin{cases}
       E(I)\le\lambda L, &\text{for the calibrated full dictionary},\\
       \mathfrak D(I)\le(\lambda-a)L,&\text{for the calibrated regular dictionary}.
 \end{cases}
 \tag{K5}
\]
In either case every alternative at date \(i\) is within \(r_*/4\) of its true position. To see it, suppose the positive interval works. At \(j=i+T_+(x_i;R)-C_0\), take the centered word whose two stopping times have threshold \(R+C_1\). The backward endpoint is within \(O(1)\) of \(i\) by positivity, bounded overshoot and fixed \(C_0,C_1\). The forward endpoint is at most \(i+n_\lambda+O(1)\), because (K5) implies \(S_{n_\lambda}^+\phi(x_i)\ge 2R\). Thus the total length condition holds for \(C_2\) large, and in the regular case the score is \(\le(\lambda-a)L+O(1)\le\lambda L\). This word is in the dictionary. Its calibrated copy on the other list gives a hit at \(j\); the alternative position at \(j\) is within \(2\delta\) of the true one by calibration and the diameter condition. Propagate to \(i\) by the first-exit argument F §2 in reverse time with \(C_0\) large (the same choice works in both directions). The backward half is identical with the roles reversed. This argument concerns any actual orbit, whether or not its central word was a successful trial. If (K5) recovers every date within \(D_0\) of a designated center, the two-cone bound of I §1 recovers that center to \(O(5^{-D_0})\), making it a calibrated copy.


## 3. Choice of seed and stages

The following use of a denser seed near the endpoint is based on the independent observation in **bgs_20261212_dense_phase_bootstrap_seed.md**. We do not need the sign of a third cumulant. Write
\[
 V=\Sigma_B^2\tau^2=
       \frac{62677248488}{32000000}\pi^2\tau^2,\qquad U=t_0-1/2.
\]
On \([.49,1]\), \(|p''(t)/V-1|<10^{-20}\) by E §1: the same centered norm estimates hold on \(|z-t|\le1/4\) for these \(t\), since \(|z|\le1.25\). The absolute error \(2.1\cdot10^{-183}\) suffices. Hence \(\chi-\chi_{t_0}\) and \(2I_{t_0}\) are \(U V\) and \(U^2 V\), respectively, up to relative errors \(<10^{-20}\), by integrating \(p''(s)\) and \(2(s-1/2)p''(s)\). As
\[
 1-\alpha D=\frac{2\alpha}{\chi_{t_0}}\frac P\chi
                       (\chi-\chi_{t_0}),\qquad
 \frac{2d}{1-\alpha D}=\frac{\chi}{P}
                     \frac{2 I_{t_0}}{\chi-\chi_{t_0}},
\]
and \(P/\chi\) is within \(10^{-55}\) of \(1/2\), I §1 yields
\[
 .28UV<1-\alpha D<.29UV,\qquad
 \left|\frac{2d}{1-\alpha D}-2U\right|<10^{-10}U .
 \tag{K6}
\]
All \(n_\lambda\) in §§2–7 now have the asserted lengths by I §1 and \(R/L\to\alpha\).

Fix \(0<\epsilon<d/10\) and choose \(0.9\lambda_*<\lambda_f<\lambda_*\) so close to the latter that \(2d_f=2d(\lambda_f)>2d-\epsilon/10\). We will use finite levels \(0<\lambda_1<\cdots<\lambda_J=\lambda_f\) with \(\lambda_j\le1.5\lambda_{j-1}\) for \(j\ge2\). These are **regular** dictionaries. In addition, start from a **full** seed dictionary at a parameter \(\lambda_s\) chosen as follows:

* If \(U\le .4\), (K6) gives \(\alpha D<g\). Take \(\lambda_1>0\) so small that \(\lambda_s=.8\lambda_1\) satisfies \(v(\lambda_s)<g\). Use the ordinary trials at every level.
* If \(U>.4\), then \(1-\alpha D>.11V,\ \alpha D-g<10^{-9}V,\ \lambda_*>.2V\). Take \(\lambda_s=-.001V\), so again \(v(\lambda_s)<g\). Use \(0<\lambda_1<10^{-5}V\) and the strong trials below at the first level only. In particular \(v(\lambda_1)+.001V<1\).

In both cases choose \(\lambda_1<\lambda_f\), and a finite intermediate sequence as required. Include the seed in the deterministic catalogue, of total cost \(m^{v(\lambda_s)+o(1)}\) or less for this part even after the logarithmic overhead in J. Choose \(a>0\) so small and then \(0<\xi<\min(a/10,10^{-6}V)\) so small that
\[
 \lambda_j+4\xi<2(\lambda_{\rm prev}-a)
 \quad\text{for every level whose predecessor is positive},\qquad
 \lambda_f+4\xi<2(\lambda_f-a).
 \tag{K7}
\]
Here the predecessor of level 1 is the seed; in the strong case also impose \(a<10^{-6}V\). All constants in the proof, including the number of stages, are fixed before taking \(m\) large.

## 4. The only global avoidance constraint

Take a free word of length \(m-M_{\rm cat}\sim m\) from the stationary symbolic Gibbs law \(\nu=\nu_{1/2}\), where \(M_{\rm cat}\) will be fixed in §7. For each \(i\) at which both final halves \(I^\pm_{\lambda_f}(i)\) lie inside the free word forbid the following event \(A_i\) on the union of those two halves: **some extension** of the word there has both scores strictly greater than \((\lambda_f-a)L\). Put \(p_A=\nu(A_i)\). We claim
\[
 p_A\le m^{-2d_f+o(1)},\qquad
 \nu(\Omega)\ \ge\ \exp[-m^{1-2d_f+o(1)}],
       \quad \Omega=\bigcap_i A_i^c .
 \tag{K8}
\]

For one half there must exist a nonempty union of a bounded number of disjoint pieces with total \(E\ge\lambda_f L-O(1)\) on the actual realization. This follows from the fee \(aL\) for *each* selected interval and bounded distortion. For fixed disjoint pieces of total length \(\le n_{\lambda_f}\), their exponential moment for \(s=t_{\lambda_f}-1/2>0\) is bounded by
\[
 C\exp[n_{\lambda_f}\mathcal P(s)],\qquad
 \mathcal P(s)=p(1/2+s)-P+s\chi\ge0.
\]
Indeed the corresponding single-word sum is bounded by the Gibbs comparison at tilt \(1/2+s\). Multiple disjoint word sums have a product upper bound times a constant by ordinary Gibbs estimates, summing over intervening gap words, also for adjacent pieces. There are \(L^{O(1)}\) choices. Thus the bound for a single half is at most
\[
 m^{-s\lambda_f+(2\alpha+\lambda_f)\mathcal P(s)/\chi+o(1)}
       =m^{-d_f+o(1)}
\]
by the defining relation for \(t_{\lambda_f}\). Applying the same moment bound to the union of both halves gives the first assertion of (K8), since their pieces are disjoint.

For the second assertion use the stationary-line avoidance induction J §6, F §2. Each \(A_i\) has \(O(L)\) neighbors whose supports either meet it or leave less than the fixed bridge length; given any exterior symbols beyond these bridges its conditional probability is \(\le C p_A\) by ordinary Gibbs comparison and primitivity. Consequently its conditional probability after avoiding any subset of the other events is \(\le 2C p_A\): induct on the number of constraints, keep all nonneighbors in the numerator, and condition on not seeing the neighbors at a denominator cost \(\ge1-O(Lp_A)\) by the induction hypothesis. Multiplying the complement probabilities proves (K8).

We shall also use this consequence: for any event \(B\) on a fixed number of intervals of length \(O(L)\) and any subset \(\mathcal I\) of constraints,
\[
 \nu\big(B\,\big|\,\bigcap_{i\in\mathcal I}A_i^c\big)
                         \ \le\ C\,\nu(B).
 \tag{K9}
\]
Merge intervals leaving fewer than two bridge lengths between them, then remove the \(O(L)\) constraints meeting the enlarged intervals or their fixed bridges. The remaining event is exterior. For exterior conditioning the uniform upper comparison follows by the bounded number of Gibbs concatenations, summing over these fixed bridges for the lower bound of the exterior denominator; a bounded number of mutually separated interior pieces have joint stationary weights comparable to the product as well. The cost for restoring the removed constraints is \(1+O(Lp_A)\) by the induction. Additional symbols outside the free word can always be used at its ends before integrating back out.

## 5. A local trial that calibrates a new word

Fix a regular dictionary word \(W\) at level \(j\), with its center offset. A trial \(T\) at a prescribed inner date consists of \(W\), then on each side an **inner flank** of length \(\lceil6L\rceil\), then on each side an **outer guard** of length \(\lceil6L\rceil\). In the ordinary case impose on each of the four flanking pieces the condition
\[
             |E(B)|\le\xi L\quad\text{for every subinterval }B
\]
for *all* extensions of that piece. In the strong case impose the same condition on the two outer guards but on both inner flanks require
\[
     \left|E(B)+(\chi_{.49}-\chi)|B|\right|\le\xi L
              \quad\text{for every subinterval }B
\]
again for all extensions. Use \(T'\) for the inner event on the word and its two inner flanks. We claim
\[
 \nu(T')\asymp\nu(T)=:p_T,\qquad
 p_T\ge
 \begin{cases}
    m^{-v(\lambda_j)+o(1)}&\text{ordinary},\\
    m^{-v(\lambda_1)-.001V+o(1)}&\text{strong}.
 \end{cases}
 \tag{K10}
\]
In particular the displayed exponents are strictly below 1, uniformly over the finite stages.

Typicality on all subintervals at one of the two equilibrium parameters \(t=.5,.49\) holds with probability \(1-o(1)\) under \(\nu_t\), even at half the indicated tolerance. This follows from the exponential moment estimate of §4 with a small tilt of either sign and mean subtraction: the centered pressure is \(O(s^2)\), hence the probability of deviation \(>\xi L/2\) on any fixed interval of length \(\le7L\) is at most \(C e^{-c_\xi L}\). Sum over \(O(L^2)\) subintervals. Common-word distortion and adding a bounded number of arbitrary connector letters to these typical words are absorbed by the spare tolerance. Under \(\nu\) a tilted inner flank costs at most
\(\exp[(6 I_{.49}+.01\xi)L+O(1)]\) as a reciprocal factor, by comparison of the two Gibbs weights. Here
\[
 .0099V<\chi_{.49}-\chi<.0101V,\qquad I_{.49}<.000051V
\]
by the pressure bound of §3. Thus the two costs together are \(<m^{.001V}\) for large \(m\). For the lower bound sum over the typical flanks, leaving a bounded number of letters at adjoining ends to join the pieces by fixed bridges of the mixing code, and use the centered-word lower bound of §2. The same ordinary guard construction works conditionally at either end of every realization of \(T'\) at bounded cost, using only guard letters to join; this proves comparability in (K10).

Two deterministic and one probabilistic property of a trial will be used:

1. If \(A_i\)'s support meets that of \(T'\), then \(A_i\cap T\) is impossible. Indeed both halves are then contained in the full trial support. Its score on any trial realization is at most \((\lambda_j+4\xi)L+O(1)\) by (K4) and §2, since the regular word has the required score up to \(O(1)\), and the strong flanks have only a **negative** mean contribution. By superadditivity and (K7) this excludes the two bad scores at the final level. Considering some other extension of just the two halves changes either of their scores by \(O(1)\) only.
2. Provided the predecessor dictionary is calibrated, the center of any successful trial is calibrated. Indeed at every date at distance \(\le D_0\) from its center, both predecessor half windows are contained in the word and inner flanks. In the positive-predecessor case, violation of (K5) on both halves would force total score \(>2(\lambda_{\rm prev}-a)L\), also when the predecessor is a full dictionary since \(\mathfrak D(I)\ge E(I)-aL\). This contradicts (K7). In the negative-seed case at least one of the two disjoint halves has \(\ge .26L\) positions in strong flanks: each half has length \(>.56L\), while the entire central word has length \(<.58L\) for large \(m\). On that half
\[
 E(I)\ \le\ (\lambda_1+a+2\xi)L
                  -.26(\chi_{.49}-\chi)L+O(1)
           \ <\ -.001V L=\lambda_s L,
\]
by the bound on a subinterval of the regular word through (K4), and the two strong flank bounds. Thus (K5) applies at every required date also in this case. The last assertion of §2 gives the stated precision.
3. If \(A_i\)'s support is disjoint from that of \(T'\), then
\(\nu(A_i\cap T)\le C p_A p_T\):
drop the outer-guard requirements and use the disjoint-word upper comparison and (K10). In particular this includes overlap with the outer guards; a long-range conditional independence assumption at the touching ends would *not* be justified.

## 6. Most desired words have a trial, even after conditioning on global avoidance

For the fixed word \(W\), choose \(n\asymp m/L\) candidate trial dates, all supports in the free word, with mutual support gaps \(\ge C_3 L\). Here \(C_3\) is a large fixed constant independent of the level. Write \(Z\) for the number of successes and \(M=n p_T\). By (K10), for some fixed \(\kappa>0\), uniformly
\[
                      M\ge m^\kappa .
\]

We use the stationary **relative** mixing estimate on separated word intervals. On two intervals with gap \(b\), their joint law on any word pair has ratio \(1+O(\rho^b)\), \(0<\rho<1\), to its product law, uniformly in the lengths. For completeness pass to the normalized one-sided transfer operator for a future representative of the Hölder potential. After transferring a prefix word cylinder by its own length and dividing by its stationary probability, the density has bounded Hölder norm uniformly: use the bounded variation of the summed potential in a common continuation, the Gibbs bound, and the indicator of admissible continuations (a one-letter condition). The transfer gap applied for \(b\) further iterates gives \(1+O(\rho^b)\) in sup norm. Integrating over the suffix gives the assertion, with no inverse suffix probability loss. The one-sided marginals cover all finite two-sided word intervals by stationarity. Iteration and positive summation prove the corresponding estimate on a fixed number of intervals, also for arbitrary events on two groups of those intervals by comparing both the joint law and the two group laws to products of interval atoms. In particular a gap \(\ge C_3 L/4\) suffices for relative error \(O(m^{-3})\) if \(C_3\) is large.

For any fixed \(r\ge1\) and distinct \(r\) chosen trial dates, let \(B\) be their simultaneous success. We claim uniformly
\[
                   \nu(B\mid\Omega)
                = p_T^r(1+O_r(m^{-2d_f+o(1)})).
 \tag{K11}
\]
Unconditionally \(\nu(B)=p_T^r(1+O_r(m^{-3}))\). Remove all \(O_r(L)\) constraints whose supports come within \(C_3L/4\) of one of the chosen trial supports; denote the avoidance of the remaining constraints by \(\Omega_{\rm far}\). It is measurable on at most \(r+1\) word intervals separated from the trials by the indicated gaps. Thus \(\nu(B\mid\Omega_{\rm far})=\nu(B)(1+O_r(m^{-3}))\) by the relative estimate even if \(\Omega_{\rm far}\) itself has very small probability. The conditional avoidance probability of the removed constraints is \(\ge1-O_r(Lp_A)\) by §4. To bound the numerator loss from their restoration use (K9):
\[
  \nu(B\cap A_i\mid\Omega_{\rm far})\le C_r\nu(B\cap A_i)
                                         \le C'_r p_A \nu(B).
\]
The second estimate follows from §5 properties 1 and 3, dropping the guards of any overlapping trial, and disjoint-word Gibbs upper bounds for the rest. An \(A_i\) can intersect at most one of the separated trials. Summing over the removed constraints proves (K11) via (K8).

For each fixed positive integer \(k\), compare the conditional centered moment at \(M\) to the same moment of \(n\) independent Bernoulli variables of parameter \(p_T\). Expanding each raw moment up to order \(2k\) and grouping equal indices, (K11) gives an error \(O_k(m^{-2d_f+o(1)})\) times the corresponding nonnegative independent raw moment. The latter at order \(j\ge1\) is \(O_k(M^j)\) since \(M\ge1\). The independent *centered* moment is \(O_k(M^k)\), since all indices in a surviving centered product must occur at least twice, and each distinct index contributes at most \(2p_T\). Thus
\[
 \mathbb E[(Z-M)^{2k}\mid\Omega]
       \le C_k M^k+ M^{2k}m^{-2d_f+o(1)} .
\]
Choose fixed \(k\) with \(k\kappa>2d_f\). The preceding inequality yields
\[
                       \nu(Z=0\mid\Omega)\le m^{-2d_f+o(1)} .
 \tag{K12}
\]
The number of moments used may depend on \(\alpha,\epsilon\), but not on \(m\). Neither independence conditional on global avoidance nor a total-variation estimate on all trial dates has been assumed.

## 7. Completion by a sparse deterministic list

Fix \(M_{\rm cat}=\lceil m^{g+\epsilon/2}\rceil\) in §4. Use a candidate grid as in §6 separately for each word in every regular dictionary. No separation between grids for different words is required. Call a labelled word missing if it has no successful trial on its own grid. The total number of labelled words over all the regular levels is \(\le m^{v(\lambda_f)+o(1)}\le m^{1+o(1)}\). By (K12) the conditional expected number of missing words is \(\le m^{1-2d_f+o(1)}\). With conditional probability tending to one their number is \(\le m^{g+\epsilon/4}\) by Markov's inequality and §3.

Among the avoiding free words satisfying this last bound, pigeonhole both the missing **subset** and the initial and terminal strings of length \(4D_0+1\), obtaining a common prescription at cost
\[
                     \exp[O(m^{g+\epsilon/4}\log m)]
\]
as a reciprocal factor. This uses only polynomially many possible labels and \(O(L)\) end letters. Together with (K8) the remaining stationary mass is at least \(\exp[-m^{g+\epsilon/3}]\) for large \(m\).

Build the common catalogue of J §§2–5, replacing the later heavy-cell part by copies of all full seed words and all words of the chosen missing subset. Insert each such word by fixing any extension to a centered interval of radius \(D_0\); this is possible by the word length bound. Use all the required contiguous subwords, fixed connectors, constant pads and templates for both end strings as in J. The cost fits \(M_{\rm cat}\) by \(v(\lambda_s)<g\), the missing subset bound and the \(O(m^{.566})\) and \(O(m^{.4})\) base template counts of J, even with all logarithmic overhead. Fill unused positions with extra constant padding. Use the same catalogue and same connector positions for every retained free word. This creates labelled periodic codes. As in J §6, the passage to physical roots costs a multiplicative \(e^{-O(M_{\rm cat})}\) and an exponentially small additive deletion of ambiguous codes. Denote the resulting set of actual roots by \(\mathcal Q\); for large \(m\)
\[
                         w(\mathcal Q)^2\ge \exp[-m^{g+\epsilon}].
 \tag{K13}
\]

For **every** \(x,y\in\mathcal Q\), any alternative pair realizing the same matrix is pinned to the true positions at all catalogue dates, and at the first and last \(D_0\) free dates, to \(o(1)\) by J §§3–5. Each designated centered radius-\(D_0\) copy in the catalogue is pinned to \(O(5^{-D_0})\) by the two-cone bound. In particular the seed dictionary is calibrated. Inductively every word in the next regular dictionary has a calibrated copy in each list: either it was inserted as a missing word, or it has a successful trial whose calibration is forced by §5 property 2. All trial requirements were events on the free word alone, valid independent of the periodic completion. After the last stage, avoidance of the \(A_i\) forces (K5) at each date whose two final half windows are contained in the free word. All other free dates lie within \(D_0\) of an end, and are already pinned. Consequently both alternative roots remain within \(r_*\) of their respective true roots for every integer date by periodicity, and must agree by expansivity. No constraint was placed on the codes or layouts of the alternatives.

This proves (K1) by (K13) and arbitrary small \(\epsilon\). The upper and lower arguments of §1 then give (K2)–(K3). In particular full support is a genuinely more costly experiment, with exponent \(G_*>g\); the unrestricted construction does not require support at every date. The result quantifies what a completely unrestricted matrix-dependent choice of sector phases can recover, **not** the signed sum with a fixed unit mask.
