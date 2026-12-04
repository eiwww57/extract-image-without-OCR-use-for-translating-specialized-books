# Appendix B

Appendix B

Any introductory two-semester calculus course sequence is bound to investigate Taylor series. However, this appendix shall serve as a quick review.

The Taylor series of some function, f(x), is its representation as an inﬁnite sum of terms. These terms are calculated from the values of the derivatives of f(x) at a single point. We can present a more formal deﬁnition below:

Deﬁnition

Let f(x) be an inﬁnitely diﬀerentiable complex-valued function at x = α. Its Taylor series is then given by the inﬁnite power series:

f(x) = f(α) + f′(α) 1! (x −α) + f′′(α) 2! (x −α)2

+ f′′′(α) 3! (x −α)3 + · · ·

Or, using summation notation,

∞ X n=0 f(n)(α) n! (x −α)n

421

Where f(n) denotes the nth derivative of f. Some Taylor series include:

Exponential Function

ex = ∞ X n=0 xn n!

Which converges for all x ∈C

Logarithmic Function

ln(1 −x) = − ∞ X n=1 xn | n = −x −x2 | 2 −x3 3 −· · · ,

ln(1 + x) = ∞ X n=1 (−1)n−1xn n = x −x2 2 + x3 3 −· · · .

Which always converge for |x| < 1. It is worth noting that the series representations of ln(1 −x) and ln(1 + x) converge at x = −1 and x = 1, respectively.

Trigonometric Functions

sin x = ∞ X n=0 (−1)n (2n + 1)!x2n+1 = x −x3 3! + x5 5! −· · ·

cos x = ∞ X n=0 (−1)n (2n)! x2n = 1 −x2 2! + x4 4! −· · ·

tan x = ∞ X n=1 B2n(−4)n (1 −4n) (2n)! x2n−1 = x + x3 3 + 2x5 15 + · · ·

arcsin x = ∞ X n=0 (2n)! 4n(n! )2(2n + 1)x2n+1 = x + x3 6 + 3x5 40 + · · · arccos x = π 2 −arcsin x = π 2 − ∞ X n=0 (2n)! 4n(n! )2(2n + 1)x2n+1 = π | 2 −x −x3 | 6 −3x5 40 −· · ·

arctan x = ∞ X n=0 (−1)n 2n + 1x2n+1 = x −x3 3 + x5 5 −· · ·

Where Bn denotes the nth Bernoulli number, see (4.4) for more.

Hyperbolic Trigonometric Functions

sinh x = ∞ X n=0 x2n+1 (2n + 1)! = x + x3 3! + x5 5! + · · ·

cosh x = ∞ X n=0 x2n (2n)! = 1 + x2 2! + x4 4! + · · ·

tanh x = ∞ X n=1 B2n4n (4n −1) (2n)! x2n−1 = x −x3 | 3 + 2x5 | 15 −17x7 315 + · · ·

sinh−1 x = ∞ X n=0 (−1)n(2n)! 4n(n! )2(2n + 1)x2n+1 = x −x3 6 + 3x5 40 + · · ·

tanh−1 x = ∞ X n=0 x2n+1 2n + 1 = x + x3 3 + x5 5 + · · ·

Again, Bn denotes the nth Bernoulli number.

Binomial Series

(1 + x)α = ∞ X n=0 α n xn

Where α n denotes the generalized binomial coeﬃcient,

α n = n Y

k=1 α −k + 1 k = α(α −1) · · · (α −n + 1) n!

Notice that when α ∈Z−, this series is equivalent to the series for

1 1 + x , 1 (1 + x)2 , 1 (1 + x)3 , · · ·

To derive many of the above series, one needs to employ the technique of interchanging summation and integration. A nice challenge would be trying to derive all the series listed above. Give it a try!
