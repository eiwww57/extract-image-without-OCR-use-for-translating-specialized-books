# 11.4 The Comparison Tests

# CHAPTER 11     Sequences, Series, and Power Series

(b) Interpret tn 2 tn11 −flnsn 1 1d 2 ln ng 2 n 1 1

as a difference of areas to show that tn 2 tn11 . 0. Therefore htnj is a decreasing sequence.

(c) Use the Monotonic Sequence Theorem to show that htnj is convergent. 47. Find all positive values of b for which the series o ` n−1 b ln n converges. 48. Find all values of c for which the following series converges. o ` n−1S n 2 n 1 1D The Comparison Tests In the comparison tests the idea is to compare a given series with a series that is known to be convergent or divergent. If two series have only positive terms, we can compare corresponding terms directly to see which are larger (the Direct Comparison Test) or we can investigate the limit of the ratios of corresponding terms (the Limit Comparison Test). ■ The Direct Comparison Test Let’s consider the two series o ` n−1

2n 1 1 and o ` n−1 2n The second series o ` n−1 1y2n is a geometric series with a −1 2 and r −1 2 and is therefore convergent. Since these series are so similar, we may have the feeling that the first series must converge also. In fact, it does. The inequality 2n 1 1 , 1 2n shows that the series 1ys2n 1 1d has smaller terms than those of the geometric series

1y2n and therefore all its partial sums are also smaller than 1 (the sum of the geometric series). This means that its partial sums form a bounded increasing sequence, which is convergent. It also follows that the sum of the series is less than the sum of the geometric series: o ` n−1

2n 1 1 , 1 Similar reasoning can be used to prove the following test, which applies only to series whose terms are positive. The first part says that if we have a series whose terms are smaller than those of a known convergent series, then our series is also convergent. The second part says that if we start with a series whose terms are larger than those of a known divergent series, then it too is divergent. The Direct Comparison Test Suppose that an and bn are series with positive terms. (i) If bn is convergent and an < bn for all n, then an is also convergent. (ii) If bn is divergent and an > bn for all n, then an is also divergent. 11.4

SECTION 11.4 The Comparison Tests PROOF (i) Let sn −o n i−1 ai tn −o n i−1 bi t −o ` n−1 bn Since both series have positive terms, the sequences hsnj and htnj are increasing ssn11 −sn 1 an11 > snd. Also tn l t, so tn < t for all n. Since ai < bi, we have sn < tn . Thus sn < t for all n. This means that hsnj is increasing and bounded above and therefore converges by the Monotonic Sequence Theorem. Thus an converges. (ii) If bn is divergent, then tn l ` (since htnj is increasing). But ai > bi so sn > tn . Thus sn l `. Therefore an diverges. ■ In using the Direct Comparison Test we must, of course, have some known series bn for the purpose of comparison. Most of the time we use one of these series: ● A p-series f 1yn p con­verges if p . 1 and diverges if p < 1; see (11.3.1)g ● A geometric series f ar n21 converges if |r| , 1 and diverges if |r| > 1; see (11.2.4)g EXAMPLE 1 Determine whether the series o ` n−1

2n2 1 4n 1 3 converges or diverges. SOLUTION For large n the dominant term in the denominator is 2n2, so we compare the given series with the series 5ys2n2d. Observe that 2n2 1 4n 1 3 , 2n2 because the left side has a bigger denominator. (In the notation of the Direct Comparison Test, an is the left side and bn is the right side.) We know that o ` n−1 2n2 −5 2 o ` n−1 n2 is convergent because it’s a constant times a p-series with p −2 . 1. Therefore o ` n−1

2n2 1 4n 1 3 is convergent by part (i) of the Direct Comparison Test. ■ NOTE Although the condition an < bn or an > bn in the Direct Comparison Test is given for all n, we need verify only that it holds for n > N, where N is some fixed integer, because the convergence of a series is not affected by a finite number of terms. This is illustrated in the next example. EXAMPLE 2 Test the series o ` k−1 ln k k for convergence or divergence. SOLUTION We used the Integral Test to test this series in Example 11.3.4, but we can also test it by comparing it with the harmonic series. Observe that ln k . 1 for k > 3 and so ln k k . 1 k k > 3 It is important to keep in mind the distinction between a sequence and a series. A sequence is a list of numbers, whereas a series is a sum. With every series an there are two associated sequences: the sequence hanj of terms and the sequence hsnj of partial sums. Standard series for use with the comparison tests

# CHAPTER 11     Sequences, Series, and Power Series

We know that 1yk is divergent (p-series with p −1). Thus the given series is divergent by the Direct Comparison Test. ■ ■ Limit Comparison Test The Direct Comparison Test is conclusive only if the terms of the series being tested are smaller than those of a convergent series or larger than those of a divergent series. If the terms are larger than the terms of a convergent series or smaller than those of a divergent series, then the Direct Comparison Test doesn’t apply. Consider, for instance, the series o ` n−1

2n 2 1 The inequality 2n 2 1 . 1 2n is useless as far as the Direct Comparison Test is concerned because bn − ( 1 2) n is convergent and an . bn . Nonetheless, we have the feeling that 1ys2n 2 1d ought to be convergent because it is very similar to the convergent geometric series ( 1 ) n. In such cases the following test can be used. The Limit Comparison Test Suppose that an and bn are series with positive terms. If n l ` an bn −c where c is a finite number and c . 0, then either both series converge or both diverge. PROOF Let m and M be positive numbers such that m , c , M. Because anybn is close to c for large n, there is an integer N such that m , an bn , M when n . N and so mbn , an , Mbn when n . N If bn converges, so does Mbn . Thus an converges by part (i) of the Direct Comparison Test. If bn diverges, so does mbn and part (ii) of the Direct Comparison Test shows that an diverges. ■ EXAMPLE 3 Test the series o ` n−1

2n 2 1 for convergence or divergence. SOLUTION We use the Limit Comparison Test with an − 2n 2 1 bn −1 2n and obtain n l ` an bn −lim n l ` 1ys2n 2 1d 1y2n −lim n l ` 2n 2n 2 1 −lim n l ` 1 2 1y2n −1 . 0 Exercises 48 and 49 deal with the cases c −0 and c −`.

SECTION 11.4 The Comparison Tests Since this limit exists and 1y2n is a convergent geometric series, the given series converges by the Limit Comparison Test. ■ EXAMPLE 4 Determine whether the series o ` n−1 2n2 1 3n s5 1 n 5 converges or diverges. SOLUTION The dominant part of the numerator is 2n2 and the dominant part of the denominator is sn5 −n 5y2. This suggests taking an −2n2 1 3n s5 1 n 5 bn −2n2 n 5y2 − n 1y2 n l ` an bn −lim n l ` 2n2 1 3n s5 1 n 5 n1y2 −lim n l ` 2n5y2 1 3n3y2 2s5 1 n 5 −lim n l ` 2 1 3 n 2Î n5 1 1 − 2 1 0 2s0 1 1 −1 Since bn −2 1yn1y2 is divergent (p-series with p −1 2 , 1), the given series diverges by the Limit Comparison Test. ■ Notice that in testing many series we find a suitable comparison series bn by keeping only the highest powers in the numerator and denominator. ■ Estimating Sums If we have used the Direct Comparison Test to show that a series an converges by comparison with a series bn, then we may be able to estimate the sum an by comparing remainders. As in Section 11.3, we consider the remainder Rn −s 2 sn −an11 1 an12 1 ∙∙∙ For the comparison series bn we consider the corresponding remainder Tn −t 2 tn −bn11 1 bn12 1 ∙ ∙ ∙ Since an < bn for all n, we have Rn < Tn . If bn is a p-series, we can estimate its remainder Tn as in Section 11.3. If bn is a geometric series, then Tn is the sum of a geometric series and we can sum it exactly (see Exercises 43 and 44). In either case we know that Rn is smaller than Tn . EXAMPLE 5 Use the sum of the first 100 terms to approximate the sum of the series

1ysn3 1 1d. Estimate the error involved in this approximation. SOLUTION Since n3 1 1 , 1 n3 the given series is convergent by the Direct Comparison Test. The remainder Tn for the compar­ison series 1yn3 was estimated in Example 11.3.5 using the Remainder Estimate for the Integral Test. There we found that Tn < y ` n 1 x 3 dx − 2n2

# CHAPTER 11     Sequences, Series, and Power Series

Therefore the remainder Rn for the given series satisfies Rn < Tn < 2n2 With n −100 we have R100 < 2s100d2 −0.00005 Using a calculator or a computer, we find that o ` n−1

n3 1 1 < o n−1

n3 1 1 < 0.6864538 with error less than 0.00005. ■ 11.4 Exercises 1. Suppose an and bn are series with positive terms and bn is known to be convergent.

(a) If an . bn for all n, what can you say about an? Why?

(b) If an , bn for all n, what can you say about an? Why? 2. Suppose an and bn are series with positive terms and bn is known to be divergent.

(a) If an . bn for all n, what can you say about an? Why?

(b) If an , bn for all n, what can you say about an? Why? 3. (a) Use the Direct Comparison Test to show that the first series converges by comparing it to the second series. o ` n−2

n n3 1 5 o ` n−2 n2

(b) Use the Limit Comparison Test to show that that the first series converges by comparing it to the second series. o ` n−2

n n3 2 5 o ` n−2 n2 4. (a) Use the Direct Comparison Test to show that the first series diverges by comparing it to the second series. o ` n−2 n2 1 n n3 2 2 o ` n−2 n

(b) Use the Limit Comparison Test to show that that the first series diverges by comparing it to the second series. o ` n−2 n2 2 n n3 1 2 o ` n−2 n 5. Which of the following inequalities can be used to show that

` n−1 ny sn3 1 1d converges?

(a) n n3 1 1 > n3 1 1 (b) n n3 1 1 < 1 n

(c) n n3 1 1 < 1 n2 6. Which of the following inequalities can be used to show that

` n−1 ny sn2 1 1d diverges?

(a) n n2 1 1 > n2 1 1 (b) n n2 1 1 < 1 n

(c) n n2 1 1 > 1 2n 7–40 Determine whether the series converges or diverges. 7. o ` n−1

n3 1 8 8. o ` n−2

sn 2 1 9. o ` n−1 n 1 1 nsn 10. o ` n−1 n 2 1 n3 1 1 11. o ` n−1

9 n 3 1 10 n 12. o ` n−1

6n 5n 2 1 13. o ` n−2 ln n 14. o ` k−1 k sin2k 1 1 k 3 15. o ` k−1

s 3 k sk 3 1 4k 1 3 16. o ` k−1 s2k 2 1dsk 2 2 1d sk 1 1dsk 2 1 4d2 17. o ` n−1 1 1 cos n e n

18. o ` n−1

s 3 3n 4 1 1 19. o ` n−1 4n11 3n 2 2 20. o ` n−1 n n 21. o ` n−1

sn 2 1 1 22. o ` n−1

sn 1 2 23. o ` n−1 n 1 1 n3 1 n 24. o ` n−1 n2 1 n 1 1 n4 1 n2
