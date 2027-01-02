# Rendering-only clarification for f405dd41

In displayed equation (4), the comma after the two-block exponential is a product separator. For typesetting use the explicit product

$$
 |c_X|^b=N^{-v}\cdot\exp[-qS_tg(X)-(b/2)S_tg(F^tX)]\cdot e^{-vu}\cdot|D_X|^b.
$$

No analytic estimate, sign, weight, result or prior original byte changes. The first-principles definition in §1 and both following bounds in §3 already use this multiplication; the tested Lean `tilt_identity` is the same additive log identity.
