# No sub-Heisenberg adaptive query budget certifies the microscopic unmarked spectrum: a norm-close actual-basis construction

**Scope.** This is a sharp information-theoretic obstruction in a specified observation model, not an asymptotic counterexample for the literal fixed map. The original, unchanged matrix is the center of the construction, rather than a Haar/Fourier comparator or another map with merely similar macroscopic invariants. The alternative matrix keeps its actual eigenbasis, determinant, entire short complex power prefix and the exact fixed bare matrix as a second available operator. Nevertheless it can lose all intensity in the one-origin microscopic weak limit, or force any prescribed fixed multiplicity even if one assumes intensity preservation and a strong radial/pair-energy cap on the actual input. No external sub-Heisenberg quantum dynamics, probability on the coupling, or replacement of the physical target is made.

## 1. Statement

For definiteness use the simple native pin $U_N=e^{iN10^{-80}A_N}M_N$ on the actual $N=41^n$ tower, and the known native short-clock bound $|\operatorname{Tr}U_N^m|\le C a^m$ (TRACE-113), where $a>1$ is fixed. The same proof works at any diverging sequence of simple circular spectra satisfying $\max_{1\le m\le 2H_N}|p_m|=O(N^{1-b})$ for some $b>0$, with $H_N\asymp\log N$; in particular this addresses any original odd dimension with that stated native simplicity and moment bound. Fix $H_N=\lfloor c\log N\rfloor$ with $c$ small enough that the native bound through $2H_N$ is $O(N^{1/4})$.

Let $L_N$ be **any prescribed positive integer horizon or total number of calls** with $L_N/N\to0$. Then there exist deterministic simple $W_N$ on this very Hilbert space, and an exact common eigenbasis with $U_N$, with
\[
 [W_N,U_N]=0,\qquad \det W_N=\det U_N,\qquad
 \operatorname{Tr}W_N^m=\operatorname{Tr}U_N^m\quad (|m|\le H_N),                \tag{1}
\]
\[
 L_N\|W_N-U_N\|_{\rm op}=o(1),\qquad
 \max_{|m|\le L_N}\|W_N^m-U_N^m\|_{\rm op}=o(1).                                \tag{2}
\]
Nonetheless the spectrum of $W_N$, unfolded exactly by $N$ and seen from ONE independent uniform origin, converges weakly to the **empty point measure**, irrespective of whether the native spectrum does or does not converge weakly to Sine$_2$. All of the finite intensity one is hidden from bounded local tests. No assumption whatsoever on the actual local point law or gap distribution enters this alternative.

Moreover a different construction, for any fixed integer $k\ge 2$, satisfies (1)–(2) while every subsequential weak local limit is supported on measures all of whose atom masses are divisible by $k$. It retains all fixed-window count uniform integrability of the actual input at every finite moment order at which the input has it; more explicitly if $C_U(s,R)$ have uniformly integrable $p$th powers for each fixed $R>0$ and some $p\ge1$, so do $C_W(s,R)$, where $s$ is uniform unfolded origin and subscripts denote the spectra. Thus if the actual input has intensity-preserving weak convergence, the comparator does too along each subsequence and all its weak limits have intensity one and are non-Sine. If the actual normalized fixed-fraction logarithmic trace cap (TRACE-1846 and the positive spatial-tail companion) is bounded, this comparator satisfies it as well. This latter version invokes no hypothesized Sine law for the cap transfer; full intensity and simplicity of the limits remain different properties.

For **every** adaptive experiment with at most $L_N$ calls to the unknown unitary or its inverse, including controlled calls, arbitrary reference/ancilla registers, arbitrary known operations and measurements with classical or quantum feedback, the two possible final output states are at trace distance $o(1)$ uniformly in the experiment. Known operations may include the unchanged bare $M_N$ or the original exact physical collision-channel measurement instruments. The experiment may also be granted the common exact prefix (1) and the true eigenbasis. The assertion is a worst-case indistinguishability lower bound when access to the unknown operator is through the specified calls and shared data; it does not preclude inspecting the explicit formula for the native Hamiltonian to identify which input is present. If output is classical, its total variation distance is $o(1)$. In particular no bounded statistic of such a protocol can separate these two inputs in this budget. The converse sharpness in §5 is for the commuting-power observation model: norm convergence of all powers through ANY fixed positive fraction of $N$ forces a microscopic $o(1)$ label displacement, and hence the same weak point-process limits.

## 2. Barycentric grouping, entirely independent of gaps

Use turns, writing the actual distinct angles in increasing order $0\le x_1<\cdots<x_N<1$. Choose a sequence $K=K_N\to\infty$ so slowly that
\[
 K\le N^{1/8},\qquad (L_N/N)K\to0.                                      \tag{3}
\]
For example take $K=\min(N^{1/8},\sqrt{N/L_N})$, rounding down once sufficiently large. Choose either $k=k_N=\lfloor\sqrt K\rfloor\to\infty$ or the specified fixed $k\ge2$. Partition the sorted labels into consecutive groups of size $k$, leaving fewer than $k$ final singletons. A full group has interval span $g=x_{i+k-1}-x_i$ and is called good if $g\le K/N$. Spans of these disjoint ordered groups have sum at most one. Accordingly at most $N/K$ groups are bad and the total exception count (bad groups plus end remainder) is at most
\[
 E\le kN/K+k=o(N).                                                       \tag{4}
\]
For each good group replace the $k$ angles by $k$ distinct angles symmetric about their arithmetic mean, of total diameter at most $\eta_N/N$ for any prescribed $\eta_N\downarrow0$, and inside the original group span. Such a choice is possible since the mean of a simple group with $k\ge2$ lies strictly inside its interval; take equally spaced deviations with zero sum and spacing smaller than the two boundary distances divided by $k$. Leave every bad label unchanged. The new angles $y_j$ are strictly ordered, have the same total sum as the $x_j$, and
\[
 \max_j|y_j-x_j|\le K/N,\qquad
 \sum_j(y_j-x_j)^2\le k\sum_{\rm good}g^2\le kK/N.                        \tag{5}
\]
The second inequality deliberately sums group spans, not the number of labels times the worst displacement; both estimates are deterministic for the literal original spectrum.

Here there is an improved low-clock error due to barycentre preservation. Let $p_m=\sum_j e(mx_j)$ and $p'_m=\sum_j e(my_j)$ where $e(t)=e^{2\pi it}$. For a good group with centre $c_g$, use $|e^{it}-1-it|\le t^2/2$: the constant terms agree and the first-order sums about $c_g$ vanish separately in both groups. Each squared distance from $c_g$ is bounded by $g^2$. Therefore for every integer $m$,
\[
 |p'_m-p_m|\le C m^2 kK/N.                                                \tag{6}
\]
Here and below the same absolute convention for $m$ gives the negative clocks by conjugation. No Weyl phase estimate is inserted into this grouping step.

## 3. Exact determinant and complex prefix repair with a microscopically negligible reparametrization

We give the short moment repair explicitly (the general determinant-preserving low-clock spectral surgery and its full discriminant cost, from the recovered Grothendieck packet, is prior to this step). Let $H=H_N$, $A=\max(1,\max_{1\le m\le2H}|p'_m|)$ and $B=\max_{1\le m\le H}|p_m-p'_m|/m$. Equations (3),(6) and the native prefix bound imply $A=O(N^{1/4}+H^2 kK/N)$, $B=O(H kK/N)$. In particular $HA/N+H^3B/N=o(1)$.

For $v\in\mathbb C^H$ set the real trigonometric polynomial
\[
 \widetilde u_v(t)=\frac1{2\pi i}\sum_{\ell=1}^H[v_\ell e(-\ell t)-\bar v_\ell e(\ell t)],\qquad
 u_v(t)=\widetilde u_v(t)-N^{-1}\sum_j\widetilde u_v(y_j).
\]
Thus $\|u_v\|_\infty\le CH\|v\|_\infty$, $\|u'_v\|_\infty\le CH^2\|v\|_\infty$, and $\sum_j u_v(y_j)=0$ exactly. Define $G_m(v)=m^{-1}\sum_j e(my_j)[\exp(2\pi i m u_v(y_j)/N)-1]$. Its linearization has identity diagonal from $p'_0=N$, offdiagonal sup-norm at most $2HA/N$, and centering term at most $2HA^2/N^2\le2HA/N$ since $A\le N$. On the ball $\|v\|_\infty\le2B$, the nonlinear part has Lipschitz constant $CH^3B/N$ by integrating $i(e^{it}-1)$ on a real segment and using the displayed bound on $u_v$. Consequently $G-I$ has Lipschitz constant at most $1/2$ eventually. Its zero at zero implies that $v\mapsto ((p_m-p'_m)/m)_{m\le H}-(G(v)-v)$ is a contraction of the ball of radius $2B$ into itself (if $B=0$ use the identity). Its fixed point gives an increasing smooth degree-one circle diffeomorphism $\Phi(t)=t+u_v(t)/N$ with exactly the target complex moments, exactly unchanged determinant, and
\[
 N\|\Phi-\mathrm{id}\|_\infty\le CH B=O(H^2 kK/N)=:\delta_N=o(1),\qquad
 \|\Phi'-1\|_\infty\le CH^2B/N=o(1).                                    \tag{7}
\]
The estimates refer to the displayed degree-one lift; circle distances are no larger. Put $z_j=\Phi(y_j)$ modulo one, retaining each actual eigenvector label, and define $W_N$ by the new eigenvalues $e(z_j)$ in this basis. This proves (1), including determinant rather than a spectral rotation fixing it after the fact. Simplicity is preserved by the diffeomorphism. Its action preserves microscopic cluster diameters up to $1+o(1)$, regardless of the positions of their barycentres. Equations (3),(5),(7) prove
\[
 \|W_N-U_N\|_{\rm op}\le 2\pi(K+\delta_N)/N.                             \tag{8}
\]
Integer positive and negative powers and arbitrary words in known unitaries plus the unknown one differ by at most their number of unknown factors times (8), using the noncommuting telescope and the isometric operator norms. Thus (2) also holds when inserting arbitrary bounded controls and arbitrary ancilla identity extensions. This is much finer than the $O(1/\log N)$ norm comparison of the earlier exact-native-prefix tagged-universality result (TRACE-2370); unlike that general realization, here we do not claim every prescribed local law unconditionally, only these forced degenerating alternatives at every arbitrary sub-Heisenberg observation budget.

## 4. Weak limits and adaptive protocols

For a fixed bounded interval of unfolded length $R$, the uniform origin places any exception label in it with probability at most $RE/N$. Each good group lies in an unfolded arc of length $(1+o(1))\eta_N$; there are at most $N/k$ groups. A union bound shows the nonemptiness probability is at most
\[
 RE/N+(R+(1+o(1))\eta_N)/k.                                              \tag{9}
\]
For $k\to\infty$ this tends to zero, on every fixed compact. Hence the full vague weak law is the empty measure along the entire sequence. This is not a reduction in the exact finite intensity: every finite $N$ still has $N$ labels.

For fixed $k$, with probability tending to one no exception appears in a given fixed interval and neither endpoint splits a good group: the latter probability is at most $2(1+o(1))\eta_N/k$. Consequently the count of that interval is divisible by $k$ with probability tending to one. All finite-volume count laws are tight from exact intensity one. In any subsequential weak limit stationarity and mean intensity $\le1$ imply no atoms at deterministic endpoints, so convergence of count laws holds at all fixed rational endpoints simultaneously. The divisibility then holds almost surely on every rational half-open interval and therefore for every atom of the limiting counting measure. Sine$_2$ is a simple process with positive intensity and cannot have this property. This also proves non-Sine without knowing whether the actual input itself has a limit.

For the stronger preservation statement, before applying $\Phi$ every group stays within its own original consecutive-label span. The two cumulative counts therefore differ by at most $k$ at every cut (including the seam), and the corresponding count on any cyclic interval differs by at most $2k$. This bound is valid for bad groups and arbitrary native gap sizes; only the two boundary groups can be partly changed. Thus after (7), with uniform origin $s$ in unfolded units and $2\delta_N<R<N-2\delta_N$, we have the exact inclusions up to boundary null events
\[
 C_U(s+\delta_N,R-2\delta_N)-2k\ \le C_W(s,R)\ \le C_U(s-\delta_N,R+2\delta_N)+2k,             \tag{10}
\]
where $C_V(s,R)$ counts labels in the positively oriented interval $(s,s+R]$ modulo $N$. Taking $\delta_N\le1/2$, the upper bound is dominated by the actual count in a window enlarged by two (with shifted uniform origin) plus $2k$; this gives the asserted UI transfer for fixed moments. In particular for intensity-one actual weak convergence, count first moments agree with those of the limit, giving first-moment UI and thus the comparator limits also have intensity one.

For the soft trace cap assume the actual $P_N(\lfloor\epsilon N\rfloor)=N^{-1}\sum_{1\le m\le\epsilon N}|p_m|^2/m=O(1)$ at one fixed $\epsilon>0$. By the spatial-tail companion, $T_N(B)=\int_B^{N/2} (\pi/N)^2\csc^2(\pi R/N)q_{U,N}(R)dR=O(1)$ at every fixed $B>0$, with $q_{U,N}(R)=v_{U,N}(R)-\{R\}(1-\{R\})$ and $v=\mathbb E(C-R)^2$. Subtract $R$ in (10), bound the positive and negative parts by the larger and smaller actual count deviations plus $2k+2\delta_N$, and square and integrate; for instance
\[
 v_{W,N}(R)\le 2v_{U,N}(R-2\delta_N)+2v_{U,N}(R+2\delta_N)+4(2k+2\delta_N)^2.              \tag{11}
\]
On $B\le R\le N/2$, for large $N$ the shifted arguments are at least $B/2$. Integrations with kernel comparable to $R^{-2}$ can be bounded by a constant depending on $B$ times $\int_{B/2}^{N/2} r^{-2}v_{U,N}(r)dr$ plus the identical endpoint contribution after using $v_{U,N}(N-r)=v_{U,N}(r)$ (complementary counts). The latter equality is exact for each finite periodic spectrum by the common uniform origin, and the kernel comparison for $R\le N/2$ is $R^{-2}\le (\pi/N)^2\csc^2(\pi R/N)\le(\pi^2/4)R^{-2}$. Replacing $q$ by $v$ costs at most $1/(2B)$ in the $r^{-2}$ integral. This proves $T_{W,N}(B)=O_B(1+k^2)$, hence the same fixed-fraction log-trace cap for fixed $k$ by the reverse spatial bound. It also transfers bounded soft radial energy by TRACE-1846. This is not an assertion of the actual cap; it proves that even adding that desirable estimate as data to the full intensity-preserving short-dynamics model cannot force weak Sine.

Finally for any two unitary operators $U,W$ and any density matrix $\rho$ on their common system and an auxiliary Hilbert space, the exact identity
\[
 W\rho W^*-U\rho U^*=(W-U)\rho W^*+U\rho(W^*-U^*)
\]
(with tensor identities implicit) gives trace-norm difference at most $2\|W-U\|_{\rm op}$ by the trace norm ideal inequality. The same bound holds for controlled operations (their difference is the corresponding direct sum block), inverse calls, and mixtures selected by any classical or quantum control. Arbitrary known quantum channels, measurements including retained outcome registers, and partial traces contract trace distance of states. A hybrid replacing one unknown call at a time bounds the trace distance (half the trace norm) after $L_N$ unknown calls by $L_N\|W_N-U_N\|_{\rm op}=o(1)$. This uses no unproved assertion about quantum measurement mixing for the literal pin. The exact native collision effects are among the allowed known instruments; in particular for the *actual* strong measured logarithmic block contraction with fixed effects, channel perturbation in induced Hilbert--Schmidt norm is at most $2r_N\|W_N-U_N\|_{\rm op}=o(1)$ with $r_N=O(\log N)$, by the same norm telescope and the preserved scalar/traceless decomposition. Thus the original strong gap (e.g. block norm $1/2$) persists at a slightly weaker constant. It agrees exactly on the eigenbasis overlap matrix of those effects. This does not claim transfer of unnormalized signed sums with exponentially many terms, weighted inequalities requiring smaller relative errors, or the absence of an analytic identity tied to the literal Hamiltonian.

## 5. Sharpness of the horizon in the commuting observation model

Suppose two unitaries have a common labelled eigenbasis and
\[
 \sup_{1\le m\le \lfloor cN\rfloor}\|U_N^m-W_N^m\|_{\rm op}=\varepsilon_N\to0
\]
for some fixed $c>0$. For each label let $d\in[-1/2,1/2]$ be the signed shortest turn displacement. Taking $m=1$ gives $|d|\le \varepsilon_N/4$ since $2|\sin\pi d|\ge4|d|$; hence eventually $|d|<1/8$. Write $M=\lfloor cN\rfloor$. If $M|d|\ge1/4$, there is an integer $m\le M$ with $m|d|\in[1/8,1/4]$ (take $m=\lceil1/(8|d|)\rceil$, using $|d|\le1/8$ and $M|d|\ge1/4$), contradicting the vanishing norm supremum. Thus $M|d|<1/4$ for every label eventually. At the single last clock $m=M$ the same elementary sine inequality gives $4M|d|\le\varepsilon_N$. Consequently the max unfolded displacement is $o(1)$. A common-origin count in any fixed interval can differ only if some label is within that unfolded maximum displacement of an endpoint; exact mean intensity one and a union bound give probability at most four times the displacement. For finite collections of intervals the same holds. This transfers every fixed common-origin weak point-process limit. We do not assert this converse for arbitrary noncommuting matrices nor the sufficiency of knowing two scalar moments at a linear time.

**Scientific boundary and lineage.** A shorter observation model based on $O(1/\log N)$ comparison and exact native prefix already occurs in the checked tagged-universality theorem, and the finite trigonometric moment inverse is from the prior recovered low-trace surgery. The new point is a sharp upgrade from actual logarithmic word range to **any** strictly sub-Heisenberg uniform query horizon, centered at the actual native spectrum with arbitrary gap geometry, preservation of determinant and true moment prefix, and full-intensity fixed-multiplicity alternatives preserving all available count moment UI and the strong soft-energy condition. The adaptive hybrid estimate is elementary trace distance calculus, not claimed new quantum complexity machinery. One must still estimate a genuinely microscopic, Heisenberg-sensitive native quantity, or exploit the literal algebraic/dynamical input in a way that is not stable in this query model. The actual J₂ and BGS limits are not evaluated.
