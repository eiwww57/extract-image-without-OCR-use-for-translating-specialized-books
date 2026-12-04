# Series and Integrals

Chapter 7

Series and Integrals

215

7.1 Introduction

In this chapter, we will apply both the standard integration techniques given in chapter 2 as well as the skills we developed with series in the last three chapters. This will serve as our introduction to advanced integrals, as most of these integrals are impossible or very hard to solve using the standard techniques of u−substitution, IBP, etc, alone. It will also allow us to have an easy transition to the much more involved chapters dealing with special functions!

7.2 Some Problems

As always, we will begin with an easy problem.

Example 1: Evaluate Z ∞

0 ln x 1 −x2 dx

Figure 7.1: Graph of y = ln x 1−x2

Solution Splitting the integral into two parts,

I = Z 1

0 ln x 1 −x2 dx + Z ∞

1 ln x 1 −x2 dx

Letting x = 1 u, dx = −1 u2 du in the underlined integral,

Z ∞

1 ln x 1 −x2 dx = − Z 0

1 ln 1 u

u2 1 −1 u2 du

= Z 1

0 ln u 1 −u2 du

Therefore,

I = 2 Z 1

0 ln x 1 −x2 dx

By the power series expansion of 1 1−x, we can write

I = 2 Z 1

0 ∞ X n=0 x2n ln x dx

= 2 ∞ X n=0 Z ∞

0 x2n ln x dx

Where we used the dominated convergence theorem in the last step. By IBP with u = ln x, dv = x2ndx, we have

I = ∞ X n=0 

 " x2n+1 ln x 2n + 1 #1

0 − 1 2n + 1 Z 1

0 x2ndx 



= − ∞ X n=0 1 (2n + 1)2

This series can be easily evaluated. Consider

ζ(2) = ∞ X n=1 1 n2

= ∞ X n=1 1 (2n)2 + ∞ X n=1 1 (2n −1)2

= 1 4 ∞ X n=1 1 n2 + ∞ X n=1 1 (2n −1)2

∴3 4ζ(2) = π2 8 = ∞ X n=1 1 (2n −1)2

We ﬁnally have

I = −2 × π2 8 = −π2 4

Example 2: Evaluate Z π 2

0 ln (cos x + sin x)dx

Solution

Recall that

sin(x + y) = sin x cos y + sin y cos x

Thus,

Figure 7.2: Graph of y = ln (cos x + sin x)

sin x + π 4 = cos π 4 sin x + sin π 4 cos x

= √ 2 2 (sin x + cos x)

=⇒sin x + cos x = √ 2 sin x + π 4

Hence,

I = Z π 2

0 ln √ 2 sin x + π 4 ! dx

Splitting the integral in half,

I = Z π 4

0 ln √ 2 sin x + π 4 ! dx

| | {z | } (1) + Z π 2

π 4 ln √ 2 sin x + π 4 ! dx

| | {z | } (2)

Applying our integral reﬂection identity to (1) and substituting x →x + π 4 in (2) gives

I = Z π 4

0 ln √ 2 sin π 2 −x ! dx + Z π 4

0 ln √ 2 sin x + π 2 ! dx

Notice that sin π 2 −x | = sin | x + π 2 = cos x.

=⇒I = 2 Z π 4

0 ln √ 2 cos x dx

= π ln 2 4 + 2 Z π 4

0 ln (cos x) dx

Now, deﬁne two integrals:

I1 = Z π 4

0 ln (cos x) dx

I2 = Z π 4

0 ln (sin x) dx

A creative strategy to crack our desired integral, I1, is to set up a system of linear equations with I1 and I2 being the variables. We will ﬁrst add I1 and I2

I1 + I2 = Z π 4

0 ln (cos x sin x) dx

= Z π 4

0 ln 1 2 sin 2x dx

= Z π 4

0 ln (sin 2x) dx − Z π 4

0 ln 2 dx

Notice that both integrands above are symmetric around x = π 4 on the interval 0, π 2 . Thus,

I1 + I2 = 1 2 "Z π 2

0 ln (sin 2x) dx − Z π 2

0 ln 2 dx #

The bracketed expression has been evaluated previously (See (2.2)). Therefore,

I1 + I2 = −π 2 ln 2

Moving on, we can compute the diﬀerence between I2 and I1,

I2 −I1 = Z π 4

0 ln (tan x) dx

Substituting u = tan x, dx = du 1+u2 then gives

I2 −I1 = Z 1

0 ln u 1 + u2 du

= Z 1

0 ∞ X n=0 (−1)nu2n ln u du

Where we applied the series expansion of 1 1+u2 in the last step. By the dominated convergence theorem, we can switch the order of summation and integration to obtain

I2 −I1 = ∞ X n=0 (−1)n Z 1

0 u2n ln u du

Using IBP,

I2 −I1 = − ∞ X n=0 (−1)n (2n + 1)2

= −G

Where G is Catalan’s constant.

Deﬁnition

Catalan’s constant, often denoted as G, is named after the French and Belgian mathematician Eugène Charles Catalan. It was originally found in the ﬁeld of combinatorics, but later found use in analysis and even topologya. It is mainly deﬁned as the inﬁnite series

G = ∞ X n=0 (−1)n (2n + 1)2 (7.1)

aAgol, Ian (2010). The minimal volume orientable hyperbolic 2- cusped 3-manifolds. Proceedings of the American Mathematical Society, 138 (10): 3723–3732, arXiv:0804.0043, doi:10.1090/S0002-9939-10- 10364-5, MR 2661571.

Open Problem

It is not known whether Catalan’s constant is irrational, let alone transcendentala. Proving the irrationality or transcendentality of this constant would be a major result.

aNesterenko, Yu. V. (January 2016). On Catalan’s constant. Proceedings of the Steklov Institute of Mathematics, 292 (1): 153–170, doi:10.1134/s0081543816010107.

To summarize, I1 + I2 = −π ln 2 2 I2 −I1 = −G

Therefore,

I1 = Z π 4

0 ln cos x dx = 1 2 G −π ln 2 2 (7.2)

I2 = Z π 4

0 ln sin x dx = −1 2 G + π ln 2 2 (7.3)

We ﬁnally have I = π ln 2 4 + 2I1

= G −π ln 2 4

Example 3: Deﬁne f(α) = Z α

0 ln x ln(α −x) dx. Find when the

minimum of f(α) occurs.

Solution

The substitution x = αu, dx = αdu transforms our integral into

f(α) = α Z 1

0 ln(αu) ln | α(1 −u) | du

= α Z 1

0 [ln α + ln(1 −u)][ln α + ln u] du

Expanding the integrand,

f(α) = α Z 1

0 ln2 α + ln α ln u + ln α ln(1 −u) + ln(1 −u) ln u du

Figure 7.3: Graph of y = f(α)

= α "Z 1

0 ln2 α du + Z 1

0 ln α ln u du

+ Z 1

0 ln α ln(1 −u)du + Z 1

0 ln u ln(1 −u) du

The ﬁrst three integrals are trivial to evaluate. For the last integral, consider the power series expansion of ln(1 −u):

ln(1 −u) = − ∞ X n=1 un n

∴I = Z 1

0 ln u ln(1 −u)du = − Z 1

0 ∞ X n=1 un ln u n

By the dominated convergence theorem, we can interchange summation and integration to get:

I = − ∞ X n=1 1 n Z 1

0 un ln u du

= ∞ X n=1 1 n(n + 1)2

Notice that we can break up this sum into:

I = − ∞ X n=1 1 n − 1 n + 1 − 1 (n + 1)2

= ∞ X n=1 1 n − 1 n + 1

| | {z | } Telescoping − ∞ X n=1 1 (n + 1)2

= 2 −π2 6

We then have,

f(α) = α " ln2 α + 2 −2 ln α −π2 6 #

Therefore,

f′(α) = ln2 α −π2 6 f′′(α) = 2 ln α α

It is now easy to see that the minimum is at α = e π √ 6 . Utilizing our expression for f(α) we can compute the minimum as:

f e π √ 6 = e π √ 6 " ln2 e π √ 6 | + 2 −2 ln | e π √ 6 −π2 6 #

= e π √ 6 " π2 6 + 2 −2π √ 6 −π2 6 #

= 2e π √ 6 1 −π √ 6 ≈−2.038

Example 4: Evaluate Z π 2

0 tan x ln sin x dx

Figure 7.4: Graph of y = tan x ln sin x

Solution

Consider rewriting the integral as:

I = Z π 2

0 sin x cos x ln sin xdx

= Z π 2

0 sin x cos x ln p 1 −cos2 x dx

Substituting u = cos x, du = −sin x dx gives

I = 1 2 Z 1

0 ln 1 −u2 u du

Now, using the power series expansion of ln(1 −x), we can write

ln 1 −u2 = − ∞ X n=1 u2n n

Therefore,

I = −1 2 Z 1

0 ∞ X n=1 u2n−1 n du

By the dominated convergence theorem, we can interchange summation and integration.

I = −1 2 ∞ X n=1 1 n Z 1

0 u2n−1du

= −1 2 ∞ X n=1 1 n " u2n 2n #1

0

= −1 4 ∞ X n=1 1 n2

We can plug in P∞ n=1 1 n2 = π2 6 in the above expression,

∴ Z π 2

0 tan x ln sin xdx = −π2 24

For a proof of P∞ n=1 n2 = π2 | 1 | 6 , see (12.2).

Example 5: Evaluate Z 1

0 ln x ln2(1 −x) x dx

Figure 7.5: Graph of y = ln x ln2(1−x) x

Solution

By (2.1) we can express our integral as

I = Z 1

0 ln(1 −x) ln2 x 1 −x dx

We can then use the generating function for the harmonic numbers, (6.9), to get

I = − Z 1

0 ∞ X n=1 Hnxn ln2 x dx

By the dominated convergence theorem, we can interchange summation and integration to obtain

I = − ∞ X n=1 Hn Z 1

0 xn ln2 xdx

Now, consider the integral

f(α) = Z 1

0 xαdx = 1 α + 1

For α > −1. Diﬀerentiating k times under the integral sign gives

Z 1

0 xα lnk xdx = (−1)kk! (α + 1)k+1

Then,

Z 1

0 xn ln2 x dx = (−1)2 · 2! (n + 1)3

And

I = −2 ∞ X n=1 Hn (n + 1)3

= −2 ∞ X n=1 1 (n + 1)3 Hn+1 − 1 n + 1

= 2 

 ∞ X n=1 1 (n + 1)4 − ∞ X n=1 Hn+1 (n + 1)3 



= 2 

 ∞ X n=1 1 n4 − ∞ X n=1 Hn n3 



∴I = 2ζ(4) −2 ∞ X n=1 Hn n3

We can plug in our result for the latter sum from (6.11).

=⇒I = 2ζ(4) −2 · π4 72

Using ζ(4) = π4 90 (See proof in (12.3)) we have:

Z 1

0 ln x ln2(1 −x) x dx = −π4 180

7.3 Exercise Problems

1) Evaluate Z 1

0 ln x ln(1 −x) dx

2) Find the value of Z ∞

0 sin2n+1 x x dx for n ∈N.

3) Evaluate Z 1

0 ln 1 + x 1 −x dx x √ 1 −x2

4) Find Z π/4

0 ln tan x dx

5) Evaluate Z ∞

0 ln2 tanh x dx

6) Find the value of Z 1

0 x ln2 x 1 −x4 dx

7) Evaluate lim n→∞ Z 1

0 xn −x2n 1 −x dx

8)

Challenge Problem

Evaluate

Z 1

−1 arctan x arcsin x dx

Hint: Use

arctan x = Z 1

0 x 1 + x2y2 dy
