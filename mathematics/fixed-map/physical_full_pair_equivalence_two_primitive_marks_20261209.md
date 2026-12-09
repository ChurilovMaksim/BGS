# The microscopic pair law is equivalent to one two-mark energy law

9 December 2026. **Exact reduction for the original kicked cat.**
The unmarked factorial CUE pair law along odd dimensions is equivalent to
a positive-time limit for two specified, opposite Weyl insertions on
compatible noncentral fibres. The criterion holds at the literal coupling
and, with the normalization stated below, for varying couplings in the
documented small hyperbolic interval. It does not evaluate these marked
energies or prove a microscopic pair law. In particular it says nothing
about higher factorial moments or full point-process convergence.

## 1. Statement

Use the [centered marked readout](physical_same_time_low_weyl_mark_readout_20261209.md)
notation: \(L=S^{-1}\), \(C=L^{-\mathsf T}\), \(H=\log(3+2\sqrt2)\),
with plane evolution \(V\), standard-fibre matrix \(U_N\), and fibres \(E_x\).
For \(m\ge1\) set
\[
 x_{m,j}=(C^m-I)^{-1}(0,j)\pmod{\mathbb Z^2},\qquad
 Y_{m,N}=\frac12\sum_{j\in\{-1,1\}}
 \operatorname{Tr}_{E_{x_{m,j}}}\!\left[V^m W(-j e_1/N)\right].
\]
These two fibres are noncentral. At \(m=1\) they coincide as torus
points, but the two Weyl insertions are distinct. All traces use the
same plane metaplectic convention. A common phase in \(Y_{m,N}\)
has no effect on its squared modulus.

There is a positive normalization \(\mu(\tau)\), specified in §3,
bounded away from zero in the parameter interval. For any sequence of
real \(\tau_N\) with \(|\tau_N|\le 2\pi\,10^{-12}\), the original ordinary
factorial pair law is equivalent to
\[
 \frac{1}{N^2\mu(\tau_N)^2}
 \sum_{m\ge1}|Y_{m,N}(\tau_N)|^2\,\delta_{m/N}
 \ \Longrightarrow\ \min(t,1)\,dt
 \quad\text{vaguely on }[0,\infty).
 \tag{1}
\]
Here the ordinary pair law means vague convergence near the unfolded
origin of the periodized ordered factorial difference measure, with
normalization \(N^{-1}\), to
\([1-(\sin(\pi s)/(\pi s))^2]\,ds\). Testing (1) **at** \(t=0\) is
necessary: an extra atom from \(m=o(N)\) must be excluded. There is no
\(m=0\) summand in (1). A single positive-time unsymmetrized mark, or
evaluation on just one Heisenberg window, is not asserted sufficient.

## 2. A common endpoint operator at both time parities

Let \(r=\lfloor m/2\rfloor\) and
\(\lambda^r=a+b\sqrt2\), with \(\lambda=e^H\).
In the centered readout use \(y=j(1,0)/(4b)\) for \(m=2r\) and
\(y=j(1,1)/[2(a+2b)]\) for \(m=2r+1\). These lie on the exact native
grid; see [the even and odd denominators](winding_defect_locality.md#6-exact-finite-group-grid-and-the-fourier-quadrature-bound).
Putting \(x=C^r y\) modulo the integer lattice yields
\[
 x=\left(\frac{j}{2\sqrt2}\coth(mH/2),\frac j2\right)\pmod1.
\]
Direct matrix multiplication, using the positive and negative Pell
identities respectively, gives both this formula and
\((C^m-I)^{-1}(0,j)=(j\coth(mH/2)/(2\sqrt2),-j/2)\).
The centered insertion is \(Nv_j=(-j,0)\) at both parities.
The scalar in the readout is
\(\eta_{m,j}=e(j^2\coth(mH/2)/(4\sqrt2 N))\), where
\(e(t)=\exp(2\pi it)\). Indeed in the notation of that proof
\(\Omega(z,L^m z)=b_m(-z_1^2+2z_2^2)\); substitute the two centered
choices and \(b_{2r}=2ab,\ b_{2r+1}=2(a+2b)(a+b)\). In particular
\(\eta_{m,1}=\eta_{m,-1}\). Denote the individually phased traces by \(Z_{m,j}\).
The [integer replay](../../computations/verification/physical_two_primitive_marks_geometry_replay_20261209.cjs)
checks the grid and phase arithmetic across 774 cases of both parities.
It evaluates no trace.

Conjugating the centered interaction word by its Weyl transport and
moving the bare factors by cyclicity expresses \(Z_{m,j}\) as the
untwisted trace of \(\prod_{\ell=0}^{m-1} U(a_\ell)\), in increasing
order from left to right, where
\[
 U(a)=e^{iN\tau\,\mathrm{Op}_N(g(\cdot+a))}M_0,\qquad
 N a_\ell=\frac{j}{1-\lambda^{-m}}
       \big(\lambda^{-\ell}u+\lambda^{-(m-1-\ell)}s\big).
\]
Here
\(u=(1/2,-1/(2\sqrt2))\) and
\(s=-\lambda^{-1}(1/2,1/(2\sqrt2))\).
The formula follows by splitting \(L^{r-\ell}z_y\) into the two
eigenlines. The odd diagonal vector \((1,-1)\) is
\(L^{1/2}(0,-1)/\sqrt2\), so its two normalized projections give the
very same \(u,s\) as at even time.

Write \(U=U_N\). Truncate the early and late tails after \(R\) steps
and use the unmodified \(U\) in the middle. Unitary Duhamel gives
operator error at most \(C|\tau j|\lambda^{-R}\), because
\(\|U(a)-U(a')\|\le CN|\tau|\|a-a'\|\) and the discarded
translations have a geometric sum. Consequently the products
\[
 \begin{split}
 B^E_{j,R}&=U(j u/N)\cdots U(j\lambda^{-(R-1)}u/N)\,U^{-R},\\
 B^L_{j,R}&=U^{-R}U(j\lambda^{-(R-1)}s/N)\cdots U(j s/N)
 \end{split}
\]
converge in norm as \(R\to\infty\), uniformly in \(N\), to unitaries.
Put \(E_{N,j}=B^L_j B^E_j\). Trace cyclicity gives, for every \(m\ge1\),
\[
 Z_{m,j}=\operatorname{Tr}(U^m E_{N,j})
             +O(N|\tau j|\lambda^{-\lfloor m/2\rfloor}).
 \tag{2}
\]
In particular the edge operator is independent of \(m\), including
its parity. This estimate does not by itself permit dropping the
edge operator on the Heisenberg trace scale. At zero coupling all
phased \(Z_{m,j}\) are exactly the bare central trace.

## 3. Classical symbol and the diagonal weights

For fixed \(w\), the real translated symbol satisfies, in operator norm,
\[
 N\big(\mathrm{Op}_N(g(\cdot+w/N))-\mathrm{Op}_N g\big)
       =\mathrm{Op}_N(w\cdot\nabla g)+O_w(N^{-1}).
\]
The relative kick \(Y(v)=e^{-iv\tau N\mathrm{Op}_N g}
e^{iv\tau N\mathrm{Op}_N(g(\cdot+w/N))}\) thus evolves with a
bounded interaction-picture generator. Fixed-time Egorov identifies
it, uniformly on \(0\le v\le1\), with the Weyl quantization of
\(i\tau\) times the real transported derivative of \(g\), up to a
norm error going to zero. The smooth scalar exponential of its
time integral solves the leading symbol equation; the fixed-time
Weyl product formula and Duhamel give the corresponding operator
norm approximation. Only bounded time is used here. Relevant
model inputs are [fixed-word Egorov, (F8)](literal_fixed_word_freeness.md)
and [the fixed-model normalization](fixed_model_symmetry_theorem.md#2-classical-theorem).

For a fixed \(R\) this identifies the principal symbol of
\(B^L_{j,R}B^E_{j,R}\) with \(\exp(ij\Phi_{\tau,R})\), for a
real smooth \(\Phi_{\tau,R}\) independent of \(j\). It is a sum
of transported directional derivatives from the two edges. Each
term has mean zero by area preservation and size bounded by a
constant times \(|\tau|\lambda^{-\ell}\).
The phases converge uniformly to a real continuous \(\Phi_\tau\).
The finite-\(R\) approximations and the operator tail in §2 give
\(\|E_{N,-1}-E_{N,1}^*\|\to0\) and
\[
 \mu(\tau)=\int_{\mathbb T^2}\cos\Phi_\tau.
\]
The zero mean of \(\Phi_\tau\) also gives
\(\int e^{i\Phi_\tau}=1+O(\tau^2)\). The elementary norm estimate
in §2, using the fixed finite Fourier symbol, gives
\(\|E_{N,\pm1}-I\|\le C|\tau|\) with a constant that keeps the
Hermitian part uniformly positive throughout the stated interval.

Let \(A_N=(E_{N,1}+E_{N,-1})/2\), and in any orthonormal eigenbasis
of \(U_N\) write \(\langle a,A_Na\rangle=u_a+i v_a\).
Then \(u_a\ge c>0,\ \max_a|v_a|=o(1)\), and
\[
 N^{-1}\sum_a |u_a-\mu(\tau)|^2\longrightarrow0 .
 \tag{3}
\]
For a fixed smooth finite-edge symbol, average the quantized observable
over a fixed number \(T\) of quantum iterates, which preserves its
diagonal entries in this basis. The normalized squared diagonal norm
is bounded by the normalized squared Hilbert–Schmidt norm. Egorov
and Weyl trace correspondence give the classical \(L^2\) variance of
the corresponding length-\(T\) average. Ergodicity sends it to zero
as \(T\to\infty\), and the fixed-\(R\) tail then proves (3).
No simplicity assumption is needed.

## 4. Positive times and the ordinary factorial measure

First replace the phased average of the two \(Z\)'s by
\(\operatorname{Tr}(U^m A_N)\). Equation (2) bounds the difference
of their squared moduli divided by \(N^2\) by a summable envelope
\(C|\tau|\lambda^{-\lfloor m/2\rfloor}\). For each fixed \(m\ge1\),
both normalized traces tend to zero: the relative fixed-length words
have order-zero symbols as in §3, and quantum ergodicity reduces
their normalized trace against \(U^m\) to a scalar multiple of the
[fixed-time normalized trace tending to zero](fixed_time_wavepacket_trace_bound.md).
Thus dominated convergence gives an \(o(1)\) error in total variation
on any compact time band. This argument does not assume any estimate
at growing Heisenberg time.

Let \(T_m(b)=\sum_a b_a e^{im\theta_a}\). For a cutoff \(M\asymp N\)
let \(S_+(b)\) be the \(N^{-2}\)-normalized nonnegative Fejér
weighted sum of \(|T_m(b)|^2\) over \(0\le m<M\), and \(S_\pm(b)\)
the corresponding sum over both signs. With
\(t_N=\max_a |v_a|/u_a=o(1)\), positivity of the inverse Fejér kernel
gives
\[
 S_+(v)\le S_\pm(v)\le t_N^2 S_\pm(u)\le 2t_N^2 S_+(u).
\]
The positive-time weighted \(\ell^2\) triangle inequality implies
that \(S_+(u+i v)\) and \(S_+(u)\) are asymptotically comparable.
Dominating a compact time weight by a larger Fejér cutoff and using
Cauchy–Schwarz shows their positive-time energy integrals differ by
\(o(1)\) whenever either is locally bounded. The \(m=0\) terms
agree asymptotically by (3). This step is why two opposite marks,
rather than pretending a complex one-mark energy is even, suffice.

For the real weights \(u_a\), multiply each ordered factorial pair of
eigenangles by \(u_a u_b\). The weighted spatial measure converges to
\(\mu^2\) times the ordinary CUE pair density if and only if the
unweighted one converges to that density. Indeed either convergence,
with \(u_a\ge c\), bounds the limsup of the normalized ordinary number
of distinct close pairs within \(\delta\) by \(C\delta^3\); use a
nonnegative smooth cutoff and the quadratic repulsion of the target
density at zero. Partition the unfolded circle of length \(N\) into
cells of width between \(\delta/2\) and \(\delta\). Let \(n_k\) be
the cell counts and \(b_k\) the counts of labels with
\(|u_a-\mu|>\varepsilon\), a set of size \(o(N)\) by (3).
Then \(\sum n_k^2\le N+P_\delta\) and
\(\sum b_k^2\le o(N)+P_\delta\), where \(P_\delta\) is the
close factorial count. Cauchy–Schwarz over the \(O_R(1/\delta)\)
allowed cell offsets bounds the normalized pairs in a compact interval
of size \(R\) with a bad endpoint by \(O_R(\delta^{1/2})\) in limsup.
On good–good pairs the difference from weight \(\mu^2\) is
\(O(\varepsilon)\) and the compact count is bounded. This proves
local total-variation equivalence by letting the two cutoffs decrease.
No separate uniform-integrability assumption is needed.

Finally let
\[
 \mathcal F_N=N^{-2}\sum_{m\in\mathbb Z}|T_m(u)|^2\,\delta_{m/N}.
\]
Periodic Poisson summation identifies its Fourier transform with the
self-including spatial difference measure, the diagonal contributing
\(N^{-1}\sum u_a^2\to\mu^2\). The \(m=0\) atom also tends to \(\mu^2\).
The CUE target in time is therefore
\(\mu^2[\delta_0+\min(1,|t|)\,dt]\), using the Fourier transform
of the squared sinc. The Fourier tails here need no extra hypothesis.
Bounded time energy at a Fejér cutoff of order \(N\) implies a
bounded normalized sum of squared unit-cell occupancies (the kernel
is at least \(cN\) on a fixed neighborhood of the spatial origin).
Conversely local spatial tightness implies the same bound. Cauchy–
Schwarz bounds the spatial measure on every translated unit interval.
The shifted normalized Fejér energy at any carrier also stays bounded:
its inverse kernel is the unshifted positive kernel times a phase,
and positive real \(u_a\) allow the absolute bound. Kernel decay and
the spatial interval bound then give uniform translated unit-interval
bounds in time. These bounds justify the Schwartz tails on both sides.
Combining these observations with evenness for \(u\) proves (1).

## 5. Varying real couplings

The underlying classical kick time is \(\kappa=\tau/(2\pi)\).
For \(|\kappa|\le10^{-12}\), the
[fixed-model bounds](fixed_model_symmetry_theorem.md#2-classical-theorem)
give an area-preserving Anosov map, with the bare ergodic cat at
\(\kappa=0\). The finite-time symbol estimates and the edge tail
bound just used are uniform on this compact coupling interval.
The classical finite products vary continuously with \(\tau\), as do
\(\Phi_\tau\) in uniform norm and \(\mu(\tau)>0\).
For any potentially failing subsequence in the variance limit or in
the fixed-\(m\) normalized-trace step, first extract
\(\tau_N\to\tau_*\). With finite \(R,T\), use uniform semiclassical
estimates and continuity for the fixed classical test at \(\tau_*\);
then use area ergodicity at \(\tau_*\) and send \(R,T\) to infinity.
Fixed-time normalized traces use the isolated classical fixed points
at the limiting coupling and the same finite-time calculus.
Neither uniform continuity in the quantum operator norm as a
function of \(\tau\) nor a uniform rate of long-time mixing is assumed.
The remaining arguments are uniform elementary estimates. Thus
rowwise division by the moving \(\mu(\tau_N)^2\) gives the claimed
criterion even for oscillating or vanishing coupling sequences.
