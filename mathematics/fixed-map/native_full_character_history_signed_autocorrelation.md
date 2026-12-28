# Exact signed autocorrelation of complete character histories, and unavoidable dense coherent cancellation

**Registry:** BGS-TRACE-2057. Scoped mathematical and finite verification; integrated exact-head checks remain required.

**TRACE-2057 candidate.** Use the actual fixed pinned unitary $U_N=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, on odd dimensions in the exact-character gap theorem TRACE-2049. Fix $k\ge1$. Let $\mathcal H_{N,k}=(\operatorname{End}\mathbb C^N)^{\otimes k}$ with the normalized Hilbert--Schmidt scalar product, $Q_k=(\operatorname{Ad}U_N)^{\otimes k}$, and $P_w^{(k)}$ its orthogonal exact total Weyl-character projections for the common balanced Weyl translation. The space dimension is $N^{2k}$ and the character group is $G_N=(\mathbb Z/N)^2$.

For a complete closed character calendar $\gamma=(w_0,\ldots,w_{m-1})\in G_N^m$, set
$$
 f_m(\gamma)=\operatorname{Tr}\big(P^{(k)}_{w_0}Q_k
            P^{(k)}_{w_1}Q_k\cdots P^{(k)}_{w_{m-1}}Q_k\big).
$$
All traces here are ordinary, not normalized. For an arbitrary offset calendar $d\in G_N^m$ define the **signed cross-history sum**
$$
 C_m(d)=\sum_{\gamma\in G_N^m}f_m(\gamma)\overline{f_m(\gamma+d)} .    \tag{1}
$$
This carries the exact native phases and already sums over *all* starting calendars, potentially exponentially many. It is not a sum of the absolute block entries. Write $\theta_s<1$ for the uniform gap of TRACE-2049 at fixed degree $s$. For all sufficiently large odd $N$, every integer $m\ge1$, and every calendar $d$,
$$
 \boxed{\quad
   \left|C_m(d)-{\bf1}_{d=0}(2k)!\right|
                 \le N^{4k-2}\theta_{2k}^{\,m}.
       \quad}                                                     \tag{2}
$$
In particular for arbitrary complex weights $b(d)$ on the calendar group, with no regularity or factorization assumption,
$$
 \left|\sum_d b(d)C_m(d)-(2k)!\,b(0)\right|
                  \le N^{4k-2}\theta_{2k}^{\,m}\sum_d |b(d)|.          \tag{3}
$$
At $m\asymp N$ this controls every complex library of offset calendars whose total absolute weight is at most $e^{cm}$, for any fixed $c<-\log\theta_{2k}$. One such calendar is not a specification of one individual rooted trajectory: a complete correlated sum is evaluated in (2). The bound is uniform over the chosen offsets and weights.

**Dense signed cancellation is unavoidable, not just a counting difficulty.** At any $m=m_N$ with $m_N/\log N\to\infty$ the complete family has
$$
 \begin{split}
 \sum_{d\in G_N^m}|C_m(d)|^2&=(4k)!+o(1),\\
 \sum_{d\ne0}|C_m(d)|^2&=(4k)!-((2k)!)^2+o(1)=:\sigma_k+o(1),
                      \qquad \sigma_k>0 .
 \end{split}                                                     \tag{4}
$$
Combining this with (2) gives, for large $N$,
$$
 \begin{split}
 \sum_{d\ne0}|C_m(d)| &\ge \frac{\sigma_k}{2}\,N^{-(4k-2)}\theta_{2k}^{-m},\\
 \#\{d\ne0:C_m(d)\ne0\}
              &\ge \frac{\sigma_k}{2}\,N^{-2(4k-2)}\theta_{2k}^{-2m}.
 \end{split}                                                     \tag{5}
$$
But the exact native coherent sum satisfies
$$
 \sum_d C_m(d)=|\operatorname{Tr}Q_k^m|^2
                         =|\operatorname{Tr}U_N^m|^{4k}\le N^{4k}. \tag{6}
$$
The relative residual of the complete nonzero-offset signed sum to its own full absolute mass is therefore at most $C_kN^{8k-2}\theta_{2k}^m$, tending to zero. This proves an exponential necessity of coherent cancellation for actual signed history autocorrelations; it does not calculate the remaining polynomial-size value in (6). In particular neither deleting all nonzero calendars using (2) alone nor replacing them with independent signs can evaluate the native canonical second moment.

## 1. Exact tensor trace, invariant dimension and all-clock estimate

On the matrix-pair space the antiunitary $X\mapsto X^*$ commutes with $\operatorname{Ad}U_N$ and changes every Weyl-character label to its negative. On the $k$-fold tensor product take the tensor of these antiunitaries, an antilinear well-defined map on the complex tensor product since each factor is antilinear. Denote it by $J_k$. We have
$$
 J_k Q_k J_k^{-1}=Q_k,\qquad
 J_k P_w^{(k)}J_k^{-1}=P_{-w}^{(k)},\qquad f_m(-\gamma)=\overline{f_m(\gamma)}.
$$
The last relation is conjugation of the trace under an antiunitary, with the original order of factors unchanged. No linear partial conjugation of just one tensor factor has been used.

Under the natural reordering $Q_k\otimes Q_k=Q_{2k}$, the exact collective projection satisfies
$$
           P_c^{(2k)}=\sum_{v\in G_N} P_v^{(k)}\otimes P_{c-v}^{(k)}.
$$
Expand this at each date. It follows directly that
$$
 C_m(d)=\operatorname{Tr}\big(P_{-d_0}^{(2k)}Q_{2k}
           P_{-d_1}^{(2k)}Q_{2k}\cdots P_{-d_{m-1}}^{(2k)}Q_{2k}\big).
                                                                  \tag{7}
$$
Indeed the second factor has calendar $-\gamma-d$, so the product of its trace and the first is exactly (1). The sign of $d$ is immaterial for the estimate, but (7) fixes it for the present Fourier convention.

The permutation invariant space $\mathcal I_{N,2k}$ has dimension $(2k)!$ for $N\ge2k$: write a basis coefficient with pairwise distinct outgoing labels and incoming labels according to one specified matching. Only the matching vector for that permutation has a nonzero coefficient at that choice. Hence all matching tensors are linearly independent; no Gram inverse estimate is needed. The unitary $Q_{2k}$ is the identity on this space and its character is exactly zero. Therefore the trace of (7) on it is $(2k)!$ if every $d_j=0$, and otherwise zero. Its orthogonal complement is reducing for every operator in (7). In the trace on this complement insert the first projection once more at the end, using cyclic trace and idempotence; the resulting closed product consists of $m$ exact character blocks. Its norm is at most $\theta_{2k}^m$ by TRACE-2049. The rank of a single total character of $2k$ Weyl factors is exactly $N^{4k-2}$: choose the first $2k-1$ two-dimensional Weyl labels arbitrarily and the last is fixed by their total. Thus the complement trace has modulus at most $N^{4k-2}\theta_{2k}^m$. This proves (2) and (3), including $m=1$.

For example, every set of calendars obeying a prescribed bare linear offset recurrence $d_{j+1}=Td_j$ except at most $J$ exceptional dates has cardinality at most
$$
             N^2\sum_{r=0}^J \binom mr (N^2)^r .
$$
Here ignoring cyclic closure is an upper bound. For $m\asymp N$ and $J=o(m/\log N)$ this is $e^{o(m)}$, and for $J\le c_1m/\log N$ with sufficiently small fixed $c_1>0$ its exponential rate is smaller than $-\log\theta_{2k}$. Formula (3) therefore controls even these complete offset-history libraries with bounded weights. The corresponding diagonal in the original calendar need not be a sparse set of microscopic root paths.

## 2. Parseval forces exponentially many individually small coherent correlations

Write the unnormalized finite Fourier transform on the calendar group as
$$
 \widehat f_m(v)=\sum_{\gamma} f_m(\gamma)
          e_N\!\left(\sum_{j=0}^{m-1}v_j\cdot w_j\right).
$$
The character-pairing convention may insert one fixed invertible symplectic relabel of $v_j$ in the following formula. Since the exact shift phase on collective Weyl character $w$ is implemented by an actual Weyl translation,
$$
 \widehat f_m(v)=\operatorname{Tr}\Big[
 \prod_{j=0}^{m-1}D_{v_j}^{\otimes k} Q_k\Big]
   = |\operatorname{Tr}(W_{v_0}U_N\cdots W_{v_{m-1}}U_N)|^{2k}.
                                                                  \tag{8}
$$
The norm-preserving scalar phase of individual Weyls cancels in the balanced adjoint product, and so cannot change the last expression. Formula (8) follows just by inserting the commuting spectral projectors in the unitary translations; it does not change $U_N$ or approximate its trace.

Autocorrelation (1) is the inverse finite Fourier coefficient of $|\widehat f_m(v)|^2$ with the consistent sign of $d$. Finite Parseval with **uniform probability** on $v\in G_N^m$ gives
$$
 \sum_d|C_m(d)|^2=\mathbb E_v|\widehat f_m(v)|^4
            =\mathbb E_v|\operatorname{Tr}(W_{v_0}U_N\cdots
                                  W_{v_{m-1}}U_N)|^{8k}.           \tag{9}
$$
The independent uniform marks in this equality are only an exact Fourier identity for the full calendar correlation, not an ensemble approximation of the passive pin. At balanced degree $4k$, averaging each independent Weyl factor gives exactly $P_0^{(4k)}$. Thus the right side is the ordinary trace of $(P_0^{(4k)}Q_{4k})^m$. Inserting the terminal projection on the trace, the same invariant/complement calculation as above gives the finite estimate
$$
 \left|\sum_d|C_m(d)|^2-(4k)!\right|\le N^{8k-2}\theta_{4k}^{\,m}.
                                                                  \tag{10}
$$
At $m/\log N\to\infty$, (2) and (10) imply (4). The elementary inequalities $\sum |x|^2\le\|x\|_\infty\sum|x|$ and $\sum|x|^2\le\|x\|_\infty^2\#\operatorname{supp}x$, applied to the nonzero calendars, now yield (5). Summing (1) over $d$ gives $|\sum_\gamma f_m(\gamma)|^2=|\operatorname{Tr}Q_k^m|^2$ by finite completeness of the exact projections, proving (6) and its relative-cancellation bound. The exponential lower bound on the actual absolute correlation sum should be distinguished from previous purely combinatorial obstacles to triangle-summing phase masks: it concerns the genuine native signed amplitudes after all sums within each exact offset class.

## 3. Application and limitation for the actual proper-period difference seam

The actual proper-period W6 displacement fold TRACE-1972 Eq. (6) and TRACE-1974 use, for $k=2$ in that fold notation, the dimension-$N^4$ two-copy adjoint operator with swap seam $S^{-1}=S$. Its broad difference masks retain $\beta-\alpha\in d_j+\mathcal G$, where $d_j$ is the exact moving center, $\mathcal G$ is the actual radius-$4096\tau N$ adapted aperture, and the final difference changes sign under the swap. Use the **mixed** character-gap theorem TRACE-2052 with tape multiplicities $(1,1)$, not a purported linear conjugation of only one adjoint copy. Its invariant complement excludes exactly the scalar $I\otimes I$.

Let $P_w^\pm$ be its full two-dimensional signed-character projection, with sign chosen as $\beta-\alpha$. For a fixed complete exact difference calendar $(w_0,\ldots,w_h)$ consider the actual closed signed contribution
$$
 L_h(w)=\operatorname{Tr}\!\left(S^{-1}P^\pm_{w_h}Q^{\otimes2}
                   P^\pm_{w_{h-1}}\cdots Q^{\otimes2}P^\pm_{w_0}\right).
$$
If $w_h\ne-w_0$, the trace is zero since swap reverses the signed character. Otherwise the scalar contribution is one precisely for the all-zero calendar. The product on the scalar complement has norm at most $\theta_{1,1}^{\,h}$ by TRACE-2052, and the trace rank is at most $N^2$ (one exact difference of two Weyl labels), because one may restrict its input to the initial character. The seam is unitary and preserves the scalar complement, even though it exchanges the mixed signs. Therefore for arbitrary complex weights on the actual exact-calendar refinement of the full physical masks, over all centers,
$$
 \left|\sum_{z,w}b_z(w)L_h(w)-b_{0}(0)\right|
      \le N^2\theta_{1,1}^{\,h}\sum_{z,w}|b_z(w)|                 \tag{11}
$$
when the zero calendar is included with its stated weight only at the zero center. Indeed if all difference labels vanish at a compatible center $z$, all centered integer lifts of $-T^jz$ lie inside $\mathcal G$. By the same small-aperture no-wrap inequality of TRACE-1972, their recurrence is exactly multiplication by $T$. The seam gives its final value equal to minus its initial one. Since the real eigenvalues of $T^h$ are positive and distinct from $-1$, the initial lift is zero and hence $z=0$. This proof is for the $k=2$ physical fold and all clocks where its exact cut/lift error is already available. If weights are also applied to cut errors rather than to the true-operator traces, their amplification must be accounted for separately; the original cut error concerns the complete native broad fold. No unproved cancellation of such errors across arbitrary chosen refinements is used in (11).

The raw broad projector expansion itself is **not** known to have the small absolute weight required by (11). It is a product of sums of exact character projections with coefficient one, and $\#\mathcal G\asymp_\tau N^2$, even at the literal tiny but fixed $\tau$. The complete calendar weight is therefore enormous. Even imposing only the necessary geometric difference-innovation bound and the antiperiodic endpoint relation does not force low calendar entropy. For example in the zero-center geometric lift recurrence (TRACE-1972 Eq. (3)) choose the $h$ adapted differences independently from a fixed sufficiently small constant multiple of the box of size $s_N=\lceil64\tau N\rceil$; close with the opposite initial difference. Then every interdate required innovation $r_{j+1}-Tr_j$ (including the seam) is bounded by the stated necessary cutoff bound, since $T$ has fixed operator norm and the inner constant may be chosen so $(1+\|T\|_*)\max|r_j|_*\le s_N/10$. Every such lift stays in the sufficient aperture. This gives at least $(c_\tau N^2)^h$ distinct geometrically feasible difference sequences for large $N$. This counting assertion concerns only necessary difference constraints: it does not claim each sequence has a nonzero quantum amplitude, nor that hidden full-path or winding relations are unnecessary. It shows why the geometric constraints alone cannot provide the required $e^{ch}$ absolute weight.

The separate Fourier-Wiener plateau obstruction TRACE-1983 remains relevant but must be used carefully with the new uniform gap. Fourier-expanding a smooth difference plateau in phase multipliers and expanding it as a sum of exact character projections are different operations. The exact character-block estimates (2) and (11) do not apply to a deterministic unitary phase multiplier in place of a projection. TRACE-1983 proves a fixed positive Wiener margin for an admissible plateau; its divergence conclusion for a former $e^{-c h/\log^2N}$ bound cannot simply be substituted for an unknown fixed $\theta_{1,1}$, or used to assert the actual broad norm is one. Presently neither that Fourier margin nor the physical broad difference support supplies a valid absolute-weight expansion into the exact offset correlations with rate below the available uniform gap. A genuinely signed treatment of dense offsets, or a new structured factorization of the physical masks, is needed. Formula (5) additionally proves that exponential absolute correlation mass is an actual phenomenon for the complete signed histories, not just a worst-case bound on their possible number.

**Predecessors and scope.** TRACE-1932 and TRACE-1939 established balanced Haar-moment mixing for marked experiments and exact affine calendars, with logarithmic losses; they did not give the present full two-dimensional offset autocorrelation and actual exponential absolute-mass consequence. The independent full Weyl mark experiment in (9) is a Fourier calibration only. TRACE-1972/1974 give the exact physical cyclic difference seam, TRACE-1983 its distinct plateau obstacle, and TRACE-2041 the qualitative logarithmic mixed-sign loss. Equation (11) is a direct long-clock corollary of the new mixed-sign uniform gap TRACE-2052 on exact-calendar refinements, not a broad cutoff replacement. The new conclusions (1)--(10) keep complete signed within-class sums and establish the exponentially distributed coherence and its small **relative** residual. Neither the absolute value of the remaining residual nor the broad physical near/complement class, actual scalar $V_N\to8/3$, weak Sine$_2$, or the unpowered fixed-map BGS conjecture is evaluated.

## 4. Direct single-body signed transfer for the original canonical scalar

The new one-axis fixed-character gap TRACE-2053 yields a stronger application directly to the original single-body trace, not to an adjoint trace squared. Let $Z$ be the original primitive scalar modulation of TRACE-1967/2053, which has simple full $N$-th-root eigenvalues. Write $E_j$ for its actual rank-one eigenprojections labeled by those roots, $j\in\mathbb Z/N$. An overall scalar phase of $Z$, if present in a convention, cancels in every balanced use below.

For $\gamma\in(\mathbb Z/N)^m$ set the actual single-body closed path amplitude and signed autocorrelation
$$
 \begin{split}
 f^{\rm sb}_m(\gamma)&=\operatorname{Tr}(E_{\gamma_0}U_N
           E_{\gamma_1}U_N\cdots E_{\gamma_{m-1}}U_N),\\
 C^{\rm sb}_m(d)&=\sum_{\gamma}f^{\rm sb}_m(\gamma)
                          \overline{f^{\rm sb}_m(\gamma+d)} .
 \end{split}                                                     \tag{12}
$$
In the eigenbasis of $Z$ the first amplitude is the closed product of the selected actual $U_N$ matrix entries; the rank-one projector formula makes it independent of the arbitrary phases of that basis. These are physical one-body matrix path histories at the true pin. In particular
$$
           \sum_d C^{\rm sb}_m(d)=|\operatorname{Tr}U_N^m|^2
                                                                  \tag{13}
$$
exactly, so the complete signed sum of (12) is now the actual scalar pair test, not a higher power of it.

For the degree-one balanced representation $U_N\otimes\bar U_N$ the exact one-axis character projections are
$$
            P^{(e)}_c=\sum_j E_j\otimes\overline{E_{j-c}}.
$$
This follows by taking the eigencharacters of $Z\otimes\bar Z$: that character is the difference of the two rank-one phase labels. Tensor expansion of the two single-body traces in (12) consequently gives
$$
 C^{\rm sb}_m(d)=\operatorname{Tr}\big(P^{(e)}_{-d_0}Q_1
             P^{(e)}_{-d_1}Q_1\cdots P^{(e)}_{-d_{m-1}}Q_1\big).
                                                                    \tag{14}
$$
Thus the actual TRACE-2053 degree-one constant $\vartheta_1<1$ yields
$$
 \boxed{\quad |C^{\rm sb}_m(d)-{\bf1}_{d=0}|
                                  \le N\vartheta_1^{\,m},\quad}     \tag{15}
$$
uniformly over every complete calendar. The rank improvement over the ambient $N^2$ trace factor comes from the exact one-axis projection rank $N$ (for each first endpoint label the second is fixed), and closing the product with the first projection gives all $m$ contracted edges. The scalar invariant contribution is one, exclusively at all-zero offset. Consequently for any complex calendar weights $b_{N,m}$,
$$
 \left|\sum_d b_{N,m}(d) C^{\rm sb}_m(d)-b_{N,m}(0)\right|
                  \le N\vartheta_1^{\,m}\sum_d|b_{N,m}(d)| .        \tag{16}
$$

The single-body Fourier transform is $\widehat f_m^{\rm sb}(v)=
\operatorname{Tr}(Z^{v_0}U_N\cdots Z^{v_{m-1}}U_N)$, up to a global scalar phase if the chosen $Z$ eigenvalues had that common factor. Parseval and genuine independent uniform scalar marks, used only as Fourier calibration, give
$$
 \sum_d|C_m^{\rm sb}(d)|^2
   = \mathbb E_v|\widehat f_m^{\rm sb}(v)|^4
   = 2+O(N^3\vartheta_2^{\,m}),                                    \tag{17}
$$
by averaging in balanced degree two, since each independent scalar-mark expectation gives the exact one-axis zero projection followed by $Q_2$. Its rank is $N^3$ (choose three of the four phase labels, the fourth fixed by zero total), and its permutation invariant dimension is two. Thus at every $m\asymp N$ uniformly,
$$
 \sum_{d\ne0}|C^{\rm sb}_m(d)|^2=1+o(1),\qquad
 \sum_{d\ne0}|C^{\rm sb}_m(d)|\ge\frac{1}{2N}\vartheta_1^{-m},\qquad
 \#\{d\ne0:C^{\rm sb}_m(d)\ne0\}\ge\frac{1}{2N^2}\vartheta_1^{-2m}. \tag{18}
$$
The last two inequalities follow by the same sup-norm versus square-energy argument as (5). In particular even for the actual scalar pair sum, the exponentially large absolute mass is not merely an upper bound or a count of formally possible zero contributions: it is a lower bound on the genuine aggregated complex cross-history amplitudes. As $|\operatorname{Tr}U_N^m|^2\le N^2$, their complete nonzero-offset sum is exponentially smaller relative to that absolute mass.

Use the project's literal weight $w(t)=16(1-4|t-3/2|)_+^2$ and let $\mathcal M_N=\{m: w(m/N)>0\}$. Define the canonical positive absolute mass and its signed counterpart at this actual path granularity by
$$
 \mathcal A_N^{\rm sb}=N^{-2}\sum_{m\in\mathcal M_N}w(m/N)
                               \sum_{d\ne0}|C_m^{\rm sb}(d)|,\qquad
 \mathcal S_N^{\rm sb}=N^{-2}\sum_{m\in\mathcal M_N}w(m/N)
                               \sum_{d\ne0}C_m^{\rm sb}(d).
$$
Since $\int w=8/3$, (13) and (15) give the full exact signed pair readout and its diagonal contribution
$$
          \mathcal S_N^{\rm sb}
           =V_N(U_N)-\frac{8}{3N}+o(N^{-1}).                        \tag{19}
$$
Uniformly over all large odd $N$, (18) on the interior band $11/8\le m/N\le13/8$ gives
$$
          \mathcal A_N^{\rm sb}\ge cN^{-2}\vartheta_1^{-11N/8}.
                                                                    \tag{20}
$$
Indeed $w$ is bounded below there, the number of such clocks is proportional to $N$, and the $1/(2N)$ lower bound in (18) is uniform. The original signed canonical energy has the elementary upper bound $V_N\le\sum w(m/N)=O(N)$. Consequently
$$
             |\mathcal S_N^{\rm sb}|/\mathcal A_N^{\rm sb}
                          \le C N^3\vartheta_1^{11N/8}\longrightarrow0 .
                                                                    \tag{21}
$$
This is exponential complete signed cancellation **for the actual scalar Heisenberg band**, relative to its own summed absolute history-correlation mass, not simply for a higher adjoint moment or a hypothetical matrix ensemble. The scalar residue itself is still unknown.

For any weights $b_{N,m}(d)$ with $b_{N,m}(0)=0$ and $\sum_d|b_{N,m}(d)|\le e^{cm}$, $c<-\log\vartheta_1$, summing (16) gives the absolute selected-library canonical bound
$$
 \left|N^{-2}\sum_{m\in\mathcal M_N} w(m/N)
                   \sum_d b_{N,m}(d) C_m^{\rm sb}(d)\right|
          \le C\exp[-(5/4)(-\log\vartheta_1-c)N].
                                                                    \tag{22}
$$
Thus every such exact offset library is negligible even if it reconstructs all initial path calendars at each chosen offset. The full dense family in (19) is not in this class. In particular the $d=0$ term here has normalized contribution $8/(3N)$, not the value 4 of the geometric linear same-orbit sector or the value $8/3$ of the target plateau. One must not identify different decompositions of the physical signed sum or claim that (21) evaluates its missing $-4/3$ primitive-root complement.

TRACE-1932/1939 already gave marked moment comparisons and arbitrary one-axis affine narrow calendars with logarithmic-window loss. The direct exact Fourier identity using the simple spectrum of $Z$ is elementary; its new use here is the **signed native autocorrelation of all single-body histories** and the true exponential absolute-mass statement obtained from the new dimension-uniform one-axis character gap TRACE-2053, with no phase-averaged substitute for the passive trace in (13). A logarithmic gap could produce analogous stretched-exponential bounds if applied in this identity, but the stated exponential-in-$N$ result uses the stronger actual fixed-character theorem. The full microscopic signed factorial criterion, physical broad difference mask and the canonical scalar limit remain open.
