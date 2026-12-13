# A once-counted nearly full ramp on distinct primitive bare labels

**BGS-TRACE-695.** This uses the actual fixed nonzero
kick, odd N, zero character and the **adjacent** expansion, not a
changed coupling, a family of boundary conditions in the observable,
or a replacement of signed phases by moduli. The proof uses
[the cyclic insertion frame](physical_native_cyclic_insertion_frame.md)
(B4)–(B10) and the notation of
[adjacent rotation summability](physical_native_adjacent_rotation_summability.md).
Only the weaker \(O(\log N)\) bound of (B14) would be needed for
the limiting band result; (D1) gives a bounded error per clock.

## R1. The selected family and its limit

Write \(m\in[5N/4,7N/4]\cap\mathbb Z,\ k=m+1,\ G_k=\operatorname{Fix}(L^k)\),
\(U=U_N,\ z_m=\tau_N(U^m)\), \(\tau_N=\operatorname{Tr}/N\), and
\[
  A=\Pi U^*,\qquad a_n=\tau_N(W_n^* A),\qquad
  \alpha_X=\sum_{n\in\mathcal D_N} a_n\beta^n_{k,X},
  \qquad N^{-1}\sum_X\alpha_X=z_m-\overline{z_1}z_{m+1}.
\]
As before, \(\mathcal D_N\) uses the centered integer square without
zero and a is extended by zero beyond it. Thus
\(\|a\|_2^2=1-|z_1|^2=1+O(N^{-2})\).
Use \(T=L^{-t}\), \(J(x_1,x_2)=(x_2,-x_1)\), so \(JL=TJ\).
The label isomorphism
\[
  \iota:G_k\longrightarrow\mathbb Z^2/(T^k-I)\mathbb Z^2,
       \qquad \iota(X)=J(L^k-I)X
\]
intertwines L with T. Write \(Z_w=\iota^{-1}([w])\). Set
\[
 \lambda=3+2\sqrt2,\quad
 u(w)=w_1+w_2/\sqrt2,\quad s(w)=w_1-w_2/\sqrt2,\quad
 r(w)=\max(|u(w)|,|s(w)|).
\]
Thus \(u(Tw)=\lambda u(w),\ s(Tw)=\lambda^{-1}s(w)\).
For \(1\le j\le H_k=\lfloor\gamma k\rfloor\) take the **whole**
integer strip
\[
 {\cal W}_j=\{w\in\mathbb Z^2:|u(w)|\le4,\ |s(w)|\le4\lambda^j\},
 \qquad \gamma=\tfrac12-10^{-50}.
\]
The following also holds for any fixed \(0<\gamma\le\tfrac12-10^{-50}\).

For each j take pairs \(Y=L^j(X+Z_w)\), \(w\in{\cal W}_j\setminus\{0\}\),
and also their transposes. Retain only X,Y both of least period k
on **distinct** L-orbits. Let \(\mathcal R_k\) be the resulting
ordinary set of ordered pairs, **counted once** even if more than
one date qualifies. Then
\[
 \boxed{\quad\sum_{(X,Y)\in\mathcal R_k}\overline{\alpha_X}\alpha_Y
              =2 H_k(1-|z_1|^2)+O(1).\quad}                        \tag{R1}
\]
The implicit constant is independent of the clock. In particular with
\(w_*(t)=16(1-4|t-3/2|)_+^2\),
\[
 N^{-2}\sum_m w_*(m/N)
        \sum_{(X,Y)\in\mathcal R_{m+1}}\overline{\alpha_X}\alpha_Y
                   \longrightarrow 8\gamma .                       \tag{R2}
\]
Indeed \(\int t w_*(t)\,dt=4\).
The target for the **whole** adjacent expression is \(8/3\), not
\(8\gamma\). Hence if the CUE band holds, the remaining signed part
must tend to \(8/3-8\gamma\), which is negative for every
\(\gamma>1/3\). The result does not determine that remainder.
It is an aggregate over all the specified offsets, not a statement
for an arbitrary choice of one offset, nor a lower bound for the
unmasked trace square. The geometry is that of the common bare
label before the different Weyl displacements in \(\alpha\).

## R2. Exact fixed-deck identity, including the alias sign

For the moment include zero offset, all roots and count each date
separately. For centered nonzero n and \(n'\) let
\[
  C_{j,w}(n,n')=\sum_{X\in G_k}
        \beta^n_{k,L^j(X+Z_w)}\,\overline{\beta_{k,X}^{n'}} .
\]
On the integer cover use \(\mathcal V\), \(\mathscr L_n\),
\(\mathscr R_n\) as in (B6), and write
\(\epsilon(v,w)=(-1)^{v_1w_2+v_2w_1+Nw_1w_2}\).
Then **for the specified representative** w one has
\[
 C_{j,w}(n,n')=
 \sum_{v\in\mathbb Z^2}\epsilon(v,w)
 \langle e_{v+Nw},
   \mathscr R_{-n'}\mathcal V^{k-j}\mathscr L_n\mathcal V^j e_v\rangle .
                                                                    \tag{R3}
\]
Indeed (B4)'s change of variable \(Y=L^j(X+Z_w)\) contributes
\(\chi_\theta(-Z_w)=e(-\vartheta\cdot w)\) since
\(\vartheta=J\theta\). Thus the character average of (B5) selects
the ending class \([w]\), not its negative. Each retained word has
a unique integer lift of its initial residue for which the endpoint
is exactly \(v+Nw\), since \(T^k-I\) is nonsingular. The input/output
alias ratios in (B6) telescope on this lift, leaving exactly
\(\epsilon(v,w)\), as the central character has been removed.
The fixed-time ordered word expansion is absolutely convergent.
This proves (R3) without assuming the individual intermediate labels
stay in a fundamental domain.

## R3. A common truncation and the long-segment estimate

Put \(D=\lceil k/100\rceil\) and truncate each kick's ordered
exponential through degree D, writing \(\mathcal V_D\) for the
resulting transfer. A retained flight is \(v\mapsto Tv+f\) with
\(r(f)\le9D\) by the actual generator support. By the same estimate
as [TRACE-501](physical_native_weyl_deck_eighty_percent.md), for
every integer \(D'\ge D\)
\[
 \|\mathcal V-\mathcal V_{D'}\|\le
   2\cdot10^{-75(D'+1)}=:\delta_{D'},\qquad
                        (1+\delta_D)^k\le2 .
\]
It holds also in the zero-character finite matrix algebra:
the absolute generator column and row sums are at most \(104 N\)
before multiplying by \(\tau\), and \(e\,104N|\tau|/(D+1)<10^{-75}\).
The integer multiplications \(\mathscr L,\mathscr R\) are unitary.
Thus each **matrix entry** of the whole word changes by
\(O(k\delta_{D'})\).

To control the infinite sum in (R3), put
\(b_w=(T^k-I)^{-1}Nw\). Along a contributing truncated path let
\(v_i\) be the label after i flights, including n at date j and
\(-n'\) at date k, and \(v_0=v\).
Then \(v_i-T^i b_w\) is periodic across its two endpoints and has
the same one-step forcings, including those two extra jumps.
Solving its stable recurrence from the past and unstable one from
the future, with the forcings periodically extended, gives
\[
             r(v-b_w)\le 11D'+4N .                                  \tag{R4}
\]
In fact the ordinary forces cost at most
\(9D'/(1-\lambda^{-1})<11D'\) and \(9D'/(\lambda-1)\) respectively,
and each extra jump at most \(N/(1-\lambda^{-k})\).
For \(r(v-b_w)\le100k\), sum the entry error over \(O(k^2)\)
points. Otherwise put \(D'=\lfloor r(v-b_w)/50\rfloor\).
Both truncations now give zero by (R4), and the true entry is
\(O(k e^{-3r(v-b_w)})\). Thus the **total** error per w and n,\(n'\)
in (R3) is \(O(k^3\delta_D+k^3 e^{-200k})\), uniformly in the
location of the shift. It remains exponentially small even after
summing \(O(\lambda^{k/2})\) offsets and polynomial factors.

Split just the **long segment**
\(\mathcal V_D^{k-j}=P_0+Q_D^{k-j}\) with \(P_0\) the single
integer zero. Nonzero multiples of N remain in \(Q_D\). Its entire
contribution to (R3) is exponentially small, including the case
where the short segment starts at zero. Here is a uniform proof.
Take \(h=\lceil 2\log_\lambda k\rceil\). At the two dates
\[
                     i=j+h,\quad i=k-h
\]
the bound from (R4)'s recurrence sharpens to \(r(v_i)\le11D+1\).
Indeed the extra jumps are at cyclic distances at least h and cost
\(O(N\lambda^{-h})\). Also
\[
 |u(T^i b_w)|=\frac{N\lambda^i |u(w)|}{\lambda^k-1},
 \qquad
 |s(T^i b_w)|=\frac{N\lambda^{-i}|s(w)|}{1-\lambda^{-k}},
\]
both \(O(N\lambda^{-h})\) by the **stable-long** strip and
\(j+h\le i\le k-h\). These dates lie strictly between the insertions.
Every nonzero long-segment history therefore crosses the same
projection P onto \(0<r(v)\le11D+1\) at both dates. In its part
of (R3) we may replace \(Q_D^{k-j}\) by
\[
             Q_D^h P Q_D^{k-j-2h}P Q_D^h
\]
exactly on the indicated diagonal. No nonzero ordered flight can
hit integer zero. By (501.2), extended to nonzero multiples as in B3,
the middle compressed operator has trace norm at most
\[
        C\exp[-22(k-j-2h)+16(11D+1)] .
\]
Indeed sum all its absolute entries using the first-column decay,
undoing the telescoping weight at the two bounded endpoints.
The two caps and the short segment have bounded operator norms.
The absolute sum on any shifted diagonal of a trace-class operator
is bounded by its trace norm. Thus this entire contribution is
\(O(e^{-8k})\) for all large k, uniformly **per** w,n,\(n'\).
This also controls the complementary one-zero term without assuming
cancellation among the offsets.

## R4. The short segment folds to the actual finite invariant vector

With \(P_0\) on the long segment the initial label has to be
\(v=-n'-Nw\), and the short segment must end at \(-n\) just before
the left multiplication. Both exterior product phases are one,
and \(\epsilon(-n'-Nw,w)=\epsilon(n',w)\). The truncated transfer
preserves the involution \(E_v^*=E_{-v}\). Thus this contribution
to (R3) is exactly
\[
        \epsilon(n',w)\,\overline{(\mathcal V_D^j)_{n,n'+Nw}} .       \tag{R5}
\]
After multiplication by \(a_n\overline{a_{n'}}\) and summation it
is \(\langle a_w,(\mathcal V_D^*)^j a\rangle\), where
\(a_w(n'+Nw)=\epsilon(n',w)a_{n'}\), zero elsewhere.

All backward-reachable inputs of this short power lie in the chosen
strip of offsets. In fact for a path from \(n'+Nw\) to n,
\[
 \begin{split}
 |u(n'+Nw)|&\le\lambda^{-j}|u(n)|+9D/(\lambda-1),\\
 |s(n'+Nw)|&\le\lambda^j(|s(n)|+9D/(1-\lambda^{-1})).
 \end{split}
\]
Since \(9D\le .2N\) eventually and \(r(n),r(n')<N\),
these imply \(w\in{\cal W}_j\). Hence the sum over that finite
strip is the same as the full folded sum. To see the normalization,
the zero-character folding map sends \(e_{v+Nw}\) to
\(\epsilon(v,w) W_v\) for each centered v. It intertwines the
integer adjoint transfer and the finite one, **also for the
truncated reversed transfer**: reverse bare flight is exact and
the kick generator is skew-adjoint in both representations, so
negative-time truncation is the adjoint Taylor polynomial.
The input here has finite support, so folding is purely algebraic.
The sum of (R5) against the coefficients and over the strip is
therefore
\[
       \langle A,(\mathcal V_{\rm fin,D}^*)^j A\rangle_{\tau_N}
          =\langle A,\operatorname{Ad}(U)^{-j} A\rangle_{\tau_N}
                      +O(k\delta_D)
          =1-|z_1|^2+O(k\delta_D),                                    \tag{R6}
\]
because A commutes with U. No infinite coefficient field is used as
a square-summable vector, and no absolute growth over \(Nk\) appears.
Equivalently the folded output uses at most \(O(N^2\lambda^j)\)
labels and the portion of the periodically extended coefficient
vector on them has norm \(O(\lambda^{j/2})\).
From R3 and \(\|a\|_1\le N\) it follows uniformly for each selected j
that the early signed subtotal, including \(w=0\) and all roots,
is \(1-|z_1|^2+O(e^{-c k})\). The transposed subtotal is its conjugate,
with the same accuracy.

## R5. Quotient representatives, collisions, and exact exclusions

Here are the counting details required before using this result
for an **ordinary set**. In the quotient by \((T^d-I)\mathbb Z^2\)
any two different representatives of one class have difference v
satisfying
\[
       |u(v)s(v)|\ge c\lambda^d ,
\]
since \(|u(l)s(l)|=|l_1^2-l_2^2/2|\ge1/2\) for nonzero integral l.
In particular the w in each strip are distinct modulo \(T^k-I\)
for large k, and their number is \(O(\lambda^j)\) by a lattice-cell
bound. The transposed family can be written as lag \(-j\) with
offset \(w'=-T^j w\), now in the strip
\(|u(w')|\le4\lambda^j,\ |s(w')|\le4\).
For either orientation the number of representatives of a fixed
class modulo \(T^d-I\) in its strip is at most
\(C(1+\lambda^{j-d})\): the bounded coordinate is at most 4,
so the long coordinates in the class are separated by at least
\(c'\lambda^d\).

Consider two different signed lags a,b from the selected list, with
\(j=|a|,\ l=|b|\). Equality \(T^a(t+w)=T^b(t+w')\) on the quotient
by \(T^k-I\), where \(t=\iota(X)\), requires the two offsets to
agree modulo \(T^d-I\), \(d=\gcd(k,|a-b|)\le k/2\).
For fixed offsets the number of solutions is at most
\(|G_d|\le\lambda^d\), by the kernel on \(G_k\).
Choose first the shorter strip and then only compatible lifts of the
other strip. The number of duplicate assignments between these lags
is at most
\[
 C\lambda^{\min(j,l)}(1+\lambda^{\max(j,l)-d})\lambda^d
              \le C(\lambda^{\gamma k+k/2}+\lambda^{2\gamma k}).     \tag{R7}
\]
Different offsets at a single lag cannot collide. For either shore
imprimitive, each offset is a bijection of \(G_k\), giving at most
\(C k\lambda^{k/2+\gamma k}\) bad assignments per lag.
After dropping \(w=0\), coincidence with any same-orbit lag is
impossible for the identical lag, and for each different lag the
same kernel bound gives at most \(C\lambda^{k/2+\gamma k}\)
assignments. Polynomial factors for the date lists are harmless.

For clarity the very small stated gap \(1/2-\gamma\) uses the actual
amplitude bound. By [the physical modulus comparison, (4)](physical_primitive_diagonal_phase_modulus_joint_20261208.md)
and [the cone argument, (L9)](physical_native_raw_quantum_local_difference.md),
\[
 |\beta_{k,X}|\le C(\lambda-10^{-68})^{-k/2},\qquad
 |\alpha_X|\le C N(\lambda-10^{-68})^{-k/2}.                         \tag{R8}
\]
Indeed in the fixed eigenbasis of L every entry of the derivative
differs from the diagonal bare one by at most \(3\cdot10^{-70}\),
using [TRACE-113 §4](fixed_kick_uniform_trace_bound.md) and the basis
condition number. The cone \(|v_2|\le .1|v_1|\) expands its first
coordinate by at least \(\lambda-10^{-68}\) on each step. The
periodic product preserves this cone and has a fixed slope in it,
so the expanding multiplier obeys the corresponding power bound.
The displaced ratios are uniformly bounded in modulus by (O2)–(O3)
of the macroscopic chord proof, and \(\|a\|_1\le N\).
Thus the absolute cost of all duplicate and bad assignments just
counted is \(O(e^{-c' k})\) for the stated fixed gap, since
\((1/2-\gamma)\log\lambda>2\cdot10^{-68}\).
This is an asymptotic estimate, not an effective forecast of the
onset dimension.

Finally the omitted zero offsets over all the selected lags and
their transposes cost \(O(1)\) by (D1) on the full group.
The absolute duplicate bound controls the difference between
multiplicity and one, since a pair with multiplicity q at least
two has \(q-1\le q(q-1)/2\). This proves (R1), then (R2).
The result holds for the fixed whole strips specified above; the
signed sum in (R6) is not asserted for arbitrary masks within a
strip or for choosing an offset separately at each root.
