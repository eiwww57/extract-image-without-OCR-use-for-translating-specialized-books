# Prerequisites

Chapter 5

Prerequisites

167

5.1 Introduction

As often as we would like to apply formulas blindlessly, we must be especially careful when dealing with series. Take for example the formula for the geometric series

∞ X n=0 rn = 1 1 −r (5.1)

Blindlessly applying the formula above would give the non-sensical result that

∞ X n=0 2n = 1 + 2 + 4 + 8 + · · · = 1 1 −2 = −1

This is obviously not true as the series on the LHS is blatantly divergent! The error arises in the fact that (5.1) only holds true for |r|< 1, as geometric series only converge for |r|< 1. But, how do we deﬁne convergence? More speciﬁcally, how do we say that a particular series converges to a value S? To invoke rigor into this, we will introduce the following deﬁnition:

Deﬁnition

A series S = P∞ k=1 ak is said to be convergent if the sequence of its partial sums approaches a limit. Equivalently, the series S converges if there exists a number L such that for any arbitrarily small ε there exists some number N such that for all n ≥N,

|Sn −L| < ε

If L exists, it must be unique, and is the sum of the series.

To clarify, given an inﬁnite sequence, {ak}∞ k=1, the nth partial sum

is deﬁned as the sum of the ﬁrst n terms of the sequence:

Sn = n X

k=1 ak

Another territory that is prone to error are conditionally convergent series, or series that do not converge absolutely. We can deﬁne such series as follows:

Deﬁnition

A series P∞ n=0 an is said to be conditionally convergent if:

lim N→∞ N X n=0 an = L

For some ﬁnite L but the series P∞ n=0|an| diverges.

One example of a conditionally convergent series is

∞ X n=1 (−1)n ln n n = γ ln 2 −(ln 2)2 2

Another example is given by the well-known alternating harmonic sum:

∞ X n=1 (−1)n n = −ln 2

Which converges only conditionally, as the harmonic series is divergent.

The harmonic series is given by

∞ X n=1 1 n

Many students new to the topic of series ﬁnd the divergence of this series counterintuitive. This highlights the huge misconception that if limn→∞an = 0 then the series P∞ n=1 an converges. This is not true at all! In fact, many well-known divergent series have this property.

Many proofs exist regarding the divergence of the harmonic series, but in this book we will present a simple proof dating back almost 700 years.

Proposition. The harmonic sum is divergent

Proof. This classical proof is due to Nicole Oresme, a well-esteemed medieval philosopher1. Oresme considers the sequence {H2k}∞ k=0, where Hk = Pk n=1 1 n is the kth harmonic number:

H1 = 1 H2 = 1 + 1 2 = 1 + 1 1 2

H4 = 1 + 1 2 + 1 3 + 1 4

>

1 + 1 2 + 1 4 + 1 4

= 1 + 2 1 2 ...

We can easily deduce that H2k ≥1 + k 1 2 . Since the subsequence

1Oresme, Nicole (c. 1360). Quaestiones super Geometriam Euclidis [Questions concerning Euclid’s Geometry].

is unbounded, the harmonic series

∞ X n=1 1 n = lim k→∞H2k

Diverges. The same argument can be extended to any Hαk with α ∈N.

A particularly interesting theorem on conditionally convergent series is the Riemann series theorem:

Theorem

The Riemann series theorem, sometimes also called the Riemann rearrangement theorem, states that if an inﬁnite series of real numbers is conditionally convergent, then its terms can be arranged such that the rearranged series converges to an arbitrary real number and can even diverge.

Equivalently, if the series P∞ n=1 an is conditionally convergent, then there exists some permutation, given by the function p, such that:

∞ X n=1 ap(n) = L (5.2)

Where L ∈R ∪{−∞, ∞}.

Example. Consider the sequence {an} = (−1)n−1 n and its corresponding series,

S = ∞ X n=1 (−1)n−1 n

= 1 −1 | 2 + 1 | 3 −1 4 + · · · = −ln 2 (5.3)

The value ln 2 comes from the Taylor series of ln(1 + x). Consider rearranging the series as:

Srearranged = 1 −1 2 − 1 4 + 1 3 −1 6 − 1 8 + · · ·

Equivalently,

Srearranged = 1 2k −1 − 1 2(2k −1) −1 4k

Where k ∈N. Notice that all elements of the sequence {an} are found in Srearranged, but are in a diﬀerent order. Also,

Srearranged = 1 | 2 −1 | 4 + 1 6 + · · · = 1 2 1 −1 2 + 1 3 + · · ·

= 1 2 ∞ X n=1 (−1)n−1 n

= ln 2 2

Which is indeed a diﬀerent value from (5.3)!

5.2 Ways to Prove Convergence

5.2.1 The Comparison Test

Description. Let {an}∞ n=1 and {bn}∞ n=1 be two sequences of nonnegative numbers. If an ≤bn for all n and P∞ n=1 bn converges, then

P∞ n=1 an converges. On the other hand, if an ≥bn for all n and P∞ | n=1 bn diverges, then P∞ | n=1 an diverges.

Proof. The proof is trivial and is left as an exercise to the reader.

5.2.2 The Ratio Test

Description. First published by the French mathematician Jean le Rond d’Alembert, this test is also called d’Alembert’s ratio test2. Given a sequence of complex numbers {an}∞ n=1 where an̸ = 0 for large n, the ratio test is concerned with the limit:

L = lim n→∞ an+1 an It states that:

- If L > 1, then the series diverges.

- If L < 1, then the series converges.

- If L = 1, then the ratio test is inconclusive.

Proof. Although many variations of the ratio test exist, we will present a proof of the original ratio test deﬁned above3. Consider:

L = lim n→∞ an+1 an < 1 2Zwillinger, D. (Ed.). "Convergence Tests." §1.3.3 in CRC Standard Mathematical Tables and Formulae, 30th ed. Boca Raton, FL: CRC Press, p. 32, 1996. 3Bromwich, T. J. I’A (1908). An Introduction To The Theory of Inﬁnite Series. Merchant Books.

We will attempt to show convergence by showing that the terms of the sequence {an}∞ n=1 will eventually be less than the terms of a convergent geometric series. Since L < 1, there is some number r such that

L < r < 1

Therefore, for some suﬃciently large N, for any n ≥N we have

an+1 an < r ∴|an+1| < r|an|

Consider repeating this inequality as follows

|an+1| < r |an| |an+2| < r |an+1| < r2 |an| |an+3| < r |an+2| < r3 |an| ... |an+k| < r |an+k−1| < rk |an|

Hence for any k ∈N

|an+k| < rk|an| (5.4)

Now, consider the series

∞ X

k=N+1 ak = ∞ X

k=1 aN+k

By (5.4), we can write

∞ X

k=1 aN+k < ∞ X

k=1 rk|aN|

Notice that we can write the RHS as

∞ X

k=1 rk|aN| =|aN| ∞ X

k=1 rk

Which converges since r < 1. Therefore, P∞ k=1 aN+k is convergent by the comparison test. Because

∞ X n=1 an = N X n=1 an + ∞ X

k=1 aN+k

And the underlined sum is a ﬁnite sum of real numbers, we can conclude that the sum P∞ n=1 an is convergent. Now, to prove the case when L > 1 is divergent, recall that:

L = lim n→∞ an+1 an

Because L > 1, for suﬃciently large N, all n ≥N must satisfy:

an+1 an

> 1

|an+1| >|an| (5.5)

By (5.5), we know that:

lim n→∞|an| > 0

Because the absolute value of the terms in the sequence {an}∞ n=1 gets larger and larger. Therefore, the series P∞ n=1 an diverges. The special case when L = 1 is inconclusive, and can be easily shown through the two sequences:

{an}∞ n=1 = 1 n {bn}∞ n=1 = (−1)n n (5.6)

And their corresponding series,

∞ X n=1 1 n =⇒Diverges ∞ X n=1 (−1)n n =⇒Converges

Since

lim n→∞ an+1 an = lim n→∞ bn+1 bn = 1

5.2.3 The Integral Test

Description. Let f(x) be a continuous, positive, monotonically decreasing function on the interval [b, ∞] where b ∈Z. Then the inﬁnite series P∞ n=b f(n) converges if and only if the integral R ∞ b f(x) dx is ﬁnite. If the integral diverges, then the corresponding series also diverges.

Proof. Without loss of generality, let b = 1. Since we can just shift

the index of a series, proving the case when b = 1 is suﬃcient to prove the general case for any b ∈Z.

In this proof, we will prove the integral test for strictly decreasing f(x). However, the theorem holds true for any monotonically decreasing f(x) (a monotonically decreasing function does not have to be exclusively decreasing, only non-increasing).

Consider the plot below:

Figure 5.1: Plot of the right Riemann sums of an arbitrary strictly decreasing function deﬁned on the interval [1, ∞]. The width of the rectangles is a constant 1.

Deﬁne a sequence such that {an}∞ n=1 = f(n). Hence,

f(2) = a2, f(3) = a3, f(4) = a4 · · ·

The approximate area under the curve, or the improper integral on [1, ∞) is:

I = Z ∞

1 f(x) dx ≈f(2) + f(3) + · · ·

= a2 + a3 + a4 + · · ·

= ∞ X n=2 an

However, this underestimates I as f(x) is strictly decreasing on [1, ∞), which implies:

Z N+1

N f(x) dx > f(N + 1) (5.7)

And,

Z ∞

1 f(x)dx > ∞ X n=2 f(n) = ∞ X n=2 an

Since f(x) > 0 on [1, ∞), we know that:

Z N

1 f(x) dx < Z ∞

1 f(x) dx

Thus,

N X n=2 an < Z N

1 f(x) dx < Z ∞

1 f(x) dx (5.8)

By (5.7). To get our desired series, P∞ n=1 an, we can add a1:

N X n=1 an < a1 + Z N

1 f(x) dx = L (5.9)

Now, deﬁne the partial sums as

{SN} = N X n=1 an

By (5.9), we know the sequence {SN} is bounded above by L. Also, since an > 0, we have that SN < SN+1 for all N. We now know by the monotone convergence theorem that our sequence {SN} converges, and that our corresponding series P∞ n=1 an converges.

Theorem

Informally, the monotone convergence theorem states that if a sequence is increasing and bounded above by a supremum, then the sequence will converge to the supremum. On the other hand, if a sequence is decreasing and is bounded below by an inﬁmum, it will converge to the inﬁmum.

Now, what if our integral diverges? Consider the plot below:

Figure 5.2: Plot of the left Riemann sums of an arbitrary monotonically decreasing function deﬁned on the interval [1, ∞]. The width of the rectangles is a constant 1.

In this case, the approximate area under the curve on the interval [1, N] given by the Riemann sum is an overestimate. Therefore,

Z N

1 f(x) dx < N−1 X n=1 f(n)

Since an = f(n),

Z N

1 f(x) dx < SN−1 (5.10)

If the integral diverges, as N →∞, then

Z N

1 f(x) dx →∞

(5.10) then shows that SN →∞as well. Since the sequence of partial sums is divergent, so is the corresponding series, P∞ n=1 an.

5.2.4 The Root Test

Description. Let {an}∞ n=1 be a sequence of real numbers. Deﬁne:

L = lim n→∞ np |an|

And,

S = ∞ X n=1 an

We then have:

1. If L < 1, then the series S is absolutely convergent.

2. If L > 1, then the series S diverges.

3. If L = 1, then the root test is inconclusive. In other words, S can be absolutely convergent, conditionally convergent, or divergent.

Proof. Consider when L < 1. Let r be some number such that L < r < 1. Because

L = lim n→∞ np |an|

We can write:

np |an| < r =⇒rn >|an|

For some n ≥N and suﬃciently large N. Since r < 1, the series:

∞ X

n=N rn

Converges. Because rn >|an| for all n ≥N, the series

∞ X

n=N |an|

Also converges by the comparison test. Therefore, the series

∞ X n=1 an = N−1 X n=1 |an| + ∞ X

n=N |an|

Converges since PN−1 n=1 |an| is a ﬁnite sum of ﬁnite terms.

Now, consider the case when L > 1. For some suﬃciently large N, any n ≥N satisﬁes:

np |an| > 1

=⇒|an| > 1

Hence,

lim n→∞|an| > 0

∴lim n→∞an̸ = 0

We can therefore conclude that the series P∞ n=1 an diverges since the sequence {an}∞ n=1 does not converge to 0.

The case when L = 1 is inconclusive, similar to what we saw in the ratio test. To show this, we simply need the two sequences we have provided in (5.6):

{an}∞ n=1 = 1 n {bn}∞ n=1 = (−1)n n

And their corresponding series,

∞ X n=1 1 n =⇒Diverges ∞ X n=1 (−1)n n =⇒Converges

Since

lim n→∞ np |an| = lim n→∞ np |bn| = 1

We know that the case L = 1 is inconclusive.

Note that the root test is stronger than the ratio test.

5.2.5 Dirichlet’s Test

The reader equipped with a standard knowledge of calculus should already be familiar with the traditional methods of proving convergence: ratio test, integral test, direct comparison, etc. These methods, although powerful, are sometimes obsolete to series evaluated here. One powerful technique is Dirichlet’s test. Dirichlet’s test, named after the German mathematician Peter Dirichlet, is a powerful method for testing the convergence of series4.

4Demonstration d’un theoreme d’Abel. Journal de mathematiques pures et appliquees 2nd series, tome 7 (1862), p. 253-255 Archived 2011-07-21 at the Wayback Machine.

Theorem

Dirichlet’s test states that if {an}∞ n=1 is a sequence of real numbers and {bn}∞ n=1 is a sequence of complex numbers satisfying that:

- | n→∞an = 0 | lim

- an+1 ≤an

- Pk n=1 bn ≤L for all k ∈N Where L is a constant, then the series

∞ X n=1 anbn

Converges. Notice that if bn = (−1)n, then Dirichlet’s test is simply the alternating series test often encountered in introductory calculus courses.

5.3 Interchanging Summation and Integration

Regarding series and integrals, one must be very careful in interchanging the two. In general, for an inﬁnite sequence of functions {fn},

Z X n fn dx̸ = X n Z fn dx (5.11)

Notice the word "inﬁnite." You might be wondering why ﬁnite series get a pass, which is due to the additive property of integrals. However, since ∞is not a number, when we write an inﬁnite sum we are eﬀectively taking the limit as the bound of the sum

approaches inﬁnity. Without loss of generality, let {fn} begin at n = 1. (5.11) is then eﬀectively:

Z lim N→∞ N X n=1 fn dx̸ = lim N→∞ N X n=1 Z fn dx

It is the interchange of the limit and the integral we are concerned with. Even though in most cases the interchange is valid, one must still be careful. For example,

∞ X n=0 Z 2π

0 sin(x + n) dx (5.12)

= ∞ X n=0 −cos(x + n) 2π 0

∞ X n=0 ( cos(x) −cos(x + 2π))

= ∞ X n=0 0 = 0

Now, consider interchanging summation and integration in (5.12) to give:

Z 2π

0 ∞ X n=0 sin(x + n) dx

Since

∞ X n=0 sin(x + n)

Diverges for all x, the integral diverges as well. Well, this is contradictory! This example serves as one of many in which the interchange is not valid.

But, what criteria did our example in (5.12) not meet? Instead of investigating each case of (5.11), we can present a general theorem for any sequence of functions {fn} on any interval I. One such theorem is the Lebesgue dominated convergence theorem.

Theorem

Let {fn}∞ n=1 be a sequence of Lebesgue integrable functions that converge to a limit function f almost everywhere on an interval I. Suppose there exists some Lebesgue integrable function g such that |fn| < g almost everywhere on I and for all n ∈N. Then, f is Lebesgue integrable on I and

lim n→∞ Z

I fn(x) dx = Z

I lim n→∞fn(x) dx = Z

I f(x) dx

This theorem is perhaps the most hefty in the book, so let us break it down. First oﬀ, what is meant by a "Lebesgue integrable function"?

Although the general deﬁnition requires a sizeable amount of measure theory, we will present a deﬁnition that will do for all the examples we deal with in this book. We ﬁrst need to establish the notion of a measurable function. In our case, we are trying to employ the Lebesgue measure. A measure can be intuitively understood as the "size" of a set. It is a way of systematically assigning numbers to sets to represent their sizes.

The Lebesgue measure is the measure that coincides most with general notions of "size." For example, the set of all points in [0, 1] has Lebesgue measure equal to its length on the number line, which is 1. Since we are only dealing with intervals, we can simply say that an interval [a, b] has a Lebesgue measure b −a. For two dimensional intervals, [a, b] × [c, d], it coincides with area.

If we are using the Lebesgue deﬁnition of measure, then we can say a function f is measurable on I if f is continuous on I.

Theorem

If f(x) is a bounded function deﬁned on some closed interval I such that

Z

I f(x) dx

Exists in the Riemann sense, then f is also Lebesgue integrable.

Now, on to the deﬁnition of almost everywhere. Intuitively, a property that holds almost everywhere is simply just that. Formally, this notion can be expressed by using the concept of measure. If a property holds almost everywhere on an interval I, the measure of the set where the property does not hold is 0. This serves us by letting us deal with functions diverging at endpoints.

Now, we will present a series reformulation of the dominated convergence theorem.

Theorem

Let {fn}∞ n=1 be a sequence of Lebesgue integrable functions such that each fn is nonnegative on I and the sum

∞ X n=1 fn(x)

Converges almost everywhere on I to a limit function f. Suppose there exists some Lebesgue integrable function g such that f(x) ≤g(x) almost everywhere on I. Then, f is Lebesgue integrable on I and

Z

I f(x) dx = Z

I ∞ X n=1 fn(x) dx = ∞ X n=1 Z

I fn(x) dx

To see this in action, consider the integral

I = Z 1

0 dx 1 + x This integral trivially converges to ln 2. But, perhaps we want to substitute the power series expansion

1 1 + x = ∞ X

k=0 (−1)kxk

To get

I = Z 1

0 ∞ X

k=0 (−1)kxk dx

= Z 1

0 lim n→∞ n X

k=0 (−1)kxk dx

Now, is the interchange here justiﬁed? Well, all terms of the sequence

{fn} = n X

k=0 (−1)kxk

Are nonnegative. Moreover, the sequence does converge almost everywhere on [0, 1] to 1 1 + x. It does not converge at x = 1. Moreover, f(x) is "dominated" by g(x) = 1, i.e.

n X

k=0 (−1)kxk ≤1

Therefore, we are jusiﬁed in interchanging the limit (inﬁnite summation) and integral! In doing so we obtain:

I = lim n→∞ n X

k=0 Z 1

0 (−1)kxk dx

= lim n→∞ n X

k=0 (−1)k k + 1

Which is the alternating harmonic series that equals the same value of ln 2.
