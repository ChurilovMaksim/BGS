# Mixed trace seams as a finite tensor of physical Dirichlet echoes

**BGS-TRACE-498 (scoped).**

Use the actual native $U=K(0)M_N$ at odd $N$, $\tau=10^{-80}$, and the
[outgoing-seam convention](physical_native_mixed_clock_seam_ward.md).
Delete the $e$ outgoing edges where the positive and negative covers of
$M$ time slots disagree. The remaining graph is made of intact common
cycles and exactly $e$ common directed fragments. If a fragment has
$\ell$ vertices, append its **incoming** seam edge in each color. It is
now a length-$\ell$ arc with $\ell-1$ shifted interior slots; its output
ends at a seam, and its inputs are the correct (possibly different) two
seam predecessors. All $e$ such arcs together use every edge outside
intact cycles exactly once per color. The induced plus and minus
permutations $\rho_+,\rho_-$ of fragment successors specify how to sew
these same $e$ arc matrices into traces. For clarity write all formulas
with no intact cycles; each intact common cycle is an independent
factor handled by the [periodic coordinate-winding bridge](physical_native_coordinate_winding_shadow_bridge.md).

## 1. One cyclic group and one coherent unitary per open arc

Set $u_0=0,u_1=1,u_{j+1}=6u_j-u_{j-1}$, $\lambda=3+2\sqrt2$.
Fix the canonical integer representatives $x,y\in\{0,\ldots,N-1\}$ for
seam positions. Use the actual real differences $A=x_0-y_0$,
$B=x_\ell-y_\ell$ of those representatives, **not** the centered modular
difference. This choice makes the affine origin split between the two
colors. On an open doubled arc let $D_j=x_j-y_j\bmod N$, let $r_j$ be
the centered residue of $6D_j-D_{j-1}-D_{j+1}$ for $1\le j<\ell$, and
let $G_\ell$ be the inverse of $6I-S-S^{-1}$ on the real interior with
zero Dirichlet boundary. The canonical signed arc label is defined by
\[
 q_j=D_j/N-(G_\ell r)_j/N
       -\frac{u_{\ell-j}A+u_jB}{Nu_\ell}\pmod1,
 \qquad q_j=\frac{u_j t}{u_\ell}\pmod1,
 \quad t\in\mathbb Z/u_\ell .                                      \tag{1}
\]
Indeed $6q_j=q_{j-1}+q_{j+1}$ on the torus with $q_0=q_\ell=0$;
homogeneous recurrence from $q_1$ proves cyclicity, including the
trivial group $u_1=1$. The last term in (1) is precisely the real
harmonic extension of the *hybrid* incoming and common outgoing
boundary data. Changing to centered endpoint differences moves the
label by a calculable group element depending jointly on the seam
positions. It cannot silently be dropped from a two-color factorization.

Write $D(v)_{xx}=e^{2\pi i vx/N}$ even for real $v$, and
$V(s)=K(s/N)M_N$ with $K(z)=\exp(iN\tau\operatorname{Op}_N[g(\cdot+z)])$.
For $\ell\ge2$, take an integer $c$, let $n_j=c\,1_{j=1}$ on its
interior, and set
\[
 \theta_0=\theta_\ell=0,\quad \theta_j=c\,u_{\ell-j}/u_\ell,
 \quad s_j=(-4\theta_j,3\theta_j-\theta_{j-1}).
\]
Thus $\theta=G_\ell n$. Define the single finite **unitary**
\[
 E_\ell(c)=D(-\theta_{\ell-1})V(s_\ell)
    [D(n_{\ell-1})V(s_{\ell-1})]\cdots[D(n_1)V(s_1)]D(-\theta_1).
                                                                    \tag{2}
\]
For $\ell=1$ use $c=0,E_1(0)=U$; always $E_\ell(0)=U^\ell$.
The real seam multipliers in (2) are genuine unitary diagonals on
the fixed finite grid, not illicit periodic real-frequency Weyl labels.

Let $\mathcal Z_\ell(t)$ be the true open coordinate superoperator in
label (1), and $\mathcal Z^0_\ell(t)$ its all-clean subdivision
$\max_j|r_j|<\delta N$, $\delta=10^{-75}$. The unrestricted sum is
$\sum_t\mathcal Z_\ell(t)=\operatorname{Ad}(U^\ell)$. Set
\[
 \mathcal H_\ell(t)=u_\ell^{-1}\sum_{c=0}^{u_\ell-1}
       e^{-2\pi ict/u_\ell}\operatorname{Ad}(E_\ell(c)).            \tag{3}
\]
Its principal channel $\Phi_\ell=\mathcal H_\ell(0)$ is a unital,
trace-preserving random-unitary channel. No external random perturbation
of the underlying system was made. Nonzero $t$ terms need not be
positive. For $p_A=e^{-2.39N},p_B=e^{-\delta N/50}$, uniformly in $c$,
\[
 \Big\|\sum_t e^{2\pi ict/u_\ell}\mathcal Z_\ell(t)
         -\operatorname{Ad}(E_\ell(c))\Big\|_\diamond
        \le 2[(1+2p_A)^{\ell-1}-1].                                \tag{4}
\]
For the cleaned vector use the conservative $3[(1+2p_B)^{\ell-1}-1]$.
In particular (3) approximates every individual physical arc channel
by averaging (4), with no division by a small spectral gap.

To verify (4), expand selected incident native kicks as in the
[one-bin Ward identity](general_cat_exact_bin_ward_screening.md).
In the $+4u$ common-shift convention the actual force $6D_j-D_{j-1}-D_{j+1}$
is the positive insertion frequency minus the negative one: an insertion
$(k,l)$ adds $4k-3l$ to its row, $l$ to its column. Call the resulting
integer force $H_j$, so $H_j=r_j+N h_j$ on the one allowed record.
The character of (1) is exactly
\[
 e_N(n\cdot D-\theta_1A-\theta_{\ell-1}B)
           \exp(-2\pi i\theta\cdot H/N)\,e^{2\pi i\theta\cdot h}.
\]
Omit only the final alias phase. The position factors are opposite
in the two colors, including the two seam factors. The linear positive
insertion phase has coefficients $(-4\theta_j,3\theta_j-\theta_{j-1})$;
the other color is its conjugate. These are precisely the ordinary real
symbol translates in (2). For an alias, $|H_j|\ge N/2$; for either
alias or a nonclean residue, $|H_j|\ge\delta N$. Mark only the affected
times, expand their at most four incident kicks per time, and use the
same two exponential weights and local inclusion–exclusion as in the
[alias proof, §2](physical_native_nonliftable_shadow_suppression.md).
Untouched factors in both colors remain unitary, including all real
endpoints; a fixed ordered touched history has just its one forced bin,
whose unfiltered two-sided multiplication has diamond norm one. The
tail factors are $p_A,p_B$ at the literal kick. This proves (4) and its
clean version. Replacing $n$ by $n+(6I-S-S^{-1})v$ for any integer
Dirichlet $v$ multiplies the omitted-alias character by one on its
allowed record: the extra scalar is $e_N(v\cdot(LD-H))=1$, including
the two endpoint corrections. Hence $\operatorname{Ad}(E_\ell(c))$
descends **exactly** to $\mathbb Z/u_\ell$; $E_\ell(c)$ itself is only
claimed to descend projectively.

## 2. Sewing and the exact scalar vacuum

Let $Z(\mathbf t)$ be the signed original mixed subtotal over specified
arc labels. Its unwrapped Fourier transform is the product
\[
 P(\mathbf c)=
   \prod_{C\in\mathrm{cyc}(\rho_+)}\operatorname{Tr}
      \prod_{f\in C}^{\rm path} E_{\ell_f}(c_f)\;
   \overline{\prod_{C\in\mathrm{cyc}(\rho_-)}\operatorname{Tr}
      \prod_{f\in C}^{\rm path} E_{\ell_f}(c_f)},                  \tag{5}
\]
where the later edge multiplies to the left. The global scalars of an
arc cancel as it appears once in each color. Equivalently contract the
tensor product of its adjoint matrices on $\operatorname{End}(\mathbb C^N)$
with the one seam permutation that applies $\rho_+$ to ket factors and
$\rho_-$ to bra factors. These are equivalent by the finite index
trace formula, not an independence assumption. If $p,q$ count the
positive and negative cycles, the uniform difference between the true
Fourier transform of $Z$ and (5) is at most
$2N^{p+q}[(1+2p_A)^{M-e}-1]$ (clean: $3N^{p+q}[(1+2p_B)^{M-e}-1]$):
apply the same local proof on all regular times together; the unfiltered
signed word in (5) is bounded by $N^{p+q}$. The Fourier inverse of
(5) therefore approximates the true vector with this $\ell^2$ error by
Parseval. With fixed $p+q$ the full unfiltered $\ell^1$ error is $o(1)$
when $M\le2.7N$, since $\prod_fu_{\ell_f}\le\lambda^M$ and
$2.7\log(\lambda)/2<2.39$. Do not assert this latter unqualified
$\ell^1$ conclusion for the much smaller clean exponent.

Every adjoint fixes the normalized identity vector
$\Omega=N^{-1/2}\sum_i e_i\otimes\bar e_i$ and its orthogonal
complement separately. Writing $\Pi=|\Omega\rangle\langle\Omega|$,
the tensor of all scalar blocks in (5) is **exactly**
\[
    N^{\#\mathrm{cyc}(\rho_-^{-1}\rho_+)-e}.                      \tag{6}
\]
Indeed this is the overlap of $\Omega^{\otimes e}$ with its mismatched
seam permutation: the equality of bra/ket labels imposes precisely
those cycles. In inverse Fourier space this term is supported only at
all $t_f=0$. No traceless block is thereby estimated.

For $0<a<m$, the positive list $(m+a,m-a)$ and negative list $(m,m)$
have optimal three outgoing seams; no proper equal-total block exists.
With contiguous clock ranges the three arcs have lengths $m,a,m-a$.
Set $X=E_m(c_1),Y=E_a(c_2),Z=E_{m-a}(c_3)$. Formula (5) becomes
\[
 P=\operatorname{Tr}(YX)\operatorname{Tr}Z\;
       \overline{\operatorname{Tr}X\;\operatorname{Tr}(ZY)} .       \tag{7}
\]
Its scalar vacuum is $N^{-2}$. Replacing only the $X,Z$ channels by
$\Pi$ leaves $|\operatorname{Tr}Y|^2/N^2$. This follows twice from the
index identity $\mathbb E[\operatorname{Tr}(UX)\overline{\operatorname{Tr}(UY)}]
=\operatorname{Tr}(XY^*)/N$ whenever $\mathbb E\operatorname{Ad}(U)=\Pi$.
One can realize this contraction exactly by the $N^2$ finite Weyls;
it is not an ensemble postulate for $E_\ell$.

## 3. A seam observable independent of the arc clock

There exists a unitary $B_{c,N}$, independent of $\ell$, for each fixed
integer $c$ such that, uniformly in odd $N$, $\ell\ge2$,
\[
        \|E_\ell(c)-U^\ell B_{c,N}\|
           \le C_g(1+|\tau|)|c|\lambda^{-\ell}.                    \tag{8}
\]
For $c=0$ it is the identity. In particular *exponentially many*
signed character representatives $|c|\le e^{h\ell}$, any
$h<\log\lambda$, admit a common-clock endpoint reduction with
exponentially small error. They do **not** make up the whole dual.

For the proof put $\theta^\infty_0=0$, $\theta_j^\infty=c\lambda^{-j}$
for $j\ge1$, and $s^\infty_j=(-4\theta^\infty_j,3\theta^\infty_j-\theta^\infty_{j-1})$.
Take $Q_1=D(c)V(s_1^\infty)$ and $Q_j=V(s_j^\infty)$ thereafter.
Define $B_{c,N}$ by the norm limit
\[
   \lim_{b\to\infty} U^{-b}Q_b\cdots Q_1D(-c/\lambda).
\]
A real symbol translate costs
$\|V(s)-V(s')\|\le C_g|\tau||s-s'|$ by unitary Duhamel and the
weighted finite Fourier norm; $N$ cancels the scale $1/N$ in $V$.
Hence adjacent partial products differ by $O_g(|\tau c|\lambda^{-b})$
and the limit is unitary. By the exact Binet formula for $u_j$,
$|u_{\ell-j}/u_\ell-\lambda^{-j}|\le C\lambda^{-2\ell+j}$ for
$1\le j\le\ell$, including $j=\ell$. Summing these errors costs
$O(\lambda^{-\ell})$. Also $\|D(v)-D(v')\|\le 2\pi|v-v'|$, so the
outgoing $D(-c/u_\ell)$ and the incoming $D(-\theta_1)$ produce only
the stated error versus $I$ and $D(-c/\lambda)$. This proves (8)
without identifying the real diagonals with finite Weyl operators.
Insertion into (5) costs at most
$2C_gN^{p+q}(1+|\tau|)\sum_f|c_f|\lambda^{-\ell_f}$ by telescoping;
set $c_f=0$ on any short trivial arc. Thus these low Fourier tests of
*actual* Dirichlet shadow labels use just the same original $U$ and one
clock-independent unitary insertion per arc. The result is not a full
inverse Fourier reconstruction using only low characters.

## 4. All bare channels exactly, and a rank obstruction at literal coupling

For $\tau=0$, $\mathcal H_\ell(t)=\mathcal Z_\ell(t)$ exactly. Given
endpoint representatives $x_0,y_0,x_\ell,y_\ell$, $A=x_0-y_0$,
$B=x_\ell-y_\ell$, choose $0\le t<u_\ell$. A necessary and sufficient
condition for nonzero entry is
\[
           u_{\ell-1}A+B+Nt\equiv0\pmod{u_\ell}.                  \tag{9}
\]
When it holds, take $d_0=A$, $d_1=(u_{\ell-1}A+B+Nt)/u_\ell$ and
$d_{j+1}=6d_j-d_{j-1}$; then $d_\ell=B+Nt$. The entry is exactly
\[
 \frac1N e_N\!\left(-8^{-1}\{(3A-d_1)(x_0+y_0)
                           +(3B-d_{\ell-1})(x_\ell+y_\ell)\}\right).
                                                                    \tag{10}
\]
This includes $\ell=1$, $t=0$ and all odd composites. To see it,
translate the free common interior coordinates: the untouched bare
kernel permits only zero force mod $N$. With $r=0$, (1) forces the
interior $D_j$ to be the reduction of the real harmonic interpolation
with endpoints $A,B+Nt$. Integrality at $j=1$ is exactly (9); it then
holds at every site. Each of the $N^{\ell-1}$ choices of the negative
interior path has its unique positive one. The doubled quadratic action
has no interior linear terms since $6d_j=d_{j-1}+d_{j+1}$, and its
real homogeneous quadratic part telescopes to the two endpoints.
This gives the common phase (10) times $N^{\ell-1}N^{-\ell}$. The
$N t$ terminal shift disappears only after reduction in $e_N$.
All but fewer than $4N^2$ whole bare coordinate channels vanish: with
$g=\gcd(N,u_\ell)$ each of the $2N-1$ possible $A$ has at most $2N/g$
values of $B$ satisfying the necessary residue mod $g$, and each then
permits $g$ possible $t$. This count does not extend to the kicked map.

If $\ell\ge 2\lceil\log_\lambda(3N)\rceil+2$, the bare principal
channel is exactly depolarizing. At $t=0$ the two middle consecutive
values of the real interpolation have absolute value $<1$ because
$u_{\ell-j}/u_\ell\le (1-\lambda^{-2})^{-1}\lambda^{-j}$ and
$|A|,|B|<N$. They must be integers in (9), hence both zero and the
entire recurrence is zero. Only $x_0=y_0$ and $x_\ell=y_\ell$ survive,
with coefficient $1/N$: this is precisely $\Pi(X)=\operatorname{Tr}(X)I/N$.
For the *actual* kicked principal channel, unitary telescoping of (2)
then gives the finite bound
\[
      \|\Phi_\ell-\Pi\|_\diamond\le
           \min(2,\,2\ell N|\tau|\sum|\widehat g|).
\]
It is useful in a preasymptotic dimension range only. Equation (4) adds
the indicated alias error for the genuine labeled physical operator.

There is an unconditional obstruction in the other direction at **any**
real coupling: the normalized Choi state of $\Phi_\ell$ is a mixture
of at most $u_\ell$ pure states, whereas that of $\Pi$ is $I/N^2$.
Testing the projector onto its support gives
\[
   \|\Phi_\ell-\Pi\|_\diamond\ge 2(1-u_\ell/N^2)_+,
   \qquad \|\Phi_\ell-\Pi\|_{\rm HS}^2\ge(N^2/u_\ell-1)_+ .
\]
The second norm is the Hilbert–Schmidt norm of the matrix of the
superoperator: reshuffling its entries gives the *unnormalized* Choi
matrix, whose purity yields the inequality. In particular for
$\ell\le(2-\epsilon)\log_\lambda N$ the first distance tends to $2$;
the leading logarithmic threshold is attained above by the bare map.
At fixed nonzero $\tau$ neither this lower bound nor the finite upper
bound proves depolarization over long Heisenberg arcs. The zero
**coordinate** label fixes neither a particular full momentum deck nor
a periodic null lift in the Weyl basis. Treating it as the latter skips
a real obstruction. Nor would control of only the principal arc bins
bound all nonprincipal signed mixed cells required for the factorial
Heisenberg / Sine₂ comparison.

### Sharp arithmetic cutoff and the entire bare principal Choi spectrum

There is an exact refinement of the bare threshold. Index the unnormalized
Choi matrix by $(x_\ell,x_0)$ and $(y_\ell,y_0)$. At $t=0$, (9) makes
its blocks exactly the residue classes of
\[
        (x_\ell,x_0)\longmapsto x_\ell+u_{\ell-1}x_0\pmod {u_\ell}.
\]
All entries within a block have modulus $1/N$, including the positive
diagonals. Positivity (3) and equality in the Gram Cauchy–Schwarz
inequality give rank one per occupied block, without needing to factor
its phases by hand. The normalized Choi eigenvalues are exactly
$|C|/N^2$ for the nonempty classes $C$, plus zeros. The maximally
entangled test distance to $I/N^2$ is thus exactly
$2(1-\#\{C\}/N^2)$, not automatically the full diamond distance.

The bare principal channel is depolarizing iff that residue map is
injective on the square, i.e. iff $N$ is at most the smallest value of
$\max(|d_0|,|d_\ell|)$ on nonzero integral homogeneous recurrence
segments. The strict physical endpoint range is $|d_0|,|d_\ell|<N$.
For $\ell=2k$, writing $t=d_k,s=d_{k+1}-3d_k$, the two endpoints are
$C_k t\pm u_ks$ with $C_k=(\lambda^k+\lambda^{-k})/2$.
Both $t,s$ range independently over the integers and the maximum is
$C_k|t|+u_k|s|$, with minimum $u_k$ on nonzero pairs. For $\ell=2k+1$,
using $t=d_k,s=d_{k+1}$, the endpoints are $a t-b s,a s-b t$ where
$a=u_{k+1},b=u_k$. Their maximum is
$[(a-b)|t+s|+(a+b)|t-s|]/2$. The two integer coordinates have equal
parity, so its positive minimum is $a-b$, attained at $t=s=1$.
In particular the exact answer, including all odd composite dimensions,
is $N\le u_k$ at even clocks and $N\le u_{k+1}-u_k$ at odd clocks.
The preceding fixed-coupling perturbative upper bound applies as soon
as this exact bare threshold is met.

### Exact finite obstruction at the original, nonzero kick

One cannot replace that sharp *bare* threshold with exact equality at
the fixed kick. In dimension three consider the superoperator coefficient
from $|1\rangle\langle2|$ to the $(1,2)$ entry. Its first derivative
at zero coupling, with all edges varying together, is
\[
        (\Phi_3)'_{(1,2),(1,2)}(0)=-903\sqrt3/1000,
        \qquad(\Phi_4)'_{(1,2),(1,2)}(0)=-9\sqrt3/20.             \tag{11}
\]
Both bare values are zero by the exact arithmetic cutoff. For a finite
proof expand one native Fourier insertion, in either color, and
apply its exact frequency $H_i$ above. The $c$-average at $t=0$ forces
\[
 d_1=(u_{\ell-1}A+B+\textstyle\sum_i u_{\ell-i}H_i)/u_\ell
        \in\mathbb Z,\qquad d_{j+1}=6d_j-d_{j-1}-H_j,
 \quad d_0=A,\ d_\ell=B.
\]
This is the **integer forced lift** for the *unwrapped* principal
channel, not an assertion that the full raw force is always centered.
After integrality, choose all interior negative positions zero and
interior positive positions $d_j$. Every other common translation has
the same phase and gives multiplicity $N^{\ell-1}$, canceling the
$N^{-\ell}$ bare normalization and the factor $N$ from differentiation.
For a forward insertion $(k,l)$ at edge $j$, the bare row at that edge
is shifted by $l$, and its extra phase is
$e^{2\pi i k(x_j+l/2)/N}$ with multiplier $i\widehat g(k,l)$;
use the conjugate expression on the other color. This also proves the
analogous forced-lift filter coefficientwise at any fixed Taylor
order, before taking absolute values.

For explicit arithmetic in (11), take $z=e^{2\pi i/12}$,
$z^4-z^2+1=0$. In the power basis $1,z,z^2,z^3$, the three edge
derivatives at $\ell=3$ have rows
$(-1/500,-903/1000,1/250,903/2000)$,
$(1/500,-903/1000,-1/250,903/2000)$, and zero (respectively four,
four and zero resonant single insertions). At $\ell=4$ the only
nonzero row is the second, $(0,-9/10,0,9/20)$. Since
$\sqrt3=z+z^{-1}=2z-z^3$, the sums give (11). The source replay forms
the native trigonometric Fourier coefficients and all residues from
scratch and checks these polynomials over the rationals. The channel
Taylor remainder on a matrix unit is at most
$\exp(2\ell N\|g\|_A|\tau|)-1-2\ell N\|g\|_A|\tau|$, by the
ordered product expansion (including both colors). Using
$\|g\|_A\le52$, it is less than $2\cdot10^{-154}$ in these two cases.
The literal $N=3,\ell=3$ principal CPTP channel therefore has diamond
distance **greater than $1.5\cdot10^{-80}$** from depolarization. This
is not an asymptotic lower bound, and is about $\Phi_\ell$, not an
assertion of exact equality with the separately centered raw bin.
