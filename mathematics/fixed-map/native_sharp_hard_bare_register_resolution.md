# Complete hard bare-register resolution of the actual boundary resolvent

**Actual observable and scope.** In every growing odd dimension take the original fixed-strength pair $(S,B)=(U_N,M_N)$, or $(\operatorname{Ad} U_N,\operatorname{Ad} M_N)$, of dimension $e=N$ or $N^2$. The physical kick is the unchanged $\tau=10^{-80}$. Write $A$ for one uniform origin in turns, $m_0$ for circle Haar probability, and $P_b$ for the bare projector at $e^{2\pi i b}$. For an orthonormal physical eigenbasis $S\psi_j=\lambda_j\psi_j$, let $\nu_j=\sum_b\langle\psi_j,P_b\psi_j\rangle\delta_b$. For a Borel bare set $I$ define the **unmeasured signed display**
$$
 D_I(w)=\frac{i\pi}{e}\sum_j\frac{\lambda_j+w}{\lambda_j-w}\,[\nu_j(I)-m_0(I)].                    \tag{1}
$$
In matrix language this is the normalized trace of the unchanged physical resolvent multiplied by the exact bare projector $1_I(B)-m_0(I)I_e$, with factor $i\pi$. Its value is independent of basis choices in multiple eigenspaces. Include the true regular boundary in $\Gamma_a(A)=\{re^{2\pi it}:r<1,\ d(t,A)\le a(1-r)\}\cup\{e^{2\pi iA}\}$, for fixed finite aperture $a\ge0$, with $r\ge0$ and $d$ denoting distance in turns. Write $\|Z\|_{1,\infty}=\sup_{v>0}v\mathbb P(|Z|>v)$. Set $H=\lfloor\log\log\log N/(4\log8)\rfloor$, $J=\lfloor H/8\rfloor$, $R=\lfloor H/4\rfloor$.

**Partition theorem, no cardinality cost.** For every finite deterministic partition $\mathcal P_N$ into intervals of the bare circle, with arbitrary consistent inclusion of endpoints, allowing singleton cells and arbitrary positions and sizes, one has
$$
 \left\|\sup_{w\in\Gamma_a(A)}\left(\sum_{I\in\mathcal P_N}|D_I(w)|^2\right)^{1/2}\right\|_{1,\infty}
       \le C_a J^{-1/2}.                                                         \tag{2}
$$
The partition may depend arbitrarily on the full fixed physical matrices and $N$, but must not depend on the sampled origin. The bound includes the supremum over *all* complex unit $\ell^2(\mathcal P_N)$ output masks, chosen even after the readout. In particular choose all distinct exact bare phases as singleton cells and their complementary open gaps as the other cells. The complete vector of all individual exact bare-projector outputs, at once, has weak-$L^1(\ell^2)$ tending to zero. This includes adaptation to one exact bare phase, but not an arbitrary unnormalized $\ell^\infty$ mask. For the adjoint these sites are exactly the bare **difference** phases and their full projectors, including multiplicities. This is not a measurement inserted between clocks.

**Endpoint menu theorem.** Fix any deterministic set of $K\ge2$ bare angles. Let $\mathcal I_K$ consist of all oriented arcs with endpoints in that set, with either endpoint convention, including points. Then
$$
 \left\|\sup_{w\in\Gamma_a(A)}\max_{I\in\mathcal I_K}|D_I(w)|\right\|_{1,\infty}
       \le C_a\,(1+\log K)J^{-1/2}.                                              \tag{3}
$$
Both ends, the test, time-depth and angular location in the cone may be chosen after observing the same origin. Thus $\log K=o(\sqrt J)$ is allowed, as are complex piecewise-constant masks built by sums of these interval indicators with total coefficient variation at most one. For each fixed $0<p<1$ the same bounds hold in $L^p$ with a $p$-dependent constant. Results (2) and (3) have different norms: unrestricted $\ell^2$ masks are cheap; long coherent sums of adjacent cells need the endpoint-menu estimate.

## 1. Collective compressed harmonics: the required stronger input

A general finite form is useful. Suppose, for some $R\ge16$ and $\eta\ge0$, every complex row $c=(c_k)_{0<|k|\le R}$ satisfies
$$
 \frac1e\sum_j\left|\int\sum_{0<|k|\le R}c_k e^{2\pi ikb}\,d\nu_j(b)\right|^2
        \le \eta^2\sum_k|c_k|^2 .                                                 \tag{4}
$$
Then (2) and (3) both hold with $J^{-1/2}$ replaced by $\beta=(R^{-1}+\eta^2)^{1/2}$. The native estimate is (4) with $\eta^2\le J^{-1}+(2R)\epsilon_N=O(J^{-1})$. Indeed BGS-TRACE-1480, [collective marked-word dephasing](native_collective_marked_word_dephasing_local_edit_obstruction.md), applies simultaneously to the $2R$ reduced words $b^k$. Each starts with a bare block in the $(s,b)$ basis. The normalized HS norm squared of the commutant compression of their linear combination is bounded by the stated coefficient energy times $J^{-1}+2R\epsilon_N$. In any physical eigenbasis the diagonal projection is subordinate to the full commutant projection. The explicit growing-word input for these two physical pairs applies through all odd dimensions (FM-029, [Q1–Q4, Q15](literal_growing_word_window.md)); on the adjoint use the exact square of normalized traces for words. Individual bounds without the collective inequality cannot be used in place of (4) in our long-cell proof.

## 2. Simultaneous discontinuous partitions

We show for **any** partition as above
$$
 \frac1e\sum_j\sum_{I\in\mathcal P_N}|\nu_j(I)-m_0(I)|^2\le C(R^{-1}+\eta^2).    \tag{5}
$$
Everything here is finite. We include the elementary interval approximation, so no additional asymptotic discrepancy theorem is required. Put $m=\lfloor R/3\rfloor$ and let $F_m(x)=m^{-1}|\sum_{u=0}^{m-1}e^{2\pi iux}|^2$. Its integral is one and its Fourier coefficients are $(1-|k|/m)_+$. The shifted majorizing kernel $Q_m(x)=F_m(x)+F_m(x+1/(2m))$ obeys
$$
 Q_m(x)\ge c\,m(1+m d(x,0))^{-2},\quad \int Q_m=2,
 \qquad \|Q_m\|_2^2\le C m .                                                       \tag{6}
$$
For the lower bound write the two numerators in the sine formula as $\sin^2(\pi m x)$ and $\cos^2(\pi m x)$; their sum is one and both squared denominators are at most $C m(d(x,0)+1/(2m))^2$. The bounds extend by continuity at removable points. The last estimate follows from $\|F_m\|_\infty\le m$ and its integral. For $T_m=F_m^2/\int F_m^2$ one has $\int T_m=1$, degree $2(m-1)$ and $T_m(x)\le C m(1+m d(x,0))^{-4}$. Indeed $F_m(x)\le \min(m,C/(md(x,0)^2))$ and $\int F_m^2\asymp m$ by its Fourier coefficients.

For an interval $I$ with endpoints $b_1,b_2$ put $g_I=1_I*T_m$ and $q_I=(C/m)[Q_m(\cdot-b_1)+Q_m(\cdot-b_2)]$. The absolute error $|1_I-g_I|$ is bounded pointwise by $q_I$, for a universal constant, with any inclusion of endpoints. Off the endpoints use the tail integral $\int_{d(y,0)\ge d(x,\partial I)}T_m(y)dy\le C(1+md(x,\partial I))^{-3}$, then (6); at an endpoint use (6) directly. Write $p_I^\pm=g_I\pm q_I$. They have degree at most $R$, majorize and minorize the hard indicator, and satisfy
$$
 |\int p_I^\pm-m_0(I)|\le C/m,\qquad \|p_I^\pm\|_2^2\le C(m_0(I)+1/m).          \tag{7}
$$
The first bound uses $\int Q_m=2$; the second uses $\|g_I\|_2^2\le m_0(I)$ by convolution with a positive probability and (6). A full-circle cell is harmless since its error vanishes.

For long cells $m_0(I)>1/m$ bound each signed error from above and below by the two centered polynomial integrals plus $C/m$. By (4), Parseval and (7), the mean square per cell is at most $C[\eta^2(m_0(I)+1/m)+m^{-2}]$. There are at most $m$ such cells and their total length is at most one. For all remaining short cells, positivity gives, pointwise in $j$,
$$
 \sum_{I:\,m_0(I)\le1/m}\nu_j(I)^2
 \le \iint_{d(b,c)\le1/m}d\nu_j(b)d\nu_j(c)
 \le \frac C m\iint Q_m(b-c)d\nu_j(b)d\nu_j(c).
$$
The first inequality uses disjointness and includes singletons, the second is (6). The zero Fourier mode of the double integral is two, while each of the $O(m)$ nonzero coefficients of $Q_m$ is bounded by two. Using (4) on each individual harmonic bounds their mean contribution in absolute value by $C m\eta^2$. Also $\sum_{I:\,m_0(I)\le1/m}m_0(I)^2\le1/m$. The inequality $(x-y)^2\le2x^2+2y^2$ gives (5) for arbitrary mixtures of tiny and large cells, independent of the number or relative positions of the endpoints.

For $v_j=(\nu_j(I)-m_0(I))_{I\in\mathcal P_N}$, Cauchy--Schwarz in (5) gives $e^{-1}\sum_j\|v_j\|_2\le C\beta$. Apply the dimension-free Hilbert-valued maximal inequality, Eq. (5) of [complete bare-register maximal resolvent](native_full_bare_register_maximal_resolvent.md), to the actual pole residues $\pi v_j/e$. This proves (2), even with coincident physical phases. To see the time-domain scope as well, each nonconstant Taylor coefficient of the entire cell vector in (1) is $2i\pi e^{-1}\sum_j\lambda_j^{-h}v_j$, $h\ge1$, of norm at most $C\beta$, uniformly over *every* clock by the triangle inequality. These are signed output traces, not an estimate of the unmarked traces.

## 3. From arbitrary partitions to an adaptive interval

Make an ordered list of at most $2K$ elementary cells: the singleton nodes alternating with the open gaps. Any arc with the specified endpoints and any inclusion convention is a consecutive union of cells, after taking its complement if it wraps; the complete signed sum (1) over the circle is zero. Append empty leaves to reach a power of two, and form the binary interval tree of height $L=\lceil\log_2(2K)\rceil$. At each depth the live nodes give a new interval partition; consecutive singletons and open intervals are intervals with some consistent endpoint convention. Any consecutive leaf interval is a disjoint union of at most two nodes per depth: recursively accept maximal contained nodes, whose parents at that depth cross one of the two interval boundaries. Concatenate the cell-defect vectors for *all* depths before applying the Hilbert-valued maximal estimate. By (5) its mean squared input norm is at most $C(L+1)\beta^2$. For any window, Cauchy--Schwarz across its at most $2(L+1)$ nodes bounds the sum of outputs by $\sqrt{2(L+1)}$ times the concatenated norm. This yields $C_a(1+\log K)\beta$ without using a triangle inequality for $L^{1,\infty}$. The $L^p$ statement follows by integrating the tail bound $\min(1,C/u)$ after rescaling.

## 4. Sharp menu cost for collective harmonics, in genuine unitary pairs

This necessity concerns inference from (4), not a failure claim for the physical $U_N$. Take any large odd $q$, dimension $n=q^2$, and enumerate $(\mathbb Z/q)^2$ by $j=0,\ldots,n-1$. Put $S=\operatorname{diag}(\lambda_j)$, $\lambda_j=e^{2\pi i j/n}$, and $H_{xy}=q^{-1}e^{2\pi i(x_1y_2-x_2y_1)/q}$. The alternating form is nondegenerate even for composite $q$ by summing each cyclic character, so $H=H^*=H^{-1}$ and $|H_{xy}|=1/\sqrt n$. For $0<\delta<1$ set $W=\sqrt\delta\,I+i\sqrt{1-\delta}\,H$ and $B=WSW^*$. This is an ordinary simple-spectrum unitary pair, both matrices exactly on the same regular grid. Since the diagonal of $H$ is real,
$$
 \nu_j=\delta\,\delta_{j/n}+(1-\delta)\mu_n,
 \qquad \mu_n=n^{-1}\sum_{j=0}^{n-1}\delta_{j/n}.
$$
The full commutant compression of each $B^k$ is $\delta S^k$ for $0<|k|<n$. The integer Fourier grid is exactly orthogonal for distinct residues, hence (4) holds **with equality** and $\eta=\delta$ for $2R<n$.

Use the deterministic equally spaced endpoint menu of size $K$, a multiple of four with $16\le K\le n/8$. On the regular boundary let $x$ be the first grid-menu point strictly after $A$ around the circle and choose $I=[x,x+1/4)$. All selected physical sites lie at positive signed distances from $A$ no larger than $1/4+1/K<1/2$; their boundary kernel $i\pi(\lambda+w)/(\lambda-w)=\pi\cot(\pi(j/n-A))$ is positive. Write $F_0=i\pi n^{-1}\sum_j(\lambda_j+w)/(\lambda_j-w)$, of centered Cauchy width $\pi$ at the uniform boundary (or use the exact grid cotangent identity). For this origin-adaptive arc,
$$
 D_I=\frac{\delta\pi}{n}\sum_{j/n\in I}\cot(\pi(j/n-A))
       +[(1-\delta)\mu_n(I)-m_0(I)] F_0.                                       \tag{8}
$$
The absolute coefficient in square brackets is at most $C/n+\delta$, since a hard grid count differs from $n m_0(I)$ by at most two. The first term is at least $c\delta\log K-C\delta$ at every regular $A$: count the sites at distances $[2^h/K,2^{h+1}/K)$ for $h\ge0$, $2^{h+1}/K\le1/8$. Each such band is contained in $I$, contains at least $n2^h/K-1\ge c n2^h/K$ sites, and the cotangent at them is at least $cK/2^h$. Since $\mathbb P(|F_0|\le\pi)=1/2$, the weak-$L^1$ norm of the adaptive display is at least $c'\delta\log K-C'(\delta+1/n)$. Taking $R\asymp\delta^{-2}$, $2R<n$, makes $\beta\asymp\delta$; taking $\delta\downarrow0$, $\log K\asymp1/\delta$, $K=o(n)$ shows the order of the logarithmic menu cost in (3) cannot generally be improved using (4) alone. For fixed $n$, no limit in the physical kick or a mutated physical spectrum has been taken; this is a separate finite pair used as a control.

**Boundary of the result.** Unlike a smooth Sobolev-ball assertion, (2) controls the sharp projectors with optimal-cardinality-free Hilbert aggregation. Unlike a pointwise test, (3) permits changing both discontinuities after reading the actual field. Constants depend only on aperture in the weak estimate. The signed vector has total mass zero. No bound on the unmarked center, a deterministic exceptional origin, weak Sine statistics or the canonical signed $-4/3$ follows from these estimates. Harmonic majorants and binary interval decomposition are classical tools; no priority for those ingredients is claimed.
