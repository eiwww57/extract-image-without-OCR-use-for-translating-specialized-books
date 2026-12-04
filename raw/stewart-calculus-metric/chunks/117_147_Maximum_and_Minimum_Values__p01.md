# 14.7 Maximum and Minimum Values

65. Where does the normal line to the paraboloid z −x 2 1 y 2 at the point s1, 1, 2d intersect the paraboloid a second time? 66. At what points does the normal line through the point s1, 2, 1d on the ellipsoid 4x 2 1 y 2 1 4z 2 −12 intersect the sphere x 2 1 y 2 1 z 2 −102? 67. Show that the sum of the x-, y-, and z-intercepts of any tangent plane to the surface sx 1 sy 1 sz −sc is a constant. 68. Show that the pyramids cut off from the first octant by any tangent planes to the surface xyz −1 at points in the first octant must all have the same volume. 69. Find parametric equations for the tangent line to the curve of intersection of the paraboloid z −x 2 1 y 2 and the ellipsoid 4x 2 1 y 2 1 z2 −9 at the point s21, 1, 2d. 70. (a) The plane y 1 z −3 intersects the cylinder x 2 1 y 2 −5 in an ellipse. Find parametric equations for the tangent line to this ellipse at the point s1, 2, 1d. (b) Graph the cylinder, the plane, and the tangent line on the same screen. 71. Where does the helix rstd −kcos t, sin t, tl intersect the paraboloid z −x 2 1 y 2 ? What is the angle of intersection between the helix and the paraboloid? (This is the angle between the tangent vector to the curve and the tangent plane to the paraboloid.) 72. The helix rstd −kcossty2d, sinsty2d, t l intersects the sphere x 2 1 y 2 1 z 2 −2 in two points. Find the angle of intersection at each point. ; 73–74 Orthogonal Surfaces Two surfaces are called orthogonal at a point of intersection if their normal lines are perpen­ dicular at that point. 73. Show that surfaces with equations Fsx, y, zd −0 and Gsx, y, zd −0 are orthogonal at a point P where =F ± 0 and =G ± 0 if and only if FxGx 1 FyGy 1 FzGz −0 at P 74. Use Exercise 73 to show that the surfaces z2 −x 2 1 y 2 and x 2 1 y 2 1 z2 −r 2 are orthogonal at every point of intersection. Can you see why this is true without using calculus?

75. Suppose that the directional derivatives of f sx, yd are known at a given point in two nonparallel directions given by unit vectors u and v. Is it possible to find =f at this point? If so, how would you do it? 76. (a) Show that the function f sx, yd −s 3 xy is continuous and the partial derivatives fx and fy exist at the origin, but the directional derivatives in all other directions do not exist. (b) Graph f near the origin and comment on how the graph confirms part (a). 77. Show that if z −f sx, yd is differentiable at x0 −kx0, y0 l, then

lim x l x0 f sxd 2 f f sx0d 1 =f sx0d sx 2 x0dg | x 2 x0| −0

[Hint: Use Definition 14.4.7 directly.] ;

Maximum and Minimum Values ■ Local Maximum and Minimum Values As we saw in Chapter 4, one of the main uses of ordinary derivatives is in finding maximum and minimum values (extreme values). In this section we see how to use partial derivatives to locate maxima and minima of functions of two variables. In particular, in Example 6 we will see how to maximize the volume of a box without a lid if we have a fixed amount of cardboard to work with. Look at the hills and valleys in the graph of f shown in Figure 1. There are two points sa, bd where f has a local maximum, that is, where fsa, bd is larger than nearby values of fsx, yd. Likewise, f has two local minima, where fsa, bd is smaller than nearby values. The largest value of fsx, yd on the domain of f is the absolute maximum, and the smallest value is the absolute minimum.

1 14.7

x z

y absolute maximum

absolute minimum local minimum local maximum

FIGURE 1

Definition A function of two variables has a local maximum at sa, bd if fsx, yd < fsa, bd when sx, yd is near sa, bd. [This means that fsx, yd < fsa, bd for all points sx, yd in some disk with center sa, bd.] The number fsa, bd is called a local maximum value. If fsx, yd > fsa, bd when sx, yd is near sa, bd, then f has a local minimum at sa, bd and fsa, bd is a local minimum value.

Fermat’s Theorem (Section 4.1) states that, for single-variable functions, if f has a local maximum or minimum at c, and if f9scd exists, then f9scd −0. The following theorem states a similar result for functions of two variables.

2 Theorem If f has a local maximum or minimum at sa, bd and the first-order partial derivatives of f exist there, then fxsa, bd −0 and fysa, bd −0. Notice that the conclusion of Theorem 2 can be stated in the notation of gradient vectors as =f sa, bd −0.

PROOF Let tsxd −fsx, bd. If f has a local maximum (or minimum) at sa, bd, then t has a local maximum (or minimum) at a, so t9sad −0 by Fermat’s Theorem (see Theorem 4.1.4). But t9sad −fxsa, bd (see Equation 14.3.1) and so fxsa, bd −0. Similarly, by applying Fermat’s Theorem to the function Gsyd −fsa, yd, we obtain fysa, bd −0. ■

If we put fxsa, bd −0 and fysa, bd −0 in the equation of a tangent plane (Equation 14.4.2), we get z −z0. Thus the geometric interpretation of Theorem 2 is that if the graph of f has a tangent plane at a local maximum or minimum, then the tangent plane must be horizontal. A point sa, bd is called a critical point (or stationary point) of f if fxsa, bd −0 and fysa, bd −0, or if one of these partial derivatives does not exist. Theorem 2 says that if f has a local maximum or minimum at sa, bd, then sa, bd is a critical point of f. However, as in single-variable calculus, not all critical points give rise to maxima or minima.

EXAMPLE 1 Let fsx, yd −x 2 1 y 2 2 2x 2 6y 1 14. Then

fxsx, yd −2x 2 2 fysx, yd −2y 2 6

These partial derivatives are equal to 0 when x −1 and y −3, so the only critical point is s1, 3d. By completing the square, we find that

fsx, yd −4 1 sx 2 1d2 1 sy 2 3d2

Since sx 2 1d2 > 0 and sy 2 3d2 > 0, we have fsx, yd > 4 for all values of x and y. Therefore fs1, 3d −4 is a local minimum, and in fact it is the absolute minimum of f. This can be confirmed geometrically from the graph of f, which is the elliptic paraboloid with vertex s1, 3, 4d shown in Figure 2. ■

EXAMPLE 2 Find the extreme values of fsx, yd −y 2 2 x 2. SOLUTION Since fx −22x and fy −2y, the only critical point is s0, 0d. Notice that for points on the x-axis we have y −0, so fsx, yd −2x 2 , 0 (if x ± 0). However, for points on the y-axis we have x −0, so fsx, yd −y 2 . 0 (if y ± 0). Thus every disk with center s0, 0d contains points where f takes on positive values as well as points where f takes on negative values. Therefore fs0, 0d −0 can’t be an extreme value for f, so f has no extreme value. ■

Example 2 illustrates the fact that a function need not have a maximum or minimum value at a critical point. Figure 3 shows one way in which this can happen. The graph of f is the hyperbolic paraboloid z −y 2 2 x 2, which has a horizontal tangent plane (z −0) at the origin. You can see that fs0, 0d −0 is a maximum in the direction of the x-axis but a minimum in the direction of the y-axis. y x z

0 (1, 3, 4)

FIGURE 2 z −x 2 1 y 2 2 2x 2 6y 1 14

z

y x

FIGURE 3 z −y 2 2 x 2

Recall that for functions of a single variable, a critical number c where f9scd −0 may correspond to a local maximum, a local minimum, or neither. An analogous situation occurs for functions of two variables. If sa, bd is a critical point of a function f, where fxsa, bd −0 and fysa, bd −0, then fsa, bd may be a local maximum, a local minimum, or neither. In the last case, we say that sa, bd is a saddle point of f. The name is suggested by the shape of the surface in Figure 3 near the origin. In general, the graph of a function at a saddle point need not resemble an actual saddle, but the graph crosses the tangent plane at that point. We need to be able to determine whether or not a function has an extreme value at a crit­ical point. The following test, which is proved at the end of this section, is analogous to the Second Derivative Test for functions of one variable.

3 Second Derivatives Test Suppose the second partial derivatives of f are con­tinuous on a disk with center sa, bd, and suppose that fxsa, bd −0 and fysa, bd −0 [so sa, bd is a critical point of f ]. Let

D −Dsa, bd −fxxsa, bd fyysa, bd 2 f fx ysa, bdg2

(a) If D . 0 and fxxsa, bd . 0, then fsa, bd is a local minimum. (b) If D . 0 and fxxsa, bd , 0, then fsa, bd is a local maximum. (c) If D , 0, then sa, bd is a saddle point of f.

NOTE 1 If D −0, the test gives no information: f could have a local maximum or local minimum at sa, bd, or sa, bd could be a saddle point of f. NOTE 2 To remember the formula for D, it’s helpful to write it as a determinant: D −Z fxx fyx fx y fyy Z −fxx fyy 2 s fx yd2

EXAMPLE 3 Find the local maximum and minimum values and saddle points of fsx, yd −x 4 1 y 4 2 4xy 1 1. SOLUTION We first find the partial derivatives:

fx −4x 3 2 4y fy −4y 3 2 4x

Since these partial derivatives exist everywhere, the critical points occur where both partial derivatives are zero:

x 3 2 y −0 and y 3 2 x −0

To solve these equations we substitute y −x 3 from the first equation into the second one. This gives

0 −x 9 2 x −xsx 8 2 1d −xsx 4 2 1dsx 4 1 1d −xsx 2 2 1dsx 2 1 1dsx 4 1 1d

so there are three real solutions: x −0, 1, 21. The three critical points are s0, 0d, s1, 1d, and s21, 21d. A mountain pass also has the shape of a saddle; for people hiking in one direction the saddle point is the lowest point on their route, whereas for those traveling in a different direction the saddle point is the highest point. Photo by Stan Wagon, Macalester College

Next we calculate the second partial derivatives and Dsx, yd:

fxx −12x 2 fx y −24 fyy −12y 2 Dsx, yd −fxx fyy 2 s fx yd2 −144x 2y 2 2 16

Since Ds0, 0d −216 , 0, it follows from case (c) of the Second Derivatives Test that the origin is a saddle point. Since Ds1, 1d −128 . 0 and fxxs1, 1d −12 . 0, we see from case (a) of the test that fs1, 1d −21 is a local minimum. This means that 21 is a local minimum value, and it occurs at the point s1, 1d. Similarly, we have Ds21, 21d −128 . 0 and fxxs21, 21d −12 . 0, so fs21, 21d −21 is also a local minimum. The graph of f is shown in Figure 4. ■

y

x 1 0.9 0.5 0 _0.5

1.1 1.5 2 3

EXAMPLE 4 Find and classify the critical points of the function fsx, yd −10x 2y 2 5x 2 2 4y 2 2 x 4 2 2y 4 Also find the highest point on the graph of f.

SOLUTION The first-order partial derivatives are fx −20xy 2 10x 2 4x 3 fy −10x 2 2 8y 2 8y 3 So to find the critical points we need to solve the equations

4 2xs10y 2 5 2 2x 2d −0 5 5x 2 2 4y 2 4y 3 −0 From Equation 4 we see that either x −0 or 10y 2 5 2 2x 2 −0 In the first case (x −0), Equation 5 becomes 24ys1 1 y 2d −0, so y −0 and we have the critical point s0, 0d. In the second case s10y 2 5 2 2x 2 −0d, we get 6 x 2 −5y 2 2.5 x y z

FIGURE 4 z −x 4 1 y 4 2 4xy 1 1

A contour map of the function f in Example 3 is shown in Figure 5. The level curves near s1, 1d and s21, 21d are oval in shape and indicate that as we move away from s1, 1d or s21, 21d in any direction the values of f are increasing. The level curves near s0, 0d, on the other hand, resemble hyper­ bolas. They reveal that as we move away from the origin (where the value of f is 1), the values of f decrease in some directions but increase in other directions. Thus the contour map suggests the presence of the minima and saddle point that we found in Example 3. FIGURE 5

and, putting this in Equation 5, we have 25y 2 12.5 2 4y 2 4y 3 −0 or, equivalently, 4y 3 2 21y 1 12.5 −0 Using a graphing calculator or computer to solve this equation numerically, we obtain y < 22.5452 y < 0.6468 y < 1.8984 (Alternatively, we could graph the function tsyd −4y 3 2 21y 1 12.5, as in Figure 6, and find the intercepts.) From Equation 6, the corresponding x-values are given by x −6s5y 2 2.5 If y < 22.5452, then x has no corresponding real values. If y < 0.6468, then x < 60.8567. If y < 1.8984, then x < 62.6442. So we have a total of five critical points, which are analyzed in the following chart. All quantities are rounded to two decimal places.

Critical point | Value of f | fxx | D | Conclusion s0, 0d | 0.00 | 210.00 | 80.00 | local maximum s62.64, 1.90d | 8.50 | 255.93 | 2488.72 | local maximum s60.86, 0.65d | 21.48 | 25.87 | 2187.64 | saddle point

Figures 7 and 8 give two views of the graph of f and we see that the surface opens downward. [This can also be seen from the expression for fsx, yd: the dominant terms are 2x 4 2 2y 4 when |x| and |y| are large.] Comparing the values of f at its local maximum points, we see that the absolute maximum value of f is fs62.64, 1.90d < 8.50. In other words, the highest points on the graph of f are s62.64, 1.90, 8.50d.

y x z

y z

x

FIGURE 7 | FIGURE 8 | ■

3 x 1

_1 2 y

_3 _10 _20_30 3 7

_1.48 _0.8

_3 _3 2.7

FIGURE 6

The five critical points of the function f in Example 4 are shown in red in the contour map of f in Figure 9.

FIGURE 9

EXAMPLE 5 Find the shortest distance from the point s1, 0, 22d to the plane x 1 2y 1 z −4. SOLUTION The distance from any point sx, y, zd to the point s1, 0, 22d is d −ssx 2 1d2 1 y 2 1 sz 1 2d2 but if sx, y, zd lies on the plane x 1 2y 1 z −4, then z −4 2 x 2 2y and so we have d −ssx 2 1d2 1 y 2 1 s6 2 x 2 2yd2 . We can minimize d by minimizing the simpler expression d 2 −fsx, yd −sx 2 1d2 1 y 2 1 s6 2 x 2 2yd2

By solving the equations

fx −2sx 2 1d 2 2s6 2 x 2 2yd −4x 1 4y 2 14 −0 fy −2y 2 4s6 2 x 2 2yd −4x 1 10y 2 24 −0 we find that the only critical point is (11 6 , 5 3). Since fxx −4, fx y −4, and fyy −10, we have Dsx, yd −fxx fy y 2 s fx yd2 −24 . 0 and fxx . 0, so by the Second Derivatives Test f has a local minimum at (11 6 , 5 3). Intuitively, we can see that this local minimum is actually an absolute minimum because there must be a point on the given plane that is closest to s1, 0, 22d. If x −11 6 and y −5 3, then d −ssx 2 1d2 1 y 2 1 s6 2 x 2 2yd2 −s(5 6) | 2 1 (5 | 3) | 2 1 (5 | 6) | 2 −5 | 6s6 The shortest distance from s1, 0, 22d to the plane x 1 2y 1 z −4 is 5 6s6 . ■

EXAMPLE 6 A rectangular box without a lid is to be made from 12 m2 of cardboard. Find the maximum volume of such a box.

SOLUTION Let the length, width, and height of the box (in meters) be x, y, and z, as shown in Figure 10. Then the volume of the box is

V −xyz

We can express V as a function of just two variables x and y by using the fact that the area of the four sides and the bottom of the box is

2xz 1 2yz 1 xy −12 Solving this equation for z, we get z −s12 2 xydyf2sx 1 ydg, so the expression for V becomes V −xy 12 2 xy 2sx 1 yd −12xy 2 x 2y 2 2sx 1 yd

We compute the partial derivatives:

−V −x −y 2s12 2 2xy 2 x 2d 2sx 1 yd2 −V −y −x 2s12 2 2xy 2 y 2d 2sx 1 yd2 If V is a maximum, then −Vy−x −−Vy−y −0, but x −0 or y −0 gives V −0. It remains to solve the equations 12 2 2xy 2 x 2 −0 12 2 2xy 2 y 2 −0 Example 5 could also be solved using vectors. Compare with the methods of Section 12.5.

y x z

FIGURE 10

These imply that x 2 −y 2 and so x −y. (Note that x and y must both be nonnegative in this problem.) If we put x −y in either equation we get 12 2 3x 2 −0, which gives x −2, y −2, and z −s12 2 2 2dyf2s2 1 2dg −1. We could use the Second Derivatives Test to show that this gives a local maximum of V, or we could simply argue from the physical nature of this problem that there must be an absolute maximum volume, which has to occur at a critical point of V, so it must occur when x −2, y −2, z −1. Then V −2 2 1 −4, so the maximum volume of the box is 4 m3. ■

■ Absolute Maximum and Minimum Values Just as for single-variable functions, the absolute maximum and minimum values of a function f of two variables are the largest and smallest values that f achieves on its domain.

7

● absolute maximum value of f on D if fsa, bd > fsx, yd for all sx, yd in D. ● absolute minimum value of f on D if fsa, bd < fsx, yd for all sx, yd in D.

For a function f of one variable, the Extreme Value Theorem says that if f is continuous on a closed interval fa, bg, then f has an absolute minimum value and an absolute maximum value. According to the Closed Interval Method in Section 4.1, we found these by evaluating f not only at the critical numbers but also at the endpoints a and b. There is a similar situation for functions of two variables. Just as a closed interval contains its endpoints, a closed set in R 2 is one that contains all its boundary points. [A boundary point of D is a point sa, bd such that every disk with center sa, bd contains points in D and also points not in D.] For instance, the disk

D −hsx, yd | x 2 1 y 2 < 1j which consists of all points on or inside the circle x 2 1 y 2 −1, is a closed set because it contains all of its boundary points (which are the points on the circle x 2 1 y 2 −1). But if even one point on the boundary curve were omitted, the set would not be closed. (See Figure 11.) A bounded set in R 2 is one that is contained within some disk. In other words, it is finite in extent. Then, in terms of closed and bounded sets, we can state the following counterpart of the Extreme Value Theorem in two dimensions.

8 Extreme Value Theorem for Functions of Two Variables If f is continuous on a closed, bounded set D in R 2, then f attains an absolute maximum value fsx1, y1d and an absolute minimum value fsx2, y2d at some points sx1, y1d and sx2, y2d in D.

To find the extreme values guaranteed by Theorem 8, we note that, by Theorem 2, if f has an extreme value at sx1, y1d, then sx1, y1d is either a critical point of f or a boundary point of D. Thus we have the following extension of the Closed Interval Method. (a) Closed sets

(b) Sets that are not closed FIGURE 11 Definition Let sa, bd be a point in the domain D of a function f of two variables. Then fsa, bd is the

9 To find the absolute maximum and minimum values of a continuous function f on a closed, bounded set D: 1. Find the values of f at the critical points of f in D. 2. Find the extreme values of f on the boundary of D. 3. The largest of the values from steps 1 and 2 is the absolute maximum value; the smallest of these values is the absolute minimum value.

EXAMPLE 7 Find the absolute maximum and minimum values of the function fsx, yd −x 2 2 2xy 1 2y on the rectangle D −hsx, yd | 0 < x < 3, 0 < y < 2j. SOLUTION Since f is a polynomial, it is continuous on the closed, bounded rectangle D, so Theorem 8 tells us there is both an absolute maximum and an absolute minimum. According to step 1 in (9), we first find the critical points. These occur when

fx − 2x 2 2y −0

fy − 22x 1 2 −0

so the only critical point is s1, 1d. This point is in D and the value of f there is fs1, 1d −1. In step 2 we look at the values of f on the boundary of D, which consists of the four line segments L1, L 2, L3, L 4 shown in Figure 12. On L1 we have y −0 and

fsx, 0d −x 2 0 < x < 3

This is an increasing function of x, so its minimum value is fs0, 0d −0 and its maximum value is fs3, 0d −9. On L 2 we have x −3 and

fs3, yd −9 2 4y 0 < y < 2

This is a decreasing function of y, so its maximum value is fs3, 0d −9 and its minimum value is fs3, 2d −1. On L3 we have y −2 and fsx, 2d −x 2 2 4x 1 4 0 < x < 3

By the methods of Chapter 4, or simply by observing that fsx, 2d −sx 2 2d2, we see that the minimum value of this function is fs2, 2d −0 and the maximum value is fs0, 2d −4. Finally, on L4 we have x −0 and

fs0, yd −2y 0 < y < 2

with maximum value fs0, 2d −4 and minimum value fs0, 0d −0. Thus, on the boundary, the minimum value of f is 0 and the maximum is 9. In step 3 we compare these values with the value fs1, 1d −1 at the critical point and conclude that the absolute maximum value of f on D is fs3, 0d −9 and the absolute minimum value is fs0, 0d −fs2, 2d −0. Figure 13 shows the graph of f. ■

■ Proof of the Second Derivatives Test We close this section by giving a proof of the first part of the Second Derivatives Test. Part (b) has a similar proof. y

x (0, 0) (0, 2) (2, 2) (3, 2)

(3, 0) L¡ L¢ | D | L™ L£

FIGURE 12

9

0

0 2 3 L¡ L™ D

FIGURE 13 f sx, yd −x 2 2 2xy 1 2y
