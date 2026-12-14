# Partial-turn quadrature cancellation and a controlled remainder

**BGS-TRACE-743.** Analytic partial-return proof with exact finite arithmetic
checks. The physical fixed-coupling conclusion is finite, at six clocks.

Work in the unchanged zero-character family on N=7^n, n>=3. Set
T=3N/7, m=(T/7)s for positive 7-coprime s. Interpret H as the normalized
trace after removing the same bare scalar used in the split dilation
convention. The six clocks of this arithmetic class in the canonical band
are s=22 through 27. In [the distinct full-turn calculation](physical_native_7power_twirl_curvature.md)
the dominant coefficient is real.
In this note tau is the coupling in exp(i N tau A), not the exponent's
prefactor. Let kappa=|tau| N^(3/2), d=n+1.

At any of these six clocks H(0)=1/7, H'(0)=0. The contribution to
H''(0) of the two opposite dominant Weyl modes (0,+-7) is
`-N m^2 (1323/200) G(-3/s)`, where G(c)=7^(-1) sum_{j mod 7} e_7(cj^2).
It is purely imaginary; its contribution to (|H|^2)''(0) is zero.
The rest satisfies |H''_primitive(0)| < .023 N m^2.

Write D^2=2, D=3 mod 7, u=3+2D, Q=N/7, h=3*7^(n-3) and
W(a,b)|x>=e_N(b(x-a/2))|x-a> in the determinant-one split chart.
For the dilation D_v, tr_N(W(A0,B0)D_v) vanishes unless both labels
are divisible by Q when v=u^m, and otherwise equals
(Q/N) e_N(B0(1+v)X/2) for (v-1)X=A0.
This follows by summing on the coset of solutions and using orthogonality.
Cyclic differentiation at zero yields
H''(0)=-N^2 m sum_{0<=l<m} tr_N(A A_l D_(u^m)).
The first derivative vanishes from the affine support rule and the
absence of any label of both coordinates divisible by Q.
Mixed primitive/dominant pairs cannot pass the support condition.
Equal signs of the dominant modes would require y=u^l=-1 modulo
7^(n-2), excluded already modulo 7. Opposite signs require l=h j.
For (a,b)=(7D,7/2) and y=u^l, take A0=a(1-y), B0=b(1-y^-1).
The product Weyl phase ab(y-y^-1)/2 vanishes mod N.
Lifting u^3 gives (u^h-1)/7^(n-2)=2 mod 7. Hence
X=-Dj/s mod 7, B0/Q=j mod 7, with exponent -3 j^2/s mod 7.
All j mod 7 occur s times; the opposite ordering gives the same phase.
The coefficient masses are .45 for each dominant mode and
2(.45)^2 N/(7h)=1323/200. Since -1 is not a square modulo 7,
G(c) has zero real part for nonzero c (and modulus 1/sqrt(7)).
For the primitive pairs exact orbit counts are 62 (Q=49), 46 (Q>=343);
the sums of products of the individual Gaussian-integer L1 magnitudes
(before division by 4000^2) are 154684, 150988.
Primitive orbit length is 3Q/7. For Q>=343 congruent integer norms
x^2-2y^2 must agree as integers by support bounds; then the split
orbit test reduces to the color modulo 7. Thus the general coefficient
bound is (7*154684/(3*4000^2)) N m^2, which is <.023 N m^2.
See the [exact arithmetic replay](../../computations/verification/replay_native_partial_7power_quadrature.py).

## Uniform partial-clock remainder

Use the normalized Schatten log-free chronological trace-norm lemma,
not its later scalar-return specialization. For every root length
m<=2N let X and Y be the first two chronological sums and
Q_m=I+X+X^2/2+Y. The prime-7 row of [the log-free chronological bound](log_free_chronological_return_20261130.md) for blocks of length L<=T gives
||X||_2 <= 1.84 kappa sqrt(L/T) and
max(||X^2||_2,||Y||_2) <=36.4 kappa^2 sqrt(d) L/T.
The subblock estimate applies after shifting by covariance.
Split any longer interval into at most five consecutive pieces of
length <=T. The triangle inequality and Cauchy give extension factors
sqrt(5) for ||X||_2 and 5 for ||X^2||_2 via Schatten-4 triangle.
For Y add the five internal Y terms and the cross commutators.
Each cross term with coefficient 1/2 is bounded by the product of
the two Schatten-4 norms, so the resulting factor is at most 3
and in particular at most 5. Thus for all subblocks, root constants
a=9 kappa, z=860 kappa^2 sqrt(d) work, since m/T<=14/3.
The exact norm estimate ||P_m-Q_m||_1 <=13az+(11/4)z^2 gives
E=100620 kappa^3 sqrt(d)+2033900 kappa^4 d.
Multiplying on the right by the unitary bare dilation cannot change
the normalized trace norm. The trace of Q_m against that dilation
is exactly the quadratic Taylor polynomial of H, including Y.
Therefore |H(tau)-H(0)-tau^2 H''(0)/2|<=E for the six clocks.
In the real energy the dominant quadratic term above is exactly
absent; nevertheless its square and E must still be bounded and
the large fixed-coupling asymptotic is not captured. The stated bound
gives an o(kappa^2) remainder when kappa sqrt(d) tends to zero; for
literal fixed tau it is a finite-range bound. No claim about the full
canonical band, factorial limit, or fixed-strength plateau.

For literal tau=10^-80, the exact integer test 7^(3n)(n+1)<=10^144
holds for 3<=n<=56, giving kappa sqrt(d)<=10^-8. Here
E/kappa^2 <= 100620*10^-8+2033900*10^-16 < .001007.
On a canonical partial clock m/N<=7/4, the real quadratic correction
to |H|^2 is at most (.023/7)(7/4)^2 kappa^2 = .0100625 kappa^2.
The linear energy cost of the remainder is at most (2/7)E.
The squared correction is at most (11 kappa^2)^2, by the absolute
curvature bound using |G|<=1, and is negligible here (kappa^2<=10^-16).
Thus ||H(tau)|^2-1/49| < .011 kappa^2 for this finite range, at all
six selected clocks. This is a finite statement at literal coupling
on original maps, not an estimate of the other times or the asymptotic
band. Largest N=7^56 is approximately 2.12e47.

## Retaining the signs of the primitive pairs

Let `w,w'` be an ordered pair of primitive original labels with split
coordinates `(a,b),(a',b')`; let `c_w` denote the raw Weyl coefficient.
Each admissible initial lag `l0` is unique modulo `3Q/7`.
There are exactly s admissible lags in the sum, not 7s: write
`l=l0+j(3Q/7)`, `0<=j<s`. For dominant pairs the period is smaller
and the complete seven-residue sum above does apply. The distinction
is essential here.

Write `A0/Q=alpha`, `B0/Q=beta` modulo 7 for the product label at
a permitted lag; `q=ab mod 7` is a unit. The norm identity gives
`b alpha+a beta=delta=(norm(w)-norm(w'))/Q mod 7`, where
`norm(x,y)=x^2-2y^2`; this follows from the split determinant-one chart,
`ab=-norm(w)/(2D)`, with `-1/(2D)=1 mod 7`.
The phase of the Weyl product divided by Q is
`(a beta-b alpha)/2=delta/2-b alpha`. The bare-trace phase divided by
Q is `alpha beta/(2s)`. On the successive admissible lags
`t=b alpha=t0-2qj mod 7` by lifting u to the next digit.
Consequently the total phase in seven-root coordinates is
`delta/2-t+t(delta-t)/(2sq)`. Simultaneously negating both labels
leaves this phase unchanged and conjugates the coefficient product.
Real curvature can thus be evaluated using the real part of the
coefficient product for each ordered pair and exact intervals for the
real seven-root values. This is not a complete Gauss sum on the
primitive lag segment.

For n>=4, delta=0 by the bounded integer norm range. For opposite
pairs t0=0; for the other pairs independently enclosing t0 in all
seven residues suffices. At n=3 enumerate the initial lag directly
modulo 49 and retain delta. The real-root enclosure starts from
`1.24697<2cos(2pi/7)<1.24699`, bisects `x^3+x^2-2x-1` on its
increasing branch for x>1, and expresses the remaining real conjugates as
`x^2-2` and `1-x-x^2`. The [replay](../../computations/verification/replay_native_partial_7power_quadrature.py)
checks these arithmetic ingredients, including all six signs and
the nonvanishing tail; it also tests the phase formula directly in
the original ket convention.

Let `E_s=(|H|^2)''(0)/(N m^2)` and
`w_s=16(1-4|3s/49-3/2|)^2` on these six clocks. For all n>=3 the
signs of E_s in increasing order are `--++--`; the exact guard
gives `|E_s|(3s/49)^2/2 > .0005` and
`sum_s w_s E_s(3s/49)^2/2 < -.01263`. These bounds are on Taylor
coefficients. At literal tau=10^-80 and 3<=n<=56 the above uniform
error bounds instead give the following statements on the actual
nonzero-coupling operator:
- for s in increasing order, the signs of `|H(tau)|^2-1/49` are
  `--++--`;
- `sum_s w_s (|H(tau)|^2-1/49) < -.00043 kappa^2`.

Indeed the per-clock energy error from removing the quadratic
Taylor term is less than .000288 kappa^2 and the weighted total
error is less than .0122 kappa^2 (sum_s w_s=14496/343).
The deficit is relative to the bare squared trace on these six
clocks, **not** to CUE on the full band.

## Companion absolute bound for each marked Taylor order

For any positive m, let r=0 when 3 does not divide m and
r=min(n,1+v_7(m)) otherwise. The affine Clifford trace has squared
modulus either zero or 7^(2r): use the adjoint supertrace on Weyl
labels fixed by S^m. The Weyl character sum on that subgroup is
7^(2r) exactly when the insertion label is divisible by 7^r in
both components and otherwise zero. For each literal label the
common 7-content exponent s0 is 0 or 1; after removing it, both split
coordinates are units, as in [the full-turn orbit classification](physical_native_7power_twirl_curvature.md).
Its orbit modulo 7^r has
length 3*7^(r-s0-1) when r>s0 and length one otherwise. This divides
m, and the quotient of 7^r by this orbit length is at most 49/3.
In a kth derivative at zero write the insertions at k labeled
dates and then order them in the product. Repeated dates have
the exact multiplicity k!/prod_j multiplicity_j!. With all
labels and k-1 dates fixed, the last date is constrained to at
most one class modulo the orbit length, regardless of where
that insertion lies in the chronological ordering. Summing
the absolute Weyl weights thus gives, in the variable t=N tau,
`|d^k Tr((exp(itA) M)^m)/dt^k at 0| <= (49/3)(m||A||_W)^k`
for k>=1. No estimate of the phases was used. Its exponential
sum is useful only on finite perturbative scales; it does not
provide the fixed-tau Heisenberg asymptotic.
