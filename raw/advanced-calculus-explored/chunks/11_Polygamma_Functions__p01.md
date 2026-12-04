# Polygamma Functions

Chapter 10

Polygamma Functions

277

10.1 Deﬁnition

Deﬁnition

The polygamma function of order n, usually denoted as ψ(n)(·), is deﬁned as the (n + 1)th derivative of the natural logarithm of the gamma function:

ψ(n)(z) = dn+1 dzn+1 ln Γ(z) (10.1)

Note: The digamma function, ψ(0)(·), is often expressed as ψ(·).

Figure 10.1: Graph of y = ψ(x)

Figure 10.2: Graph of the trigamma function, y = ψ(1)(x)

10.2 Special Values

ψ(1) = −γ

ψ 1 2 = −2 ln 2 −γ

ψ 1 3 = −π 2 √ 3 −3 ln 3 2 −γ

ψ 1 4 = −π 2 −3 ln 2 −γ ψ(1)(1) = π2 6

ψ(1) 1 2 = π2 2

10.3 Properties and Representations

The ﬁrst value of the digamma function in the above section follows from (10.4), which can also be used to compute ψ(n) for any n ∈ N. The fractional values can be computed by Gauss’s digamma theorem.

Theorem

Let n, k be positive integers with k > n. Then the following ﬁnite representation of the digamma function holdsa:

ψ n k = −γ −ln(2k) −π 2 cot nπ k

+ 2 ⌈k 2⌉−1 X j=1 cos 2πjn k ln sin πj k (10.2)

Which follows from the digamma function’s recurrence equation. Notice that if n > k, then the recurrence relation in (10.8) can be used.

aKnuth, D. E. The Art of Computer Programming, Vol. 1: Fundamental Algorithms, 3rd ed. Reading, MA: Addison-Wesley, 1997.

We will now attempt to express the polygamma function as an inﬁnite series.

Theorem

The polygamma function can be written as:

ψ(k)(z) = (−1)k+1k! ∞ X n=0 1 (n + z)k+1 (10.3)

Proof. Recall the Weierstrass deﬁnition of the gamma function in (1.7):

Γ(z) = e−γz z ∞ Y

k=1 1 + z k −1 ez/k

Taking the natural logarithm of both sides gives us

ln Γ(z) = (−γz −ln z) + ln 

 ∞ Y

k=1 1 + z k −1 ez/k 



Since ln Q an = P ln an, we have

ln Γ(z) = −γz −ln z + ∞ X

k=1 z k −ln 1 + z k !

Term by term diﬀerentiation is valid here since the series on the RHS converges absolutely. Thus,

ψ(z) = −γ −1 z + ∞ X

k=1 1 k − 1 z + k

Notice that the series above telescopes to Hz. Therefore,

ψ(z + 1) = −γ + Hz (10.4)

We can also write (10.4) as an inﬁnite series using (6.8),

ψ(z + 1) = −γ + ∞ X n=1 z n(n + z) (10.5)

We proceed to diﬀerentiate both sides of (10.5) to obtain

ψ(1)(z + 1) = ∞ X n=1 1 (n + z)2

Substituting z + 1 →z and re-indexing,

ψ(1)(z) = ∞ X n=0 1 (n + z)2

Diﬀerentiating again,

ψ(2)(z) = −2 ∞ X n=0 1 (n + z)3

In general,

ψ(k)(z) = (−1)k+1k! ∞ X n=0 1 (n + z)k+1

Which is found by diﬀerentiating (10.5) k times.

10.4 Some Problems

Example 1: Evaluate Z 1

0 1 −x 1 −x3 ln4 x dx

Solution

Deﬁne a function,

Figure 10.3: Graph of y = 1−x 1−x3 ln4 x

f(α) = Z 1

0 1 −x 1 −x3 xαdx

By the series representation of 1 1−x, we have:

1 1 −x3 = ∞ X n=0 x3n

And,

f(α) = Z 1

0 ∞ X n=0 xα(1 −x)x3ndx

We can then interchange summation and integration by the dominated convergence theorem

f(α) = ∞ X n=0 Z 1

0 xα(1 −x)x3ndx

= ∞ X n=0 Z 1

0 xα+3n −xα+3n+1dx

= ∞ X n=0 1 α + 3n + 1 − 1 α + 3n + 2 (10.6)

Diﬀerentiating f(α) under the integral sign four times gives

f(4)(α) = Z 1

0 1 −x 1 −x3 xα ln4 x dx

Our integral is simply f(4)(0). We can diﬀerentiate term-wise in (10.6) since the series is absolutely convergent. Diﬀerentiating (10.6) four times and then letting α = 0 gives

I = 4! ∞ X n=0 1 (3n + 1)5 − 1 (3n + 2)5

= 4! 35 ∞ X n=0 

   1

n + 1 3 5 − 1

n + 2 3 5 

  

By (10.3) we can write

I = 4! 35 

  −ψ(4) 1 3 4! − −ψ(4) 2 3 4! 

 

= ψ(4) 2 3 −ψ(4) 1 3 35

Using the Mathematica call for the polygamma function, we can compute

I = 32π5 243 √ 3

Example 2: Evaluate Z 1

0 Hx dx

Figure 10.4: Graph of y = Hx

Solution

Note that we can use our result in (10.4) to get

Hx = ψ(x + 1) + γ

Therefore,

I = Z 1

0 Hx dx = Z 1

0 ψ(x + 1) + γ dx

= γ + Z 1

0 ψ(x + 1) dx

By the deﬁnition of the digamma function, we have

I = γ + ln Γ(x + 1) 1 0

∴ Z 1

0 Hx dx = γ (10.7)

Example 3: Evaluate Z 1

0 ln x x2 + x + 1dx

Figure 10.5: Graph of y = ln x x2+x+1

Solution

Recall that

1 −x3 = (x2 + x + 1)(1 −x)

Hence,

I = Z 1

0 (1 −x) ln x 1 −x3 dx

Splitting the integral,

I = Z 1

0 ln x 1 −x3 dx − Z 1

0 x ln x 1 −x3 dx

Substituting the power series of 1 1 −x3 and interchanging summation and integration using the dominated convergence theorem then gives

∞ X n=0 "Z 1

0 x3n ln x dx # − ∞ X n=0 "Z 1

0 x3n+1 ln x dx #

As a standard integral, we may use:

Z 1

0 xα ln x dx = − 1 (α + 1)2

Which can be easily shown by IBP. Thus,

I = ∞ X n=0 1 (3n + 2)2 − ∞ X n=0 1 (3n + 1)2

Notice that the underlined sum takes the sum of squares of the form (3n+2)2, and leaves out those of the form (3n)2 and (3n+1)2. We can then express our integral as

I = ζ(2) − ∞ X n=0 1 (3n + 1)2 − ∞ X n=0 1 (3n)2 − ∞ X n=0 1 (3n + 1)2

= ζ(2) −ζ(2) 9 −2 ∞ X n=0 1 (3n + 1)2

= 8ζ(2) 9 −2 ∞ X n=0 1 (3n + 1)2

Factoring out a 9 from the sum above we obtain:

I = 4π2 27 −2 9 ∞ X n=0 1

n + 1 3 2

We can now use the series expansion of the trigamma function,

ψ(1)(x) = ∞ X n=0 1 (n + x)2

∴I = 4π2 27 −2 9ψ(1) 1 3

Example 4: Evaluate Z 1

0 5 ln x −x5 + 1 (1 −x) ln x dx

Solution

Denote

Figure 10.6: Graph of y = 5 ln x−x5+1 (1−x) ln x

f(α) = Z 1

0 α ln x −xα + 1 ln x(1 −x) dx

Diﬀerentiating under the integral sign,

f′(α) = Z 1

0 ln x −xα ln x (1 −x) ln x dx

= Z 1

0 1 −xα 1 −x dx

By (6.6), we know:

Hα = Z 1

0 1 −xα 1 −x dx

Therefore,

f′(α) = Hα

We can now obtain an expression for f(α) by integrating.

f(α) = Z f′(α) dα

= Z Hα dα

= Z ψ(α + 1) + γ dα

= ln Γ(α + 1) + γα + C

Where we used (10.4). Since f(0) = 0, we can write

C = 0

∴ Z 1

0 α ln x −xα + 1 ln x(1 −x) dx = ln Γ(α + 1) + γα

Plugging in α = 5,

Z 1

0 5 ln x −x5 + 1 (1 −x) ln x dx = ln 120 + 5γ

Example 5: Evaluate Z 1

0 xHx dx

Solution

By (10.4), we have:

Hx = ψ(x + 1) + γ

Figure 10.7: Graph of y = xHx

Therefore,

I = Z 1

0 x(ψ(x + 1) + γ)dx

We can use the recurrence relation

ψ(x + 1) = ψ(x) + 1 x (10.8)

=⇒I = Z 1

0 xψ(x) + γx + 1 dx

= γ 2 + 1 + Z 1

0 xψ(x)dx

We can apply IBP with u = x, dv = ψ(x)dx on the integral above,

Z 1

0 xψ(x)dx = x ln Γ(x) 1 0 − Z 1

0 ln Γ(x) dx

We have already evaluated this integral back in chapter 2 (See (2.4)). ∴I = γ 2 + 1 −ln √ 2π

Example 6: Evaluate the series ∞ X n=0 1 n2 + 1

Solution

We will introduce the following theorem:

Theorem

Let x be a complex number. The following equality then holds: ∞ X

k=1 1 k2 + x2 = 1 + πx coth xπ 2x2 (10.9)

Proof. Recall the product deﬁnition of the sine function given in (9.8):

sin x = x ∞ Y

k=1 1 − x2 (kπ)2 !

Substituting x →ix we get:

sin ix = ix ∞ Y

k=1 1 + x2 (kπ)2 ! (10.10)

sinh x = x ∞ Y

k=1 1 + x2 (kπ)2 !

Where in the last step we used the deﬁnition of the hyperbolic sine. Taking the natural logarithm of both sides,

ln sinh x = ln x + ∞ X

k=1 ln 1 + x2 (kπ)2 !

We proceed to diﬀerentiate both sides with respect to x to obtain:

(sinh x)′ sinh x = 1 x + ∞ X

k=1 1 + x2 (kπ)2 ′

1 + x2 (kπ)2

∴coth x = 1 x + ∞ X

k=1 2x k2π2 + x2

Here term by term diﬀerentiation is justiﬁed since the series on the RHS is absolutely convergent. Substituting x →πx then gives:

coth πx = 1 πx + ∞ X

k=1 2πx k2π2 + π2x2

= 1 πx + 1 π ∞ X

k=1 2x k2 + x2 (10.11)

Manipulating the above expression, ∞ X

k=1 1 k2 + x2 = πx coth πx −1 2x2

We can extend the sum above by adding the term when k = 0, which is | x2 : | 1 ∞ X

k=0 1 k2 + x2 = 1 + πx coth πx 2x2

Substituting x2 = 1 then gives

∞ X

k=0 1 k2 + 1 = 1 + π coth π 2

10.5 Exercise Problems

1. Evaluate lim x→0 ln x√ x!

2. Find Z ∞

0 x2 ln x ex dx

3. Derive the reﬂection identity ψ(1 −z) −ψ(z) = π cot πz

4. Find ∞ X

k=1 ψ(1)(k) k

5.

Challenge Problem

Prove that ψ(x) = Z ∞

0 e−t t − e−xt 1 −e−t dt

6.

Challenge Problem

Evaluate Z π/2

0 x3 csc x dx
