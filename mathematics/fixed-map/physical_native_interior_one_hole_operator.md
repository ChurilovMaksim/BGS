# A central mark resolves the translated operator and the actual higher-support compensation

**BGS-TRACE-706.**
Use the literal \(U=KM,\ \tau=10^{-80}\), the adjacent band of R1,
\(k=m+1,\ H=\lfloor\gamma k\rfloor,\ 0<\gamma\le 1/2-10^{-50}\),
and the zero-character convention of B4. This proof allows every
odd dimension N. Take a date b such that
\(\min(b,k-b)-H\ge c_0 k\) for some fixed \(c_0>0\). Since dates
are numbered from the left starting at zero, placing \(K^{-1}\)
immediately before the b-th factor on the left of that factor
changes just that physical flight \(KM\) to M. The central-star
clock \(k=2b+1,\ b=6N/7\) meets the gap condition eventually.

## H1. Two marked slots

Let n range over the centered nonzero square \(\mathcal D_N\)
as in R1 and v over the **integer**, not modular, ball
\(\mathcal B=\{v:r(v)\le9N\}\), including zero. Define
\(\beta_X^{n,v}\) by inverse transform in B4 of
\[
  \operatorname{Tr}_\theta(\mathcal U^b E_v\mathcal U^{k-b} E_n).
\]
Here \(\mathcal U\) is the same fixed plane step at every compatible
return character; each integer Weyl is induced on the fibre where
it occurs. For an arbitrary complex array c let
\(\alpha_c(X)=\sum_{n,v}c_{n,v}\beta_X^{n,v}\).
Define the unnormalized operator \(\mathcal M\) of the actual
once-counted translated family \(\mathcal R_k(H)\) by the form
\(\sum_{(X,Y)\in\mathcal R_k(H)}
       \overline{\alpha_c(X)}\alpha_{c'}(Y)\).
Write \(V_f=\operatorname{Ad}_U\) on the traceless finite Weyl
basis, \(\mathcal V\) for the integer adjoint transfer, \(P_n,P_v\)
for restriction to the two index sets (and their adjoints for
extension by zero). Let \(P_0=|e_0\rangle\langle e_0|\) in the
second slot. Then
\[
 \boxed{
 \mathcal M=
    \sum_{1\le |j|\le H}
       \big(V_f^{-j}-P_n\mathcal V^{-j}P_n^*\big)
                      \otimes (P_v\mathcal V^{-j}P_v^*)
                  +O_{\rm op}(e^{-c k})
  =\left(\sum_{1\le |j|\le H} V_f^j\right)\otimes P_0
                                      +O_{\rm op}(\log N).
 }                                                                  \tag{H1}
\]
Also the unrestricted zero-lag Gram on these two slots is
\(I+O_{\rm op}(e^{-c k})\). Thus the raw sum over rotations on the
full group costs \(O(k)\) on unit vectors. In particular these
claims do not require the two-slot array to factor.

For the actual \(A=U^*-\overline{z_1}I\) and a central mark
\(D=K^{-\delta}\), \(|\delta|\le1\) real, where a power is the
specified exponential, the translated subtotal before normalization is
\[
        2H(1-|z_1|^2)|\tau_N(D)|^2+O(\log N) .                     \tag{H2}
\]
Here the entire two-slot insertion is \(U^b D U^{k-b} A\) at zero
character and the corresponding plane word with \(A^\#\) at
other characters. With \(\delta=0\) the operator specializes to the
ordinary translated ramp. With **one missing kick** \(\delta=1\)
its translated mass is \(O(N^{1-\epsilon})\), by the literal
single-kick trace bound. This is a family of selected signed
contributions, not a continuity assertion for the full band.

## H2. Root size and the crossed long segment

A two-pulse version of the macroscopic chord bound (O2)–(O6) gives
\[
               |\beta_X^{n,v}|\le C(\lambda-10^{-68})^{-k/2}.       \tag{H3}
\]
Here are the changes needed for that bound. The two real translations
are \(J_0 n/N\) and \(J_0 v/N\), at dates \(0,k-b\) counted
forward from the right, with \(J_0=-J\). Their sizes are bounded
since \(r(v)\le9N\). In (O5) replace the pulse by this sum of
two dated pulses. The same inverse of \(\mathscr L\) applied to
the linear forcings gives the sum of the two constant responses.
For the nonlinear correction use the date weight
\(2^{\operatorname{dist}(i,\{0,k-b\})}\) in cyclic time: the weight
ratio at separation d is at most \(2^{|d|}\), so the inverse estimate
is unchanged. The real translations have unit Fourier cost and
the Lipschitz bound in O2 remains \(10^{-35}\) on the same small
nonconstant ball. Thus the new base differs from the original in
the local norms by at most
\(C(2^{-|i|_k}+2^{-|i-(k-b)|_k})\), with a uniformly bounded sum.
The uniqueness argument of O2 is the same bounded two-sided
recurrence. On each of the two displaced edges use
\({\cal S}(Q,q-t_p)+t_q(q-t_p/2)\) with its own displacement t;
the shifts are real, the added terms linear and the cyclic Hessian
retains the same strict sign. Hence O3's translated contour proof
and the W4 graph bounds apply, with the change in the sum of the
logarithmic scalar factors bounded by the summed base changes
times a fixed constant by the contraction \(<.172\).
Each normalized transverse trace has error \(O(.22^k)\);
the remaining critical phase has modulus one. The ratio to the
original root modulus is therefore uniformly bounded. The R8
cone estimate proves H3, with no change in its exponent. The
winding convention is the same by B4, since both Weyls preserve
their current fibres. This argument needs no signed repetition
formula for a map with a missing kick.

For \(0\le j\le H\), first include every root and the whole strip
of offsets \(w\in\mathcal W_j\), including zero (for the zero-lag
Gram only take \(j=0,w=0\)). With n,v on the Y shore and \(n',v'\)
on the conjugated X shore, the crossed superoperator of R3 is
\[
 \mathscr R_{-n'}\,\mathcal B_j\,\mathscr L_n\,\mathcal V^j,\qquad
 \mathcal B_j=\mathcal V^{b-j}\mathscr L_v
                  \mathcal V^j\mathscr R_{-v'}\mathcal V^{k-b-j}.    \tag{H4}
\]
Indeed on the rotated return fibre \(\theta_j\), cyclic movement
of the outer j flights gives on the original fibre
\(\operatorname{Tr}_\theta(\mathcal U^{b-j}E_v
      \mathcal U^{k-b}E_n\mathcal U^j)\).
The other trace is cyclically written with \(E_{n'}\) first,
before conjugating. Its v' insertion is therefore on the right
after \(k-b\) steps, and the left v insertion occurs j steps
later. There is no scalar depending on the fibre. The same
character average and rebasing as R3 consequently give the signed
sum of entries from \(a\) to \(a+Nw\) in H4, multiplied by
\(\epsilon(a,w)\), over integer a. The four product phases use
the actual integer Weyls.

## H3. A common compression of the long operator

Truncate the adjoint flights as in R3 at \(D_0=\lceil k/100\rceil\),
writing \(\mathcal V_D\) for the truncation. All operator norms
of segments are at most two and the step error is at most
\(\delta_D=2\cdot10^{-75(D_0+1)}\). The total error in H4 on the
tested diagonals is exponential after summing all offsets and
polynomial factors, as follows. In R4 the four insertion jumps
cost at most \(20N/(1-\lambda^{-k})\) in either recurrence.
Thus at degree \(D'\ge D_0\) one has
\(r(a-b_w)\le 11D'+22N\), \(b_w=(T^k-I)^{-1}Nw\), eventually.
For \(r(a-b_w)\le200 k\) sum the \(O(k\delta_D)\) entry error
over \(O(k^2)\) points. Otherwise set
\(D'=\lfloor r(a-b_w)/50\rfloor\) so both truncated entries
vanish by this bound; the true entry costs \(O(k e^{-3r(a-b_w)})\).
The near error exponent \(-.75(\log10)k\) absorbs all
\(O(k\lambda^H)\) offsets, as does the far error.

On each retained path at every date \(j\le i\le k\),
\[
  |u(T^i b_w)|=\frac{N\lambda^i |u(w)|}{\lambda^k-1},\qquad
  |s(T^i b_w)|=\frac{N\lambda^{-i}|s(w)|}{1-\lambda^{-k}}
\]
are bounded by \(5N\). The same recurrence for the inhomogeneous
part holds at every date. Thus one may insert the **same**
projection P onto \(r\le100N\) at both endpoints of \(\mathcal B_j\)
and immediately before and after each of its two internal
multiplications, without changing any tested diagonal. This includes
both sides of simultaneous jumps at \(j=0\), by the same bounds.

For \(\ell\ge c_0 k,\ \ell\le k\), the extended G3 escape estimate is
\[
          P\mathcal V_D^\ell P=P_{\rm int,0}
                                          +O_{\rm op}(e^{-c' k}),    \tag{H5}
\]
where \(P_{\rm int,0}\) projects onto the one integer zero, not the
multiples of N. In detail the replacement by the exact operator
costs \(O(k\delta_D)\). In B9–B10 use
\(J'=\lceil c_0 k/100\rceil\); the radius envelope becomes
\(2J'+100N\,2^{-\min(i,\ell-i)}\). Hence after
\(\lceil\log_2(1+100N)\rceil\) steps from both ends the two caps
have radius \(2J'+1\), and the TRACE-501 exponent is
\(-22(\ell-O(\log N))+16(2J'+1)\). The relative truncation error
is \(O(k e^{-18J'})\). This proves H5 including the zero mode
by invariance. Apply H5 to the two outer gaps of H4. On the common
compression its long operator reduces to
\[
  \langle e_0,\mathscr L_v\mathcal V^j\mathscr R_{-v'}e_0\rangle
                P_{\rm int,0}+O_{\rm op}(e^{-c' k})
       =\langle e_{v'},\mathcal V^{-j} e_v\rangle
                P_{\rm int,0}+O_{\rm op}(e^{-c' k}).                \tag{H6}
\]
The inner truncation has been restored in norm, since the mark
radii lie in P. The last equality uses the integer star involution
and the product phase at opposite labels. The exponential constant
in H5 may be extremely small, so multiplying its error by the
number of offsets would **not** justify this step in the sum.

## H4. Summing the shifted short row with no exponential loss

Fix the two long endpoint labels \(z,z'\) in P. The short-row
factor multiplying the long matrix entry in H4, up to left and
right product phases independent of w, is exactly
\[
 \sum_{w\in\mathcal W_j}\epsilon(z'-n',w)
           (\mathcal V_D^j)_{z-n,\,z'-n'-Nw}.                       \tag{H7}
\]
Indeed the final label satisfies \(a+Nw=z'-n'\) and
\(\epsilon(a,w)=\epsilon(z'-n',w)\). The row of the truncated transfer
can be nonzero only for \(|w|\le C\lambda^j\) by the backward
forced recurrence from \(z-n\). On that finite range the two hard
strip predicates have a separated Fourier expansion with coefficient
absolute sum \(O((1+k)^2)\). To verify this, the two real linear forms
take values in \(\mathbb Z+\mathbb Z/\sqrt2\) of height \(e^{O(k)}\).
Their thresholds \(4,4\lambda^j\) have the same kind of height,
so all nonzero margins are at least \(e^{-Ck}\) by the quadratic norm.
For each two-sided interval predicate use one smoothed interval
on a period of length \(e^{O(k)}\) containing the whole sampled range,
enlarge the endpoints slightly to include equality, and smooth in
the gaps. Its coefficients are bounded by \(C/(1+|n|)\) from total
variation and \(e^{Ck}/(1+|n|)^2\) from two integrations by parts.
Summing their minimum costs \(O(1+k)\) per predicate. Thus the product
is an absolutely summable combination of \(e(\zeta\cdot w)\) at
arbitrary real frequencies \(\zeta\) with the stated polynomial cost.

For each such wave, sum over **all** w in H7 after multiplying by
that wave and dropping the strip restriction. The modulus of the
result is at most two. To see it, conjugate the expression and put
\(\xi=\zeta/N\). Up to a common scalar it is the coefficient against
\(W_{z'-n'}\) of the zero-character folding of
\[
             \mathfrak m_\xi (\mathcal V_D^*)^j e_{z-n},
   \qquad \mathfrak m_\xi e_a=e(\xi\cdot a)e_a .
\]
This follows from the integer alias sign with
\(z'-n'-Nw\), since the extra phase is
\(e(\xi\cdot(z'-n'-Nw))\). The modulation is an integer star
automorphism. Moving it through a backward bare flight uses
\(\mathfrak m_\xi\mathcal T^{-1}
 =\mathcal T^{-1}\mathfrak m_{T^{-t}\xi}\); through a truncated
kick it translates the real generator by the current real parameter.
Thus after folding the result is a sequence of finite backward flights
and truncated, possibly differently translated, inverse kicks on
one finite Weyl of norm one. The Taylor bound is unchanged, so the
norm is at most \((1+\delta_D)^j\le2\). No unrestricted integer
coefficient vector is assigned a square-summable periodic norm.
We have proved the polynomial bound for H7. Since both z,z' range
over \(O(N^2)\) labels, all H6 errors now remain exponentially small
in the actual sum, without comparing their exponent with \(\log\lambda\).

For the surviving \(z=z'=0\), R5–R6 apply unchanged: the product
phases are one, all reachable offsets lie in the strip by the
backward bound on the short segment with centered n,n', and the
whole fold equals \(\langle W_{n'},V_f^{-j}W_n\rangle\) to exponential
precision. The zero-offset member alone similarly gives
\(\langle e_{n'},\mathcal V^{-j} e_n\rangle\). Both are multiplied
by the second-slot coefficient in H6. At \(j=0,w=0\) the same
calculation gives the two Kronecker symbols and proves the Gram claim.
Constants remain exponential in operator norm after summing or
testing the polynomially many indices.

Use H3 and the R5 combinatorial estimate to remove duplicates,
imprimitive strip assignments and same-orbit collisions at exponential
cost. The transposed strips supply the adjoint operators. Subtract
the zero offsets and sum to obtain the first expression in H1.
For \(6\lceil\log N\rceil\le j\le k\), B8 gives
\(\|P_n\mathcal V^{-j}P_n^*\|=O(N^{-12})\) and
\(\|P_v\mathcal V^{-j}P_v^*-P_0\|=O(N^{-12})\):
replace N in the radius envelope B10 by \(9N\), with the same
eventual cap length \(\le2\lceil\log N\rceil\). Shorter lags
have operator norm at most two per orientation. This proves the
second expression in H1.

## H5. The physical central deletion and a true higher-support identity

Truncate the integer exponential of \(K^{-\delta}\) at Taylor degree N.
The retained radius is \(\le9N\) and the coefficient tail in
\(\ell^1\) is \(\le2(2e|\tau|)^{N+1}\) uniformly in \(|\delta|\le1\).
This very small error may even be summed over \(|G_k|^2\) pairs:
on every compatible fibre the trace error is bounded by N times the
tail by Hilbert--Schmidt Cauchy, and every full trace has modulus
at most N since the lifted centered A has normalized Hilbert--Schmidt
norm at most one at every fibre. The inverse character transform
has the same bounds. The integer zero coefficient differs from
\(\tau_N(K^{-\delta})\) by \(O(e^{-cN})\), by the further .03N
tail of I2 for this scalar alone. The integer coefficient vector
has norm \(1+O(e^{-cN})\). Apply H1 with the factored array:
the first finite vector A is fixed by \(V_f\) and has squared norm
\(1-|z_1|^2\). This proves H2.

For the central star of S1–S4, \(k=12N/7+1\) is **odd**.
Every imprimitive label therefore has period at most \(k/3\).
There are at most \(Ck\lambda^{k/3}\) such labels, and H3 plus
the polynomial coefficient cost gives an exponentially small sum
of their absolute amplitudes, for the marked word and the unmarked
one. The other full shore costs at most N by its zero-fibre trace.
Rotations cost \(O(k)\) before normalization by the Gram estimate.
Together with H2 this proves
\[
 F_{\mathcal D\setminus\{b\}}^{\mathcal C}
      =|\tau_N(U^b K^{-1} U^{k-b} A)|^2+O(1/N)=O(1).
\]
No signed imprimitive theorem for a nonperiodic altered map is used.
The same bound for \(F_{\mathcal D}^{\mathcal C}\) holds by the
unmarked case. Thus the true complementary restriction now gives
\(\sum_{D\ni b} E_D^{\mathcal C}
 =F_{\mathcal D}^{\mathcal C}-F_{\mathcal D\setminus\{b\}}^{\mathcal C}
 =O(1)\). Subtracting the singleton b and the complete two-date
star of S2 proves the localized higher-support compensation
\[
 \boxed{\quad
     \sum_{\substack{D\subset\mathcal D,\ b\in D\\ |D|\ge3}}
          E_D^{\mathcal C}=+12N/7+O(N^{1-\epsilon}).
 \quad}                                                             \tag{H8}
\]
This identifies a signed aggregate of actual supports after both
geometric deletions at a single clock. It does not evaluate the
net complementary band or assert a form-factor law.

## H6. Uniform attenuation under a scaled central change

The same actual translated set has an explicit local response to
changing the central kick by relative amount \(\delta_N\), \(|\delta_N|\le1\).
Let \(x=N\delta_N\tau\), with the original ambient
\(\tau=10^{-80}\), and \(b(x)=\int_{\mathbb T^2}e^{-ixg(z)}\,dz\).
For a central date obeying the margin in H1 at every clock, the
canonical translated weighted band is
\[
                        8\gamma\,|b(x)|^2+O(N^{-\epsilon})
\]
uniformly over this real family. In particular any fixed nonzero
central change removes the translated limit, while \(\delta_N=0\)
recovers \(8\gamma\). Changes of size \(O(N^{-1})\) in the kick
parameter interpolate by the specified classical characteristic
function. These are comparison words with one changed flight, not
new assertions about the unmodified full physical form factor.

To check the uniform claim, apply H2 to \(D=K^{-\delta_N}\).
For \(|x|\le N^{1/10}\), the scalar symbol estimate J7 gives
\(\tau_N(D)=b(x)+O((|x|+x^2)/N+e^{-cN^{1/10}})\) with
the literal ordinary symbol and aliases. For \(|x|\ge N^{1/10}\),
TRACE-106 bounds \(|\tau_N(D)|\) by \(C|x|^{-1/9}\) uniformly
and J5 gives a power bound for \(b(x)\). Hence the squared moduli
differ by a power-small error uniformly. In H2,
\(1-|z_1|^2=1+O(N^{-2})\); \(N^{-2}\sum_m w_*(m/N)2H_k
=8\gamma+O(N^{-1})\). The remainder contributes
\(O(\log N/N)\) over the whole band. This proves the claimed
uniform scale without changing the order of the long-time and
semiclassical limits.
