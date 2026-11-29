# 11.9 Representations of Functions as Power Series

SECTION 11.9 Representations of Functions as Power Series Representations of Functions as Power Series In this section we learn how to represent some familiar functions as sums of power series. You might wonder why we would ever want to express a known function as a sum of infinitely many terms. We will see later that this strategy is useful for integrating functions that don’t have elementary antiderivatives and for approximating functions by polynomials. (Scientists do this to simplify the expressions they deal with; computer scientists do this to evaluate functions on calculators and computers.) ■ Representations of Functions using Geometric Series We will obtain power series representations for several functions by manipulating geometric series. We start with an equation that we have seen before. 1 2 x −1 1 x 1 x 2 1 x 3 1 ∙∙∙−o ` n−0 x n |x| , 1 We first encountered this equation in Example 11.2.7, where we obtained it by observing that the series is a geometric series with a −1 and r −x. Here our point of view is different: we now regard Equation 1 as expressing the function fsxd −1ys1 2 xd as a sum of a power series. We say that ` n−0 x n, |x| , 1, is a power series representation of 1ys1 2 xd on the interval s21, 1d. A geometric illustration of Equation 1 is shown in Figure 1. Because the sum of a series is the limit of the sequence of partial sums, we have 1 2 x −lim n l ` snsxd where snsxd −1 1 x 1 x 2 1 ∙∙∙1 x n is the n th partial sum. Notice that as n increases, snsxd becomes a better approximation to fsxd for 21 , x , 1. y _1 f s™ s∞ sˆ s¡¡ The power series (1) that represents the function fsxd −1ys1 2 xd can be used to obtain power series representations of many other functions, as we see in the following examples. 11.9 FIGURE 1 fsxd − 1 2 x and some of its partial sums

# CHAPTER 11     Sequences, Series, and Power Series

EXAMPLE 1 Express 1ys1 1 x 2d as the sum of a power series and find the interval of convergence. SOLUTION Replacing x by 2x 2 in Equation 1, we have

1 1 x 2 − 1 2 s2x 2d −o ` n−0 s2x 2dn −o ` n−0 s21dnx 2n −1 2 x 2 1 x 4 2 x 6 1 x 8 2 ∙∙∙ Because this is a geometric series, it converges when |2x 2| , 1, that is, x 2 , 1, or |x| , 1. Therefore the interval of convergence is s21, 1d. (Of course, we could have determined the radius of convergence by applying the Ratio Test, but that much work is unnecessary here.) ■ EXAMPLE 2 Find a power series representation for 1ysx 1 2d. SOLUTION In order to put this function in the form of the left side of Equation 1, we first factor a 2 from the denominator:

2 1 x − 2S1 1 x 2D − 2F1 2S2 x 2DG −1 2 o ` n−0 S2 x 2D n −o ` n−0 s21dn 2n11 x n This series converges when |2xy2| , 1, that is, |x| , 2. So the interval of convergence is s22, 2d. ■ EXAMPLE 3 Find a power series representation of x 3ysx 1 2d. SOLUTION Since this function is just x 3 times the function in Example 2, all we have to do is to multiply that series by x 3: x 3 x 1 2 −x 3 x 1 2 −x 3 o ` n−0 s21dn 2n11 x n −o ` n−0 s21dn 2n11 x n13 −1 2 x 3 2 1 4 x 4 1 1 8 x 5 2 1 16 x 6 1 ∙ ∙ ∙ Another way of writing this series is as follows: x 3 x 1 2 −o ` n−3 s21dn21 2n22 x n As in Example 2, the interval of convergence is s22, 2d. ■ ■ Differentiation and Integration of Power Series The sum of a power series is a function f sxd − ` n−0 cnsx 2 adn whose domain is the interval of convergence of the series. We would like to be able to differentiate and integrate such functions, and the following theorem (which we won’t prove) says that we can do so by dif­ferentiating or integrating each individual term in the series, just as we would for a polynomial. This is called term-by-term differentiation and integration. It’s legitimate to move x 3 across the sigma sign because it doesn’t depend on n. [Use Theorem 11.2.8(i) with c −x 3.]

SECTION 11.9 Representations of Functions as Power Series 2 Theorem If the power series cnsx 2 adn has radius of convergence R . 0, then the function f defined by fsxd −c0 1 c1sx 2 ad 1 c2sx 2 ad2 1 ∙∙∙−o ` n−0 cnsx 2 adn is differentiable (and therefore continuous) on the interval sa 2 R, a 1 Rd and (i) f9sxd −c1 1 2c2sx 2 ad 1 3c3sx 2 ad2 1 ∙∙∙−o ` n−1 ncnsx 2 adn21 (ii)	y fsxd dx −C 1 c0sx 2 ad 1 c1 sx 2 ad2 1 c2 sx 2 ad3 1 ∙∙∙

−C 1 o ` n−0 cn sx 2 adn11 n 1 1 The radii of convergence of the power series in Equations (i) and (ii) are both R. In part (i), the sum starts at n −1 because the derivative of c0 , the constant term of f, is 0. In part (ii), y c0 dx −c0x 1 C1 is written as c0sx 2 ad 1 C, where C −C1 1 ac0 , so all the terms of the series have the same form. NOTE 1 Equations (i) and (ii) in Theorem 2 can be rewritten in the form (iii) d dxFo ` n−0 cnsx 2 adnG −o ` n−0 dx fcnsx 2 adng (iv) y Fo ` n−0 cnsx 2 adnGdx −o ` n−0 y cnsx 2 adn dx We know that, for finite sums, the derivative of a sum is the sum of the derivatives and the integral of a sum is the sum of the integrals. Equations (iii) and (iv) assert that the same is true for infinite sums, provided we are dealing with power series. (For other types of series of functions the situation is not as simple; see Exercise 44.) NOTE 2 Although Theorem 2 says that the radius of convergence remains the same when a power series is differentiated or integrated, this does not mean that the interval of convergence remains the same. It may happen that the original series converges at an endpoint, whereas the differentiated series diverges there. (See Exercise 45.) EXAMPLE 4 Express 1ys1 2 xd2 as a power series by differentiating Equation 1. What is the radius of convergence? SOLUTION We start with 1 2 x −1 1 x 1 x 2 1 x 3 1 ∙ ∙ ∙−o ` n−0 x n Differentiating each side, we get s1 2 xd2 −1 1 2x 1 3x 2 1 ∙ ∙ ∙−o ` n−1 nx n21 The idea of differentiating a power series term by term is the basis for a powerful method for solving differential equations. In Exercises 37–40 you will see how a function expressed as a power series can be a solution to a differential equation.

# CHAPTER 11     Sequences, Series, and Power Series

If we wish, we can replace n by n 1 1 and write the answer as s1 2 xd2 −o ` n−0 sn 1 1dx n According to Theorem 2, the radius of convergence of the differentiated series is the same as the radius of convergence of the original series, namely, R −1. ■ EXAMPLE 5 Find a power series representation for lns1 1 xd and its radius of convergence. SOLUTION We notice that the derivative of this function is 1ys1 1 xd. From Equation 1 we have 1 1 x − 1 2 s2xd −1 2 x 1 x 2 2 x 3 1 ∙ ∙ ∙ |x| , 1 Integrating both sides of this equation, we get lns1 1 xd −y 1 1 x dx −y s1 2 x 1 x 2 2 x 3 1 ∙∙∙d dx −x 2 x 2 2 1 x 3 3 2 x 4 4 1 ∙∙∙1 C

−o ` n−1 s21dn21 x n n 1 C |x| , 1 To determine the value of C we put x −0 in this equation and obtain lns1 1 0d −C. Thus C −0 and lns1 1 xd −x 2 x 2 2 1 x 3 3 2 x 4 4 1 ∙∙∙−o ` n−1 s21dn21 x n n |x| , 1 The radius of convergence is the same as for the original series: R −1. ■ EXAMPLE 6 Find a power series representation for fsxd −tan21x. SOLUTION We observe that f9sxd −1ys1 1 x 2d and find the required series by integrating the power series for 1ys1 1 x 2d found in Example 1. tan21x −y 1 1 x 2 dx −y s1 2 x 2 1 x 4 2 x 6 1 ∙∙∙d dx −C 1 x 2 x 3 3 1 x 5 5 2 x 7 7 1 ∙∙∙ To find C we put x −0 and obtain C −tan21 0 −0. Therefore tan21x −x 2 x 3 3 1 x 5 5 2 x 7 7 1 ∙∙∙ −o ` n−0 s21dn x 2n11 2n 1 1 Since the radius of convergence of the series for 1ys1 1 x 2d is 1, the radius of convergence of this series for tan21x is also 1. ■ The power series for tan21x obtained in Example 6 is called Gregory’s series after the Scottish mathematician James Gregory (1638–1675), who had anticipated some of Newton’s discoveries. We have shown that Gregory’s series is valid when 21 , x , 1, but it turns out (although it isn’t easy to prove) that it is also valid when x −61. Notice that when x −1 the series becomes

4 −1 2 1 3 1 1 5 2 1 7 1 ∙∙∙ This beautiful result is known as the Leibniz formula for .

SECTION 11.9 Representations of Functions as Power Series EXAMPLE 7 (a) Evaluate y f1ys1 1 x 7dg dx as a power series. (b) Use part (a) to approximate y 0.5 0 f1ys1 1 x 7dg dx correct to within 1027. SOLUTION (a) The first step is to express the integrand, 1ys1 1 x 7d, as the sum of a power series. As in Example 1, we start with Equation 1 and replace x by 2x 7: 1 1 x 7 − 1 2 s2x 7d −o ` n−0 s2x 7dn −o ` n−0 s21dnx 7n −1 2 x 7 1 x 14 2 ∙∙∙ Now we integrate term by term: y 1 1 x 7 dx −y o ` n−0 s21dnx 7n dx −C 1 o ` n−0 s21dn x 7n11 7n 1 1 −C 1 x 2 x 8 8 1 x 15 15 2 x 22 22 1 ∙∙∙ This series converges for |2x 7| , 1, that is, for |x| , 1. (b) In applying the Fundamental Theorem of Calculus, it doesn’t matter which antiderivative we use, so let’s use the antiderivative from part (a) with C −0: y 0.5 1 1 x 7 dx −Fx 2 x 8 8 1 x 15 15 2 x 22 22 1 ∙∙∙G 1y2 −1 2 2 8 ∙ 28 1 15 ∙ 215 2 22 ∙ 222 1 ∙ ∙ ∙1 s21dn s7n 1 1d27n11 1 ∙ ∙ ∙ This infinite series is the exact value of the definite integral, but since it is an alternating series, we can approximate the sum using the Alternating Series Estimation Theorem. If we stop adding after the term with n −3, the error is smaller than the term with n −4: 29 ∙ 229 < 6.4 3 10211 So we have

y 0.5 1 1 x 7 dx < 1 2 2 8 28 1 15 215 2 22 222 < 0.49951374 ■ ■ Functions Defined by Power Series Some of the most important functions in the sciences are defined by power series and are not expressible in terms of elementary functions (as described in Section 7.5). Many of these arise naturally as solutions of differential equations. One such class of functions is the Bessel functions, named after the German astronomer Friedrich Bessel (1784 –1846). These functions first arose when Bessel solved Kepler’s equation for describing planetary motion. Since that time, Bessel functions have been applied in many different physical situations, including the temperature distribution in a circular plate and the shape of a vibrating drumhead. Bessel functions appear in the next example as well as in Exercises 39 and 40. Other examples of functions defined by power series are given in Exercises 38 and 41. This example demonstrates one way in which power series representations are useful. Integrating 1ys1 1 x 7d by hand is incredibly difficult. Different computer algebra systems return different forms of the answer, but they are all extremely complicated. The infinite series answer that we obtain in Exam­ple 7(a) is actually much easier to deal with than the finite answer provided by a computer.

# CHAPTER 11     Sequences, Series, and Power Series

EXAMPLE 8 The Bessel function of order 0 is defined by J0sxd −o ` n−0 s21dn x 2n 22n sn!d2 (a) Find the domain of J0. (b) Find the derivative of J0. SOLUTION (a) Let an −s21dn x 2nyf22n sn!d2g. Then Z an11 an Z −Z s21dn11 x 2sn11d 22sn11d fsn 1 1d!g2 22n sn!d2 s21dn x 2n Z − x 2n12 22n12 sn 1 1d2 sn!d2 22n sn!d2 x 2n − x 2 4sn 1 1d2 l 0 , 1 for all x Thus, by the Ratio Test, the given series converges for all values of x. In other words, the domain of the Bessel function J0 is s2`, `d −R. (b) By Theorem 2, J0 is differentiable for all x and its derivative is found by term-byterm differentiation as follows:

J09sxd −o ` n−0 dx s21dn x 2n 22n sn!d2 −o ` n−1 s21dn 2nx 2n21 22n sn!d2

■ Recall that the sum of a series is equal to the limit of the sequence of partial sums. So when we define the Bessel function in Example 8 as the sum of a series we mean that, for every real number x, J0sxd −lim nl` snsxd where snsxd −o n i−0 s21di x 2i 22i si!d2 The first few partial sums are s0sxd −1 s1sxd −1 2 x 2 s2sxd −1 2 x 2 4 1 x 4 s3sxd −1 2 x 2 4 1 x 4 64 2 x 6 s4sxd −1 2 x 2 4 1 x 4 64 2 x 6 2304 1 x 8 147,456 Figure 2 shows the graphs of these partial sums, which are polynomials. They are all approximations to the function J0, but the approximations become better when more terms are included. Figure 3 shows a more complete graph of the Bessel function. A computer-generated model, involving Bessel functions and cosine functions, of a vibrating drumhead. s¢ y s¡ s™ s£ s¸ J¸ FIGURE 2 Partial sums of the Bessel function J0 y _10 y=J¸(x) FIGURE 3

SECTION 11.9 Representations of Functions as Power Series 11.9 Exercises 1. If the radius of convergence of the power series ` n−0 cnx n is 10, what is the radius of convergence of the series

` n−1 ncnx n21? Why? 2. Suppose you know that the series ` n−0 bnx n converges for | x| , 2. What can you say about the following series? Why? o ` n−0

bn n 1 1 x n11 3–12 Find a power series representation for the function and determine the interval of convergence. 3. f sxd − 1 1 x 4. fsxd − 1 1 x 5. fsxd − 1 2 x 2 6. f sxd − 1 2 4x 2 7. f sxd − 3 2 x 8. f sxd − 2x 1 3 9. f sxd − x 2 x 4 1 16 10. f sxd − 2x 2 1 1 11. f sxd −x 2 1 x 1 2 12. f sxd − x 1 a x 2 1 a 2, a . 0 13–14 Express the function as the sum of a power series by first using partial fractions. Find the interval of convergence. 13. f sxd − 2x 2 4 x 2 2 4x 1 3 14. f sxd − 2x 1 3 x 2 1 3x 1 2 15. (a) Use differentiation to find a power series representation for f sxd − s1 1 xd2

What is the radius of convergence?

(b) Use part (a) to find a power series for f sxd − s1 1 xd3

(c) Use part (b) to find a power series for f sxd − x 2 s1 1 xd3 16. (a) Use Equation 1 to find a power series representation for f sxd −lns1 2 xd. What is the radius of convergence?

(b) Use part (a) to find a power series for f sxd −x lns1 2 xd.

(c) By putting x −1 2 in your result from part (a), express ln 2 as the sum of an infinite series. 17–22 Find a power series representation for the function and determine the radius of convergence. 17. f sxd − s1 1 4xd2 18. f sxd −S 2 2 xD 19. f sxd − 1 1 x s1 2 xd2 20. f sxd −x 2 1 x s1 2 xd3 21. f sxd −lns5 2 xd 22. f sxd −x 2 tan21sx 3d 23–26 Find a power series representation for f, and graph f and several partial sums snsxd on the same screen. What happens as n increases? 23. f sxd − x 2 x 2 1 1 24. f sxd −lns1 1 x 4d 25. f sxd −lnS 1 1 x 1 2 xD 26. f sxd −tan21s2xd 27–30 Evaluate the indefinite integral as a power series. What is the radius of convergence? 27. y t 1 2 t 8 dt 28. y t 1 1 t 3 dt 29. y x 2 lns1 1 xd dx 30. y tan21x 31–34 Use a power series to approximate the definite integral to six decimal places. 31. y 0.3 1 1 x 3 dx 32. y 1y2 0 arctan x 2 dx 33. y 0.2 x lns1 1 x 2d dx 34. y 0.3 x 2 1 1 x 4 dx 35. Use the result of Example 6 to compute arctan 0.2 correct to five decimal places. 36. Use the result of Example 5 to compute ln 1.1 correct to four decimal places. 37. (a) Show that the function f sxd −o ` n−0 x n n!

is a solution of the differential equation f 9sxd −f sxd

(b) Show that f sxd −e x. ;

# CHAPTER 11     Sequences, Series, and Power Series

38. Show that the function f sxd −o ` n−0 s21dnx 2n s2nd! is a solution of the differential equation f 0sxd 1 f sxd −0 39. (a) Show that J0 (the Bessel function of order 0 given in Example 8) satisfies the differential equation x 2J00sxd 1 x J09sxd 1 x 2J0sxd −0

(b) Evaluate y 0 J0sxd dx correct to three decimal places. 40. The Bessel function of order 1 is defined by J1sxd −o ` n−0

s21dnx 2n11 n!sn 1 1d!22n11

(a) Find the domain of J1.

(b) Show that J1 satisfies the differential equation x 2J10sxd 1 x J19sxd 1 sx 2 2 1dJ1sxd −0

(c) Show that J09sxd −2J1sxd. 41. The function A defined by Asxd −1 1 x 3 2 ? 3 1 x 6 2 ? 3 ? 5 ? 6 1 x 9 2 ? 3 ? 5 ? 6 ? 8 ? 9 1 ∙ ∙ ∙ is called an Airy function after the English mathematician and astronomer Sir George Airy (1801–1892).

(a) Find the domain of the Airy function.

(b) Graph the first several partial sums on a common screen.

(c) Use a computer algebra system that has built-in Airy functions to graph A on the same screen as the partial sums in part (b) and observe how the partial sums approximate A. 42. If f sxd − ` n−0 cnx n, where cn14 −cn for all n > 0, find the interval of convergence of the series and a formula for f sxd. 43. A function f is defined by f sxd −1 1 2x 1 x 2 1 2x 3 1 x 4 1 ∙∙∙ that is, its coefficients are c2n −1 and c2n11 −2 for all n > 0. Find the interval of convergence of the series and find an explicit formula for f sxd. 44. Let fnsxd −ssin nxdyn2. Show that the series fnsxd converges for all values of x but the series of derivatives fn9sxd diverges when x −2n, n an integer. For what values of x does the series fn0sxd converge? 45. Let f sxd −o ` n−1 x n n2 Find the intervals of convergence for f, f 9, and f 0. ; 46. (a) Starting with the geometric series ` n−0 x n, find the sum of the series o ` n−1 nx n21 | x| , 1

(b) Find the sum of each of the following series.

(i) o ` n−1 nx n, | x| , 1 (ii) o ` n−1 n 2n

(c) Find the sum of each of the following series.

(i) o ` n−2 nsn 2 1dx n, | x| , 1

(ii) o ` n−2 n2 2 n 2n

(iii) o ` n−1 n2 2n 47. If fsxd −1ys1 2 xd, find a power series representation for hsxd −xf 9sxd 1 x 2f 0sxd and determine the radius of convergence. Use this to show that o ` n−1 n2 2n −6 48. Use the power series representation of fsxd −1ys1 2 xd2 and the fact that 9801 −992 to show that 1y9801 is a repeating decimal that contains every two digit number in order, except for 98, as shown. 9801 −0.00 01 02 03 c 96 97 99 fHint: Consider x − 100 .g 49. Use the power series for tan 21x to prove the following expression for as the sum of an infinite series: −2s3 o ` n−0

s21dn s2n 1 1d3n 50. (a) By completing the square, show that y 1y2 x 2 2 x 1 1 −

3s3

(b) By factoring x 3 1 1 as a sum of cubes, rewrite the integral in part (a). Then express 1ysx 3 1 1d as the sum of a power series and use it to prove the following formula for : −3s3 o ` n−0 s21dn 8 n S 3n 1 1 1 3n 1 2D 51. Use the Ratio Test to show that if the series ` n−0 cnx n has radius of convergence R, then each of the series o ` n−1 ncnx n21 and o ` n−0 cn x n11 n 1 1 also has radius of convergence R.
