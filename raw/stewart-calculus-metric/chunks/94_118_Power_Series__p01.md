# 11.8 Power Series

11.7 Exercises

1–8 Two similar-looking series are given. Test each one for convergence or divergence.

1. (a) o `

n−1 1 5n (b) o `

n−1 1 5n 1 n

2. (a) o `

n−1 s21dn n3y2 (b) o `

n−1 1 n3y2

3. (a) o `

n−1 n 3n (b) o `

n−1 3n n

4. (a) o `

n−1 n 1 1 n (b) o `

n−1 s21dn n 1 1 n

5. (a) o `

n−1 n n2 1 1 (b) o ` n−1S n n2 1 1D n

6. (a) o `

n−1 ln n n (b) o `

n−10 1 n ln n

7. (a) o `

n−1 1 n 1 n! (b) o ` n−1S 1 n 1 1 n!D 8. (a) o `

n−1 1 sn2 1 1 (b) o `

n−1 1 nsn2 1 1

9–48 Test the series for convergence or divergence.

9. o `

n−1 n2 2 1 n3 1 1 10. o `

n−1 n 2 1 n3 1 1

11. o `

n−1 s21dn n2 2 1 n3 1 1 12. o `

n−1 s21dn n2 2 1 n2 1 1

13. o `

n−1 en n2 14. o `

n−1 n2n s1 1 nd3n

15. o `

n−2 1 nsln n 16. o `

n−1 s21dn21 n4 4n

17. o `

n−0 s21dn 2n s2nd! 18. o `

n−1 n2e2n3

19. o `

n−1 S 1 n3 1 1 3nD 20. o `

k−1 1 ksk 2 1 1 21. o `

n−1 3n n2 n! 22. o `

n−1 sin 2n 1 1 2n

23. o `

k−1 2 k213k11 k k 24. o `

n−1 sn4 1 1 n3 1 n

25. o `

n−1 1 3 5 ∙ ∙ ∙ s2n 2 1d 2 5 8 ∙ ∙ ∙ s3n 2 1d

26. o `

n−2 s21dn21 sn 2 1

27. o `

n−1 s21dn ln n sn 28. o `

k−1 s 3 k 2 1 k(sk 1 1) 29. o `

n−1 s21dn coss1yn2d 30. o `

k−1 1 2 1 sin k

31. o `

n−1 tans1ynd 32. o `

n−1 n sins1ynd

33. o `

n−1 4 2 cos n sn 34. o `

n−1 8 1 s21dn n n

35. o `

n−1 n! e n2 36. o `

n−1 n2 1 1 5n

37. o `

k−1 k ln k sk 1 1d3 38. o `

n−1 e 1yn n2

39. o `

n−1 s21dn cosh n 40. o `

j−1 s21d j sj j 1 5

41. o `

k−1 5 k 3 k 1 4 k 42. o `

n−1 sn!dn n4n

43. o `

n−1 S n n 1 1D n2 44. o `

n−1 1 n 1 n cos2n

45. o `

n−1 1 n111yn 46. o `

n−2 1 sln ndln n

47. o `

n−1 (s | n 2 2 1) | n | 48. o `

n−1 (s n 2 2 1)

Power Series So far we have studied series of numbers: an. Here we consider series, called power series, in which each term includes a power of the variable x: cnx n.

■ Power Series A power series is a series of the form

1 o `

n−0 cnx n −c0 1 c1x 1 c2x 2 1 c3x 3 1 ∙∙∙ 11.8

where x is a variable and the cn’s are constants called the coefficients of the series. For each number that we substitute for x, the series (1) is a series of constants that we can test for convergence or divergence. A power series may converge for some values of x and diverge for other values of x. The sum of the series is a function f sxd −c0 1 c1 x 1 c2 x 2 1 ∙ ∙ ∙1 cn x n 1 ∙ ∙ ∙ whose domain is the set of all x for which the series converges. Notice that f resembles a polynomial. The only difference is that f has infinitely many terms. For instance, if we take cn −1 for all n, the power series becomes the geometric series

2 o `

n−0 x n −1 1 x 1 x 2 1 ∙∙∙1 x n 1 ∙∙∙

which converges when 21 , x , 1 and diverges when |x| > 1. (See Equation 11.2.5.) In fact if we put x −1 2 in the geometric series (2) we get the convergent series

o `

n−0 S 1 2D n −1 1 1 | 2 1 1 | 4 1 1 | 8 1 1 16 1 ∙∙∙

but if we put x −2 in (2) we get the divergent series

o `

n−0 2n −1 1 2 1 4 1 8 1 16 1 ∙∙∙

More generally, a series of the form

3 o `

n−0 cnsx 2 adn −c0 1 c1sx 2 ad 1 c2sx 2 ad2 1 ∙∙∙

is called a power series in sx 2 ad or a power series centered at a or a power series about a. Notice that in writing out the term corresponding to n −0 in Equations 1 and 3 we have adopted the convention that sx 2 ad0 −1 even when x −a. Notice also that when x −a, all of the terms are 0 for n > 1 and so the power series (3) always converges when x −a. To determine the values of x for which a power series converges, we normally use the Ratio (or Root) Test.

EXAMPLE 1 For what values of x does the series o `

n−1 sx 2 3dn n converge?

SOLUTION If we let an denote the n th term of the series, as usual, then an −sx 2 3dnyn, and Z an11 an Z −Z sx 2 3dn11 n 1 1 n sx 2 3dn Z

− 1 1 1 1 n |x 2 3| l |x 2 3| as n l `

By the Ratio Test, the given series is absolutely convergent, and therefore convergent, when |x 2 3| , 1 and divergent when |x 2 3| . 1. Now |x 2 3| , 1 &? 21 , x 2 3 , 1 &? 2 , x , 4 so the series converges when 2 , x , 4 and diverges when x , 2 or x . 4. Trigonometric Series A power series is a series in which each term is a power function. A trigonometric series

o `

n−0 san cos nx 1 bn sin nxd

is a series whose terms are trigonometric functions. This type of series is discussed on the website www.StewartCalculus.com Click on Additional Topics and then on Fourier Series.

The Ratio Test gives no information when |x 2 3| −1 so we must consider x −2 and x −4 separately. If we put x −4 in the series, it becomes 1yn, the harmonic series, which is divergent. If x −2, the series is s21dnyn, which converges by the Alternating Series Test. Thus the given power series converges for 2 < x , 4. ■

EXAMPLE 2 For what values of x is the series o `

n−0 n!x n convergent?

SOLUTION Again we use the Ratio Test. Let an −n!x n. If x ± 0, we have

lim nl` Z an11 an Z −lim nl` Z sn 1 1d!x n11 n!x n Z −lim nl` sn 1 1d|x| −`

By the Ratio Test, the series diverges when x ± 0. Thus the given series converges only when x −0. ■

EXAMPLE 3 For what values of x does the series o `

n−0 x n s2nd! converge? SOLUTION Here an −x nys2nd! and, as n l `, ` an11 an ` −` x n11 f2sn 1 1d! ? s2nd! x n ` − s2nd! s2n 1 2d! |x|

− s2nd! s2nd!s2n 1 1ds2n 1 2d |x| − |x| s2n 1 1ds2n 1 2d l 0 , 1

for all x. Thus, by the Ratio Test, the given series converges for all values of x. ■

■ Interval of Convergence For the power series that we have looked at so far, the set of values of x for which the series is convergent has always turned out to be an interval [a finite interval for the geometric series and the series in Example 1, the infinite interval s2`, `d in Example 3, and a collapsed interval f0, 0g −h0j in Example 2]. The following theorem, proved in Appendix F, says that this is true in general.

4 Theorem For a power series o `

n−0 cnsx 2 adn, there are only three possibilities:

(i) The series converges only when x −a. (ii) The series converges for all x. (iii) There is a positive number R such that the series converges if |x 2 a| , R and diverges if |x 2 a| . R.

The number R in case (iii) is called the radius of convergence of the power series. By convention, the radius of convergence is R −0 in case (i) and R −` in case (ii). The interval of convergence of a power series is the interval that consists of all values of x for which the series converges. In case (i) the interval consists of just a single point a. In case (ii) the interval is s2`, `d. In case (iii) note that the inequality |x 2 a| , R can be rewritten as a 2 R , x , a 1 R. When x is an endpoint of the interval, that is, Notice that sn 1 1d! −sn 1 1dnsn 2 1d . . . 3 2 1 −sn 1 1dn!

x −a 6 R, anything can happen—the series might converge at one or both endpoints or it might diverge at both endpoints. Thus in case (iii) there are four possibilities for the interval of convergence:

sa 2 R, a 1 Rd | sa 2 R, a 1 Rg | fa 2 R, a 1 Rd | fa 2 R, a 1 Rg

The situation is illustrated in Figure 1.

a-R | a | a+R convergence for |x-a|<R

divergence for |x-a|>R

We summarize here the radius and interval of convergence for each of the examples already considered in this section.

Series | Radius of convergence | Interval of convergence

Geometric series o `

n−0 x n | R −1 | s21, 1d

Example 1 o `

n−1 sx 2 3dn n R −1 f2, 4d

Example 2 o `

n−0 n! x n | R −0 | h0j

Example 3 o `

n−0 x n s2nd! R −` s2`, `d

NOTE In general, the Ratio Test (or sometimes the Root Test) should be used to determine the radius of convergence R. The Ratio and Root Tests always fail when x is an endpoint of the interval of convergence, so the endpoints must be checked with some other test.

EXAMPLE 4 Find the radius of convergence and interval of convergence of the series

o `

n−0 s23dnx n sn 1 1

SOLUTION Let an −s23dnx nysn 1 1. Then Z an11 an Z −Z s23dn11x n11 sn 1 2 sn 1 1 s23dnx n Z −Z 23xÎ n 1 1 n 1 2 Z −3Î 1 1 s1ynd 1 1 s2ynd |x| l 3|x| as n l ` FIGURE 1

By the Ratio Test, the given series converges if 3|x| , 1 and diverges if 3|x| . 1. Thus it converges if |x| , 1 3 and diverges if |x| . 1 3. This means that the radius of convergence is R −1 3. We know the series converges in the interval (2 1 3, 1 3), but we must now test for convergence at the endpoints of this interval. If x −2 1 3, the series becomes

o `

n−0 s23dn(21 | 3) | n sn 1 1 −o `

n−0 1 sn 1 1 − 1 s1 1 1 s2 1 1 s3 1 1 s4 1 ∙ ∙ ∙ which diverges. (It is a p-series with p −1 2 , 1.) If x −1 3, the series is

o `

n−0 s23dn( 1 | 3 ) | n sn 1 1 −o `

n−0 s21dn sn 1 1

which converges by the Alternating Series Test. Therefore the given power series converges when 21 3 , x < 1 3 , so the interval of convergence is (21 3, 1 3g. ■

EXAMPLE 5 Find the radius of convergence and interval of convergence of the series

o `

n−0 nsx 1 2dn 3n11

SOLUTION If an −nsx 1 2dny3n11, then Z an11 an Z −Z sn 1 1dsx 1 2dn11 3n12 3n11 nsx 1 2dn Z −S1 1 1 nD |x 1 2| 3 l |x 1 2| 3 as n l `

Using the Ratio Test, we see that the series converges if |x 1 2|y3 , 1 and it diverges if |x 1 2|y3 . 1. So it converges if |x 1 2| , 3 and diverges if |x 1 2| . 3. Thus the radius of convergence is R −3. The inequality |x 1 2| , 3 can be written as 25 , x , 1, so we test the series at the endpoints 25 and 1. When x −25, the series is

o `

n−0 ns23dn 3n11 −1 3 o `

n−0 s21dnn

which diverges by the Test for Divergence [s21dnn doesn’t converge to 0]. When x −1, the series is o `

n−0 ns3dn 3n11 −1 3 o `

n−0 n

which also diverges by the Test for Divergence. Thus the series converges only when 25 , x , 1, so the interval of convergence is s25, 1d. ■

11.8 Exercises

1. What is a power series?

2. (a) What is the radius of convergence of a power series? How do you find it? (b) What is the interval of convergence of a power series? How do you find it?

3–36 Find the radius of convergence and interval of convergence of the power series.

3. o `

n−1 x n n 4. o `

n−1 s21dnnx n

5. o `

n−1 sn x n 6. o `

n−1 s21dnx n s 3 n

7. o `

n−1 n 5n x n 8. o `

n−2 5n n x n

9. o `

n−1 x n n3n 10. o `

n−1 n n 1 1 x n

11. o `

n−1 x n 2n 2 1 12. o `

n−1 s21dnx n n2

13. o `

n−0 x n n! 14. o `

n−1 n nx n

15. o `

n−1 x n n44 n 16. o `

n−1 2nn2x n

17. o `

n−1 s21dn4n sn x n 18. o `

n−1 s21dn21 n5n x n

19. o `

n−1 n 2nsn2 1 1d x n 20. o `

n−1 x 2n n!

21. o `

n−0 sx 2 2dn n2 1 1 22. o `

n−1 s21d n s2n 2 1d2n sx 2 1dn

23. o `

n−2 sx 1 2dn 2n ln n 24. o `

n−1 sn 8n sx 1 6dn

25. o `

n−1 sx 2 2dn n n 26. o `

n−1 s2x 2 1dn 5nsn 27. o `

n−4 ln n n x n 28. o `

n−2 s21dn n ln n x n

29. o `

n−1 n b n sx 2 adn, b . 0

30. o `

n−2 b n ln n sx 2 adn, b . 0

31. o `

n−1 n!s2x 2 1dn 32. o `

n−1 n 2x n 2 4 6 ∙ ∙ ∙ s2nd 33. o `

n−1 s5x 2 4dn n3 34. o `

n−2 x 2n nsln nd2

35. o `

n−1 x n 1 3 5 ∙ ∙ ∙ s2n 2 1d

36. o `

n−1 n!x n 1 3 5 ∙ ∙ ∙ s2n 2 1d

37. If ` n−0 cn4n is convergent, can we conclude that each of the following series is convergent?

(a) o `

n−0 cns22dn (b) o `

n−0 cns24dn

38. Suppose that ` n−0 cnx n converges when x −24 and diverges when x −6. What can be said about the convergence or divergence of the following series?

(a) o `

n−0 cn (b) o `

n−0 cn8n

(c) o `

n−0 cns23dn (d) o `

n−0 s21dncn 9n

39. If k is a positive integer, find the radius of convergence of the series

o `

n−0 sn!dk sknd! x n

40. Let p and q be real numbers with p , q. Find a power series whose interval of convergence is (a) sp, qd | (b) sp, qg | (c) fp, qd | (d) fp, qg 41. Is it possible to find a power series whose interval of convergence is f0, `d? Explain. 42. Graph the first several partial sums snsxd of the series ` n−0 x n, together with the sum function f sxd −1ys1 2 xd, on a common screen. On what interval do these partial sums appear to be converging to f sxd? 43. Show that if lim n l ` s n | cn| −c, where c ± 0, then the radius of convergence of the power series cnx n is R −1yc. 44. Suppose that the power series cnsx 2 ad n satisfies cn ± 0 for all n. Show that if lim n l ` | cnycn11| exists, then it is equal to the radius of convergence of the power series. 45. Suppose the series cnx n has radius of convergence 2 and the series dnx n has radius of convergence 3. What is the radius of convergence of the series scn 1 dndx n ? 46. Suppose that the radius of convergence of the power series cnx n is R. What is the radius of convergence of the power series cnx 2n ? ;
