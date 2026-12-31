# Gauge-free rank-one generator stationarity disintegrates by ergodic-component intensity

Assume a realizable stationary rooted law mu (possibly nonergodic or losing intensity) obeys J(F;mu)=0 for all finite positive determinant-ratio product probes of the gauge-free cot generator. Let Lambda be its random ergodic-component intensity. Then for Law(Lambda)-almost every lambda, the conditional point law mu_lambda satisfies the same generator stationarity for a countable determining probe family (and hence all strictly admissible fixed probes by local continuity). This conditions only on the scalar invariant density, not on the full ergodic component tag. It does not assert individual component stationarity among components sharing the same lambda, nor native stationarity. Coupled with the ergodic implication it separates the obstruction at the correct invariant-density level.

## 1. Broad positive ratio and its negligible integrated jump

In the line notation fix a>0, take F_H=exp[- integral_{H-a}^{H+a} X_h dh] for H>=2a+1, the normalized positive one-ratio at fixed center and contrast a. The broad Cauchy component averaging theorem gives X_h->Lambda in L1 as h->infty for the stationary finite-intensity law; thus F_H->exp(-2a Lambda) in probability and Lp for every finite p, by positivity and boundedness. This is valid for lost input intensity and arbitrary lambda distribution with finite mean.

For the same iid exponential marks used for the reflection, use b_h=Re H_v(h), and centered field Z_h. The difference between the two probe fields satisfies |Z_{H-a}-Z_{H+a}|<=C(a/H)b_{H+a}: for each positive Cauchy summand its analytic height derivative has magnitude <= its real part divided by height, and positive kernels are uniformly comparable over [H-a,H+a]. Gauge subtraction cancels in the difference. This estimate concerns line probes; finite circular heights at fixed H have the same usual derivative comparison. Put δ=Z_C-Z_A, b=b_A>0, write u−Re Z_A=y after translating the level. Then

  P_Z(u)-1 = [-2 Re(δ)y + |δ|² + 2b Im(δ)]/(y²+b²).

The exact scalar PV integral gives B_{F_H}=pi F_H[2 Im(δ)+|δ|²/b], where B_f=PV integral Δf dz as before. Thus

 |B_{F_H}| <= C(a/H) F_H b.                                          (1)

Squared ordinary integration of the same numerator yields

 Q_{F_H}:=integral |ΔF_H|² dz <= C (a/H)² F_H² b.                    (2)

Indeed the first numerator coefficient has magnitude <=C(a/H)b and the constant coefficient <=C(a/H)b². The cross odd integral vanishes, and integral y²/(y²+b²)² = pi/(2b), integral 1/(y²+b²)² = pi/(2b³). The shift from actual or canonical gauge is immaterial for PV or absolute square. In the vacuum component all variables and jumps vanish (continuous extension). The conditional marked b satisfies E b|xi = X_{H+a}, and its second moment <=2 X_{H+a}² by weighted Jensen and exponential moments. Moreover F_H<=exp(-c a X_{H+a}) by the same uniform kernel comparability. Hence (1)-(2) imply

             E|B_{F_H}|²=O_a(H^-2),    E Q_{F_H}=O_a(H^-2).            (3)

No local count second moment or absolute Hilbert field control is assumed.

## 2. Condition stationarity on Lambda via the generator product rule

No intrinsic absolute Hilbert field is needed here. Use the same marked input and one common reference gauge for the union of probes of f and F_H. Their rational positive ratio update factors then multiply exactly; hence the product increment identity holds algebraically as a function of one common real level coordinate. Integrating the two linear terms can translate to each factor's own gauge by exact PV translation invariance, and the ordinary squared jump/cross integrals are translation invariant with the common shift. In the vacuum all increments are zero. The ordinary cross integral is absolutely integrable by Cauchy-Schwarz, with each Q finite in mean by the prior relative damping estimate. This proves the product identity directly for the limiting gauge-free formula, without assigning a physical fixed-level transition to an input that loses density.

Assumption gives J(F_H f;mu)=0 for each fixed H. Expand the pointwise product increment Δ(F_H f)=F_H Δf+f ΔF_H+ΔF_H Δf, integrate in z, and average:

 0=E F_H B_f + E f B_{F_H} + E integral ΔF_H Δf dz.

The last two terms tend to zero by (3), bounded f, and Cauchy-Schwarz on the squared jump integrals (E Q_f<infty). The first tends to E exp(-2a Lambda) B_f, because |B_f|² has bounded expectation by the earlier gauge-free L² estimate, and F_H converges boundedly in L². Thus for every a>0,

                        E exp(-2a Lambda) B_f=0.                      (4)

The finite signed measure on lambda induced by B_f and the density tag has zero Laplace transforms and hence vanishes. Conditional expectation therefore gives E[B_f|Lambda]=0 a.s. Since the conditional configuration law is stationary and finite-intensity for a.e. lambda, the gauge-free generator formula identifies this conditional quantity with J(f;mu_lambda). Any possible lambda>1 conditional law need not be directly realizable at unit finite density: use the same exact line formula and its spatial scaling to the unit-density conditional law. For a countable determining family of f, intersect all full-probability sets. The generator is continuous in the probe parameters within compact strictly interior positive configurations by the rational field continuity, damping, and uniform integrable tail from the original J proof; hence the identity extends to the fixed admissible positive-product parameters. This proves the claimed conditioning.

Important scope: this only deconvolves the component-intensity distribution. It does not prove that mu_lambda is ergodic, nor that all different stationary ergodic components of the same lambda are individually invariant. The long spatial square implication of the separate source applies when an ergodic law is given. Native failure/success of J-stationarity remains unknown.
