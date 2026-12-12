# The weak-pressure crossover for Gaussian transverse bilinear phases

**BGS-TRACE-636**. Independently reviewed analytic source.

12 December 2026. **Working theorem for independent review.** Retain
the Gaussian-window model and Fourier convention of the critical-flags
calculation. This is a joint analytic limit in that model. It is not
a physical trace asymptotic uniform in \(N\) and \(\tau\).

Let \(A\in GL_d(\mathbb R)\), \(B=A^{-1}\), \(t\downarrow0\), \(K\to\infty\),
and \(t\log K\to\lambda\in[0,\infty)\). Write
\[
  \nu_\lambda(dw)=\delta_0(dw)+\mathbf1_{(0,\lambda)} e^w\,dw,
  \qquad
  M_j(w)=\max_{i:\,B_{ji}\ne0}w_i .
\]
Then the crossover is
\[
 \lim K^d {\cal I}_{A,t}(K)
 =\frac{(2\pi)^d}{|\det A|}\,
 e^{d\lambda}\,
 \int_{[0,\lambda]^d}e^{-\sum_j M_j(w)}
                      \prod_i \nu_\lambda(dw_i).                  \tag{C1}
\]
The only matrix information beyond the Jacobian is the exact support of
the **inverse** matrix. In particular for monomial \(A\) the last integral
is \((1+\lambda)^d\), and when \(B\) has all its entries nonzero it is
\(1+d\lambda\). This differs from simply inserting \(t=0\) into the
fixed-\(t\) critical flags. At \(\lambda=0\) the Gaussian stationary-phase
constant is recovered for every fixed \(A\).

## 1. Scalar log-radius law

The scalar positive Fourier kernel satisfies, uniformly for small \(t>0\),
\[
 \widehat f_t(v)\le C\big[e^{-c v^2}+t(1+|v|)^{t-1}\big].          \tag{C2}
\]
Indeed split the positive mixture at its Gaussian parameter \(a=1\).
The mass of \(0<a<1\) against the prefactor \(1/\Gamma(t/2)\) is bounded
and has a fixed Gaussian envelope. On \(a\ge1\) the same scale change
used for the fixed-\(t\) Fourier asymptotic gives the second term.
For \(0<c_0\le t\log |v|\le c_1<\infty\), that scale calculation gives
\[
  \widehat f_t(v)=c_t|v|^{t-1}(1+o(1)),
  \qquad c_t/t\longrightarrow\pi,                                 \tag{C3}
\]
uniformly. For instance on \(a\ge1\) write
\(b=(a+1/2)/v^2\); the truncated gamma integral converges
uniformly by the common integrable density
\(b^{(t-3)/2}\exp(-1/(4b))\) for \(t\) in a compact interval near zero.
The low-\(a\) contribution is exponentially negligible relative to
\(t|v|^{t-1}\) on this logarithmic range.

The truncated measure \(\widehat f_t(v)\mathbf1_{|v|\le K}\,dv\), pushed
forward by \(w=t\log\max(1,|v|)\), therefore tends weakly to
\(2\pi\nu_\lambda\). For any closed subinterval of \((0,\lambda)\)
this is the change of variables in C3, with both signs of \(v\).
At low logarithmic radius, the ordinary Gaussian core has mass \(2\pi\)
in the limit: for each fixed \(v\), \(\widehat f_t(v)\to
\sqrt{2\pi}e^{-v^2/2}\) by dominated convergence in the original Fourier
integral. The C2 bound gives a contribution at most
\(C(e^\eta-1)\) from the non-Gaussian tail with \(0<w<\eta\), apart from
a Gaussian tail beyond any fixed large \(v\). Near the upper endpoint
\(\lambda>0\) the same envelope gives mass \(O(\eta)\) in logarithmic
width \(\eta\). These arguments also prove the atom-only statement at
\(\lambda=0\): \(K\to\infty\) retains the full Gaussian core and
\(t\log K\to0\) annihilates the rest.

## 2. Dyadic boxes remove cancellations of linear forms

After integrating first in \(x\), change variables \(v=KAy\). Exactly
\[
 K^d {\cal I}_{A,t}(K)
 =\frac{K^{dt}}{|\det A|}\int_{\mathbb R^d}
 \prod_i\widehat f_t(v_i)\prod_j |(Bv)_j|^{-t}
                      e^{-\|Bv\|^2/(2K^2)}\,dv .                 \tag{C4}
\]
Partition each coordinate into \(|v|\le1\) and signed dyadic intervals
\(R<|v|\le2R\), \(R\ge1\). On a product box assign scale \(R_i=1\)
to the low interval and put \(R^*_j=\max_{i:B_{ji}\ne0}R_i\).
Under normalized Lebesgue measure on this box, the linear form
\(U_j=(Bv)_j/R^*_j\) is uniformly bounded in absolute value and
\[
 {\mathbb P}(|U_j|\le u)\le C_B u .                                 \tag{C5}
\]
Condition on every coordinate except one having its scale \(R^*_j\);
its coefficient after rescaling is a fixed nonzero matrix entry.
This proves C5 even on boxes allowing opposing signs or near cancellation.

The small-ball estimate implies the uniform error
\[
  {\mathbb E}_{\rm box}
       \left|\prod_j|U_j|^{-t}-1\right|\le C_B t                   \tag{C6}
\]
for all sufficiently small \(t\). To see this, put
\(L=\sum_j|\log |U_j||\). The bounded sides and C5 imply
\(\mathbb P(L>\ell)\le C_B e^{-c_d\ell}\) by a union bound, so
\(|e^{-t\sum_j\log |U_j|}-1|\le t L e^{tL}\) has expectation \(O(t)\).

Use C2 to bound the actual densities on each box by their separate
envelopes \(C(e^{-cR_i^2}+tR_i^{t-1})\) (use a fixed bound on the low
interval). The Gaussian in C4 is bounded by the product of envelopes
\(C\prod_i e^{-c_B(R_i/K)^2}\), since \(B\) is invertible. Multiplying
by box lengths gives a summed envelope bounded by
\[
 C_B\prod_i\left(1+\sum_{R_i=2^n\ge1}
    (R_i e^{-cR_i^2}+tR_i^t)e^{-c_B(R_i/K)^2}\right)
    \le C_B(1+K^t)^d .                                            \tag{C7}
\]
Below \(K\) this uses the geometric series and \(1-2^{-t}\asymp t\);
above \(K\) the Gaussian dominates. Because \(R^*_j\ge1\),
C6–C7 show that replacing \(\prod_j |(Bv)_j|^{-t}\) by
\(\prod_j (R^*_j)^{-t}\) in C4 costs \(o(1)\), even after \(K^{dt}\).
No conditional independence of the *linear forms* is assumed.

## 3. Identification of the cutoff and the limit

The scales satisfy \(|t\log R_i-w_i|\le t\log2\), so the remaining
multiplier tends uniformly on bounded log boxes to
\(e^{-\sum_j M_j(w)}\).
For \(\lambda>0\), the Gaussian in C4 can be replaced by the sharp
restriction \(\max_i |v_i|\le K\) at \(o(1)\) cost after taking limits.
Indeed away from a band of width \(\eta>0\) about \(t\log K\), it tends
uniformly to 1 from below and is negligibly small above. The upper
far tail is summable by C7, and the band gives \(O(\eta)\) by the
scalar envelope and the product bound. First let \(t\to0\) then
\(\eta\to0\). For \(\lambda=0\), truncate instead at a fixed large
physical \(v\)-box, use the literal \(K\to\infty\) inside, and bound
the remainder by the Gaussian tail plus \(O(t\log K)\).
Thus the exact cutoff in the limiting pushed-forward product measure
is the one from §1. Substituting it into (C4), and using \(K^{dt}\to
e^{d\lambda}\), gives C1.

For monomial \(B\), the product \(e^{-\sum_j M_j}\) factors into
\(e^{-w_i}\) and each scalar integral is \(1+\lambda\).
For full support all \(M_j\)'s equal \(\max_i w_i\). The product
measure's cumulative mass at level \(r\in[0,\lambda]\) is \(e^{dr}\);
integrating \(e^{-dr}\) against its density and atom gives \(1+d\lambda\).
For example the two-dimensional diagonal and fully supported cases
produce \((1+\lambda)^2\) and \(1+2\lambda\), respectively.

## 4. A finite support-only evolution and its exact leading coefficient

The last integral \(F_B(\lambda)\) in C1 is the solution of a finite
positive evolution: magnitudes and signs of nonzero entries do not
enter it. Let \(T_i\) be independent unit-rate exponential clocks;
\(w_i=(\lambda-T_i)_+\) has law \(e^{-\lambda}\nu_\lambda\).
If \(S(u)=\{i:T_i>u\}\) and
\[
 b(S)=\#\{j:\operatorname{supp} B_j\subset S\},\qquad
 \delta(S)=|S|-b(S),
\]
then, after the scalar factors cancel,
\[
 F_B(\lambda)=
 {\mathbb E}_{[d]}\exp\left(\int_0^\lambda b(S(u))\,du\right).
\]
Indeed \(\lambda-M_j(w)=\min(\lambda,\min_{i:B_{ji}\ne0}T_i)\).
The state \(S\) jumps to \(S\setminus\{i\}\) at rate one for each
\(i\in S\). Conditioning on its first jump gives the finite triangular
system
\[
 F'_S=-\delta(S)F_S+\sum_{i\in S}F_{S\setminus\{i\}},
 \qquad F_S(0)=1,                                                \tag{C8}
\]
and \(F_\varnothing=1\). This allows exact symbolic evaluation of the
crossover, not only its large-\(\lambda\) order.
For example \(B\) with two triangular supports \(\{1,2\},\{2\}\)
has \(F_{\{1\}}=1,\ F_{\{2\}}=1+\lambda\), so
\(F_B=1+2\lambda+\lambda^2/2\).

Since \(B\) has a diagonal matching after row permutation, every
row counted by \(b(S)\) has its matched index in \(S\).
Consequently \(\delta(S)\ge0\), and equality is exactly the
forward-closed sets in the matched support graph. Their longest
nonempty flag has length \(r(B)=r(A)\), the last equality following
by multiplying each relation of row spaces \(E_J A=E_I\) by \(B\).
Taking Laplace transforms in C8 gives
\[
 \widehat F_S(z)=
 \frac{1+\sum_{i\in S}\widehat F_{S\setminus\{i\}}(z)}
      {z+\delta(S)}.
\]
Every expansion term follows one deletion chain and has a positive
coefficient. The maximal pole at \(z=0\) has order \(r(A)+1\),
including the empty set; all other poles are at negative integers.
More precisely
\[
 F_B(\lambda)\sim \frac{\lambda^{r(A)}}{r(A)!}
  \sum_{\pi\ \text{maximal}}
   \ \prod_{k:\delta(S_k)>0}\frac{1}{\delta(S_k)},                 \tag{C9}
\]
where \(\pi\) is a permutation recording successive deletions,
\(S_k=[d]\setminus\{\pi_1,\ldots,\pi_k\}\), and "maximal" means the
path visits \(r(A)+1\) zero-defect sets, including the empty set.
To justify that only full deletion paths contribute to the leading
coefficient, any path stopping earlier at a nonempty set can still
be extended through the empty zero-defect set. Thus a leading pole
can arise only from the full paths. Inverting the rational Laplace
transform proves C9, with explicit positive coefficient and an
\(O(\lambda^{r(A)-1})\) error at large \(\lambda\).

The comparison in C9 concerns the crossover function itself after
the joint limit C1. It is not an interchange of this limit with
the fixed-\(t\) critical-flags result.

## 5. Exponentially weak entries: a moving-matrix extension

The fixed support can be relaxed to entries with exponential scales.
Let \(A_t\) be any varying real invertible matrix with both its operator
norm and that of \(B_t=A_t^{-1}\) bounded independently of \(t\). Assume
the entrywise limits
\[
 a_{ji}=\lim_{t\downarrow0}-t\log|(B_t)_{ji}|\in[0,\infty]
\]
exist, counting exact zero or superexponential decay as \(+\infty\).
Every row has at least one \(a_{ji}=0\) by the uniform inverse bound
on row norms. If \(K\to\infty\) and \(t\log K\to\lambda<\infty\), then
\[
 \frac{|\det A_t| K^d}{(2\pi)^d}{\cal I}_{A_t,t}(K)
 \longrightarrow e^{d\lambda}
 \int_{[0,\lambda]^d}
     \exp\left[-\sum_j\max_i(w_i-a_{ji})\right]
     \prod_i \nu_\lambda(dw_i).                                 \tag{C10}
\]
Terms with \(a_{ji}=\infty\) are omitted in the maximum.

In the proof above replace the dyadic row scale \(R^*_j\) by
\(\max_i|(B_t)_{ji}|R_i\). It is bounded below by a uniform
constant, since every \(R_i\ge1\). On each box the coefficient of
one normalized independent uniform coordinate is exactly \(1\) or
\(-1\), so all small-ball and error estimates are uniform without
lower bounds on individual matrix entries. For the Gaussian
envelopes use the uniform singular-value bounds. Lastly
\[
  t\log R^*_j=\max_i\{t\log R_i+t\log|(B_t)_{ji}|\}
\]
tends to the asserted shifted maximum, uniformly on bounded
log-radius boxes after dropping terms with infinite limit.
The scalar log-radius law and cutoff argument are entirely unchanged.
This proves C10 without needing a limit of the matrices or their
determinants themselves.

For example, if the off-diagonal entries of a two-dimensional
near-diagonal \(B_t\) have sizes \(e^{-a/t}\) and \(e^{-b/t}\),
then for \(\lambda<\min(a,b)\) the crossover is still diagonal;
after these thresholds one or both mixed terms become visible.
This distinguishes an exact zero, an exponentially small coupling,
and an entry that is merely polynomially small in \(t\).
