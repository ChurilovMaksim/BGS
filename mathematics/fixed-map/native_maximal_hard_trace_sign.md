# A finite sign theorem for hard opening at the bare return clock

**BGS-TRACE-991.** Let \(N=41^n\), \(T=5N/41\), and use the original
zero-character map \(U_\tau=e^{iN\tau A}M\). On the four legs write
\(W_\tau=U_\tau^{\otimes 2}\otimes\bar U_\tau^{\otimes 2}\),
\(W=W_0\), and let \(D\) be the full direct-or-crossed thin position
projection, \(Q=I-D\). Use bare maximal center \(F_\max\) and its
orthogonal clock sectors \(E_k=W^{-k}F_\max W^k\),
\(R=\sum_{k=0}^{T-1}E_k\), as in
[TRACE-990](native_hard_pilot_and_bare_center_blocks.md).
Here \(R\) is a fixed projection and must not be transported with \(\tau\).
At this specific horizon distinguish
\[
  B(\tau)=(W_\tau Q)^T,\qquad P(\tau)=W_\tau^{-T} B(\tau).
\]
The following theorem concerns unweighted signed traces on \(R\):
\[
 \left.\partial_\tau^2\operatorname{Tr}(RB(\tau))\right|_0
       >0,\quad\text{of order }N^4T,\qquad
 \left.\partial_\tau^2\operatorname{Tr}(RP(\tau))\right|_0
       >0,\quad\text{of order }N^4T^2 .
\]
In addition, at the literal \(\tau=10^{-80}\),
\(\operatorname{Tr}\{R[(I-P(\tau))-I]\}<0\) for every \(1\le n\le25\).
The finite trace is negative **after subtracting its value at zero
coupling**, not a negative absolute survival probability. Neither
this sign nor the Hessians include the physical two-arm \(q\) terminal,
the nonmaximal sector, or the full form factor.

## 1. Common characters and native seed census

The common Weyl operators are an exact abelian representation since
the two plus and two minus cocycles cancel. On \(D\) they act by
origin translation and their characters are rows \((u,0)\), with
\(41\nmid u\) for \(F_\max\). On \(E_k\) the characters are
\((u,0)S^k\), \(u\) a unit. A primitive character can occur on the
support of at most one \(D_k=W^{-k} D W^k\), \(0\le k<T\), not merely
on at most one \(E_k\): if two primitive lines meet, their relative
top-right entry vanishes modulo \(N\), so by TRACE-990 their clock
separation is a multiple of \(T\). The five lines modulo 41 are
distinct and characters outside their union see no holes.

Let \(\mathcal A(A)\) be the signed one-leg sum on four legs. Write
\(J_v=\sum_{\rm plus}T(v)-\sum_{\rm minus}\overline{T(-v)}\);
then \(J_v^*=J_{-v}\). If \(c(v)=\widehat A(v)\) is the native
Weyl coefficient, \(\mathcal A(A)=\sum_v c(v)J_v\). In the
common-character representation \(J_v\) shifts by
\(\eta(v)=(v_2,-v_1)\). Hence a trace with common-character-preserving
endpoints and holes only retains total charge zero. This statement
does not discard the Weyl cocycle phases of surviving monomials.

The generator of FM-001 has the nonzero supports
\(a=0,\ b=\pm1,\pm2,\pm5,\pm6,\pm7,\pm8,\pm9\), and
\(a=\pm1,\ b=0,\pm1,\pm6,\pm7,\pm8\).
They lie on unit conics \(a^2-2b^2\) modulo 41. The four images
of that set under the nonidentity order-five rotations meet it
in 2, 0, 0, 2 labels respectively. The first intersection is
\(S(-1,1)=(1,1)\) and its negative; the last is the inverse pair.
These two coincidences lift as integer identities, not merely
mod 41. Equal mod-41 labels at the identity lift require equality
of the native seeds. Since \(S^5=I+41B_0\) with \(B_0\) invertible
mod 41, each primitive seed has exact period \(T\). These facts
classify the full native seed-orbit coincidences. Each exceptional
orbit merges coefficients \((-6+8i)/4000\) and
\((-6-8i)/4000\). The other seed orbits are singletons. Consequently
\[
 C_A:=\sum_{\mathcal O}\left|\sum_{v\in\mathcal O}c(v)\right|^2
       ={6603188\over16000000}.
\]
Indeed the raw sum of squared numerators is \(6603300\), decreased
by \(56\) for each of the two merges. The coefficient sum satisfies
\(a_1:=\sum_v |c(v)|\le 79/50\) even with the triangle bound on its
rational real and imaginary parts. All these are finite coefficient
checks; their use on the tower follows from the integer seed
coincidences and primitive orbit order.

Put \(L_0=(40/41)4N(2N-1)\), so \(\operatorname{rank}R=T L_0/4\).
For a fixed origin character in \(D\),
\(\operatorname{Tr}(D_{\rm char}J_v^*J_v)=N^{-1}
\operatorname{Tr}(D J_v^*J_v)\). To verify this, average the common
origin translations in the character projector. Every nonidentity
translation yields zero: on each of at least two coordinates
untouched by the two single-leg moves, equality would require a
nonzero translation to fix a site. On a matched position tensor
\(\|J_v \psi\|^2=4\) if the first component of \(v\) is nonzero
(four distinct moved tensors), and is zero otherwise (diagonal
contributions cancel). The same statement in \(E_k\) uses the
rotated label. Thus \(\|J_v E_k\|_F^2\le L_0\), with equality for
nonzero rotated position shift, and restricting an origin
character to one of the 40 primitive residues costs exactly
\(1/40\) of this mass.

## 2. Hessian of the raw opened propagator

Set \(Q_i=I-D_i\), \(A_i=W^{-(i+1)}\mathcal A(A)W^{i+1}\).
Since \(W^T=I\) the product for \(B(\tau)\), from \(i=T-1\)
down to \(0\), is \(e^{iN\tau A_i}Q_i\). At zero coupling \(B(0)R=0\).
On \(R\), \(Q_i\) is \(I-E_i\). One insertion has nonzero
compressed blocks only from source \(k>i\) to target \(r\le i\),
so its diagonal trace vanishes. The same-time second derivative
has the same triangular restriction. The two-time trace is
\[
 -2N^2\sum_{0\le i<j<T}\sum_{i<k\le j}
        \operatorname{Tr}(E_k A_j Q_j\cdots Q_{i+1} A_i E_k).
 \tag{1}
\]
The intermediate product acts on the whole space. The common-charge
rule and seed census restrict \(j-i\) to \(1\) or \(T-1\).

For adjacent dates there is just \(k=i+1\). Conjugating \(E_k\)
back to \(F_\max\), the two generators are \(\mathcal A(A)\) and
\(W^{-1}\mathcal A(A)W\). The middle hole does not affect the first
image: \(D\mathcal A(A)D=0\) by the single site change
and diagonal cancellation. The two exceptional matching products
have real part \(-28/16000000\) and absolute value \(100/16000000\).
Both rotated position shifts are nonzero. The adjacent Hessian is
\[
 H_{\rm adj}={112\over16000000}N^2(T-1)L_0 .
\]
For the sole wrap pair of dates, on a primitive destination the middle
product of holes is identity or one orthogonal complement. Its
moment with \(J_v E_k\) is nonnegative real. Combined with the same
negative real coefficient and the sign in (1), this gives a
nonnegative contribution. A nonprimitive destination can occur
for at most one of the 40 origin residues and can contribute either
sign, since no positivity of its ordered product is assumed.
The contraction bound costs at most
\(100/(40\cdot28)=5/56\) of \(H_{\rm adj}\) in the negative
direction and \(100/28\) in absolute value. Thus
\[
 (51/56)H_{\rm adj}\le
 \left.\partial_\tau^2\operatorname{Tr}(RB(\tau))\right|_0
 \le (32/7)H_{\rm adj}. \tag{2}
\]
These same statements do not estimate the trace with a time-dependent
forward terminal.

## 3. Interaction picture and its larger cross term

At zero \((W_\tau^{-T})'=-iN\bar A\), with \(\bar A=\sum_i A_i\).
Its second derivative multiplied by \(B(0)R\) vanishes. The true
trace Hessian equals (1) plus
\[
 2N^2\sum_{0\le i<k<T}
    \operatorname{Tr}(E_k \bar A Q_{T-1}\cdots Q_{i+1} A_i E_k).
 \tag{3}
\]
In particular it cannot be identified with the Hessian of the raw
opened propagator. In (3) the outside components of the first
insertion are retained. The primitive-orbit coefficient
\(c_{\mathcal O}\) of \(\bar A\), matched with an original seed
coefficient \(c\), satisfies
\(\Re(\bar c_{\mathcal O}c)>0\) and
\(|\bar c_{\mathcal O}c|\le(5/3)\Re(\bar c_{\mathcal O}c)\);
the latter is equality for the exceptional merged pair, where the
real numerator is 72. Sum of the positive real parts over the
seeds is \(C_A\) per date. As before primitive destinations have
nonnegative moments and the unknown negative nonprimitive portion
costs at most \((5/3)/40\) of the real coefficient budget.

For each seed and each date \(i\), at most one residue class of
\(k\bmod5\) aligns its translated common charge with the source
line. In a noncollinear pair the translated line meets the five
sensor lines at most once each modulo 41, hence at least \(35/40\)
of the primitive-origin mass sees no holes at all. The rotated
position shift is then nonzero, giving the full mass \(L_0\).
Among the triangular pairs \(i<k\) the noncollinear fraction is at
least \(2/5\): in each successive length \(L\) block at most
\(\lceil L/5\rceil\) indices are collinear, and summing proves the
bound for all \(T\ge5\).
Consequently (3) lies between \(37/120\) and \(5/3\) times
\[
        2N^2\binom{T}{2} L_0 C_A .
\]
The lower fraction is \((2/5)(35/40)-(5/3)/40\).
This proves the stated interaction Hessian and sign. An antiunitary
pair interchange with conjugation fixes the exact operators and
the primitive sector; hence all these traces are real for real \(\tau\).

## 4. Finite original-coupling interval by a charge-energy remainder

For clarity the parameter in each interaction gate in this section is
\(\lambda=N\tau\). The exact interaction product has \(2T\) gates
of the form \(e^{\pm i\lambda A_j}\), with fixed hard holes
interspersed in the forward part. Let
\[
 f(v)=8\sum_{j=0}^{T-1}|c_j(v)|,\qquad
 M_1=\|f\|_1=8Ta_1,\qquad
 B_1=\sum_\delta\sup_{Q(v)=\delta} f(v) \le 8a_1 <13 .
\]
The last inequality uses the primitive date period and the finite
seed list; the factor eight is the possible four legs and two gate
copies. The degree \(m\) Taylor contribution pre-normalization is
bounded by
\[
 \operatorname{rank}(R)\,{|\lambda|^m\over m!}\,
                    f^{*m}(0).
\]
Indeed the fixed projectors conserve common charge; only zero total
charge can survive. After taking absolute values, interleave the lists
of labels assigned to individual gates by the multinomial identity
on their multiplicities. This gives exactly the displayed convolution
denominator; the actual noncommutative operators are not reordered.
Contractions bound each traced product by \(\operatorname{rank}(R)\)
times its coefficient envelope.

For any unit \(\delta\), pass by \(\sqrt2\bmod N\) to the split
quadratic coordinates \(u v=\delta\). This hyperbola has
\(\varphi=(40/41)N\) elements, each coordinate a unit. Write \(E\)
for its ordered additive energy. For pairs parameterized by \(x,y\)
in their first coordinates, their total is
\((U,V)=(x+y,\delta U/(xy))\). If \(U\) has valuation
\(1\le r<n\), the product \(xy\) is determined modulo \(41^{n-r}\).
The resulting quadratic has two simple roots and at most
\(2\cdot41^r\) lifts, while at most \(N^2/41^r\) pairs can be in
this class. If \(U\) is a unit the product is determined modulo N.
Use discriminant \((x-y)^2\); for \(v_{41}(x-y)=s<n/2\) there
are at most \(2\cdot41^s\) roots and at most \(N^2/41^s\) pairs,
and the remaining repeated roots contribute at most \(N^2\).
The zero sum contributes at most \(N^2\). The exact count, by
using the corresponding unit residue choices, is
\[
 E=3(41-1)(n(41-1)-1)41^{2n-2}\le3nN^2.
\]
Mixed hyperbolas satisfy the corresponding bound by finite Fourier
Parseval and Cauchy. It follows that
\(\|f\|_2\le B_1\sqrt\varphi\), \(\|f*f\|_2\le B_1^2\sqrt E\).
The cubic convolution at zero is at most \(B_1^3\sqrt{\varphi E}\).
Every order \(m\ge4\) is bounded by \(B_1^4 E M_1^{m-4}\)
by Cauchy followed by the \(\ell^1\) convolution bound. Therefore
the normalized remainder beyond quadratic is at most
\[
 {|\lambda|^3 B_1^3\sqrt{\varphi E}\over6}
      + {|\lambda|^4 B_1^4 E\, e^{|\lambda|M_1}\over24}.
 \tag{4}
\]
The normalized positive quadratic contribution from the cross alone is
at least \((37/60)(T-1)C_A\lambda^2\ge N\lambda^2/50\).
For literal \(\tau=10^{-80}\) and \(n\le25\),
\(N<3\cdot10^{40}\), \(|\lambda|M_1<14\), \(\sqrt{\varphi E}<9N^{3/2}\).
Straight substitution in (4), using \(e^{14}<3^{14}\), gives relative
remainder \(<2\cdot10^{-14}\). This proves the claimed finite sign.
The exponential factor in (4) makes it unsuitable for a fixed-τ
limit; there is no assertion beyond this finite range.

The [exact replay](../../computations/verification/replay_native_maximal_hard_trace_sign.py)
checks the seed coefficients and orbit intersections, finite center-line
and clock-residue counts, small split-conic energies, and the final
rational remainder inequalities. It is not a direct simulation of
\(N=41^{25}\). The analytic estimate above gives the finite guarantee.
See [the replay receipt](../../evidence/research/native_maximal_hard_trace_sign/README.md).
