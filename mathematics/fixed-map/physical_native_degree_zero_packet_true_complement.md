# Active endpoints after the actual primitive and translated deletions

**BGS-TRACE-703.**
Use the [finite kick packet calculus](physical_native_degree_zero_finite_kick_packets.md), the [uniform packet power bound](physical_native_degree_zero_packet_power.md), and (C1)–(C3) of the [degree-zero true complement](physical_native_degree_zero_true_complement.md). The
geometric sets are exactly those of (R1) in the translated-ramp
theorem, on **common bare labels**. This section takes the literal
matrix \(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\),
\(m\in I=[5N/4,7N/4]\cap\mathbb Z\), \(k=m+1\),
\(H_k=\lfloor\gamma k\rfloor\), \(0<\gamma\le 1/2-10^{-50}\),
and dimensions supported on any fixed finite set of odd primes.
The elementary bare estimates here hold for every fixed
\(0<\gamma<1/2\). The restriction as in R1 keeps exactly the
same geometric selection as for the original map.

## X1. Statement

Let \(\mathcal R_k\) be the once-counted translated family of R1
and let \(\mathcal C_k\) consist of all primitive distinct-orbit
pairs **not** in \(\mathcal R_k\).
For a fixed prefix/suffix date set D as in P1, the signed exact-support
subtotal with the pair restriction \(\mathcal S_k\) is denoted by
\(E_D^{\mathcal S}(m)\). The definition via real independent flight
times is given below; it keeps the physical insertion
\(A=U^*-\overline{z_1}I\) fixed, \(z_1=\tau_N(U)\), and uses
\(N^{-2}\) on the unnormalized pair sum. For \(B\subset D\), put
\[
  f_B=-g+\sum_{p\in P}g_p+\sum_{q\in Q'}g_{-q},\qquad
  b_B(x)=\int e^{ix f_B(z)}dz,\qquad
  p_D(x)=\sum_{B\subset D}(-1)^{|D|-|B|}|b_B(x)|^2 ,
\]
where P and \(Q'\) are the prefix and suffix lists of B, and
\(x=N\tau\). For some \(\epsilon>0\), uniformly at all sufficiently
small real \(|\tau|\), possibly depending on N,
\[
 \boxed{
 \begin{aligned}
 E_D^{\mathcal R}(m)&=
               p_D(x)\frac{2H_k}{N^2}+O_{\ell^1(I)}(N^{-\epsilon}),\\
 E_D^{\mathcal C}(m)&=
               p_D(x)\left(|\tau_N(M^m)|^2-\frac{2H_k}{N^2}\right)
                               +O_{\ell^1(I)}(N^{-\epsilon}).
 \end{aligned}}                                                     \tag{X1}
\]
The bounds allow bounded clock weights. As in P1, **the smallness
threshold can depend on the fixed schedule**. For the literal
symbol and \(D\subset\{0,m\}\) these estimates hold throughout
\(|\tau|\le10^{-80}\). In this last case, writing
\(b(x)=\int e^{-ixg(z)}dz\), the multipliers are exactly
\[
  p_\emptyset=|b|^2,\quad p_{\{0\}}=p_{\{m\}}=1-|b|^2,\quad
  p_{\{0,m\}}=-2(1-|b|^2).                                        \tag{X2}
\]
At a fixed admissible nonzero coupling the multiplier for nonempty
D may be replaced by \((-1)^{|D|-1}|D\cap\{0,m\}|\) at a
power-small error by P1 and finite type. For example along \(7^n\)
with canonical weight \(w_*\), the two singleton endpoints therefore
each give \(187432/114095-8\gamma\) on the **true complementary**
set, while requiring both endpoints gives minus twice that number.
Here the bare comparison is the elementary seven-power calculation
and \(N^{-2}\sum_m w_*(m/N)2H_k\to8\gamma\).
In particular these three nonzero signed contributions cancel to
leading order. This does not evaluate arbitrary interior schedules,
their sum, or the complete complementary band.

## X2. What is being selected

For independent real kick times in the k flights, use (B4) to define
the common label coefficients \(\alpha_X\) by the inverse compatible
character transform of the inserted trace. The insertion at every
character is the same integer lift
\(A^\#=\sum_{n\in\mathcal D_N}a_n E_n\) as in R1, not a reconstruction
of a new adjoint at that character. For \(B\subset D\) write
\(\alpha_X^B\) for the value with kick time \(\tau\) at dates in B
and zero elsewhere. Define
\[
 F_B^{\mathcal S}(m)
   =N^{-2}\sum_{(X,Y)\in\mathcal S_k}
                       \overline{\alpha_X^B}\alpha_Y^B,\qquad
 E_D^{\mathcal S}(m)=
       \sum_{B\subset D}(-1)^{|D|-|B|}F_B^{\mathcal S}(m).          \tag{X3}
\]
For each finite N,k the character transform is finite and the
ordered exponentials on the comb fibres are entire. Restricting
to real times, the paired products have absolutely convergent
multivariate Taylor expansions on compact sets. Thus (X3) gives
exactly positive **combined** degree across the two shores at every
date of D, degree zero elsewhere. At full folding this equals the
adjoint support of P2. For restricted pairs no identification of
individual Lie letters after rotating one shore is needed or claimed.
The pair masks in (X3) are independent of these times. At all flight
times equal to the physical coupling the underlying pair expression
is exactly R1, not a different set of shifted labels.

With the plane metaplectic convention fixed as in B4 use P2 to write
\[
  W_B=B_P M^m B_{Q'} M
       =B_P M^k\widetilde B_{Q'},\quad
  \widetilde B_{Q'}=M^{-1}B_{Q'}M
                    =\prod_{q\in Q'}^\downarrow K_{-q-1}.
\]
This is an identity of plane operators by exact integer covariance.
On **each** compatible return fibre \(B_P\) is fibre preserving,
so trace cyclicity gives
\[
  \operatorname{Tr}_\theta(W_B A^\#)
       =\operatorname{Tr}_\theta(M^k C_B),\quad
  C_B=\widetilde B_{Q'} A^\# B_P=\sum_{n\in\mathbb Z^2}c_n E_n,
  \qquad
  \alpha_X^B=\sum_n c_n\beta^{n,0}_{k,X}.                            \tag{X4}
\]
The last identity follows by uniqueness in B4. The coefficients
are **integer**, not the folded coefficients chosen at zero
character. There is no fibre-dependent scalar or rebasing of X.
Writing \(\pi_0 E_n=W_n\), \(D_B=B_{Q'} K^{-1} B_P\), and using
the same notation for packet matrices after folding, one gets
\[
   \pi_0 C_B=M^{-1}D_B-\overline{z_1}\widetilde B_{Q'} B_P .          \tag{X5}
\]
In particular \(\|\pi_0 C_B\|_\tau\le1\) and
\(|z_1|=O(N^{-1})\) by the uniform small-time one-step estimate
used in J1. The unrestricted \(F_B^{\rm all}\) is exactly P2 and
differs in band \(\ell^1\) from
\(|b_B(x)|^2|\tau_N(M^m)|^2\) by a power-small error: use P5
with A1, the bounded bare energy and Cauchy. When B is a singleton
endpoint \(D_B=I\) exactly and no packet estimate is required.

## X3. Integer tails, all offsets and the short folding

Left or right multiplication by a unitary exponential is an isometry
on the integer twisted coefficient \(\ell^2\) space (the generators
are bounded self-adjoint convolutions there). Thus
\(\|c\|_2=\|a\|_2\le1\). With
\(R=\max(1,\max\|T^\ell v\|_\infty)\) over the generator frequencies
of P and \(Q'\) in (X4), i.e. \(\ell=p,-q-1\), truncate their
combined exponential degree at \(\lfloor .02N/R\rfloor\). The initial
\(\ell^1\) norm is \(\le N\) by Cauchy. The coefficient tail has
\(\ell^1\) norm bounded by
\[
 N\sum_{d>.02N/R}(N|\tau|\,|B|\textstyle\sum_v |g_v|)^d/d!
                  \le C e^{-cN}
\]
after choosing the schedule threshold sufficiently small. For the
literal two ends \(R\le63,\ |B|\le2,\ \sum|g_v|<2\), so this
holds throughout the stated interval. It follows that
\(\sum_{\|n\|_\infty>.53N}|c_n|=O(e^{-cN})\),
\(\sum |c_n|\le C N\). In particular C1 gives
\(|\alpha_X^B|\le C N |G_k|^{-1/2}\).

One must **not** multiply the tail by the exponential number of offsets.
For each fixed n,n' of arbitrary integer size the bare identity (R3)
holds without any centering requirement: it is B4 with the exact
integer Weyls, followed by the same telescoping of alias signs.
There is just one possible initial integer label v for each w, since
\[
       (T^k-I)v=Nw+n'-T^{k-j} n.                                    \tag{X6}
\]
If two such labels are equal mod N then the offsets are equal mod
\((T^k-I)\mathbb Z^2\). All offsets in one strip are distinct there
by R5. Thus at fixed j,n,n' the sum **of the moduli of the signed
deck subtotals** over the strip is at most \(N^2\), independent of
the labels. This also applies to the single zero deck at every j.
Consequently replacing both c arrays by the .53N restrictions costs
exponentially little after all polynomial factors. Use the full
pointwise bound above, not a truncated replacement, for the later
duplicate counts.

For the retained labels, \(r(n),r(n')\le .53(1+1/\sqrt2)N<.91N\).
As in C2 the bare long segment of (R3) equals its integer zero
projection on the indicated diagonal. Explicitly at the dates
\(i=j+h,k-h\), \(h=\lceil2\log_\lambda k\rceil\), (X6) and
\(v_i=T^i v+T^{i-j}n\) between jumps give
\[
 \begin{aligned}
 |u(v_i)|&\le C N\lambda^{i-k},\\
 |s(v_i)|&\le C N\lambda^{j-i}.
 \end{aligned}
\]
Here the apparent expanding n term cancels against the n part of v
in (X6); the strip has \(|u(w)|\le4,\ |s(w)|\le4\lambda^j\).
In fact either interior point must be the zero integer label for
large k. Hence (R5) reduces to
\(\epsilon(n',w){\bf1}_{T^{-j}n=n'+Nw}\). Every matching w lies
in the strip since both radii are \(<N\). The sum over w is
**exactly** \(\langle W_{n'},Q^{-j}W_n\rangle_{\tau_N}\),
\(Q=\operatorname{Ad}_M\), also for noncentered n,n' and zero:
the sign uses the full representative n'. Restoring tails in the
finite matrix costs exponentially little by their \(\ell^1\) bound.
By (X5) the unrestricted strip subtotal for each j, before the
\(N^{-2}\) normalization and including zero offset, is therefore
\[
   \langle\pi_0 C_B,Q^{-j}\pi_0 C_B\rangle_{\tau_N}+O(e^{-cN})
     =\langle D_B,Q^{-j}D_B\rangle_{\tau_N}+O(N^{-1}).                \tag{X7}
\]

## X4. Lag sum and geometric exclusions

For \(|x|\ge N^{1/10}\) and nonconstant \(f_B\), (A2) and finite type
give
\[
  \sum_{j=1}^{H_k}\langle D_B,Q^{-j}D_B\rangle_{\tau_N}
            =H_k|b_B(x)|^2+O(N^{1-\epsilon}).                       \tag{X8}
\]
For smaller \(|x|\) the same follows by positive permutation averaging,
as follows. Remove the scalar, \(Y=D_B-\tau_N(D_B)I\), and take the
entrywise moduli y of its coefficients in the raw Weyls. The proof
of J6 applied to these moduli, with the low-frequency tail from P5,
gives \(\|\mathsf P_{\rm perm} y\|_2\le C N^{-3/10}\), where
\(\mathsf P_{\rm perm}\) averages the permutation \(v\mapsto Tv\)
through its common \(Q_N=O(N)\) period. Indeed the retained nonzero
orbits have length \(\gtrsim N^{4/5}\) and the coefficient \(\ell^1\)
norm is \(O(N^{1/10})\). Thus the sum of absolute Y correlations
over \(O(N)\) consecutive lags is at most
\(C Q_N\|\mathsf P_{\rm perm} y\|_2^2=O(N^{2/5})\), since we may
majorize by the corresponding nonnegative permutation correlations
and complete periods. The scalar is \(b_B(x)+O(N^{-1/2})\)
by P5's small-scaled proof. This proves (X8) also here. For singleton
endpoints (X8) is exact since \(D_B=I\).

For zero offset, (X6) with \(w=0\) gives the C3 argument verbatim
at retained radius: \( |u(v)|\le C N\lambda^{-j}\),
\(|s(v)|\le C N\), forcing \(v=0\) for \(j>C'\log N\)
by \(|u(v)s(v)|\ge1/2\) at nonzero integer v. Then
\(n'=T^{k-j}n\), forcing \(n=n'=0\) when also \(k-j>C'\log N\).
The zero-lag subtotal for the retained field is
\(\sum|c_n|^2\le1\): at \(j=0\),
\((T^k-I)(v+n)=n'-n\) forces \(v+n=0,\ n=n'\)
by the same invariant. Thus each of the \(O(\log N)\) boundary
lags costs at most one by Cauchy. In the middle the contribution
is \(|c_0|^2\) per lag, and
\[
 |c_0|=|\tau_N(\pi_0 C_B)|+O(e^{-cN})
      \lesssim |\tau_N(M^{-1} D_B)|+N^{-1}+O(e^{-cN})
      = O(N^{-\epsilon}).
\]
Indeed the retained array contains no other multiple of N.
Use P5 with A1 at clock \(-1\), and
\(|\tau_N(M^{-1})|\le C/N\) by the bare fixed-label count.
This proves a power-small band cost for all rotations, including
the zero offsets of the selected strips and their transposes.

For primitive and distinct-orbit enforcement and once counting
use the R5 collision estimate with
\(|\alpha_X^B|\le C N|G_k|^{-1/2}\). All multiple-assignment and
bad-pair errors there are exponentially small for each fixed gap
\(1/2-\gamma>0\). For the removal of unrestricted imprimitive
shores use C3's signed bare repetition formula for every integer
n: the \(G_d\) subtotal at proper \(d\mid k\) has modulus at most
\((k/d)N\sqrt{|G_d|/|G_k|}\), uniformly in n, by the bare all-character
bound at dimension \((k/d)N\). This formula uses
\(\beta^{n,0}_{k,X}=\xi_{n,k}e(n\cdot X)\beta^{0,0}_{k,X}\),
\(|\xi_{n,k}|=1\), valid on the integer cover without reduction.
The coefficient \(\ell^1\) bound and Möbius inversion give an
exponentially small imprimitive sum; the opposite unrestricted
shore has modulus at most N by (X4) and \(\|\pi_0 C_B\|_\tau\le1\).

Consequently (X7)–(X8), their transposes and the zero-offset bound
give the first formula of (X1) after (X3). Subtracting these and
the negligible rotations and imprimitive shores from the full
folded profile of X2 gives the second. This proves the claimed
signed support decomposition on the actual geometric sets, not
an interchange of the physical map with its bare counterpart.
