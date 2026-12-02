# 11.10 Taylor and Maclaurin Series

Taylor and Maclaurin Series

In Section 11.9 we were able to find power series representations for a certain restricted class of functions, namely, those that can be obtained from geometric series. Here we investigate more general problems: Which functions have power series representations? How can we find such representations? We will see that some of the most important functions in calculus, such as e x and sin x, can be represented as power series.

■ Definitions of Taylor Series and Maclaurin Series We start by supposing that f is a function that can be represented by a power series

fsxd −c0 1 c1sx 2 ad 1 c2sx 2 ad2 1 c3sx 2 ad3 1 c4sx 2 ad4 1 ∙ ∙ ∙ |x 2 a| , R Let’s try to determine what the coefficients cn must be in terms of f. To begin, notice that if we put x −a in Equation 1, then all terms after the first one are 0 and we get

fsad −c0

By Theorem 11.9.2, we can differentiate the series in Equation 1 term by term:

f9sxd −c1 1 2c2sx 2 ad 1 3c3sx 2 ad2 1 4c4sx 2 ad3 1 ∙ ∙ ∙ |x 2 a| , R and substitution of x −a in Equation 2 gives

f9sad −c1

Now we differentiate both sides of Equation 2 and obtain

f 0sxd −2c2 1 2 3c3sx 2 ad 1 3 4c4sx 2 ad2 1 ∙ ∙ ∙ |x 2 a| , R Again we put x −a in Equation 3. The result is

f 0sad −2c2

Let’s apply the procedure one more time. Differentiation of the series in Equation 3 gives

f -sxd −2 3c3 1 2 3 4c4sx 2 ad 1 3 4 5c5sx 2 ad2 1 ∙ ∙ ∙ |x 2 a| , R and substitution of x −a in Equation 4 gives

f - sad −2 3c3 −3!c3

By now you can see the pattern. If we continue to differentiate and substitute x −a, we obtain

f sndsad −2 3 4 ∙ ∙ ∙ ncn −n!cn

Solving this equation for the nth coefficient cn, we get

cn − f sndsad n!

This formula remains valid even for n −0 if we adopt the conventions that 0! −1 and f s0d −f. Thus we have proved the following theorem. 11.10

1

2

3

4

5 Theorem If f has a power series representation (expansion) at a, that is, if

fsxd −o `

n−0 cnsx 2 adn |x 2 a| , R

then its coefficients are given by the formula cn − f sndsad n!

Substituting this formula for cn back into the series, we see that if f has a power series expansion at a, then it must be of the following form.

6 fsxd −o `

n−0 f sndsad n! sx 2 adn

−fsad 1 f9sad 1! sx 2 ad 1 f 0sad 2! sx 2 ad2 1 f - sad 3! sx 2 ad3 1 ∙ | ∙ | ∙

The series in Equation 6 is called the Taylor series of the function f at a (or about a or centered at a). For the special case a −0 the Taylor series becomes

7 fsxd −o `

n−0 f snds0d n! x n −fs0d 1 f9s0d 1! x 1 f 0s0d 2! x 2 1 ∙ | ∙ | ∙

This case arises frequently enough that it is given the special name Maclaurin series.

NOTE 1 When we find a Taylor series for a function f, there is no guarantee that the sum of the Taylor series is equal to f. Theorem 5 says that if f has a power series representation about a, then that power series must be the Taylor series of f. There exist functions that are not equal to the sum of their Taylor series, such as the function given in Exercise 96.

NOTE 2 The power series representation at a of a function is unique, regardless of how it is found, because Theorem 5 states that if f has a power series representation fsxd − cnsx 2 adn, then cn must be f sndsadyn!. Thus all the power series representations we developed in Section 11.9 are in fact the Taylor series of the functions they represent.

EXAMPLE 1 We know from Equation 11.9.1 that the function fsxd −1ys1 2 xd has a power series representation

1 1 2 x −o `

n−0 x n −1 1 x 1 x 2 1 x 3 1 ∙ ∙ ∙ |x| , 1 Taylor and Maclaurin The Taylor series is named after the English mathematician Brook Taylor (1685–1731) and the Maclaurin series is named in honor of the Scottish mathematician Colin Maclaurin (1698–1746) despite the fact that the Maclaurin series is really just a special case of the Taylor series. But the idea of representing particular functions as sums of power series goes back to Newton, and the general Taylor series was known to the Scottish mathematician James Gregory in 1668 and to the Swiss mathematician John Bernoulli in the 1690s. Taylor was apparently unaware of the work of Gregory and Bernoulli when he published his discoveries on series in 1715 in his book Methodus incrementorum directa et inversa. Maclaurin series are named after Colin Maclaurin because he popularized them in his calculus textbook Treatise of Fluxions published in 1742.

According to Theorem 5, this series must be the Maclaurin series of f with coefficients cn given byf snds0dyn!. To confirm this, we compute

fsxd − 1 1 2 x fs0d −1

f9sxd − 1 s1 2 xd2 f9s0d −1

f 0sxd − 1 ? 2 s1 2 xd3 f 0s0d −1 ? 2

f -sxd −1 ? 2 ? 3 s1 2 xd4 f -s0d −1 ? 2 ? 3

and, in general,

f sndsxd − n! s1 2 xdn11 f snds0d −n! Thus cn −f snds0d n! −n! n! −1 and, from Equation 7,

1 1 2 x −o `

n−0 f snds0d n! x n −o `

n−0 x n ■

EXAMPLE 2 For the function fsxd −e x, find the Maclaurin series and its radius of convergence. SOLUTION If fsxd −e x, then f sndsxd −e x, so f snds0d −e 0 −1 for all n. Therefore the Taylor series for f at 0 (that is, the Maclaurin series) is

o `

n−0 f snds0d n! x n −o `

n−0 x n | n! −1 1 x | 1! 1 x 2 | 2! 1 x 3 3! 1 ∙ ∙ ∙

To find the radius of convergence we let an −x nyn!. Then Z an11 an Z −Z x n11 sn 1 1d! n! x n Z − |x| n 1 1 l 0 , 1

so, by the Ratio Test, the series converges for all x and the radius of convergence is R −`. ■

■ When Is a Function Represented by Its Taylor Series? From Theorem 5 and Example 2 we can conclude that if we know that e x has a power series representation at 0, then this power series must be its Maclaurin series

e x −o `

n−0 x n n!

So how can we determine whether e x does have a power series representation?

Let’s investigate the more general question: under what circumstances is a function equal to the sum of its Taylor series? In other words, if f has derivatives of all orders, when is it true that fsxd −o `

n−0 f sndsad n! sx 2 adn

As with any convergent series, this means that fsxd is the limit of the sequence of partial sums. In the case of the Taylor series, the partial sums are

Tnsxd −o n

i−0 f sidsad i! sx 2 adi

−fsad 1 f9sad 1! sx 2 ad 1 f 0sad 2! sx 2 ad2 1 ∙ ∙ ∙1 f sndsad n! sx 2 adn

Notice that Tn is a polynomial of degree n called the nth-degree Taylor polynomial of f at a. For instance, for the exponential function fsxd −e x, the result of Example 2 shows that the Taylor polynomials at 0 (or Maclaurin polynomials) with n −1, 2, and 3 are T1sxd −1 1 x T2sxd −1 1 x 1 x 2 2! T3sxd −1 1 x 1 x 2 2! 1 x 3 3!

The graphs of the exponential function and these three Taylor polynomials are drawn in Figure 1. In general, fsxd is the sum of its Taylor series if fsxd −lim nl` Tnsxd If we let Rnsxd −fsxd 2 Tnsxd so that fsxd −Tnsxd 1 Rnsxd then Rnsxd is called the remainder of the Taylor series. If we can somehow show that lim n l ` Rnsxd −0, then it follows that lim nl` Tnsxd −lim nl` f fsxd 2 Rnsxdg −fsxd 2 lim nl` Rnsxd −fsxd

We have therefore proved the following theorem.

8 Theorem If fsxd −Tnsxd 1 Rnsxd, where Tn is the nth-degree Taylor polynomial of f at a , and if lim nl` Rnsxd −0 for |x 2 a| , R, then f is equal to the sum of its Taylor series on the interval |x 2 a| , R.

In trying to show that lim n l ` Rnsxd −0 for a specific function f, we usually use the following theorem.

9 Taylor’s Inequality If | f sn11dsxd| < M for |x 2 a| < d, then the remainder Rnsxd of the Taylor series satisfies the inequality

|Rnsxd| < | sn 1 1d! |x 2 a| | M n11 for |x 2 a| < d 0 x y y=´

y=T£(x)

(0, 1) y=T™(x)

y=T¡(x) y=T™(x)

y=T£(x)

FIGURE 1

As n increases, Tnsxd appears to approach e x in Figure 1. This suggests that e x is equal to the sum of its Taylor series.

PROOF We first prove Taylor’s Inequality for n −1. Assume that | f 0sxd| < M. In particular, we have f 0sxd < M, so for a < x < a 1 d we have

y | a f 0std dt < y | x | x a M dt

An antiderivative of f 0 is f9, so by Part 2 of the Fundamental Theorem of Calculus, we have f9sxd 2 f9sad < Msx 2 ad or f9sxd < f9sad 1 Msx 2 ad

Thus y | a f9std dt < y | x | x a f f9sad 1 Mst 2 adg dt

fsxd 2 fsad < f9sadsx 2 ad 1 M sx 2 ad2 2

fsxd 2 fsad 2 f9sadsx 2 ad < M 2 sx 2 ad2

But R1sxd −fsxd 2 T1sxd −fsxd 2 fsad 2 f9sadsx 2 ad. So

R1sxd < M 2 sx 2 ad2

A similar argument, using f 0sxd > 2M, shows that

R1sxd > 2 M 2 sx 2 ad2

So |R1sxd| < M 2 |x 2 a| 2

Although we have assumed that x . a, similar calculations show that this inequality is also true for x , a. This proves Taylor’s Inequality for the case where n −1. The result for any n is proved in a similar way by integrating n 1 1 times. (See Exercise 95 for the case n −2.) ■

NOTE In Section 11.11 we will explore the use of Taylor’s Inequality in approximating functions. Our immediate use of it is in conjunction with Theorem 8.

When we apply Theorems 8 and 9 it is often helpful to make use of the following fact.

10 lim nl` x n n! −0 for every real number x

This is true because we know from Example 2 that the series x nyn! converges for all x and so its nth term approaches 0. Formulas for the Taylor Remainder Term As alternatives to Taylor’s Inequality, we have the following formulas for the remainder term. If f sn11d is continuous on an interval I and x [ I, then Rnsxd −1 n! y x a sx 2 tdnf sn11dstd dt

This is called the integral form of the remainder term. Another formula, called Lagrange’s form of the remainder term, states that there is a number z between x and a such that Rnsxd −f sn11dszd sn 1 1d! sx 2 adn11 This version is an extension of the Mean Value Theorem (which is the case n −0). Proofs of these formulas, together with discussions of how to use them to solve the examples of Sections 11.10 and 11.11, are given on the website www.StewartCalculus.com Click on Additional Topics and then on Formulas for the Remainder Term in Taylor series.

EXAMPLE 3 Prove that e x is equal to the sum of its Maclaurin series. SOLUTION If fsxd −e x, then f sn11dsxd −e x for all n. If d is any positive number and |x| < d, then | f sn11dsxd| −e x < e d. So Taylor’s Inequality, with a −0 and M −e d, says that |Rnsxd| < e d sn 1 1d! |x| n11 for |x| < d

Notice that the same constant M −e d works for every value of n. But, from Equa­ tion 10, we have

lim nl` e d sn 1 1d! | x | n11 −e d lim nl` | x | n11 sn 1 1d! −0

It follows from the Squeeze Theorem that lim n l ` |Rnsxd| −0 and therefore lim n l ` Rnsxd −0 for all values of x. By Theorem 8, e x is equal to the sum of its Maclaurin series, that is,

11 e x −o `

n−0 x n n! for all x  ■

In particular, if we put x −1 in Equation 11, we obtain the following expression for the number e as a sum of an infinite series:

12 e −o `

n−0 1 | n! −1 1 1 | 1! 1 1 | 2! 1 1 3! 1 ∙ ∙ ∙

EXAMPLE 4 Find the Taylor series for fsxd −e x at a −2. SOLUTION We have f snds2d −e 2 and so, putting a −2 in the definition of a Taylor series (6), we get o `

n−0 f snds2d n! sx 2 2dn −o `

n−0 e 2 n! sx 2 2dn

Again it can be verified, as in Example 2, that the radius of convergence is R −`. As in Example 3 we can verify that lim n l ` Rnsxd −0, so

13 e x −o `

n−0 e 2 n! sx 2 2dn for all x ■

We have two power series expansions for e x, the Maclaurin series in Equation 11 and the Taylor series in Equation 13. The first is better if we are interested in values of x near 0 and the second is better if x is near 2.

■ Taylor Series of Important Functions In Examples 2 and 4 we developed power series representations of the function e x, and in Section 11.9 we found power series representations for several other functions, including ln s1 1 xd and tan21x. We now find representations for some additional important functions, including sin x and cos x. With the help of computers, researchers have now accurately computed the value of e to trillions of decimal places.

EXAMPLE 5 Find the Maclaurin series for sin x and prove that it represents sin x for all x.

SOLUTION We arrange our computation in two columns:

fsxd −sin x fs0d −0

f9sxd −cos x f9s0d −1

f 0sxd −2sin x f 0s0d −0

f -sxd −2cos x f -s0d −21

f s4dsxd −sin x f s4ds0d −0

Since the derivatives repeat in a cycle of four, we can write the Maclaurin series as follows: fs0d 1 f9s0d 1! x 1 f 0s0d 2! x 2 1 f -s0d 3! x 3 1 ∙∙∙

− x 2 x 3 | 3! 1 x 5 | 5! 2 x 7 7! 1 ∙∙∙−o `

n−0 s21dn x 2n11 s2n 1 1d!

Since f sn11dsxd is 6sin x or 6cos x, we know that | f sn11dsxd| < 1 for all x. So we can take M −1 in Taylor’s Inequality:

14 |Rnsxd| < | sn 1 1d! |x n11| − | M |x| n11

sn 1 1d!

By Equation 10 the right side of this inequality approaches 0 as n l `, so |Rnsxd|l 0 by the Squeeze Theorem. It follows that Rnsxd l 0 as n l `, so sin x is equal to the sum of its Maclaurin series by Theorem 8. ■

We state the result of Example 5 for future reference.

15 sin x −x 2 x 3 | 3! 1 x 5 | 5! 2 x 7 7! 1 ∙∙∙

−o `

n−0 s21dn x 2n11 s2n 1 1d! for all x

EXAMPLE 6 Find the Maclaurin series for cos x. SOLUTION We could proceed directly as in Example 5, but it’s easier to use Theorem 11.9.2 to differentiate the Maclaurin series for sin x given by Equation 15:

cos x −d dx ssin xd −d dx Sx 2 x 3 3! 1 x 5 5! 2 x 7 7! 1 ∙∙∙D −1 2 3x 2 | 3! 1 5x 4 | 5! 2 7x 6 | 7! 1 ∙∙∙−1 2 x 2 | 2! 1 x 4 | 4! 2 x 6 6! 1 ∙∙∙ 0 x y

1 1

y=sin x T∞

T£ T¡

FIGURE 2 Figure 2 shows the graph of sin x together with its Taylor (or Maclaurin) polynomials

T1sxd −x

T3sxd −x 2 x 3 3!

T5sxd −x 2 x 3 3! 1 x 5 5!

Notice that, as n increases, Tnsxd becomes a better approximation to sin x.

Theorem 11.9.2 tells us that the differentiated series for sin x converges to the derivative of sin x, namely cos x, and the radius of convergence remains unchanged, so the series converges for all x. ■

We state the result of Example 6 for future reference.

16 cos x −1 2 x 2 | 2! 1 x 4 | 4! 2 x 6 6! 1 ∙∙∙

−o `

n−0 s21dn x 2n s2nd! for all x

EXAMPLE 7 Represent fsxd −sin x as the sum of its Taylor series centered at y3. SOLUTION Arranging our work in columns, we have

fsxd −sin x fS 3D −s3 2

f9sxd −cos x f9S 3D −1 2

f 0sxd −2sin x f 0S 3D −2 s3 2

f -sxd −2cos x f -S 3D −2 1 2

and this pattern repeats indefinitely. Therefore the Taylor series at y3 is

fS 3D 1 f9S 3D 1! Sx 2 3D 1 f 0S 3D 2! Sx 2 3D 2 1 f -S 3D 3! Sx 2 3D 3 1 ∙∙∙

−s3 2 1 1 2 1! Sx 2 3D 2 s3 2 2! Sx 2 3D 2 2 1 2 3! Sx 2 3D 3 1 ∙∙∙

The proof that this series represents sin x for all x is very similar to that in Example 5. [Just replace x by x 2 y3 in (14).] We can write the series in sigma notation if we separate the terms that contain s3 :

sin x −o `

n−0 s21dns3 2s2nd! Sx 2 3D 2n | 1 o | `

n−0 s21dn 2s2n 1 1d!Sx 2 3D 2n11 ■ The Maclaurin series for e x, sin x, and cos x that we found in Examples 3, 5, and 6 were discovered, using different methods, by Newton. These equations are remarkable because they say we know everything about each of these functions if we know all its derivatives at the single number 0.

0 x y

π 3 y=sin x

T£

FIGURE 3 We have obtained two different series representations for sin x, the Maclaurin series in Example 5 and the Taylor series in Example 7. It is best to use the Maclaurin series for values of x near 0 and the Taylor series for x near y3. Notice that the third Taylor polynomial T3 in Figure 3 is a good approximation to sin x near y3 but not as accurate near 0. Compare it with the third Maclaurin polynomial T3 in Fig­ure 2, where the opposite is true.

EXAMPLE 8 Find the Maclaurin series for fsxd −s1 1 xdk, where k is any real number. SOLUTION We start by computing derivatives: fsxd −s1 1 xdk fs0d −1 f9sxd −ks1 1 xdk21 f9s0d −k f 0sxd −ksk 2 1ds1 1 xdk22 f 0s0d −ksk 2 1d f -sxd −ksk 2 1dsk 2 2ds1 1 xdk23 f -s0d −ksk 2 1dsk 2 2d . . . . . . f sndsxd −ksk 2 1d ∙∙∙sk 2 n 1 1ds1 1 xdk2n f snds0d −ksk 2 1d ∙∙∙sk 2 n 1 1d Therefore the Maclaurin series of fsxd −s1 1 xdk is

o `

n−0 f snds0d n! x n −o `

n−0 ksk 2 1d ∙∙∙sk 2 n 1 1d n! x n

This series is called the binomial series. Notice that if k is a nonnegative integer, then the terms are eventually 0 and so the series is finite. For other values of k none of the terms is 0 and so we can investigate the convergence of the series by using the Ratio Test. If the nth term is an, then Z an11 an Z −Z ksk 2 1d ∙∙∙sk 2 n 1 1dsk 2 ndx n11 sn 1 1d! n! ksk 2 1d ∙∙∙sk 2 n 1 1dx n Z

−|k 2 n| n 1 1 |x| −Z 1 2 k n Z 1 1 1 n |x| l |x| as n l `

Thus, by the Ratio Test, the binomial series converges if |x| , 1 and diverges if |x| . 1. ■

The traditional notation for the coefficients in the binomial series is S k nD −ksk 2 1dsk 2 2d ∙∙∙sk 2 n 1 1d n!

and these numbers are called the binomial coefficients. The following theorem states that s1 1 xdk is equal to the sum of its Maclaurin series. It is possible to prove this by showing that the remainder term Rnsxd approaches 0, but that turns out to be quite difficult. The proof outlined in Exercise 97 is much easier.

17 The Binomial Series If k is any real number and |x| , 1, then s1 1 xdk −o `

n−0 S k nDx n −1 1 kx 1 ksk 2 1d 2! x 2 1 ksk 2 1dsk 2 2d 3! x 3 1 ∙∙∙

Although the binomial series always converges when |x| , 1, the question of whether or not it converges at the endpoints, 61, depends on the value of k. It turns out that the series converges at 1 if 21 , k < 0 and at both endpoints if k > 0. Notice that if k is a pos-­ itive integer and n . k, then the expression for (n k) contains a factor sk 2 kd, so (n k)−0

for n . k. This means that the series terminates and reduces to the ordinary Binomial Theorem when k is a positive integer. (See Reference Page 1.)

EXAMPLE 9 For the function fsxd − 1 s4 2 x , find the Maclaurin series and its radius of convergence. SOLUTION We rewrite fsxd in a form where we can use the binomial series: 1 s4 2 x − 1 Î4S1 2 x 4D − 1 2Î1 2 x 4 −1 2 S1 2 x 4D 21y2

Using the binomial series with k −21 2 and with x replaced by 2xy4, we have

1 s4 2 x −1 2 S1 2 x 4D 21y2 −1 2 o `

n−0 S 21 2 nDS2 x 4D n

− 1 2 F1 1S21 | 2DS2 x | 4D 1 (21 2)(23 2) 2! S2 x 4D 2 | 1 (21 | 2)(23 | 2)(25 | 2)

3! S2 x 4D 3

1 ∙∙∙1 (21 | 2)(23 | 2)(25 | 2) ∙∙∙(21 | 2 2 n 1 1) n! S2 x 4D n 1 ∙∙∙G −1 2 F1 1 1 8 x 1 1 3 2!82 x 2 1 1 3 5 3!83 x 3 1 ∙∙∙1 1 3 5 ∙∙∙ s2n 2 1d n!8n x n 1 ∙∙∙G We know from (17) that this series converges when |2xy4| , 1, that is, |x| , 4, so the radius of convergence is R −4. ■

For future reference we collect in the following table some important Maclaurin series that we have derived in this section and in Section 11.9.

1 1 2 x −o `

n−0 x n −1 1 x 1 x 2 1 x 3 1 ∙∙∙ R −1

e x −o `

n−0 x n | n! −1 1 x | 1! 1 x 2 | 2! 1 x 3 3! 1 ∙∙∙ R −`

sin x −o `

n−0 s21dn s2n 1 1d! −x 2 x 3 | x 2n11 | 3! 1 x 5 | 5! 2 x 7 7! 1 ∙∙∙ R −`

cos x −o `

n−0 s21dn x 2n | s2nd! −1 2 x 2 | 2! 1 x 4 | 4! 2 x 6 6! 1 ∙∙∙ R −`

tan21x −o `

n−0 s21dn x 2n11 | 2n 1 1 −x 2 x 3 | 3 1 x 5 | 5 2 x 7 7 1 ∙∙∙ R −1

lns1 1 xd −o `

n−1 s21dn21 x n | n −x 2 x 2 | 2 1 x 3 | 3 2 x 4 4 1 ∙∙∙ R −1

s1 1 xdk −o ` n−0S k nDx n −1 1 kx 1 ksk 2 1d 2! x 2 1 ksk 2 1dsk 2 2d 3! x 3 1 ∙∙∙ R −1 Table 1 Important Maclaurin Series and Their Radii of Convergence

■ New Taylor Series from Old As we observed in Note 2, if a function has a power series representation at a, then the series is uniquely determined. That is, no matter how a power series representation for a function f is obtained, it must be the Taylor series of f. So, we can obtain new Taylor series representations by manipulating series from Table 1, rather than using the coefficient formula given in Theorem 5. As we saw in the examples of Section 11.9, we can replace x in a given Taylor series by an expression of the form cx m, we can multiply (or divide) the series by such an expression, and we can differentiate or integrate term by term (Theorem 11.9.2). It can be shown that we can also obtain new Taylor series by adding, subtracting, multiplying, or dividing Taylor series.

EXAMPLE 10 Find the Maclaurin series for (a) fsxd −x cos x and (b) fsxd −lns1 1 3x 2d. SOLUTION (a) We multiply the Maclaurin series for cos x (see Table 1) by x :

x cos x −x o `

n−0 s21dn x 2n s2nd! −o `
