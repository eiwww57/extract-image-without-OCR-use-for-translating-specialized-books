# 10.2 Calculus with Parametric Curves

SECTION 10.2 Calculus with Parametric Curves Calculus with Parametric Curves Having seen how to represent curves by parametric equations, we now apply the methods of calculus to these parametric curves. In particular, we solve problems involving tangents, areas, arc length, speed, and surface area. ■ Tangents Suppose f and t are differentiable functions and we want to find the tangent line at a point on the parametric curve x −fstd, y −tstd, where y is also a differentiable function of x. Then the Chain Rule gives dy dt −dy dx dx dt If dxydt ± 0, we can solve for dyydx : dy dx − dy dt dt if dx dt ± 0 Equation 1 (which you can remember by thinking of canceling the dt’s) enables us to find the slope dyydx of the tangent to a parametric curve without having to eliminate the parameter t. We see from (1) that the curve has a horizontal tangent when dyydt −0, provided that dxydt ± 0, and it has a vertical tangent when dxydt −0, provided that dyydt ± 0. (If both dxydt −0 and dyydt −0, then we would need to use other methods to determine the slope of the tangent.) This information is useful for sketching parametric curves. 10.2 If we think of the curve as being traced out by a moving particle, then dyydt and dxydt are the vertical and horizontal velocities of the particle and Formula 1 says that the slope of the tangent is the ratio of these velocities. 2. Use a graphing calculator or computer to draw the graphs of hypocycloids with a a positive integer and b −1. How does the value of a affect the graph? Show that if we take a −4, then the parametric equations of the hypocycloid reduce to x −4 cos3 y −4 sin3

This curve is called a hypocycloid of four cusps, or an astroid. 3. Now try b −1 and a −nyd, a fraction where n and d have no common factor. First let n −1 and try to determine graphically the effect of the denominator d on the shape of the graph. Then let n vary while keeping d constant. What happens when n −d 1 1? 4. What happens if b −1 and a is irrational? Experiment with an irrational number like s2 or e 2 2. Take larger and larger values for and speculate on what would happen if we were to graph the hypocycloid for all real values of . 5. If the circle C rolls on the outside of the fixed circle, the curve traced out by P is called an epicycloid. Find parametric equations for the epicycloid. 6. Investigate the possible shapes for epicycloids. Use methods similar to Problems 2 – 4.

# CHAPTER 10    Parametric Equations and Polar Coordinates

As we have learned, it is also often useful to consider d 2yydx 2. This can be found by replacing y by dyydx in Equation 1:

d 2y dx 2 −d dx S dy dxD − dt S dy dt EXAMPLE 1 A curve C is defined by the parametric equations x −t 2, y −t 3 2 3t. (a) Show that C has two tangents at the point s3, 0d and find their equations. (b) Find the points on C where the tangent is horizontal or vertical. (c) Determine where the curve is concave upward or downward. (d) Sketch the curve. SOLUTION (a) Notice that x −3 for t −6s3 and, in both cases, y −tst 2 2 3d −0. Therefore the point s3, 0d on C arises from two values of the parameter, t −s3 and t −2s3. This indicates that C crosses itself at s3, 0d. Since dy dx −dyydt dxydt −3t 2 2 3 2t the slope of the tangent when t −s3 is dyydx −6y(2s3 ) −s3, and when t −2s3 the slope is dyydx −26y(2s3 ) −2s3. Thus we have two different tangent lines at s3, 0d with equations y −s3 sx 2 3d and y −2s3 sx 2 3d (b) C has a horizontal tangent when dyydx −0, that is, when dyydt −0 and dxydt ± 0. Since dyydt −3t 2 2 3, this happens when t 2 −1, that is, t −61. The corresponding points on C are s1, 22d and (1, 2). C has a vertical tangent when dxydt −2t −0, that is, t −0. (Note that dyydt ± 0 there.) The corresponding point on C is (0, 0). (c) To determine concavity we calculate the second derivative: d 2y dx 2 − dt S dy dt − dt S 3t 2 2 3 2t D dt − 6t 2 1 6 4t 2 2t −3t 2 1 3 4t 3 Thus the curve is concave upward when t . 0 and concave downward when t , 0. (d) Using the information from parts (b) and (c), we sketch C in Figure 1. ■ EXAMPLE 2 (a) Find the tangent to the cycloid x −rs 2 sin d, y −rs1 2 cos d at the point where −y3. (See Example 10.1.9.) (b) At what points is the tangent horizontal? When is it vertical? Note that d 2y dx 2 ± d 2y dt 2 d 2x dt 2 y (3, 0) (1, _2) (1, 2) t=1 t=_1 y=œ„3(x-3) y=_ œ„3(x-3) FIGURE 1

SECTION 10.2 Calculus with Parametric Curves SOLUTION (a) The slope of the tangent line is dy dx −dyyd

dxyd − r sin

rs1 2 cos d − sin

1 2 cos

When −y3, we have x −rS

3 2 sin 3D −rS

3 2 s3

2 D y −rS1 2 cos 3D −r and dy dx − sinsy3d 1 2 cossy3d −s3 y2 1 2 1 −s3

Therefore the slope of the tangent is s3 and its equation is y 2 r 2 −s3 Sx 2 r 3 1 rs3

2 D or s3 x 2 y −rS

s3 2 2D The tangent is sketched in Figure 2. y 2πr _2πr 4πr 6πr (πr, 2r) (_πr, 2r) (3πr, 2r) (5πr, 2r) π ¨= (b) The tangent is horizontal when dyydx −0, which occurs when sin −0 and 1 2 cos ± 0, that is, −s2n 2 1d, n an integer. The corresponding point on the cycloid is ss2n 2 1dr, 2rd. When −2n, both dxyd and dyyd are 0. It appears from the graph that there are vertical tangents at those points. We can verify this by using l’Hospital’s Rule as follows:

2n1 dy dx −

2n1 sin

1 2 cos − lim

2n1 cos

sin −` A similar computation shows that dyydx l 2` as l 2n2, so indeed there are vertical tangents when −2n, that is, when x −2nr. (See Figure 2.) ■ ■ Areas We know that the area under a curve y −Fsxd from a to b is A −y b a Fsxd dx, where Fsxd > 0. If the curve is traced out once by the parametric equations x −fstd and y −tstd, < t < , then we can calculate an area formula by using the Sub­stitution Rule for Definite Integrals as follows: A −y b a y dx −y

tstd f9std dt For y

tstd f9std dtG EXAMPLE 3 Find the area under one arch of the cycloid x −rs 2 sin d y −rs1 2 cos FIGURE 2 The limits of integration for t are found as usual with the Substitution Rule. When x −a, t is either or . When x −b, t is the remaining value.

# CHAPTER 10    Parametric Equations and Polar Coordinates

SOLUTION One arch of the cycloid (shown in Figure 3) is given by 0 < < 2. Using the Substitution Rule with y −rs1 2 cos d and dx −rs1 2 cos d d , we have A −y 2r y dx −y 0 rs1 2 cos d rs1 2 cos d d

−r 2 y 0 s1 2 cos d2 d −r 2 y 0 s1 2 2 cos 1 cos2 d d

−r 2 y 0 f1 2 2 cos 1 1 2s1 1 cos 2 dg d

−r 2f 3 2 2 sin 1 1 4 sin 2 g0

−r 2( 3 2 2) −3r 2

■ ■ Arc Length We already know how to find the length L of a curve C given in the form y −Fsxd, a < x < b. Formula 8.1.3 says that if F9 is continuous, then L −y b aÎ1 1S dy Suppose that C can also be described by the parametric equations x −fstd and y −tstd,

< t < , where dxydt −f9std . 0. This means that C is traversed once, from left to right, as t increases from to and fs d −a, fs d −b. Putting Formula 1 into Formula 2 and using the Substitution Rule, we obtain L −y b a Î1 1S dy dx −y

Î1 1S dyydt dxydtD

dt dt Since dxydt . 0, we have L −y

ÎS dtD 1S dy dtD dt Even if C can’t be expressed in the form y −Fsxd, Formula 3 is still valid but we obtain it by polygonal approximations. We divide the parameter interval f , g into n subintervals of equal width Dt. If t0, t1, t2, . . . , tn are the endpoints of these subintervals, then xi −fstid and yi −tstid are the coordinates of points Pisxi, yid that lie on C and the polygonal path with vertices P0, P1, . . . , Pn approximates C. (See Figure 4.) As in Section 8.1, we define the length L of C to be the limit of the lengths of these approximating polygonal paths as n l `: L −lim nl ` o n i−1 | Pi21 Pi| The Mean Value Theorem, when applied to f on the interval fti21, tig, gives a number ti* in sti21, tid such that fstid 2 fsti21d −f9sti*dsti 2 ti21d Let Dxi −xi 2 xi21 and Dyi −yi 2 yi21. Then the preceding equation becomes Dxi −f9sti*d Dt The result of Example 3 says that the area under one arch of the cycloid is three times the area of the rolling circle that generates the cycloid (see Example 10.1.9). Galileo guessed this result but it was first proved by the French mathematician Roberval and the Italian mathematician Torricelli. y P¸ P¡ P™ Pi _1 Pi Pn FIGURE 4 y 2πr FIGURE 3

SECTION 10.2 Calculus with Parametric Curves Similarly, when applied to t, the Mean Value Theorem gives a number ti** in sti21, tid such that Dyi −t9sti**d Dt Therefore |Pi21Pi| −ssDxid2 1 sDyid2 −sf f9sti*dDtg2 1 ft9sti**dDtg2 −sf f9sti*dg2 1 ft9sti**dg2 Dt and so L −lim nl ` o n i−1 sf f9sti*dg2 1 ft9st i**dg2 Dt The sum in (4) resembles a Riemann sum for the function sf f9stdg2 1 ft9stdg2 but it is not exactly a Riemann sum because ti* ± ti** in general. Nevertheless, if f9 and t9 are contin­uous, it can be shown that the limit in (4) is the same as if ti* and ti** were equal, namely, L −y

sf f9stdg2 1 ft9stdg2 dt Thus, using Leibniz notation, we have the following result, which has the same form as Formula 3. 5 Theorem If a curve C is described by the parametric equations x −fstd, y −tstd, < t < , where f9 and t9 are continuous on f , g and C is traversed exactly once as t increases from to , then the length of C is L −y

ÎS dtD 1S dy dtD dt Notice that the formula in Theorem 5 is consistent with the general formula L −y ds of Section 8.1, where ds −ÎS dtD 1S dy dtD dt EXAMPLE 4 If we use the representation of the unit circle given in Example 10.1.2, x −cos t y −sin t 0 < t < 2 then dxydt −2sin t and dyydt −cos t, so Theorem 5 gives L −y 0 ÎS dtD 1S dy dtD dt −y 0 ssin2t 1 cos2t dt −y dt −2 as expected. If, on the other hand, we use the representation given in Example 10.1.3, x −sin 2t y −cos 2t 0 < t < 2 then dxydt −2 cos 2t, dyydt −22 sin 2t, and the integral in Theorem 5 gives y 0 ÎS dtD 1S dy dtD dt −y 0 s4 cos2 s2td 1 4 sin2 s2td dt −y 0 2 dt −4

# CHAPTER 10    Parametric Equations and Polar Coordinates

Notice that the integral gives twice the arc length of the circle because as t increases from 0 to 2, the point ssin 2t, cos 2td traverses the circle twice. In general, when finding the length of a curve C from a parametric representation, we have to be careful to ensure that C is traversed only once as t increases from to . ■ EXAMPLE 5 Find the length of one arch of the cycloid x −rs 2 sin d, y −rs1 2 cos d. SOLUTION From Example 3 we see that one arch is described by the parameter interval 0 < < 2. Since −rs1 2 cos d and dy −r sin

we have L −y 0 ÎS 1S dy − y 0 sr 2s1 2 cos d2 1 r 2 sin2

−y 0 sr 2s1 2 2 cos 1 cos2 1 sin2 d d

−r y 0 s2s1 2 cos d d

To evaluate this integral we use the identity sin2x −1 2s1 2 cos 2xd with −2x, which gives 1 2 cos −2 sin2s y2d. Since 0 < < 2, we have 0 < y2 < and so sins y2d > 0. Therefore s2s1 2 cos d −s4 sin2s y2d −2|sins y2d| −2 sins y2d and so L −2r y 0 sins y2d d −2r f22 coss y2dg

−2rf2 1 2g −8r

■ Recall that the arc length function (Formula 8.1.5) gives the length of a curve from an initial point to any other point on the curve. For a parametric curve C given by x −fstd, y −tstd, where f9 and t9 are continuous, we let sstd be the arc length along C from an initial point s fs d, ts dd to a point s fstd, tstdd on C. By Theorem 5, the arc length function s for parametric curves is sstd −y t

ÎS duD 1S dy duD du (We have replaced the variable of integration by u so that t does not have two meanings.) If parametric equations describe the position of a moving particle (with t representing time), then the speed of the particle at time t, vstd, is the rate of change of distance traveled (arc length) with respect to time: s9std. By Equation 7 and Part 1 of the Fundamental Theorem of Calculus, we have vstd −s9std −ÎS dtD 1S dy dtD The result of Example 5 says that the length of one arch of a cycloid is eight times the radius of the gener­ating circle (see Figure 5). This was first proved in 1658 by Sir Christopher Wren, who later became the architect of St. Paul’s Cathedral in London. y 2πr r L=8r FIGURE 5 The arc length function and speed

SECTION 10.2 Calculus with Parametric Curves EXAMPLE 6 The position of a particle at time t is given by the parametric equations x −2t 1 3, y −4t 2, t > 0. Find the speed of the particle when it is at the point s5, 4d. SOLUTION By Equation 8, the speed of the particle at any time t is vstd −s22 1 s8td2 −2s1 1 16t 2 The particle is at the point s5, 4d when t −1, so its speed at that point is vs1d −2s17 < 8.25. (If distance is measured in meters and time in seconds, then the speed is approximately 8.25 mys.) ■ ■ Surface Area In the same way as for arc length, we can adapt Formula 8.2.5 to obtain a formula for surface area. Suppose a curve C is given by the parametric equations x −fstd, y −tstd,

< t < , where f9, t9 are continuous, tstd > 0, and C is traversed exactly once as t increases from to . If C is rotated about the x-axis, then the area of the resulting surface is given by S −y

2yÎS dtD 1S dy dtD dt The general symbolic formulas S −y 2y ds and S −y 2x ds (Formulas 8.2.7 and 8.2.8) are still valid, where ds is given by Formula 6. EXAMPLE 7 Show that the surface area of a sphere of radius r is 4r 2. SOLUTION The sphere is obtained by rotating the semicircle x −r cos t y −r sin t 0 < t < about the x-axis. Therefore, from Formula 9, we get S −y

0 2r sin t ss2r sin td2 1 sr cos td2 dt −2 y

0 r sin t sr 2ssin2t 1 cos2td dt −2 y

0 r sin t r dt

−2r 2 y

0 sin t dt −2r 2s2cos tdg 0

−4r 2

■ 10.2 Exercises 1–4 Find dxydt, dyydt, and dyydx . 1. x −2t 3 1 3t, y −4t 2 5t 2 2. x −t 2 ln t, y −t 2 2 t22 3. x −te t, y −t 1 sin t 4. x −t 1 sinst 2 1 22, y −tanst 2 1 2d

# CHAPTER 10    Parametric Equations and Polar Coordinates

5–6 Find the slope of the tangent to the parametric curve at the indicated point. 5. x −t 2 1 2t, y −2t 2 2t y (15, 2) 6. x −t 1 cos t, y −2t 1 sin t y (3, _2) 7–10 Find an equation of the tangent to the curve at the point corresponding to the given value of the parameter. 7. x −t 3 1 1, y −t 4 1 t; t −21 8. x −st , y −t 2 2 2t; t −4 9. x −sin 2t 1 cos t, y −cos 2t 2 sin t ; t − 10. x −e t sin t, y −e2t; t −0 11–12 Find an equation of the tangent to the curve at the given point by two methods: (a) without eliminating the parameter and (b) by first eliminating the parameter. 11. x −sin t, y −cos2t; ( 1 2, 3 ) 12. x −st 1 4 , y −1yst 1 4d; (2, 1 4) 13–14 Find an equation of the tangent to the curve at the given point. Then graph the curve and the tangent. 13. x −t 2 2 t, y −t 2 1 t 1 1; s0, 3d 14. x −sin t, y −t 2 1 t ; s0, 2d 15–20 Find dyydx and d 2yydx 2. For which values of t is the curve concave upward? 15. x −t 2 1 1, y −t 2 1 t 16. x −t 3 1 1, y −t 2 2 t ; 17. x −e t, y −te2t 18. x −t 2 1 1, y −e t 2 1 19. x −t 2 ln t, y −t 1 ln t 20. x −cos t, y −sin 2t, 0 , t , 21–24 Find the points on the curve where the tangent is horizontal or vertical. You may want to use a graph from a calculator or computer to check your work. 21. x −t 3 2 3t, y −t 2 2 3 22. x −t 3 2 3t, y −t 3 2 3t 2 23. x −cos , y −cos 3

24. x −e sin , y −e cos

25. Use a graph to estimate the coordinates of the rightmost point on the curve x −t 2 t 6, y −e t. Then use calculus to find the exact coordinates. 26. Use a graph to estimate the coordinates of the lowest point and the leftmost point on the curve x −t 4 2 2t, y −t 1 t 4. Then find the exact coordinates. 27–28 Graph the curve in a viewing rectangle that displays all the important aspects of the curve. 27. x −t 4 2 2t 3 2 2t 2, y −t 3 2 t 28. x −t 4 1 4t 3 2 8t 2, y −2t 2 2 t 29. Show that the curve x −cos t, y −sin t cos t has two tangents at s0, 0d and find their equations. Graph the curve. 30. Graph the curve x −22 cos t, y −sin t 1 sin 2t to discover where it crosses itself. Then find equations of both tangents at that point. 31. (a) Find the slope of the tangent line to the trochoid x −r 2 d sin , y −r 2 d cos in terms of . (See Exercise 10.1.49.)

(b) Show that if d , r, then the trochoid does not have a vertical tangent. 32. (a) Find the slope of the tangent to the astroid x −a cos3 , y −a sin3 in terms of . (Astroids are explored in the Discovery Project following Section 10.1.)

(b) At what points is the tangent horizontal or vertical?

(c) At what points does the tangent have slope 1 or 21? 33. At what point(s) on the curve x −3t 2 1 1, y −t 3 2 1 does the tangent line have slope 1 2? 34. Find equations of the tangents to the curve x −3t 2 1 1, y −2t 3 1 1 that pass through the point s4, 3d. ; ; ; ; ;

SECTION 10.2 Calculus with Parametric Curves 41. Find the area under one arch of the trochoid of Exercise 10.1.49 for the case d , r. 42. Let 5 be the region enclosed by the loop of the curve in Example 1.

(a) Find the area of 5.

(b) If 5 is rotated about the x-axis, find the volume of the resulting solid.

(c) Find the centroid of 5. 43–46 Set up an integral that represents the length of the part of the parametric curve shown in the graph. Then use a calculator (or computer) to find the length correct to four decimal places. 43. x −3t 2 2 t 3, y −t 2 2 2t y 44. x −t 1 e2t, y −t 2 1 t y 45. x −t 2 2 sin t, y −1 2 2 cos t, 0 < t < 4 y 2π 4π _1 35–36 Find the area enclosed by the given parametric curve and the x-axis. 35. x −t 3 1 1, y −2t 2 t 2 y 36. x −sin t, y −sin t cos t, 0 < t < y2 y 37–38 Find the area enclosed by the given parametric curve and the y-axis. 37. x −sin2t, 38. x −t 2 2 2t,

y −cos t y −st

y

y 39. Use the parametric equations of an ellipse, x −a cos , y −b sin , 0 < < 2, to find the area that it encloses. 40. Find the area of the region enclosed by the loop of the curve x −1 2 t 2, y −t 2 t 3 y

# CHAPTER 10    Parametric Equations and Polar Coordinates

46. x −t cos t, y −t 2 5 sin t y π _π π 47–50 Find the exact length of the curve. 47. x −2 3 t 3, y −t 2 2 2, 0 ⩽t < 3 48. x −e t 2 t, y −4e ty2, 0 < t < 2 49. x −t sin t, y −t cos t, 0 < t < 1 50. x −3 cos t 2 cos 3t, y −3 sin t 2 sin 3t, 0 < t < 51–52 Graph the curve and find its exact length. 51. x −e t cos t, y −e t sin t, 0 < t < 52. x −cos t 1 ln(tan 1 2t), y −sin t, y4 < t < 3y4 53. Graph the curve x −sin t 1 sin 1.5t, y −cos t and find its length correct to four decimal places. 54. Find the length of the loop of the curve x −3t 2 t 3, y −3t 2. 55–56 Find the distance traveled by a particle with position sx, yd as t varies in the given time interval. Compare with the length of the curve. 55. x −sin2t, y −cos2t, 0 < t < 3 56. x −cos2t, y −cos t, 0 < t < 4 57–60 The parametric equations give the position (in meters) of a moving particle at time t (in seconds). Find the speed of the particle at the indicated time or point. 57. x −2t 2 3, y −2t 2 2 3t 1 6; t −5 58. x −2 1 5 cosS

3 tD, y −22 1 7 sinS

3 tD; t −3 59. x −e t, y −tet ; se, ed 60. x −t 2 1 1, y −t 4 1 2t 2 1 1; s2, 4d 61. A projectile is fired from the point s0, 0d with an initial velocity of v0 mys at an angle above the horizontal. (See Exercise 10.1.58.) If we assume that air resistance is negligible, ; ; then the position (in meters) of the projectile after t seconds is given by the parametric equations x −sv0 cos dt y −sv0 sin dt 2 1 2 tt 2 where t −9.8 mys2 is the acceleration due to gravity.

(a) Find the speed of the projectile when it hits the ground.

(b) Find the speed of the projectile at its highest point. 62. Show that the total length of the ellipse x −a sin , y −b cos , a . b . 0, is L −4a y y2 s1 2 e 2 sin2

where e is the eccentricity of the ellipse (e −cya, where c −sa 2 2 b2 ). 63. (a) Graph the epitrochoid with equations x −11 cos t 2 4 coss11ty2d y −11 sin t 2 4 sins11ty2d

What parameter interval gives the complete curve?

(b) Use a calculator or computer to find the approximate length of this curve. 64. A curve called Cornu’s spiral is defined by the parametric equations x −Cstd −y t 0 cossu 2y2d du y −Sstd −y t 0 sinsu 2y2d du where C and S are the Fresnel functions that were intro­ duced in Chapter 5.

(a) Graph this curve. What happens as t l ` and as t l 2`?

(b) Find the length of Cornu’s spiral from the origin to the point with parameter value t. 65–66 The curve shown in the figure is the astroid x −a cos3 , y −a sin3 . (Astroids are explored in the Discovery Project following Section 10.1.) y a _a _a a 65. Find the area of the region enclosed by the astroid. 66. Find the perimeter of the astroid.

SECTION 10.2 Calculus with Parametric Curves regarded as a measure of the rate of change of direction of the curve at P and will be studied in greater detail in Chapter 13. y P ˙ 79. For a parametric curve x −xstd, y −ystd, derive the formula  − |x?y?? 2 x??y? | fx? 2 1 y? 2 g3y2 where the dots indicate derivatives with respect to t, so x? −dxydt. [Hint: Use  −tan21sdyydxd and Formula 2 to find dydt. Then use the Chain Rule to find dyds.] 80. By regarding a curve y −f sxd as the parametric curve x −x, y −f sxd with parameter x, show that the formula in Exercise 79 becomes  − | d 2yydx 2| f1 1 sdyydxd2g3y2 81. Use the formula in Exercise 79 to find the curvature of the cycloid x − 2 sin , y −1 2 cos at the top of one of its arches. 82. (a) Use the formula in Exercise 80 to find the curvature of the parabola y −x 2 at the point s1, 1d.

(b) At what point does this parabola have maximum curvature? 83. (a) Show that the curvature at each point of a straight line is  −0.

(b) Show that the curvature at each point of a circle of radius r is  −1yr. 84. A cow is tied to a silo with radius r by a rope just long enough to reach the opposite side of the silo. Find the grazing area available for the cow. 67–70 Set up an integral that represents the area of the surface obtained by rotating the given curve about the x-axis. Then use a calculator or computer to find the surface area correct to four decimal places. 67. x −t sin t, y −t cos t, 0 < t < y2 68. x −sin t, y −sin 2t, 0 < t < y2 69. x −t 1 e t, y −e2t, 0 < t < 1 70. x −t 2 2 t 3, y −t 1 t 4, 0 < t < 1 71–73 Find the exact area of the surface obtained by rotating the given curve about the x-axis. 71. x −t 3, y −t 2, 0 < t < 1 72. x −2t 2 1 1yt, y −8st , 1 < t < 3 73. x −a cos3 , y −a sin3 , 0 < < y2 74. Graph the curve x −2 cos 2 cos 2

y −2 sin 2 sin 2

If this curve is rotated about the x-axis, find the exact area of the resulting surface. (Use your graph to help find the correct parameter interval.) 75–76 Find the surface area generated by rotating the given curve about the y-axis. 75. x −3t 2, y −2t 3, 0 < t < 5 76. x −e t 2 t, y −4e ty2, 0 < t < 1 77. If f 9 is continuous and f 9std ± 0 for a < t < b, show that the parametric curve x −f std, y −tstd, a < t < b, can be put in the form y −Fsxd. [Hint: Show that f 21 exists.] 78. Use Formula 1 to derive Formula 9 from Formula 8.2.5 for the case in which the curve can be represented in the form y −Fsxd, a < x < b. 79–83 Curvature The curvature at a point P of a curve is defined as  −Z d ds Z where  is the angle of inclination of the tangent line at P, as shown in the figure. Thus the curvature is the absolute value of the rate of change of  with respect to arc length. It can be ;
