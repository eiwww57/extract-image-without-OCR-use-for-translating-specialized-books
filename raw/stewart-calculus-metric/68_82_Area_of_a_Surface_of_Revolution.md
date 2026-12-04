# 8.2 Area of a Surface of Revolution

51. For the function f sxd −1 4e x 1 e2x, prove that the arc length on any interval has the same value as the area under the curve.

52. The curves with equations x n 1 y n −1, n −4, 6, 8, . . . , are called fat circles. Graph the curves with n −2, 4, 6, 8, and 10 to see why. Set up an integral for the length L2k of the fat circle with n −2k. Without attempting to evaluate this integral, state the value of limk l ` L 2k.

53. Find the length of the curve

y −y x 1 st 3 2 1 dt 1 < x < 4 ; 50. The British physicist and architect Robert Hooke (1635– 1703) was the first to observe that the ideal shape for a free standing arch is an inverted catenary. Hooke remarked, “As hangs the chain, so stands the arch.” The Gateway Arch in St. Louis is based on the shape of a catenary; the central curve of the arch is modeled by the equation

y −211.49 2 20.96 cosh 0.03291765x where x and y are measured in meters and | x| < 91.20. Set up an integral for the length of the arch and evaluate the integral numerically to estimate the length correct to the nearest meter.

DISCOVERY PROJECT ARC LENGTH CONTEST

The curves shown are all examples of graphs of continuous functions f that have the following properties. 1. f s0d −0 and f s1d −0. 2. f sxd > 0 for 0 < x < 1. 3. The area under the graph of f from 0 to 1 is equal to 1.

The lengths L of these curves, however, are all different.

LÅ3.249 x y

0 1 1

LÅ2.919 x y

0 1 1

LÅ3.152 x y

0 1 1

LÅ3.213 x y

0 1 1

Try to discover formulas for two functions that satisfy the given conditions 1, 2, and 3. (Your graphs might be similar to the ones shown or could look quite different.) Then calculate the arc length of each graph. The winning entry will be the one with the smallest arc length.

Area of a Surface of Revolution

A surface of revolution is formed when a curve is rotated about a line. Such a surface is the lateral boundary of a solid of revolution of the type discussed in Sections 6.2 and 6.3. We want to define the area of a surface of revolution in such a way that it corresponds to our intuition. If the surface area is A, we can imagine that painting the surface would require the same amount of paint as does a flat region with area A. Let’s start with some simple surfaces. The lateral surface area of a circular cylinder with radius r and height h is taken to be A −2 rh because we can imagine cutting the 8.2

cylinder and unrolling it (as in Figure 1) to obtain a rectangle with dimensions 2 r and h. Likewise, we can take a circular cone with base radius r and slant height l, cut it along the dashed line in Figure 2, and flatten it to form a sector of a circle with radius l and central angle −2 ryl. We know that, in general, the area of a sector of a circle with radius l and angle is 1 2l 2 (see Exercise 7.3.41) and so in this case the area is

A −1 2l 2 −1 2l 2S 2 r l D − rl Therefore we define the lateral surface area of a cone to be A − rl.

l ¨ 2πr

l

r cut

What about more complicated surfaces of revolution? If we follow the strategy we used with arc length, we can approximate the original curve by a polygonal path. When this path is rotated about an axis, it creates a simpler surface whose surface area approximates the actual surface area. By taking a limit, we can determine the exact surface area. The approximating surface, then, consists of a number of bands, each formed by rota­ ting a line segment about an axis. To find the surface area, each of these bands can be considered a portion of a circular cone, as shown in Figure 3. The area of the band (or frustum of a cone) with slant height l and upper and lower radii r1 and r2 is found by sub­ tracting the areas of two cones:

1 A − r2sl1 1 ld 2 r1l1 − fsr2 2 r1dl1 1 r2lg

From similar triangles we have

l1 r1 −l1 1 l r2 which gives r2l1 −r1l1 1 r1l or sr2 2 r1dl1 −r1l

Putting this in Equation 1, we get A − sr1l 1 r2ld or

2 A −2 rl

where r −1 2sr1 1 r2d is the average radius of the band. h

2πr circumference 2πr

h r cut

FIGURE 1

FIGURE 2

l¡

l r¡

r™

FIGURE 3

Now we apply Formula 2 to our strategy. Consider the surface shown in Figure 4, which is obtained by rotating the curve y −fsxd, a < x < b, about the x-axis, where f is positive and has a continuous derivative. In order to define its surface area, we divide the interval fa, bg into n subintervals with endpoints x0, x1, . . . , xn and equal width Dx, as we did in determining arc length. If yi −fsxid, then the point Pisxi, yid lies on the curve. The part of the surface between xi21 and xi is approximated by taking the line segment Pi21 Pi and rotating it about the x-axis. The result is a band with slant height l −|Pi21 Pi| and average radius r −1 2syi21 1 yid so, by Formula 2, its surface area is 2 yi21 1 yi 2 |Pi21 Pi|

As in the proof of Theorem 8.1.2, there is a number xi* between xi21 and xi, such that

|Pi21 Pi| −s1 1 f f9sxi*dg2 Dx

When Dx is small, we have yi −fsxid < fsxi*d and also yi21 −fsxi21d < fsxi*d, since f is continuous. Therefore

2 yi21 1 yi 2 |Pi21 Pi| < 2 fsxi*d s1 1 f f9sxi*dg2 Dx

and so an approximation to what we think of as the area of the complete surface of revo­ lution is

3 o n

i−1 2 fsxi*d s1 1 f f9sxi*dg2 Dx

This approximation appears to become better as n l ` and, recognizing (3) as a Riemann sum for the function tsxd −2 fsxd s1 1 f f9sxdg2 , we have

lim n l ` o n

i−1 2 fsxi*d s1 1 f f9sxi*dg2 Dx −y b a 2 fsxd s1 1 f f9sxdg2 dx

Therefore, in the case where f is positive and has a continuous derivative, we define the surface area of the surface obtained by rotating the curve y −fsxd, a < x < b, about the x-axis as

4 S −y b a 2 fsxd s1 1 f f9sxdg2 dx

With the Leibniz notation for derivatives, this formula becomes

5 S −y b a 2 yÎ1 1S dy dxD 2 dx (b) Approximating band x y y=ƒ

(a) Surface of revolution

P¸ Pi-1 Pi Pn yi

0 x y

a b 0 | a | b

FIGURE 4

If the curve is described as x −tsyd, c < y < d, then the formula for surface area becomes

6 S −y d c 2 yÎ1 1S dx dyD 2 dy

Both formulas 5 and 6 can be summarized symbolically, using the notation for arc length given in Section 8.1, as

7 S −y 2 y ds

For rotation about the y-axis we can use a similar procedure to obtain the following sym­ bolic formula for surface area:

8 S −y 2 x ds

where, as before (see Equations 8.1.7 and 8.1.9), we can use either ds −Î1 1S dy dxD 2 dx or ds −Î1 1S dx dyD 2 dy

NOTE Formulas 7 and 8 can be remembered by thinking of the integrand as the circumference of a circle traced out by the point sx, yd on the curve as it is rotated about the x-axis or y-axis, respectively (see Figure 5).

(x, y) y

circumference=2πy x 0 y

(x, y)

circumference=2πx x 0 y

Rotation about x-axis: Rotation about y-axis: radius radius S −y 2 y ds S −y 2 x ds circumference circumference FIGURE 5 5 H

5 H

EXAMPLE 1 The curve y −s4 2 x 2 , 21 < x < 1, is an arc of the circle x 2 1 y 2 −4. Find the area of the surface obtained by rotating this arc about the x-axis. (The surface is a portion of a sphere of radius 2. See Figure 6.)

SOLUTION We have

dy dx −1 2s4 2 x 2d21y2s22xd − 2x s4 2 x 2

and so, using Formula 7 with ds −s1 1 sdyydxd2 dx (or, equivalently, Formula 5), the surface area is

S −y 1 21 2 y Î1 1S dy dxD 2 dx

−2 y 1 21 s4 2 x 2 Î1 1 x 2 4 2 x 2 dx

−2 y 1 21 s4 2 x 2 Î4 2 x 2 1 x 2 4 2 x 2 dx

−2 y 1 21 s4 2 x 2 2 s4 2 x 2 dx −4 y 1 21 1 dx −4 s2d −8  n

EXAMPLE 2 The portion of the curve x −2 3 y 3y2 between y −0 and y −3 is rotated about the x-axis (see Figure 7). Find the area of the resulting surface.

SOLUTION Since x is given as a function of y, it is natural to use y as the variable of integration. By Formula 7 with ds −s1 1 sdxydyd2 dy (or Formula 6), the surface area is

S −y 3 0 2 y Î1 1S dx dyD 2 dy −2 y 3 0 y s1 1 sy1y2d2 dy

−2 y 3 0 y s1 1 y dy

Substituting u −1 1 y, du −dy, and remembering to change the limits of integration, we have

S −2 y | 1 su 2 1d su du −2 y | 4 | 4 1 su3y2 2 u1y2d du

−2 f 2 | 5 u 5y2 2 2 | 3 u 3y2g | 4 | 1 −232 15 |  | n x y

1 4-≈ y=œ„„„„„

FIGURE 6 The portion of the sphere whose surface area is computed in Example 1

0 x y 3 x= y#/@ 2 3

FIGURE 7 The surface of revolution whose area is computed in Example 2

EXAMPLE 3 The arc of the parabola y −x 2 from s1, 1d to s2, 4d is rotated about the y-axis. Find the area of the resulting surface.

SOLUTION 1 Considering y as a function of x, we have

y −x 2 and dy dx −2x Formula 8 with ds −s1 1 sdyydxd2 dx gives

S −y 2 x ds

−y 2 1 2 x Î1 1S dy dxD 2 dx

−2 y 2 1 x s1 1 4x 2 dx

Substituting u −1 1 4x 2, we have du −8x dx. Remembering to change the limits of integration, we have

S −2 y 17 5 su 1 8 du

− | 4 y | 5 u1y2 du − | 17 | 4 f 2 | 3 u 3y2g 5 | 17

− 6 (17s17 2 5s5 )

SOLUTION 2 Considering x as a function of y, we have

x −sy and dx dy − 1 2sy By Formula 8 with ds −s1 1 sdxydyd2 dy , we have

S −y 2 x ds −y 4 1 2 x Î1 1S dx dyD 2 dy

−2 y 4 1 sy Î1 1 1 4y dy −2 y 4 1 sy 1 1 4 dy

−2 y | 1 s 1 | 4 | 4 s4y 1 1d dy − y | 4 1 s4y 1 1 dy

− | 4 y | 17 5 su du (where u −1 1 4y)

− 6 (17s17 2 5s5 ) (as in Solution 1) n (2, 4)

(1, 1) y=≈

x 0 y

1 2

FIGURE 8 Figure 8 shows the surface of revolution whose area is computed in Example 3.

As a check on our answer to Example 3, notice from Figure 8 that the surface area should be close to that of a circular cylinder with the same height and radius halfway between the upper and lower radius of the surface: 2 s1.5ds3d < 28.27. We computed that the surface area was 6 (17s17 2 5s5 ) < 30.85

which seems reasonable. Alternatively, the sur­face area should be slightly larger than the area of a frustum of a cone with the same top and bottom edges. From Equation 2, this is 2 s1.5d(s10 ) < 29.80.

8.2 Exercises

1–4 The given curve is rotated about the x-axis. Set up, but do not evaluate, an integral for the area of the resulting surface by integrating (a) with respect to x and (b) with respect to y. 1. y −s 3 x , 1 < x < 8 2. x 2 −e y, 1 < x < e 3. x −lns2y 1 1d, 0 < y < 1 4. y −tan21 x, 0 < x < 1

5–8 The given curve is rotated about the y-axis. Set up, but do not evaluate, an integral for the area of the resulting surface by integrating (a) with respect to x and (b) with respect to y. 5. xy −4, 1 < x < 8 6. y −sx 1 1d4, 0 < x < 2 7. y −1 1 sin x, 0 < x < y2 8. x −e2y, 0 < y < 2

9–16 Find the exact area of the surface obtained by rotating the curve about the x-axis. 9. y −x 3, 0 < x < 2 10. y −s5 2 x , 3 < x < 5 11. y2 −x 1 1, 0 < x < 3 12. y −s1 1 e x , 0 < x < 1

13. y −cos( 1 2 x), 0 < x < 14. y −x 3 6 1 1 2x, 1 2 < x < 1 15. x −1 3sy 2 1 2d3y2, 1 < y < 2 16. x −1 1 2y 2, 1 < y < 2

17–20 The given curve is rotated about the y-axis. Find the area of the resulting surface. 17. y −1 3 x 3y2, 0 < x < 12 18. x 2y3 1 y2y3 −1, 0 < y < 1

19. x −sa 2 2 y 2 , 0 < y < ay2 20. y −1 | 4x 2 2 1 | 2 ln x, 1 < x < 2

21–26 Set up an integral for the area of the surface obtained by rotating the given curve about the specified axis. Then evaluate your integral numerically, correct to four decimal places. 21. y −e2x 2, 21 < x < 1; x-axis

22. xy −y 2 2 1, 1 < y < 3; x-axis

23. x −y 1 y3, 0 < y < 1; y-axis

24. y −x 1 sin x, 0 < x < 2 y3; y-axis

25. ln y −x 2 y 2, 1 < y ⩽4; x-axis

26. x −cos2y, 0 < y ⩽ y2; y-axis EXAMPLE 4 Set up an integral for the area of the surface generated by rotating the curve y −e x, 0 < x < 1, about the x-axis. Then evaluate the integral numerically, correct to three decimal places.

SOLUTION Using

y −e x and dy dx −e x

and Formula 7 with ds −s1 1 sdyydxd2 dx (or Formula 5), we have

S −y 1 0 2 y Î1 1S dy dxD 2 dx −2 y 1 0 e xs1 1 e 2x dx

Using a calculator or computer, we get

2 y 1 0 exs1 1 e2x dx < 22.943 n Another method: Use Formula 7 with x −ln y and ds −s1 1 sdxydyd2 dy (or, equivalently, Formula 6).

27–28 Find the exact area of the surface obtained by rotating the given curve about the x-axis. 27. y −1yx, 1 < x < 2 28. y −sx 2 1 1 , 0 < x < 3

29–30 Use a computer to find the exact area of the surface obtained by rotating the given curve about the y-axis. If your software has trouble evaluating the integral, express the surface area as an integral in the other variable. 29. y −x 3, 0 < y < 1 30. y −lnsx 1 1d, 0 < x < 1

31–32 Use Simpson’s Rule with n −10 to approximate the area of the surface obtained by rotating the given curve about the x-axis. Compare your answer with the value of the integral produced by a calculator or computer. 31. y −1 5x 5, 0 < x < 5 32. y −x ln x, 1 < x < 2

33. Gabriel’s Horn The surface formed by rotating the curve y −1yx , x > 1 , about the x-axis is known as Gabriel’s horn. Show that the surface area is infinite (although the enclosed volume is finite; see Exercise 7.8.75).

0 1 1 x y= y

x

34. If the infinite curve y −e2x, x > 0, is rotated about the x-axis, find the area of the resulting surface. 35. (a) If a . 0, find the area of the surface generated by rotating the loop of the curve 3ay 2 −xsa 2 xd2 about the x-axis. (b) Find the surface area if the loop is rotated about the y-axis.

x y

0 a 3a¥=x(a-x)@

36. A group of engineers are building a parabolic satellite dish whose shape will be formed by rotating the curve y −ax 2 about the y-axis. If the dish is to have a 3-m diameter and a maximum depth of 1 m, find the value of a and the surface area of the dish.

Dabarti CGI / Shutterstock.com

37. (a) The ellipse

x 2 a 2 1 y 2 b 2 −1 a . b

is rotated about the x-axis to form a surface called an ellipsoid, or prolate spheroid. Find the surface area of this ellipsoid. (b) If the ellipse in part (a) is rotated about its minor axis (the y-axis), the resulting ellipsoid is called an oblate spheroid. Find the surface area of this ellipsoid.

38. Find the surface area of the torus in Exercise 6.2.75. 39. (a) If the curve y −f sxd, a < x < b, is rotated about the horizontal line y −c, where f sxd < c, find a formula for the area of the resulting surface. (b) Set up an integral to find the area of the surface generated by rotating the curve y −sx , 0 < x < 4, about the line y −4. Then evaluate the integral numerically, correct to four decimal places.

40. Set up an integral for the area of the surface obtained by rotating the curve y −x 3, 1 < x < 2, about the given line. Then evaluate the integral numerically, correct to two deci­ mal places. (a) x −21 (b) x −4 (c) y −1 | 2 | (d) y −10

41. Find the area of the surface obtained by rotating the circle x 2 1 y 2 −r 2 about the line y −r.

42–43 Zone of a Sphere A zone of a sphere is the portion of the sphere that lies between two parallel planes.

42. Show that the surface area of a zone of a sphere is S −2 Rh, where R is the radius of the sphere and h is the distance between the planes. (Notice that S depends only on the distance between the planes and not on their location, provided that both planes intersect the sphere.)

DISCOVERY PROJECT Rotating on a Slant

43. Show that the surface area of a zone of a cylinder with radius R and height h is the same as the surface area of the zone of a sphere in Exercise 42.

44. Let L be the length of the curve y −f sxd, a < x < b, where f is positive and has a continuous derivative. Let Sf be the surface area generated by rotating the curve about the x-axis. If c is a positive constant, define tsxd −f sxd 1 c and let St be the corresponding surface area generated by the curve y −tsxd, a < x < b. Express St in terms of Sf and L . 45. Show that if we rotate the curve y −exy2 1 e2xy2 about the x-axis, the area of the resulting surface is the same value as the enclosed volume for any interval a < x < b. 46. Formula 4 is valid only when f sxd > 0. Show that when f sxd is not necessarily positive, the formula for surface area becomes S −y b a 2 | f sxd| s1 1 f f 9sxdg2 dx

DISCOVERY PROJECT ROTATING ON A SLANT

We know how to find the volume of a solid of revolution obtained by rotating a region about a horizontal or vertical line (see Section 6.2). We also know how to find the surface area of a surface of revolution if we rotate a curve about a horizontal or vertical line (see Section 8.2). But what if we rotate about a slanted line, that is, a line that is neither horizontal nor vertical? In this project you are asked to discover formulas for the volume of a solid of revolution and for the area of a surface of revolution when the axis of rotation is a slanted line. Let C be the arc of the curve y −f sxd between the points Psp, f spdd and Qsq, f sqdd and let 5 be the region bounded by C, by the line y −mx 1 b (which lies entirely below C ), and by the perpendiculars to the line from P and Q.

P

0 x y

q p C Q y=ƒ

y=mx+b

Îu

1. Show that the area of 5 is

1 1 1 m 2 y q p f f sxd 2 mx 2 bg f1 1 mf 9sxdg dx

[Hint: This formula can be verified by subtracting areas, but it will be helpful throughout the project to derive it by first approximating the area using rectangles perpendicular to the line, as shown in the following figure. Use the figure to help express Du in terms of Dx.]

y=mx+b

Îu

å tangent to C at {xi, f(xi)}

xi ∫ ?

Îx ?

(continued )
