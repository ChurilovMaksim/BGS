# The leading same-orbit constant for the physical adjacent insertion

**BGS-TRACE-693.** Use [the previous rotation estimate](physical_native_adjacent_rotation_summability.md) and its conventions (D1)–(D7).

## D7. The actual leading same-orbit constant

The lag sum has a computable leading constant, not just an upper
bound. Use \(C_*=[-1/2,1/2]^2\) and define on real lifts
\[
 P(z)=-J(Fz-z),\qquad
 I_r=\int_{[0,1)^2}\sum_{w\in\mathbb Z^2}
        {\bf1}_{C_*}(P(z)+w)\,
        {\bf1}_{C_*}(P(F^r z)+T^r w)\,dz,\qquad
 \mathfrak c=1+2\sum_{r\ge1} I_r.                                    \tag{D8}
\]
The integrand is periodic in z after reindexing w, as \(JL=TJ\).
Uniformly in the physical band of D1,
\[
 \boxed{\quad
   \sum_{\substack{X,Y\in G_k^{\rm prim}\\Y\in\{L^jX:0\le j<k\}}}
                   \overline{\alpha_X}\alpha_Y
                      =\mathfrak c+o(1),\qquad
 |\mathfrak c-1.60057764229914422383586211494|<10^{-28} .\quad}        \tag{D9}
\]
In particular the unmasked same-primitive-orbit subtotal with the
canonical weight \(16(1-4|t-3/2|)_+^2\), normalized by \(N^2\) and summed
over m, is \((8/3)\mathfrak c/N+o(N^{-1})\). This is a lower-order
part of the **adjacent** expansion, not a value for the entire form
factor, not a corresponding asymptotic after arbitrary deletions, and
not a claim that the separate error in passing from the adjacent
expansion to the raw plateau is \(o(1/N)\).

### A compact test of the invariant amplitude field

Let \(a^\infty_v=\tau_N(W_v^*U^*)\) on **all integer lifts**. This
field obeys the ordinary Weyl aliases and is bounded by \(C/N\)
by TRACE-671. It is not in \(\ell^2\) on the cover. Nevertheless
\(\mathcal V^{\pm1}a^\infty=a^\infty\) coefficientwise. Indeed the
rows are absolutely summable at fixed N and
\[
 (\mathcal V a^\infty)_v
      =\tau_N\big(\pi_0(\mathcal V^*e_v)^* U^*\big)
      =\tau_N\big((U^* W_v U)^* U^*\big)
      =a^\infty_v ,
\]
where \(\pi_0\) sends integer basis vectors to the actual Weyls,
using the exact zero-character cover dictionary. The same applies
in reverse and then to every fixed power.

For any smooth \(b(p,x)\) compactly supported in p, set
\(B(p,z)=b(p,z+Jp/2)\). Write \(\widehat B(\ell,d)\) for the
Fourier coefficients of its periodization in p, with frequencies
\(\ell,d\in\mathbb Z^2\) in p and z respectively. Then exactly
\[
 \langle a^\infty,\operatorname{Op}_N(b)a^\infty\rangle
 =\sum_{\ell,d}\widehat B(\ell,d)
           \tau_N\big(U W_{-J\ell} W_d U^* W_{J\ell}\big).            \tag{D10}
\]
On the left the first index has finite support and the shifted sum
is absolutely convergent. In fact
\(b_d(p)=B_d(p)e(-d\cdot Jp/2)\). The quantity
\(e(-d\cdot Jv/(2N))a^\infty_{v-d}\) is the v coefficient of
\(W_dU^*\), by the exact ordinary midpoint law. Multiplied by
\(\overline{a^\infty_v}\) it is periodic in v; both alias signs
cancel. Sum \(B_d\) first over all lifts of the residue and then
expand in \(\ell\). The extra \(e(\ell\cdot v/N)\) is precisely
conjugation by \(W_{-J\ell}\). Finite Weyl Parseval proves (D10);
in particular there is no further N factor.

For fixed \(\ell,d\), the limit of that normalized trace is
\[
 \int_{\mathbb T^2} e\big((d-J\ell)\cdot z+(J\ell)\cdot Fz\big)\,dz
                  =\int_{\mathbb T^2} e(d\cdot z+\ell\cdot P(z))\,dz.
\]
Indeed the phase in \(W_{-J\ell}W_d\) tends to one, and the one-step
fixed-mode adjoint comparison in
[§F2](physical_native_raw_quantum_local_fields.md) transports the
mode \(d-J\ell\) to \(e((d-J\ell)\cdot F^{-1}z)\) in normalized
Hilbert–Schmidt coordinates. Test against the mode \(-J\ell\)
and use area preservation. The Fourier series in (D10) is absolutely
summable and the traces are bounded by one. Thus its limit is
\[
        \int_{[0,1)^2}\sum_w b(P(z)+w,z+J(P(z)+w)/2)\,dz .            \tag{D11}
\]

### Fixed lags, without treating an infinite field as a unit vector

Let \(\chi\) be a real compactly supported smooth approximation of the
indicator of \(C_*\), supported in \([-1,1]^2\), with values in
\([0,1]\). Multipliers are evaluated at \(v/N\). For each fixed
positive r we have
\[
 \langle\chi a^\infty,\mathcal V^{-r}\chi a^\infty\rangle
  =\langle a^\infty,\operatorname{Op}_N(
                \chi(p)\,(\chi\circ\Phi^r)(p,x))a^\infty\rangle
                     +o(1).                                         \tag{D12}
\]
To justify this use a second fixed compact multiplier \(\chi_R\)
equal to one on a sufficiently large ball depending on r. On the
support of \(\chi\), replace the rightmost \(a^\infty\) on the left
by \(\mathcal V^r\chi_R a^\infty\). The error there in \(\ell^2\)
is exponentially small. Indeed tracing a row backwards through r
flights, words with at most \(rN\) generator shifts only reach a
fixed ball in \(v/N\) depending on r: each shift is bounded by 9
in sup norm and the bare inverse flight has bounded norm. The
absolute row weight of all other words is bounded by
\(\sum_{a>rN}(2rN|\tau|\sum|\widehat g|)^a/a!\le e^{-rN}\),
from the exact sine generator and the exponential series. Use the
invariance above and \(\sup|a^\infty_v|\le C/N\). Now (D4) applies
to \(\mathcal V^{-r}\chi\mathcal V^r\) between two **bounded-norm**
cutoff vectors. Left multiplication by \(\chi\) is exact in our
symbol convention. After this comparison remove \(\chi_R\) on the
right: the discrepancy involves only shifts of size \(\gtrsim N\)
in the symbol and is \(o(1)\) by their summable uniform Fourier tail,
the \(O(N^2)\) possible output indices and the two \(C/N\) factors.
This proves (D12).

On the surface in (D11), \(z_-=z\) and \(z_+=Fz+Jw\), so the output
momentum of \(\Phi^r\) is \(P(F^r z)+T^r w\) by deck equivariance.
Hence the right side of (D12) tends to (D8) with both indicators
replaced by \(\chi\). Send the smoothing width to zero. On the
matrix side the changed vector norm is \(O(\sqrt{\epsilon+1/N})\)
at boundary width \(\epsilon\), by the coefficient cap. The
omitted integer zero label costs \(O(1/N)\) in norm. On the
integral side both boundaries have zero area by the bi-Lipschitz
property of P and area preservation of F, with only boundedly many
w on the first compact support. We obtain
\[
        \lim_{N\to\infty}\langle a,Q^{-r}a\rangle
            = I_r =\lim_{N\to\infty}\langle a,Q^r a\rangle.
\]
At r zero the limit is one by Weyl Parseval. The tails of the lag
sums are uniformly negligible in the iterated limit by (D3) for
\(r\le6\lceil\log N\rceil\) and (B8) thereafter. Since each positive
lag \(1,\ldots,k-1\) and its negative occur once in the sum of (D2),
and the extra k term is negligible, D5's imprimitive estimate gives
the first part of (D9).

### Rigorous enclosure at the literal kick

The bounds \(\|F-L\|_\infty<10^{-78}\) and
\(\|DF-L\|<10^{-70}\) on lifts follow from
[TRACE-113 §4](fixed_kick_uniform_trace_bound.md); use the max norm
on displacements. The map P on lifts is globally bi-Lipschitz with
inverse Euclidean Lipschitz constant less than 2. Modulo one it is a
cover of degree four in absolute value: the integer linear part is
\(-J(L-I)\), with determinant \(-4\), and each coset of its integer
range gives exactly one preimage by global bijectivity. The density of
\(P_*(dz)\) on the torus differs from one by less than \(10^{-67}\),
by summing the four inverse Jacobians, since the determinant differs
from \(-4\) by less than \(10^{-68}\).

For all r the terms in (D8) have at most \(17^2\) possible w because
\(\|P(z)\|_\infty<7\) on the chosen square. The second test restricts
\(F^r z\) to a set of Euclidean diameter at most 4. In the fixed basis
\((1,-1/\sqrt2),(1,1/\sqrt2)\), the inverse coordinate map has norm
one, the basis determinant has modulus \(\sqrt2\), and the original
unit square has second-coordinate width at most \(\sqrt2\). At each
fixed second coordinate, the first coordinate of \(F^r z\) has
positive derivative at least \(5^r\), by (L9)'s cone argument. Thus
\[
                        I_r\le 2500\cdot 5^{-r} .
\]

For \(1\le r\le50\), the second argument of the test in (D8) differs
from \(T^r(P(z)+w)\) by at most
\(\delta_r=2\cdot 8^r\,10^{-78}\) in max norm, since
\(\|F^r-L^r\|_\infty\le 8^r\,10^{-78}\) and
\(F^{r+1}z-F^r z=F^r(Fz)-F^r z\).
The only changed tests lie in the \(\delta_r\)-boundary layer of
the unit square after \(T^r\), of area at most \(8\delta_r\)
before pullback by this determinant-one map. Applying the density
bound for \(P(z)\) reduced into the centered square gives
\[
   \left|I_r-\operatorname{area}(C_*\cap T^{-r}C_*)\right|
                             \le10^{-67}+9\delta_r .
\]
For \(T^r=\left(\begin{smallmatrix}a_r&b_r\\2b_r&a_r\end{smallmatrix}\right)\)
the bare intersection has area \(1/(2b_r)\). In fact with
\(u=2b_r x+a_r y\), both \(x=(u-a_r y)/(2b_r)\) and
\(a_r x+b_r y=(a_r u-y)/(2b_r)\) lie in the centered interval
whenever u,y do, since \(a_r+1\le2b_r\). This inequality follows
from \(a_r^2-2b_r^2=1\) and \(b_r\ge2\).
Consequently
\[
 \left|\mathfrak c-\left(1+\sum_{r=1}^{50}1/b_r\right)\right|
 \le 2\sum_{r=1}^{50}(10^{-67}+9\delta_r)+1250/5^{50}
 <10^{-29}.
\]
The recurrence \((a,b)\mapsto(3a+4b,2a+3b)\) from \((1,0)\)
gives the rational enclosure in (D9). This compares two constants
at fixed nonzero kick; it is not an exact identification with the
bare constant.
