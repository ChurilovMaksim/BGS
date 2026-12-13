# The sharp cyclic insertion frame of the physical map

**BGS-TRACE-690.**
All sector coefficients and Weyl generators below are for the unaltered
literal kick, zero boundary character at the final readout. Use the
clock-consistency note C1–C11, in particular its conventions
\(N\) odd, \(I_N=[5N/4,7N/4]\cap\mathbb Z\), \(M=|I_N|\asymp N\),
\(L=S^{-1}\), \(T=S^t\), \(G_m=\operatorname{Fix}(L^m)\).
Use centered labels
\(\mathcal D_N=\{-(N-1)/2,\ldots,(N-1)/2\}^2\setminus\{0\}\).
The omission of the identity is essential.

## B1. Statement

Let \(\beta_X^n\) be the actual sector of
\(\operatorname{Tr}(U^m W_n)\), as in
[the macroscopic chord formula, (O1)–(O2)](physical_native_raw_macroscopic_chord.md).
For \(n\in\mathcal D_N\) set
\[
  \Gamma_{n,X}=m^{-1}\sum_{j=0}^{m-1}\beta^n_{L^j X}.
\]
This is the actual inserted vector projected onto cyclic functions of
the **bare** periodic label, without assuming the inserted coefficient
itself to be cyclic. Use unnormalized Euclidean norms on both label sets.

On the integer Weyl cover let \(\mathcal V\) be the exact unitary
of [TRACE-500, (2)](physical_native_weyl_small_deck_classes.md).
Write \(P_0=|e_0\rangle\langle e_0|\) for the single zero integer
label, \(Q=\mathcal V|_{e_0^\perp}\), and \(P_N\) for projection on
\(\mathcal D_N\). Here Q is unitary on the complement of the **one**
zero mode; we keep nonzero integer multiples of N. When extending
\(Q^j\) to the full space use zero on \(e_0\), even at \(j=0\).
The result is
\[
 \left\|(\Gamma\Gamma^*)^{t}-
     \frac1m P_N\left(\sum_{|k|<m} Q^k\right)P_N
                         \right\|_{\rm op}\le C e^{-9m},             \tag{B1}
\]
with compressed operators regarded as matrices on \(\mathcal D_N\).
In particular, uniformly for \(m\in I_N\),
\[
                \boxed{\quad \|\Gamma\|_{\rm op}^2
                           \asymp \frac{\log N}{m}.\quad}             \tag{B2}
\]
The lower bound concerns the unrestricted complex linear norm on
cyclic inputs. No claim of optimality is made for sequences required
to come from powers of one matrix.

Suppose (C7) holds for a single unitary V with
\(g_m(LX)=g_m(X)\), namely
\[
 \operatorname{Tr}((V^m-U^m)W_n)
          =\sum_{X\in G_m}\beta_X^n g_m(X)+r_{m,n}
               \qquad(m\in I_N,\ n\in\mathcal D_N).
\]
Use the cost and residual
\(\mathcal E^2=M^{-1}\sum_m\sum_X|g_m(X)|^2\),
\(\mathcal R^2=N^{-2}\sum_m\sum_{n\in\mathcal D_N}|r_{m,n}|^2\).
Then
\[
 \boxed{\quad
   \mathcal E^2=o(N^2),\quad\mathcal R^2=o(\log N)
      \ \Longrightarrow\
   \sum_{m\in I_N}|\tau_N(V^m-U^m)|^2=o(1).\quad}                    \tag{B3}
\]
In particular a fixed positive change of the square root of the
weighted plateau requires \(\mathcal E^2\gtrsim N^2\) if the residual
is as above. The scalar mode itself is not part of this test.
For the natural cost \(\mathcal E^2=O(N)\) and zero residual, the
squared sum in (B3) is \(O(1/N)\). These statements neither compute
the physical plateau nor claim every new dynamics has the same
multiplicative marks for all inserted labels.

## B2. Transporting the rotated insertion through the return fibre

Here the global metaplectic convention must be fixed on the **plane**,
not chosen independently at different return characters. Use the plane
unitary step \(\mathcal U\) with the fixed scalar chosen to induce U
on the zero fibre. On the comb of character
\(\theta=(\alpha,\delta_0)\), write
\(\theta_j=L^{-tj}\theta\) (that is, \((L^{-t})^j\theta\))
and \(A_{j,\theta}\) for the j-step map from the \(\theta\)-fibre
to the \(\theta_j\)-fibre. Take \(\theta_m=\theta\);
\(R_\theta=A_{m,\theta}\) is the compatible return.
These are honest maps induced by the same plane step.
Put \(C_{j,\theta}=A_{m-j,\theta_j}\), so
\(R_\theta=C_{j,\theta} A_{j,\theta}\) and
\(R_{\theta_j}=A_{j,\theta} C_{j,\theta}\).

For \(\chi_\theta(X)=e(\theta\cdot(L^m-I)X)\) the inserted plane
identity is
\[
  \sum_X\chi_\theta(X)\beta_X^n
             =\operatorname{Tr}(R_\theta W_n^\theta).              \tag{B4}
\]
The same proof works with all characters conjugated if one uses
the opposite Fourier convention. To specify the scalar in (B4),
the [comb formula, §R2 (R6)](physical_native_raw_synchronized_analytic.md)
is the coherent unfolding of a fixed plane operator, here
\(\mathcal U^m W_n\). The comb periodization puts
\(e(\theta\cdot w)\) on winding w; there is no further phase depending
on \(\theta\). Indeed in the periodization the two position copies
supply the relative integer translation character, and the shifted
sample lattice supplies the momentum character by Poisson summation;
see also [the plane replication, §1](physical_primitive_diagonal_phase_modulus_joint_20261208.md).
The common scalar from identifying the plane with the prescribed
zero-fibre matrix is the same at every fibre, included in the choice
of \(\mathcal U\). Any common scalar left on both sides of the later
Gram calculation cancels. In a periodic gauge the inserted Weyl
itself is \(W_n^\theta=e(\vartheta\cdot n/N)W_n\) with
\(\vartheta=(\delta_0,-\alpha)\), as in (C6). It cannot be replaced
by the untwisted matrix inside this average.

As \(L^m-I\) commutes with L,
\(\chi_\theta(L^{-j} Y)=\chi_{\theta_j}(Y)\).
Changing variables in (B4) and using cyclicity for maps between the
two finite-dimensional spaces gives
\[
 \sum_X\chi_\theta(X)\beta^n_{L^j X}
   =\operatorname{Tr}(R_{\theta_j}W_n^{\theta_j})
   =\operatorname{Tr}(C_{j,\theta}W_n^{\theta_j} A_{j,\theta}).
\]
Thus
\[
 K_j(n,n')=\sum_X\beta^n_{L^j X}\overline{\beta_X^{n'}}
\]
is the uniform average over return characters of the ordinary
supertrace of
\[
   B\longmapsto C_{j,\theta} W_n^{\theta_j}
             A_{j,\theta} B A_{j,\theta}^* C_{j,\theta}^*
                                     (W_{n'}^\theta)^*.             \tag{B5}
\]
The second trace was cyclically written as
\(\operatorname{Tr}(W_{n'}^\theta R_\theta)\) before taking its
conjugate. The left insertion therefore occurs **after j flights**
and the right insertion at the end, not at the same date.
Finally \(\Gamma\Gamma^*=m^{-1}\sum_{0\le j<m} K_j\), since a rotation
permutes all of \(G_m\), including shorter orbits.

## B3. Exact rebasing and the two identity segments

Use the integer product
\(E_a E_b=e^{-\pi i\sigma(a,b)/N} E_{a+b}\)
and write \(\mathscr L_n,\mathscr R_n\) for left and right
multiplication by \(E_n\) on this basis. The one-step transfer
intertwines the evolving central characters by plane covariance:
on the output fibre, the image of \(E_v\) is the exact kicked
series at \(E_{Tv}\). Indeed
\(\vartheta_j=(\theta_{j,2},-\theta_{j,1})=L^j\vartheta\);
hence \(T^t\vartheta_{j+1}=\vartheta_j\), as required on the center.
Use [TRACE-502's fibre identity](physical_native_bloch_near_grid_energy.md)
and [TRACE-496's product and lift rule](physical_native_weyl_null_deck_class.md).

Starting on a centered residue v, follow j integer flights, add
n on the left, follow \(m-j\) more flights, then subtract \(n'\)
on the right. A diagonal term ends at \(v+Nw\); after averaging
the only survivors have \(w=(T^m-I)l\) with integral l. Rebase by
starting at \(v-Nl\). The label before and after each exterior
multiplication at time i shifts by the **same** \(-NT^i l\), since
the insertion label is fixed; the new final label equals the new
initial one. This bijects surviving histories with closed integer
histories. To see the complex coefficients, not only their moduli,
each representative change in the actual fibre replaces its basis
vector by the corresponding unit scalar times that same vector.
At a flight this scalar ratio is the change between input and output
alias factors, with the same central character transport; at an
insertion it is the ratio of the two alias factors in one fibre.
This holds termwise by the integer Weyl product, including each
individual ordered commutator. The ratios telescope around the cycle
against the original final diagonal alias. Equivalently, if the
successive integer generators reduce to \(b_i\) times the chosen
finite basis vectors and a step has lifted coefficient \(c_i\),
its finite coefficient is \(c_i b_{i+1}/b_i\).
Changing the lifts with the same insertion and frequency word does
not change that finite coefficient, and a closed lift has equal
first and last \(b_i\). Thus the averaged supertrace is precisely
the sum of the diagonal entries, in the integer basis, of
\[
           \mathscr R_{-n'}\,\mathcal V^{m-j}
                     \mathscr L_n\,\mathcal V^{j}.                  \tag{B6}
\]
This is a diagonal sum, not a claim that the full operator on the
integer cover is trace class. Fixed-time expansions in each finite
fibre are absolutely summable by the ordered exponential bound;
the closed-lift estimates below also give absolute convergence.

Split \(\mathcal V^k=P_0+Q^k\) for \(k\ge0\), including \(k=0\)
in the stated convention. The two-\(P_0\) term vanishes since both
insertion labels are nonzero. The term with \(P_0\) at the rightmost
position in (B6) starts at 0, moves to n, then must reach \(n'\)
to close. The product scalars at those insertions are one
(\(E_n E_0=E_n,\ E_{n'} E_{-n'}=I\)). The term with \(P_0\) in
the middle starts at \(-n'\), must reach \(-n\) after j flights,
and returns via 0. Here too \(E_n E_{-n}=I,\ E_0 E_{-n'}=E_{-n'}\).
Thus the two terms are exactly
\[
                    (Q^{m-j})_{n',n},\qquad (Q^j)_{-n,-n'} .
\]
The integer adjoint preserves the involution \(E_v^*=E_{-v}\),
so \((Q^j)_{-n,-n'}=\overline{(Q^j)_{n,n'}}
=(Q^{-j})_{n',n}\).

For the two-Q term use the absolute weighted column of
[TRACE-501, (2)](physical_native_weyl_deck_eighty_percent.md).
It extends to all nonzero inputs, including \(v\in N\mathbb Z^2\),
\(v\ne0\): those columns are the single bare flight, the same
arithmetic weight drop applies, and the perturbative factor is absent.
No nonzero input reaches integer zero during an uninterrupted
flight segment. In the two-Q term both segments stay at nonzero
integer labels, including the first input if \(j=0\).
The exponential weight is \(h(v)=e^{8(|s(v)|-|u(v)|)}\),
\(u(v)=v_1+v_2/\sqrt2,\ s(v)=v_1-v_2/\sqrt2\).
Undoing the weights on the two insertions costs at most
\[
 e^{16\max(|n_1|,|n_2|/\sqrt2)+16\max(|n'_1|,|n'_2|/\sqrt2)}
            \le e^{16(N-1)} .
\]
Summing the first flight input with the extra factor
\(e^{-\|v\|_\infty/10}\) gives a finite constant even at \(j=0\),
where the first input is translated by n.
The remaining estimate is \(C e^{-22m+16(N-1)}\le C e^{-9.2m}\).
Consequently uniformly in j,
\[
   K_j(n,n')=(Q^{m-j})_{n',n}+(Q^{-j})_{n',n}
                                  +O(e^{-9.2m}).                    \tag{B7}
\]
The positive k=m term at \(j=0\) is itself
\(O(e^{-22m+16(N-1)})\) by the same endpoint weight bound.
Averaging, dropping just this term, and absorbing \(N^2\) in the
exponential error proves (B1).

## B4. Escape from the full integer-frequency square

Write \(r(v)=\max(|u(v)|,|s(v)|)\).
We prove
\[
              \|P_N Q^kP_N\|_{\rm op}\le C N^{-12}
       \quad(6J\le k\le2N),\qquad J=\lceil\log N\rceil.             \tag{B8}
\]
Here and below the asymptotic threshold may be enlarged.

**A single truncation on the whole cover.** At input v truncate
the ordered kick following the bare flight at degree
\[
             D(v)=\lfloor(.1r(v)+J)/9\rfloor.
\]
This defines an operator \(\Psi\) on the nonzero integer labels, not
a separate truncation for each path or endpoint.
At order a the total magnitude of all words at this input is at most
\[
        \frac{(9W|\tau|)^a(r(v)+a)^a}{a!},
      \qquad W=2\pi\sum_n|\widehat g_n|(|n_1|+|n_2|)<50.
\]
Indeed \(\|Tv\|_\infty\le\sqrt2\lambda r(v)<9r(v)\),
each generator shift has sup norm at most 9, and the sine bound
in [TRACE-496, (3)](physical_native_weyl_null_deck_class.md)
bounds the summed outgoing coefficient by W times the current
sup norm. If \(a>D(v)\), then \(r(v)/a<90\); by the factorial bound
the displayed expression is at most
\((9 e W|\tau|(1+90))^a\le10^{-74a}\).
The omitted column therefore has \(\ell^1\) norm at most
\(2 e^{-18(.1r(v)+J)}\), since \(74\log(10)/9>18\).
The square sum over **all** integer inputs gives
\[
        \|\Psi-Q\|_{\rm HS}\le C e^{-18J},
        \qquad\|\Psi\|_{\rm op}\le1+C e^{-18J}.                    \tag{B9}
\]
Thus for \(k\le2N\) the power replacement error is \(O(N^{-17})\)
in operator norm. The retained column still satisfies (501.2),
since we have only dropped complete words of a positive majorant.

**Two-endpoint geometry.** Every retained path obeys
\(v_{j+1}=Tv_j+f_j\) with \(r(f_j)\le.1r(v_j)+J\), because the
actual generator has \(r(n)\le9\), as verified in TRACE-501.
For endpoints in \(\mathcal D_N\) write \(r_j=r(v_j)\). If at time
j the larger component is stable, then
\(r_j\le(\lambda^{-1}+.1)r_{j-1}+J\). Otherwise
\((\lambda-.1)r_j\le r_{j+1}+J\).
In either case at all interior times
\[
        r_j\le .3\max(r_{j-1},r_{j+1})+J,\qquad
        r_j\le 2J+N2^{-\min(j,k-j)} .                              \tag{B10}
\]
For the second inequality the right member dominates the endpoints
and is a supersolution of the first; a positive maximal excess would
be at most .3 times itself. This argument uses the unwrapped lattice,
not a bound on a chosen modular path.

Take \(l=\lceil\log_2(1+N)\rceil\le2J\) for N large. Put
\(P\) for projection on nonzero integer labels with \(r\le2J+1\).
Every relevant path visits P at l and \(k-l\). Hence exactly
\[
    P_N\Psi^kP_N=P_N\Psi^l P\Psi^{k-2l}P\Psi^l P_N .
\]
By the weighted column and endpoint weights the operator norm of the
middle compressed factor is at most
\(C e^{-22(k-2l)+16(2J+1)}\le C e^{-12J}\);
one may sum all absolute entries using the first input decay.
Both caps have bounded norm by (B9). This proves (B8).
The unitary norm for \(0\le k<6J\), the adjoint estimate for negative
k and (B1) give the upper bound in (B2).

## B5. Matching lower bound and the clock consequence

Let \(a=e_{(1,0)}\) on the integer cover and
\(D=\lfloor\log N/(3\log6)\rfloor\). For N large put
\(v=\sum_{j=0}^{D-1}Q^j a\). The weighted diagonal column yields
\[
        |\langle a,Q^k a\rangle|\le e^{-22|k|}\quad(k\ne0)
\]
by equal endpoints, and hence \(\|v\|^2\asymp D\).
Moreover \(\|(I-P_N)v\|\le C D^2 e^{-18J}\):
in a retained flight \(r_{j+1}\le(\lambda+.1)r_j+J\le6r_j+J\),
so each of the first D retained vectors is supported on
\(r\le6^D(1+J)=o(N)\); use (B9) for the rest.
For \(A_m=\sum_{|k|<m}Q^k\) one has
\[
        \langle v,A_m v\rangle\ge
             D^2\left(1-2\sum_{l\ge1}e^{-22l}\right).
\]
Indeed for each pair of dates \(i,j<D\) exactly one k gives
\(k+j-i=0\), and the real parts of all the other terms are bounded
in total magnitude by the displayed geometric tail.
Replacing v by \(P_Nv\) costs \(o(1)\) since \(\|A_m\|\le2m\).
The Rayleigh quotient on the compressed space is therefore at
least \(c D\), proving (B2) by (B1).

Finally for a cyclic \(g_m\) one has
\(\sum_X\beta_X^n g_m(X)=\sum_X\Gamma_{n,X}g_m(X)\) exactly.
Weyl Parseval and (B2) now replace (C8) by
\[
       (M b)^{1/2}\le C\frac{\sqrt{\log N}}{N}\mathcal E
                            +\mathcal R .
\]
Here \(b=M^{-1}\sum_m\|\Pi(V^m-U^m)\|_\tau^2\), and \(M/m=O(1)\)
uniformly over the band. Formula (C1) gives (B3) and its stated
quantitative version. In particular this improvement depends on
using the entire centered Weyl matrix and the same cyclic mark at all
insertions, not only on individual trace or packet values.

## B6. Actual signed plateau on distinct primitive bare orbits

Here there is **no** comparator, retuning or assumption on the size
of the physical band energy. Keep the notation of B1–B5, put
\(\ell=m+1\) for \(m\in I_N\) and use the sectors of length \(\ell\).
Estimates (B7)–(B8) apply unchanged: their only length bounds here
are \(5N/4\le\ell\le2N\). Set \(z_j=\tau_N(U^j)\), and let
\(G=(\mathbb Z/N)^2\) with centered representatives. With
\(u_v=\tau_N(W_v^*U)\) put
\[
 c_v=\overline{u_v}\quad(v\ne0),\qquad
 A=U^*-\overline{z_1}I=\sum_{v\ne0}c_v W_{-v},\qquad
 D_{v,X}=c_v\beta^{-v}_{\ell,X}\quad(X\in G_\ell).
\]
Use \(c_0=D_{0,X}=0\). The exact adjacent readout is
\[
 d_{m,v}=\frac1N\sum_{X\in G_\ell}D_{v,X}
        =\overline{u_v}\tau_N\!\left(W_v^*(U^\ell-z_\ell I)\right),
 \qquad
 \sum_v d_{m,v}=\tau_N(U^\ell A)=z_m-\overline{z_1}z_{m+1}.          \tag{B11}
\]
The two appearances of \(1/N\) in the squared readout are essential.
We use the **displaced** sectors (O2), not the approximation
\(\beta_X e(-v\cdot H_{\rm conj}X)\). An orbit below refers to the
common bare label X before the displacement, not to an asserted
geometric meeting of two differently displaced closed trajectories.

Allow \(M_{uv}=1\), or the masks
\[
 M_{uv}=1-\eta_{m,u}\Psi_N(v-\pi_m(u)),\qquad
                  |\eta_{m,u}|\le1,
\]
of [the adjacent tube theorem, (A1)](physical_native_adjacent_tube_removal.md):
\(\Psi_N(v)=\sum_{a\in\mathbb Z^2}\psi((v+Na)/\sqrt N)\), for a
fixed Schwartz function or the indicator of a fixed bounded planar
domain with boundary-layer area \(O(\epsilon)\), and arbitrary
adaptive maps \(\pi_m:G\to G\) of uniformly bounded fibre size D.
Allow also any family of ordered bare root pairs
\(\mathcal E_{\ell;u,v}\) with
\[
 \sum_{(X,Y)\in\mathcal E_{\ell;u,v}}
         |\beta_{\ell,X}\beta_{\ell,Y}|\le C e^{-c\ell}
                                                     \tag{B12}
\]
uniformly, as in the affine and grid exclusions of (W1). Here the
unmarked \(\beta_{\ell,X}\) denotes the zero-insertion sector over X.
Define
\[
 R^\circ_{m,M}=\frac1{N^2}\operatorname{Re}
       \sum_{u,v\ne0}M_{uv}
       \sum_{\substack{X,Y\in G_\ell\ {\rm of\ least\ period}\ \ell\\
                   Y\notin\{L^rX:0\le r<\ell\}\\
                   (X,Y)\notin\mathcal E_{\ell;u,v}}}
                         \overline{D_{u,X}}D_{v,Y}.
\]
Then for the literal fixed map at zero character, along odd N,
\[
           \boxed{\quad\sum_{m\in I_N}
                \big||z_m|^2-R^\circ_{m,M}\big|=o(1).\quad}          \tag{B13}
\]
In particular this is a simultaneous removal of the repeated roots,
the whole same-orbit family, the exponentially small affine families
and the indicated Weyl-pair tubes, at true signed band scale. It is
not an absolute estimate on all individual summands.

**Proof.** By (B11), \(|z_1|=O(1/N)\) and
\(\sum_{m\in I_N}(|z_m|^2+|z_{m+1}|^2)=O(N/\log N)\) by the
short-clock Fejér bound used in the adjacent readout. Hence
\(\sum_m\big||z_m|^2-|\sum_v d_{m,v}|^2\big|=O(1/\log N)\).
With a tube, (A1) also bounds the total absolute change on inserting
M into the full pair sum by \(o(1)\); the outer absolute row weights
there allow the factors \(\eta_{m,u}\). It remains to justify the
root exclusions **after** the Weyl mask.

For \(n\in\mathcal D_N\), the (O2) ratios
\(J_n=\beta_{\ell}^n/\beta_{\ell}\) have bounded modulus and
\(\|J_n\|_{\mathcal A(G_\ell)}\le C(1+N)^C\), as proved before (C10)
using a real truncated phase. The number of imprimitive roots is at
most \(C\ell\lambda^{\ell/2}\), since
\(|G_d|=|\det(L^d-I)|\le C\lambda^d\), where
\(\lambda=3+2\sqrt2\). The modulus comparison in that same proof
gives
\[
 \sum_{X\ {\rm imprimitive}}|\beta_{\ell,X}|^2
                  \le C\ell\lambda^{\ell/2}5^{-\ell}\le C e^{-c\ell}.
\]
In particular the primitive-only lag Gram
\(K_r^{\rm pr}(n,n')=\sum_{X\ {\rm primitive}}
        \beta^n_{\ell,L^r X}\overline{\beta^{n'}_{\ell,X}}\)
differs from \(K_r\) in (B7) by \(O(e^{-c'\ell})\) in operator
norm: use Cauchy, invariance of the imprimitive set, and absorb the
factor \(N^2\) from a row and column bound.

For mixed shores in the full pair sum this squared-mass statement
alone would not suffice. Instead, (W17) applied to \(J_n|_{G_d}\)
and divisor inversion yield
\[
   \sup_n\left|\sum_{X\ {\rm imprimitive}}
                          \beta^n_{\ell,X}\right|\le C e^{-c'\ell}.
\]
Restriction does not increase Wiener norm, every proper divisor
satisfies \(d\le\ell/2\), and (W17) uses only odd N and
\(\ell\asymp N\), not the split-line arithmetic. The full opposite
shore is bounded by N by the trace identity and unitarity, so the
primitive shore is bounded by \(N+O(e^{-c'\ell})\). Thus deleting
all pairs with either root imprimitive is exponentially cheap for
each pair of inserted labels **after summing on those shores**.
The bounded mask, \(\sum_v|c_v|^2=1-|z_1|^2\le1\) and
\(\sum_v|c_v|\le N\) preserve exponential smallness. For (B12)
use instead the absolute estimate and the uniform modulus bound on
\(J_n\), after the orbit deletion.

On the primitive set, \(Y=L^rX\), \(0\le r<\ell\), lists the
same-orbit pairs exactly once. Set
\(B_r(u,v)=K_r^{\rm pr}(-v,-u)\); this is just a transpose and
permutation of indices. By (B7)–(B8), with \(J=\lceil\log N\rceil\),
\[
 \|B_r\|_{\rm op}\le C,\qquad
 \|B_r\|_{\rm op}\le C N^{-12}\quad(6J\le r\le\ell-6J),\qquad
              \sum_{r<\ell}\|B_r\|_{\rm op}\le C\log N.              \tag{B14}
\]
Without any tube the total cost per clock is at most
\(N^{-2}\sum_{r<\ell}|c^* B_r c|\le C\log N/N^2\).
For \(P_{uv}=\eta_{m,u}\Psi_N(v-\pi_m(u))\), rowwise Cauchy yields
\[
 \|B_r\odot P\|_{\rm op}
 \le\|B_r\|_{\rm op}\left(\max_v\sum_u |P_{uv}|^2\right)^{1/2}
 \le C\sqrt{DN}\,\|B_r\|_{\rm op}.                                   \tag{B15}
\]
Indeed each squared row evaluation is at most the squared row norm
of \(B_r\) times \(\sum_v|P_{uv}x_v|^2\). For the second estimate,
use bounded fibres and \(\sum_{v\in G}|\Psi_N(v)|^2=O(N)\) by
Schwartz decay or bounded support. Consequently the entire masked
same-orbit deletion costs at most \(C(1+\sqrt{DN})\log N/N\)
summed in absolute value over the band, which tends to zero.
For Schwartz apertures the factor \(\sqrt{DN}\) in (B15) can even
be replaced by a constant: Poisson summation gives the finite
Fourier coefficients \(N^{-1}\sum_{a\in\mathbb Z^2}
\widehat\psi((k+Na)/\sqrt N)\) of bounded total absolute sum, and
each character of \(v-\pi_m(u)\) is a product of two diagonal
unitary factors. This proves (B13).

More generally the proof works for **any** \(M=1-P\) with bounded
entries whose full signed deletion costs \(o(1)\) over the band and
\(\max_{m,v}(\sum_u|P_{uv}|^2)^{1/2}=o(N/\log N)\). For arbitrary
bounded-entry P even the column condition is unnecessary on the
long lags in (B14), since the cost there is \(O(N^{-12})\) per
clock after allowing the factor N and summing \(O(N)\) lags.
These observations concern removal of the indicated orbit family,
not an assertion that all such P have small full signed deletion.

For the canonical \(w(t)=16(1-4|t-3/2|)_+^2\), (B13) gives
\(V_N=\sum_m w(m/N)R^\circ_{m,M}+o(1)\), so the remaining signed
target in this adjacent expansion is **\(8/3\)**. In particular on
\(N=7^n\), (W21)–(W23) with \(H\log N/N\to\infty\), \(H\le T\),
give
\[
 \min_{j<T}\sum_m w(m/N)\lambda^+_{m,H}(z_0+v_j)
                 =\sum_m w(m/N)R^\circ_{m,M}-2+o(1),
\]
where \(z_0\) denotes the initial packet center as in (W23).
The larger quadrature target is \(+2/3\). There is no contradiction
with the \(m/N^2\) ramp in the uninserted expansion: the identity
mode has been removed using (B11), and the underlying orbit labels
now have length \(m+1\). No asymptotic evaluation of the remaining
distinct-orbit sum is supplied by (B13).
