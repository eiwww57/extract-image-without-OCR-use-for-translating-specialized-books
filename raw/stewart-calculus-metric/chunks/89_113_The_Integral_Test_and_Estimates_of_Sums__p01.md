# 11.3 The Integral Test and Estimates of Sums

and a2 and use a calculator to guess the limit of the sequence. (b) Find limn l ` an in terms of a1 and a2 by expressing an11 2 an in terms of a2 2 a1 and summing a series. 95. Consider the series ` n−1 n ysn 1 1d!. (a) Find the partial sums s1, s2, s3, and s4. Do you recognize the denominators? Use the pattern to guess a formula for sn . (b) Use mathematical induction to prove your guess. (c) Show that the given infinite series is convergent, and find its sum. 96. The figure shows infinitely many circles approaching the vertices of an equilateral triangle, each circle touching other circles and sides of the triangle. If the triangle has sides of length 1, find the total area occupied by the circles. start with the closed interval [0, 1] and remove the open interval ( 1 3, 2 3). That leaves the two intervals f0, 1 3g and f 2 3, 1g and we remove the open middle third of each. Four intervals remain and again we remove the open middle third of each of them. We continue this procedure indefinitely, at each step removing the open middle third of every interval that remains from the preceding step. The Cantor set consists of the numbers that remain in [0, 1] after all those intervals have been removed. (a) Show that the total length of all the intervals that are removed is 1. Despite that, the Cantor set contains infinitely many numbers. Give examples of some numbers in the Cantor set. (b) The Sierpinski carpet is a two-dimensional counterpart of the Cantor set. It is constructed by removing the center one-ninth of a square of side 1, then removing the centers of the eight smaller remaining squares, and so on. (The figure shows the first three steps of the construction.) Show that the sum of the areas of the removed squares is 1. This implies that the Sierpinski carpet has area 0.

94. (a) A sequence hanj is defined recursively by the equation an −1 2san21 1 an22d for n > 3, where a1 and a2 can be any real numbers. Experiment with various values of a1

The Integral Test and Estimates of Sums

In general, it is difficult to find the exact sum of a series. We were able to accomplish this for geometric series and for some telescoping series because in each of those cases we could find a simple formula for the nth partial sum sn . But usually it isn’t easy to discover such a formula. Therefore, in the next few sections, we develop several tests that enable us to determine whether a series is convergent or divergent without explicitly finding its sum. (In some cases, however, our methods will enable us to find good esti­mates of the sum.) Our first test involves improper integrals.

■ The Integral Test We begin by investigating the series whose terms are the reciprocals of the squares of the positive integers:

o `

n−1 1 | n 2 −1 | 12 1 1 | 22 1 1 | 32 1 1 | 42 1 1 52 1 ∙∙∙

There’s no simple formula for the sum sn of the first n terms, but the computer-generated 11.3

table of approximate values given in the margin suggests that the partial sums are approaching a number near 1.64 as n l ` and so it looks as if the series is convergent. We can confirm this impression with a geometric argument. Figure 1 shows the curve y −1yx 2 and rectangles that lie below the curve. The base of each rectangle is an interval of length 1; the height is equal to the value of the function y −1yx 2 at the right endpoint of the interval.

x y

0 | 1 | 2 | 3 | 4 | 5 y= 1 ≈

area= 1 1@

area= 1 2@ area= 1 3@ area= 1 4@ area= 1 5@

So the sum of the areas of the rectangles is

12 1 1 | 1 | 22 1 1 | 32 1 1 | 42 1 1 52 1 ∙∙∙−o `

n−1 1 n2

If we exclude the first rectangle, the total area of the remaining rectangles is smaller than the area under the curve y −1yx 2 for x > 1, which is the value of the integral y ` 1 s1yx 2d dx. In Section 7.8 we discovered that this improper integral is convergent and has value 1. So the picture shows that all the partial sums are less than

1 12 1 y ` 1 1 x 2 dx −2

Thus the partial sums are bounded. We also know that the partial sums are increasing (because all the terms are positive). Therefore the partial sums converge (by the Mono­ tonic Sequence Theorem) and so the series is convergent. The sum of the series (the limit of the partial sums) is also less than 2:

o `

n−1 1 | n 2 −1 | 12 1 1 | 22 1 1 | 32 1 1 42 1 ∙∙∙, 2

[The exact sum of this series was found by the Swiss mathematician Leonhard Euler (1707–1783) to be 2y6, but the proof of this fact is quite difficult. (See Problem 6 in the Problems Plus following Chapter 15.)] Now let’s look at the series

o `

n−1 1 sn − 1 s1 1 1 s2 1 1 s3 1 1 s4 1 1 s5 1 ∙∙∙

The table of values of sn suggests that the partial sums aren’t approaching a finite number, so we suspect that the given series may be divergent. Again we use a picture for n sn −o n

i−1 1 i 2

5 1.4636 10 1.5498 50 1.6251 100 1.6350 500 1.6429 1000 1.6439 5000 1.6447

FIGURE 1

n sn −o n

i−1 1 si 5 3.2317 10 5.0210 50 12.7524 100 18.5896 500 43.2834 1000 61.8010 5000 139.9681

confirmation. Figure 2 shows the curve y −1ysx , but this time we use rectangles whose tops lie above the curve.

x y

0 | 1 | 2 | 3 | 4 | 5 area= 1 œ„ 1 œ„ 1 œ„ 1 œ„ 1 y= 1 œ„x

area= 2 area= 3 area= 4

The base of each rectangle is an interval of length 1. The height is equal to the value of the function y −1ysx at the left endpoint of the interval. So the sum of the areas of all the rectangles is

1 s1 1 1 s2 1 1 s3 1 1 s4 1 1 s5 1 ∙∙∙−o `

n−1 1 sn

This total area is greater than the area under the curve y −1ysx for x > 1, which is equal to the integral y ` 1 (1ysx ) dx. But we know from Example 7.8.4 that this improper integral is divergent. In other words, the area under the curve is infinite. So the sum of the series must be infinite; that is, the series is divergent. The same sort of geometric reasoning that we used for these two series can be used to prove the following test. (The proof is given at the end of this section.)

The Integral Test Suppose f is a continuous, positive, decreasing function on f1, `d and let an −fsnd. Then the series ` n−1 an is convergent if and only if the improper integral y ` 1 fsxd dx is convergent. In other words: (i) If y ` 1 fsxd dx is convergent, then o `

n−1 an is convergent.

(ii) If y ` 1 fsxd dx is divergent, then o `

n−1 an is divergent.

NOTE When we use the Integral Test, it is not necessary to start the series or the integral at n −1. For instance, in testing the series

o `

n−4 1 sn 2 3d2 we use y ` 4 1 sx 2 3d2 dx

Also, it is not necessary that f be always decreasing. What is important is that f be ultimately decreasing, that is, decreasing for x larger than some number N. Then o ` n−N an is convergent, so o ` n−1 an is convergent (see the note at the end of Section 11.2). FIGURE 2

EXAMPLE 1 Test the series o `

n−1 1 n2 1 1 for convergence or divergence.

SOLUTION The function fsxd −1ysx 2 1 1d is continuous, positive, and decreasing on f1, `d so we use the Integral Test:

y ` 1 1 x 2 1 1 dx −lim t l ` y t 1 1 x 2 1 1 dx −lim t l ` tan21xg1 t

−lim t l ` Stan21t 2 4D − 2 2 4 − 4

Thus y ` 1 1ysx 2 1 1d dx is a convergent integral and so, by the Integral Test, the series o 1ysn2 1 1d is convergent. ■

EXAMPLE 2 For what values of p is the series o `

n−1 1 n p convergent? SOLUTION If p , 0, then limn l ` s1yn pd −`. If p −0, then limn l ` s1yn pd −1. In either case limn l ` s1yn pd ± 0, so the given series diverges by the Test for Divergence (11.2.7). If p . 0, then the function fsxd −1yx p is clearly continuous, positive, and decreasing on f1, `d. We found in Section 7.8 [see (7.8.2)] that

y ` 1 1 x p dx converges if p . 1 and diverges if p < 1

It follows from the Integral Test that the series 1yn p converges if p . 1 and diverges if 0 , p < 1. (For p −1, this series is the harmonic series discussed in Example 11.2.8.) ■

The series in Example 2 is called the p-series. It is important in the rest of this chapter, so we summarize the results of Example 2 for future reference as follows.

1 The p-series o `

n−1 1 n p is convergent if p . 1 and divergent if p < 1.

EXAMPLE 3 (a) The series o `

n−1 1 | n 3 −1 | 13 1 1 | 23 1 1 | 33 1 1 43 1 ∙∙∙

is convergent because it is a p-series with p −3 . 1. (b) The series o `

n−1 1 n 1y3 −o `

n−1 1 s 3 n −1 1 1 s 3 2 1 1 s 3 3 1 1 s 3 4 1 ∙∙∙

is divergent because it is a p-series with p −1 3 , 1. ■ In order to use the Integral Test we need to be able to evaluate y ` 1 f sxd dx and therefore we have to be able to find an antiderivative of f. Frequently this is difficult or impossible, so in the next three sections we develop other tests for convergence.

We can think of the convergence of a series of positive terms as depending on how “rapidly” the terms of the series approach zero. For any p-series (with p . 0) the terms an −1yn p tend toward zero, but they do so more rapidly for larger values of p.

NOTE We should not infer from the Integral Test that the sum of the series is equal to the value of the integral. In fact,

o `

n−1 1 n2 − 2 6 whereas y ` 1 1 x 2 dx −1

Therefore, in general,

o `

n−1 an ± y ` 1 fsxd dx

EXAMPLE 4 Determine whether the series o `

n−1 ln n n converges or diverges. SOLUTION The function fsxd −sln xdyx is positive and continuous for x . 1 because the logarithm function is continuous. But it is not obvious whether or not f is decreasing, so we compute its derivative:

f9sxd −s1yxdx 2 ln x x 2 −1 2 ln x x 2

Thus f9sxd , 0 when ln x . 1, that is, when x . e. It follows that f is decreasing when x . e and so we can apply the Integral Test:

y ` 1 ln x x dx −lim t l ` y | 1 ln x | t x dx −lim t l ` sln xd2 2 G 1 t

−lim t l ` sln td2 2 −`

Since this improper integral is divergent, the series sln ndyn is also divergent by the Integral Test. ■

■ Estimating the Sum of a Series Suppose we have been able to use the Integral Test to show that a series an is convergent and we now want to find an approximation to the sum s of the series. Of course, any partial sum sn is an approximation to s because limn l ` sn −s. But how good is such an approximation? To find out, we need to estimate the size of the remainder

Rn −s 2 sn −an11 1 an12 1 an13 1 ∙ ∙ ∙

The remainder Rn is the error made when sn, the sum of the first n terms, is used as an approximation to the total sum. We use the same notation and ideas as in the Integral Test, assuming that f is decreasing on fn, `d. Comparing the areas of the rectangles with the area under y −f sxd for x > n in Figure 3, we see that

Rn −a n11 1 a n12 1 ∙ ∙ ∙< y ` n f sxd dx FIGURE 3 0 x y

n . . . y=ƒ

an+1 an+2

n+1 n+2

Similarly, we see from Figure 4 that

Rn −an11 1 an12 1 ∙ ∙ ∙ > y ` n11 fsxd d x

So we have proved the following error estimate.

2 Remainder Estimate for the Integral Test Suppose f skd −ak, where f is a continuous, positive, decreasing function for x > n and o an is convergent. If Rn −s 2 sn, then y ` n11 f sxd dx < Rn < y ` n f sxd dx

EXAMPLE 5 (a) Approximate the sum of the series o1yn3 by using the sum of the first 10 terms. Estimate the error involved in this approximation. (b) How many terms are required to ensure that the sum is accurate to within 0.0005 ? SOLUTION In both parts (a) and (b) we need to know y ` n fsxd dx. With fsxd −1yx 3, which satisfies the conditions of the Integral Test, we have

y ` n 1 x 3 dx −lim t l ` F2 1 2x 2G n t −lim t l ` S2 1 2t 2 1 1 2n2D − 1 2n2

(a) Approximating the sum of the series by the 10th partial sum, we have

o `

n−1 1 | n3 < s10 −1 | 13 1 1 | 23 1 1 33 1 ∙ ∙ ∙1 1 103 < 1.1975

According to the remainder estimate in (2), we have

R10 < y ` 10 1 x 3 dx − 1 2s10d2 − 1 200

So the size of the error is at most 0.005.

(b) Accuracy to within 0.0005 means that we have to find a value of n such that Rn < 0.0005. Since Rn < y ` n 1 x 3 dx − 1 2n2

we want 1 2n2 , 0.0005

Solving this inequality, we get

n2 . 1 0.001 −1000 or n . s1000 < 31.6

We need 32 terms to ensure accuracy to within 0.0005. ■ FIGURE 4 0 x y

an+1 an+2

n+1 n+2 n . . . y=ƒ

If we add sn to each side of the inequalities in (2), we get

3 sn 1 y ` n11 fsxd dx < s < sn 1 y ` n fsxd dx

because sn 1 Rn −s. The inequalities in (3) give a lower bound and an upper bound for s. They provide a more accurate approximation to the sum of the series than the partial sum sn does.

EXAMPLE 6 Use (3) with n −10 to estimate the sum of the series o `

n−1 1 n3 .

SOLUTION The inequalities in (3) become

s10 1 y ` 11 1 x 3 dx < s < s10 1 y ` 10 1 x 3 dx

From Example 5 we know that

y ` n 1 x 3 dx − 1 2n 2

so s10 1 1 2s11d2 < s < s10 1 1 2s10d2

Using s10 < 1.197532, we get

1.201664 < s < 1.202532

If we approximate s by the midpoint of this interval, then the error is at most half the length of the interval. So

o `

n−1 1 n3 < 1.2021 with error , 0.0005 ■

If we compare Example 6 with Example 5, we see that the improved estimate in (3) can be much better than the estimate s < sn. To make the error smaller than 0.0005 we had to use 32 terms in Example 5 but only 10 terms in Example 6.

■ Proof of the Integral Test We have already seen the basic idea behind the proof of the Integral Test in Figures 1 and 2 for the series o 1yn2 and o 1ysn . For the general series o an, look at Figures 5 and 6. The area of the first shaded rectangle in Figure 5 is the value of f at the right endpoint of f1, 2g, that is, fs2d −a2. So, comparing the areas of the shaded rectangles with the area under y −fsxd from 1 to n , we see that

4 a2 1 a3 1 ∙ ∙ ∙1 an < y n 1 fsxd dx Although Euler was able to calculate the exact sum of the p-series for p −2, nobody has been able to find the exact sum for p −3. In Example 6, however, we show how to estimate this sum.

0 x y

1 | 2 | 3 | 4 5 . . . n y=ƒ

a™ | a£ | a¢ | a∞ | an

FIGURE 5

(Notice that this inequality depends on the fact that f is decreasing.) Likewise, Figure 6 shows that

5 y n 1 fsxd dx < a1 1 a2 1 ∙ ∙ ∙1 an21 (i) If y ` 1 fsxd dx is convergent, then (4) gives

o n

i−2 ai < y n 1 fsxd dx < y ` 1 fsxd dx

since fsxd > 0. Therefore

sn −a1 1 o n

i−2 ai < a1 1 y ` 1 fsxd dx −M, say

Since sn < M for all n, the sequence hsnj is bounded above. Also

sn11 −sn 1 an11 > sn

since an11 −fsn 1 1d > 0. Thus hsnj is an increasing bounded sequence and so it is con­vergent by the Monotonic Sequence Theorem (11.1.12). This means that an is convergent. (ii) If y` 1 fsxd dx is divergent, then y n 1 fsxd dx l ` as n l ` because fsxd > 0. But (5) gives y | 1 fsxd dx < o | n | n21 i−1 ai −sn21

and so sn21 l `. This implies that sn l ` and so an diverges. ■ 0 x y

1 | 2 | 3 | 4 5 . . . n y=ƒ

a¡ | a™ | a£ | a¢ an-1

FIGURE 6

11.3 Exercises

1. Draw a picture to show that

o `

n−2 1 n 1.5 , y ` 1 1 x 1.5 dx

What can you conclude about the series?

2. Suppose f is a continuous positive decreasing function for x > 1 and an −f snd. By drawing a picture, rank the following three quantities in increasing order:

y | 1 f sxd dx o | 6 | 5 i−1 ai o 6

i−2 ai

3–10 Use the Integral Test to determine whether the series is convergent or divergent.

3. o `

n−1 n23 4. o `

n−1 n20.3

5. o `

n−1 2 5n 2 1 6. o `

n−1 1 s3n 2 1d4 7. o `

n−2 n2 n3 1 1 8. o `

n−1 n2e2n3

9. o `

n−2 1 nsln nd3 10. o `

n−1 tan21n 1 1 n2

11–28 Determine whether the series is convergent or divergent.

11. o `

n−1 1 n s2 12. o `

n−3 n20.9999

13. 1 1 1 | 8 1 1 | 27 1 1 64 1 1 125 1 ∙∙∙ 14. 1 | 5 1 1 | 7 1 1 | 9 1 1 | 11 1 1 13 1 ∙∙∙ 15. 1 | 3 1 1 | 7 1 1 | 11 1 1 | 15 1 1 19 1 ∙ ∙ ∙

16. 1 1 1 2s2 1 1 3s3 1 1 4 s4 1 1 5s5 1 ∙ ∙ ∙

Use Euler’s result to find the sum of the series.

(a) o `

n−1 S 3 nD 4 (b) o `

k−5 1 sk 2 2d4

38. (a) Find the partial sum s10 of the series o ` n−1 1yn4. Estimate the error in using s10 as an approximation to the sum of the series. (b) Use (3) with n −10 to give an improved estimate of the sum. (c) Compare your estimate in part (b) with the exact value given in Exercise 37. (d) Find a value of n so that sn is within 0.00001 of the sum. 39. (a) Use the sum of the first 10 terms to estimate the sum of the series ` n−1 1yn2. How good is this estimate? (b) Improve this estimate using (3) with n −10. (c) Compare your estimate in part (b) with the exact value given in Exercise 36. (d) Find a value of n that will ensure that the error in the approximation s < sn is less than 0.001. 40. Find the sum of the series o ` n−1 ne22n correct to four decimal places. 41. Estimate o ` n−1 s2n 1 1d26 correct to five decimal places. 42. How many terms of the series o ` n−2 1yfnsln nd2g would you need to add to find its sum to within 0.01 ? 43. Show that if we want to approximate the sum of the series o ` n−1 n21.001 so that the error is less than 5 in the ninth decimal place, then we need to add more than 1011,301 terms! 44. (a) Show that the series o ` n−1 sln nd2yn2 is convergent. (b) Find an upper bound for the error in the approximation s < sn . (c) What is the smallest value of n such that this upper bound is less than 0.05 ? (d) Find sn for this value of n. 45. (a) Use (4) to show that if sn is the nth partial sum of the harmonic series, then

sn < 1 1 ln n (b) The harmonic series diverges, but very slowly. Use part (a) to show that the sum of the first million terms is less than 15 and the sum of the first billion terms is less than 22. 46. Use the following steps to show that the sequence

tn −1 1 1 | 2 1 1 | 3 1 ∙ ∙ ∙1 1 n 2 ln n

has a limit. (The value of the limit is denoted by and is called Euler’s constant.) (a) Draw a picture like Figure 6 with f sxd −1yx and interpret tn as an area [or use (5)] to show that tn . 0 for all n. 17. o `

n−1 sn 1 4 n2 18. o `

n−1 sn 1 1 n3y2

19. o `

n−1 1 n2 1 4 20. o `

n−1 1 n2 1 2n 1 2

21. o `

n−1 n 3 n 4 1 4 22. o `

n−3 3n 2 4 n2 2 2n

23. o `

n−2 1 n ln n 24. o `

n−2 ln n n2

25. o `

k−1 ke2k 26. o `

k−1 ke2k2

27. o `

n−1 1 n2 1 n3 28. o `

n−1 n n4 1 1

29–30 Explain why the Integral Test can’t be used to determine whether the series is convergent.

29. o `

n−1 cos n sn 30. o `

n−1 cos2n 1 1 n2

31–34 Find the values of p for which the series is convergent.

31. o `

n−2 1 nsln nd p 32. o `

n−3 1 n ln n flnsln ndg p

33. o `

n−1 ns1 1 n2d p 34. o `

n−1 ln n n p

35–37 The Riemann Zeta Function The function defined by

ssd −o `

n−1 1 ns

where s is a complex number, is called the Riemann zeta function.

35. For which real numbers x is sxd defined?

36. Leonhard Euler was able to calculate the exact sum of the p-series with p −2:

s2d −o `

n−1 1 n2 − 2 6

Use this fact to find the sum of each series.

(a) o `

n−2 1 n2 (b) o `

n−3 1 sn 1 1d2

(c) o `

n−1 1 s2nd2 37. Euler also found the sum of the p-series with p −4:

s4d −o `

n−1 1 n 4 − 4 90
