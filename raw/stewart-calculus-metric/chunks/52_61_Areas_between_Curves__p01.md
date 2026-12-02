# 6.1 Areas between Curves

Areas Between Curves

In Chapter 5 we defined and calculated areas of regions that lie under the graphs of functions. Here we use integrals to find areas of regions that lie between the graphs of two functions.

■ Area Between Curves: Integrating With Respect to x Consider the region S shown in Figure 1 that lies between two curves y −fsxd and y −tsxd and between the vertical lines x −a and x −b, where f and t are continuous functions and fsxd > tsxd for all x in fa, bg. Just as we did for areas under curves in Section 5.1, we divide S into n strips of equal width and then we approximate the ith strip by a rectangle with base Dx and height fsxi*d 2 tsxi*d. (See Figure 2. If we like, we could take all of the sample points to be right endpoints, in which case xi* −xi.) The Riemann sum

o n

i−1 f fsxi*d 2 tsxi*dg Dx

is therefore an approximation to what we intuitively think of as the area of S.

(a) Typical rectangle x y

b 0 a f(xi*) f(xi*)-g(xi*)

_g(xi*) xi* Îx (b) Approximating rectangles x y

b 0 a

This approximation appears to become better and better as n l `. Therefore we define the area A of the region S as the limiting value of the sum of the areas of these approxi­mating rectangles.

1 A −lim n l ` o n

i−1 f fsxi*d 2 tsxi*dg Dx

We recognize the limit in (1) as the definite integral of f 2 t. Therefore we have the fol­lowing formula for area.

2 The area A of the region bounded by the curves y −fsxd, y −tsxd, and the lines x −a, x −b, where f and t are continuous and fsxd > tsxd for all x in fa, bg, is A −y b a f fsxd 2 tsxdg dx

Notice that in the special case where tsxd −0, S is the region under the graph of f and our general definition of area (1) reduces to our previous definition (Definition 5.1.2). 6.1

FIGURE 1 S −hsx, yd | a < x < b, tsxd < y < f sxdj 0 y=© y=ƒ

S

x y

b a

FIGURE 2

In the case where both f and t are positive, you can see from Figure 3 why (2) is true: A −farea under y −fsxdg 2 farea under y −tsxdg −y | a fsxd dx 2 y | b | a tsxd dx −y | b | b a f fsxd 2 tsxdg dx

EXAMPLE 1 Find the area of the region bounded above by y −e x, bounded below by y −x, and bounded on the sides by x −0 and x −1. SOLUTION The region is shown in Figure 4. The upper boundary curve is y −e x and the lower boundary curve is y −x. So we use the area formula (2) with fsxd −e x, tsxd −x, a −0, and b −1: A −y | 0 se x 2 xd dx −e x 2 1 | 1 | 2 x 2g | 1 0

−e 2 1 | 2 2 1 −e 2 1.5 |  n

In Figure 4 we drew a typical approximating rectangle with width Dx as a reminder of the procedure by which the area is defined in (1). In general, when we set up an integral for an area, it’s helpful to sketch the region to identify the top curve yT, the bottom curve yB, and a typical approximating rectangle as in Figure 5. Then the area of a typical rectangle is syT 2 yBd Dx and the equation

A −lim n l ` o n

i−1 syT 2 yBd Dx −y b a syT 2 yBd dx

summarizes the procedure of adding (in a limiting sense) the areas of all the typical rectangles.

Notice that in Figure 5 the left-hand boundary reduces to a point, whereas in Figure 3 the right-hand boundary reduces to a point. In the next example both of the side boundaries reduce to a point, so the first step is to find a and b.

EXAMPLE 2 Find the area of the region enclosed by the parabolas y −x 2 and y −2x 2 x 2. SOLUTION We first find the points of intersection of the parabolas by solving their equations simultaneously. This gives x 2 −2x 2 x 2, or 2x 2 2 2x −0. Thus 2xsx 2 1d −0, so x −0 or 1. The points of intersection are s0, 0d and s1, 1d. We see from Figure 6 that the top and bottom boundaries are

yT −2x 2 x 2 and yB −x 2

The area of a typical rectangle is

syT 2 yBd Dx −s2x 2 x 2 2 x 2d Dx −s2x 2 2x 2d Dx

and the region lies between x −0 and x −1. So the total area is

A −y | 0 s2x 2 2x 2d dx −2 y | 1 | 1 0 sx 2 x 2d dx −2F x 2 2 2 x 3 3G 0 1 −2S 1 2 2 1 3D −1 3 n 0 x y

a b y=ƒ

y=© S

FIGURE 3 A −y | a f sxddx 2 y | b | b a tsxddx

FIGURE 4 0 x y

1 y=´

y=x Îx x=1

1

FIGURE 5 0 x y

a b yT

yB yT-yB

Îx

FIGURE 6 Îx (0, 0) (1, 1) yT=2x-≈

yB=≈ x y

Sometimes it’s difficult, or even impossible, to find the points of intersection of two curves exactly. As shown in the following example, we can use a graphing calculator or computer to find approximate values for the intersection points and then proceed as before.

EXAMPLE 3 Find the approximate area of the region bounded by the curves y −xysx 2 1 1 and y −x 4 2 x. SOLUTION If we were to try to find the exact intersection points, we would have to solve the equation x sx 2 1 1 −x 4 2 x

This looks like a very difficult equation to solve exactly (in fact, it’s impossible), so instead we graph the two curves using a computer (see Figure 7). One intersection point is the origin, and we find that the other occurs when x < 1.18. So an approximation to the area between the curves is A < y 1.18

0 F x sx 2 1 1 2 sx 4 2 xdG dx To integrate the first term we use the substitution u −x 2 1 1. Then du −2x dx, and when x −1.18, we have u < 2.39; when x −0, u −1. So

A < 1 2 y 2.39 1 du su 2 y 1.18 0 sx 4 2 xd dx

−su g1 2.39 2F x 5 5 2 x 2 2G 0 1.18

−s2.39 2 1 2 s1.18d5 5 1 s1.18d2 2

< 0.785 |  | n

If we are asked to find the area between the curves y −fsxd and y −tsxd where fsxd > tsxd for some values of x but tsxd > fsxd for other values of x, then we split the given region S into several regions S1, S2, . . . with areas A1, A2, . . . as shown in Figure 8. We then define the area of the region S to be the sum of the areas of the smaller regions S1, S2, . . . , that is, A −A1 1 A2 1 ∙∙∙. Since | fsxd 2 tsxd| −H fsxd 2 tsxd tsxd 2 fsxd when fsxd > tsxd when tsxd > fsxd

we have the following expression for A.

3 The area between the curves y −fsxd and y −tsxd and between x −a and x −b is A −y | a | fsxd 2 tsxd| dx | b 1.5

_1 _1 2 y=x$-x x œ„„„„„ ≈+1 y=

FIGURE 7

0 x y

a b y=ƒ y=© S¡ S™ S£

FIGURE 8

When evaluating the integral in (3), however, we must still split it into integrals corresponding to A1, A2, . . . .

EXAMPLE 4 Find the area of the region bounded by the curves y −sin x, y −cos x, x −0, and x −y2. SOLUTION The points of intersection occur when sin x −cos x, that is, when x −y4 (since 0 < x < y2). The region is sketched in Figure 9. Observe that cos x > sin x when 0 < x < y4 but sin x > cos x when y4 < x < y2. Therefore the required area is

A −y y2 0 |cos x 2 sin x| dx −A1 1 A2

−y y4 0 scos x 2 sin xd dx 1 y y2 y4 ssin x 2 cos xd dx

−fsin x 1 cos xg0 | y4 1 f2cos x 2 sin xgy4 | y2 −S 1 s2 1 1 s2 2 0 2 1D 1S20 2 1 1 1 s2 1 1 s2D −2s2 2 2

In this particular example we could have saved some work by noticing that the region is symmetric about x −y4 and so

A −2A1 −2 y y4 0 scos x 2 sin xd dx n

■ Area Between Curves: Integrating With Respect to y Some regions are best treated by regarding x as a function of y. If a region is bounded by curves with equations x −fsyd, x −tsyd, y −c, and y −d, where f and t are continuous and fsyd > tsyd for c < y < d (see Figure 10), then its area is

A −y d c f fsyd 2 tsydg dy

If we write xR for the right boundary and xL for the left boundary, then, as Fig­ure 11 illustrates, we have A −y d c sxR 2 xLd dy

Here a typical approximating rectangle has dimensions xR 2 xL and Dy.

EXAMPLE 5 Find the area enclosed by the line y −x 2 1 and the parabola y 2 −2x 1 6. SOLUTION By solving the two equations simultaneously we find that the points of intersection are s21, 22d and s5, 4d. We solve the equation of the parabola for x and 0 x y

x=0 A¡ y =cos x y=sin x

A™

π 4 π 2 x=π 2

FIGURE 9

FIGURE 10 x c d y

0 y=d

x=g(y) x=f(y)

y=c Îy

FIGURE 11 0 x y

c d xR xL

xR-xL Îy

notice from Fig­ure 12 that the left and right boundary curves are xL −1 2 y 2 2 3 and xR −y 1 1 We must integrate between the appropriate y-values, y −22 and y −4. Thus

A −y | 22 sxR 2 xLd dy −y | 4 | 22 fsy 1 1d 2 ( 1 | 4 | 2 y 2 2 3)g dy −y | 22 (21 | 4 | 2 y 2 1 y 1 4) dy −21 2 S y 3 3D 1 y 2 2 1 4yG 22 4

−21 | 6s64d 1 8 1 16 2 ( 4 | 3 1 2 2 8) −18 |  n

NOTE We could have found the area in Example 5 by integrating with respect to x instead of y, but the calculation is much more involved. Because the bottom boundary consists of two different curves, it would have meant splitting the region in two and computing the areas labeled A1 and A2 in Figure 13. The method we used in Example 5 is much easier.

EXAMPLE 6 Find the area of the region enclosed by the curves y −1yx, y −x, and y −1 4 x, using (a) x as the variable of integration and (b) y as the variable of integration. SOLUTION The region is graphed in Figure 14. (a) If we integrate with respect to x, we must split the region into two parts because the top boundary consists of two separate curves, as shown in Figure 15(a). We compute the area as

A −A1 1 A2 −y | 0 (x 2 1 | 1 | 4 x) dx 1 y | 2 1S 1 x 2 1 4 xDdx −f3 | 8 x 2g | 1 | 0 1 fln x 2 1 | 8 x 2g | 2 1 −ln 2 (b) If we integrate with respect to y, we also need to divide the region into two parts because the right boundary consists of two separate curves, as shown in Figure 15(b). We compute the area as

A −A1 1 A2 −y | 0 (4y 2 y) dy 1 y | 1y2 | 1 1y2S 1 y 2 yDdy −f3 | 2 y 2g | 1y2 0 1 fln y 2 1 | 2 y 2g | 1 1y2 −ln 2

A¡ A™

0 x y

1 y=x y=1 x

1 4 y= x (1, 1)

(a) 1 2 ”2, ’ 1 2 A¡ A™

0 x y

1 x=y x=1 y

x=4y (1, 1)

(b) 1 2

1 2 ”2, ’ 1 2

 n x y

_2 4

0 (_1, _2) (5, 4)

xR=y+1 1 2 xL= ¥-3

FIGURE 12

FIGURE 13 3 (5, 4)

(_1, _2) y=x-1

A¡

y=_ 2x+6 A™ y= 2x+6 œ„„„„„

œ„„„„„ 0 x y

0 x y

1 y=x y=1 x

1 4 y= x

1 2

FIGURE 14

FIGURE 15

■ Applications

EXAMPLE 7 Figure 16 shows velocity curves for two cars, A and B, that start side by side and move along the same road. What does the area between the curves represent? Use the Midpoint Rule to estimate it.

SOLUTION We know from Section 5.4 that the area under the velocity curve A represents the distance traveled by car A during the first 16 seconds. Similarly, the area under curve B is the distance traveled by car B during that time period. So the area between these curves, which is the difference of the areas under the curves, is the distance between the cars after 16 seconds. We read the velocities from the graph and convert them to meters per second s1 kmyh −1000 3600 mysd.

t | 0 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16

vA | 0 | 10.4 | 16.5 | 20.4 | 23.2 | 25.6 | 27.1 | 28.0 | 29.0

vB | 0 | 6.4 | 10.4 | 13.4 | 15.5 | 17.1 | 18.3 | 19.2 | 19.8

vA 2 vB | 0 | 4.0 | 6.1 | 7.0 | 7.7 | 8.5 | 8.8 | 8.8 | 9.2

We use the Midpoint Rule with n −4 intervals, so that Dt −4. The midpoints of the intervals are t1 −2, t2 −6, t3 −10, and t4 −14. We estimate the distance between the cars after 16 seconds as follows: y 16 0 svA 2 vBd dt < Dt f4.0 1 7.0 1 8.5 1 8.8g −4s28.3d −113.2 m |  | n

EXAMPLE 8 Figure 17 is an example of a pathogenesis curve for a measles infection. It shows how the disease develops in an individual with no immunity after the measles virus spreads to the bloodstream from the respiratory tract.

0 N

t

Infectiousness begins Symptoms appear

Infectiousness ends Pathogen is cleared

Pathogen enters plasma 10–11 12 | 17–18 | 21 | (days) 1000 1500

500 Number of infected cells per mL of blood plasma

The patient becomes infectious to others once the concentration of infected cells becomes great enough and remains infectious until the immune system manages to prevent further transmission. However, symptoms don’t develop until the “amount of 0 20 40 60 80 100 120 A

B

2 | 4 | 6 | 8 | 10 12 14 16 | t (seconds) √ (km/h)

FIGURE 16

FIGURE 17 Measles pathogenesis curve Source: J. M. Heffernan et al., “An In-Host Model of Acute Infection: Measles as a Case Study,” Theoretical Population Biology 73 (2008): 134 – 47.

infection” reaches a particular threshold. The amount of infection needed to develop symptoms depends on both the concentration of infected cells and time, and corresponds to the area under the pathogenesis curve until symptoms appear. (See Exercise 5.1.15.) (a) The pathogenesis curve in Figure 17 has been modeled by fstd −2tst 2 21dst 1 1d. If infectiousness begins on day t1 −10 and ends on day t2 −18, what are the corresponding concentration levels of infected cells? (b) The level of infectiousness for an infected person is the area between N −fstd and the line through the points P1st1, fst1dd and P2st2, fst2dd, measured in (cellsymL) days. (See Figure 18.) Compute the level of infectiousness for this particular patient.

SOLUTION (a) Infectiousness begins when the concentration reaches fs10d −1210 cellsymL and ends when the concentration reduces to fs18d −1026 cellsymL. (b) The line through P1 and P2 has slope 1026 2 1210 18 2 10 −2184 8 −223 and equation N 2 1210 −223st 2 10d &? N −223t 1 1440. The area between f and this line is y 18 10 f fstd 2 s223t 1 1440dg dt −y 18 10 s2t 3 1 20t 2 1 21t 1 23t 2 1440d dt −y 18 10 s2t 3 1 20t 2 1 44t 2 1440d dt −F2t 4 4 1 20 t 3 3 1 44 t 2 2 2 1440tG 18

10 −26156 2 (280331 3) < 1877 Thus the level of infectiousness for this patient is about 1877 (cellsymL) days. n 0 N

t (days) 10 18 f P¡ P™

FIGURE 18

6.1 Exercises

1–4 (a) Set up an integral for the area of the shaded region. (b) Evaluate the integral to find the area. 1.

x y

y=x 0 y=3x-≈ (2, 2) 2.

x y

y=´

y=≈ (1, e)

(1, 1)

0 1

3.

x x=¥-2

x=ey y=1

y=_1 y 4.

x y

(_3, 3)

x=2y-¥ x=¥-4y 5–6 Find the area of the shaded region. 5.

x y

0 y=˛-3x y=x

(2, 2)

(_2, 2)

6.

x y

(_2, 4) (1, 6) y=≈

0 3y=2x+16

y=_2x+8 (2, 4)

37. The graphs of two functions are shown with the areas of the regions between the curves indicated. (a) What is the total area between the curves for 0 < x < 5? (b) What is the value of y5 0 f f sxd 2 tsxdg dx ?

x y

0 | 1 | 2 | 3 | 4 | 5 f

12 27 g

38–40 Sketch the region enclosed by the given curves and find its area.

38. y − x s1 1 x 2, y − x s9 2 x 2, x > 0

39. y − x 1 1 x 2, y − x 2 1 1 x 3 40. y −ln x x , y −sln xd2 x

41–42 Use calculus to find the area of the triangle with the given vertices. 41. s0, 0d, s3, 1d, s1, 2d 42. s2, 0d, s0, 2d, s21, 1d

43–44 Evaluate the integral and interpret it as the area of a region. Sketch the region. 43. y y2 0 | sin x 2 cos 2x| dx 44. y 1 21 | 3x 2 2x | dx

45–48 Use a graph to find approximate x-coordinates of the points of intersection of the given curves. Then find (approxi­ mately) the area of the region bounded by the curves. 45. y −x sinsx 2d, y −x 4, x > 0

46. y − x sx 2 1 1d2, y −x 5 2 x , x > 0 47. y −3x 2 2 2x , y −x 3 2 3x 1 4 48. y −1.3x, y −2sx

49–52 Graph the region between the curves and compute the area correct to five decimal places.

49. y − 2 1 1 x 4, y −x 2 50. y −e12x 2, y −x 4 ;

; 7–10 Set up, but do not evaluate, an integral representing the area of the region enclosed by the given curves. 7. y −2x, y −3x, x −1 8. y − ln x, y − lnsx 2d, x −2 9. y −2 2 x, y −2x 2 x 2 10. x −y 4, x −2 2 y 2

11–18 Sketch the region enclosed by the given curves. Decide whether to integrate with respect to x or y. Draw a typical approximating rectangle and label its height and width. Then find the area of the region. 11. y −x 2 1 2, y −2x 2 1, x −0, x −1 12. y −1 1 x 3, y −2 2 x, x −21, x −0 13. y −1yx, y −1yx 2, x −2 14. y − cos x, y −e x, x −y2 15. y −sx 2 2d2, y −x 16. y −x 2 2 4x, y −2x 17. x −1 2 y 2, x −y 2 2 1 18. 4x 1 y 2 −12, x −y

19–36 Sketch the region enclosed by the given curves and find its area. 19. y −12 2 x 2, y −x 2 2 6 20. y −x 2, y −4x 2 x 2 21. x −2y 2, x −4 1 y 2 22. y −sx 2 1 , x 2 y −1 23. y −s | 3 2x , y −1 | 2x 24. y −x 3, y −x 25. y −sx , y −1 3x, 0 < x < 16 26. y −cos x, y −2 2 cos x, 0 < x < 2 27. y −cos x, y −sin 2x, 0 < x < y2 28. y −cos x, y −1 2 cos x, 0 < x < 29. y −sec2x, y −8 cos x, 2y3 < x < y3 30. y −x 4 2 3x 2, y −x 2 31. y −x4, y −2 2 | x |

32. y −x 2, y − 32 x 2 1 4 33. y −sin x 2 , y −x 3 34. y −4 2 2 cosh x, y −1 2 sinh x 35. y −1yx, y −x, y −1 4x, x . 0 36. y −1 4x 2, y −2x2, x 1 y −3, x > 0

51. y −tan2x, y −sx 52. y −cos x, y −x 1 2 sin4x

53. Use a computer algebra system to find the exact area enclosed by the curves y −x 5 2 6x 3 1 4x and y −x.

54. Sketch the region in the xy-plane defined by the inequalities x 2 2y 2 > 0, 1 2 x 2 | y| > 0 and find its area. 55. Racing cars driven by Chris and Kelly are side by side at the start of a race. The table shows the velocities of each car (in kilometers per hour) during the first ten seconds of the race. Use the Midpoint Rule to estimate how much farther Kelly travels than Chris does during the first ten seconds.

t | vC | vK | t | vC | vK

0 | 0 | 0 | 6 | 110 | 128 1 | 32 | 35 | 7 | 120 | 138 2 | 51 | 59 | 8 | 130 | 150 3 | 74 | 83 | 9 | 138 | 157 4 | 86 | 98 | 10 | 144 | 163 5 | 99 | 114

56. The widths (in meters) of a kidney-shaped swimming pool were measured at 2-meter intervals as indicated in the figure. Use the Midpoint Rule to estimate the area of the pool.

6.2 5.0 7.2 6.8 5.6 4.8 4.8

57. A cross-section of an airplane wing is shown. Measurements of the thickness of the wing, in centimeters, at 20-centimeter intervals are 5.8, 20.3, 26.7, 29.0, 27.6, 27.3, 23.8, 20.5, 15.1, 8.7, and 2.8. Use the Midpoint Rule to estimate the area of the wing’s cross-section.

200 cm

58. If the birth rate of a population is bstd −2200e0.024t people per year and the death rate is dstd −1460e0.018t people per year, find the area between these curves for 0 < t < 10. What does this area represent?

59. In Example 8, we modeled a measles pathogenesis curve by a function f. A patient infected with the measles virus who ; has some immunity to the virus has a pathogenesis curve that can be modeled by, for instance, tstd −0.9f std. (a) If the same threshold concentration of the virus is required for infectiousness to begin as in Example 8, on what day does this occur? (b) Let P3 be the point on the graph of t where infectiousness begins. It has been shown that infectiousness ends at a point P4 on the graph of t where the line through P3, P4 has the same slope as the line through P1, P2 in Example 8(b). On what day does infectiousness end? (c) Compute the level of infectiousness for this patient. 60. The rates at which rain fell, in inches per hour, in two different locations t hours after the start of a storm were modeled by f std −0.73t 3 2 2t 2 1 t 1 0.6 and tstd −0.17t 2 2 0.5t 1 1.1. Compute the area between the graphs for 0 < t < 2 and interpret your result in this context. 61. Two cars, A and B, start side by side and accelerate from rest. The figure shows the graphs of their velocity functions. (a) Which car is ahead after one minute? Explain. (b) What is the meaning of the area of the shaded region? (c) Which car is ahead after two minutes? Explain. (d) Estimate the time at which the cars are again side by side.

0 A

B 2 1 √

t (min)

62. The figure shows graphs of the marginal revenue function R9 and the marginal cost function C9 for a manufacturer. [Recall from Section 4.7 that Rsxd and Csxd represent the revenue and cost when x units are manufactured. Assume that R and C are measured in thousands of dollars.] What is the meaning of the area of the shaded region? Use the Midpoint Rule to estimate the value of this quantity.

Cª(x) y

0 | 50 | 100 | x 1 2 3 Rª(x)

63. The curve with equation y 2 −x 2sx 1 3d is called Tschirn­ hausen’s cubic. If you graph this curve you will see that part of the curve forms a loop. Find the area enclosed by the loop. ;

;

APPLIED PROJECT The Gini Index

69. The figure shows a horizontal line y −c intersecting the curve y −8x 2 27x 3. Find the number c such that the areas of the shaded regions are equal.

0 x y y=8x-27˛

y=c

70. For what values of m do the line y −mx and the curve y −xysx 2 1 1d enclose a region? Find the area of the region. 64. Find the area of the region bounded by the parabola y −x 2, the tangent line to this parabola at s1, 1d, and the x-axis. 65. Find the number b such that the line y −b divides the region bounded by the curves y −x 2 and y −4 into two regions with equal area. 66. (a) Find the number a such that the line x −a bisects the area under the curve y −1yx 2, 1 < x < 4. (b) Find the number b such that the line y −b bisects the area in part (a). 67. Find the values of c such that the area of the region bounded by the parabolas y −x 2 2 c 2 and y −c 2 2 x 2 is 576. 68. Suppose that 0 , c , y2. For what value of c is the area of the region enclosed by the curves y −cos x, y −cossx 2 cd, and x −0 equal to the area of the region enclosed by the curves y −cossx 2 cd, x −, and y −0?

APPLIED PROJECT THE GINI INDEX

How is it possible to measure the distribution of income among the inhabitants of a given country? One such measure is the Gini index, named after the Italian economist Corrado Gini, who first devised it in 1912. We first rank all households in a country by income and then we compute the percentage of households whose total income is a given percentage of the country’s total income. We define a Lorenz curve y −Lsxd on the interval f0, 1g by plotting the point say100, by100d on the curve if the bottom a% of households receive b% of the total income. For instance, in Figure 1 the point s0.4, 0.114d is on the Lorenz curve for the United States in 2016 because the poorest 40% of the population received just 11.4% of the total income. Likewise, the bottom 80% of the population received 48.5% of the total income, so the point s0.8, 0.485d lies on the Lorenz curve. (The Lorenz curve is named after the American economist Max Lorenz.) Figure 2 shows some typical Lorenz curves. They all pass through the points s0, 0d and s1, 1d and are concave upward. In the extreme case Lsxd −x, society is perfectly egalitarian: the poorest a% of the population receives a% of the total income and so everybody receives the same income. The area between a Lorenz curve y −Lsxd and the line y −x measures how much the income distribution differs from absolute equality. The Gini index (sometimes called the Gini coefficient or the coefficient of inequality) is the area between the Lorenz curve and the line y −x (shaded in Figure 3) divided by the area under y −x.

FIGURE 2 0 1 y

x (1, 1)

y=x Income fraction

Population fraction 1

0 1 y

x (1, 1)

y=x Income fraction

Population fraction 1

0 1 y

x y=x

y=L(x)

FIGURE 3 0 | 0.2 | 0.4 | 0.6 | 0.8 | 1 y

x (0.4, 0.114) 1

(0.8, 0.485)

0 | 0.2 | 0.4 | 0.6 | 0.8 | 1 y

x (0.4, 0.114) 1

(0.8, 0.485)

FIGURE 1 Lorenz curve for the United States in 2016

(continued )
