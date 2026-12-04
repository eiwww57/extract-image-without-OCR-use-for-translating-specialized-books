# Sums of Simple Series

Chapter 4

Sums of Simple Series

135

4.1 Introduction

In this chapter, we will explore the evaluation of simple series. We will start with ﬁnite series and later invoke the concept of a limit to extend our formulas to inﬁnite series. This will be seen in action as we focus on telescoping series later in the chapter! To introduce our chapter, we can begin with the deﬁnition of summation.

Deﬁnition

Summation is the addition of a sequence of numbers, called addends or summands. The result is their sum or total. A series is similar to a sum, but is often used to refer to summations of inﬁnite sequences.

4.2 Arithmetic and Geometric Series

We will start by a famous example provided by the story of the German mathematician Carl Freidrich Gauss in his mathematics class1. One day, Gauss’ teacher asked his class to add together all the numbers from 1 to 100, a task the teacher thought would occupy the students for quite some time. He was shocked when young Gauss quickly wrote down the correct answer!

The teacher could not understand how his student had calculated the sum so quickly, but the eight-year old Gauss pointed out that the problem was way simpler than the teacher imagined!

Example 1: Evaluate S = 100 X n=1 n

Solution

1Waltershausen, W. S. von, Gauß, C. F. (1994). Gauss zum Gedächtnis. Vaduz: Sändig Reprint Verlag.

Many reading this book are familiar with the formula to solve such a problem and perhaps the background of the aforementioned story as well. We begin by expanding S,

S = 1 + 2 + 3 + 4 · · · + 96 + 97 + 98 + 99 + 100

Gauss started by recognizing that one can pair the 1st and the 100th term, the 2nd and the 99th term, and so on to make a sum of 101.

S = (1 + 100) + (99 + 2) + (98 + 3) + (97 + 4) + · · ·

Now, there are 100 2 such sums equivalent to 101 in S. Therefore, our answer is:

S = 101 100 2 = 5050

The reader might recognize this as the formula

k X n=1 n = k(k + 1) 2

Example 2: Evaluate 10 X n=0 2n

Solution

We begin by expanding our sum,

S = 10 X n=0 2n = 1 + 2 + 4 + · · · + 210

Consider multiplying S by 2, or the common ratio.

2S = 2 + 4 + 8 + · · · 211

Subtracting 2S from S,

−S = 1 −211

S = 211 −1

Example 3: Evaluate k X n=0 rn for r̸ = 1 and ﬁnite k.

Solution

We can apply the same logic from our last example. Consider

S = k X n=0 rn = 1 + r + r2 + · · · + rk (4.1)

Multiplying (4.1) by r gives

rS = r + r2 + · · · + rk+1 (4.2)

As we have done previously, we can subtract (4.2) from (4.1) to get

S −rS = 1 −rk+1

(1 −r)S = 1 −rk+1

Therefore, k X n=0 rn = 1 −rk+1 1 −r (4.3)

Example 4: Evaluate ∞ X n=0 rn for |r| < 1.

Solution

By deﬁnition,

∞ X n=0 rn = lim k→∞ k X n=0 rn

Plugging in our result from (4.3),

∞ X n=0 rn = lim k→∞ 1 −rk+1 1 −r

Since |r| < 1, as k →∞, rk+1 = 0. Thus,

∞ X n=0 rn = 1 1 −r

It is now a good time to introduce some standard results. The sum of the ﬁrst N squares is:

N X n=1 n2 = N(N + 1)(2N + 1) 6

Figure 4.1: A geometric visualization of P∞ n=1 1 2n = 1. We begin with a rectangle with area 1 2 and divide it in half with each iteration. The resulting ﬁgure is a square of area 1!

Also, N X n=1 n3 = 

 N X n=1 n 

 2

= N2(N + 1)2 4

Both formulas can be easily proved by mathematical induction. The proofs for these formulas are left as an exercise for the reader. We also have a general formula for such sums known as Faulhaber’s formula2.

2Donald E. Knuth (1993). Johann Faulhaber and sums of powers. Mathematics of Computation. 61 (203): 277–294. arXiv:math.CA/9207222. doi:10.2307/2152953. JSTOR 2152953.

Theorem

In general,

N X n=1 nα = 1 α + 1 α X n=0 α + 1 n BnNα+1−n

Where Bn denotes the nth Bernoulli number.

Deﬁnition

The Bernoulli numbers, usually denoted as Bn, are a sequence of real numbers that satisfy the generating function

x ex −1 = ∞ X n=0 Bnxn n! (4.4)

These numbers have a deep relationship with many of the special functions discussed later in the book. Remarkably, these numbers can also be used to evaluate even zeta function values:

ζ(2n) = (−1)n−1 2π2nB2n 2(2n)!

4.3 Arithmetic-Geometric Series

We now have formulas for both geometric and arithmetic series, but what about series that are both? For example, the series

N X n=1 n · 4n

This type of series is known is an arithmetic-geometric series. Fortunately, there is a general formula for this series!

Theorem Let {an} = [a + (n −1)b]rn−1 be deﬁned as an arithmeticgeometric progression. Also, denote

SN = N X n=1 an = a+[a+b]r+[a+2b]r2+· · ·+[a+(N −1)b]rN−1

(4.5) As the Nth partial sum. We can then express SN as:

SN = br(1 −rN−1) (1 −r)2 + a −[a + (N −1)b]rN 1 −r (4.6)

Proof. Multiplying SN by r gives:

rSN = r N X n=1 an = ar+[a+b]r2+[a+2b]r3+· · ·+[a+(N−1)b]rN (4.7)

Subtracting (4.7) from (4.5) gives:

− SN = | a+ | [a + b]r+ | [a + 2b]r2+ | · · ·+ | [a + (N −1)b]rN−1 SNr = | 0+ | ar+ | [a + b]r2+ | · · ·+ | [a + (N −1)b]rN (1 −r)SN | =a | +br | +br2 | + · · · | +brN−1 | −[a + (N −1)b]rN

Notice that br + br2 + · · · + brN−1 is a geometric series. We can therefore write: (1 −r)SN = a + br(1 −rN−1) 1 −r −[a + (N −1)b]rN

∴SN = br(1 −rN−1) (1 −r)2 + a −[a + (N −1)b]rN 1 −r

What about inﬁnite arithmetic-geometric series? Before we try to derive the general case, we can get some intuition with an example.

Example 5: Evaluate ∞ X n=1 n 3n

Figure 4.2: Plot of the partial sums

Solution

Consider S = 1 | 3 + 2 | 9 + 3 27 + · · · (4.8)

Multiplying S by 1 3 gives

S | 3 = 1 | 9 + 2 | 27 + 3 81 + · · · (4.9)

Subtracting (4.9) from (4.8),

− S = 1 3+ 2 9+ 3 27+ 4 81+ · · ·

S 3 = 0+ 1 9+ 2 27+ 3 81+ · · · 2 3S = 1 3+ 1 9+ 1 27+ + 1 81 + · · ·

Notice that 2 3S is a geometric series with common ratio 1 3. Hence,

2 3S = ∞ X n=1 1 3n = 1 3 1 −1 3 = 1 2

∴S = 3 4

Notice that we can also use (4.6) to obtain a general form. We have the following theorem:

Theorem

∞ X n=1 [a + (n −1)b]rn−1 = br (1 −r)2 + a 1 −r (4.10)

For |r|< 1. If |r| ≥1, then:

∞ X n=1 [a + (n −1)b]rn−1

Diverges.

Proof. Notice that for |r| ≥1, the sequence {an} = [a+(n−1)b]rn−1 does not converge to 0,

lim n→∞[a + (n −1)b]rn−1 = ∞

Therefore, the sum of the terms of this sequence does not converge. However, for |r|< 1, the series converges by the ratio test, which will be discussed in the next chapter.

To begin, consider the equation for the partial sums of an arithmeticgeometric series,

SN = N X n=1 [a + (n −1)b]rn−1 = br(1 −rN−1) (1 −r)2 + a −[a + (N −1)b]rN 1 −r

By taking the limit as N →∞, we can obtain an expression for S:

S = lim N→∞SN = lim N→∞ br(1 −rN−1) (1 −r)2 + a −[a + (N −1)b]rN 1 −r rN →0 as N →∞because we are only considering |r|< 1. Also,

lim N→∞[a + (N −1)b]rN = 0

Which can be easily shown by L’Hopital’s rule. Therefore,

S = br (1 −r)2 + a 1 −r

Now, what about any series that is the product of multiple sequences? Is there a general formula? Unfortunately, there is no

"general" formula for any series. If that were to exist, many mathematicians would lose their job! However, we can get something almost as good: summation by parts.

4.4 Summation by Parts

By this point of this book, the reader should be familiar with integration by parts, which is proved in Chapter two.

There is a lesser-known discrete analogue to integration by parts called summation by parts, which is for sequences instead of functions.

Theorem

Let {an}∞ n=1 and {bn}∞ n=1 be two sequences. Also, denote

SN = N X n=1 an

As the Nth partial sum of the series P∞ n=1 an. We then have:

N X

n=k anbn = SNbN −Sk−1bk − N−1 X

n=k Sn (bn+1 −bn) (4.11)

This formula is useful not only in the evaluation of series, but also in proving the convergence or divergence of series.

Proof. Deﬁne

SN k = N X

n=k anbn

First, notice that: Sn −Sn−1 = an

Hence,

SN k = N X

n=k anbn = N X

n=k (Sn −Sn−1) bn

= N X

n=k Snbn − N X

n=k Sn−1bn

Expanding the expression above

SN k = Skbk + Sk+1bk+1 + Sk+2bk+2 + · · · + SNbN −(Sk−1bk + Skbk+1 + Sk+1bk+2 + · · · + SN−1bN)

We can pull the underlined terms to the outside to obtain

SN k = [SNbN −Sk−1bk] + Skbk + Sk+1bk+1 + Sk+2bk+2 + · · · SN−1bN−1 −(Skbk+1 + Sk+1bk+2 + · · · + SN−1bN) (4.12)

Notice that combining the expressions from the second and third line in (4.12) gives

S = [SNbN −Sk−1bk] + Sk(bk −bk+1) + Sk+1(bk+1 −bk+2) + · · · + SN−1(bN−1 −bN)

= [SNbN −Sk−1bk] + N−1 X

n=k Sn (bn −bn+1)

= [SNbN −Sk−1bk] − N−1 X

n=k Sn (bn+1 −bn)

Hence proved.

Example 6: Evaluate N X n=1 n · 2n

Figure 4.3: Plot of the partial sums when N = 10

Solution

We will apply (4.11) here,

N X

n=k anbn = SNbN −Sk−1bk − N−1 X

n=k Sn (bn+1 −bn)

Where

SN = N X n=1 an

Let an = 2n and bn = n. We therefore have:

SN = N X n=1 2n = 2(2N −1)

And S0 = 0. Thus,

SN = N X n=1 n · 2n = N · 2(2N −1) − *0 S0b1 − N−1 X n=1 2(2n −1) · (n + 1 −n)

= 2N(2N −1) − N−1 X n=1 2(2n −1)

= 2N(2N −1) −2 

 N−1 X n=1 (2n) − N−1 X n=1 1 



= 2N(2N −1) −2 | h | (2N −2) −N + 1 | i

= N · 2N+1 −2N −2N+1 + 4 + 2N −2

= 2N+1(N −1) + 2

Notice that we could have also applied the arithmetic-geometric progression formula in (4.6)!

Example 7: Given a fair standard 6-sided die, what is the expected number of rolls before getting a 6?

Solution

In this problem, we will consider the notion of an "expected value". Although many readers will be familiar with this concept already, it is conveniently deﬁned below:

Deﬁnition

Let X be a random variable, or a variable whose value depends on the outcome of a random phenomenon, with a ﬁnite number of possible values x1, x2, · · · , xN with probabilities p1, p2, · · · , pN, respectively. The expected value of X is deﬁned as:

E[X] = N X n=1 xnpn

For a random variable X with a countably inﬁnite number of values x1, x2, · · · with probabilities p1, p2, · · ·, respectively, such that the series P∞ n=1|xn| pn is convergent, the expected value of X is: E[X] = ∞ X n=1 xnpn (4.13)

The stipulation for the absolute convergence of the series P∞ n=1 xnpn is extremely important because of the Riemann rearrangement theorem (See (5.2)). There is much more to the notion of expected value, but this basic introduction will suﬃce for our purposes.

Let X be the number of dice rolls till the number 6 is obtained. Notice that the probability that the number 6 is obtained on any given roll of dice is 1 6 and the probability of getting any number but 6 is 1 −1 | 6 = 5 | 6.

The probability of the ﬁrst roll yielding the number 6 is 1 6, but the probability of the second roll yielding the number 6 is 5 6 · 1 6, as there is only a 5 6 chance that the second roll will happen. This is because for the second roll to happen, the ﬁrst roll must not yield a 6. We can continue this pattern such that for the Nth roll,

pN = 1 6 · 5 6 N−1

Note that X has a countably inﬁnite number of values, which are 1, 2, 3 · · · (1 roll, 2 rolls, etc.). Therefore,

E[X] = 1 · 1 6 + 2 · 1 6 · 5 6 1 + 3 · 1 6 · 5 6 2 + · · ·

= 1 6 ∞ X n=1 n 5 6 n−1

By (4.13). Notice that this is an arithmetic-geometric progression, which we have generalized in (4.10):

∞ X n=1 [a + (n −1)b]rn−1 = br (1 −r)2 + a 1 −r

We can evaluate our desired sum by setting a = 1, b = 1, r = 5 6. Thus,

E[X] = 1 6 ∞ X n=1 n 5 6 n−1

= 1 6 (30 + 6)

= 6

This means that the expected number of rolls till one obtains a 6 is six. This is intuitive as rolling the dice a large number of times, say 600 times, will yield about 600 6 = 100 6’s. Since the "gaps" between the occurrences of the number 6 sum up to 600 and there are about 100 6’s, the average "gap" is 6 rolls.

4.5 Telescoping Series

Deﬁnition

A telescoping series is a series whose partial sums only have a ﬁxed number of terms after cancellationa. This method of cancelling terms in partial sums is known as the method of diﬀerences. For inﬁnite series, one must take the limit of the partial sums. More formally, let {an}∞ n=1 be a sequence of real numbers, then

N X n=1 an −an−1 = aN −a0

If limn→∞an = 0, we can write:

∞ X n=1 an −an−1 = −a0

aThomson, B. S., Bruckner, J. B., Bruckner, A. M. (2008). Elementary real analysis. Upper Saddle River, NJ: Prentice-Hall.

What does this look like? Let’s take a dive!

Example 8: Find ∞ X n=1 1 n(n + 1)

Solution

Consider the partial fraction decomposition:

1 n(n + 1) = 1 n − 1 n + 1

We therefore have:

Figure 4.4: Plot of the partial sums

S = ∞ X n=1 1 n(n + 1) = ∞ X n=1 1 n − 1 n + 1

For telescoping series, it is often helpful to expand the partial sums of the series:

SN = 1 1 − 1 2 + 1 2 − 1 3 + 1 3 − 1 4 + · · · + 1 N − 1 N + 1

SN = 1 − 1 N + 1

Note that SN denotes the Nth partial sum. Therefore,

S = lim N→∞SN = 1

Example 9: Deﬁne a sequence {Fn}∞ n=0 such that the sequence obeys Fn = Fn−1 + Fn−2 and F0 = F1 = 1. This sequence is 1, 1, 2, 3, 5 · · · and is the well-known Fibonacci sequence. Evaluate ∞ X n=1 1 Fn−1Fn+1

Figure 4.5: Plot of the partial sums. Notice that the series converges very fast

Solution

Consider multiplying the summand by Fn Fn ,

S = ∞ X n=1 Fn Fn−1FnFn+1

Since Fn+1 = Fn + Fn−1 =⇒Fn = Fn+1 −Fn−1, we can write:

S = ∞ X n=1 Fn+1 −Fn−1 Fn−1FnFn+1

By partial fraction decomposition,

S = ∞ X n=1 1 FnFn−1 − 1 FnFn+1

Now, consider the partial sums of S,

SN = 1 F0F1 − 1 F1F2 ! + 1 F1F2 − 1 F2F3 ! + · · ·

+ 1 FN−1FN − 1 FNFN+1

= 1 F0F1 − 1 FNFN+1 = 1 − 1 FNFN+1

Taking the limit gives

S = lim N→∞SN = 1

Example 10: Deﬁne

SN = 1 42 −4 + 1 62 −4 + · · · + 1 (2N)2 −4

Find S10 and lim N→∞SN

Solution

As always, we will try to use the method of partial fraction decomposition for problems like these. Since the problem is asking for both the evaluation of SN for some arbitrary N as well as limN→∞SN, it would be wise to derive a general expression for any SN. We begin by expressing SN as:

Figure 4.6: Plot of the partial sums

SN = N X n=2 1 (2n)2 −4

= N X n=2 1 (2n −2)(2n + 2)

= N X n=2 1 4 1 2n −2 − 1 2n + 2

= 1 8 N X n=2 1 n −1 − 1 n + 1

= 1 8 "1 1 − 1 3 + 1 2 − 1 4 + 1 3 − 1 5 + 1 4 −1 6 + · · ·

+ 1 N −1 − 1 N + 1

It is easy to see that this sum telescopes, as only the terms 1 1, 1 | 2, −1 | N , and − | N+1 remain. Therefore, | 1

SN = 1 8 3 2 −1 N − 1 N + 1

= 1 8 3 2 − 2N + 1 N(N + 1)

=⇒S10 = 1 8 3 2 − 21 10 · 11 = 9 55 ≈0.164

And,

lim N→∞SN = 1 | 8 · 3 | 2 = 3 16 = .1875

Notice that our telescoping sum was not of the form

∞ X n=1 an −an−1

Instead, it was of the form

∞ X n=1 an −an−2

Since | n+1 and | 1 | 1 n−1 are two terms apart. In general, for any constant k ∈N+, the series

∞ X n=1 an −an−k

Telescopes.

Example 11: Find N X n=1 n · n!

Solution

Notice that:

(n + 1)! = n! (n + 1) = n · n! +n!

=⇒n · n! = (n + 1)! −n!

Hence,

S = N X n=1 n · n! = N X n=1 (n + 1)! −n!

= (2! −1! ) + (3! −2! ) + (4! −3! ) + · · · + (N + 1)! −N!

This sum telescopes,

∴S = (N + 1)! −1

4.6 Trigonometric Series

Many trigonometric series are also telescoping. The strategy in evaluating these series is to utilize one or more trigonometric identities from the list of trigonometric identities in this book.

Example 12:3 Evaluate ∞ X n=1 arctan 2 n2

Figure 4.7: Plot of the partial sums

Solution

Consider the trigonometric identity,

3This problem was proposed by Anglesio in 1993: J. Anglesio, Elementary problem 10292, Amer. Math. Monthly 100, (1993), 291. It also appears in J. W. L. Glaisher, A theorem in trigonometry, Quart. J. Math. 15, (1878), and in S. L. Loney, Plane Trigonometry, Part II, Cambridge University Press, Cambridge, 1893.

tan(x ± y) = tan x ± tan y 1 ∓tan x tan y

Substituting x →arctan x, y →arctan y gives:

tan(arctan x ± arctan y) = x ± y 1 ∓xy Taking the arctangent of both sides,

arctan x ± arctan y = arctan x ± y 1 ∓xy mod π (4.14)

Letting x = n + 1, y = n −1 gives:

arctan(n + 1) −arctan(n −1) = arctan 2 n2

Hence,

S = ∞ X n=1 arctan 2 n2

= ∞ X n=1 arctan(n + 1) −arctan(n −1)

We have to be careful here, as limN→∞arctan N̸ = 0. By inspecting the partial sums, we have:

SN = N X n=1 arctan(n + 1) −arctan(n −1)

= −arctan(0) −arctan(1) + arctan(N) + arctan(N + 1)

And, S = lim N→∞SN

= lim N→∞ h −arctan(0) −arctan(1) + arctan(N) + arctan(N + 1) i

= −π 4 + 2 lim N→∞[arctan N] = π −π 4 = 3π 4

Challenge Problem

Prove

∞ X n=1 arctan x2 n2 ! = π 4 −arctan 

  tanh | √ | πx 2

tan | √ | πx 2 

 

Note that the case x = √ 2 gives:

∞ X n=1 arctan 2 n2 = π 4 −arctan tanh (π) tan (π)

= π | 4 + π | 2 = 3π 4

Example 13: Evaluate ∞ X n=0 arctan 1 n2 + n + 1

Solution

Figure 4.8: Plot of the partial sums

From (4.14) we have:

arctan 1 n −arctan 1 n + 1 = arctan 

 n − | 1 | 1 n+1 1 + 1 n(n+1) 

 mod π

= arctan 

  1

n(n + 1) | 1 + | 1 n(n+1) 

 

= arctan 1 n2 + n + 1 Thus,

S = ∞ X n=0 arctan 1 n2 + n + 1

= arctan(1) + ∞ X n=1 arctan 1 n2 + n + 1

= π 4 + ∞ X n=1 arctan 1 n −arctan 1 n + 1 !

= π 4 + " lim N→∞arctan(1) −arctan 1 N + 1 #

= π 2

In this chapter, we saw how powerful our algebraic tools are in series. We also got a glimpse into how powerful calculus can be in the evaluation of series through our extensive use of the limit. In the next chapters, we will use the tools we built here to tackle more complex problems.

4.7 Exercise Problems

1) Prove that for any arithmetic series,

a1 + a2 + · · · + an = n(a1 + an) 2

2) Evaluate ∞ X n=1 1 n(n + 2)(n + 4)

3) Find the value of 2019 X n=1 1 + 2 + 3 + · · · + n 13 + 23 + 33 + · · · + n3

4) Find the value of k X n=1 n! (n2 + n + 1)

5) Prove that k X n=1 cos n < 1 2 sin 1/2 −1 2

Using telescoping series (Hint: Multiply the sum by 2 sin 1/2 and use the identity 2 sin α cos β = sin(α + β) + sin(α −β)).

6) Find the value of ∞ X n=0 sin3(3n) 3n (Hint: Use the identity sin 3x =

3 sin x −4 sin3 x).

7) Evaluate 2019 X n=1 ln n n2 + 3n + 2 (Hint: Factor and use the prop-

erties of logarithms to your advantage).

Part II

Series and Calculus

165
