# Exact scalar calibration of the actual lossless synchronized root-pair lift and anchored affinity at unequal clocks

Use the original literal fixed $U_N$, explicit TRACE-765 simplified corrected rooted weights $\beta_{m,x}(N)$, and a fixed smooth Gevrey small-box **square partition of unity** $\sum_a\chi_a^2=1$ as in the actual measured-channel logarithmic depolarization theorem. Take supports sufficiently small for the moving-itinerary proofs, below the actual expansivity radius, and below the small geometric Bowen radius in the earlier actual adjacency survival theorem. Put
$$
           p(x,y)=\sum_a\chi_a(x)\chi_a(y).
$$
Then $0\le p\le1$ by nonnegativity and Cauchy--Schwarz, and $p(x,x)=1$ at every physical point, including overlap regions. The partition is lossless in this precise pair-affinity sense. This is not the previous positive-loss ordinary partition, nor an independent categorical match probability with probabilities $\chi_a^2$.

Let $p_j^{\rm q}=\operatorname{Tr}U_N^j$ for any integer $j$, with $p_0^{\rm q}=N$. For proportional integer clocks $5N/4\le m,n\le7N/4$ and $r<\min(m,n)$, set
$$
 \mathcal P_{N,m,n,r}=
   \sum_{\substack{F^m x=x\\F^n y=y}}
    \beta_{m,x}(N)\overline{\beta_{n,y}(N)}
           \prod_{j=0}^{r-1}p(F^j x,F^j y).
$$
**Theorem.** For a sufficiently large fixed $C>0$, uniformly on these clocks at $r=\lceil C\log N\rceil$,
$$
             \mathcal P_{N,m,n,r}
                =\frac{p_{m-n}^{\rm q}}N+O((\log N)/N).       \tag{1}
$$
At equal clocks the complete anchored signed mass is $1+O((\log N)/N)$. At those clocks the subtotal of pairs belonging to distinct geometric periodic orbits is $O((\log N)/N)$, after subtracting the identical rooted pairs and the different rooted points of the same geometric orbit. The arithmetic sum over all relative shifts of the equal-clock affine kernel therefore has canonical normalized limit
$$
               \int_{5/4}^{7/4} t w(t)\,dt=4,\qquad
                  w(t)=16(1-4|t-3/2|)_+^2 .                \tag{2}
$$
This is a linear sum over shifts, not a nonlinear union. It evaluates a full-alphabet lossless smooth signed selected pair polynomial and its same-geometry avoidance, not the unrestricted unmarked pair sum or its outstanding signed complement.

The new step is exact scalar calibration of the original synchronized lifted operator: it has one simple exterior eigenvalue $\lambda_N=1+O(e^{-cN})$, rather than merely the generic $O(N^{-1})$ perturbative distance from one. The calibration uses full-clock expansivity and the exact graded trace of the original simplified weights. The strengthened endpoint estimate comes from the actual measured depolarization theorem and a fixed-radius complement resolvent with first-order parity cancellation. We integrate the independent scalar-calibration checkpoint and the audited geometric adjacency orbit estimate explicitly below.

## 1. Effective physical scalar block of the actual synchronized lift

Write $h=N^{-1}$, $\epsilon=\sqrt h$. Let $T_a=\mathcal M_a E_N$ be the original actual base-multiplier marked step, with the fixed Gevrey Fourier cutoff as in the unchanged-run theorem. On the adapted doubled Hilbert space put
$$
        S=\sum_a T_a\otimes\bar T_a,\qquad
        G_N=\sum_a (B_a U_N)\otimes\overline{(B_a U_N)} ,
$$
where $B_a$ is the original finite Weyl cutoff, identifying guiding tensor matrices with superoperators on the physical Hilbert--Schmidt space. The actual coherent effects $A_a$ satisfy $\sum A_a^2\le I$; their small positive completion makes the measured collision channel $\Phi_N$ exactly bistochastic. Hence the ordinary row/column tensor inequality and fixed-symbol Weyl/coherent comparison give $\|G_N\|\le1+Ch$, $\|G_N-\Phi_N\|=O(h)$. Use its established full logarithmic depolarization:
$$
   \|\Phi_N^{s_0}-D\|\le\delta_N=C_0(\log N)/\sqrt N,\qquad
   s_0=\lceil C_*\log N\rceil,\quad
   D(X)=N^{-1}\operatorname{Tr}(X)I .
                                                               \tag{3}
$$
Its exact bistochasticity preserves the scalar and orthogonal traceless subspaces, and its residual powers are contractions. In fact (3) needs only the audited Hilbert--Schmidt conclusion of that theorem.

Let $\Pi$ be the product of the original actual unmarked rank-$N$ outer projector and its conjugate, $Q=I-\Pi$. Use their uniformly conditioned physical identification $\mathcal I,\mathcal J=\mathcal I^{-1}$ as in TRACE-765/766. We claim the effective outer Schur matrix for spectral parameter $z$ obeys
$$
                   L_N(z)=zI-\Phi_N+O(h),
                            \qquad |z|\ge .8,               \tag{4}
$$
with uniform analytic error. We recall the exact finite-order mechanism rather than a growing-word approximate trace. Write $\mathcal S(\zeta)$ for the degree-one coefficient polynomial of the original synchronized tensor step (conjugate coefficient matrices, not its complex argument) and $\Pi(\zeta)$ for the tensor product of its original unmarked analytic annular projectors. These are uniformly bounded on a sufficiently small fixed complex coefficient disk. At the physical value $\epsilon$, the actual steps and projections differ by $O(h)$ from these polynomial constructions, using the fixed-gap real displacement and parity estimates in the actual original multiplicative mark proof. Put $Q(\zeta)=I-\Pi(\zeta)$.

In the original adapted norm the bare double vacuum complement has contraction at most .3. At degree zero the paired step factors exactly as the **common** guiding multiplier $\sum_a B_a\otimes\bar B_a$, tensored with fibre identity, followed by $E_0\otimes\bar E_0$. The guiding multiplier has norm at most $1+Ch$ by the square partition and row/column norm bounds; the tiny literal bare comparison is thus not multiplied by individual mark counts. The degree-one perturbation has bounded coefficients by the fixed Gevrey Fourier moment and real displacement estimates. The contour projectors remain uniformly close to the bare double vacuum. Exactly as in the audited original adjacency Feshbach proof, these estimates give on a fixed disk and at the actual value
$$
        \|\mathcal S(\zeta)\|,\|S\|\le1+.001,\qquad
        \|Q(\zeta)\mathcal S(\zeta)Q(\zeta)\|,\|QSQ\|
                                                    \le q_0<1/2 .
$$
Size of the alphabet is fixed but the complementary bound at constant order uses the common multiplier, not an absolute sum of aperture norms.

In the normalized analytic identification $\mathcal I(\zeta),\mathcal J(\zeta)$, the exact arbitrary ordered central vacuum identity of TRACE-766 on both copies gives, for every fixed $s$, the constant coefficient of
$\mathcal I(\zeta)\Pi(\zeta)\mathcal S(\zeta)^s\Pi(\zeta)\mathcal J(\zeta)$
equal to $G_N^s$. Its first coefficient vanishes by simultaneous transverse parity, and $C\Pi(\zeta)J=I+O(\zeta^2)$, so the identification normalization does not change this coefficient. This is the exact coefficient identity for each fixed word, with no error accumulation in growing $s$. To see directly that it gives a spectral-parametric effective estimate, define the analytic outer Schur matrix
$$
 \begin{split}
 \mathcal L(z,\zeta)&=zI-
   \mathcal I(\zeta)\Pi(\zeta)\mathcal S(\zeta)\Pi(\zeta)\mathcal J(\zeta)\\
 &\quad-\mathcal I(\zeta)\Pi(\zeta)\mathcal S(\zeta)Q(\zeta)
     [z-Q(\zeta)\mathcal S(\zeta)Q(\zeta)]^{-1}_{Q(\zeta)}
             Q(\zeta)\mathcal S(\zeta)\Pi(\zeta)\mathcal J(\zeta).
 \end{split}
$$
The inner inverse is the convergent geometric series on its varying sector, hence analytic and uniformly bounded in $|z|\ge .8$ on the coefficient disk. For large $|z|$, its inverse is the normalized outer compressed resolvent and is the ordinary power expansion of the normalized moments just discussed. Thus coefficients in $\zeta$ of degrees zero and one of this inverse are $(z-G_N)^{-1}$ and zero respectively. Inverting at these two coefficient orders shows $\mathcal L(z,\zeta)=zI-G_N+O(\zeta^2)$ coefficientwise. Its two coefficient equalities extend in $z$ over the connected exterior domain $|z|>.5$ by the identity theorem, since the inner resolvent is analytic there. Cauchy on the fixed coefficient disk, applied to $\mathcal L-zI$, gives uniform $O(h)$ at $\zeta=\epsilon$ for $|z|\ge .8$; the bound on $\mathcal L-zI$ is independent of $z$ by the same inner inverse estimate. Replacing the polynomial factors, identifications and projectors by the actual ones costs $O(h)$ by their fixed-gap comparison and the uniform inner geometric series (or telescope of its powers, with summable $O(h)(j+1)q_1^{\max(j-1,0)}$, $q_1<.5$). This proves $L_N(z)=zI-G_N+O(h)$; using $G_N-\Phi_N=O(h)$ gives (4). This direct analytic Schur argument is equivalent to the first-return renewal inversion in the audited adjacency proof, but makes the absence of an $N^2$ error factor transparent.

## 2. A unique simple exterior eigenvalue and rank-one compression at order $h\log N$

By (3) the restriction of $\Phi_N$ to traceless matrices has powers of norm at most $\delta_N^{\lfloor s/s_0\rfloor}$. Choose a fixed
$$
             \max(.8,e^{-1/(4C_*)})<\rho_0<1 .
$$
For $|z|\ge\rho_0$ the traceless resolvent series is bounded by
$$
           \frac{C s_0 \rho_0^{-s_0}}
                       {1-\delta_N\rho_0^{-s_0}}
                              =O(N^{.3}),
$$
because $\rho_0^{-s_0}\le N^{1/4+o(1)}$ and $\delta_N=O((\log N)/\sqrt N)$. The scalar resolvent is bounded on $|z|=\rho_0,2$. Thus the $O(h)$ perturbation in (4) admits Neumann inversion on those circles. On the little circle $|z-1|=K h$, for large fixed $K$, the traceless resolvent is $O(\log N)$ by the same block sum (the residual amplification $|z|^{-s_0}$ stays bounded); the scalar resolvent is $1/(Kh)$. Again (4) admits Neumann inversion by choosing $K$ large.

The exact inner Schur determinant factorization counts the exterior eigenvalues of $S$: $S$ is nuclear and the inner determinant is nonvanishing on $|z|>.8$; the finite determinant of $L_N(z)/z$ supplies the remaining factor. Homotope the latter to the physical determinant for $(z-\Phi_N)/z$, with the annular boundaries and little circle kept nonzero by the above resolvent comparisons. The winding count shows precisely one simple eigenvalue $\lambda_N$ outside $|z|=\rho_0$, lying within $Kh$ of one; no spectrum outside 2 by the norm bound. The full block inverse and the bounded inner inverse/outside factors give $O(N^{.3})$ full resolvent on $|z|=\rho_0$. Thus its non-scalar powers satisfy
$$
             \|S^s(I-P_\lambda)\|\le C N^{.3}\rho_0^{s+1},
                                                               \tag{5}
$$
where $P_\lambda$ is the rank-one Riesz projector of $\lambda_N$.

For that projection integrate instead on $|z-1|=c/\log N$, for a fixed $c>0$, eventually outside $\rho_0$ and enclosing just the scalar eigenvalue. The physical resolvent is $O(\log N)$ there by the same block sum, and so is the full actual resolvent by (4) and the bounded Schur blocks. The contour length is $O(1/\log N)$, which proves $\|P_\lambda\|=O(1)$. The compressed actual resolvent is exactly $L_N(z)^{-1}$. Its difference from $(z-\Phi_N)^{-1}$ on this circle is $O(h(\log N)^2)$ via the resolvent identity. Integration gives the rank-one compressed estimate
$$
                  \|\mathcal I\Pi P_\lambda\Pi\mathcal J-D\|
                                      =O(h\log N).             \tag{6}
$$
Both matrices have rank at most one, so the trace norm of their difference has the same order. No unmeasured spectral assertion is used in this resolvent argument.

## 3. Exact whole-clock scalar calibration without determinant amplification

For equal full clock $m$, positivity of $\prod_{j=0}^{m-1}p(F^j x,F^j y)$ at two $m$-periodic rooted points requires that their physical positions lie in some common small support at every date. Their distances stay below the fixed expansivity radius for every integer time, by periodicity. The actual Anosov expansivity therefore forces $x=y$. The product is exactly one on this diagonal by the square partition. Hence the true full-clock synchronized affinity is exactly
$$
      \sum_{F^m x=x}|\beta_{m,x}(N)|^2
       =\sum_{F^m x=x}|\det(I-DF^m(x))|^{-1}
       =1+O(e^{-c m}).
$$
The first equality uses pure imaginary original periodic feedback; the last is the established actual pressure-zero weighted periodic equidistribution for area, including its uniform stationary determinant correction. It holds for all roots including repetitions; no same-geometry approximation is used at the full clock.

Now apply the exact graded trace identity on each copy to the cutoff polynomial. For sector indices $e,f$, let $T_{a,e}=\mathcal M_a E_e$, with $E_e$ from the exact simplified-weight grading, and $S_{e,f}=\sum_a T_{a,e}\otimes\overline{T_{a,f}}$. The whole-clock paired cutoff selector is exactly the finite signed sum $\sum_{e,f}\epsilon_e\epsilon_f\operatorname{Tr}S_{e,f}^m$ with the ordinary sector $S=S_{e_0,e_0}$. To bound its nontrivial sectors, the actual graded theorem gives $\|E_e\|_*\le .18$ for $e\ne e_0$ and $O(N)$ nuclear norms. Both the row and column norms of the synchronized mark family are at most .25 in these sectors and $1.001$ in the ordinary one, for large $N$. Explicitly, $T_{a,e}=(B_a\otimes I)E_e+O(\sqrt h)$ after its spare output radius. For the common central family the squared column norm is bounded by $\|E_e\|^2\|\sum_a B_a^*B_a\|$; its squared row norm is bounded by the same norm with $B_a B_a^*$, using $\sum_a B_a E_eE_e^*B_a^*\le\|E_e\|^2\sum_aB_aB_a^*$. Both sums are $\le(1+Ch)I$ by the square partition comparison, and the fixed-family row/column error is $O(\sqrt h)$. The ordinary unmarked adapted norm is at most $1+\text{tiny}$ by the original bare comparison. Hence the paired step norm in every sector with at least one nontrivial factor is at most $.25\cdot1.001<.26$, by row/column factorization of the tensor sum. One nuclear paired step costs $CN^2$, so their full-clock traces are exponentially small.

The truncated whole-clock affinity differs from the original one by at most $C m e^{-c N^{9/5}}(1+Ce^{-cN^{9/5}})^m$, since $p\in[0,1]$ and its uniform cutoff error has that superexponential scale. Even the squared exponential absolute root mass for two independent orbits at $m\asymp N$ leaves this superexponentially small. There is no dropped determinant term, by the exact grading. Consequently
$$
                        \operatorname{Tr}S^m=1+O(e^{-c' N})
$$
uniformly on the proportional equal clocks. Also $S$ is nuclear of norm $O(N^2)$. By (5), using one nuclear factor, its complementary spectral trace at these clocks is $O(N^{2.3}\rho_0^{m})$, also exponentially small. The projection $P_\lambda$ has trace one, so
$$
        \lambda_N^m=1+O(e^{-c''N}),\qquad
        \lambda_N^{m+1}=1+O(e^{-c''N})
$$
for any two consecutive such clocks. Dividing the difference by $\lambda_N^m$, bounded away from zero, gives the exact asymptotic scalar calibration
$$
                           \lambda_N-1=O(e^{-c''N}).           \tag{7}
$$
The use of consecutive clocks is essential to avoid a phase ambiguity. This is not a claim that $\lambda_N=1$ exactly at finite $N$; the intermediate Fourier cutoffs still exist.

## 4. Unequal long returns, exact original pair affinity and geometric diagonal subtraction

Take $r=\lceil C\log N\rceil$ with fixed $C$ sufficiently large that $N^{2.3}\rho_0^r=o(h)$. The ordinary paired word trace on unequal clocks is
$\operatorname{Tr}(S^r (E_N^{m-r}\otimes\overline{E_N}^{n-r}))$.
The unmarked tensor return has bounded operator norm and nuclear norm $O(N^2)$ by the original unmarked powers. Equation (5) kills its complementary marked trace with error $o(h)$; (7) gives $\lambda_N^r=1+O(e^{-cN/2})$. The remaining trace is rank one. On long unmarked returns the exact $\Pi$-band tensor return identifies with $U_N^{m-r}\otimes\overline{U_N}^{n-r}+O(h)$ in norm: each original finite conditioned band matrix is $U_N+O(N^{-2})$, and telescoping powers at these proportional clocks costs $O(h)$. Its complementary return is exponentially small, as at least one factor lies in the original unmarked inner band. The unmarked returns commute with $\Pi$, so the trace has its two original diagonal blocks, and the complementary trace against bounded rank-one $P_\lambda$ is exponentially small. Equation (6) and its rank-two trace norm error now give
$$
 \begin{split}
  \operatorname{Tr}(S^r (E_N^{m-r}\otimes\overline{E_N}^{n-r}))
    &=\operatorname{Tr}\big[D (U_N^{m-r}\otimes\overline{U_N}^{n-r})\big]
                                      +O(h\log N)\\
    &=N^{-1}\operatorname{Tr}U_N^{m-n}+O(h\log N).
 \end{split}
$$
For the last identity vectorize the normalized identity $I/\sqrt N$, onto which $D$ projects, and take its scalar product with the indicated unequal tensor action. Its phase convention is exactly $p_{m-n}^{\rm q}$, not a magnitude square or a shifted clock.

Apply the same exact graded pair identity to this anchored block and its long unmarked returns. Every nontrivial sector has the exponentially contracted unmarked power on at least one side; the marked $S_{e,f}$ is bounded by .26 and the tensor nuclear estimate costs only $O(N^2)$, so all those traces are exponentially small. The whole smooth cutoff discrepancy is superexponentially small even after the absolute pair-root sum. This proves (1).

At $m=n$ the identical rooted pair subtotal is precisely $1+O(e^{-cm})$, by losslessness $p(x,x)=1$ and the actual stability partition. For different roots of the same geometric periodic orbit there is a nonzero cyclic shift $d$ taking one to the other. The magnitude of their product coefficient is the same $|\beta_{m,x}|^2$ by cyclic invariance. A nonzero affinity product of length $r$ requires closeness of their two aligned trajectories below the fixed common-support radius at every observed date. The exact geometric adjacency survival theorem, Section 5, bounds the positive stability-weighted mass of such a fixed nonzero shift by $C e^{-c r}$ uniformly in $d,m$ at $r=o(m)$: for $d$ (or its cyclic reverse) at least $\lfloor r/2\rfloor$ it uses conditional Gibbs bounds for disjoint blocks, and for smaller shifts it uses the one-sided exponentially localized conjugacy difference to enclose a genuine short periodic return in small Bowen balls. Its proof only requires closeness of the aligned dates at the prescribed fixed small radius and $0\le p\le1$; these hold for the present smaller square partition. Thus the same-geometric different-root subtotal has absolute value at most $Cm e^{-cr}$, including proper repeats by overcounting shifts. With the fixed duration constant enlarged, this is smaller than the error in (1). Subtracting these two same-geometric parts at $m=n$ leaves the stated $O(h\log N)$ distinct-geometric anchored subtotal.

Finally a shift $y\mapsto F^d y$ exactly permutes its fixed-point roots with unchanged $\beta_{m,y}$. Hence each of the $m$ relative shifts has the same signed value $1+O(h\log N)$. Their arithmetic sum has size $m[1+O(h\log N)]$, and its canonical normalization $N^{-2}\sum_m w(m/N)$ tends to (2), because $w$ is symmetric about $3/2$ and $\int w=8/3$. The summed distinct-geometric contribution is $O(\log N)$ per clock and $o(1)$ after this normalization. This reproduces the linear value four by a complete lossless full-alphabet smooth synchronized family, including its off-diagonal cancellation in the aligned subtotal. It is not a union of relative alignments. No inference converts the affinity to a hard same-geometry condition at logarithmic clocks, treats overlaps by signed monotonicity, or evaluates the unrestricted residual; the original $J_2$ and BGS remain open.
