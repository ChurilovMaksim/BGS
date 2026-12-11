# Four physical Dirichlet sheets: depolarization in the integer sheet and uniform domination in all labels

**BGS-TRACE-505 (scoped).**

Fix the genuine odd-$N$ native quantum cat with $\tau=10^{-80}$ and use
[the original Dirichlet arc](physical_native_mixed_dirichlet_arc_echo.md),
including its unwrapped channel $\Phi_\ell=u_\ell^{-1}\sum_c\operatorname{Ad}E_\ell(c)$,
its exact Fourier coefficients $\mathcal H_\ell(t)$, and true raw
coordinate coefficients $\mathcal Z_\ell(t)$. Here $u_0=0,u_1=1$,
$u_{j+1}=6u_j-u_{j-1}$, and $\mathcal D(X)=\operatorname{Tr}(X)I/N$.
Choi matrices are **unnormalized**, $J(\operatorname{Ad}V)=|V\rangle\langle V|$
with $\|V\|_{\rm HS}=\sqrt N$; $J(\mathcal D)=I/N$ and the corresponding
normalized Choi state is $J(\mathcal D)/N=I/N^2$.

**Theorem.** There is an explicit convex combination $\Theta_\ell$ of
four finite random-unitary channels, one of them $\Phi_\ell$, such that
for absolute constants $C,K$ at the literal pin, for every $\ell\ge2$,
\[
 0\le_{\rm CP}\Phi_\ell\le_{\rm CP}4\Theta_\ell,
 \qquad \|\Theta_\ell-\mathcal D\|_\diamond
        \le C(1+N+\ell)^K 8^{-\ell}.                               \tag{1}
\]
The first relation is *complete positivity of the differences*. Thus,
for example when $\ell/\log(2N)\to\infty$, with $\epsilon_{N,\ell}$
superpolynomially small in $N$,
\[
 \begin{split}
 &\Phi_\ell\le_{\rm CP}(4+\epsilon_{N,\ell})\mathcal D,\qquad
 \|\Phi_\ell-\mathcal D\|_\diamond\le 3/2+\epsilon_{N,\ell},\\
 &\|J(\mathcal H_\ell(t))\|_{\rm op}\le(4+\epsilon_{N,\ell})/N
                     \quad\text{for **every** }t\bmod u_\ell .     \tag{2}
 \end{split}
\]
In particular $\lambda_{\max}(\Phi_\ell(\rho))\le (4+\epsilon)/N$
for every input density matrix, and its own normalized Choi state's
largest eigenvalue is at most $(4+\epsilon)/N^2$. No assumption of
mixing for the other three sheets is made. The factor four belongs to
this original coordinate polarization. These are not assertions of
complete depolarization of $\Phi_\ell$ or of the unmodified spectrum.

## 1. Integer shooting and the exact four-character CPTP filter

Use $W_{(k,c)}f(x)=e_N(k(x+c/2))f(x+c)$ with the **ordinary real half**
and $T=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)$,
so $M_N W_b M_N^*=W_{Tb}$ on all integer lifts. Matrix-unit difference
$x-y$ is **minus** the Weyl component $c$. In the genuine adjoint
expansion let $h_j=(p_j,v_j)$ be the total signed Weyl frequency jump
in kick $j$ after its bare flight. Both the free label map and the
midpoint phases are those of the [native Lie expansion](physical_native_weyl_null_deck_class.md).
Then
\[
 H_i=4p_i-3v_i+v_{i+1},\qquad
 c_{i+1}+c_{i-1}-6c_i=H_i\pmod N.
\]
This follows either from the exact recurrence $z_{j+1}=Tz_j+h_{j+1}$
or from the symbol translations in the [arc character](physical_native_mixed_dirichlet_arc_echo.md).
At fixed numerical endpoints $A=x_0-y_0, B=x_\ell-y_\ell$, the
unwrapped principal condition is precisely a unique *integer* lift $d$
with $d_0=A,d_\ell=B$, $6d_i-d_{i-1}-d_{i+1}=H_i$, and
$d_i\equiv-c_i\pmod N$. Indeed for $\beta_0=\beta_\ell=0$,
$\beta_i=u_{\ell-i}/u_\ell$ on the interior, its first value is
\[
                  d_1=\beta_1 A+B/u_\ell+\sum_i\beta_iH_i .        \tag{3}
\]
The character average as in the shooting formula tests that this is
congruent to $-c_1$ as an *integer* mod $N$. Congruence then propagates.
No bound on $H_i$ or ban on long ordered insertions is needed for (3).

Define $C_i=-d_i$ and for $0\le i<\ell$ set
\[
            K_i=(-d_{i+1}+3d_i-v_{i+1})/4.
\]
Propagate the last $K_\ell$ once by $T$ and the last jump; the forced
recurrence implies $(K_i,C_i)$ follows the exact planar equation at
every step. The class $a_i=4K_i\bmod4$ obeys $a_{i+1}=3a_i\bmod4$.
It is zero everywhere or nowhere. Since $N$ is odd, the zero state
means that this is the unique **full integer Weyl lift** congruent to
the given finite path and with those prescribed spatial endpoints.
For $a_i\ne0$, its physical integer $k_i$ differs from $K_i$ by
$Nb_i/4$ with $Nb_i\equiv-a_i\pmod4$. A finite Moyal sine can then
be order one even for small quarter-integral $K_i$. Applying the
integer estimate below to the other three states is not valid.

Here is the finite positive way to separate them, including all
endpoint signs. For $s=0,1,2,3$ define $\Psi_s$ by the same uniform
$c$-average of unitary adjoints as $\Phi_\ell$, making the following
three replacements in its unitary (with $D(z)_{xx}=e_N(zx)$ and
$V(w)=K(w/N)M_N$ as in the arc theorem):

* add $Ns(3-\beta_1)/4$ to the input $D$ label;
* subtract $Ns/(4u_\ell)$ from the output $D$ label;
* add $(Ns/4)\big((-4\beta_j,3\beta_j-\beta_{j-1})-(0,1_{j=1})\big)$
  to the real $V$ parameter on edge $j$. Leave the interior $D(c)$ unchanged.

Indeed $a_0=3A-v_1-d_1\pmod4$, and
$-\sum_i\beta_iH_i=\sum_j(-4\beta_j,3\beta_j-\beta_{j-1})\cdot h_j$.
On each principal Lie history the three replacements therefore multiply
its scalar by $e(sa_0/4)$. Off the principal selection their multiplier
is still independent of $c$ and the original $c$-average still kills
them. This proves an exact identity, not a weighted guess on paths.
Every $\Psi_s$ is CPTP and unital, $\Psi_0=\Phi_\ell$. Consequently
\[
                 \Theta_\ell=\tfrac14\sum_{s=0}^3\Psi_s
\]
is *exactly* the integer-register signed history sector AND a positive
random-unitary channel. The other three inverse Fourier components
need not be positive. This gives the CP-order half of (1). It also
allows truncation of $\Theta_\ell$ directly on finite real-shift
channels, without a nonuniform infinite-carrier error.

## 2. Dimension-uniform logarithmic mixing on the integer sheet

We record the exact input needed from [the December winding proof,
§§2–4](physical_logarithmic_blank_winding_suppression_2026-12-04.md):
for the zero-deck infinite integer Weyl kick, remove the scalar site
and use the native $T$ followed by its actual ordered Lie kick; the
dyadic weighted $\ell^2$ norm of each such step is at most $1/8$ at
$\tau=10^{-80}$. This holds after cutting the **total kick jump** to
$|h|_*\le J$ and arbitrary aperture compression whenever the one-kick
unweighted tail $\eta\le1$. The weight and its inverse are bounded
by $C(1+R)^4$ on $|z|_*\le R$. In that proof the near transitions
are whole unweighted Hilbert blocks costing at most $12\cdot2^{-8}(1+\eta)$;
the far row/column sums are below $.01$ at $|\tau|\le10^{-65}$. The
relative sine bound applies to each lifted integer label and the kick
is unitary on $\ell^2(\mathbb Z^2)$ by bounded skew-adjointness.
This is the polynomial-weight estimate, not the exponential-weight
absolute-trajectory inequality. In particular signs within the
native kick must be retained for this use.

Let $J=\lceil1000|\tau|N+100\ell+100\log(2N)\rceil$. Uniformly for
every translated real symbol entering the four finite channels and
for the integer lift, the source's weighted sum of jump norms at
exponent $1/10$ is at most $\exp(12|\tau|N)$; hence
$\eta\le e^{12|\tau|N-J/10}\le e^{-10\ell}(2N)^{-10}$.
The $\ell$-fold product of the cut kicks differs in finite
Hilbert–Schmidt operator norm from the true product by at most
$\ell\eta(1+\eta)^\ell$. Unitary direct/seam factors do not alter this.
Averaging over the four characters preserves the bound. There is no
restriction $J<N$: one cuts the **integer jumps of the ordered Lie
series**, not centered representatives of the finite kick matrix.

We give the finite-to-infinite entry identification to rule out a
hidden endpoint or volume factor. For a matrix unit $|x_0\rangle\langle y_0|$,
put $C_0=-A$ and expand as
$N^{-1}\sum_{k\bmod N}e_N(-k(x_0+C_0/2))W_{(k,C_0)}$.
At the output use $C_\ell=-B$ and phase $e_N(k_\ell(x_\ell+C_\ell/2))$.
Replacing $k$ by any integer congruent lift in either expression changes
its phase by exactly the corresponding sign of the ordinary-half Weyl
matrix; this is also immediate by evaluating its single spatial entry.
For a finite cut history selected by (3) and $a_0=0$, the full integer
lift is uniquely $(K_i,C_i)$. Conversely every such lifted path between
$C_0=-A$ and $C_\ell=-B$ gives exactly one selected finite path,
including its endpoint phases and all multi-insertion coefficients.
There is no overcount of initial lifts: for a fixed finite start and
ordered jumps, changing $K_0$ by $Nq$ changes the last $C$ by
$4u_\ell Nq$, forcing $q=0$ if the same real endpoint is prescribed.
Thus this entry is the integer transfer between two phase vectors
supported on the indicated endpoint horizontal lines, with one $1/N$
normalization. In the retained transfer each whole jump is bounded by $J$.

On these cut paths $|H_i|\le10J$ since $|p_i|\le J, |v_i|\le\sqrt2J$.
The positive Dirichlet Green has row sums at most $1/4$ and the
harmonic extension of $A,B$ is bounded by $N$. Thus $|d_i|\le N+3J$;
the displayed formula for $K_i$, and one final exact propagation,
give $|K_i|\le C(N+J)$ throughout, including both endpoints. All
integer histories contributing to this particular entry are therefore
unchanged if every step is compressed to $|z|_*\le R=C(N+J+1)$.
Each endpoint horizontal phase vector now has $\ell^2$ norm at most
$C\sqrt R$. Paths on $N\mathbb Z^2$ cannot mix into other residue
classes through the Moyal sine. Since $|A|,|B|<N$, such an endpoint
requires $A=B=0$, and its bare recurrence $C_\ell=4u_\ell K_0=0$
then forces $K_0=0$. This unique scalar trajectory contributes
$1/N$ exactly on these diagonal endpoints, giving $\mathcal D$.
All the rest can be compressed away from $N\mathbb Z^2$ at every step.
By bounded polynomial reweighting only at the two ends of the full
product, the absolute value of each nonscalar *signed entry* is at most
\[
                  C R^9,8^{-\ell}/N .                              \tag{4}
\]
This did not remove the other sheets by taking an unjustified unsigned
bound or use any mixing of the fractional carriers.

The $N^2$-by-$N^2$ superoperator has Hilbert–Schmidt $2\to2$ norm at
most $N^2$ times its maximum entry magnitude. Furthermore
$\|F\|_\diamond\le N\|F\|_{2\to2}$ by testing ancilla dimension $N$
and comparing Schatten norms on input/output. Combining (4) and the
finite truncation norm gives (1), e.g. with $K=12$. This proof works
without an upper bound on the clock; for the true raw-label conclusions
one must separately respect the particular alias window invoked below.

## 3. What the full channel and mixed arc tests now obey

Set $D_{N,\ell}=\|\Theta_\ell-\mathcal D\|_\diamond$. Testing the
normalized maximally entangled vector shows
$\|J(\Theta_\ell)-I/N\|_{\rm op}\le N D_{N,\ell}$. Hence complete
positivity gives $J(\Phi_\ell)\le (4+4N^2D_{N,\ell})I/N$. Writing
$r=4+4N^2D_{N,\ell}$, $(r\mathcal D-\Phi_\ell)/(r-1)$ is a CPTP
channel, so $\|\Phi_\ell-\mathcal D\|_\diamond\le2(1-1/r)$.
For arbitrary input states this order bounds the output largest
eigenvalue and, with arbitrary ancillary systems, the full CP comparison
continues to hold. A precise optional information reading is the
channel max-relative entropy $D_{\max}(\Phi_\ell\|\mathcal D)
=\log_2\inf\{s:\Phi_\ell\le_{\rm CP}s\mathcal D\}\le\log_2r$;
no unqualified statement about every capacity follows from the symbol
“two bits.”

For *all* $t$, Cauchy–Schwarz on the finite average of
$|E_\ell(c)\rangle\langle E_\ell(c)|$ with its unimodular character
gives $|v^*J(\mathcal H_\ell(t))w|\le
[v^*J(\Phi_\ell)v\;w^*J(\Phi_\ell)w]^{1/2}$, even when the channel
is not self-adjoint. This proves (2). In an optimal $e$-fragment mixed
sewing whose individual lengths satisfy $\ell_f/\log(2N)\to\infty$,
the inverse transform at **any** joint label is the contraction of
$\bigotimes_f J(\mathcal H_{\ell_f}(t_f))$ between the positive and
negative wiring vectors. Each has Euclidean norm $N^{e/2}$: its entries
enforce a permutation of the $e$ input/output indices. Thus its absolute
value is at most $(4+o(1))^e$ at every joint label for fixed $e$.
For the true $Z(\mathbf t)$, and its all-clean version, add the uniform
Fourier alias error from the [mixed Dirichlet theorem](physical_native_mixed_dirichlet_arc_echo.md);
on any polynomial clock range this is exponentially small. The true
coordinate-labeled channels are not asserted exactly CP.

For a general bounded *dual* test, the same bound follows by
Cauchy–Schwarz between the two color trace products: the mean square
of each one-color circuit is its same-wiring contraction of the
positive $\bigotimes_f J(\Phi_{\ell_f})$. For the three-arc wiring
$\operatorname{Tr}(YX)\operatorname{Tr}Z\,\overline{\operatorname{Tr}X\operatorname{Tr}(ZY)}$,
one may even leave $Y$ short and condition on its value. Independence
of the two averaging **variables** for $X,Z$ and the positive bound
$\mathbb E|\operatorname{Tr}(BX)|^2\le(4+o(1))\|B\|_{\rm HS}^2/N$
(and likewise for $Z$) gives at most $16+o(1)$ for every joint Fourier
coefficient when just $X,Z$ are long. This is a dimension-free bound
on named geometric contributions, not a bound for an unrestricted sum
over their exponentially many labels. The complete unphased Heisenberg
comparison remains open.

## 4. Almost all diagonal harmonics are erased, even against unrestricted outputs

In (1) choose instead $J'=\lceil1000|\tau|N+1000\log(2N)\rceil$ for just
the register test, with tail $\eta'\le e^{-88|\tau|N}(2N)^{-100}$.
Let $P_{\rm safe}$ be the Hilbert–Schmidt orthogonal projection onto the
span of diagonal Weyls $W_{(k,0)}$ whose residue is at circular
distance strictly greater than $3J'+N/(4u_\ell)$ from each of
$N/4,N/2,3N/4$ on the circle of length $N$. Then
\[
 \|(\Phi_\ell-\mathcal D)P_{\rm safe}\|_\diamond+
 \|P_{\rm safe}(\Phi_\ell-\mathcal D)\|_\diamond
 \le 2N D_{N,\ell} +4N\ell\eta'(1+\eta')^\ell .                  \tag{7}
\]
For any polynomial clock regime with $\ell/\log(2N)\to\infty$ the
right side is superpolynomially small in $N$. In particular the first
bound applies to a diagonal Fourier input measured by **any** output,
and the second to any input measured by a safe diagonal harmonic,
with arbitrary ancillary systems in the indicated norm. There is no
claim of exact erasure of a whole trajectory selected inside a bin.

Indeed, for a diagonal input $A=0$, (3) and the $1/4$ row bound give
$|d_1|\le |B|/u_\ell+2.5J'$. Hence $|K_0|\le N/(4u_\ell)+J'$.
Summing the matrix-unit input expansion against the chosen diagonal
Weyl character fixes its true initial finite Fourier frequency $k$,
because $A=0$ identically, not just modulo the grid. A nonzero
register would then place $k$ inside one of the three excluded bands.
In the reverse direction $B=0$ gives
$|d_{\ell-1}|\le N/u_\ell+2.5J'$. The inverse last step gives
$4K_\ell=3C_\ell-C_{\ell-1}+4p_\ell-3v_\ell$, so the stated larger
radius excludes every nonzero register at an output harmonic. Thus
$(\Phi^{(J')}-\Theta^{(J')})P_{\rm safe}=0$ and
$P_{\rm safe}(\Phi^{(J')}-\Theta^{(J')})=0$ exactly. The finite
$2\to2$ truncation error and $\|P_{\rm safe}\|_{2\to2}=1$ yield (7),
using $\|F\|_{2\to2}\le N\|F\|_\diamond$ if needed; more directly the
$\Theta-\mathcal D$ terms have diamond norm at most $N D_{N,\ell}$
by composition with $\|P_{\rm safe}\|_\diamond\le N$.
On the Heisenberg band the number of excluded original harmonics is at
most $18J'+O(1+N/u_\ell)$; at the literal pin the limiting relative
upper bound is $18000\cdot10^{-80}$, not zero for a permanently fixed
nonzero kick.

A true native history shows why these carrier bands cannot be removed
by geometric exclusion alone. Put $4k=1\bmod N$ and start at the
diagonal Weyl $(k,0)$. Insert the single native mode $(-1,-1)$ on
odd flights and $(1,1)$ on even ones. Their fixed Fourier coefficients
are nonzero. The true residue alternates $(k,0),(-k,0),\ldots$;
each Moyal sine has modulus $|\sin(\pi k/N)|>0$. Here $H_i=0$,
$d_i=0$ at every time, but the *unique* real shooting frequency is
$K_i=(-1)^i/4$, not an integer. It is an actually nonzero term in the
original fixed-kick ordered series for arbitrarily long arcs, on a
quarter carrier; its presence does **not** prevent cancellation of the
full signed sheet.

For arbitrary mixed circuits there is also a simple improvement of the
short-arc caveat after (2). If every positive and every negative cycle
contains at least one long arc, choose one such arc in every positive
cycle and condition on all the other unitaries. The chosen character
variables are independent and distinct, and the remaining unitary
word in each trace has Hilbert–Schmidt norm $\sqrt N$. Thus
$\mathbb E|T_+|^2\le(4+o(1))^p$. Choose a possibly different long
arc per negative cycle to get $\mathbb E|T_-|^2\le(4+o(1))^q$.
Cauchy–Schwarz bounds the full dual expectation with *any* bounded
mask of modulus at most one by $(4+o(1))^{(p+q)/2}$ and in particular
bounds every individual inverse Fourier coefficient. For fixed numbers
of arcs and trace factors, a positive macroscopic lower bound on each
cycle clock automatically provides such an arc in each cycle. This does
not require lower bounds on the lengths of individual little fragments.
Intact matching trace cycles may also be *cut at one common slot* into
an open arc for this Dirichlet-coordinate statement, rather than silently
replacing the periodic shadow observable by the opened one.

The last conditioning argument is uniform under growing order if the
cycle clocks lie in $[aN,bN]$ with fixed $0<a<b$, the number of cycles
$p+q=o(N/\log N)$ and the number of arcs $e=o(N/\log N)$. Every cycle
has an arc of length at least $aN/e\gg\log N$. Thus the bound is
$(4+o(1))^{(p+q)/2}$ with one uniform per-factor error. The total
number of slots is at most $O((p+q)N)$ and the true raw or clean alias
prefactor $N^{p+q}$ is $e^{o(N)}$, absorbed by its fixed exponential
rate. This is still a bound on individual skeletons/bounded dual
tests, not on all of their signed primal sum.
