# Gamma Function

Chapter 9

Gamma Function

261

9.1 Deﬁnition

We have already introduced this function back in chapter 1 (See (1.7)). This special function is a very powerful tool in evaluating many integrals and series, and is perhaps one of the most applicable special functions in both mathematics and the mathematical sciences.

Figure 9.1: Graph of y = Γ(x)

9.2 Special Values

Figure 9.2: Graph of the log-gamma function, y = ln Γ(x), which arises in various problems in mathematical analysis

Γ (1) = 0! = 1

Γ 1 2 = √π

Γ −1 2 = −2√π

Γ 1 3 ≈2.678 938 534 707 747 6337

Γ 1 4 ≈3.625 609 908 221 908 3119

9.3 Properties and Representations

In the properties and representations section, we will derive several identities and equations relating to the special function considered in the chapter. Let us get started with our ﬁrst!

Theorem

An interesting equation due to Gauss:

Γ(z) = lim n→∞ nz z n Y

k=1 k z + k (9.1)

Proof. Denote

In = Z n

0 tz−1 1 −t n n dt

Applying IBP with u = 1 −t n n , dv = tz−1dt gives

In = " tz z 1 −t n n#n

0 | | {z | } =0 + n nz Z n

0 tz 1 −t n n−1 dt

= n nz Z n

0 tz 1 −t n n−1 dt

Applying IBP successively with u = 1 −t n n−k , dv = tz+k−1dt for k = 1, 2, 3 · · · , n −1 gives the formula

In = n nz · n −1 n(z + 1) · · · 1 n(z + n −1) Z n

0 tz+n−1dt

= n nz · n −1 n(z + 1) · · · 1 n(z + n −1) · nn+z n + z

Note that there are n multiples of n in the denominator. We can easily express the above expression as a ﬁnite product:

In = nz z n Y

k=1 k z + k

Since

lim n→∞In = lim n→∞ Z n

0 tz−1 1 −t n n dt

And

e−t = lim n→∞ 1 −t n n

We can write:

lim n→∞In = Z ∞

0 tz−1e−tdt = Γ(z)

Where the interchange of the limit and integral is justiﬁed by the dominated convergence theorem. Thus,

Γ(z) = lim n→∞ nz z n Y

k=1 k z + k

Theorem

Another inﬁnite product expression for the gamma function is given by Weierstrass:

Γ(z) = e−γz z ∞ Y

k=1 1 + z k −1 ez/k (9.2)

Proof. Consider the result from (9.1):

Γ(z) = lim n→∞ nz z n Y

k=1 k z + k

We can rewrite this as

Γ(z) = lim n→∞ 1 z exp zHn −zHn + z ln(n) n Y

k=1 k z + k

Since lim n→∞−ln n + Hn = γ

We can express our product as

Γ(z) = lim n→∞ 1 z exp (zHn −zγ) n Y

k=1 k z + k

= lim n→∞ 1 z exp (zHn −zγ) n Y

k=1 1 1 + z k

= lim n→∞ e−γz z exp (zHn) n Y

k=1 1 1 + z k

Notice that

exp (zHn) = exp  z n X

k=1 1 k 



= e z | 1 · e | z | 2 · · · e | z n

= n Y

k=1 e z k

Thus,

Γ(z) = lim n→∞ e−γz z n Y

k=1 e z k n Y

k=1 1 1 + z k

= lim n→∞ e−γz z n Y

k=1 e z k 1 + z k

Taking the limit as n →∞,

Γ(z) = e−γz z ∞ Y

k=1 1 + z k −1 ez/k

Theorem

The well-known Euler’s reﬂection formula is given by

Γ(z)Γ(1 −z) = π csc πz (9.3)

This equation has been used multiple times throughout the book, so why not prove it!

Proof. Consider equation (9.1):

Γ(z) = lim n→∞ nz z n Y

k=1 k z + k (9.4)

The substitution z →−z gives

Γ(−z) = lim n→∞ 1 z · nz n Y

k=1 k z −k (9.5)

We can then multiply (9.4) and (9.5) to get

Γ(z)Γ(−z) = lim n→∞ 1 z2 n Y

k=1 k2 z2 −k2

= lim n→∞ 1 z2 n Y

k=1 1 z2 k2 −1 (9.6)

Lemma. We can express sin πx as

sin πx = πx ∞ Y

k=1 1 −x2 k2 ! (9.7)

Proof. (9.7) was used by Euler to prove the famous result that

ζ(2) = ∞ X n=1 1 n2 = π2 6

The problem of evaluating the above sum is widely known as the Basel problem. The problem was originally posed by Pietro Mengoli in 1650, and gained notoriety after many famous mathematicians failed to attack it, notably the Bernoulli family1. In this proof, we

1Ayoub, Raymond (1974). Euler and the zeta function. Amer. Math. Monthly. 81: 1067–86. doi:10.2307/2319041.

will present the heuristic approach Euler took, which was only justiﬁed 100 years later by Weierstrass.

In his well-known solution of the Basel problem, Euler argued heuristically that one can express sin x x as a polynomial of inﬁnite degree based on its roots, similar to how one can factorize a ﬁnite polynomial. In doing so, Euler gave

sin x x = (x + π)(x −π)(x + 2π)(x −2π) · · ·

= (x2 −π2)(x2 −4π2)(x2 −9π2) · · ·

= A 1 −x2 π2 ! 1 −x2 4π2 ! 1 −x2 9π2 ! · · ·

Where A is a constant. Since

lim x→0 sin x x = 1

It is easy to see that A = 1. This approach was shown to be valid much later by Weierstrass through the Weierstrass factorization theorem.

Theorem

The Weierstrass factorization theorem asserts that every complex-valued function that is diﬀerentiable at all ﬁnite points over the whole complex plane can be represented as a product involving its zeroes. It can be seen as an extension of the fundamental theorem of algebra to complex functions.

Continuing our proof,

sin x x = ∞ Y

k=1 1 − x2 (kπ)2 ! (9.8)

Substituting x →πx gives

sin πx πx = ∞ Y

k=1 1 −x2 k2 !

∴sin πx = πx ∞ Y

k=1 1 −x2 k2 !

Now, back to our original proof. Notice that we can write (9.6) as

Γ(z)Γ(−z) = lim n→∞ 1 z2 n Y

k=1 z2 k2 −1 !−1

= −1 z2 πz sin πz

= − π z sin πz

Thus,

Γ(z)(−zΓ(−z)) = π sin πz

=⇒Γ(z)Γ(1 −z) = π csc πz

9.4 Some Problems

Let us begin with a very common integral.

Example 1: Evaluate Z ∞

0 e−xndx for n > 0.

Figure 9.3: The graph of the very famous y = e−x2 (Gaussian integral)

We can substitute u = xn, dx = u 1−n n n du to get

I = 1 n Z ∞

0 e−uu | n−1du | 1

Using the integral deﬁnition of the Gamma function gives

I = 1 nΓ 1 n Since xΓ(x) = Γ(x + 1) we have

I = Γ n + 1 n (9.9)

Sure does seem like these special functions make a lot of things easier! Let us transition into another well-known integral.

Example 2: Evaluate Z α+1

α ln Γ(x) dx

Solution

Deﬁne a function

f(α) = Z α+1

α ln Γ(x) dx

Taking the derivative,

f′(α) = ln Γ(α + 1) −ln Γ(α)

= ln Γ(α + 1) Γ(α)

f′(α) = ln α

Where in the last step we used the deﬁnition of the gamma function. Thus,

f(α) = Z ln α dα

= α ln α −α + C

The case when α = 0 was evaluated back in chapter 2 (See (2.4)). This gives us the initial condition required to ﬁnd the value of C.

=⇒C = ln √ 2π Z α+1

α ln Γ(x) dx = α ln α −α + ln √ 2π (9.10)

This formula is named after the Swiss mathematician Joseph Ludwig Raabe (Raabe’s formula), who derived it in 18402.

Example 3: Evaluate Z 1

0 Γ 1 + x 2 Γ 1 −x 2 dx

Figure 9.4: Graph of y = Γ 1 + x 2 Γ 1 −x 2

Solution

By deﬁnition, xΓ(x) = Γ(x + 1),

2J. L. Raabe, Angenäherte Bestimmung der Factorenfolge 1·2·3·4·5 . . . n = Γ(1+n) = R xne−xdx, wenn n eine sehr grosse Zahl ist, J. Reine Angew. Math. 25 (1840), 146-159.

I = 1 2 Z 1

0 xΓ x 2 Γ 1 −x 2 dx

We can now apply Euler’s reﬂection formula

Γ(z)Γ(1 −z) = π sin (πz)

To get I = 1 2 Z 1

0 πx sin πx 2 dx

Substituting u = πx 2 ,

I = 2 π Z π 2

0 u sin udu

Now, consider the double angle formula for sin x:

sin 2x = 2 sin x cos x

Then,

sin x = 2 sin x 2 cos x 2

And

I = Z π 2

0 x sin xdx = Z π 2

0 x 2 sin x 2 cos x 2 dx

= Z π 2

0 x 2 tan x 2 cos2 x 2 dx

Substituting x = 2 arctan u, dx = 2 1+u2 du,

I = Z 1

0 2 arctan u u du

Using the power series of arctan u,

I = 2 Z 1

0 ∞ X n=0 (−1)n 2n + 1u2ndu

By the dominated convergence theorem we can interchange the summation and integration and integrate to obtain

I = 2 ∞ X n=0 (−1)n (2n + 1)2

Which is equal to 2G by deﬁnition (See (7.1)).

∴I = 4G π

9.5 Exercise Problems

1. Prove that xΓ(x) = Γ(x + 1) using the integral deﬁnition of the gamma function.

2. Find Z 1

0 cos2(πx) ln Γ(x) dx

3. Show that Γ(n) = Z 1

0 ln 1 x !n−1 dx

4. Evaluate Z ∞

0 x5(e3x −ex) (ex −1)4 dx

5. Find Z ∞

0 x3e−2x sin x dx (Hint: Use diﬀerentiation under the

integral sign).

6.

Challenge Problem

Evaluate Z 1

0 ln Γ(x) 2 dx

Hint: Use the Fourier series of ln Γ(x) ,

ln Γ(x) −ln √ 2π

=  1 π ∞ X n=2 ln n sin(2πnx) n  + (γ + ln 2π)(1 −2x) 2

−1 2 ln|2 sin(πx)|
