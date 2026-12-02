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

PROOF OF THEOREM 3, PART (a) We compute the second-order directional derivative of f in the direction of u −kh, kl. The first-order derivative is given by Theorem 14.6.3:

Du f −fxh 1 fyk

Applying this theorem a second time, we have

D 2 u f −DusDu f d −− −x sDu f dh 1 − −y sDu f dk

−s fxxh 1 fyxkdh 1 s fxyh 1 fyykdk −fxxh2 1 2fxyhk 1 fyyk 2 (by Clairaut’s Theorem)

If we complete the square in this expression, we obtain

10 D 2 u f −fxxSh 1 fxy fxx kD 2 1 k 2 fxx s fxx fyy 2 f 2 xyd

We are given that fxxsa, bd . 0 and Dsa, bd . 0. But fxx and D −fxx fyy 2 fxy 2 are continuous functions, so there is a disk B with center sa, bd and radius . 0 such that fxxsx, yd . 0 and Dsx, yd . 0 whenever sx, yd is in B. Therefore, by looking at Equation 10, we see that Du 2 fsx, yd . 0 whenever sx, yd is in B. This means that if C is the curve obtained by intersecting the graph of f with the vertical plane through Psa, b, fsa, bdd in the direction of u, then C is concave upward on an interval of length 2 . This is true in the direction of every vector u, so if we restrict sx, yd to lie in B, the graph of f lies above its horizontal tangent plane at P. Thus fsx, yd > fsa, bd whenever sx, yd is in B. This shows that fsa, bd is a local minimum. ■

14.7 Exercises

1. Suppose s1, 1d is a critical point of a function f with continuous second derivatives. In each case, what can you say about f? (a) fxxs1, 1d −4, fx ys1, 1d −1, fyys1, 1d −2 (b) fxxs1, 1d −4, fx ys1, 1d −3, fyys1, 1d −2

2. Suppose (0, 2) is a critical point of a function t with continuous second derivatives. In each case, what can you say about t? (a) txxs0, 2d −21, tx ys0, 2d −6, tyys0, 2d −1 (b) txxs0, 2d −21, tx ys0, 2d −2, tyys0, 2d −28 (c) txxs0, 2d −4, tx ys0, 2d −6, tyys0, 2d −9

3–4 Use the level curves in the figure to predict the location of the critical points of f and whether f has a saddle point or a local maximum or minimum at each critical point. Explain your reasoning. Then use the Second Derivatives Test to confirm your predictions. 3. f sx, yd −4 1 x 3 1 y 3 2 3xy

x y

4 4.2 5 6 1 1

3.7

3.7 3.2

3.2 2 1 0 _1

_1

at each of them. Which of them give rise to maximum values? Minimum values? Saddle points? 25–28 Use a graph or level curves or both to estimate the local maximum and minimum values and saddle point(s) of the function. Then use calculus to find these values precisely. 25. f sx, yd −x 2 1 y 2 1 x22y22 26. f sx, yd −sx 2 yde2x 22y 2 27. f sx, yd −sin x 1 sin y 1 sinsx 1 yd, 0 < x < 2, 0 < y < 2 28. f sx, yd −sin x 1 sin y 1 cossx 1 yd, 0 < x < y4, 0 < y < y4

29–32 Find the critical points of f correct to three decimal places (as in Example 4). Then classify the critical points and find the highest or lowest points on the graph, if any. 29. f sx, yd −x 4 1 y 4 2 4x 2y 1 2y 30. f sx, yd −y 6 2 2y 4 1 x 2 2 y 2 1 y 31. f sx, yd −x 4 1 y 3 2 3x 2 1 y 2 1 x 2 2y 1 1 32. f sx, yd −20e2x22y2 sin 3x cos 3y, | x| < 1, | y| < 1

33– 40 Find the absolute maximum and minimum values of f on the set D. 33. f sx, yd −x 2 1 y 2 2 2x, D is the closed triangular region with vertices s2, 0d, s0, 2d, and s0, 22d 34. f sx, yd −x 1 y 2 xy, D is the closed triangular region with vertices s0, 0d, s0, 2d, and s4, 0d 35. f sx, yd −x 2 1 y 2 1 x 2y 1 4, D −hsx, yd | | x| < 1, | y| < 1j 36. f sx, yd −x 2 1 xy 1 y 2 2 6y, D −hsx, yd | 23 < x < 3, 0 < y < 5j 37. f sx, yd −x 2 1 2y 2 2 2x 2 4y 1 1, D −hsx, yd | 0 < x < 2, 0 < y < 3j 38. f sx, yd −xy 2, D −hsx, yd | x > 0, y > 0, x 2 1 y 2 < 3j 39. f sx, yd −2x 3 1 y 4, D −hsx, yd | x 2 1 y 2 < 1j 40. f sx, yd −x 3 2 3x 2 y 3 1 12y, D is the quadrilateral whose vertices are s22, 3d, s2, 3d, s2, 2d, and s22, 22d

41. For functions of one variable it is impossible for a con­tinuous function to have two local maxima and no local minimum. But for functions of two variables such functions exist. Show that the function f sx, yd −2sx 2 2 1d2 2 sx 2y 2 x 2 1d2 has only two critical points, but has local maxima at both of them. Then produce a graph with a carefully chosen domain and viewpoint to see how this is possible. ;

; 4. f sx, yd −3x 2 x 3 2 2y 2 1 y 4

y

x _2.5 _2.9 _2.7 _1 _1.5 1.9 1.7 1.5 1.5

1 0.5 0 _2

1 1

_1

_1

5–22 Find the local maximum and minimum values and saddle point(s) of the function. You are encouraged to use a calculator or computer to graph the function with a domain and viewpoint that reveals all the important aspects of the function. 5. f sx, yd −x 2 1 xy 1 y 2 1 y 6. f sx, yd −xy 2 2x 2 2y 2 x 2 2 y 2 7. f sx, yd −2x2 2 8xy 1 y4 2 4y3 8. f sx, yd −x 3 1 y 3 1 3xy 9. f sx, yd −sx 2 yds1 2 xyd 10. f sx, yd −yse x 2 1d 11. f sx, yd −ysx 2 y 2 2 2x 1 7y 12. f sx, yd −2 2 x 4 1 2x 2 2 y 2 13. f sx, yd −x 3 2 3x 1 3xy 2 14. f sx, yd −x 3 1 y 3 2 3x 2 2 3y 2 2 9x 15. f sx, yd −x 4 2 2x 2 1 y 3 2 3y 16. f sx, yd −x 2 1 y 4 1 2xy 17. f sx, yd −xy 2 x 2y 2 xy 2 18. f sx, yd −s6x 2 x 2ds4y 2 y 2d 19. f sx, yd −e x cos y 20. f sx, yd −sx 2 1 y 2de2x 21. f sx, yd −y 2 2 2y cos x, 21 < x < 7 22. f sx, yd −sin x sin y, 2 , x , , 2 , y ,

23. Show that f sx, yd −x 2 1 4y 2 2 4xy 1 2 has an infinite number of critical points and that D −0 at each one. Then show that f has a local (and absolute) minimum at each critical point. 24. Show that f sx, yd −x 2ye2x 22y 2 has maximum values at (61, 1ys2 ) and minimum values at (61, 21ys2 ). Show also that f has infinitely many other critical points and D −0

42. If a function of one variable is continuous on an interval and has only one critical number, then a local maximum has to be an absolute maximum. But this is not true for functions of two variables. Show that the function f sx, yd −3xe y 2 x 3 2 e 3y has exactly one critical point and that f has a local maxi­ mum there that is not an absolute maximum. Produce a graph with a carefully chosen domain and viewpoint to see how this is possible. 43. Find the shortest distance from the point s2, 0, 23d to the plane x 1 y 1 z −1. 44. Find the point on the plane x 2 2y 1 3z −6 that is closest to the point s0, 1, 1d. 45. Find the points on the cone z 2 −x 2 1 y 2 that are closest to the point s4, 2, 0d. 46. Find the points on the surface y 2 −9 1 xz that are closest to the origin. 47. Find three positive numbers whose sum is 100 and whose product is a maximum. 48. Find three positive numbers whose sum is 12 and the sum of whose squares is as small as possible. 49. Find the maximum volume of a rectangular box that is inscribed in a sphere of radius r. 50. Find the dimensions of the box with volume 1000 cm3 that has minimal surface area. 51. Find the volume of the largest rectangular box in the first octant with three faces in the coordinate planes and one vertex in the plane x 1 2y 1 3z −6. 52. Find the dimensions of the rectangular box with largest volume if the total surface area is given as 64 cm2. 53. Find the dimensions of a rectangular box of maximum volume such that the sum of the lengths of its 12 edges is a constant c. 54. The base of an aquarium with given volume V is made of slate and the sides are made of glass. If slate costs five times as much (per unit area) as glass, find the dimensions of the aquarium that minimize the cost of the materials. 55. A cardboard box without a lid is to have a volume of 32,000 cm3. Find the dimensions that minimize the amount of cardboard used. 56. A rectangular building is being designed to minimize heat loss. The east and west walls lose heat at a rate of 10 unitsym2 per day, the north and south walls at a rate of 8 unitsym2 per day, the floor at a rate of 1 unitym2 per day, and the roof at a rate of 5 unitsym2 per day. Each wall must be at least 30 m long, the height must be at least 4 m, and the volume must be exactly 4000 m3. (a) Find and sketch the domain of the heat loss as a function of the lengths of the sides. ; (b) Find the dimensions that minimize heat loss. (Check both the critical points and the points on the boundary of the domain.) (c) Could you design a building with even less heat loss if the restrictions on the lengths of the walls were removed? 57. If the length of the diagonal of a rectangular box must be L, what is the largest possible volume? 58. A model for the yield Y of an agricultural crop as a function of the nitrogen level N and phosphorus level P in the soil (measured in appropriate units) is YsN, Pd −kNPe2N2P where k is a positive constant. What levels of nitrogen and phosphorus result in the best yield? 59. The Shannon index (sometimes called the Shannon-Wiener index or Shannon-Weaver index) is a measure of diversity in an ecosystem. For the case of three species, it is defined as

H −2p1 ln p1 2 p2 ln p2 2 p3 ln p3 where pi is the proportion of species i in the ecosystem. (a) Express H as a function of two variables using the fact that p1 1 p2 1 p3 −1. (b) What is the domain of H ? (c) Find the maximum value of H. For what values of p1, p2, p3 does it occur? 60. Three alleles (alternative versions of a gene) A, B, and O determine the four blood types A (AA or AO), B (BB or BO), O (OO), and AB. The Hardy-Weinberg Law states that the proportion of individuals in a population who carry two different alleles is

P −2pq 1 2pr 1 2rq where p, q, and r are the proportions of A, B, and O in the population. Use the fact that p 1 q 1 r −1 to show that P is at most 2 3. 61. Method of Least Squares Suppose that a scientist has reason to believe that two quan­ti­ties x and y are related linearly, that is, y −mx 1 b, at least approximately, for some values of m and b. The scientist performs an experiment and collects data in the form of points sx1, y1d, sx2, y2d, . . . , sxn, ynd, and then plots these points. The points don’t lie exactly on a straight line, so the scientist wants to find constants m and b so that the line y −mx 1 b “fits” the points as well as possible (see the figure).

(⁄, ›) (xi, yi)

mxi+b di y

x 0

DISCOVERY PROJECT Quadratic Approximations and Critical Points

and m o n

i−1 xi 2 1 b o n

i−1 xi −o n

i−1 xiyi

Thus the line is found by solving these two equations in the two unknowns m and b. (See Section 1.2 for a further discussion and applications of the method of least squares.) 62. Find an equation of the plane that passes through the point s1, 2, 3d and cuts off the smallest volume in the first octant. Let di −yi 2 smxi 1 bd be the vertical deviation of the point sxi, yid from the line. The method of least squares determines m and b so as to minimize n i−1 d 2 i , the sum of the squares of these deviations. Show that, according to this method, the line of best fit is obtained when

m o n

i−1 xi 1 bn −o n

i−1 yi

DISCOVERY PROJECT QUADRATIC APPROXIMATIONS AND CRITICAL POINTS

The Taylor polynomial approximation to functions of one variable that we discussed in Chapter 11 can be extended to functions of two or more variables. Here we investigate qua­dratic approximations to functions of two variables and use them to give insight into the Second Derivatives Test for classifying critical points. In Section 14.4 we discussed the linearization of a function f of two variables at a point sa, bd: Lsx, yd −f sa, bd 1 fxsa, bdsx 2 ad 1 fysa, bdsy 2 bd Recall that the graph of L is the tangent plane to the surface z −f sx, yd at sa, b, f sa, bdd and the corresponding linear approximation is f sx, yd < Lsx, yd. The linearization L is also called the first-degree Taylor polynomial of f at sa, bd. 1. If f has continuous second-order partial derivatives at sa, bd, then the second-degree Taylor polynomial of f at sa, bd is Qsx, yd −f sa, bd 1 fxsa, bdsx 2 ad 1 fysa, bdsy 2 bd 1 1 2 fxxsa, bdsx 2 ad2 1 fx ysa, bdsx 2 adsy 2 bd 1 1 2 fyysa, bdsy 2 bd2 and the approximation f sx, yd < Qsx, yd is called the quadratic approximation to f at sa, bd. Verify that Q has the same first- and second-order partial derivatives as f at sa, bd. 2. (a) Find the first- and second-degree Taylor polynomials L and Q of f sx, yd −e2x 22y 2 at (0, 0). (b) Graph f, L, and Q. Comment on how well L and Q approximate f. 3. (a) Find the first- and second-degree Taylor polynomials L and Q for f sx, yd −xe y at (1, 0). (b) Compare the values of L, Q, and f at (0.9, 0.1). (c) Graph f, L, and Q. Comment on how well L and Q approximate f. 4. In this problem we analyze the behavior of the polynomial f sx, yd −ax 2 1 bxy 1 cy 2 (without using the Second Derivatives Test) by identifying the graph as a paraboloid. (a) By completing the square, show that if a ± 0, then f sx, yd −ax 2 1 bxy 1 cy 2 −aFSx 1 b 2a yD 2 1S 4ac 2 b 2 4a 2 Dy 2G (b) Let D −4ac 2 b 2. Show that if D . 0 and a . 0, then f has a local minimum at (0, 0). (c) Show that if D . 0 and a , 0, then f has a local maximum at (0, 0). (d) Show that if D , 0, then (0, 0) is a saddle point. ;

;

(continued )
