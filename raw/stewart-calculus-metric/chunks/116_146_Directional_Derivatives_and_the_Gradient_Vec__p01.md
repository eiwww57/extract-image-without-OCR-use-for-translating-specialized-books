# 14.6 Directional Derivatives and the Gradient Vector

57. Show that if f is homogeneous of degree n, then (a) x −f −x 1 y −f −y −n f sx, yd [Hint: Use the Chain Rule to differentiate f stx, tyd with respect to t.] (b) x2 −2f | −x 2 1 2xy −2f | −x −y 1 y 2 −2f −y 2 −nsn 2 1df sx, yd

58. If f is homogeneous of degree n, show that fxstx, tyd −t n21fxsx, yd

59. Suppose that the equation Fsx, y, zd −0 implicitly defines each of the three variables x, y, and z as functions of the other two: z −f sx, yd, y −tsx, zd, x −hsy, zd. If F is differentiable and Fx, Fy, and Fz are all nonzero, show that

−x −x | −z | −y −y −z −21

60. Equation 5 is a formula for the derivative dyydx of a function defined implicitly by an equation Fsx, yd −0, provided that F is differentiable and Fy ± 0. Prove that if F has continuous second derivatives, then a formula for the second derivative of y is

d 2y | dx 2 −2FxxFy | 2 2 2FxyFxFy 1 FyyFx | 2 Fy 3

Directional Derivatives and the Gradient Vector The weather map in Figure 1 shows a contour map of the temperature function Tsx, yd for the states of California and Nevada at 3:00 pm on a day in October. The level curves, or isothermals, join locations with the same temperature. The partial derivative Tx at a location such as Reno is the rate of change of temperature with respect to distance if we travel east from Reno; Ty is the rate of change of temperature if we travel north. But what if we want to know the rate of change of temperature when we travel southeast (toward Las Vegas), or in some other direction? In this section we introduce a type of derivative, called a directional derivative, that enables us to find the rate of change of a function of two or more variables in any direction.

10 15

Los Angeles Las Vegas Reno

15

21 21

26 San Francisco

0 Distance in kilometers 80 160 240 320

■ Directional Derivatives Recall that if z −fsx, yd, then the partial derivatives fx and fy are defined as

1 fxsx0, y0d −lim h l 0 fsx0 1 h, y0d 2 fsx0, y0d h

fysx0, y0d −lim h l 0 fsx0, y0 1 hd 2 fsx0, y0d h

and represent the rates of change of z in the x- and y-directions, that is, in the directions of the unit vectors i and j. 14.6

FIGURE 1

Suppose that we now wish to find the rate of change of z at sx0, y0d in the direction of an arbitrary unit vector u −ka, bl. (See Figure 2.) To do this we consider the surface S with the equation z −fsx, yd (the graph of f ) and we let z0 −fsx0, y0d. Then the point Psx0, y0, z0d lies on S. The vertical plane that passes through P in the direction of u intersects S in a curve C. (See Figure 3.) The slope of the tangent line T to C at the point P is the rate of change of z in the direction of u.

Q(x, y, z) P(x¸, y¸, z¸)

Pª(x¸, y¸

Qª(x, y, 0) hb h u C T

S

y

x z

If Qsx, y, zd is another point on C and P9, Q9 are the projections of P, Q onto the xy-plane, then the vector P9Q9 B is parallel to u and so P9Q9 B −hu −kha, hb l for some scalar h. Therefore x 2 x0 −ha, y 2 y0 −hb, so x −x0 1 ha, y −y0 1 hb, and Dz h −z 2 z0 h − fsx0 1 ha, y0 1 hbd 2 fsx0, y0d h If we take the limit as h l 0, we obtain the rate of change of z (with respect to distance) in the direction of u, which is called the directional derivative of f in the direction of u.

2

Du fsx0, y0d −lim h l 0 fsx0 1 ha, y0 1 hbd 2 fsx0, y0d h

if this limit exists.

By comparing Definition 2 with Equations 1, we see that if u −i −k1, 0 l, then Di f −fx and if u −j −k0, 1 l, then Dj f −fy. In other words, the partial derivatives of f with respect to x and y are just special cases of the directional derivative. y

0 x (x¸, y¸) a 1 b u

FIGURE 2 A unit vector u −ka, bl

FIGURE 3

Definition The directional derivative of f at sx0, y0d in the direction of a unit vector u −ka, bl is

EXAMPLE 1 Use the weather map in Figure 1 to estimate the value of the directional derivative of the temperature function at Reno in the southeasterly direction.

SOLUTION We start by drawing a line through Reno toward the southeast [in the direction of u −si 2 jdys2 ; see Figure 4g.

10 15

Los Angeles Las Vegas Reno

15

21 21

26 San Francisco

0 | 80 | 160 | 240 | 320 Distance in kilometers

We approximate the directional derivative Du T by the average rate of change of the temperature between the points where this line intersects the isothermals T −10 and T −15. The temperature at the point southeast of Reno is T −15°C and the temperature at the point northwest of Reno is T −10°C. The distance between these points looks to be about 120 kilometers. So the rate of change of the temperature in the southeasterly direction is

Du T < 15 2 10 120 −1 24 < 0.04°Cykm ■

When we compute the directional derivative of a function defined by a formula, we generally use the following theorem.

3 Theorem If f is a differentiable function of x and y, then f has a directional derivative in the direction of any unit vector u −ka, bl and

Du fsx, yd −fxsx, yd a 1 fysx, yd b

PROOF If we define a function t of the single variable h by tshd −fsx0 1 ha, y0 1 hbd

then, by the definition of a derivative, we have

4 t9s0d −lim h l 0 tshd 2 ts0d h −lim h l 0 fsx0 1 ha, y0 1 hbd 2 fsx0, y0d h

−Du fsx0, y0d FIGURE 4

On the other hand, we can write tshd −fsx, yd, where x −x0 1 ha, y −y0 1 hb, so Case 1 of the Chain Rule (Theorem 14.5.1) gives

t9shd −−f | −x dx | dh 1 −f | −y dy dh −fxsx, yd a 1 fysx, ydb

If we now put h −0, then x −x0, y −y0, and

5 t9s0d −fxsx0, y0d a 1 fysx0, y0d b

Comparing Equations 4 and 5, we see that

Du fsx0, y0d −fxsx0, y0d a 1 fysx0, y0d b ■

If the unit vector u makes an angle with the positive x-axis (as in Figure 5), then we can write u −kcos , sin l and the formula in Theorem 3 becomes

6 Du fsx, yd −fxsx, yd cos 1 fysx, yd sin

EXAMPLE 2 Find the directional derivative Du fsx, yd if fsx, yd −x 3 2 3xy 1 4y 2

and u is the unit vector in the direction given by angle −y6, measured from the positive x-axis. What is Du fs1, 2d? SOLUTION Formula 6 gives

Du fsx, yd −fxsx, yd cos 6 1 fysx, yd sin 6

−s3x 2 2 3yd s3 2 1 s23x 1 8yd 1 2

−1 2f3s3x 2 2 3x 1 (8 2 3s3)yg Therefore

Du fs1, 2d −1 2f3s3s1d2 2 3s1d 1 (8 2 3s3)s2dg −13 2 3s3 2  ■

■ The Gradient Vector Notice from Theorem 3 that the directional derivative of a differentiable function can be written as the dot product of two vectors:

7 Du fsx, yd −fxsx, yd a 1 fysx, yd b

−k fxsx, yd, fysx, yd l ka, b l

−k fxsx, yd, fysx, yd l u

The first vector in this dot product occurs not only in computing directional deriv­atives but in many other contexts as well. So we give it a special name (the gradient of f ) and a special notation (grad f or =f, which is read “del f ”). y

0 x (x¸, y¸) cos ¨ sin ¨ ¨ u

FIGURE 5 A unit vector u −kcos , sin l

(1, 2, 0) π 6 z

x y 0 u

FIGURE 6 The directional derivative Du f s1, 2d in Example 2 represents the rate of change of z in the direction of u. This is the slope of the tangent line to the curve of intersection of the surface z −x 3 2 3xy 1 4y2 and the vertical plane through s1, 2, 0d in the direction of u shown in Figure 6.

8

=fsx, yd −k fxsx, yd, fysx, yd l −−f −x i 1 −f −y j

EXAMPLE 3 If fsx, yd −sin x 1 e x y, then

=fsx, yd −k fx, fy l −kcos x 1 ye x y, xe x y l

and | =fs0, 1d −k2, 0 l |  | ■

With this notation for the gradient vector, we can rewrite Equation 7 for the directional derivative of a differentiable function as

9 Du fsx, yd −=fsx, yd u

This expresses the directional derivative in the direction of a unit vector u as the scalar projection of the gradient vector onto u.

EXAMPLE 4 Find the directional derivative of the function fsx, yd −x 2y 3 2 4y at the point s2, 21d in the direction of the vector v −2i 1 5j. SOLUTION We first compute the gradient vector at s2, 21d: =fsx, yd −2xy 3 i 1 s3x 2y 2 2 4dj

=fs2, 21d −24i 1 8j Note that v is not a unit vector, but since |v| −s29 , the unit vector in the direction of v is

u − v |v| − 2 s29 i 1 5 s29 j Therefore, by Equation 9, we have Du fs2, 21d −=fs2, 21d u −s24i 1 8jd S 2 s29 i 1 5 s29 jD −24 2 1 8 5 s29 − 32 s29  ■

■ Functions of Three Variables For functions of three variables we can define directional derivatives in a similar manner. Again Du fsx, y, zd can be interpreted as the rate of change of the function in the direction of a unit vector u. v

(2, _1) ±f(2, _1)

x y

FIGURE 7 The gradient vector =f s2, 21d in Example 4 is shown in Figure 7 with initial point s2, 21d. Also shown is the vector v that gives the direction of the directional derivative. Both of these vectors are superimposed on a contour plot of the graph of f. Definition If f is a function of two variables x and y, then the gradient of f is the vector function =f defined by

10

Du fsx0, y0, z0d −lim h l 0 fsx0 1 ha, y0 1 hb, z0 1 hcd 2 fsx0, y0, z0d h

if this limit exists.

If we use vector notation, then we can write both definitions (2 and 10) of the directional derivative in the compact form

11 Du fsx0d −lim h l 0 fsx0 1 hud 2 fsx0d h

where x0 −kx0, y0 l if n −2 and x0 −kx0, y0, z0 l if n −3. This is reasonable because the vector equation of the line through x0 in the direction of the vector u is given by x −x0 1 tu (Equation 12.5.1) and so fsx0 1 hud represents the value of f at a point on this line. If fsx, y, zd is differentiable and u −ka, b, c l, then the same method that was used to prove Theorem 3 can be used to show that

12 Du fsx, y, zd −fxsx, y, zd a 1 fysx, y, zd b 1 fzsx, y, zd c

For a function f of three variables, the gradient vector, denoted by =f or grad f, is

=fsx, y, zd −k fxsx, y, zd, fysx, y, zd, fzsx, y, zd l

or, for short,

13 =f −k fx, fy, fz l −−f | −x i 1 −f | −y j 1 −f −z k

Then, just as with functions of two variables, Formula 12 for the directional derivative can be rewritten as

14 Du fsx, y, zd −=fsx, y, zd u

EXAMPLE 5 If fsx, y, zd −x sin yz, (a) find the gradient of f and (b) find the directional derivative of f at s1, 3, 0d in the direction of v −i 1 2j 2 k. SOLUTION (a) The gradient of f is

=fsx, y, zd −k fxsx, y, zd, fysx, y, zd, fzsx, y, zd l

−ksin yz, xz cos yz, xy cos yz l Definition The directional derivative of f at sx0, y0, z0d in the direction of a unit vector u −ka, b, cl is

(b) At s1, 3, 0d we have =fs1, 3, 0d −k0, 0, 3 l . The unit vector in the direction of v −i 1 2j 2 k is

u − 1 s6 i 1 2 s6 j 2 1 s6 k

Therefore Equation 14 gives

Du fs1, 3, 0d −=fs1, 3, 0d u −3k S 1 s6 i 1 2 s6 j 2 1 s6 kD −3S2 1 s6D −2Î 3 2 ■

■ Maximizing the Directional Derivative Suppose we have a function f of two or three variables and we consider all possible directional derivatives of f at a given point. These give the rates of change of f in all possible directions. We can then ask the questions: in which of these directions does f change fastest and what is the maximum rate of change? The answers are provided by the following theorem.

15 Theorem Suppose f is a differentiable function of two or three variables. The maximum value of the directional derivative Du fsxd is |=fsxd| and it occurs when u has the same direction as the gradient vector =fsxd.

PROOF From Equation 9 or 14 and using Theorem 12.3.3, we have Du f −=f u −|=f ||u| cos −|=f | cos where is the angle between =f and u. The maximum value of cos is 1 and this occurs when −0. Therefore the maximum value of Du f is |=f | and it occurs when −0, that is, when u has the same direction as =f. ■

EXAMPLE 6 (a) If fsx, yd −xe y, find the rate of change of f at the point Ps2, 0d in the direction from P to Q(1 2, 2). (b) In what direction does f have the maximum rate of change? What is this maximum rate of change?

SOLUTION (a) We first compute the gradient vector:

=fsx, yd −k fx, fy l −ke y, xe y l

=fs2, 0d −k1, 2 l

The unit vector in the direction of PQ l −k23 2, 2l is u −k23 5, 4 5l, so the rate of change of f in the direction from P to Q is

Du fs2, 0d −=fs2, 0d u −k1, 2l k23 5, 4 5l −1

(b) According to Theorem 15, f increases fastest in the direction of the gradient vector =fs2, 0d −k1, 2 l. The maximum rate of change is

|=fs2, 0d| −|k1, 2l| −s5  ■

20

5

0 1 3 x y z 10

1 15

0 0 2 2 ±f(2, 0)

FIGURE 9 Q

±f(2, 0)

0 1

1 | P | 3 2

x y

FIGURE 8

EXAMPLE 7 Suppose that the temperature at a point sx, y, zd in space is given by Tsx, y, zd −80ys1 1 x 2 1 2y 2 1 3z2d, where T is measured in degrees Celsius and x, y, z in meters. In which direction does the temperature increase fastest at the point s1, 1, 22d? What is the maximum rate of increase? SOLUTION The gradient of T is

=T −−T | −x i 1 −T | −y j 1 −T −z k

− 2 160x s1 1 x 2 1 2y 2 1 3z2d2 i 2 320y s1 1 x 2 1 2y 2 1 3z2d2 j 2 480z s1 1 x 2 1 2y 2 1 3z2d2 k

− 160 s1 1 x 2 1 2y 2 1 3z2d2 s2x i 2 2y j 2 3z kd

At the point s1, 1, 22d the gradient vector is

=Ts1, 1, 22d −160 | 256s2i 2 2j 1 6kd −5 | 8s2i 2 2j 1 6kd

By Theorem 15 the temperature increases fastest in the direction of the gradient vector =Ts1, 1, 22d −5 8s2i 2 2j 1 6kd or, equivalently, in the direction of 2i 2 2j 1 6k or the unit vector s2i 2 2j 1 6kdys41. The maximum rate of increase is the length of the gradient vector:

|=Ts1, 1, 22d| −5 | 8|2i 2 2j 1 6k| −5 | 8 s41 Therefore the maximum rate of increase of temperature is 5 8 s41 < 4°Cym. ■ At s2, 0d the function in Example 6 increases fastest in the direction of the gradient vector =f s2, 0d −k1, 2 l. Notice from Figure 8 that this vector appears to be perpendicular to the level curve through s2, 0d. Figure 9 shows the graph of f and the gradient vector.

■ Tangent Planes to Level Surfaces Suppose S is a surface with equation Fsx, y, zd −k, that is, it is a level surface of a function F of three variables, and let Psx0, y0, z0d be a point on S. Let C be any curve that lies on the surface S and passes through the point P. Recall from Section 13.1 that the curve C is described by a continuous vector function rstd −kxstd, ystd, zstd l. Let t0 be the parameter value corresponding to P; that is, rst0d −kx0, y0, z0 l. Since C lies on S, any point sxstd, ystd, zstdd must satisfy the equation of S, that is,

16 Fsxstd, ystd, zstdd −k

If x, y, and z are differentiable functions of t and F is also differentiable, then we can use the Chain Rule to differentiate both sides of Equation 16 as follows:

17 −F | −x dx | dt 1 −F | −y dy | dt 1 −F | −z dz dt −0

But, since =F −kFx, Fy, Fz l and r9std −kx9std, y9std, z9std l, Equation 17 can be written in terms of a dot product as

=F r9std −0

In particular, when t −t0 we have rst0d −kx0, y0, z0 l, so

18 =Fsx0, y0, z0d r9st0d −0

Equation 18 says that the gradient vector at P, =Fsx0, y0, z0d, is perpendicular to the tangent vector r9st0d to any curve C on S that passes through P. (See Figure 10.) If =Fsx0, y0, z0d ± 0, it is therefore natural to define the tangent plane to the level surface Fsx, y, zd −k at Psx0, y0, z0d as the plane that passes through P and has normal vector =Fsx0, y0, z0d. Using the standard equation of a plane (Equation 12.5.7), we can write the equation of this tangent plane as

19  Fxsx0, y0, z0dsx 2 x0d 1 Fysx0, y0, z0dsy 2 y0d 1 Fzsx0, y0, z0dsz 2 z0d −0

The normal line to S at P is the line passing through P and perpendicular to the tangent plane. The direction of the normal line is therefore given by the gradient vector =Fsx0, y0, z0d and so, by Equation 12.5.3, its symmetric equations are

20 x 2 x0 Fxsx0, y0, z0d − y 2 y0 Fysx0, y0, z0d − z 2 z0 Fzsx0, y0, z0d

EXAMPLE 8 Find the equations of the tangent plane and normal line to the ellipsoid

x 2 4 1 y 2 1 z2 9 −3 at the point s22, 1, 23d. SOLUTION The ellipsoid is the level surface (with k −3) of the function

Fsx, y, zd −x 2 4 1 y 2 1 z2 9 0 S C ±F(x¸, y¸, z¸) tangent plane

P

x z

y

FIGURE 10

Therefore we have

Fxsx, y, zd −x 2 Fysx, y, zd −2y Fzsx, y, zd −2z 9

Fxs22, 1, 23d −21 Fys22, 1, 23d −2 Fzs22, 1, 23d −22 3

Then Equation 19 gives the equation of the tangent plane at s22, 1, 23d as

21sx 1 2d 1 2sy 2 1d 2 2 3sz 1 3d −0

which simplifies to 3x 2 6y 1 2z 1 18 −0. By Equation 20, symmetric equations of the normal line are

x 1 2 21 −y 2 1 2 −z 1 3 22 3  ■

In the special case in which the equation of a surface S is of the form z −fsx, yd (that is, S is the graph of a function f of two variables), we can rewrite the equation as

Fsx, y, zd −fsx, yd 2 z −0

and regard S as a level surface (with k −0) of F. Then

Fxsx0, y0, z0d −fxsx0, y0d

Fysx0, y0, z0d −fysx0, y0d

Fzsx0, y0, z0d −21

so Equation 19 becomes

fxsx0, y0dsx 2 x0d 1 fysx0, y0dsy 2 y0d 2 sz 2 z0d −0

which is equivalent to Equation 14.4.2. Thus our new, more general, definition of a tangent plane is consistent with the definition that was given for the special case of Section 14.4.

EXAMPLE 9 Find the tangent plane to the surface z −2x 2 1 y 2 at the point s1, 1, 3d. SOLUTION The surface z −2x 2 1 y 2 or, equivalently, 2x 2 1 y 2 2 z −0 is a level surface (with k −0) of the function Fsx, y, zd −2x 2 1 y 2 2 z Then

Fxsx, y, zd −4x | Fysx, y, zd −2y | Fzsx, y, zd −21

Fxs1, 1, 3d −4 | Fys1, 1, 3d −2 | Fzs1, 1, 3d −21

By Equation 19 the equation of the tangent plane at s1, 1, 3d is

4sx 2 1d 1 2sy 2 1d 2 sz 2 3d −0

which simplifies to z −4x 1 2y 2 3. ■ 4 2 0 2 4 6

0 | 2 | 2 | 0 2 y x z

FIGURE 11 Figure 11 shows the ellipsoid, tangent plane, and normal line in Example 8.

Compare the solution to Example 9 to the one in Example 14.4.1.

■ Significance of the Gradient Vector We first consider a function f of three variables and a point Psx0, y0, z0d in its domain. We know from Theorem 15 that the gradient vector =fsx0, y0, z0d gives the direction of fastest increase of f. We also know that =fsx0, y0, z0d is orthogonal to the level surface S of f through P. (Refer to Figure 10.) These two properties are quite compatible intui­ tively because as we move away from P on the level surface S, the value of f does not change at all. So it seems reasonable that if we move in the perpendicular direction, we get the maximum increase. In like manner we consider a function f of two variables and a point Psx0, y0d in its domain. Again the gradient vector =fsx0, y0d gives the direction of fastest increase of f. Also, by considerations similar to our discussion of tangent planes, it can be shown that =fsx0, y0d is perpendicular to the level curve fsx, yd −k that passes through P. Again this is intuitively plausible because the values of f remain constant as we move along the curve (see Figure 12). We now summarize the ways in which the gradient vector is significant.

Properties of the Gradient Vector Let f be a differentiable function of two or three variables and suppose that =fsxd ± 0. ● The directional derivative of f at x in the direction of a unit vector u is given by Du fsxd −=fsxd u. ● =fsxd points in the direction of maximum rate of increase of f at x , and that maximum rate of change is | =fsxd |. ● =fsxd is perpendicular to the level curve or level surface of f through x.

If we consider a topographical map of a hill and let fsx, yd represent the height above sea level at a point with coordinates sx, yd, then a curve of steepest ascent can be drawn as in Figure 13 by making it perpendicular to all of the contour lines. This phenomenon can also be noticed in Figure 14.1.12, where Lonesome Creek follows a curve of steep­est descent. Mathematical software can plot sample gradient vectors, where each gradient vector =fsa, bd is plotted starting at the point sa, bd. Figure 14 shows such a plot (called a gradient vector field) for the function fsx, yd −x 2 2 y 2 superimposed on a contour map of f. As expected, the gradient vectors point “uphill” and are perpendicular to the level curves.

x y

0 3 6 9 _3 _6 _9 y

0 x P(x¸, y¸)

level curve f(x, y)=k ±f(x¸, y¸)

FIGURE 12

300 200

100 curve of steepest ascent

FIGURE 13

FIGURE 14

14.6 Exercises
