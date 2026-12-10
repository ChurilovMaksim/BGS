# An explicit bounded-weight stencil for every return time

In the [arbitrary-time readout proof](marked_uniform_readout_and_rounding_barrier.md),
the fixed bump can be replaced by a specified triangular density.
This gives closed-form weights and a uniform bound without an
unspecified Fourier norm. Write \(\operatorname{sinc}(x)=\sin(x)/x\)
with \(\operatorname{sinc}(0)=1\), and set
\[
 a_j=(-1)^j\operatorname{sinc}(\pi j/25)^2
            \frac{\binom{2D}{D+j}}{\binom{2D}{D}},
       \qquad |j|\le D.
\]
These have \(a_0=1\) and \(\sum_j |a_j|<35\) for all \(D\).
Indeed the binomial quotient is at most one; bound the first eight
positive indices by one, and use
\(\sum_{j>8}j^{-2}\le 1/8\) for the rest. The proof of the moment
estimate needs only an integrable probability density supported
within distance \(1/25\) of \(1/2\), because it differentiates
the kernel, not the density. Here that density is the circular
translation by \(1/2\) of the convolution of two normalized
interval indicators on \([-1/50,1/50]\), whose displayed Fourier
coefficients follow by direct integration. Consequently the same
operator and trace readout bounds hold with these explicit weights.
This reconstructs a return from marked data and does not establish
a statistical law for those data.
