# 7.8 Improper Integrals

43. The intensity of light with wavelength  traveling through a diffraction grating with N slits at an angle is given by Is d −sN 2 sin2kdyk 2, where k −sNd sin dy and d is the distance between adjacent slits. A helium-neon laser with wavelength  −632.8 3 1029 m is emitting a narrow band of light, given by 21026 , , 1026, through a grating with 10,000 slits spaced 1024 m apart. Use the Midpoint Rule with n −10 to estimate the total light intensity y1026 21026 Is d d emerging from the grating.

44. Use the Trapezoidal Rule with n −10 to approximate y 20 0 cossxd dx. Compare your result to the actual value. Can you explain the discrepancy?

45. Sketch the graph of a continuous function on f0, 2g for which the Trapezoidal Rule with n −2 is more accurate than the Midpoint Rule. 46. Sketch the graph of a continuous function on f0, 2g for which the right endpoint approximation with n −2 is more accurate than Simpson’s Rule. 47. If f is a positive function and f 0sxd , 0 for a < x < b, show that Tn , y b a f sxd dx , Mn 48. When Is Simpson’s Rule Exact? (a) Show that if f is a polynomial of degree 3 or lower, then Simpson’s Rule gives the exact value of y b a f sxd dx. (b) Find the approximation S4 for y 8 0 sx 3 2 6x 2 1 4xd dx and verify that S4 is the exact value of the integral. (c) Use the error bound given in (4) to explain why the statement in part (a) must be true. 49. Show that 1 2sTn 1 Mnd −T2n. 50. Show that 1 | 3Tn 1 2 | 3Mn −S2n.

Improper Integrals In defining a definite integral y b a fsxd dx we dealt with a function f defined on a finite interval fa, bg and we assumed that f does not have an infinite discontinuity (see Sec­ tion 5.2). In this section we extend the concept of a definite integral to the case where the interval is infinite and also to the case where f has an infinite discontinuity in fa, bg. In either case the integral is called an improper integral. One of the most important applica­ tions of this idea, probability distributions, will be studied in Section 8.5.

■ Type 1: Infinite Intervals Consider the unbounded region S that lies under the curve y −1yx 2, above the x-axis, and to the right of the line x −1. You might think that, since S is infinite in extent, its area must be infinite, but let’s take a closer look. The area of the part of S that lies to the left of the line x −t (shaded in Figure 1) is

Astd −y | 1 1 | t | x 2 dx −2 1 xG 1 t −1 2 1 t

Notice that Astd , 1 no matter how large t is chosen. We also observe that

lim t l ` Astd −lim t l ` S1 2 1 tD −1 The area of the shaded region approaches 1 as t l ` (see Figure 2), so we say that the area of the infinite region S is equal to 1 and we write

y ` 1 1 x 2 dx −lim t l ` y | 1 1 | t x 2 dx −1

0 y

1 | 2 | x area= 1 2

0 y

1 | 3 | x area= 2 3

0 y

x 1 area=1

0 y

1 | 5 | x 4 5 area= 7.8

0 y

1 | t | x y=

x=1 area=1- 1 t 1 ≈

FIGURE 1

FIGURE 2

Using this example as a guide, we define the integral of f (not necessarily a positive function) over an infinite interval as the limit of integrals over finite intervals.

1 (a) If yt a fsxd dx exists for every number t > a, then

y ` a fsxd dx −lim t l ` y t a fsxd dx

provided this limit exists (as a finite number). (b) If yb t fsxd dx exists for every number t < b, then y 2` fsxd dx −lim | b | t l2` y | t fsxd dx | b

provided this limit exists (as a finite number). The improper integrals y` a fsxd dx and yb 2` fsxd dx are called convergent if the cor­ responding limit exists and divergent if the limit does not exist. (c) If both y | a fsxd dx and y | ` | a 2` fsxd dx are convergent, then we define y ` 2` fsxd dx −y | 2` fsxd dx 1 y | a ` a fsxd dx

In part (c) any real number a can be used (see Exercise 88).

Any of the improper integrals in Definition 1 can be interpreted as an area provided that f is a positive function. For instance, in case (a) if fsxd > 0 and the integral y ` a fsxd dx is convergent, then we define the area of the region S −hsx, yd | x > a, 0 < y < fsxdj in Figure 3 to be AsSd −y ` a fsxd dx

This is appropriate because y ` a fsxd dx is the limit as t l ` of the area under the graph of f from a to t.

0 y

x a S y=ƒ

EXAMPLE 1 Determine whether the integral y ` 1 s1yxd dx is convergent or divergent. SOLUTION According to part (a) of Definition 1, we have

y ` 1 1 x dx −lim t l ` y | 1 1 | t x dx −lim t l ` ln|x| | g1 | t

−lim | t l ` sln t 2 ln 1d −lim | t l ` ln t −` FIGURE 3 Definition of an Improper Integral of Type 1

The limit does not exist as a finite number and so the improper integral y ` 1 s1yxd dx is divergent. ■

Let’s compare the result of Example 1 with the example given at the beginning of this section: y ` 1 1 x 2 dx converges y ` 1 1 x dx diverges Geometrically, this says that although the curves y −1yx 2 and y −1yx look very similar for x . 0, the region under y −1yx 2 to the right of x −1 (the shaded region in Figure 4) has finite area whereas the corresponding region under y −1yx (in Figure 5) has infinite area. Note that both 1yx 2 and 1yx approach 0 as x l ` but 1yx 2 approaches 0 faster than 1yx. The values of 1yx don’t decrease fast enough for its integral to have a finite value.

1 x

inﬁnite area

0 y

x 1 y=

0 y

x 1 ﬁnite area y= 1 ≈

FIGURE 4 y | 1 s1yx 2d dx converges | ` FIGURE 5 y | 1 s1yxd dx diverges | `

EXAMPLE 2 Evaluate y 0 2` xe x dx.

SOLUTION Using part (b) of Definition 1, we have

y 0 2` xe x dx −lim t l2` y 0 t xe x dx

We integrate by parts with u −x, dv −e x dx so that du −dx, v −e x:

y | t xe x dx −xe xg t | 0 | 0 2 y | 0 t e x dx −2te t 2 1 1 e t We know that e t l 0 as t l 2`, and by l’Hospital’s Rule we have

lim t l2` te t −lim t l2` t e2t −lim t l2` 1 2e2t

−lim t l2` s2e td −0 Therefore y 0 2` xe x dx −lim t l2` s2te t 2 1 1 e td

−20 2 1 1 0 −21 |  | ■

EXAMPLE 3 Evaluate y ` 2` 1 1 1 x 2 dx.

SOLUTION It’s convenient to choose a −0 in Definition 1(c):

y ` 2` 1 1 1 x 2 dx −y 0 2` 1 1 1 x 2 dx 1 y ` 0 1 1 1 x 2 dx

We must now evaluate the integrals on the right side separately:

y ` 0 1 1 1 x 2 dx −lim t l ` y t 0 dx 1 1 x 2 −lim t l ` tan21xg 0 t

−lim t l ` stan21t 2 tan21 0d −lim t l ` tan21t − 2

y 0 2` 1 1 1 x 2 dx −lim t l 2` y 0 t dx 1 1 x 2 −lim t l 2` tan21xg t 0

−lim t l 2` stan21 0 2 tan21td −0 2S2 2D − 2

Since both of these integrals are convergent, the given integral is convergent and

y ` 2` 1 1 x 2 dx − | 1 | 2 1 2 − Since 1ys1 1 x 2d . 0, the given improper integral can be interpreted as the area of the infinite region that lies under the curve y −1ys1 1 x 2d and above the x-axis (see Figure 6).  ■

EXAMPLE 4 For what values of p is the integral

y ` 1 1 x p dx convergent?

SOLUTION We know from Example 1 that if p −1, then the integral is divergent, so let’s assume that p ± 1. Then

y ` 1 1 x p dx −lim t l ` y t 1 x 2p dx −lim t l ` x2p11 2p 1 1G x−1 x−t

−lim t l ` 1 1 2 pF 1 t p21 2 1G If p . 1, then p 2 1 . 0, so as t l `, t p21 l ` and 1yt p21 l 0. Therefore

y ` 1 1 x p dx − 1 p 2 1 if p . 1

and so the integral converges. If p , 1, then p 2 1 , 0 and so

1 t p21 −t 12p l ` as t l ` and the integral diverges. ■ 0 y

x y= area=π 1 1+≈

FIGURE 6

We summarize the result of Example 4 for future reference:

2 y ` 1 1 x p dx is convergent if p . 1 and divergent if p < 1.

■ Type 2: Discontinuous Integrands Suppose that f is a positive continuous function defined on a finite interval fa, bd but has a vertical asymptote at b. Let S be the unbounded region under the graph of f and above the x-axis between a and b. (For Type 1 integrals, the regions extended indefinitely in a horizontal direction. Here the region is infinite in a vertical direction.) The area of the part of S between a and t (the shaded region in Figure 7) is

Astd −y t a fsxd dx

If it happens that Astd approaches a definite number A as t l b2, then we say that the area of the region S is A and we write

y a fsxd dx −lim | b | t l b2 y | a fsxd dx | t

We use this equation to define an improper integral of Type 2 even when f is not a posi­ tive function, no matter what type of discontinuity f has at b.

3

y a fsxd dx −lim | b | t l b2 y | a fsxd dx | t

if this limit exists (as a finite number). (b) If f is continuous on sa, bg and is discontinuous at a, then

y a fsxd dx −lim | b | t l a1 y | t fsxd dx | b

if this limit exists (as a finite number). The improper integral y b a fsxd dx is called convergent if the corresponding limit exists and divergent if the limit does not exist. (c) If f has a discontinuity at c, where a , c , b, and both y c a fsxd dx and y b c fsxd dx are convergent, then we define

y | a fsxd dx −y | b | a fsxd dx 1 y | c | b c fsxd dx

EXAMPLE 5 Find y 5 2 1 sx 2 2 dx. SOLUTION We note first that the given integral is improper because fsxd −1ysx 2 2 has the vertical asymptote x −2. Since the infinite discontinuity occurs at the left 0 y

a | t | b | x x=b y=ƒ

FIGURE 7

Parts (b) and (c) of Definition 3 are illustrated in Figures 8 and 9 for the case where f sxd > 0 and f has vertical asymptotes at a and c, respectively.

0 y

a t | b | x

FIGURE 8

FIGURE 9 0 y

a | c | b | x Definition of an Improper Integral of Type 2 (a) If f is continuous on fa, bd and is discontinuous at b, then

endpoint of f2, 5g, we use part (b) of Definition 3:

y 5 2 dx sx 2 2 −lim t l 21 y 5 t dx sx 2 2 −lim t l 21 2sx 2 2 g t 5

−lim t l 21 2(s3 | 2 st 2 2 | ) −2s3

Thus the given improper integral is convergent and, since the integrand is positive, we can interpret the value of the integral as the area of the shaded region in Figure 10. ■

EXAMPLE 6 Determine whether y y2 0 sec x dx converges or diverges.

SOLUTION Note that the given integral is improper because lim x lsy2d2 sec x −`. Using part (a) of Definition 3 and Formula 14 from the Table of Integrals, we have

y y2 0 sec x dx − lim t l sy2d2 y t 0 sec x dx − lim t l sy2d2 ln |sec x 1 tan x| g0 t

− lim t l sy2d2 f lnssec t 1 tan td 2 ln 1g −`

because sec t l ` and tan t l ` as t l sy2d2. Thus the given improper integral is divergent. ■

EXAMPLE 7 Evaluate y 3 0 dx x 2 1 if possible.

SOLUTION Observe that the line x −1 is a vertical asymptote of the integrand. Since it occurs in the middle of the interval f0, 3g, we must use part (c) of Definition 3 with c −1: y 3 0 dx x 2 1 −y 1 0 dx x 2 1 1 y 3 1 dx x 2 1

where y 1 0 dx x 2 1 −lim t l 12 y t 0 dx x 2 1 −lim t l 12 ln |x 2 1| | g | t 0

−lim t l 12 (ln |t 2 1| 2 ln |21|) −lim t l 12 lns1 2 td −2`

because 1 2 t l 01 as t l 12. Thus y1 0 dxysx 2 1d is divergent. This implies that y 3 0 dxysx 2 1d is divergent. [We do not need to evaluate y3 1 dxysx 2 1d.] ■

WARNING If we had not noticed the asymptote x −1 in Example 7 and had instead confused the integral with an ordinary integral, then we might have erroneously calcu­ lated y 3 0 dxysx 2 1d as ln |x 2 1| | g | 3 0 −ln 2 2 ln 1 −ln 2

This is wrong because the integral is improper and must be calculated in terms of limits. From now on, whenever you see the symbol y b a fsxd dx you must decide, by looking at the function f on fa, bg, whether it is an ordinary definite integral or an improper integral. 0 y

x 2 5 y= 1 œ„„„„ x-2

area=2œ„3

FIGURE 10

EXAMPLE 8 Evaluate y 1 0 ln x dx.

SOLUTION We know that the function fsxd −ln x has a vertical asymptote at 0 because lim x l 01 ln x −2`. Thus the given integral is improper and we have

y 1 0 ln x dx −lim t l 01 y 1 t ln x dx

Now we integrate by parts with u −ln x, dv −dx, du −dxyx, and v −x:

y | t ln x dx −x ln xg t | 1 1 2 y 1 t dx

−1 ln 1 2 t ln t 2 s1 2 td −2t ln t 2 1 1 t

To find the limit of the first term we use l’Hospital’s Rule:

lim t l 01 t ln t −lim t l 01 ln t 1yt −lim t l 01 1yt 21yt 2 −lim t l 01 s2td −0

Therefore y 1 0 ln x dx −lim t l 01 s2t ln t 2 1 1 td −20 2 1 1 0 −21

Figure 11 shows the geometric interpretation of this result. The area of the shaded region above y −ln x and below the x-axis is 1. ■

■ A Comparison Test for Improper Integrals Sometimes it is impossible to find the exact value of an improper integral and yet it is important to know whether the integral is convergent or divergent. In such cases the fol­ lowing theorem is useful. Although we state it for Type 1 integrals, a similar theorem is true for Type 2 integrals.

Comparison Theorem Suppose that f and t are continuous functions with fsxd > tsxd > 0 for x > a. (a) If y ` a fsxd dx is convergent, then y ` a tsxd dx is convergent. (b) If y ` a tsxd dx is divergent, then y ` a fsxd dx is divergent.

We omit the proof of the Comparison Theorem, but Figure 12 makes it seem plau­ sible. If the area under the top curve y −fsxd is finite, then so is the area under the bottom curve y −tsxd. And if the area under y −tsxd is infinite, then so is the area under y −fsxd. [Note that the reverse is not necessarily true: If y ` a tsxd dx is convergent, y ` a fsxd dx may or may not be convergent, and if y ` a fsxd dx is divergent, y ` a tsxd dx may or may not be divergent.]

EXAMPLE 9 Show that y ` 0 e2x 2dx is convergent.

SOLUTION We can’t evaluate the integral directly because the antiderivative of e2x 2 is not an elementary function (as explained in Section 7.5). We write

y ` 0 e2x 2 dx −y | 0 e2x 2 dx 1 y | 1 ` 1 e2x 2 dx 0 y

x 1 area=1

y=ln x

FIGURE 11

0 y

x a g f

FIGURE 12

and observe that the first integral on the right-hand side is just an ordinary definite integral with a finite value. In the second integral we use the fact that for x > 1 we have x 2 > x, so 2x 2 < 2x and therefore e2x 2 < e2x. (See Figure 13.) The integral of e2x is easy to evaluate:

y ` 1 e2x dx −lim t l ` y t 1 e2x dx −lim t l ` se21 2 e2td −e21

Therefore, taking fsxd −e2x and tsxd −e2x 2 in the Comparison Theorem, we see that y ` 1 e2x 2 dx is convergent. It follows that y ` 0 e2x 2 dx is convergent also. ■

In Example 9 we showed that y ` 0 e2x 2 dx is convergent without computing its value. In Exercise 84 we indicate how to show that its value is approximately 0.8862. In probabil­ ity theory it is important to know the exact value of this improper integral, as we will see in Section 8.5; using the methods of multivariable calculus it can be shown that the exact value is s y2. Table 1 illustrates the definition of a convergent improper integral by showing how the (computer-generated) values of y t 0 e2x 2dx approach s y2 as t becomes large. In fact, these values converge quite quickly because e2x 2 l 0 very rap­ idly as x l `.

EXAMPLE 10 The integral y ` 1 1 1 e2x x dx is divergent by the Comparison Theorem because

1 1 e2x x . 1 x

and y ` 1 s1yxd dx is divergent by Example 1 [or by (2) with p −1]. ■

Table 2 illustrates the divergence of the integral in Example 10. It appears that the values are not approaching any fixed number. 0 y

x 1 y=e_x y=e_x2

FIGURE 13

t | y | 0 e2x 2 dx | t

1 0.7468241328 2 0.8820813908 3 0.8862073483 4 0.8862269118 5 0.8862269255 6 0.8862269255 Table 1

t | yt | 1 fs1 1 e2xdyxg dx

2 0.8636306042 5 1.8276735512 10 2.5219648704 100 4.8245541204 1000 7.1271392134 10000 9.4297243064 Table 2

7.8 Exercises

1. Explain why each of the following integrals is improper. (a) y 4 1 dx x 2 3 (b) y ` 3 dx x 2 2 4 (c) y 1 0 tan x dx (d) y 21 2` e x x dx

2. Which of the following integrals are improper? Why? (a) y 0 sec x dx (b) y 4 0 dx x 2 5 (c) y 3 21 dx x 1 x 3 (d) y ` 1 dx x 1 x 3

3. Find the area under the curve y −1yx 3 from x −1 to x −t and evaluate it for t −10, 100, and 1000. Then find the total area under this curve for x > 1. 4. (a) Graph the functions f sxd −1yx 1.1 and tsxd −1yx 0.9 in both the viewing rectangles f0, 10g by f0, 1g and f0, 100g by f0, 1g. (b) Find the areas under the graphs of f and t from x −1 to x −t and evaluate for t −10, 100, 104, 106, 1010, and 1020. (c) Find the total area under each curve for x > 1, if it exists. 5–48 Determine whether the integral is convergent or divergent. Evaluate integrals that are convergent. 5. y ` 1 2x23 dx 6. y 21 2` 1 s 3 x dx

7. y ` 0 e22x dx 8. y ` 1 ( 1 | 3 ) | x dx

9. y ` 22 1 x 1 4 dx 10. y ` 1 1 x 2 1 4 dx ;

11. y ` 3 1 sx 2 2d3y2 dx 12. y ` 0 1 s 4 1 1 x dx 13. y 0 2` x sx 2 1 1d3 dx 14. y 23 2` x 4 2 x 2 dx 15. y ` 1 x 2 1 x 1 1 x 4 dx 16. y ` 2 x sx 2 2 1 dx

17. y ` 0 e x s1 1 e xd2 dx 18. y 21 2` x 2 1 x x 3 dx

19. y ` 2` xe2x 2 dx 20. y ` 2` x x 2 1 1 dx 21. y ` 2` cos 2t dt 22. y ` 1 e21yx x2 dx 23. y ` 0 sin2 d 24. y ` 0 sin ecos d

25. y ` 1 1 x 2 1 x dx 26. y ` 2 dv v 2 1 2v 2 3 27. y 0 2` ze 2z dz 28. y ` 2 ye23y dy

29. y ` 1 ln x x dx 30. y ` 1 ln x x 2 dx 31. y 0 2` z z4 1 4 dz 32. y ` e 1 xsln xd2 dx 33. y ` 0 e2sy dy 34. y ` 1 dx sx 1 x sx 35. y 1 0 1 x dx 36. y 5 0 1 s 3 5 2 x dx 37. y 14 22 dx s 4 x 1 2 38. y 2 21 x sx 1 1d2 dx

39. y 3 22 1 x 4 dx 40. y 1 0 dx s1 2 x 2 41. y 9 0 1 s 3 x 2 1 dx 42. y 5 0 w w 2 2 dw 43. y y2 0 tan2 d 44. y 4 0 dx x 2 2 x 2 2 45. y 1 0 r ln r dr 46. y y2 0 cos ssin d 47. y 0 21 e1yx x 3 dx 48. y 1 0 e1yx x 3 dx

49–54 Sketch the region and find its area (if the area is finite). 49. S −hsx, yd | x > 1, 0 < y < e2x j 50. S −hsx, yd | x < 0, 0 < y < e x j 51. S −hsx, yd | x > 1, 0 < y < 1ysx 3 1 xdj 52. S −hsx, yd | x > 0, 0 < y < xe2x j 53. S −hsx, yd | 0 < x , y2, 0 < y < sec2xj 54. S −hsx, yd | 22 , x < 0, 0 < y < 1ysx 1 2 j

55. (a) If tsxd −ssin2xdyx 2, use a calculator or computer to make a table of approximate values of y t 1 tsxd dx for t −2, 5, 10, 100, 1000, and 10,000. Does it appear that y ` 1 tsxd dx is convergent? (b) Use the Comparison Theorem with f sxd −1yx 2 to show that y` 1 tsxd dx is convergent. (c) Illustrate part (b) by graphing f and t on the same screen for 1 < x < 10. Use your graph to explain intui­tively why y` 1 tsxd dx is convergent. 56. (a) If tsxd −1y(sx 2 1), use a calculator or computer to make a table of approximate values of y t 2 tsxd dx for t −5, 10, 100, 1000, and 10,000. Does it appear that y ` 2 tsxd dx is convergent or divergent? (b) Use the Comparison Theorem with f sxd −1ysx to show that y | 2 tsxd dx is divergent. | ` (c) Illustrate part (b) by graphing f and t on the same screen for 2 < x < 20. Use your graph to explain intui­tively why y | 2 tsxd dx is divergent. | ` 57–64 Use the Comparison Theorem to determine whether the integral is convergent or divergent. 57. y ` 0 x x 3 1 1 dx 58. y ` 1 1 1 sin2x sx dx

59. y ` 2 1 x 2 ln x dx 60. y ` 0 arctan x 2 1 e x dx 61. y ` 1 x 1 1 sx 4 2 x dx 62. y ` 1 2 1 cos x sx 4 1 x 2 dx

63. y 1 0 sec 2 x xsx dx 64. y 0 sin2 x sx dx

65–68 Improper Integrals that Are Both Type 1 and Type 2 The integral y ` a fsxd dx is improper because the interval [a, `d is infinite. If f has an infinite discontinuity at a, then the integral is improper for a second reason. In this case we evaluate the integral by expressing it as a sum of improper integrals of Type 2 and Type 1 as follows: y ` a fsxd dx −y c a fsxd dx 1 y ` c fsxd dx c . a

Evaluate the given integral if it is convergent. 65. y ` 0 1 x 2 dx 66. y ` 0 1 sx dx

67. y ` 0 1 sx s1 1 xd dx 68. y ` 2 1 xsx 2 2 4 dx ; ; ; ;

;

;

given by yssd, where s is the observed planar distance from the center of the cluster, and xsrd is the actual density, it can be shown that

yssd −y R s 2r sr 2 2 s 2 xsrd dr

If the actual density of stars in a cluster is xsrd −1 2sR 2 rd2, find the perceived density yssd.

79. A manufacturer of lightbulbs wants to produce bulbs that last about 700 hours but, of course, some bulbs burn out faster than others. Let Fstd be the fraction of the company’s bulbs that burn out before t hours, so Fstd always lies between 0 and 1. (a) Make a rough sketch of what you think the graph of F might look like. (b) What is the meaning of the derivative rstd −F9std? (c) What is the value of y ` 0 rstd dt ? Why? 80. As we saw in Section 3.8, a radioactive substance decays exponentially: The mass at time t is mstd −ms0de kt, where ms0d is the initial mass and k is a negative constant. The mean life M of an atom in the substance is

M −2k y ` 0 te kt dt

For the radioactive carbon isotope, 14C, used in radiocarbon dating, the value of k is 20.000121. Find the mean life of a 14C atom.

81. In a study of the spread of illicit drug use from an enthusiastic user to a population of N users, the authors model the number of expected new users by the equation

 −y | 0 cNs1 2 e2ktd | ` k e2t dt

where c , k , and  are positive constants. Evaluate this integral to express  in terms of c , N , k , and  . Source: F. Hoppensteadt et al., “Threshold Analysis of a Drug Use Epidemic Model,” Mathematical Biosciences 53 (1981): 79–87.

82. Dialysis treatment removes urea and other waste products from a patient’s blood by diverting some of the bloodflow externally through a machine called a dialyzer. The rate at which urea is removed from the blood (in mgymin) is often well described by the equation

ustd −r V C0e2rtyV

where r is the rate of flow of blood through the dialyzer (in mLymin), V is the volume of the patient’s blood (in mL), and C0 is the amount of urea in the blood (in mg) at time t −0. Evaluate the integral y ` 0 ustd and interpret it. 69–71 Find the values of p for which the integral converges and evaluate the integral for those values of p. 69. y 1 0 1 x p dx 70. y ` e 1 xsln xd p dx

71. y 1 0 x p ln x dx

72. (a) Evaluate the integral y` 0 x ne2x dx for n −0, 1, 2, and 3. (b) Guess the value of y` 0 x ne2x dx when n is an arbitrary positive integer. (c) Prove your guess using mathematical induction. 73. The Cauchy principal value of the integral y ` 2` f sxd dx is defined by

y ` 2` f sxd dx −lim t l` y t 2t f sxd dx

Show that y ` 2` x dx diverges but the Cauchy principal value of this integral is 0.

74. The average speed of molecules in an ideal gas is

v − 4 s S M 2RTD 3y2 y ` 0 v 3e2Mv 2ys2RT d dv

where M is the molecular weight of the gas, R is the gas con­ stant, T is the gas temperature, and v is the molecular speed. Show that v −Î 8RT M

75. We know from Example 1 that the region 5 −hsx, yd | x > 1, 0 < y < 1yxj has infinite area. Show that by rotating 5 about the x-axis we obtain a solid (called Gabriel’s horn) with finite volume.

76. Use the information and data in Exercise 6.4.35 to find the work required to propel a 1000-kg space vehicle out of the earth’s gravitational field.

77. Find the escape velocity v0 that is needed to propel a rocket of mass m out of the gravitational field of a planet with mass M and radius R. Use Newton’s Law of Gravitation (see Exer­ cise 6.4.35) and the fact that the initial kinetic energy of 1 2mv2 0 supplies the needed work.

78. Astronomers use a technique called stellar stereography to determine the density of stars in a star cluster from the observed (two-dimensional) density that can be analyzed from a photograph. Suppose that in a spherical cluster of radius R the density of stars depends only on the distance r from the center of the cluster. If the perceived star density is

83. Determine how large the number a has to be so that

y ` a 1 x 2 1 1 dx , 0.001 84. Estimate the numerical value of y` 0 e2x 2 dx by writing it as the sum of y4 0 e2x 2 dx and y` 4 e2x 2 dx. Approximate the first integral by using Simpson’s Rule with n −8 and show that the sec­ ond integral is smaller than y` 4 e24x dx, which is less than 0.0000001.

85–87 The Laplace Transform If f std is continuous for t > 0, the Laplace transform of f is the function F defined by

Fssd −y ` 0 f std e2st dt

and the domain of F is the set consisting of all numbers s for which the integral converges. 85. Find the Laplace transform of each of the following functions. (a) f std −1 (b) f std −e t (c) f std −t

86. Show that if 0 < f std < Me at for t > 0, where M and a are constants, then the Laplace transform Fssd exists for s . a.

87. Suppose that 0 < f std < Me at and 0 < f 9std < Ke at for t > 0, where f 9 is continuous. If the Laplace transform of f std is Fssd and the Laplace transform of f 9std is Gssd, show that

Gssd −sFssd 2 f s0d s . a 88. If y` 2` f sxd dx is convergent and a and b are real numbers, show that y | 2` f sxd dx 1 y | a | a f sxd dx −y | ` | 2` f sxd dx 1 y | b | ` b f sxd dx

89. Show that y` | 0 x 2e2x 2 dx −1 | 2 y` | 0 e2x 2 dx. 90. Show that y` 0 e2x 2 dx −y1 0 s2ln y dy by interpreting the integrals as areas.

91. Find the value of the constant C for which the integral

y ` 0 S 1 sx 2 1 4 2 C x 1 2D dx converges. Evaluate the integral for this value of C.

92. Find the value of the constant C for which the integral

y `

0 S x x 2 1 1 2 C 3x 1 1D dx converges. Evaluate the integral for this value of C.

93. Suppose f is continuous on f0, `d and limx l ` f sxd −1. Is it possible that y ` 0 f sxd dx is convergent?

94. Show that if a . 21 and b . a 1 1, then the following integral is convergent.

y ` 0 x a 1 1 x b dx

7 REVIEW

CONCEPT CHECK

1. State the rule for integration by parts. In practice, how do you use it?

2. How do you evaluate y sinmx cosnx dx if m is odd? What if n is odd? What if m and n are both even?

3. If the expression sa 2 2 x 2 occurs in an integral, what substitution might you try? What if sa 2 1 x 2 occurs? What if sx 2 2 a 2 occurs?

4. What is the form of the partial fraction decomposition of a rational function PsxdyQsxd if the degree of P is less than the degree of Q and Qsxd has only distinct linear factors? What if a linear factor is repeated? What if Qsxd has an irreducible quadratic factor (not repeated)? What if the quadratic factor is repeated? Answers to the Concept Check are available at StewartCalculus.com.

5. State the rules for approximating the definite integral yb a f sxd dx with the Midpoint Rule, the Trapezoidal Rule, and Simpson’s Rule. Which would you expect to give the best estimate? How do you approximate the error for each rule?

6. Define the following improper integrals. (a) y ` a f sxd dx (b) y b 2` f sxd dx (c) y ` 2` f sxd dx

7. Define the improper integral yb a f sxd dx for each of the follow­ ing cases. (a) f has an infinite discontinuity at a. (b) f has an infinite discontinuity at b. (c) f has an infinite discontinuity at c, where a , c , b.

8. State the Comparison Theorem for improper integrals.

Determine whether the statement is true or false. If it is true, explain why. If it is false, explain why or give an example that disproves the statement. 1. y tan21x dx can be evaluated using integration by parts. 2. y x 5e x dx can be evaluated by applying integration by parts five times.

3. To evaluate y dx s25 1 x 2 an appropriate trigonometric substitution is x −5 sin .

4. To evaluate y dx s9 1 e 2x we can use the formula in entry 25 of the Table of Integrals to obtain ln(e x 1 s9 1 e 2x ) 1 C. 5. xsx 2 1 4d x 2 2 4 can be put in the form A x 1 2 1 B x 2 2. 6.  x 2 1 4 xsx 2 2 4d can be put in the form A x 1 B x 1 2 1 C x 2 2. 7.  x 2 1 4 x 2sx 2 4d can be put in the form A x 2 1 B x 2 4. 8.  x 2 2 4 xsx 2 1 4d can be put in the form A x 1 B x 2 1 4. 9. y 4 0 x x 2 2 1 dx −1 2 ln 15

10. y | 1 1 | ` x s2 dx is convergent. 11. If y ` 2` f sxd dx is convergent, then y ` 0 f sxd dx is convergent.

12. The Midpoint Rule is always more accurate than the Trapezoidal Rule.

13. (a) Every elementary function has an elementary derivative. (b) Every elementary function has an elementary antide­rivative. 14. If f is continuous on f0, `d and y` 1 f sxd dx is convergent, then y` 0 f sxd dx is convergent.

15. If f is a continuous, decreasing function on f1, `d and limx l ` f sxd −0, then y ` 1 f sxd dx is convergent. 16. If y | a f sxd dx and y | ` | ` a tsxd dx are both convergent, then y ` a f f sxd 1 tsxdg dx is convergent. 17. If y | a f sxd dx and y | ` | ` a tsxd dx are both divergent, then y ` a f f sxd 1 tsxdg dx is divergent. 18. If f sxd < tsxd and y ` 0 tsxd dx diverges, then y ` 0 f sxd dx also diverges. TRUE-FALSE QUIZ

Note: Additional practice in techniques of integration is provided in Exercises 7.5. 1–50 Evaluate the integral. 1. y 2 1 sx 1 1d2 x dx 2. y 2 1 x sx 1 1d2 dx

3. y esin x sec x dx 4. y y6 0 t sin 2t dt

5. y dt 2t 2 1 3t 1 1 6. y 2 1 x 5 ln x dx

7. y y2 0 sin3 cos2 d 8. y dx x 2s16 2 x 2

9. y sinsln td t dt 10. y 1 0 sarctan x 1 1 x 2 dx 11. y x sln xd2 dx 12. y sin x cos x lnscos xd dx 13. y 2 1 sx 2 2 1 x dx 14. y e 2x 1 1 e 4x dx 15. y e s 3 x dx 16. y x 2 1 2 x 1 2 dx

17. y x 2 tan21x dx 18. y sx 1 2d2sx 1 1d20 dx 19. y x 2 1 x 2 1 2x dx 20. y sec 6 tan 2 d

21. y x cosh x dx 22. y x 2 1 8x 2 3 x 3 1 3x 2 dx

23. y dx sx 2 2 4x 24. y 2sx sx dx

25. y x 1 1 9x 2 1 6x 1 5 dx 26. y tan5 sec3 d 27. y 2 0 sx 2 2 2x 1 2 dx 28. y cos st dt 29. y dx xsx 2 1 1 30. y e x cos x dx EXERCISES

31. y x sin(s1 1 x 2 ) s1 1 x 2 dx 32. y dx x 1y2 1 x 1y4

33. y 3x 3 2 x 2 1 6x 2 4 sx 2 1 1dsx 2 1 2d dx 34. y x sin x cos x dx 35. y y2 0 cos3x sin 2x dx 36. y s 3 x 1 1 s 3 x 2 1 dx

37. y 3 23 x 1 1 | x| dx 38. y dx e xs1 2 e22x 39. y ln 10 0 e xse x 2 1 e x 1 8 dx 40. y y4 0 x sin x cos3x dx

41. y x 2 s4 2 x 2d3y2 dx 42. y sarcsin xd2 dx 43. y 1 sx 1 x 3y2 dx 44. y 1 2 tan 1 1 tan d

45. y scos x 1 sin xd2 cos 2x dx 46. y x cos3sx 2dssinsx 2d dx 47. y 1y2 0 xe 2x s1 1 2xd2 dx 48. y y3 y4 stan sin 2 d

49. y 1 se x 2 4 dx 50. y x sin(s1 1 x 2 ) dx

51–60 Evaluate the integral or show that it is divergent. 51. y ` 1 1 s2x 1 1d3 dx 52. y ` 1 ln x x 4 dx

53. y ` 2 dx x ln x 54. y 6 2 y sy 2 2 dy 55. y 4 0 ln x sx dx 56. y 1 0 1 2 2 3x dx

57. y 1 0 x 2 1 sx dx 58. y 1 21 dx x 2 2 2x

59. y ` 2` dx 4x 2 1 4x 1 5 60. y ` 1 tan21x x 2 dx

61–62 Evaluate the indefinite integral. Illustrate, and check that your answer is reasonable, by graphing both the function and its antiderivative (take C −0).

61. y lnsx 2 1 2x 1 2d dx 62. y x 3 sx 2 1 1 dx ; 63. Graph the function f sxd −cos2x sin3x and use the graph to guess the value of the integral y2 0 f sxd dx. Then evaluate the integral to confirm your guess. 64. (a) How would you evaluate y x 5e22x dx by hand? (Don’t actually carry out the integration.) (b) How would you evaluate y x 5e22x dx using a table of integrals? (Don’t actually do it.) (c) Use a computer to evaluate y x 5e22x dx. (d) Graph the integrand and the indefinite integral on the same screen.

65–68 Use the Table of Integrals on Reference Pages 6–10 to evaluate the integral.

65. y s4x 2 2 4x 2 3 dx 66. y csc5t dt 67. y cos x s4 1 sin2 x dx 68. y cot x s1 1 2 sin x dx

69. Verify Formula 33 in the Table of Integrals (a) by differen­ tiation and (b) by using a trigonometric substitution.

70. Verify Formula 62 in the Table of Integrals. 71. Is it possible to find a number n such that y ` 0 x n dx is convergent? 72. For what values of a is y ` 0 e ax cos x dx convergent? Evaluate the integral for those values of a.

73–74 Use (a) the Trapezoidal Rule, (b) the Midpoint Rule, and (c) Simpson’s Rule with n −10 to approximate the given integral. Round your answers to six decimal places.

73. y | 2 1 | 4 ln x dx 74. y 4 1 sx cos x dx

75. Estimate the errors involved in Exercise 73, parts (a) and (b). How large should n be in each case to guarantee an error of less than 0.00001?

76. Use Simpson’s Rule with n −6 to estimate the area under the curve y −e xyx from x −1 to x −4. 77. The speedometer reading (v) on a car was observed at 1-minute intervals and recorded in the chart. Use Simpson’s Rule to estimate the distance traveled by the car.

t (min) | v (kmyh) | t (min) | v (kmyh)

0 | 64 | 6 | 90 1 | 67 | 7 | 91 2 | 72 | 8 | 91 3 | 78 | 9 | 88 4 | 83 | 10 | 90 5 86 ;

78. A population of honeybees increased at a rate of rstd bees per week, where the graph of r is as shown. Use Simpson’s Rule with six subintervals to estimate the increase in the bee population during the first 24 weeks.

r

0 4 | 8 | 12 | 16 | 20 | 24 (weeks) t 4000 8000 12000

79. (a) If f sxd −sinssin xd, use a computer algebra system to compute f s4dsxd and then use a graph to find an upper bound for | f s4dsxd|. (b) Use Simpson’s Rule with n −10 to approximate y 0 f sxd dx and use part (a) to estimate the error. (c) How large should n be to guarantee that the size of the error in using Sn is less than 0.00001?

80. Suppose you are asked to estimate the volume of a football. You measure and find that a football is 28 cm long. You use a piece of string and measure the circumference at its widest point to be 53 cm. The circumference 7 cm from each end is 45 cm. Use Simpson’s Rule to make your estimate.

28 cm

81. Use the Comparison Theorem to determine whether the integral is convergent or divergent. (a) y ` 1 2 1 sin x sx dx (b) y ` 1 1 s1 1 x 4 dx 82. Find the area of the region bounded by the hyperbola y 2 2 x 2 −1 and the line y −3. 83. Find the area bounded by the curves y −cos x and y −cos2x between x −0 and x −.

84. Find the area of the region bounded by the curves y −1y(2 1 sx | ), y −1y(2 2 sx | ), and x −1. 85. The region under the curve y −cos2x, 0 < x < y2, is rotated about the x-axis. Find the volume of the resulting solid.

86. The region in Exercise 85 is rotated about the y-axis. Find the volume of the resulting solid.

87. If f 9 is continuous on f0, `d and lim x l ` f sxd −0, show that

y ` 0 f 9sxd dx −2f s0d

88. We can extend our definition of average value of a continu­ ous function to an infinite interval by defining the average value of f on the interval fa, `d to be

favg −lim t l ` 1 t 2 a y t a f sxd dx

(a) Find the average value of y −tan21x on the interval f0, `d. (b) If f sxd > 0 and y` a f sxd dx is divergent, show that the average value of f on the interval fa, `d is lim x l ` f sxd, if this limit exists. (c) If y ` a f sxd dx is convergent, what is the average value of f on the interval fa, `d? (d) Find the average value of y −sin x on the interval f0, `d.

89. Use the substitution u −1yx to show that

y ` 0 ln x 1 1 x 2 dx −0

90. The magnitude of the repulsive force between two point charges with the same sign, one of size 1 and the other of size q, is

F − q 4«0r 2

where r is the distance between the charges and «0 is a con­ stant. The potential V at a point P due to the charge q is defined to be the work expended in bringing a unit charge to P from infinity along the straight line that joins q and P. Find a formula for V.

EXAMPLE (a) Prove that if f is a continuous function, then

y | 0 fsxd dx −y | a | a 0 fsa 2 xd dx

(b) Use part (a) to show that

y y2 0 sinnx sinnx 1 cosnx dx − 4

for all positive numbers n.

SOLUTION (a) At first sight, the given equation may appear somewhat baffling. How is it possible to connect the left side to the right side? Connections can often be made through one of the principles of problem solving: introduce something extra. Here the extra ingredient is a new variable. We often think of introducing a new variable when we use the Substitution Rule to integrate a specific function. But that technique is still useful in the present circumstance in which we have a general function f. Once we think of making a substitution, the form of the right side suggests that it should be u −a 2 x. Then du −2dx. When x −0, u −a; when x −a, u −0. So

y | 0 fsa 2 xd dx −2y | a | a fsud du −y | 0 | a 0 fsud du

But this integral on the right side is just another way of writing y a 0 fsxd dx. So the given equation is proved. (b) If we let the given integral be I and apply part (a) with a −y2, we get

I −y y2 0 sinnx sinnx 1 cosnx dx −y y2 0 sinnsy2 2 xd sinnsy2 2 xd 1 cosnsy2 2 xd dx

A well-known trigonometric identity tells us that sinsy2 2 xd −cos x and cossy2 2 xd −sin x, so we get

I −y y2 0 cosnx cosnx 1 sinnx dx

Notice that the two expressions for I are very similar. In fact, the integrands have the same denominator. This suggests that we should add the two expressions. If we do so, we get

2I −y y2 0 sinnx 1 cosnx sinnx 1 cosnx dx −y y2 0 1 dx − 2

Therefore I −y4. ■ Cover up the solution to the example and try it yourself first.

PS You may wish to review the Principles of Problem Solving following Chapter 1.

The computer-generated graphs in Figure 1 make it seem plausible that all of the integrals in the example have the same value. The graph of each integrand is labeled with the corresponding value of n.

1

0 1 2 4 3

π 2

FIGURE 1 Problems Plus

1. Three mathematics students have ordered a 36-centimeter pizza. Instead of slicing it in the traditional way, they decide to slice it by parallel cuts, as shown in the figure. Being math­ ematics majors, they are able to determine where to slice so that each gets the same amount of pizza. Where are the cuts made? 2. Evaluate the integral y 1 x 7 2 x dx

 The straightforward approach would be to start with partial fractions, but that would be brutal. Try a substitution.

3. Evaluate y | 0 (s | 1 | 3 1 2 x7 2 s | 7 1 2 x 3 | ) dx. 4. Suppose that f is a function that is continuous and increasing on [0, 1] such that f s0d −0 and f s1d −1. Show that y 1 0 f f sxd 1 f 21sxdg dx −1

5. If f is an even function, r . 0, and a . 0, show that

y | 2r f sxd | r | 1 1 a x dx −y | r 0 f sxd dx

Hint: 1 1 1 u 1 1 1 1 u21 −1. 6. The centers of two disks with radius 1 are one unit apart. Find the area of the union of the two disks. 7. An ellipse is cut out of a circle with radius a. The major axis of the ellipse coincides with a diameter of the circle and the minor axis has length 2b. Prove that the area of the remaining part of the circle is the same as the area of an ellipse with semiaxes a and a 2 b. 8. A man initially standing at the point O walks along a pier pulling a rowboat by a rope of length L. The man keeps the rope straight and taut. The path followed by the boat is a curve called a tractrix and it has the property that the rope is always tangent to the curve (see the figure). (a) Show that if the path followed by the boat is the graph of the function y −f sxd, then

f 9sxd −dy dx −2sL 2 2 x 2 x

(b) Determine the function y −f sxd.

9. A function f is defined by f sxd −y 0 cos t cossx 2 td dt, 0 < x < 2. Find the minimum value of f.

10. If n is a positive integer, prove that y 1 0 sln xdn dx −s21dnn! . 11. Show that y 1 0 s1 2 x 2dn dx − 22nsn!d2 s2n 1 1d! Hint: Start by showing that if In denotes the integral, then

Ik11 −2k 1 2 2k 1 3 Ik ; Problems

36 cm

FIGURE FOR PROBLEM 1

y

x O (L, 0) (x, y) L pier

FIGURE FOR PROBLEM 8

12. Suppose that f is a positive function such that f 9 is continuous. (a) How is the graph of y −f sxd sin nx related to the graph of y −f sxd? What happens as n l `? (b) Make a guess as to the value of the limit

lim n l ` y 1 0 f sxd sin nx dx

based on graphs of the integrand. (c) Using integration by parts, confirm the guess that you made in part (b). [Use the fact that, since f 9 is continuous, there is a constant M such that | f 9sxd| < M for 0 < x < 1.] 13. If 0 , a , b, find

lim t l 0 Hy 1 0 fbx 1 as1 2 xdgt dxJ 1yt

14. Graph f sxd −sinse xd and use the graph to estimate the value of t such that yt11 t f sxd dx is a maximum. Then find the exact value of t that maximizes this integral. 15. Evaluate y ` 21S x 4 1 1 x 6D 2 dx .

16. Evaluate y stan x dx. 17. The circle with radius 1 shown in the figure touches the curve y −| 2x| twice. Find the area of the region that lies between the two curves. 18. A rocket is fired straight up, burning fuel at the constant rate of b kilograms per second. Let v −vstd be the velocity of the rocket at time t and suppose that the velocity u of the exhaust gas is constant. Let M −Mstd be the mass of the rocket at time t and note that M decreases as the fuel burns. If we neglect air resistance, it follows from Newton’s Second Law that

F −M dv dt 2 ub where the force F −2Mt. Thus

1 M dv dt 2 ub −2Mt Let M1 be the mass of the rocket without fuel, M2 the initial mass of the fuel, and M0 −M1 1 M2. Then, until the fuel runs out at time t −M2yb, the mass is M −M0 2 bt. (a) Substitute M −M0 2 bt into Equation 1 and solve the resulting equation for v. Use the initial condition vs0d −0 to evaluate the constant. (b) Determine the velocity of the rocket at time t −M2yb. This is called the burnout velocity. (c) Determine the height of the rocket y −ystd at the burnout time. (d) Find the height of the rocket at any time t. ;

;

FIGURE FOR PROBLEM 17 y=| 2x | y

0 x
