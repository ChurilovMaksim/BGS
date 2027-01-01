# Exact temporal nonintegrability of the actual quantum scalar anti-periodic difference fiber

Literal model of independent relay (source SHA256 285e599fed89355bf2b936c6c39a9d8c9435ea3515180d4ce72ff7a96d61b857), §§72–74/79: the exact all-clock multiplicative scalar quantum weight

```
A_{m,N}(x)=kappa_N^m chi_m(x)^N exp[-Hm/2+iN sum_{t=0}^{m-1} psi(tau,1/N; S^t x)]
```

with full convergent quantum vertex expansion, not the classical leading orbit formula. Its all-time error and scalar product are independently audited in `independent_relay_79_quantum_periodic_scalar_euler_audit.md`. Main pin fa83288b1f7bf56c3998f97c3a9764f74e6e8ffb.

This note proves a new **uniform, separation-sensitive nonintegrability of the actual long-range phase on anti-periodic fibers**, including exact realization by allowed anti-periodic shifts. It provides a concrete Dolgopyat temporal-distance input, but not the required pressure-normalized operator contraction or a direct bound for dense signed residuals.

## 1. Half center and anti-periodic drive

Put S=[[3,4],[2,3]], R=S^T, lambda=3+2sqrt2, H=log lambda. For h>=1 let G_h^+=ker(S^h-I on T²), G_h^-=ker(S^h+I on T²). The addition map G_h^+×G_h^- -> G_(2h) has kernel {(t,-t): S^h t=t=-t}=the full 2-torsion group, of order four because S≡I mod2. The image has index four, since the two determinants multiply to |G_(2h)|. Thus the four translates of this image exhaust G_(2h). On the identity translate write x=z+w, z in G_h^+, w in G_h^-; then S^h x=z-w. For x,y in a common difference fiber x-y∈G_h^+, write y=z'+w. The representation (z,w) has four-fold ambiguity by common 2-torsion shifts, harmless for scalar orbit phases.

For the other translates (and the identity one uniformly), take a real lift X of x and put z=(X+S^h X)/2, w=(X-S^h X)/2 modulo lattice. Then (S^h-I)z=(S^(2h)X-X)/2=eta and (S^h+I)w=-eta modulo lattice, with eta in 2-torsion. In particular S^h z=z+eta, S^h w=-w-eta, x=z+w and S^h x=z-w exactly. For y=x+u, u in G_h^+, take z'=z+u with w unchanged. For all t, after h the two arguments z_t+w_t,z_t-w_t are interchanged modulo lattice because 2 S^t eta=0. Thus the paired phase is h-periodic on EVERY affine coset, and remains so after translating w by any homogeneous anti-periodic shift a_h or b_h (which merely flips sign under S^h). In each fiber w ranges over a translate of G_h^-, with unchanged balanced lattice and uniform cell estimates. The finite anti-rectangle realization below therefore covers all four translates, not merely the identity coset.

Let psi_N(x)=Re psi(tau,1/N;x), the real scalar phase. For center pair z,z' and anti-drive w define

```
phi_N(z,z',w)=psi_N(z+w)+psi_N(z-w)-psi_N(z'+w)-psi_N(z'-w).
```

The phase of A_(2h)(z+w) conj A_(2h)(z'+w) contains precisely N sum_{t=0}^{h-1} phi_N(S^t z,S^t z',S^t w) plus bare chi phase. For fixed centers, that bare phase ratio is a scalar times a character in w, by the exact quadratic polarization of chi_(2h) (relay §81.3). Thus its multiplicative mixed rectangle under two anti-root translations cancels **exactly**, independently of the character's order. Amplitudes from Im psi_N are not included in this real temporal-distance assertion.

## 2. Temporal rectangle and exact orbit-summed Fourier coefficients

Choose stable a and unstable b of S, real vectors (not yet periodic). Write D_aD_b F(w)=F(w+a+b)-F(w+a)-F(w+b)+F(w). Define the bilateral temporal rectangle

```
U_N(z,z',w;a,b)
 = sum_{t∈Z} D_{S^t a}D_{S^t b}
          phi_N(S^t z,S^t z',S^t w).
```

The quantum psi_N is uniformly Holder of every fixed exponent <1.2/H, e.g. alpha=1/2, by the weighted Wiener tree estimates §74.1, with norm <=C tau. Each rectangle is bounded by the smaller of the two single-shift Holder defects; the stable shift contracts as t->+infty, unstable as t->-infty. Hence this series converges absolutely and uniformly for z,z',w and bounded a,b, with a uniform modulus of continuity on compact parameter sets.

Let c_{k,N}=psi_N Fourier coefficient at integer k, and

```
C_{k,N}=sum_{t∈Z} c_{R^t k,N}, k≠0.
```

The orbit sum is absolutely summable because the orbit of a nonzero integer frequency has no repetitions and psi_N has absolutely summable Fourier series. It is constant along R-orbits. The exact w-Fourier coefficient of U_N is

```
hat U_N(k)=
 (e(k·a)-1)(e(k·b)-1)
 [ C_(k,N) (e(k·z)-e(k·z'))
   + C_(-k,N) (e(-k·z)-e(-k·z')) ].                         (2.1)
```

Indeed for each time t a contribution at w harmonic k comes from r=R^-t k in the plus argument or -r in the minus argument; its z phase is exactly e(±k·z) and both rectangle multipliers depend on k alone. Absolute uniform convergence allows taking the Fourier coefficient termwise. Thus the full long-range quantum corrections change only the fixed orbit coefficient C, with no derivative loss at z=z'. This is much stronger than a pointwise small error in the original nonlinear action.

## 3. Uniform robust native coefficient separation

From the exact tree expansion (73.2), the first vertex term differs from tau g(Zx), Z=diag(-1,1), by at most 10^6 tau/N in Wiener norm (the diagonal q infinity is bounded by 10^5, |e^{i eta q}-1|<=|eta q|, coefficient sum <10). The r>=2 terms are bounded in total by 10^10 tau², from (73.4) without m: use count r^(r-2), r!>= (r/e)^r, and geometric ratio <= e·10^8 tau. Taking real parts preserves this bound. Hence

```
||psi_N-tau g(Z·)||_W <= 10^6 tau/N + 10^10 tau².           (3.1)
```

For k in a fixed isolated R-orbit of a literal Fourier anchor, the normalized coefficient C_(k,N)/tau is within 10^6/N+10^10 tau of the leading literal Fourier coefficient. In particular this error remains tiny relative to the explicit separation below at literal tau=10^-80 for all sufficiently large N (e.g. N>=10^30).

### 3.1 Six anchor modes, two fixed clock positions

In the ordinary symbol g (mandatory mixed half-shift), the coefficients at modes

```
ell∈{(1,0),(2,0),(7,0),(0,1),(6,1),(7,1)}
```

are respectively

```
.05-.005i, -.0025i, .45, e^{-i alpha0}/200,
 -e^{-i alpha0}/800, e^{-i alpha0}/400,
 e^{i alpha0}=(-3+4i)/5.
```

Each of these six modes is alone in its R-orbit among the literal symbol support (|l|<=1). For pure q modes the nonzero second coordinate after one step on either side has absolute value >=4, increasing thereafter. For ell=(0,1) it is ±? in fact 3 in each direction and then increases (recurrence l_(t+2)=6l_(t+1)-l_t). For (6,1),(7,1) the first forward second coordinate is 27,31 and the first backward -21,-25 respectively, with outward absolute magnitudes strictly increasing by the recurrence. These orbits are distinct, and the same is true after Z since ZRZ=R^-1 and the transformed Fourier support is Z times the original.

Define finite k-list K={R^j Z ell: ell as above, j=0,1}. Then the leading feature C_(k,N)e(kz)+C_(-k,N)e(-kz), divided by tau, is exactly the corresponding real anchor function f_ell(y)=2Re(g_hat(ell)e(ell·y)) at y=Zz and times y and S^-1 y. We prove that the six real functions at these two times form a quantitatively bi-Lipschitz embedding of the torus (lower bound sufficient).

Let E be the maximum difference between these features for y=(q,p) and y'=(q',p') over both times. The three q-only anchor functions distinguish q with

```
E>=10^-4 |sin(pi(q'-q))| >= 2·10^-4 |q'-q|_T.              (3.2)
```

For details, in radian angles theta,theta', choose shortest angular difference and its half D=(theta-theta')/2∈[-pi/2,pi/2], mean A=(theta+theta')/2. The first feature is R_1 cos(theta-beta) with R_1=sqrt(.1²+.01²)>.1, beta=atan(.1). The second is .005 sin(2theta), the third .9 cos(7theta). If |sin(A-beta)|>=.01 the first difference lower bound is .002|sin D|. Otherwise A is within .011 of beta modulo pi, so |cos 2A|>.97. If |cos D|>=.01 the second difference is >=4·.005·.97·.01|sin D|. Otherwise D is within .011 of ±pi/2, so |sin 7D|>.99 and |sin 7A|>.57. The third difference has magnitude >1 and hence exceeds the required lower bound. This proves (3.2) with ample margin.

Consequently at both times t=0,1 the shortest q difference is <=5000 E. Suppose E<10^-12 (if not, the final lower Lipschitz bound is immediate since torus distances <=1). In the S^-1 recurrence q_1=3q-4p, the p difference is within 5000E of a quarter delta_0=k/4 mod1. If delta_0=0, the full torus distance is <=5000E, as desired. Otherwise at the second time the p difference is within 25000E of 3delta_0 mod1, also a nonzero quarter.

At each time use the three mixed functions 2 a_l cos(2pi(l q+p)-alpha0), l=0,6,7, where |a_l|>=1/800. Their difference at y,y' differs from the exact p-quarter-shift response by <4000E: the phase argument changes at most 2pi(7·5000+25000)E and derivative magnitude <=2|a_l|<=.01. Thus the exact p-quarter-shift response is bounded in absolute value by 4001E. Its formula is -4 a_l sin(pi delta_t) sin(2pi(lq_t+p_t)+pi delta_t-alpha0), with |sin(pi delta_t)|>=sqrt2/2. It follows for all three l that the final sine is at most 2·10^6 E in modulus. Comparing l=6 and l=7 gives |sin(2pi q_t)|<=4·10^6 E, hence q_t within 10^6 E of a member of (1/2)Z mod1, at both times. Again q_1=3q-4p implies p within 10^6 E of (1/8)Z. At t=0, l=0, p+delta_0/2 is accordingly within 10^6 E of (1/8)Z. But for any integer j,

```
|sin(pi j/4-alpha0)| >= 1/(5 sqrt2) >.14,
```

by the actual rational sine/cosine (-3/5,4/5). This contradicts the preceding 2·10^6E bound, even after the 2pi·10^6 E perturbation. Thus the nonzero quarter is impossible. The finite feature map therefore has a global lower Lipschitz bound

```
E >= 10^-12 dist_infty(y,y') .
```

### 3.2 Survives genuine quantum corrections down to arbitrarily small separation

The difference of each actual normalized feature from its leading feature is a two-frequency polynomial at the fixed k. Its Lipschitz norm is bounded by C |k|(10^6/N+10^10 tau); all K frequencies have bounded size (here <100). For sufficiently large N this is much less than 10^-12, and the literal tau error is itself <10^-60 with all these constants. Hence, subtracting feature differences, not pointwise sup norms,

```
max_{k∈K}|C_k(e(kz)-e(kz'))+C_-k(e(-kz)-e(-kz'))|
    >= c tau dist_infty(z,z'),                              (3.3)
```

c=5·10^-13 permissible with conventional torus metric. This is valid for arbitrarily close z,z'; there is no O(tau²) constant error swallowing the microscopic regime.

Choose fixed nonzero stable a and unstable b of sufficiently small lengths, e.g. ||a||,||b||<1/(100 max_K|k|). No nonzero integer k is orthogonal to either irrational eigenline, so all factors |e(k·a)-1|,|e(k·b)-1| are strictly positive. Minimize their products over the finite K to obtain a positive fixed constant. By (2.1), (3.3) and Parseval,

```
||U_N(z,z',·;a,b)||_infty >= ||one Fourier coefficient|| >= c_* tau dist(z,z'),
||U_N(z,z',·;a,b)||_2 >= c_* tau dist(z,z').                  (3.4)
```

Here all constants independent of N, center labels and h. This is actual separation-sensitive temporal nonintegrability of the anti-drive pair phase; only z=z' gives the identically vanishing rectangle in this finite-anchor test. It is not a generic-potential assumption.

## 4. Realization on exact anti-periodic root shifts

This addresses the principal problem of changing a real orbit coordinate independently and leaving exact closure. Let h~N. We approximate the fixed stable a and unstable b by actual anti-periodic shifts a_h,b_h in G_h^- using two different balanced lifts.

For any real vector v, the lattice (S^h+I)^-1 Z² approximates it by choosing an integer round in the basis (S^h+I)^-1 S^j: since S^j is an integral unimodular matrix, this is the same lattice. Its expanding-axis scale is O(lambda^{j-h}), contracting-axis scale O(lambda^{-j}). Rounding each coordinate before applying this basis yields an error with these corresponding components. For the stable a choose j=floor(h/3), and for the unstable b choose j=floor(2h/3). Thus

```
|P_u(a_h-a)|<=C lambda^{-2h/3}, |P_s(a_h-a)|<=C lambda^{-h/3},
|P_u(b_h-b)|<=C lambda^{-h/3},  |P_s(b_h-b)|<=C lambda^{-2h/3}. 
```

The same holds if a,b are scaled independently by any parameters in [0,1], with uniform constants.

For z,z' in the same affine G_h^+ coset, and w in the compatible affine G_h^- coset as in §1, define the genuinely periodic half-phase rectangle

```
U_{N,h}^{per}(z,z',w;a_h,b_h)
  =sum_{-floor(h/2)<=t<h-floor(h/2)}
     D_{S^t a_h}D_{S^t b_h} phi_N(S^t z,S^t z',S^t w).
```

This is the exact mixed phase change within the same anti-periodic difference fiber. The summand has period h because the center and anti arguments interchange modulo lattice after h, as in §1, and both homogeneous anti shifts flip sign. Thus it is exactly the mixed rectangle of the original h-time phase sum, not a local replacement that violates closure.

For |t|<=h/4 the actual perturbations a_h,b_h propagated by S^t differ from a,b by O(lambda^-h/12). The uniform Holder psi_N control makes the corresponding rectangle error O(tau lambda^-alpha h/12). For h/4<t<=h/2, the stable approximant a_h itself after S^t is bounded by C(lambda^-h/4+lambda^-h/6), because its unstable error was O(lambda^-2h/3). Thus the entire mixed rectangle is exponentially small, independently of b_h and of the centers. For -h/2<=t<-h/4 the same argument uses b_h instead. The omitted infinite rectangle tails also decay by the exact contracting leaf. Consequently

```
sup_{z,z',w} |U_{N,h}^{per}-U_N(z,z',w;a,b)| <= C tau h e^{-c h}.   (4.1)
```

This holds uniformly along all literal affine anti-root fibers and for all bounded scale choices for a,b. The factor N multiplying the scalar phase does not affect the exponential error at h~N. Bare chi character cancellation in this exact anti-root rectangle was noted in §1.

Finally the anti-root lattice has covering radius O(lambda^-h/2) by the same basis with j=floor(h/2), and uniform coset weights furnish a Riemann grid with cells of comparable diameter (use these balanced parallelogram cells modulo the torus). The uniform Holder continuity in w of the infinite temporal rectangle follows, for example, by splitting its time sum at a cutoff proportional to log(1/dist(w,w')) and using growth of S^t on the finite central part and exponential temporal tails. This yields some uniform positive Holder exponent. Therefore the discrete average of |U_N|² over any compatible affine G_h^- coset differs from Haar integral by O(tau² e^-c'h). By (3.4) and (4.1),

```
E_{w∈w_0+G_h^-} |U_{N,h}^{per}(z,z',w)|²
    >= c_*² tau² dist(z,z')² - C tau² h e^-c'h.               (4.2)
```

In particular on all polynomially separated center pairs the exact discrete temporal distance has a nonzero uniform linear-scale lower bound. If N tau dist(z,z') grows beyond a sufficiently large fixed constant, choose a w (by (3.4), or the discrete approximation), vary continuously one rectangle displacement a from 0 to a (U is continuous and vanishes at 0), and obtain a real temporal phase N U equal to ±pi by the intermediate value theorem. Approximate that chosen displacement by the allowed anti-root shift as above, incurring exponentially small phase error. Thus the actual phase product around a permitted rectangle differs from one by nearly two. This does not rely on treating symbols in non-neighboring orbit segments as independent points.

## 5. What this gives and what remains

This is a nonlocal, exact all-time quantum phase nonintegrability estimate with the correct center-separation scale N tau dist. It isolates the diagonal/near-coincidence sector dist=O((N tau)^-1), where no fixed order-one rectangle phase mismatch is asserted, and keeps rather than discards exact bare character and periodic constraints. In the complementary regime it rules out exact phase cohomology that would make every anti-drive rectangle trivial.

It is not a pressure-normalized Dolgopyat **operator norm** gap: existence of a rectangle phase difference and even the L² temporal distance bound do not themselves estimate the conditional probability of observing many such rectangles with near-equal weights under the actual long-range transfer. One must still build that quantitative conditional-block contraction accounting for swap/center resonances, and prove its rate sufficient for Heisenberg clocks. In particular a generic absolute decay estimate for all distinct primitive pairs would contradict the required -4/3; nothing here asserts it. The precise new input is a native discrimination estimate on the allowed fiber, stable all the way to polynomially small center separations, with the quantum and exact periodic effects retained.
