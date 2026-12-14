# Joint exact-support law on a growing grid of physical dates

**BGS-TRACE-707.**
This is a statement about *actual* positive-order supports of the
unchanged two-shore expansion, not a random ensemble of dynamical maps.
The signed coordinate of an activation pattern sums over every
unprescribed degree at the other dates. Intermediate maps with missing
kicks are used only for the finite inclusion-exclusion proof.

## Y1. Statement

Use the literal data, band, translated strips and normalization of
R1/X3 and H1. Take a fixed \(\gamma\) in R1,
\(H=\lfloor\gamma k\rfloor\), and a fixed \(\eta>0\) with
\(2(\gamma+\eta)<1\). Choose any nonempty set B of physical dates
in the central interval
\[
  H+\eta k \le b\le k-H-\eta k,\qquad
  |b-b'|\ge 8\lceil\log N\rceil\quad (b\ne b').
\]
Here and below logarithms without subscript are natural. Write
\(h=|B|,\ d=\max B-\min B\). Take a lower lag cutoff
\(J\le H\) with
\[
                J\ge 2d+\lceil(\log N)^2\rceil .                   \tag{Y1}
\]
Let \(\mathcal R[J,H]\) be the actual once-counted primitive
distinct-orbit translated set for these lags and their transposes,
excluding zero offset as usual. The construction permits
\(h\asymp N/\log N\) with J a fixed fraction of k, or
\(h\asymp N/\log^2 N\) with \(J=O(N/\log N)\). For the latter one
keeps all but a vanishing fraction of the original lag range.

Let \(\kappa_0\) be the zero **integer** coefficient of
\(K=e^{iN\tau\,{\rm Op}(g)}\) and put \(p=|\kappa_0|^2\).
Use \(E_D^{\mathcal R[J,H]}\) of X3 with **all** subsets D of
the k dates, including those growing with k. For \(T\subset B\)
define the signed marginal
\[
  S(T)=\sum_{D:\ D\cap B=T} E_D^{\mathcal R[J,H]}(m),
  \qquad
  \pi(T)=(1-p)^{|T|}p^{h-|T|}.
\]
Thus T requires a positive combined degree on those dates and
zero on all of \(B\setminus T\); every date outside B is unrestricted.
Uniformly in all the above choices,
\[
 \boxed{
 \sum_{T\subset B}
 \left|N^2 S(T)
        -2(H-J+1)(1-|z_1|^2)\pi(T)\right|
                    \le C N^{-9},\qquad 0\le p\le C/N .}           \tag{Y2}
\]
These are signed marginals, not assumed positive; the comparison in
the sum of absolute errors is with a genuine product distribution.
For general traceless insertions the stronger operator version holds:
use their unnormalized pair operators as in G1, replace
\(2(H-J+1)(1-|z_1|^2)\) by
\(\sum_{J\le|j|\le H} V_f^j\), and take the operator norm of each
difference before summing over T.

In particular requiring **every** one of the prescribed
\(\asymp N/\log N\) dates to be active retains the full leading
ramp of the chosen bulk range, with a relative error \(O(1/\log N)\)
when \(H-J\asymp N\). For grids of size \(\asymp N/\log^2 N\)
and \(J=O(N/\log N)\) the actual sum for \(T=B\), integrated with
the canonical weight, tends to \(8\gamma\). This last assertion
uses only the specified bulk set; it does not estimate the activation
patterns of the omitted low lags or the unselected distinct pairs.

## Y2. Uniformity over all missing-kick subsets

For \(C\subset B\), let \(\mathcal F_C\) be the unnormalized pair
operator on \(\mathcal R[J,H]\) with every physical date present
except those in C. List \(s_1<\cdots<s_h\) with \(b_i=k-s_i\)
running over B. At these ordered forward dates a missing kick places
a left factor \(K^{-1}\) after the physical flight, converting it
to the bare step. At all compatible characters this statement is
on the fixed plane, with no change in the insertion lift or the
bare winding label. Put
\[
   P={\bf1}_{r\le100N},\quad
   \mathcal L_i(C)=
   \begin{cases}
    P\mathscr R_{K}P,& b_i\in C,\\
    P,& b_i\notin C,
   \end{cases}
   \qquad G_i=P\mathcal V^{s_{i+1}-s_i}P ,
\]
where \(\mathscr R_K\) is right multiplication on the integer cover.
On the range of P all these operators have norm at most one.
Write
\[
 Z_C=\langle e_0,\mathcal L_h(C)G_{h-1}
       \mathcal L_{h-1}(C)\cdots G_1\mathcal L_1(C)e_0\rangle .
\]
For \(h=1\) only the one site occurs. We claim, with constants
independent of B,C,J,m,N, that
\[
   \left\|\mathcal F_C-|Z_C|^2\sum_{J\le|j|\le H} V_f^j\right\|
             \le C_1 N^{C_1} e^{-c_1 R},\qquad
       R=\min(\eta k,J-d).                                          \tag{Y3}
\]
The following estimates justify that the error is uniform even among
exponentially many choices of C.

**Root bound.** For one centered insertion the pointwise analogue of
H3 for this word is
\[
         |\beta_X^{n,C}|\le
           C_2 e^{C_2 h}(\lambda-10^{-68})^{-k/2}.                 \tag{Y4}
\]
To see this directly, work with the same generating functions as in
O2–O3 and H2, but use the **bare** quadratic generating function and
the bare centered kernel at the changed dates. The linear part L and
the deck/winding rules are identical at all dates. In O5's nonlinear
correction equation only the corresponding periodic perturbations
\(f_i\) are changed from f to zero. The contraction in the unweighted
local-frame norm is unchanged. For the difference from the original
undisplaced orbit use \(2^{\operatorname{dist}(i,E)}\), where E is
the insertion date and the switched edge dates in cyclic time
(the input and output dates of each changed edge may both be included).
The weight ratio at separation t is at most \(2^{|t|}\). Hence the
same inverse bounds of O2 hold and the new inhomogeneous differences
are bounded uniformly in this weighted norm: the omitted f terms
occur only at the indicated edges, and the one real translation has
the same exponentially decaying response as before. Thus the sum
of the pointwise base changes is \(O(1+h)\), since the sum of the
inverse weights is at most \(3|E|\).
The bounded two-sided inverse argument gives the same one-to-one
winding coding. The edge Hessian and contour inequalities of O3
hold for each bare edge with zero perturbation; the pulse changes
only a real shift and a linear term. In particular every transverse
kernel is in the same graph contraction ball as in H2. On unchanged
edges the norm of the change in the centered transverse kernel is
bounded by a constant times the base changes, by the strip derivative
bound. On changed edges both kernels are bounded by a fixed constant
and there are at most h of them. Summing the contracting graph
difference inequality gives \(O(1+h)\) for the sum of differences
of the logarithmic scalars. Each transverse trace divided by its own
product has relative correction \(1+O(.22^k)\). The shifted critical
action and the common metaplectic scalars have unit modulus. Comparing
with the original R8 estimate proves Y4. This uses the exact bare
specialization of the physical edge, not a separate quantization or
a signed period-repetition assertion for a nonautonomous word.

Since \(h=O(k/\log N)=o(k)\), Y4 permits the R5 absolute collision
and primitive/distinct-orbit corrections with an exponential bound:
the fixed gap \(1/2-\gamma\) dominates \(O(h/k)\) eventually and
the cone loss is as in R8. All centered label counts are polynomial.
The conclusion applies to the actual once-counted mask, not just
a multiplicity-weighted family.

**Truncation and common caps.** At the crossed lag j, the folded
long word of H4 now has right multiplications by K at \(s_i\) when
\(b_i\in C\), then left multiplications by \(K^{-1}\) at \(s_i+j\)
for the same indices. All unaltered positions can be treated as
identity multiplications. Indeed the outer j flights are physical,
the cyclic B4 transport is unchanged, and the first block precedes
the second since \(j>d\). Truncate each physical adjoint kick and
each extra multiplication at degree \(D_0=\lceil k/100\rceil\).
There are at most \(3k\) factors of these types. The H3 Taylor
error \(2\cdot10^{-75(D_0+1)}\) applies also to one-sided
multiplications by the smaller generator bound; all partial norms
are at most two. At degree \(D'\ge D_0\) the ordinary forcing per
step has radius at most \(18D'\), as at most one extra multiplication
occurs at a date. Thus the endpoint recurrence is
\(r(a-b_w)\le22D'+4N\) eventually, including the two centered
insertions. H3's near/far proof with \(200k\) and
\(\lfloor r(a-b_w)/50\rfloor\) still applies: \(22/50<1\).
Consequently the total diagonal truncation error remains exponential,
even summed over all tested offsets and polynomial indices.
For \(j\le i\le k\) the homogeneous shift is at most \(5N\)
in both coordinates as in H3. The same recurrence therefore permits
the single projection P on both sides of each scheduled date, even
when that multiplication is an identity. A single intermediate
extra jump of radius \(9D_0\) does not affect the \(100N\) bound.

**Three long gaps.** Their lengths are \(s_1-j,\ j-d,\ k-s_h-j\).
All are at least R, which exceeds a constant times \((\log N)^2\)
eventually. In each gap the compressed exact transfer is
\(P_{\rm int,0}+O(e^{-cR})\), uniformly by the H5 proof with relative
truncation parameter \(\lceil R/100\rceil\): the bounded-radius
cap depth is \(O(\log N)\), and \(k e^{-18\lceil R/100\rceil}\)
is exponentially small in R. The intervening compressed factors
are contractions after restoring all long-word kick truncations
in operator norm. Thus these three gaps reduce the two blocks to
scalar factors on the single integer zero. The first is \(Z_C\);
the second is \(\overline{Z_C}\) since the star involution on
integer coefficients is antiunitary, commutes with \(\mathcal V\)
and P, and conjugates \(\mathscr R_K\) to \(\mathscr L_{K^{-1}}\)
without changing the order of composition. The norm error is
\(O(e^{-cR})\).
The shifted short row is **exactly** the same as in H7. Its
polynomial bound after summing all offsets follows there by
real-frequency modulation through the truncated inverse kicks.
Thus the long-word norm error costs only a polynomial factor,
not the number of offsets. The remaining zero-to-zero calculation
is H4's full finite overlap and the zero-offset integer overlap.
The latter is exponentially small in R by the same gap proof
because n,n' are nonzero and \(j\ge R\).
Restoring the transpose and the corrections already proved with
Y4 gives Y3.

## Y3. Sum the exact mixed differences before using short-gap errors

Let \(P_0=P_{\rm int,0}\) on the range of P. By the B8 calculation
with radius \(100N\) in the endpoint envelope,
\[
          G_i=P_0+O_{\rm op}(N^{-12})
\]
uniformly for the stated gaps: the cap depth is at most
\(2\lceil\log N\rceil\) eventually and each gap is at least
\(8\lceil\log N\rceil\). For the scalar moment \(|Z_C|^2\) take the
tensor product of the chain with its entrywise conjugate. On this
doubled space put \(e=e_0\otimes\overline{e_0}\),
\(\Pi=|e\rangle\langle e|\),
\(R_K=P\mathscr R_KP,\ D=R_K\otimes\overline{R_K}\). The gap factors
are \(\Pi+\Delta_i=G_i\otimes\overline{G_i}\), with
\(\|\Delta_i\|\le C N^{-12}\).

The exact linear identity for the operator of a pattern T is
\[
  \sum_{B\setminus T\subset C\subset B}
                  (-1)^{|C|-|B\setminus T|}\mathcal F_C,             \tag{Y5}
\]
where both containments allow equality. This follows by requiring
zero on the inactive dates and subtracting the zero orders at each
active date; all outside dates stay completely physical.
The Y3 errors, summed in norm over all T, are at most
\(3^h C_1 N^{C_1}e^{-c_1R}=O(N^{-A})\) for every fixed A:
\(h=O(k/\log N)\) and \(J-d\ge d+\lceil(\log N)^2\rceil\), while
\(d\ge8(h-1)\lceil\log N\rceil\). Thus \(h+\log N=o(R)\).

For the remaining scalar differences in Y5, the doubled chain
now has local factor D on each \(b_i\notin T\) and \(I-D\)
on each \(b_i\in T\). Do **not** multiply a short-gap error by
\(3^h\). Expand only the gaps as \(\Pi+\Delta_i\).
The all-\(\Pi\) term is exactly \(\pi(T)\), since
\(\langle e,D e\rangle=|\kappa_0|^2=p\). At a fixed selection of
r error gaps at most \(2r\) sites are incident to these gaps.
Every other site lies between scalar projections or the fixed
endpoint e, giving one of the nonnegative factors p and \(1-p\)
whose sum is one. On an incident site the sum of the two norm
bounds is at most three. Hence the sum over T of the absolute
scalar errors is at most
\[
     \sum_{r=1}^{h-1}\binom{h-1}{r}3^{2r}(C N^{-12})^r
               \le C' h N^{-12}.
\]
Multiplying by the Dirichlet operator of norm at most \(2H\)
proves Y2's error term, also in operator norm. On the physical
A its evaluation is \(2(H-J+1)(1-|z_1|^2)\) by invariance.

## Y4. Literal scalar bound and the all-active event

For completeness the exact zero integer coefficient obeys
\(|\kappa_0|\lesssim N^{-1/2}\) with a constant allowed to depend
on the literal coupling. Use the symbol \(e^{iN\Phi}a_N\) of
(L2)–(L3), so \(\kappa_0\) is its torus integral. Write
\(\theta=2\pi q_{\rm pos}\) for the position angle. The perturbing
parts of g beyond \(\cos7\theta\) and the constant have Fourier
absolute sums at most \(.4,.04,.04\) and horizontal frequencies at
most \(8,9,8\), respectively, directly from TRACE-106 (5).
Their first two \(\theta\)-derivative sup norms combined are at
most \(3.88\) and \(31.4\), respectively for the two orders.
Thus when \(|\sin7\theta|\ge.6\), the absolute first derivative
of g is at least \(4.2-3.88\); otherwise the absolute second
derivative is at least \(39.2-31.4\). The same alternatives with
a loss less than .1 hold for \(\Phi/\tau\) at \(\tau=10^{-80}\)
by the strip Taylor bound and spatial Cauchy of P7, here for the
single kick. On the finitely many first-derivative intervals use
integration by parts, with uniformly bounded second derivative;
on the others use the order-two van der Corput estimate. Uniform
amplitude derivatives and integration in the other variable give
the assertion. The same estimate holds, with the .03N tail of I2,
for the normalized finite trace. Finally
\(1-(1-p)^h\le hp=O(h/N)\), proving the all-active consequences
of Y2. These concern the translated family and do not determine the
full physically kicked form factor.
