# A fixed lone-pair template and its actual spectator trace

Registered scope: **BGS-TRACE-860**.

Use the original zero-character fixed-strength uncut return
\(\Phi\) on \(N=41^n\). This note concerns a **single fixed
rooted template** at each even \(k=2h\asymp N\): group
two replicas on each shore, and at every grouped date
require precisely the same lone cross pair, with three pairwise
distinct labels in total: the shared label and the two unmatched labels. The half-turn wrap
swaps the two matched-coordinate pairs. Include at most
\(O(k)\) alignment witnesses at each \(k\) and use the exact
physical \(k^{-2}\) normalization. For the unmarked identity
clock, the resulting signed weighted sum is \(o(1)\).
This is a fixed-template witness sum: it does not permit
an extra independent multiplicity of \(h\) cyclic starts,
arbitrary changing lone-pair types, the full equal-count
sector, or the full half-turn overlap. The mechanism below
is clock-length averaging of the true spectator, not
pointwise spectral cancellation.

## Exact compression and the long spectator

For physical angles \((\theta+\sigma,\theta)\), write
\(A=\Phi(e^{i(\theta+\sigma)})\), \(B=\Phi(e^{i\theta})\),
\(V=A\otimes\bar B\), and decompose its pair space into
the coincident projector \(P_\Delta\) and \(Q_\Delta=1-P_\Delta\).
Put \(M=P_\Delta V P_\Delta\), \(T=Q_\Delta V Q_\Delta\),
and let \(e\) be the normalized constant on the coincident
space. Group the four replicas into \(Y=V\otimes V\).
In the exact lone chart \(L\) use the orthonormal basis
\((r,s,r,t)\) with pairwise distinct \(r,s,t\). Here and
below \(L\) also denotes the corresponding orthogonal projector;
\(S_{\rm wrap}\) exchanges the two pair spaces.
Set
\[
 K=LYL,\qquad C_{\rm bd}=LY S_{\rm wrap} L .
\]
Then the rooted angle trace is
\(\operatorname{Tr}_L(C_{\rm bd}K^{h-1})\).
The boundary rank is at most \(d^2\): \(L\subset P_\Delta
\otimes Q_\Delta\), \(S_{\rm wrap}L\subset Q_\Delta\otimes P_\Delta\),
so it compresses the tensor of the two opposite \(P,Q\)
transfer blocks, each of rank at most \(d\).

For \(|N\sigma|\le R\) fixed, use the isometry
\[
 J|s,t\rangle=(d-2)^{-1/2}
        \sum_{r\notin\{s,t\}}|r,s,r,t\rangle ,
 \quad s\ne t,
\]
from the spectator to \(L\). The orthogonal complement to
\(J\) in \(L\) is fast. Write \(K\) in these two blocks
as \(K=\left[\begin{smallmatrix}A_0&B_0\\C_0&D\end{smallmatrix}\right]\).
Its fast block has norm at most a fixed \(\rho<1\):
on the unconstrained chart \(P_\Delta\otimes Q_\Delta\)
the transfer is \(M\otimes T\), and a vector in \(L\)
orthogonal to \(J\) is orthogonal to \(e\otimes Q_\Delta\).
Use the centered bistochastic gap at \(\sigma=0\) and
the uniform paired continuity near zero.

Both offblocks are \(O_R(1/d)\). In the \(r\)-fiber
representation, \(KJ-JT\) on the permitted output indices
equals \((d-2)^{-1/2}\) times
\[
  (\operatorname{row}_r M-1)\,T
       -T\operatorname{diag}(M_{r,s'}+M_{r,t'}) .
\]
The row defect is \(O(|\sigma|)\) by the row normalized
HS angular estimate, the entries of \(M\) are \(O(1/d)\),
and the orthogonal sum over \(r\) preserves the bound.
Use the column version for the adjoint offblock.
The exact slow operator has entries
\[
 (A_0)_{st,s't'}=\frac{T_{st,s't'}}{d-2}
 \left[d a_\sigma-\operatorname{row}_sM-\operatorname{row}_tM
       -\operatorname{col}_{s'}M-\operatorname{col}_{t'}M
       +\sum_{r\in\{s,t\},\,r'\in\{s',t'\}}M_{rr'}\right],
 \qquad a_\sigma=\langle e,Me\rangle.
\]
Thus
\[
 A_0=\lambda T+O_R(d^{-3/2}),\qquad
 \lambda=(d a_\sigma-4)/(d-2),\quad |\lambda|\le1
\]
on the central window. The row/column correction costs
\(O(|\sigma|/d)\); the same-coordinate intersection terms
factor as \((A\circ M)\otimes\bar B\) and their parallels,
with norm \(O(d^{-1/2})\) before division by \(d-2\).
A crossed intersection factors through a diagonal of \(M\)
between two contractions, with norm \(O(d^{-1})\).
In particular \(A_0^m-\lambda^mT^m=o_R(1)\) in norm
uniformly for \(m\le C N\). For reference the aligned
factor alone has
\(\lambda^h=e^{i(N/d)h\sigma-2h/d}+o_R(1)\);
no use of its sign is required below.

## Nuclear endpoint formula and uniform angular control

In the two slow coordinates the boundary mark has matrix
\[
 C_{pp}(s,t;s',t')=\frac1{d-2}
       \left[\sum_{r\notin\{s,t\}} A_{rs'}\bar B_{rt'}\right]
       \left[\sum_{r'\notin\{s',t'\}} A_{sr'}\bar B_{tr'}\right].
\]
The complete inner sums are relative off-diagonal entries.
On the central angular window, their row and column
\(\ell^2\) norms are \(O(|\sigma|)\), and normalized HS
has the same bound, by unitarity and flat angular
derivative row/column control. The full--full product has
rank one and norm \(O(\sigma^2)\); a single-exclusion
product has rank at most \(d\) and norm \(O(|\sigma|/d)\);
the four double-exclusion terms each factor two
contractions around a flat squared diagonal divided
by \(d-2\), with norm \(O(d^{-2})\).
Thus \(C_{pp}\) has nuclear norm \(O_R(1)\) and operator
norm \(O_R(d^{-2})\). Both \(C_{\rm bd}J\) and its adjoint
analogue have norm \(O_R(d^{-1})\) on the central window.
For example the complete inner sum separates as an
off-diagonal relative vector divided by \(\sqrt{d-2}\)
times a contracted diagonal output; the missing-column
terms each have one flat multiplier and the same
\(1/\sqrt{d-2}\) normalization. The rank bound gives
nuclear \(O_R(d)\) cross endpoints.

The exact powers of \(K\) can be split by first and last
fast residence. Uniformly for \(n=h-1\asymp d\), with
\(\epsilon=O_R(1/d)\) controlling the offblocks, their
leading expressions are:
\[
\begin{split}
 (K^n)_{pp}&=A_0^n+O(n\epsilon^2),\\
 (K^n)_{pq}&=\sum_{r<n} A_0^{n-1-r}B_0D^r+O(n\epsilon^3),\\
 (K^n)_{qp}&=\sum_{r<n} D^r C_0 A_0^{n-1-r}+O(n\epsilon^3),\\
 (K^n)_{qq}&=D^n+
  \sum_{\ell+r\le n-2}D^\ell C_0 A_0^{n-2-\ell-r}B_0D^r
               +O(n\epsilon^4).
\end{split}
\]
For example, first express a \(qp\) power by its last
geometric fast run acting on a true \(pp\) power. This
bounds it by \(O(\epsilon)\); insert it into the \(pp\)
telescoping identity to get the first error bound.
The other identities then follow by geometric sums.
After boundary pairing, the errors cost respectively
\(O(n\epsilon^2)\), \(O(n\epsilon^3 d)\), and
\(O(n\epsilon^4d^2)\). The stable direct boundary term is
exponentially small. Replacing the slow powers by
\(\lambda^mT^m\) therefore gives
\[
 \operatorname{Tr}_L(C_{\rm bd}K^n)
   =\sum_\gamma \lambda^{n-s_\gamma}
                    \operatorname{Tr}(W_\gamma T^{n-s_\gamma})
                    +o_R(1).
 \tag{2}
\]
Here the finite families of endpoint types are
\(C_{pp}\), \(C_{pq}D^\ell C_0\),
\(B_0 D^r C_{qp}\), and
\(B_0D^r C_{qq}D^\ell C_0\), with the corresponding
exponent offsets \(0,1+\ell,1+r,2+\ell+r\).
Their nuclear and operator norms are at most
\(C_R\rho^{\ell+r}\) and \(C_R d^{-2}\rho^{\ell+r}\)
respectively, omitting unused indices. All marks depend
on the two angles and the endpoint indices, **not** on
\(h\) except for the available exponent range.

There is also a uniform, unscaled angular bound for this
rooted template. For sufficiently small fixed \(\delta>0\),
\(|\sigma|\le\delta\), use the right and left Riesz
vectors \(r_\sigma,\ell_\sigma\) of \(M\) in the definition
of \(J\) in place of \(e\): embed
\(J_r v=L(r_\sigma\otimes v)\), and extract with
\((J_\ell^\ast J_r)^{-1}J_\ell^\ast\).
Their Gram multiplier is
\(1-\bar\ell_s r_s-\bar\ell_t r_t=1+O(d^{-1})\),
since row/column flatness and an isolated eigenvalue imply
flat Riesz vectors. These oblique coordinates are bounded
and close to their unmarked zero-angle counterparts.
The same fast gap follows by compressing
\((M-\lambda_M r_\sigma\ell_\sigma^\ast)\otimes T\).
In the fiber proof of the offblocks, use the exact slow
equation \(M r_\sigma=\lambda_M r_\sigma\) before the
two excluded labels. They cost only \(O(d^{-1})\)
in the embedding norm, even at fixed \(\sigma\).
Thus both offblocks remain \(O(d^{-1})\), the slow block
is \(\lambda_M T+O(d^{-1})\), and its powers have
bounded norm through \(C N\) steps.
For the boundary formula with the flat weights
\(r,\ell\), complete sums give a rank-one nuclear \(O(1)\)
term in the \(pp\) block, single exclusions give
rank at most \(d\) op \(O(d^{-1})\), and double exclusions
give op \(O(d^{-2})\). Cross endpoints similarly split
into a rank-\(d\) bounded term and an \(O(d^{-1})\)
op remainder of rank at most \(d^2\).
Hence the four block-power estimates above still bound
the total rooted angle trace by \(O(1)\).
For \(|\sigma|\ge\delta\), paired aperiodicity of the
actual return gives \(\|K\|\le\|M_\sigma\|<1\);
the angle trace is exponentially small. These
bounds furnish an \(O(1/R)\) physical kernel tail,
uniformly after the rooted \(h\)-average.

## Native Herglotz average at the correct rooting scale

For each fixed \(\theta,\sigma\) in the central window,
\(T\) is a contraction of dimension \(D=d(d-1)\).
Extend it by zero to the whole doubled space.
The two removed rows/columns subspaces have rank at
most \(d\) each and
\(\|V-(Q_\Delta VQ_\Delta)\|_1\le 2d\).
Therefore
\[
 |\operatorname{Tr}T^j|
 \le |\operatorname{Tr}A^j\,
          \overline{\operatorname{Tr}B^j}|+2jd
 \le C_0^{2j}+2jd
\]
for the growing logarithmic range used below. The
short-return trace bound follows directly from the
literal cyclic sparse-port pressure: forcing \(j\)
port dates in a physical trace makes only their
bounded halos dirty in the uncut three-strip contour.
The total exact \(j\)-count coefficient has size at
most \(C\rho^m C_1^j\binom{m}{j}\) at physical length
\(m\). The Schur coefficient relation
\([w^m]\operatorname{Tr}\Phi(w)^j
  =(j/m)[\eta^j]\operatorname{Tr}[(\eta P+Q)U]^m\)
for \(m\ge j\), followed by the convergent
\(\rho^m\) sum, gives \(C_0^j\) uniformly on the angle.
Here \(P,Q\) in the coefficient relation are the
physical port and hidden projections, not the
coincident-space projection.

Use the positive operator-valued Herglotz measure of
\((I+zT)(I-zT)^{-1}\), which has positive real part for
a contraction. The normalized trace measure \(\nu_T\)
has moments \(D^{-1}\operatorname{Tr}T^j\) and mass one.
Take \(J=\lfloor c\log N\rfloor\) with \(c\) small.
The sum of its first \(J\) absolute nontrivial moments
is \(o(1)\). Fejér gives a uniform bound \(C/J\) for the
mass of any arc of width \(1/J\). If \(\|W\|\le C/D\),
its marked complex measure is dominated in variation
by \(4C\nu_T\): split \(W\) into the four positive parts
of its real and imaginary Hermitian components.
A Fejér kernel of order \(C N\), then the preceding
arc bound on the positive dominating measure, gives
\[
 \sum_{h\asymp N}|\operatorname{Tr}(W T^{h-s})|^2
       \le C_s N/J .
\]
The shift \(s\) is fixed; in (2) first truncate the
geometrically weighted endpoint indices and bound
the rest in nuclear norm. Cauchy--Schwarz controls
the \(1/N\)-average of the absolute endpoint contractions
by \(O(J^{-1/2})\). This argument is performed at each
fixed angle pair: the endpoint marks \(W_\gamma\) in
(2) are independent of \(h\), and the powers of
\(\lambda\) can be bounded in absolute value.
No angular transport or freezing of the endpoint
marks is needed to deduce cancellation.

The original identity-clock \(m^2/N^2\) is absorbed
by \(w_2(t)=t^2w(t)\). Summing at most \(k\) alignment
witnesses with the true \(k^{-2}\) retained root weight
leaves \(O(1/N)\) at each macroscopic \(k\).
Integrate the weighted \(h\)-average at each
\((\theta,\sigma=x/N)\) on \(|x|\le R\) against the
bounded \(L^1\) physical kernel, then use its uniform
\(O(1/R)\) tail and let \(R\to\infty\). This proves the
claimed template result. No estimate here can absorb
another independent \(O(h)\) multiplicity of cyclic
starts, and the longer spectator with many pair
switches is not evaluated.
