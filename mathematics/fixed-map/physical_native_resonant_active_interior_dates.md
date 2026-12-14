# A growing resonant interior family with a positive signed complementary limit

This note works on the literal original \(N=7^n\) quantum map
\(U=KM\), \(\tau=10^{-80}\), the original zero boundary phase,
the actual insertion \(A=U^*-\overline{z_1}I\), and the actual
once-counted complementary pair sets of TRACE-695 and TRACE-703.
For every clock \(k=m+1\) in the canonical Heisenberg band, there
are \(k\) independent flight kick dates \(0,\ldots,m\) as in
the exact support definition (X3). Let \(\mathscr T_N\) be
the list of pairs \((m,t)\) for which \(0<t<m\) and both
\(t,m-t\) are multiples of
\[
  L_N=T_n/q_N,\qquad T_n=3\cdot7^{n-1},\qquad
  q_N=7^{\lfloor\delta n\rfloor}.
\]
Take a sufficiently small fixed \(\delta>0\). Denote by
\(E_{\{t\}}^{\mathcal C}(m)\) the signed exact-support part
with positive combined Lie order at t only, at the actual
complementary distinct primitive geometric pairs.
Then
\[
 \sum_{(m,t)\in\mathscr T_N}w_*(m/N) E_{\{t\}}^{\mathcal C}(m)
       \longrightarrow
       \frac{80600387828744}{10071566693925}=8.00276563499905\ldots .
\]
On the actual translated family the same signed sums tend to zero.
The number of possible date pairs grows on the order of \(q_N^2\),
and every marked date is at distance \(\gtrsim N/q_N\to\infty\)
from both ends. This does not evaluate arbitrary active dates,
simultaneous nonzero supports, or the full physically kicked band.

## Y1. Full folded resonant energy

Let \(a=m-t,\ b=t\). The exact one-date hybrid matrix is
\(W_t=M^t K M^{m-t}M\) (equivalently the physical prefix/suffix form).
Cyclic trace with the unchanged \(A\) gives
\[
 \tau_N(W_t A)
    =\tau_N(M^{m-t}K^{-1}M^tK)
          -\overline{z_1}\tau_N(W_t).
\]
Since both bare powers are multiples of \(L_N\), their normalized
Weyl coefficient arrays are supported on the coarse subgroup
\(H=(N/q_N)(\mathbb Z/q_N)^2\); see the exact commutation argument
in C4. Their coefficient \(\ell^1\) norms are bounded by \(q_N\).
The zero-zero term in the coarse two-sided expansion is
\(z_a^0 z_b^0\), with \(z_j^0=\tau_N(M^j)\).
The cross terms with only one nonzero label vanish, and every
remaining probe has uniform \(O((N/q_N)^{-\epsilon})\) decay by
(P3). Therefore
\[
 \big|\tau_N(M^aK^{-1}M^bK)-z_a^0z_b^0\big|
           \ll q_N^2(N/q_N)^{-\epsilon}.
\]
Using \(z_1=O(N^{-1})\) and \(O(q_N^2)\) possible pairs, the
squared energy differs from the product
\(|z_a^0|^2|z_b^0|^2\) by \(o(1)\) after summation.
The all-zero-flight band is \(O(N^{-\epsilon_0})\) by (P2)
at mode zero. For the translated and complementary sets the
corresponding absolute-clock-subtotal bound follows from C1--C4.
In each case repeated subtraction over \(O(q_N)\)
possible dates per m costs \(o(1)\) upon shrinking \(\delta\).
This is exact-support subtraction, not a perturbation
approximation to \(K\).

## Y2. Translating and deleting actual geometric pairs

At each compatible return character, use X4's **lifted** cyclic
rotation, with the old centered insertion A# held fixed. Because
only t is active this gives the bare displaced field tested against
\(C=A^\#K_t\) if \(t\le k/2\), and against
\(C=K_{t-k}A^\#\) if \(t>k/2\). Write
\(\ell=t\) in the first case and \(\ell=t-k\) in the second.
Thus \(c\)'s individual terms have indices
\(Z=n+T^\ell v\), with coefficients of modulus \(|a_n\kappa_v|\);
here \(\kappa_v\) is the original exact kick symbol. The nonconstant
space-frequency coefficient array of an auxiliary quantization
is not substituted. The retained kick labels satisfy
\(r(v)<.06N\); truncating the scalar-order series only for this
tail bound gives total omitted kick \(\ell^1\) norm \(O(e^{-cN})\).
The retained original n lie in the centered square, \(r(n)<N\).
As in X3, tails are paid with only polynomial loss: for every fixed
arbitrary integer Z,Z', offset contributions in an entire
translated strip at lag j occupy at most \(N^2\) distinct initial
residues, due to exact integer closure and quotient injectivity.
Independently the full arrays give pointwise
\(|\alpha_X|\le C N^2|G_k|^{-1/2}\).
We may therefore use the R5 collision, bad-pair and primitive
exclusions with exponentially small signed error even after
the \(O(q_N^2)\) date pairs.

For the forward bare strip \(1\le j\le H_k\), the exact support
condition is
\[
 Nw+n'-T^{-j}n+T^\ell v'-T^{\ell-j}v
                       \in(T^k-I)\mathbb Z^2 .
\]
The product of its eigencoordinate bounds is
\(O(N^2\lambda^{|\ell|+j})=o(\lambda^k)\), since
\(|\ell|\le k/2+1\) and \(j\le\gamma k\).
The quadratic norm forces exact equality to zero. This argument
retains the original half-Weyl phases; bounds below either take
absolute values in small sets, or use exact finite fold phases.

Write \(s=|\ell|\gg N/q_N\), and take \(J=C_0\log N\)
for a large fixed \(C_0\). If \(j\le J\), equality and the
quadratic norm force \(v'=T^{-j}v\):
\(T^\ell(v'-T^{-j}v)=T^{-j}n-n'-Nw\);
in the expanded coordinate the bound on \(v'-T^{-j}v\) is
\(\ll N\lambda^{-s+j}\), and the other is \(O(N\lambda^j)\).
Then \(n'\) is fixed modulo N by \(n\), and w is unique;
Cauchy in n and v yields a bound one on the unnormalized subtotal.

Suppose \(j>J\) and first \(\ell>0\). The unstable component
of the equality gives
\(|u(v')|\ll N(\lambda^{-s}+\lambda^{-j})\).
Since \(|s(v')|=O(N)\), it forces \(v'=0\). If \(s>j+J\)
the same argument forces \(v=0\). In this subcase the sum is
bounded by \(|\kappa_0|^2\), again by the centered single-residue
permutation in n. If \(j>s+J\), all finite-fold matches with
\(v'=0\) lie in the original strip, by
\(|u(w)|\le 4,\ |s(w)|\le4\lambda^j\) directly from the
centered n,n' and \(r(v)<.06N\). The exact short fold
paired with the unmodified A then bounds its subtotal by
\(C|\kappa_0|\): one side has \(v'=0\), and both the other
folded operator and A have bounded normalized HS norm.
The exponentially small kick and integer-label tails may be
restored after this exact finite fold. If \(|j-s|\le J\)
use instead the crude \(C\|\kappa\|_1\le CN\) bound:
for each n and v, n' is the unique centered residue and
w is determined, and Cauchy gives
\(\sum_n |a_n a_{n'(n,v)}|\le1\).
There are at most \(O(J)\) such lags.

For \(\ell<0\) exchange stable and unstable roles: the expanded
stable term \(T^{\ell-j}v\) forces \(v=0\) for \(j,s>J\);
if \(s>j+J\) then \(v'=0\) as well. If \(j>s+J\), all matches
with \(v=0\) fold; near \(j=s\) the same \(CN\) bound follows by
fixing n',v' and solving for n,w. Taking the transpose conjugates
the forward contribution. The original \(\kappa_0\) is power-small:
by the explicit phase bound of TRACE-106, \(|\tau_N(K)|=O(N^{-1/9})\)
at literal fixed \(\tau\); nonzero integer aliases \(v\in N\mathbb Z^2\)
are in the tiny coefficient tail. Thus over \(O(q_N^2)\) possible
clock-date pairs the translated subtotal before actual exclusions is
\[
 O\!\left(\frac{q_N^2}{N^2}
                   (N|\kappa_0|+N\log N+\log N)\right)=o(1).
\]
The zero-offset subtotal lies within the same conclusion, or within
the following all-rotation estimate.

For deck zero at lag zero, the exact closure and the quadratic
norm give \(Z=Z'\); since \(s\gg\log N\), the bounded-label
relation \(n'-n=T^\ell(v-v')\) then forces \(v'=v,n'=n\).
Thus the zero-lag square sum is bounded by
\(\|a\|_2^2\|\kappa\|_2^2\le1\), plus an exponential tail.
Cauchy bounds every orbit rotation by this number. After summing
O(N) rotations for every resonant clock-date pair the bound is
\(O(q_N^2/N)=o(1)\). For unrestricted imprimitive shores the
quantitative bare all-character repetition estimate in C3 is uniform
in the integer inserted label \(Z\), even if exponentially large.
The full coefficient \(\ell^1\) cost is polynomial, so the removal
is exponential. Together with the exact once-counting estimates
this proves the actual geometric conclusion. All small exponents
used in Y1–Y2 are simultaneously satisfied by decreasing \(\delta\).

## Y3. Exact bare convolution

The positive bare mass on one scaled clock \(a/N>0\) is
\(|z_a^0|^2\). Exact counting on the seven-power tower gives,
when \(3\mid a\), \(7^{2\min(n,1+v_7(a/3))-2n}\), and
\(N^{-2}\) otherwise. Over a bounded scaled interval, the total
omitted bare mass at clocks not divisible by \(L_N\) is
\(O(q_N^{-1})\): in each \(T_n\)-period the omitted valuation
deficit r is \(r>\log_7 q_N\), with mass \(O(7^{-r})\);
nonmultiples of three contribute \(O(N^{-1})\).
All unweighted bare masses on bounded intervals are uniformly
bounded, so dropping the two divisibility cuts in the product
costs \(O(q_N^{-1})\). The limiting positive bare measure on
bounded intervals is
\[
   \mu = \frac{48}{49}\sum_{i\ge0} 7^{-2i}
                   \sum_{s\ge1}\delta_{3s/7^{i+1}}.
\]
This follows by subtracting multiples of seven between adjacent
valuation levels, then summing the telescoping series. The high-i
tail on a bounded interval is \(O(7^{-i})\).
The desired canonical limit is therefore \(\int w_*\,d(\mu*\mu)\).

For indices \(i\le j\), use \(u=7^{j+1}\) and \(a=7^{j-i}\).
The convolution on these two grids is
\(\sum_v\lfloor(v-1)/a\rfloor w_*(3v/u)\).
By \(w_*(t)=w_*(3-t)\) and
\(\lfloor(v-1)/a\rfloor+\lfloor(u-v-1)/a\rfloor
=u/a-1-\mathbf1_{a\mid v}\), this equals
\(\tfrac12[(7^{i+1}-1)S(7^{j+1})-S(7^{i+1})]\), where S is
the one-grid canonical sum in J6. Summing the two triangular
parts yields
\[
 \left(\frac{48}{49}\right)^2
 \left[\frac{343}{48}B(1/49)-\frac{14}{3}B(1/343)\right],
 \qquad B(z)=\sum_{j\ge0}S(7^{j+1})z^j .
\]
The explicit J6 residue formula gives
\[
 B(z)=\frac{56/9}{1-7z}-\frac{32/7}{1-z/7}
       +\frac{-80/(1-z/49)-360/(1+z/49)}{441}.
\]
Evaluating these rationals gives the asserted positive constant.
The loss from higher valuation deficits and the discarded
resonant-list margin is summably controlled; this is not a
finite-N numerical extrapolation.
