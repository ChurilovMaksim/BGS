# A finite signed hard-opening check and the bare center-conductor blocks

**BGS-TRACE-990.**
This note separates two statements. For the **bare** tower \(M_{41^n}\)
we give an exact compression of the stationary thin-sensor chronology
and identify the entire maximal-center conductor contribution. For
the **original** fixed-strength \(U_{41}\) we enclose a selected signed
hard-opening diagnostic with an explicit coupling error. The latter is a
finite test at one dimension, not the canonical \(V_N\), an exact symmetry of
\(U_N\), or an asymptotic comparison.

## 1. Center and relative coordinates in the bare operator

Take the raw convention of FM-001 and \(N=41^n\). Pair the two positive
legs, then the two negative legs, and apply the permutation
\((x_1,x_2)\mapsto(u,r)=((x_1+x_2)/2,(x_1-x_2)/2)\) in each
pair (write \((v,s)\) on the negative side). In this basis
\(M_N\otimes M_N=M^{(2)}\otimes M^{(2)}\), where \(M^{(2)}\)
is the raw matrix with its entire quadratic phase doubled. This follows
by expanding the quadratic forms after \(x_1=u+r,x_2=u-r\);
normalizations multiply correctly. Thus \(W=W_1W_2\) is the
tensor product of the center and relative operators, each
\(M^{(2)}\otimes\overline{M^{(2)}}\). The thin positional union is exactly
\[
 D=E_c\otimes D_r,\qquad
 E_c:\ u=v,\quad D_r:\ s=r\ \text{or}\ s=-r.
\]
There are \(2N-1\) relative labels. In particular
\(C_t=DW^tD=(E_cV^tE_c)\otimes(D_r V^tD_r)\), \(V\) the doubled model
pair just defined.

Write \(a_t,b_t,c_t,d_t\) for the entries of \(S^t\) and
\(\delta_t=\gcd(N,b_t)\). For \(5\nmid t\) the top right entry is a
unit modulo 41. For \(t=5m\), \(m\ne0\),
\[
 \delta_t=41^{\min(n,1+\nu_{41}(m))},\quad
 S^t\equiv I\bmod\delta_t .
\]
Indeed \(S^5=I+41B\) where \(B_{12}=116\) is a unit at 41; the
leading binomial term has valuation \(1+\nu_{41}(m)\), while the tail
has strictly larger valuation. This also follows for negative \(t\)
by inversion. At \(t=0\) put \(\delta_0=N\).
The doubled chirp implements \(S_2=\operatorname{diag}(1,2)\,S\,\operatorname{diag}(1,1/2)\) with raw Weyl labels. Thus its upper-right
entry at time \(t\) is \(b_t/2\), with the same divisor and unchanged
diagonal entries. The bare doubled kernel has squared modulus \(\delta_t/N\)
on \(x\equiv y\bmod\delta_t\) and vanishes elsewhere, by the
same odd-modulus Gauss evaluation as below with quadratic coefficients
multiplied by a unit. Thus the center factor is a circulant subgroup
average with Fourier eigenvalue \(1\) when \(b_t k=0\bmod N\)
and \(0\) otherwise. Its allowed blocks share the same relative
matrix, with no change of phase conventions.

For a nonzero center character of conductor \(41^c\), the nonzero
clock coefficients are at multiples of \(T_c=5\cdot41^{c-1}\).
In those coefficients, position congruence in both relative arms
preserves the residue of \(r\bmod41^c\) within each sign; opposite signs
couple only when both relative residues are zero. Hence the corresponding
Toeplitz sequence has relative blocks of size \(N/41^c\) for each nonzero
residue and sign, and one block of size \(2N/41^c-1\) at zero residue.
The inverse preserves this decomposition, by finite lower triangular
multiplication. No such block size is asserted for the uniform center
or for the literal nonzero kick.

## 2. Maximal center conductors see only exact Pell clocks

Put \(T=5N/41\). Since \(S^T=I\bmod N\), bare \(M^T\) commutes
with all raw Weyl operators and is scalar: translations and
modulations have scalar joint commutant. Thus \(W^T=I\).
Let \(F_{\max}\) be the subprojection of \(D\) with center \(41\nmid k\).
The \(T\) spaces \(W^{-r}F_{\max}\mathcal H\), \(0\le r<T\), are
mutually orthogonal by the support just proved, and orthogonal to the
entire orbit of the other center blocks. With the \(h\) stationary
hard openings, their contribution to the signed trace of any commuting
terminal \(X\) is exactly \(\min(h,T)\operatorname{Tr}(F_{\max}X)\).
Every encountered projection acts once on each of these mutually
orthogonal spaces, and recurrence does not change it.

For \(H=W_1^{p}W_2^{p'}\), this trace satisfies
\[
 \operatorname{Tr}(F_{\max}H)=
 \begin{cases}
 0,&p,p'\not\equiv0\bmod T,\\
 (40/41)\operatorname{Tr}(D H D),&p\equiv0\text{ or }p'\equiv0\bmod T .
 \end{cases} \tag{1}
\]
To prove this, use \(F_{\max}=D-(1/41)\sum_{j=0}^{40}D L(jN/41)D\),
where \(L(s_0)\) translates all four coordinates. On the positional
basis let \(f_p(x)=(M^p)_{x+s_0,x}\); the sign of \(s_0\) is irrelevant
in the subgroup sum. Computing the direct and crossed diagonals
and subtracting the shared diagonal gives
\[
 \operatorname{Tr}(D L(s_0)H D)
   =\Big(\sum_x |f_p(x)|^2\Big)\Big(\sum_x |f_{p'}(x)|^2\Big)
      +\Big|\sum_x f_p(x)\overline{f_{p'}(x)}\Big|^2
      -\sum_x |f_p(x)|^2|f_{p'}(x)|^2 .\tag{2}
\]
We check that (2) is independent of \(s_0\) in the indicated subgroup
when neither clock returns.

For \(p\) not a return, let \(a,b,c,a\) be the entries of \(S^p\),
\(m=a^{-1}\), \(\ell=cm\), \(r=bm\), and \(\delta=\gcd(r,N)\).
Here \(a\) is a unit in all five residue classes at 41. The Weyl
factorization \(S^p=L(\ell)\operatorname{diag}(a,a^{-1})R(r)\)
is implemented by the position chirp \(e_N(-\ell x^2/2)\),
then the dilation \(\psi(mx)\) and the upper chirp with kernel
\(N^{-1}\sum_z e_N((x-y)z+r z^2/2)\).
These factors are specified up to a common scalar, which drops
out of (2). The upper chirp vanishes unless its linear argument
is divisible by \(\delta\). Here \(\delta\mid s_0\) and
\(m\equiv1\bmod\delta\), so support includes all \(x\). Completing
the square at modulus \(N/\delta\) shows that \(f_p\) has constant
modulus \(\sqrt{\delta/N}\) and the quadratic and linear coefficients
of its phase on \(\mathbb Z_N\) are
\[
 A_p=-\ell/2-\delta j\alpha^2,\quad
 B_p=-\ell s_0-2\delta j\alpha\beta,\qquad
 j=(2r/\delta)^{-1}\bmod(N/\delta),\
 \alpha=(m-1)/\delta,\ \beta=ms_0/\delta .
\]
In fact \(B_p=s_0A_p\bmod N\): use
\(\ell r=1-m^2\bmod N\) to see that
\(\ell/2+j(m^2-1)/\delta=0\bmod N/\delta\), then multiply by \(s_0\).
For a difference of two such phases, the linear coefficient is thus
the quadratic coefficient times \(s_0\), always divisible by its
gcd with \(N\). The squared modulus of the quadratic Gauss sum is
\(N\gcd(A_p-A_{p'},N)\) by differencing and summing the inner
character. It is independent of \(s_0\). This proves the claimed
independence of (2). At a return \(f_p\) is zero except at \(s_0=0\);
the average retains only \(1/41\) of (2) and proves (1).

More generally, for arbitrary shifts \(s_0\), (2) is \(0\) unless
both clock divisors divide \(s_0\), and is independent of \(s_0\) on
that subgroup. Interpret a return divisor as \(N\). It follows by
finite Fourier inversion that the centered diagonal trace at \(k\)
is zero unless \((N/\max(\delta_p,\delta_{p'}))\mid k\), and otherwise
is \(\operatorname{Tr}(D H D)/\max(\delta_p,\delta_{p'})\).
This concerns **traces of the terminal**. A lower-conductor trace
with nontrivial inverse response need not vanish even if its isolated
terminal trace does.

## 3. Finite original-map diagnostic, \(N=41\)

Choose \(h=41,q=21\) and the explicit real odd anchor
\(w_{51+s}=s(9-|s|)/240\) for integer \(|s|\le8\), zero elsewhere.
Its \(\ell^1\) norm is one. Set \(F(X)=\sum_m w_m X^m\) and
\(T(j)=\operatorname{Tr}[F(W_1)F(W_2)(W_1^j+W_2^j)(I-P_h)]\).
We enclose the original fixed-strength center:
\[
 6.7486097515\ \le T(q)\le\ 6.7486097708 .
\]
This is the raw unnormalized value and the transverse term of the
**contrasted** product is \(-T(q)\). The longitudinal term is not
included. Simultaneous conjugation and reversal of positive/negative
legs is an antiunitary fixing all four factors since \(w_m\) are real;
therefore this trace is real at every real coupling. For the
triangular weights \((5-|t|)/25\), \(|t|<5\), the separately certified
raw mean squares of the even and odd parts of \(T(q+t)\) over \(t\)
lie in \([68.3109242552,68.3109246438]\) and
\([113.8733517072,113.8733522255]\).

The proof uses the bare period 5 and the \(81\)-dimensional uniform
center block. The other centers use the exact maximal formula.
In the uniform block the generating function for \(C_n\) is
\((I+C_1 z+\cdots+C_4z^4)/(1-z^5)\). Its inverse is certified
against an exact fixed-point Toeplitz residual, not assumed from the
floating matrix solution. The complex root enclosures use exact
rational Machin and Taylor remainders. Entrywise errors in the uniform
blocks of \(2D_0/10^{17}\) in operator norm (\(D_0=81\)), exact
integer residuals, and \(\|B^{-1}\|\le2\) for the true accretive
finite Toeplitz matrix give an absolute raw trace error below
\(9.597\times10^{-9}\). A separate finite-field replay compares the
uniform Toeplitz trace to the literal product of hard projections in
a Gram space on at most 405 vectors, in two conjugate embeddings
modulo 83. It does not certify the sign by itself.

For transfer to the original \(U_N\), at this fixed \(N\) let
\(\Delta=\|U_N-M_N\|\le N|\tau|\|A_N\|\), with \(\|A_N\|\le2\)
from the absolute Weyl coefficient sum. The two-pair difference
is at most \(4\Delta\); at clock \(j\) the two hard projections
differ in trace norm by at most \(16j\Delta\,\operatorname{rank}D\).
Telescoping, and bounding the terminal difference by the weighted
clock sums, makes the raw coupling error less than \(10^{-68}\)
for all nine samples. This is a finite perturbation estimate;
even its normalized version cannot justify a uniform transfer of
the bare chronology at fixed \(\tau\).

For comparison, (1) gives the exact bare maximal-center sequence
\(-79/12,-79/4,0,79/4,79/12,-79/12,-79/4,0,79/4\)
in these nine samples. At \(N=41^n\), \(n\ge2\), the same width-eight
window centered at \((5N-1)/4\), shifted by \(q=(N+1)/2\)
and \(|t|\le4\), contains no bare return arm: its offsets from the
return lattice are at least \(T/4-13>0\). Thus the corresponding
bare maximal-center contribution is exactly zero in all these
sizes. This does not evaluate the lower center conductors or
any fixed-strength infinite sequence.

The [exact replay](../../computations/verification/replay_native_hard_pilot_and_bare_center_blocks.py)
uses deterministic integer rounding only to select a rational Toeplitz
candidate; the residual and final intervals are certified independently
with exact rational and integer arithmetic. The terminal clock trace
bound is \(2hD_0\) times the inverse operator error: if \(\mathcal C\)
stacks the uniform clock isometries, its terminal block
\(\mathcal C^*X\mathcal C\) has trace norm at most
\(\|X\|\|\mathcal C\|_F^2\le2hD_0\).
See [the replay receipt](../../evidence/research/native_hard_pilot_and_bare_center_blocks/README.md)
for exact coverage and non-claims.
