# Two-ended Dirichlet scattering for the whole unmodified quantum evolution

**BGS-TRACE-511 (scoped).**

Take the actual literal odd-dimensional native $U_N$, $\tau=10^{-80}$.
The following uses a second, explicitly distinguished endpoint convention
for the geometry of the [open arc](physical_native_mixed_dirichlet_arc_echo.md).
The result concerns the entire $N^2$-dimensional Hilbert–Schmidt operator
$\operatorname{Ad}(U_N^\ell)$, not an ensemble and not just the
principal Dirichlet label. The conclusion is a geometrically sparse
representation of its individual Weyl matrix elements and of the full
channel in diamond norm, **not an evaluation** of the surviving complex
amplitudes.

## 1. Center both endpoint differences before harmonic interpolation

Write $u_0=0,u_1=1,u_{j+1}=6u_j-u_{j-1}$, $u=u_\ell$,
$v=u_{\ell-1}$, $\beta=v/u$, $\ell\ge2$. For *all* matrix units at
both ends choose $A=[x_0-y_0]_N$, $B=[x_\ell-y_\ell]_N$, where the
brackets are the unique centered odd-grid difference. Keep the
interior centered raw force $r_i=[6D_i-D_{i-1}-D_{i+1}]_N$ and the
other terms of the open harmonic formula. Its genuine canonical
label $t\bmod u$ is equivalently
\[
        t=\frac{uD_1-vA-B-\sum_{i=1}^{\ell-1}u_{\ell-i}r_i}{N}
                  \pmod u .                                        \tag{1}
\]
Any integer representative of $D_1$ gives the same answer; the numerator
is divisible by $N$ by the modular Dirichlet recurrence. Denote the
original signed subtotal superoperators by $Z(t)$, so
$\sum_t Z(t)=\operatorname{Ad}(U^\ell)$ exactly. This is a fixed
partition common to **every** input/output test. It is not the earlier
unwrapped-*endpoint* CPTP principal channel: centering both numerical
end differences can move the label of a path by an integer multiple of
$v$ or 1. It is useful here precisely for its better Weyl symmetry.

Let $C_s(X)_{xy}=e_N(s[x-y]_N)X_{xy}$, $s\in\mathbb R$. These are
unitaries on Hilbert–Schmidt space. If $s$ is not integral, they need
*not* be positive or be adjoints of unitaries. For the ordinary-half
Weyl $W_{k,z}h(x)=e_N(k(x+z/2))h(x+z)$ with centered $z$, they act by
$C_s W_{k,z}=e_N(-s z)W_{k,z}$. In the [arc Fourier construction](physical_native_mixed_dirichlet_arc_echo.md#1-one-cyclic-group-and-one-coherent-unitary-per-open-arc)
replace only the two endpoint diagonal adjoints by these $C_s$. For
integer $c$, the resulting unwrapped characteristic superoperator
$P(c)$ is an HS unitary: its interior is an adjoint of the same
real-translated native kick product with the interior site multiplier.
At $c=0$ it is the unchanged $\operatorname{Ad}(U^\ell)$. Its inverse
Fourier coefficients will be denoted $H(t)$. The complete $s$-linear
translation calculation and local alias argument of the open arc give
\[
 \sup_c\left\|\sum_t e(ct/u)Z(t)-P(c)\right\|_{2\to2}
          \le 2[(1+2e^{-2.39N})^{\ell-1}-1].                       \tag{2}
\]
Indeed one may first undo the earlier separable endpoints and then
apply the two centered HS unitary multipliers. This changes neither
the uniform HS tail bound nor the exact force congruence. Alternatively
repeat the local expansion directly at fixed end positions. The
$2\to2$ estimate follows from its unitary-word proof in HS norm;
no diamond contraction of a noninteger $C_s$ is asserted. An all-clean
version has the earlier $3[(1+2e^{-\delta N/50})^{\ell-1}-1]$ bound,
$\delta=10^{-75}$. There is no separate unconditional positivity claim
for the centered $H(0)$ or the raw $Z(t)$.

## 2. Two endpoint windows from the exact integer shooting

In the finite Weyl–Lie expansion let $h_i=(p_i,w_i)$ be the total
integer kick jump, $H_i=4p_i-3w_i+w_{i+1}$. On Weyl endpoints
$(k,z)\to(k',z')$ the centered differences are the two fixed integers
$A=-z,B=-z'$, independently of the position representatives. Choose
$0\le t<u$. The $c$-average selecting $H(t)$ is exactly equivalent
to the existence of an integer forced lift
\[
 d_0=A,\quad d_\ell=B+Nt,\qquad
       6d_i-d_{i-1}-d_{i+1}=H_i,\qquad d_i=-z_i\pmod N
\]
of the true finite Weyl path. In particular with $G$ its positive
Dirichlet Green operator,
\[
 d_1=\beta A+(B+Nt)/u+(GH)_1,\quad
 d_{\ell-1}=A/u+\beta(B+Nt)+(GH)_{\ell-1}.
\]
The entrance and exit finite frequencies satisfy, respectively,
\[
   4k=-d_1+3A-w_1\pmod N,\quad
   4k'=d_{\ell-1}-3B+4p_\ell-3 w_\ell\pmod N.                    \tag{3}
\]
These are exact integer equations modulo $N$, not a physical hyperbolic
trajectory assumption. They follow from
$T=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)$,
first by $z_1=4k+3z+w_1$, then by applying $T^{-1}$ to the last flight.

Truncate total jumps to $|h|_*=\max(|p|,|w|/\sqrt2)\le J$ in every
kick and call the inverse Fourier operators $H^{(J)}(t)$. Then
$\|H_i\|_\infty\le10J$ and $\|GH\|_\infty\le2.5J$. From (3), a
necessary condition for the selected Weyl matrix element to be nonzero is
\[
 \begin{split}
 \big\|t/u+[4k-(3-\beta)A+B/u]/N\big\|_{\mathbb T}&\le4J/N,\\
 \big\|v t/u+[(\beta-3)B+A/u-4k']/N\big\|_{\mathbb T}&\le11J/N .  \tag{4}
 \end{split}
\]
Here the circular norm is distance to the nearest integer; restrictions
become vacuous if their radii reach $1/2$. Replacing $t$ by $t+u$
does not change (4). Both windows are simultaneous for *any* Weyl
input and output; in particular this is not limited to diagonal
harmonics. The first window alone, slightly widened by $1/(2u)$ to
cover all $B$, works against unrestricted outputs for a fixed input.

## 3. From zero truncated terms to a strongly screened signed union

For definiteness put
\[
 J=\lceil1000|\tau|N+1000\log(2N)\rceil,\quad
 \eta=e^{-88|\tau|N}(2N)^{-100},\quad
 E=\ell\eta(1+\eta)^\ell+2[(1+2e^{-2.39N})^{\ell-1}-1].
\]
The finite native adjoint kick has a weighted total-jump sum of norms
$\le e^{12|\tau|N}$ at weight $1/10$ in $|h|_*$, uniformly after real
symbol translations. Thus ordinary unitary telescoping gives the first
term of $E$ as a uniform characteristic HS error, and (2) gives the
second. Let $I_{k,z;k',z'}\subset\mathbb Z/u$ be the set in (4).
Uniformly in all $N^4$ Weyl pairs,
\[
 \left|\frac1N\operatorname{Tr}\left[W_{k',z'}^*
  \Big(\operatorname{Ad}(U^\ell)-\sum_{t\in I} Z(t)\Big)(W_{k,z})\right]\right|
           \le C(1+\ell)^2 E.                                      \tag{5}
\]
This is the smallness of the *whole excluded signed sum* under its
specified mask, a stronger fact than a per-cell error followed by an
exponential union bound. Indeed a cyclic interval in a group of order
$u$ has normalized Fourier $\ell^1$ norm $O(1+\log u)$ by its geometric
sum (including point or empty intervals). Multiplication by $v$ is
invertible modulo $u$, hence it just permutes Fourier coefficients.
The two-window indicator and its complement therefore have Wiener norm
$O((1+\log u)^2)=O((1+\ell)^2)$. Contract the uniform characteristic
error with this norm. All truncated terms on the excluded set are
zero *before* estimates by (3). An additional filter of uniformly
bounded Wiener norm merely multiplies that norm cost; arbitrary
subsets with exponentially growing Wiener norm are not covered.

Define a linear map $\mathcal B_\ell$ by retaining $\sum_{t\in I}Z(t)$
in each ordered Weyl matrix entry, using the same fixed centered arc
partition in every entry but each pair's own window. Since the
$W_{k,z}/\sqrt N$ form an orthonormal basis, (5) gives
\[
  \|\operatorname{Ad}(U^\ell)-\mathcal B_\ell\|_\diamond
        \le C N^3(1+\ell)^2 E .                                    \tag{6}
\]
Indeed the $N^2$-dimensional HS matrix spectral norm costs at most
$N^2$ times its maximum entry, then diamond comparison costs $N$.
Throughout a polynomial Heisenberg-time range (6) is exponentially
small in $N$ at the fixed pin. The same proof for the all-clean
subtotals changes only the alias term indicated in §1. The constructed
map need not be exactly CP; it is close to the exact original *unitary*
channel. For the ordinary unphased form factor one can simply sum the
$N^2$ diagonal Weyl coefficients, costing $N^2$ rather than the
channel conversion in (6). The resulting surviving sum remains signed
and unevaluated.

## 4. A quadratic cardinal fraction, uniformly in both endpoint pairs

Let $I_1,I_2\subset\mathbb T$ be the two circular intervals in (4),
of normalized lengths $b_1,b_2$ (at most $8J/N,22J/N$ respectively).
Then uniformly in their locations,
\[
          \# I_{k,z;k',z'}=u b_1 b_2+O(1+\ell).                    \tag{7}
\]
Here cardinality counts all Dirichlet labels, whether or not a true
path visits them. For the proof set $\lambda=3+2\sqrt2$ and
$\omega=\lambda^{-1}$. One has the exact identity
$u_{j-1}/u_j=\omega-\lambda^{-j}/u_j$ for $j\ge1$, and consecutive
$u$'s are coprime. In a block of $u_j$ consecutive integers, the
points $t v/u$ are, after translating the initial value, within
$2/u_j$ of the shifted equally spaced $u_j$-grid: compare the block
step to $u_{j-1}/u_j$ via the common $\omega$ and use $j\le\ell$.
Therefore the count in $I_2$ differs from $u_j b_2$ by $O(1)$ per
block, including interval endpoints. Greedy decomposition of an
arbitrary consecutive length $\le u$ uses at most five blocks per
scale since $u_{j+1}<6u_j$ for $j\ge2$ (the harmless $j=1$ ratio
is exactly six). The first interval selects at most two consecutive
integer ranges with total length $u b_1+O(1)$. Summing the block
discrepancy gives (7).

Hence at $\ell\asymp N$ the fraction retained for each full transfer
entry is at most
$176(1000|\tau|+O(\log(2N)/N))^2+O(\ell/u)$; at the literal pin the
limiting upper bound is $1.76\cdot10^{-152}$. This fixed positive
bound does not tend to zero when the coupling is held fixed.
Conversely, using the one-sided window for $k$ nearest $N/8$, $z=0$,
its center tends to $1/2$: the entire evolution of this diagonal unitary
is supplied by an interval separated from the principal label, up to
exponentially small error. To see the output operator bound directly,
use the single widened window independent of output, apply its
$O(1+\ell)$ Wiener norm to (2) on that input, and note the exact output
has operator norm one. This is a physical nonprincipal transport
statement, not a nonzero lower bound on any single geometry or on a
particular scalar trace.

## 5. The singular values of a genuine macroscopic geometry filter

For a circular interval $I$ define the **actual signed** path-sector map
$Z_I=\sum_{t/u\in I}Z(t)$. The whole incoming Weyl spectrum has a
natural one-dimensional coordinate
\[
        x_{\rm in}(k,z)=-[4k+(3-\beta)z]/N\pmod1 .
\]
Set $b=4J/N+1/(2u)$; in the nontrivial case $b<1/2$.
Let $P_{\rm in}$ and $P_{\rm out}$ be HS-orthogonal projectors onto all
Weyl vectors whose coordinate lies respectively farther than $b$
*inside* $I$, or farther than $b$ *outside* $I$. If one such region
is empty take its projector zero. The first equation of (4), uniformly
over $|B|\le N/2$, proves for every retained finite Lie history that
all input vectors in the first subspace keep their full truncated
output, and that all input vectors in the second keep none. Hence
\[
  \|(Z_I-\operatorname{Ad}(U^\ell))P_{\rm in}\|_{2\to2}
          +\|Z_I P_{\rm out}\|_{2\to2}\le C(1+\ell)E=:\epsilon .  \tag{8}
\]
Indeed both sides vanish on their respective truncated tests, using
$1_I$ or $1-1_I$; the uniform characteristic error costs only its
interval Wiener norm. For each fixed $z$ the $N$ values of $x_{\rm in}$
are an equally spaced shifted grid since $\gcd(4,N)=1$. Thus if
$r_i,r_o$ are these two ranks and $r_b=N^2-r_i-r_o$, then
\[
 r_i/N^2\ge |I|-2b-O(1/N),\quad
 r_o/N^2\ge 1-|I|-2b-O(1/N),\quad r_b/N^2\le4b+O(1/N).
\]
By unitary propagation in the first subspace and the min-max principle,
at least $r_i$ singular values of $Z_I$ are $\ge1-\epsilon$; by the
second subspace at least $r_o$ are $\le\epsilon$. At most $r_b$ can
exceed $1+2\epsilon$: after deleting its action on the $r_b$ boundary
vectors, $Z_I$ differs from the partial isometry
$\operatorname{Ad}(U^\ell)P_{\rm in}$ by at most $2\epsilon$.
Consequently all except $O((b+1/N)N^2)$ singular values lie in the
two narrow neighborhoods of zero and one with the prescribed weights,
up to the same boundary fraction. For bounded Lipschitz tests this is
an $O(b+1/N+\epsilon)$ discrepancy (with the norm of the test as
multiplier) from the Bernoulli singular-value law of masses $1-|I|,|I|$.
At fixed nonzero $\tau$, the proved boundary tolerance has a fixed
positive $O(|\tau|)$ limit; it is not an exact limiting law. These
are singular values of a signed path-geometry *filter*, not eigenphases
of the Floquet unitary.

The exit-only mask $v t/u\in I'$ similarly gives principally the
outgoing Weyl coordinate $x_{\rm out}(k',z')=[4k'-(3-\beta)z']/N$
with buffer $11J/N+1/(2u)$. A rectangle $t/u\in I,\ vt/u\in I'$
therefore agrees with the corresponding restricted block of the true
quantum transfer up to $O((1+\ell)^2 E)$ on all input/output subspaces
separated from the two boundaries. This does not claim that the
*overlap* of transported incoming and outgoing subspaces is that of
an independent pair of projections.

There is a complementary per-label rank statement. At fixed $t$, the
truncated $H^{(J)}(t)$ is zero on incoming frequencies farther than
$4J/N+1/(2u)$ from $t/u$ and is supported on outgoing frequencies
within $11J/N+1/(2u)$ of $vt/u$. Its entrance and exit subspaces have
dimensions at most $N^2(8J/N+1/u+2/N)$ and
$N^2(22J/N+1/u+2/N)$, respectively, each capped at $N^2$. The actual
$Z(t)$ is within $E$ in HS operator norm of this low-rank map by a
single normalized inverse Fourier coefficient. This does not control
an arbitrary coherent union of labels.

## 6. A positive geometry–Weyl coupling with two uniform marginals

The unwrapped label has a short exact description for Weyl histories:
start at the centered second coordinate $z$ and any integral lift of
$k$, and iterate $T$ plus the actual ordered integer kick jumps. If
$\widetilde z_\ell$ is the exit second component and $z'$ its centered
residue, then
\[
                    t_H=-(\widetilde z_\ell-z')/N\pmod u.
\]
Indeed $d_i=-\widetilde z_i$ is the forced integer lift with terminal
$B+Nt_H$; changing the input $k$ by $Nq$ changes the exit by
$4uNq$, preserving the label. In the bare case there are no jumps or
centered-force aliases. Every input Weyl then has *one* winning $t$
and *one* output Weyl, namely its exact metaplectic image (including
the ordinary midpoint reduction sign). Therefore for **every** subset
of centered labels, even on short arcs, the bare sum is exactly the
bare unitary on an orthogonal selected Weyl subspace and zero on its
complement. The physical small-kick estimates above are not based on
assuming that this exact rank identity survives for nonzero kick.

Since each $P(c)$ is an HS unitary, not just bounded, Fourier inversion
gives the separate exact operator identities
\[
 \sum_t H(t)^*H(t+s)=\delta_{s0}I_{\rm HS},\qquad
 \sum_t H(t+s)H(t)^*=\delta_{s0}I_{\rm HS} .                        \tag{9}
\]
Here the $*$ denotes Hilbert-space adjoint of the superoperator, not
complex conjugation of an individual path amplitude. With
$e_i=W_{k,z}/\sqrt N$ and $e_j=W_{k',z'}/\sqrt N$, the weights
\[
        p(i,j,t)=N^{-2}|\langle e_j,H(t)e_i\rangle_{\rm HS}|^2
\]
are a genuine probability with **both** Weyl marginals uniform on
$N^2$ labels. Replacing $H$ by the original signed geometric $Z(t)$
gives nonnegative weights of total mass $1+O(E_A)$ and normalized
total variation discrepancy $O(E_A)$, where $E_A$ is the alias term
of (2). In fact normalized Parseval and (2) give
$N^{-2}\sum_t\|H(t)-Z(t)\|_{\rm HS}^2\le E_A^2$ (HS norm here for
the whole matrix on HS space); apply Cauchy–Schwarz to the difference
of squared scalar entries. Using the full $E$ and $H^{(J)}$ instead,
the entire excluded two-ended region has original positive square
mass at most $E^2$ *before normalization*, since its truncated entries
are exactly zero. This last result allows **any** subregion of those
excluded cells, with no price for the number of cells; it is a
statement about square power, distinct from (5)'s signed union bound.

For example consider the first or second circular coordinate
$t/u$, $vt/u$ under the marginal positive geometry law. The first is
coupled by (4) within $4J/N+1/(2u)$ of the incoming coordinate
$x_{\rm in}$ except with probability $O(E^2)$ for the unwrapped law
(or raw normalized law with a conservative additional $O(E_A)$).
The second is similarly within $11J/N+1/(2u)$ of $x_{\rm out}$. On
each fixed second Weyl coordinate, either of these endpoint variables
is an equally spaced $N$-grid, hence admits a coupling to circular Haar
within $1/N$. The two separate Wasserstein-1 discrepancies with Haar
are therefore at most $4J/N+1/(2u)+1/N+O(E^2+E_A)$ and respectively
$11J/N+1/(2u)+1/N+O(E^2+E_A)$. No independence between the two
circular coordinates, uniformity of each individual $p(t)$, or law
of individual eigenphases follows. This is the power of genuine
coherent coordinate sectors, not a probability on individual raw paths.
