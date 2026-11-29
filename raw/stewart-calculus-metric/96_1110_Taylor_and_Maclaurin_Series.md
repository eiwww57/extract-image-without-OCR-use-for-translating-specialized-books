# 11.10 Taylor and Maclaurin Series

SECTION 11.10 Taylor and Maclaurin Series Taylor and Maclaurin Series In Section 11.9 we were able to find power series representations for a certain restricted class of functions, namely, those that can be obtained from geometric series. Here we investigate more general problems: Which functions have power series representations? How can we find such representations? We will see that some of the most important functions in calculus, such as e x and sin x, can be represented as power series. ■ Definitions of Taylor Series and Maclaurin Series We start by supposing that f is a function that can be represented by a power series fsxd −c0 1 c1sx 2 ad 1 c2sx 2 ad2 1 c3sx 2 ad3 1 c4sx 2 ad4 1 ∙ ∙ ∙ |x 2 a| , R Let’s try to determine what the coefficients cn must be in terms of f. To begin, notice that if we put x −a in Equation 1, then all terms after the first one are 0 and we get fsad −c0 By Theorem 11.9.2, we can differentiate the series in Equation 1 term by term: f9sxd −c1 1 2c2sx 2 ad 1 3c3sx 2 ad2 1 4c4sx 2 ad3 1 ∙ ∙ ∙ |x 2 a| , R and substitution of x −a in Equation 2 gives f9sad −c1 Now we differentiate both sides of Equation 2 and obtain f 0sxd −2c2 1 2 3c3sx 2 ad 1 3 4c4sx 2 ad2 1 ∙ ∙ ∙ |x 2 a| , R Again we put x −a in Equation 3. The result is f 0sad −2c2 Let’s apply the procedure one more time. Differentiation of the series in Equation 3 gives f -sxd −2 3c3 1 2 3 4c4sx 2 ad 1 3 4 5c5sx 2 ad2 1 ∙ ∙ ∙ |x 2 a| , R and substitution of x −a in Equation 4 gives f - sad −2 3c3 −3!c3 By now you can see the pattern. If we continue to differentiate and substitute x −a, we obtain f sndsad −2 3 4 ∙ ∙ ∙ ncn −n!cn Solving this equation for the nth coefficient cn, we get cn − f sndsad n! This formula remains valid even for n −0 if we adopt the conventions that 0! −1 and f s0d −f. Thus we have proved the following theorem. 11.10

# CHAPTER 11     Sequences, Series, and Power Series

5 Theorem If f has a power series representation (expansion) at a, that is, if fsxd −o ` n−0 cnsx 2 adn |x 2 a| , R then its coefficients are given by the formula cn − f sndsad n! Substituting this formula for cn back into the series, we see that if f has a power series expansion at a, then it must be of the following form. 6 fsxd −o ` n−0 f sndsad n! sx 2 adn −fsad 1 f9sad 1! sx 2 ad 1 f 0sad 2! sx 2 ad2 1 f - sad 3! sx 2 ad3 1 ∙ ∙ ∙ The series in Equation 6 is called the Taylor series of the function f at a (or about a or centered at a). For the special case a −0 the Taylor series becomes fsxd −o ` n−0 f snds0d n! x n −fs0d 1 f9s0d 1! x 1 f 0s0d 2! x 2 1 ∙ ∙ ∙ This case arises frequently enough that it is given the special name Maclaurin series. NOTE 1 When we find a Taylor series for a function f, there is no guarantee that the sum of the Taylor series is equal to f. Theorem 5 says that if f has a power series representation about a, then that power series must be the Taylor series of f. There exist functions that are not equal to the sum of their Taylor series, such as the function given in Exercise 96. NOTE 2 The power series representation at a of a function is unique, regardless of how it is found, because Theorem 5 states that if f has a power series representation fsxd − cnsx 2 adn, then cn must be f sndsadyn!. Thus all the power series representations we developed in Section 11.9 are in fact the Taylor series of the functions they represent. EXAMPLE 1 We know from Equation 11.9.1 that the function fsxd −1ys1 2 xd has a power series representation 1 2 x −o ` n−0 x n −1 1 x 1 x 2 1 x 3 1 ∙ ∙ ∙ |x| , 1 Taylor and Maclaurin The Taylor series is named after the English mathematician Brook Taylor (1685–1731) and the Maclaurin series is named in honor of the Scottish mathematician Colin Maclaurin (1698–1746) despite the fact that the Maclaurin series is really just a special case of the Taylor series. But the idea of representing particular functions as sums of power series goes back to Newton, and the general Taylor series was known to the Scottish mathematician James Gregory in 1668 and to the Swiss mathematician John Bernoulli in the 1690s. Taylor was apparently unaware of the work of Gregory and Bernoulli when he published his discoveries on series in 1715 in his book Methodus incrementorum directa et inversa. Maclaurin series are named after Colin Maclaurin because he popularized them in his calculus textbook Treatise of Fluxions published in 1742.

SECTION 11.10 Taylor and Maclaurin Series According to Theorem 5, this series must be the Maclaurin series of f with coefficients cn given byf snds0dyn!. To confirm this, we compute fsxd − 1 2 x

fs0d −1 f9sxd − s1 2 xd2 f9s0d −1 f 0sxd − 1 ? 2 s1 2 xd3 f 0s0d −1 ? 2 f -sxd −1 ? 2 ? 3 s1 2 xd4 f -s0d −1 ? 2 ? 3 and, in general, f sndsxd − n! s1 2 xdn11 f snds0d −n! Thus cn −f snds0d n! −n! n! −1 and, from Equation 7,

1 2 x −o ` n−0 f snds0d n! x n −o ` n−0 x n ■ EXAMPLE 2 For the function fsxd −e x, find the Maclaurin series and its radius of convergence. SOLUTION If fsxd −e x, then f sndsxd −e x, so f snds0d −e 0 −1 for all n. Therefore the Taylor series for f at 0 (that is, the Maclaurin series) is o ` n−0 f snds0d n! x n −o ` n−0 x n n! −1 1 x 1! 1 x 2 2! 1 x 3 3! 1 ∙ ∙ ∙ To find the radius of convergence we let an −x nyn!. Then Z an11 an Z −Z x n11 sn 1 1d! n! x n Z − |x| n 1 1 l 0 , 1 so, by the Ratio Test, the series converges for all x and the radius of convergence is R −`. ■ ■ When Is a Function Represented by Its Taylor Series? From Theorem 5 and Example 2 we can conclude that if we know that e x has a power series representation at 0, then this power series must be its Maclaurin series e x −o ` n−0 x n n! So how can we determine whether e x does have a power series representation?

# CHAPTER 11     Sequences, Series, and Power Series

Let’s investigate the more general question: under what circumstances is a function equal to the sum of its Taylor series? In other words, if f has derivatives of all orders, when is it true that fsxd −o ` n−0 f sndsad n! sx 2 adn As with any convergent series, this means that fsxd is the limit of the sequence of partial sums. In the case of the Taylor series, the partial sums are Tnsxd −o n i−0 f sidsad i! sx 2 adi −fsad 1 f9sad 1! sx 2 ad 1 f 0sad 2! sx 2 ad2 1 ∙ ∙ ∙1 f sndsad n! sx 2 adn Notice that Tn is a polynomial of degree n called the nth-degree Taylor polynomial of f at a. For instance, for the exponential function fsxd −e x, the result of Example 2 shows that the Taylor polynomials at 0 (or Maclaurin polynomials) with n −1, 2, and 3 are T1sxd −1 1 x T2sxd −1 1 x 1 x 2 2! T3sxd −1 1 x 1 x 2 2! 1 x 3 3! The graphs of the exponential function and these three Taylor polynomials are drawn in Figure 1. In general, fsxd is the sum of its Taylor series if fsxd −lim nl` Tnsxd If we let Rnsxd −fsxd 2 Tnsxd so that fsxd −Tnsxd 1 Rnsxd then Rnsxd is called the remainder of the Taylor series. If we can somehow show that lim n l ` Rnsxd −0, then it follows that nl` Tnsxd −lim nl` f fsxd 2 Rnsxdg −fsxd 2 lim nl` Rnsxd −fsxd We have therefore proved the following theorem. 8 Theorem If fsxd −Tnsxd 1 Rnsxd, where Tn is the nth-degree Taylor polynomial of f at a , and if nl` Rnsxd −0 for |x 2 a| , R, then f is equal to the sum of its Taylor series on the interval |x 2 a| , R. In trying to show that lim n l ` Rnsxd −0 for a specific function f, we usually use the following theorem. 9 Taylor’s Inequality If | f sn11dsxd| < M for |x 2 a| < d, then the remainder Rnsxd of the Taylor series satisfies the inequality |Rnsxd| < sn 1 1d! |x 2 a| n11 for |x 2 a| < d y y=´ y=T£(x) (0, 1) y=T™(x) y=T¡(x) y=T™(x) y=T£(x) FIGURE 1 As n increases, Tnsxd appears to approach e x in Figure 1. This suggests that e x is equal to the sum of its Taylor series.

SECTION 11.10 Taylor and Maclaurin Series PROOF We first prove Taylor’s Inequality for n −1. Assume that | f 0sxd| < M. In particular, we have f 0sxd < M, so for a < x < a 1 d we have y a f 0std dt < y a M dt An antiderivative of f 0 is f9, so by Part 2 of the Fundamental Theorem of Calculus, we have f9sxd 2 f9sad < Msx 2 ad or f9sxd < f9sad 1 Msx 2 ad Thus y a f9std dt < y a f f9sad 1 Mst 2 adg dt fsxd 2 fsad < f9sadsx 2 ad 1 M sx 2 ad2 fsxd 2 fsad 2 f9sadsx 2 ad < M 2 sx 2 ad2 But R1sxd −fsxd 2 T1sxd −fsxd 2 fsad 2 f9sadsx 2 ad. So R1sxd < M 2 sx 2 ad2 A similar argument, using f 0sxd > 2M, shows that R1sxd > 2 M 2 sx 2 ad2 So |R1sxd| < M Although we have assumed that x . a, similar calculations show that this inequality is also true for x , a. This proves Taylor’s Inequality for the case where n −1. The result for any n is proved in a similar way by integrating n 1 1 times. (See Exercise 95 for the case n −2.) ■ NOTE In Section 11.11 we will explore the use of Taylor’s Inequality in approximating functions. Our immediate use of it is in conjunction with Theorem 8. When we apply Theorems 8 and 9 it is often helpful to make use of the following fact. nl` x n n! −0 for every real number x This is true because we know from Example 2 that the series x nyn! converges for all x and so its nth term approaches 0. Formulas for the Taylor Remainder Term As alternatives to Taylor’s Inequality, we have the following formulas for the remainder term. If f sn11d is continuous on an interval I and x [ I, then Rnsxd −1 n! y a sx 2 tdnf sn11dstd dt This is called the integral form of the remainder term. Another formula, called Lagrange’s form of the remainder term, states that there is a number z between x and a such that Rnsxd −f sn11dszd sn 1 1d! sx 2 adn11 This version is an extension of the Mean Value Theorem (which is the case n −0). Proofs of these formulas, together with discussions of how to use them to solve the examples of Sections 11.10 and 11.11, are given on the website www.StewartCalculus.com Click on Additional Topics and then on Formulas for the Remainder Term in Taylor series.

# CHAPTER 11     Sequences, Series, and Power Series

EXAMPLE 3 Prove that e x is equal to the sum of its Maclaurin series. SOLUTION If fsxd −e x, then f sn11dsxd −e x for all n. If d is any positive number and |x| < d, then | f sn11dsxd| −e x < e d. So Taylor’s Inequality, with a −0 and M −e d, says that |Rnsxd| < e d sn 1 1d! |x| n11 for |x| < d Notice that the same constant M −e d works for every value of n. But, from Equa­ tion 10, we have nl` e d sn 1 1d! | x | n11 −e d lim nl` | x | n11 sn 1 1d! −0 It follows from the Squeeze Theorem that lim n l ` |Rnsxd| −0 and therefore lim n l ` Rnsxd −0 for all values of x. By Theorem 8, e x is equal to the sum of its Maclaurin series, that is, e x −o ` n−0 x n n! for all x  ■ In particular, if we put x −1 in Equation 11, we obtain the following expression for the number e as a sum of an infinite series: e −o ` n−0 n! −1 1 1 1! 1 1 2! 1 1 3! 1 ∙ ∙ ∙ EXAMPLE 4 Find the Taylor series for fsxd −e x at a −2. SOLUTION We have f snds2d −e 2 and so, putting a −2 in the definition of a Taylor series (6), we get o ` n−0 f snds2d n! sx 2 2dn −o ` n−0 e 2 n! sx 2 2dn Again it can be verified, as in Example 2, that the radius of convergence is R −`. As in Example 3 we can verify that lim n l ` Rnsxd −0, so e x −o ` n−0 e 2 n! sx 2 2dn for all x ■ We have two power series expansions for e x, the Maclaurin series in Equation 11 and the Taylor series in Equation 13. The first is better if we are interested in values of x near 0 and the second is better if x is near 2. ■ Taylor Series of Important Functions In Examples 2 and 4 we developed power series representations of the function e x, and in Section 11.9 we found power series representations for several other functions, including ln s1 1 xd and tan21x. We now find representations for some additional important functions, including sin x and cos x. With the help of computers, researchers have now accurately computed the value of e to trillions of decimal places.

SECTION 11.10 Taylor and Maclaurin Series EXAMPLE 5 Find the Maclaurin series for sin x and prove that it represents sin x for all x. SOLUTION We arrange our computation in two columns: fsxd −sin x

fs0d −0 f9sxd −cos x

f9s0d −1 f 0sxd −2sin x f 0s0d −0 f -sxd −2cos x f -s0d −21 f s4dsxd −sin x

f s4ds0d −0 Since the derivatives repeat in a cycle of four, we can write the Maclaurin series as follows: fs0d 1 f9s0d 1! x 1 f 0s0d 2! x 2 1 f -s0d 3! x 3 1 ∙∙∙ − x 2 x 3 3! 1 x 5 5! 2 x 7 7! 1 ∙∙∙−o ` n−0 s21dn x 2n11 s2n 1 1d! Since f sn11dsxd is 6sin x or 6cos x, we know that | f sn11dsxd| < 1 for all x. So we can take M −1 in Taylor’s Inequality: |Rnsxd| < sn 1 1d! |x n11| − |x| n11 sn 1 1d! By Equation 10 the right side of this inequality approaches 0 as n l `, so |Rnsxd|l 0 by the Squeeze Theorem. It follows that Rnsxd l 0 as n l `, so sin x is equal to the sum of its Maclaurin series by Theorem 8. ■ We state the result of Example 5 for future reference.

sin x −x 2 x 3 3! 1 x 5 5! 2 x 7 7! 1 ∙∙∙ −o ` n−0 s21dn x 2n11 s2n 1 1d! for all x EXAMPLE 6 Find the Maclaurin series for cos x. SOLUTION We could proceed directly as in Example 5, but it’s easier to use Theorem 11.9.2 to differentiate the Maclaurin series for sin x given by Equation 15: cos x −d dx ssin xd −d dx Sx 2 x 3 3! 1 x 5 5! 2 x 7 7! 1 ∙∙∙D −1 2 3x 2 3! 1 5x 4 5! 2 7x 6 7! 1 ∙∙∙−1 2 x 2 2! 1 x 4 4! 2 x 6 6! 1 ∙∙∙ y y=sin x T∞ T£ T¡ FIGURE 2 Figure 2 shows the graph of sin x together with its Taylor (or Maclaurin) polynomials T1sxd −x T3sxd −x 2 x 3 3! T5sxd −x 2 x 3 3! 1 x 5 5! Notice that, as n increases, Tnsxd becomes a better approximation to sin x.

# CHAPTER 11     Sequences, Series, and Power Series

Theorem 11.9.2 tells us that the differentiated series for sin x converges to the derivative of sin x, namely cos x, and the radius of convergence remains unchanged, so the series converges for all x. ■ We state the result of Example 6 for future reference.

cos x −1 2 x 2 2! 1 x 4 4! 2 x 6 6! 1 ∙∙∙ −o ` n−0 s21dn x 2n s2nd! for all x EXAMPLE 7 Represent fsxd −sin x as the sum of its Taylor series centered at y3. SOLUTION Arranging our work in columns, we have fsxd −sin x

fS

3D −s3 f9sxd −cos x

f9S

3D −1 f 0sxd −2sin x f 0S

3D −2 s3 f -sxd −2cos x f -S

3D −2 1 and this pattern repeats indefinitely. Therefore the Taylor series at y3 is fS

3D 1 f9S

3D 1! Sx 2 3D 1 f 0S

3D 2! Sx 2 3D f -S

3D 3! Sx 2 3D 1 ∙∙∙ −s3

2 1! Sx 2 3D 2 s3

2 2! Sx 2 3D 2 3! Sx 2 3D 1 ∙∙∙ The proof that this series represents sin x for all x is very similar to that in Example 5. [Just replace x by x 2 y3 in (14).] We can write the series in sigma notation if we separate the terms that contain s3 :

sin x −o ` n−0 s21dns3

2s2nd! Sx 2 3D 2n 1 o ` n−0

s21dn 2s2n 1 1d!Sx 2 3D 2n11

■ The Maclaurin series for e x, sin x, and cos x that we found in Examples 3, 5, and 6 were discovered, using different methods, by Newton. These equations are remarkable because they say we know everything about each of these functions if we know all its derivatives at the single number 0. y π y=sin x T£ FIGURE 3 We have obtained two different series representations for sin x, the Maclaurin series in Example 5 and the Taylor series in Example 7. It is best to use the Maclaurin series for values of x near 0 and the Taylor series for x near y3. Notice that the third Taylor polynomial T3 in Figure 3 is a good approximation to sin x near y3 but not as accurate near 0. Compare it with the third Maclaurin polynomial T3 in Fig­ure 2, where the opposite is true.

SECTION 11.10 Taylor and Maclaurin Series EXAMPLE 8 Find the Maclaurin series for fsxd −s1 1 xdk, where k is any real number. SOLUTION We start by computing derivatives: fsxd −s1 1 xdk

fs0d −1 f9sxd −ks1 1 xdk21

f9s0d −k f 0sxd −ksk 2 1ds1 1 xdk22

f 0s0d −ksk 2 1d f -sxd −ksk 2 1dsk 2 2ds1 1 xdk23

f -s0d −ksk 2 1dsk 2 2d

. .

. .

. . f sndsxd −ksk 2 1d ∙∙∙sk 2 n 1 1ds1 1 xdk2n f snds0d −ksk 2 1d ∙∙∙sk 2 n 1 1d Therefore the Maclaurin series of fsxd −s1 1 xdk is o ` n−0 f snds0d n! x n −o ` n−0 ksk 2 1d ∙∙∙sk 2 n 1 1d n! x n This series is called the binomial series. Notice that if k is a nonnegative integer, then the terms are eventually 0 and so the series is finite. For other values of k none of the terms is 0 and so we can investigate the convergence of the series by using the Ratio Test. If the nth term is an, then Z an11 an Z −Z ksk 2 1d ∙∙∙sk 2 n 1 1dsk 2 ndx n11 sn 1 1d!

n! ksk 2 1d ∙∙∙sk 2 n 1 1dx n Z −|k 2 n| n 1 1 |x| −Z 1 2 k n Z 1 1 1 n |x| l |x| as n l ` Thus, by the Ratio Test, the binomial series converges if |x| , 1 and diverges if |x| . 1. ■ The traditional notation for the coefficients in the binomial series is S k nD −ksk 2 1dsk 2 2d ∙∙∙sk 2 n 1 1d n! and these numbers are called the binomial coefficients. The following theorem states that s1 1 xdk is equal to the sum of its Maclaurin series. It is possible to prove this by showing that the remainder term Rnsxd approaches 0, but that turns out to be quite difficult. The proof outlined in Exercise 97 is much easier. 17 The Binomial Series If k is any real number and |x| , 1, then s1 1 xdk −o ` n−0 S k nDx n −1 1 kx 1 ksk 2 1d 2! x 2 1 ksk 2 1dsk 2 2d 3! x 3 1 ∙∙∙ Although the binomial series always converges when |x| , 1, the question of whether or not it converges at the endpoints, 61, depends on the value of k. It turns out that the series converges at 1 if 21 , k < 0 and at both endpoints if k > 0. Notice that if k is a pos-­ itive integer and n . k, then the expression for (n k) contains a factor sk 2 kd, so (n k)−0

# CHAPTER 11     Sequences, Series, and Power Series

for n . k. This means that the series terminates and reduces to the ordinary Binomial Theorem when k is a positive integer. (See Reference Page 1.) EXAMPLE 9 For the function fsxd − s4 2 x , find the Maclaurin series and its radius of convergence. SOLUTION We rewrite fsxd in a form where we can use the binomial series: s4 2 x − Î4S1 2 x 4D − 2Î1 2 x

−1 2 S1 2 x 4D 21y2 Using the binomial series with k −21 2 and with x replaced by 2xy4, we have s4 2 x −1 2 S1 2 x 4D 21y2 −1 2 o ` n−0 S nDS2 x 4D n − 1 2 F1 1S21 2DS2 x 4D 1 (21 2)(23 2) 2! S2 x 4D 1 (21 2)(23 2)(25 2) 3! S2 x 4D 1 ∙∙∙1 (21 2)(23 2)(25 2) ∙∙∙(21 2 2 n 1 1) n! S2 x 4D n 1 ∙∙∙G −1 2 F1 1 1 8 x 1 1 3 2!82 x 2 1 1 3 5 3!83 x 3 1 ∙∙∙1 1 3 5 ∙∙∙ s2n 2 1d n!8n x n 1 ∙∙∙G We know from (17) that this series converges when |2xy4| , 1, that is, |x| , 4, so the radius of convergence is R −4. ■ For future reference we collect in the following table some important Maclaurin series that we have derived in this section and in Section 11.9. 1 2 x −o ` n−0 x n −1 1 x 1 x 2 1 x 3 1 ∙∙∙ R −1 e x −o ` n−0 x n n! −1 1 x 1! 1 x 2 2! 1 x 3 3! 1 ∙∙∙ R −` sin x −o ` n−0 s21dn x 2n11 s2n 1 1d! −x 2 x 3 3! 1 x 5 5! 2 x 7 7! 1 ∙∙∙ R −` cos x −o ` n−0 s21dn x 2n s2nd! −1 2 x 2 2! 1 x 4 4! 2 x 6 6! 1 ∙∙∙ R −` tan21x −o ` n−0 s21dn x 2n11 2n 1 1 −x 2 x 3 3 1 x 5 5 2 x 7 7 1 ∙∙∙ R −1 lns1 1 xd −o ` n−1 s21dn21 x n n −x 2 x 2 2 1 x 3 3 2 x 4 4 1 ∙∙∙ R −1 s1 1 xdk −o ` n−0S k nDx n −1 1 kx 1 ksk 2 1d 2! x 2 1 ksk 2 1dsk 2 2d 3! x 3 1 ∙∙∙ R −1 Table 1 Important Maclaurin Series and Their Radii of Convergence

SECTION 11.10 Taylor and Maclaurin Series ■ New Taylor Series from Old As we observed in Note 2, if a function has a power series representation at a, then the series is uniquely determined. That is, no matter how a power series representation for a function f is obtained, it must be the Taylor series of f. So, we can obtain new Taylor series representations by manipulating series from Table 1, rather than using the coefficient formula given in Theorem 5. As we saw in the examples of Section 11.9, we can replace x in a given Taylor series by an expression of the form cx m, we can multiply (or divide) the series by such an expression, and we can differentiate or integrate term by term (Theorem 11.9.2). It can be shown that we can also obtain new Taylor series by adding, subtracting, multiplying, or dividing Taylor series. EXAMPLE 10 Find the Maclaurin series for (a) fsxd −x cos x and (b) fsxd −lns1 1 3x 2d. SOLUTION (a) We multiply the Maclaurin series for cos x (see Table 1) by x : x cos x −x o ` n−0 s21dn x 2n s2nd! −o ` n−0 s21dn x 2n11 s2nd! for all x (b) Replacing x by 3x 2 in the Maclaurin series for lns1 1 xd gives lns1 1 3x 2d −o ` n−1 s21dn21 s3x 2dn n −o ` n−1 s21dn21 3nx 2n n We know from Table 1 that this series converges for |3x 2| , 1, that is |x| , 1ys3 , so the radius of convergence is R −1ys3 . ■ EXAMPLE 11 Find the function represented by the power series o ` n−0 s21dn 2nx n n! . SOLUTION By writing o ` n−0 s21dn 2nx n n! −o ` n−0 s22xdn n! we see that this series is obtained by replacing x with 22x in the series for e x (in Table 1). Thus the series represents the function e22x. ■ EXAMPLE 12 Find the sum of the series 1 2 2 2 22 1 3 23 2 4 24 1 ∙∙∙. SOLUTION With sigma notation we can write the given series as o ` n−1 s21dn21 n 2n −o ` n−1 s21dn21 (1 2) n n Then from Table 1 we see that this series matches the entry for lns1 1 xd with x −1 2. So

o ` n−1 s21dn21 n 2n −ln(1 1 1 2) −ln 3 ■ One reason that Taylor series are important is that they enable us to integrate functions that we couldn’t previously handle. In fact, in the introduction to this chapter we mentioned that Newton often integrated functions by first expressing them as power series and

# CHAPTER 11     Sequences, Series, and Power Series

then integrating the series term by term. The function fsxd −e2x 2 can’t be integrated by techniques discussed so far because its antiderivative is not an elementary function (see Section 7.5). In the following example we use Newton’s idea to integrate this function. EXAMPLE 13 (a) Evaluate y e2x 2 dx as an infinite series. (b) Evaluate y 0 e2x 2 dx correct to within an error of 0.001. SOLUTION (a) First we find the Maclaurin series for fsxd −e2x 2. Although it’s possible to use the direct method, let’s find it by simply replacing x with 2x 2 in the series for e x given in Table 1. Thus, for all values of x, e2x 2 −o ` n−0 s2x 2dn n! −o ` n−0 s21dn x 2n n! −1 2 x 2 1! 1 x 4 2! 2 x 6 3! 1 ∙∙∙ Now we integrate term by term: y e2x 2 dx −y S1 2 x 2 1! 1 x 4 2! 2 x 6 3! 1 ∙∙∙1 s21dn x 2n n! 1 ∙∙∙D dx −C 1 x 2 x 3 3 1! 1 x 5 5 2! 2 x 7 7 3! 1 ∙∙∙1 s21dn x 2n11 s2n 1 1dn! 1 ∙∙∙ This series converges for all x because the original series for e2x 2 converges for all x. (b) The Fundamental Theorem of Calculus gives y 0 e2x 2 dx −Fx 2 x 3 3 1! 1 x 5 5 2! 2 x 7 7 3! 1 x 9 9 4! 2 ∙∙∙G −1 2 1 3 1 1 10 2 1 42 1 216 2 ∙∙∙< 1 2 1 3 1 1 10 2 1 42 1 216 < 0.7475 The Alternating Series Estimation Theorem shows that the error involved in this approximation is less than

11 5! − 1320 , 0.001 ■ Taylor series can also be used to evaluate limits, as illustrated in the next example. (Some mathematical software computes limits in this way.) EXAMPLE 14 Evaluate lim x l 0 e x 2 1 2 x x 2 . SOLUTION Using the Maclaurin series for e x from Table 1, we see that the Maclaurin series for se x 2 1 2 xdyx 2 is e x 2 1 2 x x 2 −FS1 1 x 1! 1 x 2 2! 1 x 3 3! 1 ∙∙∙D 2 1 2 xG yx 2 −1 x 2 S x 2 2! 1 x 3 3! 1 x 4 4! 1 ∙∙∙D −1 2! 1 x 3! 1 x 2 4! 1 ∙∙∙ We can take C −0 in the anti­derivative in part (a). The limit in Example 14 could also be computed using l’Hospital’s Rule.

SECTION 11.10 Taylor and Maclaurin Series Thus x l 0 e x 2 1 2 x x 2 −lim x l 0 S 2! 1 x 3! 1 x 2 4! 1 ∙∙∙D −1 2! 1 0 1 0 1 ∙∙∙−1 because power series are continuous functions. ■ ■ Multiplication and Division of Power Series If power series are added or subtracted, they behave like polynomials (Theorem 11.2.8 shows this). In fact, as the following example illustrates, they can also be multiplied and divided like polynomials. We find only the first few terms because the calculations for the later terms become tedious and the initial terms are the most important ones. EXAMPLE 15 Find the first three nonzero terms in the Maclaurin series for (a) e x sin x and (b) tan x. SOLUTION (a) Using the Maclaurin series for e x and sin x in Table 1, we have e x sin x −S1 1 x 1! 1 x 2 2! 1 x 3 3! 1 ∙∙∙DSx 2 x 3 3! 1 ∙∙∙D We multiply these expressions, collecting like terms just as for polynomials: 1 1 x 1 1 2 x 2 1 1 6 x 3 1 ∙∙∙

2 1 6 x 3 1 ∙∙∙ x 1 x 2 1 1 2 x 3 1 1 6 x 4 1 ∙∙∙

2 1 6 x 3 2 1 6 x 4 2 ∙∙∙ x 1 x 2 1 1 3 x 3 1 ∙∙∙ Thus e x sin x −x 1 x 2 1 1 3 x 3 1 ∙∙∙ (b) Using the Maclaurin series in Table 1, we have tan x −sin x cos x − x 2 x 3 3! 1 x 5 5! 2 ∙∙∙ 1 2 x 2 2! 1 x 4 4! 2 ∙∙∙ We use a procedure like long division:

x	1	1 3	x 3 1 15	x 5	1	∙∙∙ 1 2 1 2 x 2 1 1 24 x 4 2 ∙∙∙)x 2 1 6 x 3 1 1 120x 5 2 ∙∙∙

x	2	1 2	x 3 1 24	x 5	2	∙∙∙

3	x 3 2 30	x 5	1	∙∙∙

3	x 3 2 6	x 5	1	∙∙∙

15	x 5	1	∙∙∙ Thus tan x −x 1 1 3 x 3 1 2 15 x 5 1 ∙∙∙ ■

# CHAPTER 11     Sequences, Series, and Power Series

Although we have not attempted to justify the formal manipulations that were used in Example 15, they are legitimate. There is a theorem which states that if both fsxd − cnx n and tsxd − bnx n converge for |x| , R and the series are multiplied as if they were polyno­mials, then the resulting series also converges for |x| , R and represents fsxdtsxd. For divi­sion we require b0 ± 0; the resulting series converges for sufficiently small |x|. 11.10 Exercises 1. If f sxd − ` n−0 bnsx 2 5dn for all x, write a formula for b8. 2. The graph of f is shown. y f

(a) Explain why the series 1.1 1 0.7x 2 1 2.2x 3 1 ∙∙∙ is not the Maclaurin series of f.

(b) Explain why the series

1.6 2 0.8sx 2 1d 1 0.4sx 2 1d2 2 0.1sx 2 1d3 1 ∙∙∙

is not the Taylor series of f centered at 1.

(c) Explain why the series

2.8 1 0.5sx 2 2d 1 1.5sx 2 2d2 2 0.1sx 2 2d3 1 ∙∙∙

is not the Taylor series of f centered at 2. 3. If f snds0d −sn 1 1d! for n −0, 1, 2, . . . , find the Maclaurin series for f and its radius of convergence. 4. Find the Taylor series for f centered at 4 if f snds4d −s21dn n! 3nsn 1 1d What is the radius of convergence of the Taylor series? 5–10 Use the definition of a Taylor series to find the first four nonzero terms of the series for f sxd centered at the given value of a. 5. f sxd −xe x, a −0 6. f sxd − 1 1 x, a −2 7. f sxd −s 3 x , a −8 8. f sxd −ln x, a −1 9. f sxd −sin x, a −y6 10. f sxd −cos2 x, a −0 11–20 Find the Maclaurin series for f sxd using the definition of a Maclaurin series. [Assume that f has a power series expan­sion. Do not show that Rnsxd l 0.] Also find the associated radius of convergence. 11. f sxd −s1 2 xd22 12. f sxd −lns1 1 xd 13. f sxd −cos x 14. f sxd −e22x 15. fsxd −2x 4 2 3x 2 1 3 16. fsxd −sin 3x 17. f sxd −2x 18. f sxd −x cos x 19. f sxd −sinh x 20. f sxd −cosh x 21–30 Find the Taylor series for f sxd centered at the given value of a. [Assume that f has a power series expansion. Do not show that Rnsxd l 0.] Also find the associated radius of convergence. 21. f sxd −x 5 1 2x 3 1 x, a −2 22. f sxd −x 6 2 x 4 1 2, a −22 23. f sxd −ln x, a −2 24. f sxd −1yx, a −23 25. f sxd −e 2x, a −3 26. fsxd −1yx 2, a −1 27. f sxd −sin x, a − 28. f sxd −cos x, a −y2 29. fsxd −sin 2x, a − 30. f sxd −sx , a −16 31. Prove that the series obtained in Exercise 13 represents cos x for all x. 32. Prove that the series obtained in Exercise 27 represents sin x for all x. 33. Prove that the series obtained in Exercise 19 represents sinh x for all x. 34. Prove that the series obtained in Exercise 20 represents cosh x for all x. 35–38 Use the binomial series to expand the given function as a power series. State the radius of convergence. 35. s 4 1 2 x 36. s 3 8 1 x 37. s2 1 xd3 38. s1 2 xd3y4 39– 48 Use a Maclaurin series in Table 1 to obtain the Maclaurin series for the given function. 39. f sxd −arctansx 2d 40. f sxd −sinsxy4d 41. f sxd −x cos 2x 42. f sxd −e3x 2 e 2x 43. f sxd −x cos( 1 2 x 2) 44. f sxd −x 2 lns1 1 x 3d

SECTION 11.10 Taylor and Maclaurin Series 63–66 Use series to approximate the definite integral to within the indicated accuracy. 63. y 1y2 0 x 3 arctan x dx (four decimal places) 64. y 0 sinsx 4d dx (four decimal places) 65. y 0.4 0 s1 1 x 4 dx (| error| , 5 3 1026) 66. y 0.5 0 x 2e2x 2 dx (| error| , 0.001) 67–71 Use series to evaluate the limit. 67. lim x l 0 x 2 lns1 1 xd x 2

68. lim x l 0 1 2 cos x 1 1 x 2 e x 69. lim x l 0 sin x 2 x 1 1 6 x 3 x 5 70. lim x l 0 s1 1 x 2 1 2 1 2 x x 2 71. lim x l 0 x 3 2 3x 1 3 tan21x x 5 72. Use the series in Example 15(b) to evaluate x l 0 tan x 2 x x 3 We found this limit in Example 4.4.4 using l’Hospital’s Rule three times. Which method do you prefer? 73–78 Use multiplication or division of power series to find the first three nonzero terms in the Maclaurin series for each function. 73. y −e2x 2 cos x 74. y −sec x 75. y − sin x 76. y −e x lns1 1 xd 77. y −sarctan xd2 78. y −e x sin2x 79–82 Find the function represented by the given power series. 79. o ` n−0 s21dn x 4n n! 80. o ` n−1 s21dn21 x 4n n 81. o ` n−0 s21dn x 2n11 22n11s2n 1 1d 82. o ` n−0 s21dn x 2n11 22n11s2n 1 1d! 83–90 Find the sum of the series. 83. o ` n−0 s21dn n!

84. o ` n−0 s21dn 2n 62ns2nd! 85. o ` n−1 s21dn21 3n n 5n 86. o ` n−0 3n 5nn! 45. f sxd − s4 1 x 2 46. f sxd − x 2 s2 1 x

47. f sxd −sin2x fHint: Use sin2x −1 2s1 2 cos 2xd.g 48. f sxd −H x 2 sin x x 3 if x ± 0 if x −0 49. Use the definitions sinh x −e x 2 e2x cosh x −e x 1 e2x and the Maclaurin series for e x to show that

(a) sinh x −o ` n−0

x 2n11 s2n 1 1d!

(b) cosh x −o ` n−0 x 2n s2nd! 50. Use the formula tanh21x −1 2 lnS 1 1 x 1 2 xD 21 , x , 1 and the Maclaurin series for lns1 1 xd to show that tanh21x −o ` n−0 x 2n11 2n 1 1 51–54 Find the Maclaurin series of f (by any method) and the associated radius of convergence. Graph f and its first few Taylor polynomials on the same screen. What do you notice about the relation­ship between these polynomials and f? 51. f sxd −cossx 2d 52. f sxd −lns1 1 x 2d 53. f sxd −xe2x 54. f sxd −tan21sx 3d 55. Use the Maclaurin series for cos x to compute cos 5° correct to five decimal places. 56. Use the Maclaurin series for e x to calculate 1y se 10 correct to five decimal places. 57. (a) Use the binomial series to expand 1ys1 2 x 2 .

(b) Use part (a) to find the Maclaurin series for sin21x. 58. (a) Expand 1ys 4 1 1 x as a power series.

(b) Use part (a) to estimate 1ys 4 1.1 correct to three decimal places. 59–62 Evaluate the indefinite integral as an infinite series. 59. y s1 1 x 3 dx 60. y x 2 sinsx 2d dx 61. y cos x 2 1 62. y arctansx 2d dx ;

# CHAPTER 11     Sequences, Series, and Power Series

87. o ` n−0

s21dn 2n11 42n11s2n 1 1d! 88. 1 2 ln 2 1 sln 2d2 2! 2 sln 2d3 3! 1 ∙∙∙ 89. 3 1 9 2! 1 27 3! 1 81 4! 1 ∙∙∙ 90. 1 2 2 3 23 1 5 25 2 7 27 1 ∙∙∙ 91. Show that if p is an n th-degree polynomial, then psx 1 1d −o n i−0 p sidsxd i! 92. Use the Maclaurin series for fsxd −xys1 1 x 2d to find f s101ds0d. 93. Use the Maclaurin series for fsxd −x sinsx 2d to find f s203ds0d. 94. If f sxd −s1 1 x 3d30, what is f s58ds0d? 95. Prove Taylor’s Inequality for n −2, that is, prove that if | f -sxd| < M for | x 2 a| < d, then | R2sxd| < M for | x 2 a| < d 96. (a) Show that the function defined by f sxd −H e21yx 2 if x ± 0 if x −0

is not equal to its Maclaurin series.

(b) Graph the function in part (a) and comment on its behavior near the origin. 97. Use the following steps to prove Theorem 17.

(a) Let tsxd − ` n−0 (n k)x n. Differentiate this series to show that t9sxd −ktsxd 1 1 x 21 , x , 1

(b) Let hsxd −s1 1 xd2k tsxd and show that h9sxd −0.

(c) Deduce that tsxd −s1 1 xdk. 98. In Exercise 10.2.62 it was shown that the length of the ellipse x −a sin , y −b cos , where a . b . 0, is L −4a y y2 s1 2 e 2 sin2

where e −sa 2 2 b 2 ya is the eccentricity of the ellipse.

Expand the integrand as a binomial series and use the result of Exercise 7.1.56 to express L as a series in powers of the eccentricity up to the term in e 6. ; This project deals with the function f sxd − sinstan xd 2 tanssin xd arcsinsarctan xd 2 arctansarcsin xd 1. Use a computer algebra system to evaluate fsxd for x −1, 0.1, 0.01, 0.001, and 0.0001. (A calculator may not provide accurate values.) Does it appear that f has a limit as x l 0 ? 2. Use the CAS to graph f near x −0. Does it appear that f has a limit as x l 0 ? 3. Try to evaluate limx l 0 fsxd with l’Hospital’s Rule, using the CAS to find derivatives of the numerator and denominator. What do you discover? How many applications of l’Hospital’s Rule are required? 4. Evaluate limx l 0 fsxd by using the CAS to find sufficiently many terms in the Taylor series of the numerator and denominator. 5. Use the limit command on the CAS to find limx l 0 fsxd directly. (Most computer algebra systems use the method of Problem 4 to compute limits.) 6. In view of the answers to Problems 4 and 5, how do you explain the results of Problems 1 and 2? DISCOVERY PROJECT AN ELUSIVE LIMIT
