# 11.6 The Ratio and Root Tests

# CHAPTER 11     Sequences, Series, and Power Series

52. Prove that if an is a conditionally convergent series and r is any real number, then there is a rearrangement of an whose sum is r. [Hints: Use the notation of Exercise 51. Take just enough positive terms an1 so that their sum is greater than r. Then add just enough negative terms an2 so that the cumulative sum is less than r. Continue in this manner and use Theorem 11.2.6.] 53. Suppose the series an is conditionally convergent.

(a) Prove that the series n2an is divergent.

(b) Conditional convergence of an is not enough to determine whether nan is convergent. Show this by giving an example of a conditionally convergent series such that nan converges and an example where nan diverges. The Ratio and Root Tests One way to determine how quickly the terms of a series are decreasing (or increasing) is to calculate the ratios of consecutive terms. For a geometric series ar n21 we have |an11yan| −|r| for all n, and the series converges if |r| , 1. The Ratio Test tells us that for any series, if the ratios |an11yan| approach a number less than 1 as n l `, then the series converges. The proofs of both the Ratio Test and the Root Test involve comparing a series with a geometric series. ■ The Ratio Test The following test is very useful in determining whether a given series is absolutely convergent. The Ratio Test (i) If lim nl` Z an11 an Z −L , 1, then the series o ` n−1 an is absolutely convergent

(and therefore convergent). (ii) If lim nl` Z an11 an Z −L . 1 or lim nl` Z an11 an Z −`, then the series o ` n−1 an is

divergent. (iii) If lim nl` Z an11 an Z −1, the Ratio Test is inconclusive; that is, no conclusion

can be drawn about the convergence or divergence of an . PROOF (i) The idea is to compare the given series with a convergent geometric series. Since L , 1, we can choose a number r such that L , r , 1. Since n l ` Z an11 an Z −L and L , r the ratio |an11yan| will eventually be less than r; that is, there exists an integer N such that Z an11 an Z , r whenever n > N or, equivalently, |an11| , |an|r whenever n > N 11.6

SECTION 11.6 The Ratio and Root Tests Putting n successively equal to N, N 1 1, N 1 2, . . . in (1), we obtain |aN11| , |aN|r |aN12| , |aN11|r , |aN|r 2 |aN13| , |aN12|r , |aN|r 3 and, in general, |aN1k| , |aN|r k for all k > 1 Now the series o ` k−1 |aN|r k −|aN|r 1 |aN|r 2 1 |aN|r 3 1 ∙ ∙ ∙ is convergent because it is a geometric series with 0 , r , 1. So the inequality (2), together with the Direct Comparison Test, shows that the series o ` n−N11 |an| −o ` k−1 |aN1k| −|aN11| 1 |aN12| 1 |aN13| 1 ∙ ∙ ∙ is also convergent. It follows that the series ` n−1 |an| is convergent. (Recall that a finite number of terms doesn’t affect convergence.) Therefore an is absolutely convergent. (ii) If |an11yan|l L . 1 or |an11yan|l `, then the ratio |an11yan| will eventually be greater than 1; that is, there exists an integer N such that Z an11 an Z . 1 whenever n > N This means that |an11| . |an| whenever n > N and so nl` an ± 0 Therefore an diverges by the Test for Divergence. ■ EXAMPLE 1 Test the series o ` n−1 s21dn n3 3n for absolute convergence. SOLUTION We use the Ratio Test with an −s21dn n3y3n: Z an11 an Z − s21dn11sn 1 1d3 3n11 s21dn n3 3n −sn 1 1d3 3n11 3n n3 −1 3 S n 1 1 n D −1 3 S1 1 1 nD l 1 3 , 1 Thus, by the Ratio Test, the given series is absolutely convergent. ■ Estimating Sums In the preceding three sections we used various methods for estimating the sum of a series—the method depended on which test was used to prove convergence. What about series for which the Ratio Test works? There are two possibilities: If the series happens to be an alternating series, as in Example 1, then it is best to use the methods of Section 11.5. If the terms are all positive, then use the special methods explained in Exercise 42.

# CHAPTER 11     Sequences, Series, and Power Series

EXAMPLE 2 Test the convergence of the series o ` n−1 n n n! . SOLUTION Since the terms an −n nyn! are positive, we don’t need the absolute value signs. an11 an −sn 1 1dn11 sn 1 1d! n! n n −sn 1 1dsn 1 1dn sn 1 1d n! n! n n −S n 1 1 n D n −S1 1 1 nD n l e as n l ` (see Equation 3.6.6). Since e . 1, the given series is divergent by the Ratio Test. ■ NOTE Although the Ratio Test works in Example 2, an easier method is to use the Test for Divergence. Since an −nn n! −n n n ∙ ∙ ∙ n 1 2 3 ∙ ∙ ∙ n > n it follows that an does not approach 0 as n l `. Therefore the given series is divergent by the Test for Divergence. EXAMPLE 3 Part (iii) of the Ratio Test says that if limn l ` |an11yan| −1, then the test gives no information. For instance, let’s apply the Ratio Test to each of the following series: o ` n−1 n o ` n−1 n2 In the first series an −1yn and Z an11 an Z −1ysn 1 1d 1yn − n n 1 1 l 1 as n l ` In the second series an −1yn2 and Z an11 an Z −1ysn 1 1d2 1yn 2 −S n n 1 1D l 1 as n l ` In both cases the Ratio Test fails to determine whether the series converges or diverges, so we must try another test. Here the first series is the harmonic series, which we know diverges; the second series is a p-series with p . 1, so it converges. ■ ■ The Root Test The following test is convenient to apply when nth powers occur. Its proof is similar to the proof of the Ratio Test and is left as Exercise 45. The Ratio Test is usually conclusive if the nth term of the series contains an exponential or a factorial, as in Examples 1 and 2. The test will always fail for p -series, as in Example 3.

SECTION 11.6 The Ratio and Root Tests The Root Test (i) If lim n l `s n |an| −L , 1, then the series o ` n−1 an is absolutely convergent

(and therefore convergent). (ii) If lim n l ` s n |an| −L . 1 or lim n l ` s n |an| −`, then the series o ` n−1 an is

divergent. (iii) If lim n l ` s n |an| −1, the Root Test is inconclusive. If lim n l ` s n |an| −1, then part (iii) of the Root Test says that the test gives no information. The series an could converge or diverge. (If L −1 in the Ratio Test, don’t try the Root Test because L will again be 1. And if L −1 in the Root Test, don’t try the Ratio Test because it will fail too.) EXAMPLE 4 Test the convergence of the series o ` n−1 S 2n 1 3 3n 1 2D n . SOLUTION an −S 2n 1 3 3n 1 2D n s n |an| −2n 1 3 3n 1 2 − 2 1 3 n 3 1 2 n l 2 3 , 1 Thus the given series is absolutely convergent (and therefore convergent) by the Root Test. ■ EXAMPLE 5 Determine whether the series o ` n−1S n n 1 1D n converges or diverges. SOLUTION Here it seems natural to apply the Root Test: s n |an| − n n 1 1 l 1 as n l ` Since this limit is 1, the Root Test is inconclusive. However, using Equation 3.6.6 we see that an −S n n 1 1D n − 1S n 1 1 n D n l 1 e as n l ` Since this limit is different from zero, the series diverges by the Test for Divergence. ■ Example 5 serves as a reminder that when testing a series for convergence or divergence it is often helpful to apply the Test for Divergence before attempting other tests.

# CHAPTER 11     Sequences, Series, and Power Series

11.6 Exercises 1. What can you say about the series an in each of the following cases?

(a) lim nl` Z an11 an Z −8

(b) lim n l ` Z an11 an Z −0.8

(c) lim n l ` Z an11 an Z −1 2. Suppose that for the series an we have limn l `| anyan11| −2. What is lim n l ` | an11yan| ? Does the series converge? 3–20 Use the Ratio Test to determine whether the series is convergent or divergent. 3. o ` n−1 n 5n 4. o ` n−1 s22dn n2 5. o ` n−1 s21dn21 3n 2nn3 6. o ` n−0

s23dn s2n 1 1d! 7. o ` k−1 k! 8. o ` k−1 ke2k 9. o ` n−1

10 n sn 1 1d 42n11 10. o ` n−1 n! 100 n 11. o ` n−1

n n s23dn21 12. o ` n−1

n10 s210d n11 13. o ` n−1 cossny3d n!

14. o ` n−1 n! n n 15. o ` n−1 n100 100 n n!

16. o ` n−1 s2nd! sn!d2 17. 1 2 2! 1 3 1 3! 1 3 5 2 4! 1 3 5 7 1 ∙∙∙

1 s21dn21 n! 1 3 5 ∙∙∙ s2n 2 1d 1 ∙∙∙ 18. 2 3 1 2 5 3 5 1 2 5 8 3 5 7 1 2 5 8 11 3 5 7 9 1 ∙∙∙ 19. o ` n−1 2 4 6 ∙∙∙ s2nd n! 20. o ` n−1 s21dn 2nn! 5 8 11 ∙∙∙ s3n 1 2d 21–26 Use the Root Test to determine whether the series is convergent or divergent. 21. o ` n−1 S n2 1 1 2n2 1 1D n

22. o ` n−1 s22dn n n 23. o ` n−2 s21dn21 sln ndn 24. o ` n−1 S 22n n 1 1D 5n 25. o ` n−1 S1 1 1 nD n 2

26. o ` n−0 sarctan ndn 27–34 Use any test to determine whether the series is absolutely convergent, conditionally convergent, or divergent. 27. o ` n−2 s21dn ln n n

28. o ` n−1 S 1 2 n 2 1 3nD n 29. o ` n−1 s29dn n10 n11 30. o ` n−1 n52n 10 n11 31. o ` n−2 S n ln nD n

32. o ` n−1 sinsny6d 1 1 nsn 33. o ` n−1 s21dn arctan n n2 34. o ` n−2 s21dn sn ln n fHint: ln x , sx .g 35. The terms of a series are defined recursively by the equations a1 −2 an11 −5n 1 1 4n 1 3 an Determine whether an converges or diverges. 36. A series an is defined by the equations a1 −1 an11 −2 1 cos n sn

an Determine whether an converges or diverges. 37–38 Let hbnj be a sequence of positive numbers that converges to 1 2 . Determine whether the given series is absolutely convergent. 37. o ` n−1 bn n cos n n

38. o ` n−1

s21dnn! nn b1b2b3 ∙∙∙ bn 39. For which of the following series is the Ratio Test inconclusive (that is, it fails to give a definite answer)?

(a) o ` n−1 n3 (b) o ` n−1 n 2n

(c) o ` n−1 s23dn21 sn

(d) o ` n−1

sn

1 1 n2
