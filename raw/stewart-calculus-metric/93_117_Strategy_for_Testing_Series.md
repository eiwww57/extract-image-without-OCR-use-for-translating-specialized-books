# 11.7 Strategy for Testing Series

SECTION 11.7 Strategy for Testing Series

(b) Find a value of n so that sn is within 0.00005 of the sum. Use this value of n to approximate the sum of the series. 44. Use the sum of the first 10 terms to approximate the sum of the series o ` n−1 n 2n Use Exercise 42 to estimate the error. 45. Prove the Root Test. [Hint for part (i): Take any number r such that L , r , 1 and use the fact that there is an integer N such that s n | an| , r whenever n > N.] 46. Around 1910, the Indian mathematician Srinivasa Ramanujan discovered the formula −2s2

9801 o ` n−0 s4nd!s1103 1 26390nd sn!d43964n William Gosper used this series in 1985 to compute the first 17 million digits of .

(a) Verify that the series is convergent.

(b) How many correct decimal places of do you get if you use just the first term of the series? What if you use two terms? 40. For which positive integers k is the following series convergent? o ` n−1 sn!d2 sknd! 41. (a) Show that ` n−0 x nyn! converges for all x.

(b) Deduce that limn l ` x nyn! −0 for all x. 42. Let an be a series with positive terms and let rn −an11yan . Suppose that limn l ` rn −L , 1, so an converges by the Ratio Test. As usual, we let Rn be the remainder after n terms, that is, Rn −an11 1 an12 1 an13 1 ∙ ∙ ∙

(a) If hrnj is a decreasing sequence and rn11 , 1, show, by summing a geometric series, that Rn < an11 1 2 rn11

(b) If hrnj is an increasing sequence, show that Rn < an11 1 2 L 43. (a) Find the partial sum s5 of the series ` n−1 1ysn2nd. Use Exercise 42 to estimate the error in using s5 as an approximation to the sum of the series. Strategy for Testing Series We now have several ways of testing a series for convergence or divergence; the problem is to decide which test to use on which series. In this respect, testing series is similar to integrating functions. Again, there are no hard and fast rules about which test to apply to a given series, but you may find the following advice of some use. It is not wise to apply a list of the tests in a specific order until one finally works. That would be a waste of time and effort. Instead, as with integration, the main strategy is to classify the series according to its form. 1. Test for Divergence If you can see that lim n l ` an may be different from 0, then apply the Test for Divergence. 2. p-Series If the series is of the form 1yn p, then it is a p-series, which we know to be convergent if p . 1 and divergent if p < 1. 3. Geometric Series If the series has the form ar n21 or ar n, then it is a geometric series, which converges if |r| , 1 and diverges if |r| > 1. Some preliminary algebraic manipulation may be required to bring the series into this form. 4. Comparison Tests If the series has a form that is similar to a p-series or a geometric series, then one of the comparison tests should be considered. In particular, if an is a rational function or an algebraic function of n (involving roots of polynomials), then the series should be compared with a p-series. Notice that most of the series in Exercises 11.4 have this form. (The value of p should be chosen as in Sec­tion 11.4 by keeping only the highest powers of n in the numerator and denominator.) The comparison tests apply only to series with positive terms, but if an has some negative terms, then we can apply a comparison test to |an| and test for absolute convergence. 11.7

# CHAPTER 11     Sequences, Series, and Power Series

5. Alternating Series Test If the series is of the form s21dn21bn or s21dnbn , then the Alternating Series Test is an obvious possibility. Note that if bn converges, then the given series is absolutely convergent and therefore convergent. 6. Ratio Test Series that involve factorials or other products (including a constant raised to the nth power) are often conveniently tested using the Ratio Test. Bear in mind that |an11yan|l 1 as n l ` for all p-series and therefore all rational or algebraic functions of n. Thus the Ratio Test should not be used for such series. 7. Root Test If an is of the form sbndn, then the Root Test may be useful. 8. Integral Test If an −fsnd, where y ` 1 fsxd dx is easily evaluated, then the Integral Test is effective (assuming the hypotheses of this test are satisfied). In the following examples we don’t work out all the details but simply indicate which tests should be used. EXAMPLE 1 o ` n−1 n 2 1 2n 1 1 Since an l 1 2 ± 0 as n l `, we should use the Test for Divergence. ■ EXAMPLE 2 o ` n−1

sn3 1 1 3n3 1 4n2 1 2 Since an is an algebraic function of n, we compare the given series with a p-series. The comparison series for the Limit Comparison Test is bn, where

bn −sn3 3n3 −n3y2 3n3 − 3n3y2 ■ EXAMPLE 3 o ` n−1 ne2n2 Since the integral y ` 1 xe2x2 dx is easily evaluated, we use the Integral Test. The Ratio Test also works. ■ EXAMPLE 4 o ` n−1 s21dn n2 n4 1 1 Since the series is alternating, we use the Alternating Series Test. We can also observe that |an| converges (compare to 1yn2) so the given series converges absolutely and hence converges. ■ EXAMPLE 5 o ` k−1 2k k! Since the series involves k!, we use the Ratio Test. ■ EXAMPLE 6 o ` n−1

2 1 3n Since the series is closely related to the geometric series 1y3n, we use the Direct Comparison Test or the Limit Comparison Test. ■
