# Fractional Part Integrals

Chapter 8

Fractional Part Integrals

233

8.1 Introduction

In this chapter, we will be dealing with integrals that contain the fractional part function.

Deﬁnition

The fractional part function, usually denoted as {·} is deﬁned as follows:

{x} = x −⌊x⌋ | x ≥0 | (8.1)

Where ⌊·⌋denotes the ﬂoor function (See below for deﬁnition). For example, {1.5} = .5. The fractional part function is deﬁned for negative x, but the deﬁnitions vary.

Deﬁnition

The ﬂoor function, usually denoted as ⌊·⌋, is deﬁned as the greatest integer less than or equal to x. Similarly, the ceiling function, usually denoted ⌈x⌉, is deﬁned as the least integer greater than or equal to x. Equivalently,

⌊x⌋= max{n ∈Z | n ≤x} (8.2)

⌈x⌉= min{n ∈Z | n ≥x} (8.3)

The results that these integrals give rise to are mind-blowing! The essence in solving problems like the ones in this chapter is converting them to inﬁnite sums of consecutive integrals which we can manage. Although these integrals are not a primary area of research, they have a chapter dedicated to them since they develop the skill of using series to evaluate integrals.

8.2 Some Problems

We begin with the most basic of fractional part integrals:

Example 1: Evaluate Z n

0 {x} dx for n ∈N.

First, we will take a look at the graph of y = {x}.

Figure 8.1: Case when n = 10

Notice that each line is simply y = x shifted along the x axis. This is rather obvious from the deﬁnition of the fractional part function. Consider some x ∈[k, k + 1), it is easy to see that

{x} = x −⌊x⌋= x −k

Therefore, the integral in our example is equivalent to a sum of integrals with intervals [k, k + 1) from k = 0 to k = n −1. Translating these words into math we have

I = Z n

0 {x} dx = n−1 X

k=0 Z k+1

k (x −k) dx

= 1 2 n−1 X

k=0 1 = n 2

Notice the strategy in solving these integrals. Since the fractional part, ﬂoor, and ceiling functions are piece-wise functions, we can think about their deﬁnite integrals (or the area under their curves) as a sum of consecutive areas. In other words, the principal aim when cracking these fractional part integrals is to transform them to sums of integrals without fractional parts.

Now that we know how to approach such types of integrals, let us delve a little deeper.

Example 2: Evaluate Z n

0 {x}⌊x⌋dx for n ∈N.

Figure 8.2: Try to decipher the pattern from this graph to solve the integral.

Recall the deﬁnition of the fractional part:

{x} = x −⌊x⌋

From the previous example, we know that for some x ∈[k, k + 1), {x} = x −k. We also know that on that same interval, ⌊x⌋= k. Therefore,

I = Z n

0 {x}⌊x⌋dx = Z 1

0 (x −0)(0) dx + Z 2

1 (x −1)(1) dx + · · ·

= n−1 X

k=0 Z k+1

k k(x −k) dx

= n−1 X

k=0 " kx2 2 −k2x #k+1

k

= n−1 X

k=0 k 2

= 1 2 n−1 X

k=0 k = n(n −1) 4

Example 3: Evaluate Z ∞

0 {x}⌊x⌋ ⌈x⌉dx

Solution

As always, we will break this integral into a sum of integrals. However, now we are dealing with an inﬁnite sum!

I = ∞ X n=0 Z n+1

n {x}⌊x⌋ ⌈x⌉ dx

Figure 8.3: Graph of y = {x}⌊x⌋ ⌈x⌉

= ∞ X n=0 Z n+1

n {x}n n + 1 dx

= ∞ X n=0 Z n+1

n (x −n)n n + 1 dx

Notice that we can substitute x −n →x to get:

I = ∞ X n=0 Z 1

0 xn n + 1dx

= ∞ X n=0 1 (n + 1)2

∴I = ∞ X n=1 1 n2 = ζ(2) = π2 6

Example 4: Evaluate Z 1

0 1 x dx

Figure 8.4: Graph of y = n 1 x o

This integral is part of a well-known and beautiful result in mathematics1. We begin solving this integral by substituting u = 1 x, dx = −du u2 . We then have

I = Z 1

0 1 x dx

= Z ∞

1 {u} u2 du

Notice that we can break down the integral above into a consecu-

1Havil, J. Gamma: Exploring Euler’s Constant. Princeton, NJ: Princeton University Press, pp. 109-111, 2003.

tive sum of integrals.

I = ∞ X n=1 Z n+1

n u −n u2 du

= ∞ X n=1 Z n+1

n du u −n Z n+1

n du u2 !

Which evaluates to

I = ∞ X

k=1 ln n + 1 n − 1 n + 1 !

Recall the deﬁnition of the Euler-Mascheroni constant (See (1.8)):

γ = lim k→∞(Hk −ln k)

We can replace ln k by ln(k + 1) since limk→∞ln(k + 1) −ln k = 0. Thus,

γ = lim k→∞ Hk −ln(k + 1)

Notice that ln(k + 1) can be represented by a telescoping sum:

ln(k + 1) = k X n=1 ln(n + 1) −ln n = k X n=1 ln n + 1 n

Plugging the sum above into the expression for γ then gives

γ = lim k→∞ 

 k X n=1 1 n − k X n=1 ln n + 1 n  

= lim k→∞ k X n=1 1 n −ln n + 1 n !

This well-known result is due to Euler. The expression we obtained for I is then:

I = ∞ X

k=1 ln n + 1 n − 1 n + 1 ! = 1 −γ (8.4)

Example 5: Evaluate Z 1

0 1 3√x dx

Figure 8.5: Graph y = | 3√x | 1

We can generalize this for any root. Deﬁne

Ik = Z 1

0 1 k√x dx

Where k > 1. Substituting x = 1 tk , dx = − | tk+1 du gives | k

Ik = k Z ∞

1 {t} tk+1 dt As usual, we will break this integral up into a sum of consecutive integrals

Ik = k ∞ X n=1 Z n+1

n t −n tk+1 dt

Evaluating the integral and simplifying a bit,

Ik = k 

 1 1 −k ∞ X n=1 1 (n + 1)k−1 − 1 nk−1

+ 1 k ∞ X n=1 n 1 (n + 1)k −1 nk  

Notice that the ﬁrst sum is telescoping:

∞ X n=1 1 (n + 1)k−1 − 1 nk−1 = 1 2k−1 − 1 1k−1 ! +

1 3k−1 − 1 2k−1 ! + 1 4k−1 − 1 3k−1 ! + · · ·

= lim n→∞ − 1 1k−1 + 1 nk−1

= −1

Therefore,

Ik = k k −1 + ∞ X n=1 n 1 (n + 1)k −1 nk

Notice that the sum above is

S = ∞ X n=1 n 1 (n + 1)k −1 nk = 1 1 2k −1 1k + 2 1 3k −1 2k

+ 3 1 4k −1 3k + · · ·

We can regroup the terms in the sum without changing its value (Since it is absolutely convergent for k > 1):

S = −1 1k + 1 2k −2 · 1 2k + 2 · 1 3k −3 · 1 3k + · · ·

Each n−1 | nk gets | n nk subtracted from it. We therefore have:

S = − 1 1k + 1 2k + 1 3k + · · · = −ζ(k) Plugging S back in we get Z 1

0 1 k√x dx = k k −1 −ζ(k) (8.5)

To evaluate our integral, we simply substitute k = 3 to obtain: Z 1

0 1 3√x dx = 3 2 −ζ(3)

Example 6: Evaluate Z ∞

1 {x} xn dx for n > 2.

Figure 8.6: Graph of y = {x} x3

We begin by substituting {x} = x −⌊x⌋.

=⇒I = Z ∞

1 x −⌊x⌋ xn dx

= Z ∞

1 dx xn−1 − Z ∞

1 ⌊x⌋ xn dx

The ﬁrst integral is trivial to evaluate. Notice that we can rewrite the second integral as an inﬁnite sum of consecutive integrals

I = 1 n −2 − ∞ X

k=1 Z k+1

k k xn dx

We have already evaluated a similar integral in (8.5). Therefore,

I = Z ∞

1 {x} xn dx = 1 n −2 −ζ(n −1) n −1 (8.6)

Example 7: Evaluate Z 1

0 1 k k√x dx for k > 1.

Figure 8.7: Graph of y = n 1 2√x o

We begin by substituting u = k k√x, dx = uk−1 kk−1 du,

I = Z 1

0 1 k k√x dx = 1 kk−1 Z k

0 1 u uk−1du

Substituting y = 1 u, du = −dy y2 ,

I = 1 kk−1 Z ∞ 1 k {y} yk+1 dy

Recall the integral we dealt with in (8.5),

Ik = Z 1

0 1 k√x dx

Which transforms into

Ik = k Z ∞

1 {t} tk+1 dt = k k −1 −ζ(k)

Through the substitution x = 1 tk . We can then use our result from that example to obtain:

I = 1 kk−1 Z ∞ 1 k {y} yk+1 dy

= 1 kk−1 

 Z 1 1 k {y} yk+1 dy + Z ∞

1 {y} yk+1 dy | | {z | } Ik/k 



= 1 kk−1 "Z 1 1 k {y} yk+1 dy + 1 k −1 −ζ(k) k #

Notice that for y ∈ h k, 1 | 1 | , {y} = y. Therefore,

I = 1 kk−1 "Z 1 1 k dy yk + 1 k −1 −ζ(k) k #

= 1 kk−1 " kk−1 −1 k −1 + 1 k −1 −ζ(k) k #

= 1 kk−1 " kk−1 k −1 −ζ(k) k #

Which ﬁnally evaluates to

I = Z 1

0 1 k k√x dx = 1 k −1 −ζ(k) kk

Example 8: Evaluate Z 1

0 {2x} x 1 x dx

Figure 8.8: Graph of y = {2x} x 1 x

Notice that when x ∈ h 0, 1 2 , {2x} = 2x and when x ∈ h 1 | 2, 1 | ,

{2x} = 2x −1. Thus, we can split our desired integral into two separate integrals:

I = Z 1

0 1 x {2x}dx x

= Z 1 2

0 (2x) 1 x dx x + Z 1 1 2 (2x −1) 1 x dx x

= 2 Z 1 2

0 1 x dx + 2 Z 1 1 2 1 x dx − Z 1 1 2 1 x dx x

We can combine the ﬁrst two integrals to get:

I = 2 Z 1

0 1 x dx − Z 1 1 2 1 x dx x

We have already evaluated the ﬁrst integral in (8.4). In regards to the second integral, notice that when x ∈ 1 | 2, 1 | i | , | n | 1 x o = 1 x −1 by the deﬁnition of the fractional part function. Thus,

Z 1 1 2 1 x dx x = Z 1 1 2 1 x −1 x dx

= Z 1 1 2 dx x2 − Z 1 1 2 dx x

= 1 −ln 2

Thus,

I = 2 (1 −γ) −(1 −ln 2)

= 1 + ln 2 −2γ

Example 9: Evaluate Z ∞

1 {x} −1 2 x dx

Figure 8.9: Graph of y = {x}−1 2 x

By the deﬁnition of the fractional part function,

I = Z ∞

1 x −⌊x⌋−1 2 x dx

We can transform this integral into a sum of integrals with intervals [k, k + 1] so we can get rid of the ﬂoor function

I = ∞ X

k=1 Z k+1

k x −⌊x⌋−1 2 x dx

= ∞ X

k=1 Z k+1

k x −k −1 2 x dx

In evaluating the integral above we obtain

I = ∞ X

k=1 " k + 1 2 ln k − k + 1 2 ln(k + 1) + 1 #

Notice that we can add ln k −ln k to get:

I = ∞ X

k=1 " k + 1 −1 + 1 2 ln k − k + 1 2 ln(k + 1) + 1 #

= lim N→∞ N X

k=1 " 1 + ln k + k −1 + 1 2 ln k − k + 1 2 ln(k + 1) #

(8.7)

We can split (8.7) into two the limit of two summations:

I = lim N→∞ 

 N X

k=1 (1 + ln k)

+ N X

k=1 k −1 + 1 2 ln k − k + 1 2 ln(k + 1) !

| | {z | } Telescoping Sum 



= lim N→∞ N + ln N! − N + 1 2 ln(N + 1) !

This looks like an opportunity to use Stirling’s formula (See (1.6)). However, we ﬁrst need to convert our expression into one logarithm.

I = lim N→∞ ln eN + ln N! −ln (N + 1)N+ 1 2

= lim N→∞ln N! eN (N + 1)N+ 1 2 !

Since N →∞, we can use (1.6) to get

I = lim N→∞ln 

   eN N e N √ 2πN (N + 1)N+ 1 2 

  

= lim N→∞ln NN+ 1 2 √ 2π (N + 1)N+ 1 2 !

= lim N→∞ln 

   √ 2π

1 + 1 N N+ 1 2 

  

By the deﬁnition of e,

e = lim x→∞ 1 + 1 x x

We have

I = lim N→∞ln √ 2π e !

= ln √ 2π e !

We ﬁnally obtain that: Z ∞

1 {x} −1 2 x dx = ln √ 2π −1

Example 10: Evaluate Z 1

0 1 x x ln x dx

Figure 8.10: Graph of y = n 1 x o x ln x

Solution

Deﬁne a function

f(α) = Z 1

0 1 x xα−1dx

Diﬀerentiating under the integral,

f′(α) = Z 1

0 1 x xα−1 ln x dx

Our desired integral is then f′ (2). Let us ﬁrst evaluate f(α). Consider the substitution u = 1 x,

=⇒f(α) = Z ∞

0 {x} xα+1 dx

We have already evaluated this integral (See (8.6)). Therefore,

f(α) = 1 α −1 −ζ(α) α

And,

f′(α) = − 1 (α −1)2 −αζ′(α) −ζ(α) α2

= ζ(α) α2 − 1 (α −1)2 −ζ′(α) α

Plugging in α = 2 gives

f (2) = ζ (2) 4 −1 −ζ′ (2) 2

The value of ζ′(2) is:

ζ′(2) = − ∞ X

k=1 ln k k2 = −π2 6 12 ln A −γ −ln(2π) (8.8)

Where A denotes the Glaisher-Kinkelin constant.

Deﬁnition

The Glaisher-Kinkelin constant, usually denoted as A, is a constant that appears in many sums and integrals. It is be given by:

A = lim n→∞ K(n + 1) e−n2/4nn2/2+n/2+1/12 ≈1.282 (8.9)

Where K(·) denotes the K-function:

K(n) = n−1 Y

k=1 kk

(8.8) can be easily shown through Glaisher’s 1894 result:2

∞ Y

k=1 k 1 k2 = A12 2πeγ ! π2 6 (8.10)

Thus,

f(2) = π2 24 −1 −π2 12 12 ln A −γ −ln(2π)

2Glaisher, J. W. L. On the Constant which Occurs in the Formula for 11.22.33 . . . nn. Messenger Math. 24, 1-16, 1894.

8.3 Open Problems

Open Problem

Let n ≥3 be an integer. Calculate

Z

[0,1]n x1 x2 x2 x3 · · · xn x1 dx1 · · · dxn

Where Z [0,1]n ≡ Z 1

0 · · · Z 1

0 | | {z | } n times

Open Problem

Let n ≥3, k ≥1 be integers. Calculate

Z

[0,1]n 1 x1 + x2 + · · · + xn k dx1 · · · dxn

Where the open problems are due to Ovidiu Furdui’s book "Limits, Series, and Fractional Part Integrals: Problems in Mathematical Analysis"3. It is worth mentioning that many of the fractional part integrals outlined in this chapter can be found in Furdui’s book, along with solutions.

8.4 Exercise Problems

1) Evaluate Z n

0 {x2} dx for n ∈N.

3Furdui, O. (2013). Limits, Series, and Fractional Part Integrals: Problems in Mathematical Analysis. New York, NY: Springer.

2) Calculate Z 1

0 Z 1

0 x + y x −y dx dy

3) Find a closed form for Z 1

0 Z 1

0 (xy)2019 x y y x dxdy

4) Evaluate Z 1

0 x 1 x 1 x dx

5)

Challenge Problem

Evaluate

Z 1

0 v u u u t n 1 x o

1 − n 1 x o dx 1 −x

Hint: Use the integral deﬁnition of the gamma function.

Part III

A Study in the Special Functions

257

In this part, we will use our tools from the previous chapters to derive properties and representations of many special functions. After doing so, we will work through a collection of example problems with the aid of our new powerful tools.

This part will involve extensive use of the gamma, polygamma, beta, and Riemann zeta functions. Our aim is to explore their utility in series and integral problems as well as to establish a sense of familiarity with their properties and uses. These tools will then be used in our ﬁnal and culminating part of the book regarding applications in the mathematical sciences.
