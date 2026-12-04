# Zeta Function

Chapter 12

Zeta Function

311

12.1 Deﬁnition

Introduced by Euler in the ﬁrst half of the 18th century, and then expanded on by Riemann’s seminal 1859 paper On the Number of Primes Less Than a Given Magnitude, the zeta function continues to be vital not only in analysis but other domains of mathematics such as number theory. Take the Riemann hypothesis, a centuries old unsolved problem, which arose from investigating the nontrivial zeroes of the zeta function. This problem has intimate ties to number theory and the distribution of primes, as shown by Riemann in his 1859 paper1.

Deﬁnition

The Riemann zeta function, usually denoted as ζ(·), is most commonly deﬁned as:

ζ(s) = ∞ X n=1 1 ns (12.1)

12.2 Special Values

Some notable values include: ζ(−1) = −1 12 Via analytic continuation

ζ(0) = −1 2 Via analytic continuation

ζ(2) = π2 6 ζ(3) ≈1.202 This is known as Apery’s constant ζ(4) = π4 90 1B. Riemann, Über die Anzahl der Primzahlen unter einer gegebenen Grösse, Monatsber. Berlin. Akad. (1859).

Figure 12.1: Graph of y = ζ(x). Notice that the function ζ(x) diverges at x = 1. Moreover, limx→∞ζ(x) = 1

We can easily prove some of these values. The most popular result here is the evaluation of ζ(2), which is also known as the Basel problem. We will present Euler’s original approach to the problem below.

Proposition. The summation of the reciprocals of the squares of the natural numbers is given by:

ζ(2) = π2 6 (12.2)

Proof. Recall the Taylor series expansion of sin x:

sin x = ∞ X n=0 (2n + 1)!x2n+1 = x | (−1)n | 1! −x3 | 3! + x5 5! + · · ·

Dividing both sides by x,

sin x x = ∞ X n=0 (2n + 1)!x2n = 1 | (−1)n | 1! −x2 | 3! + x4 5! + · · ·

Now, consider the inﬁnite product deﬁnition of sin x x given in (9.8).

sin x x = 1 −x2 π2 ! 1 −x2 4π2 ! 1 −x2 9π2 ! · · ·

We will now take the sum of the coeﬃcients of x2 (Which is allowed by Newton’s Identities2):

Sum of the coeﬃcients of x2 = − 1 π2 + 1 4π2 + 1 9π2 + · · ·

= −1 π2 ∞ X n=1 1 n2

The above expression must be equal to the sum of the coeﬃcients of x2 in the Taylor series expansion of sin x x . Therefore,

−1 3! = −1 π2 ∞ X n=1 1 n2

∴ ∞ X n=1 1 n2 = ζ(2) = π2 6

2See Mead, D. G. (1992). Newtons Identities. The American Mathematical Monthly, 99(8), 749. doi:10.2307/2324242

Now, using similar logic, we will attempt to evaluate ζ(4).

Proposition. ζ(4) can be written as:

ζ(4) = π4 90 (12.3)

Proof. Since ζ(2) = π2 6 , we can write:

∞ X n=1 1 π2n2 = 1 6

Squaring the expression above gives



 ∞ X n=1 1 π2n2 

 2 = 1 36

The LHS can be expressed as:



 ∞ X n=1 1 π2n2 

 2 = 1 π4 1 12 + 1 22 + 1 32 · · · 1 12 + 1 22 + 1 32 · · ·

= ∞ X n=1 1 π4n4 + 2 X

n<k 1 π4n2k2 (12.4)

To see why this is true, simply expand a product of two ﬁnite sums. For example,

1 12 + 1 22 + 1 32 1 12 + 1 22 + 1 32

Similarly to how we handled the evaluation of ζ(2), we will now look at the sum of the coeﬃcients of x4. In the inﬁnite product expansion of sin x x , this is

Sum of coeﬃcients of x4 = 1 π4 h 1 12 1 22 + 1 32 + · · · + 1 22 1 32 + 1 42 + · · · + · · · i

= X

n<k 1 π4n2k2

This must in turn be equal to the coeﬃcient of x4 in the Taylor series expansion of sin x x . Therefore,

X

n<k 1 π4n2k2 = 1 5! = 1 120

We can plug this result into (12.4) to obtain:

1 36 = ∞ X n=1 1 π4n4 + 2 1 120

∞ X n=1 1 π4n4 = 1 90

∴ ∞ X n=1 1 n4 = π4 90

12.3 Properties and Representations

The most well-known form of the Riemann zeta function is its series representation, (12.1), which was considered by Euler in 1740 for positive integral values of s. The Russian mathematician Pafnuty Chebyshev then extended the function through analytic continuation to the following integral form:

ζ(s) = 1 Γ(s) Z ∞

0 xs−1 ex −1dx (12.5)

Perhaps the most notable aspect about the zeta function is its relation to prime numbers:

Theorem

The Riemann zeta function can be expressed as

ζ(s) = Y p prime 1 1 −p−s (12.6)

Euler proved the above relationship in his thesis, Variae observationes circa series inﬁnitas (Various Observations about Inﬁnite Series) in 1737. Euler’s product remains an important formula in analytical number theory. It has been named the "all-important formula" by Julian Havil3. We will present an elementary proof of (12.6) below.

Proof. Consider the geometric series formula

∞ X n=1 rn = (1 −r)−1

3Havil, J. "The All-Important Formula." §7.1 in Gamma: Exploring Euler’s Constant. Princeton, NJ: Princeton University Press, pp. 61-62, 2003.

For |r|< 1. Using this formula, we can write

(1 −p−s)−1 = ∞ X n=1 p−sn

For some prime p and s > 1. The convergence of this series is easily demonstrable as the smallest prime number is 2. Notice that

(1 −2−s)−1 = 1 + 1 | 2s + 1 | 4s + 1 8s + · · ·

And,

(1 −3−s)−1 = 1 + 1 | 3s + 1 | 9s + 1 27s + · · ·

Multiplying the two expressions above gives

(1 −2−s)−1(1 −3−s)−1 = 1 + 1 | 2s + 1 | 4s + 1 8s · · ·

· 1 + 1 | 3s + 1 | 9s + 1 27s · · ·

Notice that this will produce all numbers of the form 2a13a2, where a1, a2 ∈N0. Deﬁne S(p1, p2, · · · , pn) as the set of all numbers that can be expressed as pa1 | 1 pa2 | 2 · · · pan n where an ∈N0. Note that there are no duplications in S by the fundamental theorem of arithmetic. Using our new notation, we have

(1 −2−s)−1(1 −3−s)−1 = X

n∈S(2,3) 1 ns

Similarly,

(1 −2−s)−1(1 −3−s)−1(1 −5−s)−1 · · · (1 −p−s k )−1 = X

n∈S(2,3,5,···,pk) 1 ns

Where pk is the kth prime number. Taking the limit as k →∞ gives:

lim k→∞(1 −2−s)−1(1 −3−s)−1(1 −5−s)−1 · · · (1 −p−s k )−1

= lim k→∞ X

n∈S(2,3,5···,pk) 1 ns

Since

lim k→∞S(2, 3, 5 · · · , pk) ≡N

We can write

lim k→∞ X

n∈S(2,3,5···,pk) 1 ns = ∞ X n=1 1 ns

By the fundamental theorem of arithmetic. Thus,

ζ(s) = Y p prime 1 1 −p−s

We will now present a generating function that will aid us in our later theorem dealing with the general evaluation of any ζ(2n) where n ∈N+.

Theorem

The generating function for even values of the zeta function is given by:

1 2 (1 −πz cot πz) = ∞ X n=1 ζ(2n)z2n (12.7)

For |z| < 1.

Proof. Consider the result from (9.7):

sin πz = πz ∞ Y

k=1 1 −z2 k2 !

Taking the natural logarithm of both sides gives

ln sin πz = ln π + ln z + ∞ X

k=1 ln 1 − z k 2!

By taking the derivative term by term we get (Which is justiﬁed since for |z|< 1, the series is absolutely convergent):

π cot πz = 1 z − ∞ X

k=1 2z k2 · 1 1 − z k 2

= 1 z −2 ∞ X

k=1 z k2 · 1 1 − z k 2

Now, we will use the power series expansion of 1 1−x

1 1 −x = ∞ X n=0 xn

Which holds for any |x|< 1. Since z k 2 < 1 for |z|< 1, we can write

1 1 − z k 2 = ∞ X n=0 z k 2n

And,

π cot πz = 1 z −2 ∞ X

k=1 ∞ X n=0 z2n+1 k2n+2

= 1 z −2 ∞ X n=0 z2n+1 ∞ X

k=1 1 k2n+2

By the deﬁnition of the zeta function, the inner sum is ζ(2n + 2). Thus,

π cot πz = 1 z −2 ∞ X n=0 ζ(2n + 2)z2n+1

We can easily rewrite the sum so it starts at n = 1,

π cot πz = 1 z −2 ∞ X n=1 ζ(2n)z2n−1

∴πz cot πz = 1 −2 ∞ X n=1 ζ(2n)z2n (12.8)

After some algebraic manipulation we obtain

∞ X n=1 ζ(2n)z2n = 1 2 (1 −πz cot πz)

Using this formula, we can calculate a recursive formula for any ζ(2n), n ∈N.

We have already seen how to evaluate ζ(2) and ζ(4). But, what about ζ(6)? Maybe even ζ(8)? Instead of deriving each even zeta value separately, we will present a recursive formula for evaluating any ζ(2n).

Theorem

The recursive formula for even zeta function values is given by:

ζ(2n) = (−1)n+1π2n (2n + 1)! n + n−1 X

k=1 (−1)k+1π2k (2k + 1)! ζ(2n −2k) (12.9)

For n ∈N \ {1}. \ denotes the exclusion of an element from a set.

Proof. This theorem might look intimidating, but the proof we will present uses only elementary techniques. We begin by trying to evaluate a power series for z cot z. Consider

z cot z = ∞ X n=0 a(n)z2n

Where we wrote z2n instead of zn due to the generating function we derived above. Here, a(n) is an arbitrary real-valued function. Thus,

z · cos z sin z = ∞ X n=0 a(n)z2n

cos z = sin z z ∞ X n=0 a(n)z2n

We can use the well-known Taylor series expansions of cos z and sin z:

cos z = ∞ X n=0 (−1)nz2n (2n)!

sin z = ∞ X n=0 (−1)nz2n+1 (2n + 1)!

Plugging these series in gives

∞ X n=0 (−1)nz2n (2n)! = 

 ∞ X n=0 (−1)nz2n (2n + 1)! 

 

 ∞ X n=0 a(n)z2n 



We can apply the identity



 ∞ X n=0 an 

 

 ∞ X n=0 bn  = ∞ X n=0 n X

k=0 akbn−k

In our case, an = (−1)nz2n (2n+1)! , bn = a(n)z2n. Therefore,



 ∞ X n=0 (−1)nz2n (2n + 1)! 

 

 ∞ X n=0 a(n)z2n  = ∞ X n=0 n X

k=0 (−1)kz2k (2k + 1)! ·a(n−k)z2n−2k

= ∞ X n=0 z2n 

 n X

k=0 (−1)k a(n −k) (2k + 1)! 



Then,

∞ X n=0 (−1)nz2n (2n)! = ∞ X n=0 

 n X

k=0 (−1)k a(n −k) (2k + 1)!  z2n (12.10)

Notice that the coeﬃcient of z2n must be equal on both sides to preserve equality. Thus,

(−1)n (2n)! = n X

k=0 (−1)k a(n −k) (2k + 1)!

We can isolate the ﬁrst term of the series above, which is simply a(n). n X

k=0 (−1)k a(n −k) (2k + 1)! = a(n) + n X

k=1 (−1)k a(n −k) (2k + 1)!

We can now ﬁnally obtain an expression for a(n)!

a(n) = (−1)n (2n)! − n X

k=1 (−1)k a(n −k) (2k + 1)! (12.11)

Notice that the coeﬃcient of z2n in the LHS of (12.10) when n = 0 is (−1)0 (2·0)! = 1. This must be equal to the RHS’s coeﬃcient when n = 0. Hence,

1 = 0 X

k=0 (−1)k a(n −k) (2k + 1)!

∴a(0) = 1

We can use this value to break up the series in (12.11) further. Isolating the value when k = n gives:

a(n) = (−1)n (2n)! − (−1)n (2n + 1)! − n−1 X

k=1 (−1)k a(n −k) (2k + 1)!

= (−1)n2n (2n + 1)! − n−1 X

k=1 (−1)k a(n −k) (2k + 1)! (12.12)

From (12.8) we can write

z cot z = 1 −2 ∞ X n=1 ζ(2n) z π 2n

= 1 −2 ∞ X n=1 ζ(2n) z2n π2n (12.13)

By substituting πz →z. Notice that our hypothetical series is

z cot z = ∞ X n=0 a(n)z2n

= 1 + ∞ X n=1 a(n)z2n

By matching up the coeﬃcients of our hypothetical series and the series in (12.13), we obtain that

a(n) = −2ζ(2n) π2n

Plugging that into (12.12),

−2ζ(2n) π2n = (−1)n2n (2n + 1)! − n−1 X

k=1 (−1)k −2ζ(2n −2k) π2n−2k (2k + 1)!

∴ζ(2n) = (−1)n+1π2nn (2n + 1)! + n−1 X

k=1 (−1)k+1π2k (2k + 1)! ζ(2n −2k)

Hence proved. This formula can be used to ﬁnd all even zeta values:

ζ(2) = π2 6 ζ(4) = −2 · π4 5! + π2 3! ζ(2) = π4 90 ζ(6) = 3π6 | 7! −π4 | 5! ζ(2) + π2 | 3! ζ(4) = π6 945 ζ(8) = −4 · π8 9! + π6 | 7! ζ(2) −π4 | 5! ζ(4) + π2 3! ζ(6) = π8 9450

And so on.

12.4 Some Problems

Example 1: Evaluate X p prime ln p p2 −1

Solution

We will start oﬀby the prime product formula for the zeta function, (12.6):

ζ(s) = Y p prime 1 1 −p−s

Taking the natural logarithm of both sides,

Figure 12.2: Plot of the partial sums

ln | ζ(s) | = ln  Y p prime 1 1 −p−s 



Since ln Q an = P ln an, we have:

ln | ζ(s) | = | X p prime ln 1 1 −p−s

= − X p prime ln 1 −p−s

We can diﬀerentiate both sides with respect to s to get:

−ζ′(s) ζ(s) = X p prime ln p ps −1

Our desired sum is then S = −ζ′(2) ζ(2) (12.14)

Substituting (8.8) into (12.14) gives

X p prime ln p p2 −1 = 12 ln A −γ −ln(2π)

Example 2: Evaluate ∞ X n=2 ζ(n) 2n

Figure 12.3: Plot of the partial sums

Solution

We will generalize this result. Deﬁne

f(α) = ∞ X n=2 (−α)nζ(n)

For |α| < 1. By the deﬁnition of the zeta function, we have

f(α) = ∞ X n=2 ∞ X

k=1 (−α)n kn

Notice that our sum is absolutely convergent. We can then safely interchange summations to get

f(α) = ∞ X

k=1 ∞ X n=2 (−α)n kn

= ∞ X

k=1 ∞ X n=2 (−1)n α k n

Recall the power series expansion of 1 1 + x:

1 1 + x = ∞ X n=0 (−1)nxn

We can multiply by x2 to obtain:

x2 1 + x = ∞ X n=2 (−1)nxn

Therefore,

f(α) = ∞ X

k=1 α k 2 · 1 1 + α k !

= ∞ X

k=1 α2 k(k + α) !

= α ∞ X

k=1 1 k − 1 k + α

=⇒f(α) = α γ + ψ(α + 1)

Our desired sum is f −1 2 . Thus,

f −1 2 = −1 2 " γ + ψ 1 2 #

Since

ψ 1 2 = −2 ln 2 −γ

We have

∞ X n=2 ζ(n) 2n = ln 2

Example 4: Evaluate Z π 2

0 ln cos x ln sin x tan x dx

Solution

Notice that we can write

I = Z π 2

0 ln sin x ln cos x tan x dx

= Z π 2

0 (ln sin x ln cos x) cos x sin x dx

Figure 12.4: Graph of y = ln cos x ln sin x tan x

We now substitute y = sin x, dy = cos x dx to get

I = Z 1

0 ln y ln p 1 −y2

y dy

= 1 2 Z 1

0 ln y ln 1 −y2 y dy

We now integrate by parts by setting u = ln 1 −y2 | , dv = ln y | y dy

I = 1 2 " | ln | 1 −y2 | ln2 y

2 #1

0 + 1 2 Z 1

0 y ln2 y 1 −y2 dy

Consider the ﬁrst term. Using the power series expansion of ln(1 −x), we can express the numerator as

A = ln2 y ln 1 −y2 = − ∞ X n=1 y2n ln2 y n

It is easy to see that the expression is zero when y = 1. We now need to ﬁnd limy→0 A.

lim y→0 A = −lim y→0 ∞ X n=1 y2n ln2 y n = − ∞ X n=1 lim y→0 ln2 y n y2n

We can see that for each n ∈N, there is an ∞ ∞case here. Hence, we will use our friend: L’Hopital’s rule.

=⇒lim y→0 A = ∞ X n=1 lim y→0 ln y n2 y2n

Again, we have a ∞ ∞case, so we will use L’Hopital’s rule once more.

lim y→0 A = − ∞ X n=1 lim y→0 y2n 2n3

The evaluation of this sum gives

lim y→0 A = 0

Hence,

" | ln | 1 −y2 | ln2 y

2 #1

0 = 0 −0 = 0

We then have

I = 1 2 Z 1

0 y ln2 y 1 −y2 dy

Substituting y = et , dy = etdt,

I = 1 2 Z 0

−∞ e2tt2 1 −e2t dt

We then multiply by e−2t e−2t to get

I = 1 2 Z 0

−∞ t2 e−2t −1dt

Substituting u = −2t, du = −2 dt,

I = 1 16 Z ∞

0 u2 eu −1du

By equation (12.5) we know that

ζ(s) = 1 Γ(s) Z ∞

0 us−1 eu −1du

Therefore,

I = 1 16Γ(3)ζ(3) = ζ(3) 8

Example 5: Evaluate Z ∞

0 x10 e3x −1dx

Rather random numbers? Must be something we have to generalize! Deﬁne

f(α, β) = Z ∞

0 xα eβx −1dx

Figure 12.5: Graph of y = x10 e3x−1

Notice that we can multiply by e−βx e−βx to get:

f(α, β) = Z ∞

0 e−βxxα 1 −e−βx dx

Using the power series expansion of 1 1−x gives

x 1 −x = ∞ X n=1 xn

In our desired integral, x = e−βx. Thus,

f(α, β) = Z ∞

0 ∞ X n=1 xαe−βxn dx

By the dominated convergence theorem, we can interchange summation and integration,

f(α, β) = ∞ X n=1 Z ∞

0 xαe−βxndx

The substitution u = βxn, du = βndx yields:

f(α, β) = 1 βα+1 ∞ X n=1 1 nα+1 Z ∞

0 uαe−udu

f(α, β) = ζ(α + 1)Γ(α + 1) βα+1

Where we used the deﬁnitions of the gamma and zeta function in the last step. Our integral is then

f(10, 4) = ζ(11)Γ(11) 311

12.5 Exercise Problems

1) Evaluate ∞ X n=2 ζ(n) −1

2) Show that ∞ X n=1 (−1)n+1 ns = (1 −21−s)ζ(s) (Dirichlet’s eta func-

tion).

3) Find Z ∞

0 ln x ln x x+1 (1 + x)2 dx

4) Evaluate Z 1

0 x ln2 x 2(1 −x)2 dx

5) Find ∞ X n=2 ζ(n) −1 n

6) Find the value of Z 1

0 ln(1 −x) ln(1 + x) x dx

7) Evaluate Z π/2

0 x ln sin x dx

8) Prove that all non-trivial zeroes of the Riemann zeta function have real part 1 2.

A Note on Special Functions

The chapters in this part are but an introduction to the ﬁeld of special functions, but are nonetheless at the top of the utility ladder in terms of their applications. Furthermore, these functions have been investigated since the times of the great analysts such as Euler and Gauss, and have been instrumental in mathematics and science ever since.

It is worth noting that the special functions discussed in the book are what I would call building special functions. The more specialized functions such as the Bessel functions, spherical harmonics, Legendre polynomials, and Laguerre polynomials, etc, build upon and derive many identities from the building special functions. Perhaps, in a second volume, we will explore these functions!

Part IV

Applications in the Mathematical Sciences and Beyond

339
