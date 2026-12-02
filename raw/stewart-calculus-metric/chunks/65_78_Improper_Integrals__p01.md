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
