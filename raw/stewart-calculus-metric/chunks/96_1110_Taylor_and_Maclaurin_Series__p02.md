# 11.10 Taylor and Maclaurin Series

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
