# Evaluating Series

Chapter 6

Evaluating Series

191

6.1 Introduction

The most widely used series are the power series taught in introductory calculus courses. A classic example is:

1 1 −x = 1 + x + x2 + · · · = ∞ X n=0 xn (6.1)

Notice that this equation is equivalent to the inﬁnite geometric sum formula. We can do a lot with this series. Try substituting x →−x to get:

1 1 + x = 1 −x + x2 −x3 + · · · = ∞ X n=0 (−1)nxn (6.2)

We can diﬀerentiate both sides to obtain:

− 1 (1 + x)2 = −1 + 2x −3x2 + · · · = ∞ X n=0 n · (−1)nxn−1

We can also integrate! Integrating both sides of (6.1) gives

ln(1 −x) = − ∞ X n=0 xn+1 n + 1

Re-indexing,

ln(1 −x) = − ∞ X n=1 xn n (6.3)

We can also substitute x →−x in (6.3) to obtain:

ln(1 + x) = ∞ X n=1 (−1)n+1xn n (6.4)

It is vital to realize that these powerful tools have their limitations too. It is important to check whether these sums converge before proceeding and using them on a speciﬁed interval. For example (6.1), only converges for |x|< 1. Using (6.1) for x = 5, for example, would yield nonsensical results.

6.2 Some Problems

Example 1: Evaluate ∞ X n=1 n2 2n

Figure 6.1: Plot of the partial sums

Solution

The series converges by the ratio test. Using (6.1), we have:

x 1 −x = ∞ X n=1 xn

Diﬀerentiating both sides,

1 (1 −x)2 = ∞ X n=1 nxn−1

We can multiply both sides by x to get:

x (1 −x)2 = ∞ X n=1 nxn

We can diﬀerentiate and multiply by x again to get:

x + x2 (1 −x)3 = ∞ X n=1 n2xn

Notice that if x = 1 2, we get our desired sum! Therefore,

∞ X n=1 n2 2n = 1 | 2 + | 1 2 2

1 2 3

= 6

Example 2: Find the value of ∞ X n=1 1 2n · n2

Solution

Figure 6.2: Plot of the partial sums

Notice that we can express our desired sum as

S = ∞ X n=1 1 2n · n2

= ∞ X n=1 Z 1 2

0 xn−1 n dx

Using the dominated convergence theorem, we can switch the order of integration and summation to obtain

= Z 1 2

0 ∞ X n=1 xn−1 n dx

= − Z 1 2

0 ln(1 −x) x dx

Where in the last step we used the power series expansion for ln(1 −x). We can integrate by parts with u = ln(1 −x), dv = dx x to get

S = − ln x ln(1 −x) 1 2 0 + Z 1 2

0 ln x x −1dx

Since

ln(1 + x) = ∞ X n=0 (−1)nxn+1 n + 1

We can substitute x →x −1 to get:

ln x = ∞ X n=0 (−1)n(x −1)n+1 n + 1

Plugging that series into S,

S = −ln2 1 2 + Z 1 2

0 ∞ X n=0 (−1)n(x −1)n n + 1 dx

We can now use the dominated convergence theorem again,

S = −ln2 1 2 + ∞ X n=0 Z 1 2

0 (−1)n(x −1)n n + 1 dx

= −ln2 1 2 + ∞ X n=0 (−1)n n + 1 " (x −1)n+1 n + 1 # 1 2

0

= −ln2 1 2 − ∞ X n=0 1 2n+1(n + 1)2 + ∞ X n=0 1 (n + 1)2

Re-indexing both sums,

S = −ln2 1 2 − ∞ X n=1 1 2n · n2

| | {z | } =S + ∞ X n=1 1 n2

| {z } =ζ(2)

=⇒S = −ln2 1 2 −S + π2 6

Finally solving for S,

2S = −ln2 1 2 + π2 6 S = π2 12 −ln2 2 2

Example 3: Deﬁne f(n) = Z 1

0 ln(1 −xn) x dx. Evaluate ∞ X n=1 f(n) n

Figure 6.3: Plot of the partial sums

Solution

Consider the power series expansion of ln(1 −x), (6.3):

ln(1 −x) = − ∞ X

k=1 xk k

=⇒f(n) = − Z 1

0 P∞ k=1 (xn)k k x dx

= − Z 1

0 ∞ X

k=1 xnk−1 k dx

By the dominated convergence theorem, we can interchange summation and integration to obtain

f(n) = − ∞ X

k=1 Z 1

0 xnk−1 k dx

In evaluating the integral we obtain:

f(n) = − ∞ X

k=1 " xnk nk2 #1

0

= −1 n ∞ X

k=1 1 k2

= −ζ(2) n Plugging in the value of ζ(2),

∴ Z 1

0 ln(1 −xn) x dx = −π2 6n

We can now evaluate our desired series:

S = ∞ X n=1 f(n) n

= −π2 6 ∞ X n=1 1 n2 = −π4 36

Example 4: A crazy ant is standing on the origin. It begins by walking 1 unit in the +x direction and then turns 60◦counterclockwise and walks 1 2 units in that direction. The ant then turns another 60◦and walks 1 3 units in that direction. The ant keeps doing this endlessly. What is the ant’s ﬁnal position?

Figure 6.4: Visualization of the ant’s path

Solution

Instead of using the Cartesian coordinate system, we will use the polar coordinate system to make calculations easier. This allows us to express each move the ant makes in the form

1 n [cos θ + i sin θ]

Where 1 n denotes the distance travelled and θ denotes the angle at which the ant is travelling.

The ﬁnal position of the ant is simply the sum of the displacements. Denote the ﬁnal position as P,

P = 1 cos(0) + i sin(0) + 1 2 cos π 3 + i sin π 3 !

+1 3 cos 2π 3 + i sin 2π 3 ! + · · ·

Now seems like an opportune moment to use Euler’s formula! (See Appendix A for more.)

eix = cos x + i sin x

Applying this formula to P gives

P = ∞ X n=1 e i(n−1)π 3 n

This looks very similar to the power series expansion for ln(1 −x). In fact, the power series expansion of ln(1 −x) divided by x is

ln(1 −x) x = − ∞ X n=1 xn−1 n

In our desired sum, x = e iπ 3 , therefore,

P = − ln 1 −e iπ 3

e iπ 3

= iπ 3 1+i √ 3 2

Simplifying using the complex conjugate of the denominator gives

P = π 2 √ 3 + πi 6

We can translate our result to the Cartesian plane and determine that our ant friend will be at:

P = π 2 √ 3, π 6

A whole π 3 ≈1.05 units away!

Example 5: Evaluate ∞ X n=1 1 4n −1 −1 4n

Figure 6.5: Plot of the partial sums

Solution

Although this series might ﬁrst look like it is a telescoping one, it is not. One can easily see this by expanding the series,

S = 1 4 −1 −1 4 + 1 4 · 2 −1 − 1 4 · 2 + 1 4 · 3 −1 − 1 4 · 3 + · · ·

No terms cancel out. Therefore, we have to think of a diﬀerent approach. Consider:

1 4n −1 −1 4n = Z 1

0 x4n−2dx − Z 1

0 x4n−1dx

= Z 1

0 x4n−2 −x4n−1dx

Using the above equation, we can then write our series as a sum of integrals. We can then use the dominated convergence theorem to interchange the order of summation and integration and obtain a geometric series that is easy to evaluate. We begin with

S = ∞ X n=1 Z 1

0 x4n−2 + x4n−1dx

= Z 1

0 ∞ X n=1 x4n−2 −x4n−1dx

= Z 1

0 

 ∞ X n=1 x4n x2 − ∞ X n=1 x4n x  dx

Evaluating the series above,

S = Z 1

0 1 x2 · x4 1 −x4 −1 x · x4 1 −x4 dx

= Z 1

0 x2 1 −x4 − x3 1 −x4 dx

= Z 1

0 x2 (1 −x) 1 −x4 dx

Using

1 −x4 = (1 −x2)(1 + x2) = (1 −x)(1 + x + x2 + x3)

We can write

S = Z 1

0 x2 x3 + x2 + x + 1dx

Using the method of partial fractions,

S = 1 2 Z 1

0 x −1 x2 + 1 + 1 x + 1dx

= 1 2 ln|x + 1| 1 0 + 1 2 Z 1

0 x −1 x2 + 1dx

= ln 2 2 + 1 2 Z 1

0 x x2 + 1dx −1 2 Z 1

0 1 x2 + 1dx

Both integrals are easy to evaluate. Therefore,

S = ln 2 2 + ln 2 4 −π 8

= 3 ln 2 4 −π 8

6.2.1 Harmonic Numbers

Deﬁnition

Recall the harmonic numbers, usually denoted as Hn, from the deﬁnition of the Euler-Mascheroni constant (See note in (1.8)). They are deﬁned as the partial sum of the harmonic series:

Hn = n X

k=1 1 k (6.5)

Figure 6.6: Plot of the partial sums of the harmonic series, i.e. the harmonic numbers

We can try to deﬁne an integral form of the harmonic numbers. Notice that

Z 1

0 xk−1dx = 1 k

Therefore,

Hn = n X

k=1 Z 1

0 xk−1dx

Since we have a ﬁnite sum, we can safely interchange summation and integration to obtain

Hn = Z 1

0 n X

k=1 xk−1dx

We can apply the geometric sum formula here

Hn = Z 1

0 1 −xn 1 −x dx (6.6)

Indeed, this form is the well-known extension of the harmonic numbers to the complex plane other than the negative integers via analytic continuation.

Example 6: Prove that Hn = n ∞ X

k=1 1 k(n + k)

Note that for any integer n we have

lim x→∞Hx −Hn+x = 0

We can add Hn to both sides to obtain

Hn = lim x→∞Hx −(Hn+x −Hn)

Notice that Hn+x −Hn is simply the sum n+1 + | 1 | n+2 + · · · + | 1 | n+x. | 1

Therefore,

Hn = lim x→∞ x X

k=1 1 k − x X

k=1 1 n + k (6.7)

= lim x→∞ x X

k=1 1 k − 1 n + k

= lim x→∞ x X

k=1 n k(n + k)

∴Hn = n ∞ X

k=1 1 k(n + k) (6.8)

We can derive more identities about harmonic numbers.

Theorem

The generating function for the harmonic numbers is given by: ∞ X n=1 Hnxn = ln(1 −x) x −1 (6.9)

For any |x|< 1.

Proof. Consider the deﬁnition of the harmonic numbers:

Hn = Hn−1 + 1 n

∴Hn −Hn−1 = 1 n Multiplying both sides by xn,

Hnxn −Hn−1xn = xn n

Summing both sides from n = 1 to ∞,

∞ X n=1 Hnxn − ∞ X n=1 Hn−1xn = ∞ X n=1 xn n

Notice that the RHS is −ln(1 −x). Therefore,

∞ X n=1 Hnxn − ∞ X n=1 Hn−1xn = −ln(1 −x)

Factoring out an x from the second sum,

∞ X n=1 Hnxn −x ∞ X n=1 Hn−1xn−1 = −ln(1 −x)

Since H0 = 0,

∞ X n=1 Hnxn = ∞ X n=1 Hn−1xn−1

And,

(1 −x) ∞ X n=1 Hnxn = −ln(1 −x)

Therefore,

∞ X n=1 Hnxn = ln(1 −x) x −1

Example 7: Evaluate ∞ X n=1 Hn 2n(n + 1)

Figure 6.7: Plot of the partial sums

Solution

The series converges by the ratio test. Consider (6.9)

∞ X n=1 Hnxn = ln(1 −x) x −1

Integrating both sides from x = 0 to x = 1 2,

Z 1 2

0 ∞ X n=1 Hnxndx = Z 1 2

0 ln(1 −x) x −1 dx

We can now use the dominated convergence theorem to interchange summation and integration,

∞ X n=1 Z 1 2

0 Hnxndx = Z 1 2

0 ln(1 −x) x −1 dx

∞ X n=1 Hn " xn+1 n + 1 # 1 2

0 = Z 1 2

0 ln(1 −x) x −1 dx

∞ X n=1 Hn 2n+1(n + 1) = − Z 1 2

0 ln(1 −x) 1 −x dx

| | {z | } I (6.10)

For the integral on the RHS, consider IBP with u = ln(1 −x), dv = dx 1−x:

−I = Z 1 2

0 ln(1 −x) 1 −x dx = h ln2(1 −x) i 1 2 0 − Z 1 2

0 ln(1 −x) 1 −x dx

| | {z | } −I

Hence,

−2I = h ln2(1 −x) i 1 2 0

∴I = ln2 2 2

Plugging I back into (6.10) gives:

∞ X n=1 Hn 2n+1(n + 1) = ln2 2 2

∴ ∞ X n=1 Hn 2n(n + 1) = ln2 2

Example 8: Evaluate Sn = n X

k=1 (−1)kn k k

Figure 6.8: Plot of Sn values

Solution

Recall the statement of the binomial theorem:

(x + y)n = n X

k=0 n k xn−kyk

We therefore have

(1 −x)n = n X

k=0 n k (−x)k

∴ n X

k=1 n k (−x)k = (1 −x)n −1

Dividing by x then gives

n X

k=1 n k (−1)kxk−1 = (1 −x)n −1 x

Integrating both sides from x = 0 to x = 1,

Z 1

0 n X

k=1 n k (−1)kxk−1dx = Z 1

0 (1 −x)n −1 x dx

Since our sum on the LHS is a ﬁnite sum, we can safely interchange summation and integration

n X

k=1 (−1)k n k Z 1

0 xk−1dx = Z 1

0 (1 −x)n −1 x dx

n X

k=1 (−1)kn k k = Z 1

0 (1 −x)n −1 x dx

Using (2.1), we can write

n X

k=1 (−1)kn k k = Z 1

0 xn −1 1 −x dx

By (6.6), this is simply −Hn! We can then express our sum as

n X

k=1 (−1)kn k k = −Hn = − n X

k=1 1 k

This could also be a nice proof for the divergence of the harmonic series, as the series on the left diverges as n →∞.

Example 9: Evaluate ∞ X n=1 Hn n3

Solution

Consider the result in (6.8):

Hn = ∞ X

k=1 n k(k + n)

We can then express our sum as

S = ∞ X n=1 Hn n3

= ∞ X n=1 1 n3 ∞ X

k=1 n k(k + n)

= ∞ X n=1 ∞ X

k=1 1 n2k(k + n)

By symmetry,

∞ X n=1 ∞ X

k=1 1 n2k(k + n) = ∞ X n=1 ∞ X

k=1 1 nk2(k + n)

Thus,

S = 1 2 

 ∞ X n=1 ∞ X

k=1 1 n2k(k + n) + ∞ X n=1 ∞ X

k=1 1 nk2(k + n) 



= 1 2 ∞ X n=1 ∞ X

k=1 1 n2k(k + n) + 1 nk2(k + n)

Factoring out a 1 nk(k + n) gives:

S = 1 2 ∞ X n=1 ∞ X

k=1 1 nk(k + n) 1 n + 1 k

= 1 2 ∞ X n=1 ∞ X

k=1 1 nk (k + n) n + k nk

= 1 2 ∞ X n=1 ∞ X

k=1 1 n2k2

= 1 2 ∞ X n=1 1 n2 ∞ X

k=1 1 k2

= 1 2 ∞ X n=1 ζ(2) n2

∴ ∞ X n=1 Hn n3 = ζ(2) 2 2 = π4 72 (6.11)

6.3 Exercise Problems

1) Evaluate ∞ X n=1 n (2n + 1)! (Hint: Use the Taylor series of ex)

2) Find ∞ X

k=1 sin k◦ k (Hint: Convert into radians and use Euler’s for-

mula)

3) Evaluate ∞ X n=0 2n (2n + 1) 2n n

(Hint: Use the identity R π/2 0 sin2k+1 x dx = 22kk!2 (2k+1)!)

4) Find the value of ∞ X n=1 (−1)nHn n

5) Evaluate k X n=0 (−1)n k n for even k.
