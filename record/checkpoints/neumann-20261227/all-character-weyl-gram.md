# All-character complete Weyl cross Gram at a literal Heisenberg clock

**Candidate, 27 December 2026.** This is an analytic consequence of the uniform *traceless operator* statement (III) in moving-aperture-excursion.md (or the independently checked stronger arbitrary-Weyl-tubes theorem). It uses the two centered Weyl marks of TRACE-1254, as distinct from the scalar winding theorem or the diagonal-mark proof of #508. It does not evaluate the pinned form factor, does not invoke a same-return Haar-2 theorem, and does not resolve a fourth-moment sum. Before registering as new, compare any unpublished first-agent results on literal all-character marked moments.

## 1. Statement

Use $N=41^n\to\infty$, fixed literal $\tau=10^{-80}$ and $5N/4\le m\le7N/4$. Use the actual characteristic and ordinary midpoint mark convention of [TRACE-1254, §§1–3, pinned main](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_uniform_marked_weyl_cross_gram_all_bloch.md). The physical full characteristic grid is $\widehat D_m$, dual of $D_m=\operatorname{Fix}L^m$, with $S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)$, $L=S^{-1}$, $A=S^\mathsf t$, $J(q,p)=(p,-q)$, $AJ=JL$, and $\lambda=3+2\sqrt2$. Write $\Delta_m=|\det(L^m-I)|$. For **one centered integer representative** $k$ of each Weyl residue let
\[
 t_k(\chi)=\operatorname{Tr}(V_k^{(\xi)}U_{\xi,m}),\qquad
 G_a(k,l)=\Delta_m^{-1}\sum_{\chi\in\widehat D_m}
           \overline{\chi(a)}\,t_k(\chi)\overline{t_l(\chi)} .
\]
Here $V_k^{(\xi)}$ is the actual global Weyl mark restricted to the characteristic $\xi$ corresponding to $\chi$; $U_{\xi,m}$ is the true chronological unitary return. A common implementing scalar cancels. These are matrices of dimension $N^2$, not traces normalized by $N$.

**Theorem conditional only on the indicated true operator estimate and its native inputs.** Uniformly in every winding class $a\in D_m$ (no order, short-vector or primitive-period condition) and both centered marks,
\[
 |G_a(k,l)-{\bf1}_{a=0}{\bf1}_{k=l}|\le C N^2 e^{-c m/(\log N)^2},\qquad
 \boxed{\quad\|G_a-{\bf1}_{a=0}I_{N^2}\|_{\rm op}
                  \le C N^4 e^{-c m/(\log N)^2}.\quad}                      \tag{1}
\]
Uniformity over centered marks is essential. Extending to every unwrapped representative at the same unchanged Fourier character is false: replacing a mark by $k+Ny$ transfers to a potentially different character via the genuine alias phase.

## 2. Exact differently marked seam and scalar lane

Parametrize the characteristic by $z$ with $u=Nz\in\operatorname{Fix} S^m$ (nonunique lifts yield the same characteristic). In physical propagation order a string of integer total kick jumps $v_j$ contributes $e(\nu\cdot z)$, $\nu=\sum_{j=0}^{m-1}A^{m-1-j}v_j$, where $e(t)=\exp(2\pi i t)$. The rightmost terminal Weyl contributes $e(N(S^m-I)z\cdot w_0/N)$ on an incoming Weyl label $w_0$. The leftmost mark is the one **two-sided** norm-one superoperator $\mathscr M_{k,l}(X)=V_k X V_l^*$, not an adjoint unless $k=l$. Its chart scalar is $e(d\cdot z)$ with $d=k-l$ as in TRACE-1254. The finite terminal changes the final Weyl label by $d\bmod N$ with its exact midpoint multiplication/alias phases. Hence for a closed marked physical trace loop, the total scalar is
\[
 e(Nb\cdot z),\qquad b=\frac{\nu+d+(A^m-I)w_0}{N}\in\mathbb Z^2.            \tag{2}
\]
For a centered lift $a_0$ of $a$ put $\kappa=J(L^m-I)a_0\in\mathbb Z^2$. The full-character Fourier projection in the [December 4 native source, §1](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/physical_logarithmic_blank_winding_suppression_2026-12-04.md) selects $b=\kappa\bmod(A^m-I)\mathbb Z^2$ (consistently inverting every character would replace $a$ by $-a$). Replace $w_0$ by $w_0+Ny$ with the unique integer solution $(A^m-I)y=\kappa-b$. The unreduced integer path obeys
\[
 w_{j+1}=A w_j+v_j,\qquad w_m+d=w_0+N\kappa .                              \tag{3}
\]
The term $d$ is necessary in both (2) and (3). One must not use the unmarked $w_m=w_0+N\kappa$ or retain only an adjoint terminal. Nor may one discard the finite ordinary-half Weyl phases: in changing the representative, the unwrapped left/right mark product and the closing $V_{w_0+N\kappa}/V_{w_0}$ sign together reproduce the original finite loop amplitude. Below all norm estimates are on the actual finite unshifted-representative matrices, so they do not replace these phases by a bare permutation.

Before dealing with the nontrivial loop, separate the single scalar **input** lane. The true bulk adjoints and right terminal Weyl conjugation fix $I$ and preserve its traceless orthocomplement. Thus the scalar's contribution to the whole End trace, with arbitrary $\mathscr M_{k,l}$ at the original final seam, is
\[
 e(d\cdot z)\langle I,V_k V_l^*\rangle_{\rm HS,norm}
                     ={\bf1}_{k=l}
\]
on the full grid, by orthogonality of the centered Weyls and $d=0$ when $k=l$. This does **not** assert that $\mathscr M_{k,l}$ preserves the scalar line. In a trace, the off-diagonal scalar-to-traceless corner has no diagonal contribution. In the remaining term the ordinary input is traceless and all bulk factors retain that subspace up to the final mark; the trace may equivalently use $\Pi_\perp\mathscr M_{k,l}\Pi_\perp$ there. The exact scalar Fourier term is $\delta_{a,0}\delta_{k,l}$.

## 3. Macroscopic terminal Weyl shift creates only a fixed-size seam layer

Truncate the **total raw integer innovation** of each bulk adjoint kick before Fourier projection at $|v|_* \le J_c=\lceil 240\tau N\rceil$, with $|v|_*=\max(|v_1|,|v_2|/\sqrt2)$. The December 4 §2 absolute exponential bound gives $\delta\le e^{12\tau N-J_c/10}\le e^{-12\tau N}$ for a single step in every real twist and at the pin. Cut steps have norm at most $1+\delta$ and preserve the scalar and traceless split: each elementary nonzero commutator path out of the scalar, or into the scalar Weyl residue, has zero sine coefficient. Net-jump truncation cannot reintroduce a nonzero such path. The whole trace's uniform error is at most $N^2m\delta(1+\delta)^m$; both terminal mark factors have norm one.

Use consistent centered lifts $a_j$ of $L^j a$, $b_j=\operatorname{round}(NJa_j)$ with a fixed tie rule, $E_j=NJa_j-b_j$ and
\[
 c_j=NJ(a_j-L^j a_0)-b_j\in\mathbb Z^2,\qquad \ell_j=w_j+c_j .
\]
Thus $c_m-c_0=-N\kappa$, and the physical Weyl label is $w_j=b_j+\ell_j\bmod N$. Equation (3) becomes
\[
 \ell_{j+1}=A\ell_j+g_j,\quad g_j=v_j+E_{j+1}-AE_j,\quad
 |g_j|_*<J_c+4,\qquad \ell_m+d=\ell_0 .                                   \tag{4}
\]
In the periodic recurrence on dates $0,\ldots,m-1$, put the single extra innovation $+d$ at $j=m-1$ and repeat. In eigen-coordinates, stable forward and unstable backward summation bounds the ordinary bulk forcing by
\[
 R_0=\frac{\lambda+1}{\lambda-1}(J_c+4)<2(J_c+4).
\]
The repeated seam impulse contributes at $0\le j<m$ at most
\[
 |d|_*\frac{\lambda^{-j}+\lambda^{-(m-j)}}{1-\lambda^{-m}},                 \tag{5}
\]
in the adapted eigenframe sum norm $|\cdot|_*$. Indeed the latest past impulse crosses $j$ stable steps and the earliest future impulse crosses $m-j$ backward unstable steps, with repeated copies separated by $m$. In particular this estimate does not mistake a macroscopic $d=O(N)$ for a small kick. For the centered representative convention $|d|_*\le N-1$. Choose a *fixed* $r_\tau$ with $4\lambda^{-r_\tau}\le\tau$; for large $N$ and $r_\tau\le j\le m-r_\tau$, the second term is at most $\tau N$. Including the rounding in $b_j$, every such physical label belongs to
\[
 r_j+G\bmod N,\quad r_j=NJ L^j a_0\bmod N,\quad
 G=\{v: |v_1\pm v_2/\sqrt2|\le2048\tau N\}.
\]
Indeed the two linear forms on the offset are bounded by $2(R_0+\tau N+1)<2048\tau N$ for all sufficiently large $N$. The centers $r_j$ are **real** modulo $N$ and obey $r_{j+1}=Ar_j$; not imposing an integer reference here is crucial.

## 4. Correct coefficient selection and full rate

For this prescribed $a,k,l$ insert the ordinary aperture projections at every site of the common interior $[r_\tau,m-r_\tau]$ in the finite cutoff chronological twisted trace, **before** extracting its Fourier coefficient. Formulae (2)–(5) show that every originally contributing cut loop at that specific coefficient has its physical labels inside these apertures. Projection removes none of them and adds none. It need not approximate the full unselected trace. Work on its traceless bulk throughout, as justified in §2.

On a consecutive inserted edge let $p,p'\in G$ be the physical-label offsets from $r_j,r_{j+1}$. These offsets may be fractional; $p'-Ap$ is nonetheless an integer congruent to the raw innovation $v$ because the centers follow the cat modulo $N$. The strict cap width and $J_c$ give $p'-Ap=v$ as real integer vectors, not only modulo $N$ ($8\sqrt2(2048\tau N)+O(J_c)<N$ eventually). Therefore the twist multiplier relative to the **same ordinary midpoint matrix element** at the pin is precisely
\[
 e(v\cdot s_j)=e(p'\cdot s_j)e(-p\cdot s_{j-1}),\qquad
 s_j=S^{m-1-j}z,\quad s_{j-1}=Ss_j .
\]
These endpoint diagonal unitaries telescope throughout the interior and preserve $\Pi_\perp$ (the zero Weyl coordinate only gets another scalar). The mark stays at its original terminal; no cyclic invariance of a cross-marked field is assumed. The interior cut block norm on the traceless source is at most
\[
 C e^{-c(m-2r_\tau)/(\log N)^2} + m\delta(1+\delta)^m
\]
by (III) and the uniform cut-to-true telescoping error. The remaining factors have norm at most $1+\delta$ per kick, the original mark and terminal Weyl have norm one, and the finite End trace costs at most $N^2$. Taking the normalized Fourier coefficient costs no additional factor. Adding the original uniform cut error gives
\[
 |G_a(k,l)-\delta_{a0}\delta_{kl}|
   \le C N^2(1+\delta)^{2m}\{e^{-c(m-2r_\tau)/(\log N)^2}+m e^{-12\tau N}\}.
\]
At fixed positive $\tau$ and on the stated Heisenberg band this is the entrywise estimate (1) (change $c,C$); the dimension is $N^2$, so an elementary row-column bound costs at most $N^2$ once more. This argument bounds all classes uniformly **individually**, not their exponentially large total.

## 5. Consequences and what remains impossible

(a) Uniformly on every coset of a physical characteristic subgroup of index at most $e^{c' m/(\log N)^2}$ for sufficiently small fixed $c'>0$, the conditional **complete centered Weyl** Gram is $I+o(1)$ in operator norm. A coset's normalized Fourier test is the sum of precisely that many unit-modulus characters in its annihilator; (1) absorbs their multiplicity. More generally the same applies to a normalized complex weight whose Fourier absolute sum grows no faster. This is a relative sampling/covariance assertion in the specified global Weyl trivialization; it is not Haar two-design mixing in a common multiplication-preserving chart or a fourth-order statement.

(b) Let $t(\chi)$ be the column of the $N^2$ marked amplitudes. By Weyl orthonormality and unitarity, $\|t(\chi)\|^2=N^2$ **exactly** at each characteristic. Parseval for Hilbert–Schmidt valued functions gives
\[
 \sum_a\|G_a\|_{\rm HS}^2=N^4,\qquad
 \sum_{a\ne0}\|G_a\|_{\rm HS}^2=N^4-N^2+o(1).
\]
The second equality uses (1) at zero (ordinary unnormalized matrix-HS norm). An individual $G_a$, $a\ne0$, satisfies $\|G_a\|_{\rm HS}^2\le N^2\|G_a\|_{\rm op}^2\le C N^{10}e^{-2cm/(\log N)^2}$. Consequently at least $c'N^{-6}e^{2cm/(\log N)^2}$ nonzero characters participate in the collectively nonzero Weyl-coordinate covariance. This counts nonzero coefficients; it does not assert a near-Haar mass distribution between them. At every **single** twist finite Fourier inversion instead gives the exact rank-one matrix $t(\chi)t(\chi)^*$, and hence
\[
 \left\|\sum_{a\ne0}\chi(a)G_a\right\|_{\rm op}
  =\|t(\chi)t(\chi)^*-G_0\|_{\rm op}\ \ge N^2-1-o(1).
\]
Thus a uniform one-fibre all-Weyl covariance of identity type is not just unproved: it is impossible. The one physically distinguished scalar coordinate is not estimated by this obstruction, nor does the large operator norm alone extract its value. This supplies a precise reason not to infer the desired pinned scalar $8/3$ law from full-character coherence suppression at matrix level.

## 6. Specific novelty and independent verification limits

TRACE-1254 already proves the complete $a=0$ matrix exponentially fast in $m$ (there the rate is actually stronger). [TRACE-1255 §4](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_near_balanced_local_weyl_covariance_and_polynomial_holonomy_frame.md) proves the weighted full matrix for every frequency with a representative of norm at most $\lambda^{m/2}N^{-K(D)}$, to precision $N^{-D}$. It also proves local matrix covariance for kernels in that aperture, using a common projection rather than summing its exponentially many individual Fourier estimates. The earlier theorem explicitly does not cover every individual character class: there are $O(\lambda^m N^{-2K})$ such short representatives versus $\Delta_m\asymp\lambda^m$ classes (for $K>0$). The unmarked December 4 estimate is stronger in rate for the one entry $k=l=0$. TRACE-522's higher moments are full-grid clock averages; and TRACE-1537 of unmerged #508 treats diagonal Weyl marks on selected winding sets, not this off-diagonal all-class operator estimate as stated. The verified distinction here is simultaneous coverage of every characteristic Fourier class for the global centered cross-mark matrix on the **growing literal** fixed-$\tau$ Heisenberg tower. Any unpublished predecessor about all marked harmonics or a direct first-design should also be checked before an unconditional priority claim; no claim of worldwide novelty is made.

A small independent test is in **all-character-weyl-gram-replay.py**. It compares direct complex finite-grid Fourier transforms for a degree-one cut ordinary-midpoint two-mode toy to the actual integer relift (3), independently recalculating unreduced sine factors, left/right terminal mark phases and the endpoint alias-sign ratio. Tested $N=7,11,17$, $m=2,3$, four centered mark pairs each, including $|k-l|_\infty=N-1$, with $2480$ marked coefficient comparisons (four marks times $32+196+196+196$ characters). Largest error $1.35\cdot10^{-13}$; termwise unreduced-vs-finite alias mismatch below $2.5\cdot10^{-16}$. The distinct-marks scalar input was identically zero; same-mark scalar was one. Separately, $532$ exact-rational sites checked closure and the two-sided seam envelope (5) for varying macroscopic $d$ and $m$. These are guards on finite algebra and normalizations, not certification of the upstream analytic operator theorem or a native finite physical simulation.


## 7. Matrix-valued signed shadow deletion (separate geometry dependencies)

If the once-counted signed-shadow theorem and its mask construction in shadow-union.md or rational-shadow-extension.md are independently validated, its *primary* signed selector $\mathcal S$ (without the trivial winding class) has the full-matrix strengthening
\[
 \sup_{\chi_0}\left\|\sum_{a\in\mathcal S}\chi_0(a)G_a\right\|_{\rm op}
                  =O_D(N^{-D}) .                                            \tag{6}
\]
This step is not inferred by summing (1), which would generally cost exponentially many characters. Instead fix one prescribed $q$-entrance intersection in the original inclusion–exclusion proof and a pair $k,l$. Use its full raw-jump cutoff $J_q\le241\tau N$ eventually, and the same exact differently marked seam (2)–(5). With $R_q=2(J_q+4)$, the unshifted bulk label radius remains bounded by $R_q$; the sole terminal $d$ adds $\le\tau N$ at every date outside the *same fixed* seam guard $r_\tau$, uniformly over $k,l$. The spatial rounding and physical shadow errors each cost at most an additional $N\tau+O(1)$. The common actual $G$ cap still has ample margin $2(R_q+2N\tau+O(1))<2048\tau N$. Choose each contiguous subblock away from that guard: deleting a fixed number of dates on both sides of the physical cut changes no $H/3$ length for sufficiently large $N$ since the original available interior is $H-o(H)$, split into at most two arcs. No new cyclic symmetry of cross marks is needed. All its selected coefficients survive the shared finite projection; the scalar terminal is either zero at the trace or constant, contributing no selected nonzero coefficient. The uniform block operator estimate on traceless End, the original incidence/Wiener and cutoff budgets, and the polynomial count of exact no-entrance exceptions therefore apply to each pair. A single final row/column cost $N^2$ is absorbed by choosing original precision $D+2$ (and if the definition of $H$ uses $D$, take this adjusted parameter in the selector). This proves (6) for the corresponding adjusted selector, not for arbitrary signed subfamilies. Combining with the exact rank-one lower bound in §5, necessarily
\[
 \inf_{\chi_0}\left\|\sum_{a\notin \mathcal S\cup\{0\}}\chi_0(a)G_a\right\|_{\rm op}
        \ge N^2-1-o(1).
\]
This identifies a large marked operator demand on the surviving collection, not an estimate for the actual unmarked entry or its $8/3$ clock statistic.

