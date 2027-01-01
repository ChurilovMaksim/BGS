# Complete signed directions of rare cubic Ward-profile defects at the exact pair scale

Companion results in the current cycle:
- `general_weak_sine_full_pair_plateau_do_not_imply_unbounded_ward.md`: explicit cubic obstruction;
- `general_hexagonal_ward_kernel_and_sharp_cubic_ui_criterion.md`: exact integrable hexagonal kernel and sharp third-count UI criterion.

The new theorem below realizes arbitrary finite real Ward limits for the canonical weight despite weak Sine, FULL pair ramp, and every count-power UI strictly below order three. It can also retain an arbitrarily long zero clock prefix on factorizable towers, including the native arithmetic tower. It is not a realization by the literal BGS quantum map or arbitrary exact primitive trace arrays.

## 1. General compact profile construction

Let a be any real continuous compactly supported weight on (0,infinity), piecewise C^1 with derivative of bounded variation (in particular the canonical tentative Ward test a(t)=w(t)(1-1/t), w(t)=16(1-4|t-3/2|)^2_+). For a compactly supported probability measure mu on R write

```
f_mu(t)=integral exp(2pi i t x) dmu(x),
F_a(mu)=integral_0^infty a(t) Re[conj(f_mu(t))
                integral_0^t f_mu(u) f_mu(t-u)du]dt.          (1)
```

For any finite family of such profiles mu_1,...,mu_s and numbers h_j>=0 there exist deterministic simple N-dimensional spectra for all sufficiently large N satisfying all of:
- common-uniform-origin weak Sine_2;
- whole CUE pair ramp, N^-2 sum_m f(m/N)|p_m|² -> integral f(t) min(t,1)dt for every continuous compact f on [0,infinity);
- uniform integrability of local count powers p for every 0<p<3;
- the exact weighted cubic Ward limit

```
N^-3 sum_m a(m/N) [N|p_m|²+Re(conj(p_m) sum_{k<m}p_k p_{m-k})-Nm]
     -> sum_{j=1}^s h_j^3 F_a(mu_j).                        (2)
```

This conclusion holds simultaneously for any prescribed countable family of such a (or all on a suitable countable-dense continuity class with bounded seminorms; the countable formulation avoids needing a uniform proof over test norms).

For the canonical a, the possible right sides include ALL real numbers: F_a(delta_0)=4/3, and F_a((delta_0+delta_{3/8})/2)<-0.039. The exact negative certificate below needs no external data.

## 2. Construction and preservation of premises

For M_j=floor(h_j N^(1/3)), let n=N-sum_j M_j. Omit profiles with h_j=0. Take Haar U(n) as background; choose mutually independent uniform circle angles theta_j independent of this background. For each profile choose an empirical M_j-point approximation mu_{j,N} converging weakly to mu_j with supports in one common compact interval for each j (partition into sufficiently fine boxes and approximate masses by integer occupations, or use quantiles). Adjoin microscopic phases theta_j+2pi x/N for each point x in its profile. Then

```
p_m=X_m+sum_j r_{j,m} e^{im theta_j},
r_{j,m}=M_j f_mu_{j,N}(m/N), |r_{j,m}|<=M_j.
```

For m<=BN, f_mu_{j,N}(m/N)->f_mu_j(m/N) uniformly, because all these characteristic functions are uniformly Lipschitz on compact frequency intervals by bounded support.

The common-root weak Sine and full pair ramp follow exactly as in the two-insertion companion: total changed count O(N^(1/3)), hence root local perturbation probability O(N^-2/3); total inserted quadratic energy at any compact clock band O((sum_j M_j)^2/N)=o(1), and mixed quadratic is Cauchy--Schwarz. Deterministic background selection can ensure convergence of root fourth moments on each fixed compact window by the CUE projection kernel joint determinant argument. Thus every background count power p<4 is uniformly integrable. Each rare profile changes local count p by at most O(M_j^p/N)=o(1) for p<3, since its full support lies in a fixed microscopic interval near its insertion center. Finite family and elementary power-sum inequality retain UI for p<3, uniformly on fixed compact windows. The simpler grid comparison (insert the same total number of points equally spaced on the full circle) has third UI and weak Sine as well, so its weighted Ward limit is zero by the hexagonal theorem. We can use it with any independent uniform root offset, using the same background.

## 3. Ward defect calculation

The four mixed cubic background/insertion term bounds in the companion depend only on |r_m|<=M, not on phases of r_m. They continue to hold for each individual profile and each pair of profiles. More explicitly terms with one inserted factor and two background traces are grouped by that insertion-angle frequency; the conditional Fourier L² square bound is O(N^-1 (sum M_j)^2). For terms with two insertions and one background trace:
- if both insertions are of the same center, the companion bound is O(N^-2 (sum M_j)^4);
- if different centers, expand in the two angle frequencies. Each (m,k) where the inserted factors occupy positive frequencies k,m-k, or frequencies -m,k, determines a distinct frequency pair, so the squared bound is at most O(N² (sum M_j)^4 N/N^6)=O((sum M_j)^4/N³). This is no worse than the bound in the preceding case. With finitely many centers all these terms vanish in L².

For three inserted factors, the angle phase is

```
exp i[k theta_alpha+(m-k) theta_beta-m theta_gamma].
```

If all three centers are distinct, (m,k) uniquely determines the integer frequency vector; orthogonality in the independent angles bounds the squared normalized aggregate by C N² (sum M_j)^6 /N^6=o(1). If exactly two centers coincide, group by the remaining nonzero frequency (one of m,k,m-k up to sign). At most O(N) terms share each of O(N) frequencies; Cauchy--Schwarz, or the uniform coefficient bound, gives squared normalized aggregate at most C N³ (sum M_j)^6/N^6=o(1). Here sum M_j=O(N^(1/3)) and the weights a(m/N) are bounded and supported in m<=BN.

Only the single-center triple remains. It has no theta dependence and gives

```
N^-3 M_j³ sum_m a(m/N) Re[conj(f_mu_{j,N}(m/N))
                     sum_{k=1}^{m-1}f_mu_{j,N}(k/N) f_mu_{j,N}((m-k)/N)].
```

Uniform convergence of the characteristic functions and their uniform Lipschitz bounds on a compact interval justify the triangular Riemann sum. Since M_j³/N->h_j³, its limit is h_j³ F_a(mu_j).

Compare with the grid insertion of the same total count. Its pure cubic term vanishes, and all mixed terms disappear by the companion estimates. The background part is exactly the same algebraic functional (dimension N in both). The grid's rooted Laplace tests and fixed-window fourth moments converge in probability as above. Diagonal extraction can therefore choose deterministic realizations satisfying these tests jointly with the mixed-term convergence in probability and the pair tests. Along this selected deterministic grid sequence weak Sine and cubic UI hold, so the grid Ward limit is zero by the hexagonal theorem. The computed insertion difference then proves (2) for the corresponding selected profile sequence. No claim that an ensemble expected Ward limit alone yields deterministic concentration is used. If some inserted profile has repeats, perturb all its phases by distinct amounts of magnitude N^-8 and avoid accidental equalities with other insertions/background. The common-root local limits and finite-clock aggregate estimates are unchanged, using the crude polynomial bounds on traces. This yields simple spectra.

Equivalently, if H_a is the exact integrable real-space hexagonal kernel, Fourier inversion and balanced sector decomposition give

```
F_a(mu)=(1/6) integral H_a(y-x,z-x) dmu(x)dmu(y)dmu(z).
```

Here all three variables of the microscopic profile are genuine independent integration variables under one fixed measure mu; this is a cubic escaped-profile functional, not a phase-independence replacement of the physical spectrum.

## 4. Both signs for the exact canonical tent

Take w(t)=16(1-4|t-3/2|)^2_+, a(t)=w(t)(1-1/t). For the single atom f_mu=1, F_a=integral a(t)t dt =integral w(t)(t-1)dt=4/3.

For mu=(delta_0+delta_d)/2, f_mu(t)=e^{pi i d t} cos(pi d t). The convolution is elementary:

```
F_a(mu)=integral_{5/4}^{7/4} a(t)
 [t/4 (1+cos(2pi d t)) + sin(2pi d t)/(4pi d)] dt.           (3)
```

At the rational d=3/8, (3) is strictly negative. To certify this without numerical quadrature, replace pi by the rational p=3141592653589793/10^15, using |pi-p|<10^-15. Use the degree-32 Taylor polynomial of cos and degree-33 of sin at zero. On the argument interval |2p d t|<5, Taylor remainders are bounded by 5^33/33! and 5^34/34!, respectively, both <10^-12. The factor 1/t in a is harmless: the cosine term is multiplied by t, and each sine monomial contains a factor t. On each half of the canonical tent, w=256(t-v)^2 with v=5/4 or 7/4. The resulting product is a rational polynomial in t, integrated exactly at rational endpoints. The finite rational certificate `verify_cubic_ward_profile_cone.py` proves that this rational value lies in (-.0396,-.0395), far larger than the combined trigonometric and pi replacement error (<10^-9 by the mean value theorem using t<=7/4 and d=3/8). Hence F_a(mu)<-.039.

For any target real c, if c>0 choose the single-point profile with h=(c/(4/3))^(1/3); if c<0 choose the two-point profile with h=(c/F_a(mu))^(1/3); if c=0 choose no profiles. Equation (2) proves all signed Ward limits possible despite identical weak point-process law, entire pair trace ramp, and every count p-UI below order three. This is a stronger obstruction than simply showing at least one Ward limit does not vanish.

## 5. Arbitrarily long protected zero clocks on factorizable towers

Let N=L n0 with integer L=L_N, n0=n_{0,N}->infinity, possibly both growing. At base dimension n0 use the deterministic sequence supplied above, then replace each base phase phi by the L phases (phi+2pi j)/L, j=0,...,L-1. Let q_d denote base traces. The new N-dimensional traces are exactly

```
p_m= L q_{m/L} if L divides m; 0 otherwise.
```

Thus **all** clocks 1<=m<L vanish exactly. All distinctness is preserved. The scaled common-root periodic process is exactly the base process repeated every n0 units; its rooted law coincides with the base rooted law (since the uniform origin modulo N descends uniformly modulo n0). Hence weak Sine and every p-UI conclusion are unchanged.

The full N-normalized pair ramp is exactly the base expression:

```
N^-2 sum_m f(m/N)|p_m|² = n0^-2 sum_d f(d/n0)|q_d|².
```

Also W_m=0 for m not divisible by L, and W_{Ld}=L³ W_d(base) otherwise (each contributing split k is a multiple of L). Consequently the normalized weighted W sum is exactly the base sum. The Riemann-reference subtraction N^-3 sum_m a(m/N)Nm and its base counterpart both tend to integral t a(t)dt. The full Ward defect limit (2) therefore remains unchanged.

For example on N=41^n choose L=41^{n-r_n}, n0=41^{r_n}, with r_n->infinity as slowly as desired and r_n<=n. This protects all zero clocks through L-1 at almost the original dimension scale (with N/L still tending to infinity). It does not imply preservation of arbitrary NONZERO native traces or any specific primitive system, and the sparse clock energies are not pointwise CUE form factors. It demonstrates that even complete growing zero-clock protection plus every averaged pair ramp and weak Sine cannot force the unbounded Ward condition without a true higher-order tail input.
