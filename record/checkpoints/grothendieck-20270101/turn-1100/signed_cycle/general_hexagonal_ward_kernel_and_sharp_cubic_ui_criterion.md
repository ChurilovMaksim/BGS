# The exact hexagonal Ward kernel: sharp cubic uniform-integrability criterion

This is a new general bridge from weak local spectral convergence to the previously separate unbounded signed Ward current. It complements `general_weak_sine_full_pair_plateau_do_not_imply_unbounded_ward.md` (which proves weak Sine plus the ENTIRE pair ramp cannot substitute for cubic UI). Reference for the target: BGS-publications 14e at pin 2ea30e24d7c2795061d1abf4c785f4fce9c734a5, Theorem 24.1 condition (24.3); main fa83288b1f7bf56c3998f97c3a9764f74e6e8ffb, TRACE2424/2459.

## 1. The theorem

Let U_N be any deterministic unitary spectra, let p_m=Tr U_N^m, p_0=N, p_{-m}=conj p_m. Write

```
W_m=N|p_m|²+Re(conj(p_m) sum_{k=1}^{m-1}p_k p_{m-k}),
D_m=W_m-Nm.
```

Let xi_N be their unit-density-scale periodically extended point processes rooted at one common uniform origin, with intensity one. Suppose xi_N converges weakly to Sine_2 and the random variables xi_N([0,1])^3 are uniformly integrable. Then for every real compactly supported weight a on (0,infinity) which is continuous, piecewise C^1 and has first derivative of bounded variation,

```
N^(-3) sum_{m>=1} a(m/N) D_m -> 0.                         (1)
```

In particular a(t)=w(t)(1-1/t), for the original high-band quadratic tent w, satisfies the regularity assumptions. Thus the exact unbounded signed condition (24.3) of publication 14e follows from weak Sine AND cubic local-count UI; no independent pair plateau is necessary for (1) (quadratic UI itself follows at once). More generally weak convergence to any stationary intensity-preserving point process with cubic UI identifies the limit of the weighted W_m functional by its triple correlation functional below.

This cubic order is sharp in the following information sense. For every p<3, the companion rare-cluster construction can preserve uniform integrability of local count powers up to p, the entire pair ramp, and weak Sine, while at least one of two deterministic simple-spectrum sequences fails (1); see §6. The theorem does not prove that the literal BGS establishes the cubic UI or Sine premise.

## 2. Exact symmetrization: a hexagonal frequency filter

For (u,v) in R² put

```
R(u,v)=max(|u|,|v|,|u+v|),   Phi(u,v)=a(R(u,v)).
```

The six open chambers are determined by u=0,v=0,u+v=0; exactly one of the three nonzero balanced frequencies k,l,-k-l has sign different from the others. Since a vanishes near zero, the origin does not contribute. The exact finite identity is

```
sum_{k,l in Z} Phi(k/N,l/N) p_k p_l p_{-k-l}
    =6 sum_{m>=1} a(m/N) W_m.                            (2)
```

Indeed for fixed m>0 the balanced triples in the interior with unique negative entry -m contribute three choices of its position, times conj(p_m) sum_{k=1}^{m-1}p_k p_{m-k}; the reversals contribute the complex conjugate. On the six boundary rays exactly one of the three frequencies is zero, the other two ±m. These give 6N|p_m|². Repeated nonzero frequencies cause no counting error because we are summing ordered (k,l) (the unique opposite-sign position remains three choices). This is an exact algebraic symmetrization, not a continuum approximation.

The crucial distinction is that the sharp half-quadrant frequency support before symmetrization has jumps on its axes. The combined multiplier Phi instead is continuous across all six rays. Those jumps cancel between the quadratic N|p_m|² term and the cubic sector boundary counts in (2). Its real-space inverse Fourier transform is an integrable signed kernel in two relative variables, with a much stronger lattice-cell summability property.

## 3. Absolute tail bound for the real-space hexagonal kernel

Use the positive-sign Fourier transform convention

```
H(x,y)=integral_{R²} Phi(u,v) exp(2pi i(ux+vy))du dv,
b(x)=integral_0^infty a(t) sin(2pi tx)dt.
```

The regularity of a and of t a(t) gives |b(x)|+|b'(x)|<=C_a/(1+|x|)^2, by distributional double integration by parts: their first derivative has finite variation, hence second derivative is a compact finite measure; at bounded x ordinary L1 bounds suffice. In particular b is a real odd differentiable function.

In the chamber u,v>=0, integrate at t=u+v:

```
integral_{u,v>=0} a(u+v)e^{2pi i(ux+vy)}du dv
   = [hat a_+(x)-hat a_+(y)]/[2pi i(x-y)],
hat a_+(x)=integral_0^infty a(t)e^{2pi itx}dt.
```

The three choices of the reference (the leg with unique opposite sign) replace (x,y) by (x,y),(-x,y-x),(-y,x-y). The other three chambers are their conjugates. All changes of variables have absolute Jacobian one. Thus

```
pi H(x,y) =
 [b(x)-b(y)]/(x-y) + [b(x)-b(x-y)]/y + [b(y)+b(x-y)]/x
 = x b(x)/[y(x-y)] - y b(y)/[x(x-y)] - (x-y)b(x-y)/(xy).   (3)
```

The first line has removable divided-difference singularities, justified by the original compact integral, and applies everywhere by continuity. The second line displays the leading ridge cancellation.

H is invariant under permutation of the three real-space locations {0,x,y} modulo translation, by invariance of the balanced multiplier (equivalently the first line of (3)); it is also invariant under simultaneous reflection, by evenness of Phi. These integer determinant-one up to sign transformations send any pair of locations to 0<=x<=y/2 (sort the locations, translate the left endpoint to zero, reflect if the nearer adjacent distance is the second one). It therefore suffices to bound H on that wedge.

For y<=2, boundedness follows directly from the Fourier integral. For y>=2, x>=1, use y-x>=y/2 and the second line of (3). The first term is at most C x(1+x)^-2/y²; each of the others at most C/(x y²). Thus |H|<=C/[(1+x)(1+y)^2].

For 0<x<=1, y>=2, the first term is O(y^-2). Combine the last two terms as

```
(1/x){ [y/(y-x)] b(y) - [(y-x)/y] b(y-x) }
= [y/(y-x)] [b(y)-b(y-x)]/x
 + [y/(y-x)-(y-x)/y] b(y-x)/x .
```

The first term is O(y^-2) by the derivative estimate and the second O(y^-3), using y-x>=y/2. Limit x->0 by continuity. Therefore in the full wedge 0<=x<=y/2,

```
|H(x,y)| <= C_a/[(1+x)(1+y)^2].                         (4)
```

Each of the finitely many chamber maps is an integer linear transformation of bounded coefficients, so a unit square is mapped into a bounded number of neighboring unit squares. Consequently (4) gives the uniform cell envelope

```
sum_{i,j in Z} sup_{(x,y) in [i,i+1]×[j,j+1]} |H(x,y)| < infinity,
sum_{max(|i|,|j|)>R} sup_{cell(i,j)}|H| <= C_a log(2+R)/(1+R).   (5)
```

Indeed in the wedge there are O(y) possible x cells, their reciprocal sum O(log(2+y)), and sum_{y>cR} log(2+y)/(1+y)^2 has the stated bound. Cells intersecting wedge boundaries obey the same envelope on the intersected portion; sum over finitely many chamber maps. The bound also holds when each cell is enlarged by any fixed bounded radius, at a constant depending on that radius.

### 3.1 Exact periodization

The N-periodization P_N H(x,y)=sum_{r,s in Z} H(x+rN,y+sN) converges absolutely and uniformly by (5), and is continuous. Its Fourier coefficient at integer (k,l) is N^-2 Phi(k/N,l/N) by integrability and ordinary Fourier inversion (Phi is continuous compactly supported, H integrable). Phi has finite lattice support at each N. Uniqueness of continuous periodic Fourier series then gives the exact equality

```
P_N H(x,y)=N^-2 sum_{k,l in Z} Phi(k/N,l/N)e^{2pi i(kx+ly)/N}.    (6)
```

This avoids an unjustified distributional Poisson summation or a loss at hexagonal boundaries.

## 4. Rooted triple functional and continuity

Take scaled spectral points s_i=N theta_i/(2pi) in a circle of length N, with arbitrary multiplicities. Choose a fixed nonnegative smooth compact anchor chi on R with integral one. For a common uniform root u modulo N put xi_N=sum_{i,r in Z}delta_{s_i-u+rN}. Define

```
L_H(xi)=integral chi(x) H(y-x,z-x) xi(dx)xi(dy)xi(dz).
```

All multiplicities and diagonal triples are retained. By stationarity and an elementary integration over u, using absolute convergence (5),

```
E L_H(xi_N)= (1/N) sum_{i,j,l=1}^N P_N H(s_j-s_i,s_l-s_i)
           = (6/N³) sum_m a(m/N) W_m.                    (7)
```

For the first equality fix i and lift x=s_i-u+rN; integration over u and summing r tiles the real line giving integral chi=1. Each relative pair (j,l) still runs over both independent periods in P_N H. The second equality is (6), then expand the three trace factors and use (2). No replacement by independent roots occurs.

Assume uniform integrability of xi_N([0,1])^3. This implies uniform boundedness of these moments. Stationarity gives the same for any unit interval. Any fixed-length interval is covered by finitely many unit intervals, so its third count power is uniformly integrable too, by (sum_i n_i)^3<=K² sum_i n_i³ and finite-sum UI.

For x in anchor support, partition y-x,z-x into unit cells. The number of triples for each cell is bounded by the product of counts in three fixed-length intervals (anchor interval and its translates/enlargements). By Holder, the expectation of that product is bounded uniformly in N and in both cell locations by the uniform third count moments. Therefore (5) uniformly bounds the expected absolute tails of L_H, at O_a(log R/R). The same bound holds for every limiting stationary law by Fatou for compact moments (or directly with Sine factorial moments). For compactly and continuously truncated H in both arguments, the functional of the point measure is continuous in the vague topology: the corresponding three-variable test is continuous compactly supported; product measures on a common compact set converge. Its magnitude is bounded by C xi([-R',R'])³, a uniformly integrable family. Weak rooted convergence thus gives convergence of its expectation; then let R->infinity using the uniform cell tail. This proves

```
(6/N³) sum_m a(m/N) W_m -> E_limit L_H(xi).                  (8)
```

In particular for the Sine_2 limit the right side is a well-defined finite triple functional. It remains to identify its value.

## 5. Exact Haar Ward evaluation and Sine identification

Use actual Haar U(N) as a reference only. The joint angle density is proportional to rho=prod_{i<j}|e^{i theta_i}-e^{i theta_j}|². Integrate the sum of theta_i derivatives of e^{-im theta_i}p_m rho over the periodic angles. The derivative of the first factor summed over i is im(N-|p_m|²). The logarithmic density derivative contributes

```
p_m sum_{i<j}(z_i^{-m}-z_j^{-m}) cot((theta_i-theta_j)/2)
= -i p_m[(N-m)conj(p_m)+conj(G_m)],
G_m=sum_{k=1}^{m-1}p_k p_{m-k}.
```

Indeed cot((theta_i-theta_j)/2)=i(z_i+z_j)/(z_i-z_j); the difference quotient times z_i+z_j equals
-[(z_i^-m+z_j^-m)+2 sum_{k=1}^{m-1} z_i^-k z_j^{-(m-k)}].
Sum endpoint terms over pairs for (N-1)conj(p_m); the interior ordered pairs give conj(G_m)-(m-1)conj(p_m). The apparent singularities are removable after this exact polynomial formula (and the full density is smooth). The integral of the total derivative vanishes, and hence by real parts

```
E_Haar [N|p_m|²+Re(conj(p_m)G_m)] = Nm
```

for every m>=1, including m>N.

The expected common-root Haar point process tends weakly to Sine_2 by the finite Fourier projection kernel scaling (the determinant series on compact sets is dominated by the diagonal-one factorial bound). Its local count powers satisfy all fixed moments uniformly and hence cubic UI, by the same factorial moment bound. Apply the general continuity proof of §4 to the random Haar ensemble/common-root law (nothing in the proof required determinism of the spectra), and the exact Haar identity gives

```
E_Sine L_H = lim 6 N^-3 sum_m a(m/N) Nm
           = 6 integral_0^infty t a(t)dt.
```

Together with (8) and the deterministic Riemann sum, this proves (1).

## 6. Sharp order: p<3 UI is not enough

In the companion rare-multiplet obstruction, the background CUE has bounded all local count moments in common-root probability. To choose deterministic components retaining p-count UI, require for each fixed positive integer K the root average of the entire count power 4 on [-K,K] to remain bounded along the extraction. This holds in probability with high probability by the same two-window determinant variance argument as the bounded Laplace tests: use count moment factorial expansion of fixed degree 4, with higher order moments bounded (all factorial moments); at separated windows the joint moment of counts of degree up to 8 factorizes uniformly as K_sep->infinity by determinant expansion. Thus the background rooted fourth moments converge in probability to finite Sine fourth moments at every fixed compact window. Equivalently one can work directly with the finite factorial-moment formula and the two-window kernel argument from §3.2 of the companion.

The added M=floor(h N^(1/3)) point cluster contributes at most M^p O(1/N)=O(N^{p/3-1}) to the common-root p-count moment of any fixed window, tending to zero for every p<3. Its p-count tail thus vanishes uniformly after discarding finitely many N; finite initial rows are harmless. The M-cycle insertion has at most one point in a fixed-size scaled window once N/M->infinity, and contributes probability O(M/N). With background fourth UI, both resulting spectra have uniform integrability of all count powers p<3. The same remains true for simple-spectrum cluster separation in o(1) scaled diameter. The companion's extraction can therefore simultaneously include these moment tests, and its distinct Ward limits difference remains h³ integral w(t)(t-1)dt for a=w c. At least one fails (1), proving the advertised information-level sharpness.

The conclusion pertains to exact unbounded Ward continuity, not to the native evaluation of the currently unknown cubic UI or signed short-period calendar cancellation.
