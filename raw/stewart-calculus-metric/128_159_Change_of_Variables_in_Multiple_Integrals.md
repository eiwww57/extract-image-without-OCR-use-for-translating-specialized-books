# 15.9 Change of Variables in Multiple Integrals

Change of Variables in Multiple Integrals

In one-dimensional calculus we often use a change of variable (a substitution) to simplify an integral. By reversing the roles of x and u, we can write the Substitution Rule (5.5.6) as

1 y | a fsxd dx −y | b | d c fstsuddt9sud du where x −tsud and a −tscd, b −tsdd. Another way of writing Formula 1 is as follows:

2 y | a fsxd dx −y | b | c fsxsudd dx | d du du A change of variables can also be useful in evaluating double and triple integrals.

■ Change of Variables in Double Integrals We have already seen an example of a change of variables for double integrals: conversion to polar coordinates. The new variables r and are related to the old variables x and y by the equations x −r cos y −r sin and the change of variables formula (15.3.2) can be written as y Ry fsx, yd dA −y Sy fsr cos , r sin d r dr d where S is the region in the r -plane that corresponds to the region R in the xy-plane. More generally, we consider a change of variables that is given by a transformation T from the uv-plane to the xy-plane: Tsu, vd −sx, yd where x and y are related to u and v by the equations 3 x −tsu, vd y −hsu, vd or, as we sometimes write, x −xsu, vd y −ysu, vd We usually assume that T is a C 1 transformation, which means that t and h have contin­ uous first-order partial derivatives. A transformation T is really just a function whose domain and range are both subsets of R 2. If Tsu1, v1d −sx1, y1d, then the point sx1, y1d is called the image of the point su1, v1d. If no two points have the same image, T is called one-to-one. Figure 1 shows the effect of a transformation T on a region S in the uv-plane. T transforms S into a region R in the xy-plane called the image of S, consisting of the images of all points in S.

0 √

0 y

u x (u¡, √¡) (x¡, y¡) S R T–! T 15.9

FIGURE 1

If T is a one-to-one transformation, then it has an inverse transformation T 21 from the xy-plane to the uv-plane and it may be possible to solve Equations 3 for u and v in terms of x and y: u −Gsx, yd v −Hsx, yd

EXAMPLE 1 A transformation is defined by the equations x −u 2 2 v2 y −2uv Find the image of the square S −hsu, vd | 0 < u < 1, 0 < v < 1j. SOLUTION The transformation maps the boundary of S into the boundary of the image. So we begin by finding the images of the sides of S. The first side, S1, is given by v −0 s0 < u < 1d. (See Figure 2.) From the given equations we have x −u 2, y −0, and so 0 < x < 1. Thus S1 is mapped onto the line segment from s0, 0d to s1, 0d in the xy-plane. The second side, S2, is u −1 s0 < v < 1d and, putting u −1 in the given equations, we get x −1 2 v2 y −2v Eliminating v, we obtain

4 x −1 2 y 2 4 0 < x < 1 which is part of a parabola. Similarly, S3 is given by v −1 s0 < u < 1d, whose image is the parabolic arc

5 x −y 2 4 2 1 21 < x < 0 Finally, S4 is given by u −0 s0 < v < 1d whose image is x −2v2, y −0, that is, 21 < x < 0. (Notice that as we move around the square in the counterclockwise direction, we also move around the parabolic region in the counterclockwise direction.) The image of S is the region R (shown in Figure 2) bounded by the x-axis and the parabolas given by Equations 4 and 5. ■

Now let’s see how a change of variables affects a double integral. We start with a small rectangle S in the uv-plane whose lower left corner is the point su0, v0d and whose dimensions are Du and Dv. (See Figure 3.)

y¸) T

0 y

x (x¸,

r(u, √¸) r (u¸, √)

0 √

u Îu Î√

√=√¸ u=u¸

S (u¸, √¸) R

The image of S is a region R in the xy-plane, one of whose boundary points is sx0, y0d −Tsu0, v0d. The vector rsu, vd −tsu, vd i 1 hsu, vd j T 0 √

u (0, 1) (1, 1)

(1, 0) S S£

S¡ S™ S¢

0 y

x (_1, 0) (0, 2)

(1, 0) R x=1- ¥ 4 x= -1 ¥ 4

FIGURE 2

FIGURE 3

is the position vector of the image of the point su, vd. The equation of the lower side of S is v −v0, whose image curve is given by the vector function rsu, v0d. The tangent vector at sx0, y0d to this image curve is ru −tusu0, v0d i 1 husu0, v0d j −−x −u i 1 −y −u j Similarly, the tangent vector at sx0, y0d to the image curve of the left side of S (namely, u −u0) is rv −tvsu0, v0d i 1 hvsu0, v0d j −−x −v i 1 −y −v j We can approximate the image region R −TsSd by a parallelogram determined by the secant vectors a −rsu0 1 Du, v0d 2 rsu0, v0d b −rsu0, v0 1 Dvd 2 rsu0, v0d shown in Figure 4. But

ru −lim Du l 0 rsu0 1 Du, v0d 2 rsu0, v0d Du

and so rsu0 1 Du, v0d 2 rsu0, v0d < Du ru

Similarly rsu0, v0 1 Dvd 2 rsu0, v0d < Dv rv This means that we can approximate R by a parallelogram determined by the vectors Du ru and Dv rv. (See Figure 5.) Therefore we can approximate the area of R by the area of this parallelogram, which, from Section 12.4, is 6 |sDu rud 3 sDv rvd| −|ru 3 rv|Du Dv Computing the cross product, we obtain ru 3 rv −Z i | j | k −x −u −y −u 0

−x −v −y −v 0Z −Z −x −u −y −u −x −v −y −v Z k −Z −x −u −x −v −y −u −y −v Z k The determinant that arises in this calculation is called the Jacobian of the transforma­ tion and is given a special notation.

7 y −hsu, vd is

−sx, yd −su, vd −Z −x −u −x −v −y −u −y −v Z −−x −u −y | −v 2 −x | −v −y −u The Jacobian is named after the German mathematician Carl Gustav Jacob Jacobi (1804 –1851). Although the French mathematician Cauchy first used these special determinants involving partial derivatives, Jacobi developed them into a method for evaluating multiple integrals.

With this notation we can use Equation 6 to give an approximation to the area DA of R:

8 DA < Z −sx, yd −su, vd Z Du Dv where the Jacobian is evaluated at su0, v0d. r (u¸, √¸)

r (u¸+Îu, √¸) R

a b r (u¸, √¸+Î√)

FIGURE 4

r (u¸, √¸) Îu ru Î√r√

FIGURE 5

Definition The Jacobian of the transformation T given by x −tsu, vd and

Next we divide a region S in the uv-plane into rectangles Sij and call their images in the xy-plane Rij. (See Figure 6.)

T

0 y

x R

0 √

u S Î√ Îu

(ui, √j) Sij

(xi, yj) Rij

Applying the approximation (8) to each Rij, we approximate the double integral of f over R as follows:

y | Ry fsx, yd dA < o | m i−1 o n

j−1 fsxi, yjd DA

< o m

i−1 o n

j−1 fstsui, vjd, hsui, vjdd Z −sx, yd −su, vd Z Du Dv where the Jacobian is evaluated at sui, vjd. Notice that this double sum is a Riemann sum for the integral y Sy fstsu, vd, hsu, vdd Z −sx, yd −su, vd Z du dv The foregoing argument suggests that the following theorem is true. (A full proof is given in books on advanced calculus.)

9 Change of Variables in a Double Integral Suppose that T is a C1 transformation whose Jacobian is nonzero and that T maps a region S in the uv-plane onto a region R in the xy-plane. Suppose that f is continuous on R and that R and S are type I or type II plane regions. Suppose also that T is one-to-one, except perhaps on the boundary of S. Then

y Ry fsx, yd dA −y Sy fsxsu, vd, ysu, vdd Z −sx, yd −su, vd Z du dv

Theorem 9 says that we change from an integral in x and y to an integral in u and v by expressing x and y in terms of u and v and writing dA −Z −sx, yd −su, vd Z du dv Notice the similarity between Theorem 9 and the one-dimensional formula in Equation 2. Instead of the derivative dxydu, we have the absolute value of the Jacobian, that is, |−sx, ydy−su, vd|. FIGURE 6

As a first illustration of Theorem 9, we show that the formula for integration in polar coordinates is just a special case. Here the transformation T from the r -plane to the xy-plane is given by x −tsr, d −r cos y −hsr, d −r sin and the geometry of the transformation is shown in Figure 7: T maps an ordinary rectangle in the r -plane to a polar rectangle in the xy-plane. The Jacobian of T is

−sx, yd −sr, d −Z −x −r −x − −y −r −y − Z −Z cos sin 2r sin r cos Z −r cos2 1 r sin2 −r . 0

Thus Theorem 9 gives

y Ry fsx, yd dx dy −y Sy fsr cos , r sin d Z −sx, yd −sr, d Z dr d −y  y b a fsr cos , r sin d r dr d

which is the same as Formula 15.3.2.

EXAMPLE 2 Use the change of variables x −u 2 2 v2, y −2uv to evaluate the integral yyR y dA, where R is the region bounded by the x-axis and the parabolas y 2 −4 2 4x and y 2 −4 1 4x, y > 0. SOLUTION The region R is pictured in Figure 8. It is the region from Example 1 (see Figure 2); in that example we discovered that TsSd −R, where S is the square f0, 1g 3 f0, 1g. Indeed, the reason for making the change of variables to evaluate the integral is that S is a much simpler region than R. First we need to compute the Jacobian:

−sx, yd −su, vd −Z −x −u −x −v −y −u −y −v Z −Z 2u 2v 22v 2u Z −4u 2 1 4v 2 . 0

Therefore, by Theorem 9,

y Ry y dA −y Sy 2uv Z −sx, yd −su, vd Z dA −y 0 y | 1 | 0 s2uvd4su2 1 v 2d du dv | 1

−8 y | 0 y | 1 | 0 su3v 1 uv3d du dv −8 y | 1 | 0 f 1 | 1 4 u4v 1 1 2 u2v3g u−1 u−0 dv

−y 1 0 s2v 1 4v3d dv −fv2 1 v4g0 1 −2  ■

NOTE Example 2 was not a very difficult problem to solve because we were given a suitable change of variables. If we are not supplied with a transformation, then the first step is to think of an appropriate change of variables. If fsx, yd is difficult to FIGURE 7 The polar coordinate transformation 0 y

x ¨=∫ r=b

¨=å r=a ∫ å R 0 ¨ ∫

å

a | b | r ¨=∫

r=a

¨=å r=b S

T

0 y

x (_1, 0) (0, 2)

(1, 0) R ¥=4+4x ¥=4-4x

FIGURE 8

integrate, then the form of fsx, yd may suggest a transformation. If the region of integration R is awkward, then the transformation should be chosen so that the corresponding region S in the uv-plane has a convenient description.

EXAMPLE 3 Evaluate the integral yyR e sx1ydysx2yd dA, where R is the trapezoidal region with vertices s1, 0d, s2, 0d, s0, 22d, and s0, 21d. SOLUTION Since it isn’t easy to integrate e sx1ydysx2yd, we make a change of variables suggested by the form of this function:

10 u −x 1 y v −x 2 y

These equations define a transformation T 21 from the xy-plane to the uv-plane. Theorem 9 talks about a transformation T from the uv-plane to the xy-plane. It is obtained by solving Equations 10 for x and y:

11 | x −1 | 2su 1 vd y −1 | 2su 2 vd

The Jacobian of T is

−sx, yd −su, vd −Z −x −u −x −v −y −u −y −v Z −Z 1 2 1 2 1 2 21 2 Z −21 2

To find the region S in the uv-plane corresponding to R, we note that the sides of R lie on the lines y −0 x 2 y −2 x −0 x 2 y −1

and, from either Equations 10 or Equations 11, the image lines in the uv-plane are

u −v v −2 u −2v v −1

Thus the region S is the trapezoidal region with vertices s1, 1d, s2, 2d, s22, 2d, and s21, 1d shown in Figure 9. Since S −5su, vd | 1 < v < 2, 2v < u < v6 Theorem 9 gives

y Ry e sx1ydysx2yd dA −y Sy e uyv Z −sx, yd −su, vd Z du dv −y | 1 y | 2 | 2v e uyv(1 | v | 2) du dv −1 | 2 y | 1 fve uyvgu−2v | 2 | u−v dv

−1 2 y 1 se 2 e21d v dv −3 | 2 | 4se 2 e21d |  ■

■ Change of Variables in Triple Integrals There is a similar change of variables formula for triple integrals. Let T be a one-to-one transformation that maps a region S in uvw-space onto a region R in xyz-space by means of the equations x −tsu, v, wd y −hsu, v, wd z −ksu, v, wd T T –! 0 √

u (_2, 2) (2, 2)

(_1, 1) (1, 1) √=2

√=1 u=_√ | S | u=√

0 y

_1

_2 x 1 2

x-y=2 x-y=1

R

FIGURE 9

The Jacobian of T is the following 3 3 3 determinant:

12 −sx, y, zd −su, v, wd −7 −x −u −x −v −x −w −y −u −y −v −y −w −z −u −z −v −z −w 7

Under hypotheses similar to those in Theorem 9, we have the following formula for triple integrals:

13 y y Ry fsx, y, zd dV −y y Sy fsxsu, v, wd, ysu, v, wd, zsu, v, wdd Z −sx, y, zd −su, v, wd Z du dv dw

EXAMPLE 4 Use Formula 13 to derive the formula for triple integration in spherical coordinates.

SOLUTION Here the change of variables is given by

x − sin cos y − sin sin z − cos

We compute the Jacobian as follows:

−sx, y, zd −s, , d −Z sin cos sin sin cos 2 sin sin  sin cos 0  cos cos  cos sin 2 sin Z −cos Z 2 sin sin 2  sin cos  cos cos  cos sin Z 2  sin Z sin cos sin sin 2 sin sin  sin cos Z −cos s22 sin cos sin2 2 2 sin cos cos2 d

2  sin s sin2 cos2 1  sin2 sin2 d −22 sin cos2 2 2 sin sin2 −22 sin

Since 0 < < , we have sin > 0. Therefore Z −sx, y, zd −s, , d Z −|22 sin | −2 sin and Formula 13 gives

y y Ry fsx, y, zd dV −y y Sy fs sin cos ,  sin sin ,  cos d 2 sin d d d which is equivalent to Formula 15.8.3. ■

15.9 Exercises

1. Match the given transformation with the image (labeled I–VI) of the set S −hsu, vd| 0 < u < 1, 0 ⩽v < 1j under the transformation. Give reasons for your choices. (a) x −u 1 v (b) x −u 2 v y −u 2 v y −uv (c) x −u cos v (d) x −u 2 v y −u sin v y −u 1 v 2 (e) x −u 1 v (f ) x −uv y −2v y −u3 2 v 3

I II

0 1

_1 y

x 1

0 1 y

_1 | 1 | x

III IV

0 1 y

x 2 y

0 | 2 | x 1

1

V VI

0 1 y

x 1

0 2 y

_1 | 1 | x | _1 2

2–6 Find the image of the set S under the given transformation. 2. S −hsu, vd | 0 < u < 1, 0 < v < 2j; x −u 1 v, y −2v 3. S −hsu, vd | 0 < u < 3, 0 < v < 2j; x −2u 1 3v, y −u 2 v 4. S is the square bounded by the lines u −0, u −1, v −0, v −1; x −v, y −us1 1 v 2d 5. S is the triangular region with vertices s0, 0d, s1, 1d, s0, 1d; x −u2, y −v 6. S is the disk given by u 2 1 v2 < 1; x −au, y −bv 7–10 A region R in the xy-plane is given. Find equations for a transformation T that maps a rectangular region S in the uv-plane onto R, where the sides of S are parallel to the u- and v-axes. 7. R is bounded by y −2x 2 1, y −2x 1 1, y −1 2 x, y −3 2 x 8. R is the parallelogram with vertices s0, 0d, s4, 3d, s2, 4d, s22, 1d 9. R lies between the circles x 2 1 y2 −1 and x 2 1 y2 −2 in the first quadrant 10. R is bounded by the hyperbolas y −1yx, y −4yx and the lines y −x, y −4x in the first quadrant

11–16 Find the Jacobian of the transformation. 11. x −2u 1 v, y −4u 2 v 12. x −u 2 1 uv, y −uv 2 13. x −s cos t, y −s sin t 14. x −pe q, y −qe p 15. x −uv, y −vw, z −wu 16. x −u 1 vw, y −v 1 wu, z −w 1 uv

17–22 Use the given transformation to evaluate the integral. 17. yyR sx 2 3yd dA, where R is the triangular region with vertices s0, 0d, s2, 1d, and s1, 2d; x −2u 1 v, y −u 1 2v 18. yyR s4x 1 8yd dA, where R is the parallelogram with vertices s21, 3d, s1, 23d, s3, 21d, and s1, 5d; x −1 | 4su 1 vd, y −1 | 4sv 2 3ud 19. yyR x 2 dA, where R is the region bounded by the ellipse 9x 2 1 4y 2 −36; x −2u, y −3v 20. yyR sx 2 2 xy 1 y 2d dA, where R is the region bounded by the ellipse x 2 2 xy 1 y 2 −2; x −s2 u 2 s2y3 v, y −s2 u 1 s2y3 v 21. yyR xy dA, where R is the region in the first quadrant bounded by the lines y −x and y −3x and the hyperbolas xy −1, xy −3; x −uyv, y −v 22. yyR y 2 dA, where R is the region bounded by the curves xy −1, xy −2, xy 2 −1, xy 2 −2; u −xy, v −xy 2. Illustrate by using a graphing calculator or computer to draw R.

23. (a) Evaluate yyyE dV, where E is the solid enclosed by the ellipsoid x 2ya 2 1 y 2yb 2 1 z2yc 2 −1. Use the transformation x −au, y −bv, z −cw. (b) The earth is not a perfect sphere; rotation has resulted in flattening at the poles. So the shape can be approxi­mated ;

26. yyR sx 1 yde x 22y 2 dA, where R is the rectangle enclosed by the lines x 2 y −0, x 2 y −2, x 1 y −0, and x 1 y −3

27. y Ry cosS y 2 x y 1 xD dA, where R is the trapezoidal region with vertices s1, 0d, s2, 0d, s0, 2d, and s0, 1d 28. yyR sins9x 2 1 4y 2d dA, where R is the region in the first quadrant bounded by the ellipse 9x 2 1 4y 2 −1 29. yyR e x1y dA, where R is given by the inequality | x| 1 | y| < 1 30. y Ry y x dA, where R is the region enclosed by the lines x 1 y −1, x 1 y −3, y −2x, y −xy2

31. Let f be continuous on f0, 1g and let R be the triangular region with vertices s0, 0d, s1, 0d, and s0, 1d. Show that y | Ry f sx 1 yd dA −y | 1 0 uf sud du by an ellipsoid with a −b −6378 km and c −6356 km. Use part (a) to estimate the volume of the earth. (c) If the solid of part (a) has constant density k, find its moment of inertia about the z-axis. 24. An important problem in thermodynamics is to find the work done by an ideal Carnot engine. A cycle consists of alter­ nating expansion and compression of gas in a piston. The work done by the engine is equal to the area of the region R enclosed by two isothermal curves xy −a, xy −b and two adiabatic curves xy 1.4 −c, xy 1.4 −d, where 0 , a , b and 0 , c , d. Compute the work done by determining the area of R.

25–30 Evaluate the integral by making an appropriate change of variables. 25. y Ry x 2 2y 3x 2 y dA, where R is the parallelogram enclosed by the lines x 2 2y −0, x 2 2y −4, 3x 2 y −1, and 3x 2 y −8

15 REVIEW

CONCEPT CHECK

1. Suppose f is a continuous function defined on a rectangle R −fa, bg 3 fc, dg. (a) Write an expression for a double Riemann sum of f. If f sx, yd > 0, what does the sum represent? (b) Write the definition of yyR f sx, yd dA as a limit. (c) What is the geometric interpretation of yyR f sx, yd dA if f sx, yd > 0? What if f takes on both positive and negative values? (d) How do you evaluate yyR f sx, yd dA? (e) What does the Midpoint Rule for double integrals say? (f ) Write an expression for the average value of f. 2. (a) How do you define yyD f sx, yd dA if D is a bounded region that is not a rectangle? (b) What is a type I region? How do you evaluate yyD f sx, yd dA if D is a type I region? (c) What is a type II region? How do you evaluate yyD f sx, yd dA if D is a type II region? (d) What properties do double integrals have? 3. How do you change from rectangular coordinates to polar coordinates in a double integral? Why would you want to make the change? 4. If a lamina occupies a plane region D and has density function sx, yd, write expressions for each of the following in terms of double integrals. (a) The mass (b) The moments about the axes (c) The center of mass (d) The moments of inertia about the axes and the origin 5. Let f be a joint density function of a pair of continuous random variables X and Y. (a) Write a double integral for the probability that X lies between a and b and Y lies between c and d. (b) What properties does f possess? (c) What are the expected values of X and Y?

6. Write an expression for the area of a surface with equation z −f sx, yd, sx, yd [ D.

7. (a) Write the definition of the triple integral of f over a rectangular box B. (b) How do you evaluate yyyB f sx, y, zd dV? (c) How do you define yyyE f sx, y, zd dV if E is a bounded solid region that is not a box? (d) What is a type 1 solid region? How do you evaluate yyyE f sx, y, zd dV if E is such a region? (e) What is a type 2 solid region? How do you evaluate yyyE f sx, y, zd dV if E is such a region? (f ) What is a type 3 solid region? How do you evaluate yyyE f sx, y, zd dV if E is such a region?

8. Suppose a solid object occupies the region E and has density function sx, y, zd. Write expressions for each of the following. (a) The mass (b) The moments about the coordinate planes (c) The coordinates of the center of mass (d) The moments of inertia about the axes Answers to the Concept Check are available at StewartCalculus.com.

9. (a) How do you change from rectangular coordinates to cylindrical coordinates in a triple integral? (b) How do you change from rectangular coordinates to spherical coordinates in a triple integral? (c) In what situations would you change to cylindrical or spherical coordinates? 10. (a) If a transformation T is given by x −tsu, vd y −hsu, vd what is the Jacobian of T? (b) How do you change variables in a double integral? (c) How do you change variables in a triple integral?

Determine whether the statement is true or false. If it is true, explain why. If it is false, explain why or give an example that disproves the statement. 1. y 21 y | 2 | 6 0 x 2 sinsx 2 yd dx dy −y 0 y | 6 | 21 x 2 sinsx 2 yd dy dx | 2

2. y 0 y | 1 | 0 sx 1 y2 dy dx −y | x | 0 y | x | 0 sx 1 y2 dx dy | 1

3. y 1 y | 2 | 3 x 2e y dy dx −y | 4 | 1 x 2 dx y | 2 | 3 e y dy | 4

4. y 21 y | 1 | 0 ex21y2 sin y dx dy −0 | 1

5. If f is continuous on f0, 1g, then

y | 0 y | 1 | 1 0 f sxd f syd dy dx −Fy 1 0 f sxd dxG 2 6. y 1 y | 4 | 1 0 (x 2 1 sy ) sinsx 2y 2d dx dy < 9 7. If D is the disk given by x 2 1 y 2 < 4, then

y Dy s4 2 x 2 2 y 2 dA −16 3

8. The integral yyyE kr 3 dz dr d represents the moment of inertia about the z-axis of a solid E with constant density k. 9. The integral y | 0 y | 2 | 0 y | 2 | 2 r dz dr d represents the volume enclosed by the cone z −sx 2 1 y 2 and the plane z −2. TRUE-FALSE QUIZ

1. A contour map is shown for a function f on the square R −f0, 3g 3 f0, 3g. Use a Riemann sum with nine terms to estimate the value of yyR f sx, yd dA. Take the sample points to be the upper right corners of the squares.

y

1 1

1 | 2 | 3 2 3

2 3 4 5 8 9 10

6 7

x 0

2. Use the Midpoint Rule to estimate the integral in Exercise 1. 3–8 Calculate the iterated integral. 3. y 1 y | 2 | 0 sy 1 2xe yd dx dy | 2 4. y 0 y | 1 | 0 ye xy dx dy | 1 5. y 0 y | 1 | 0 cossx 2d dy dx | x 6. y 0 y | 1 | x 3xy2 dy dx | ex

7. y 0 y | 0 y | 1 | s12y2 0 y sin x dz dy dx 8. y 0 y | 1 | 0 y | y | 1 x 6xyz dz dx dy

9–10 Write yyR f sx, yd dA as an iterated integral, where R is the region shown and f is an arbitrary continuous function on R. 9. 10.

_4 | _2 | 0 | 2 | 4 y

x R 2 4

0 4 y

x R

4 _4

11. The cylindrical coordinates of a point are (2s3 , y3, 2). Find the rectangular and spherical coordinates of the point.

12. The rectangular coordinates of a point are s2, 2, 21d. Find the cylindrical and spherical coordinates of the point.

13. The spherical coordinates of a point are s8, y4, y6d. Find the rectangular and cylindrical coordinates of the point. EXERCISES

32. yyyE z dV, where E is bounded by the planes y −0, z −0, x 1 y −2 and the cylinder y 2 1 z2 −1 in the first octant 33. yyyE yz dV, where E lies above the plane z −0, below the plane z −y, and inside the cylinder x 2 1 y 2 −4 34. yyyH z3sx 2 1 y 2 1 z 2 dV, where H is the solid hemisphere that lies above the xy-plane and has center the origin and radius 1

35–40 Find the volume of the given solid. 35. Under the paraboloid z −x 2 1 4y 2 and above the rectangle R −f0, 2g 3 f1, 4g 36. Under the surface z −x 2y and above the triangle in the xy-plane with vertices s1, 0d, s2, 1d, and s4, 0d 37. The solid tetrahedron with vertices s0, 0, 0d, s0, 0, 1d, s0, 2, 0d, and s2, 2, 0d 38. Bounded by the cylinder x 2 1 y 2 −4 and the planes z −0 and y 1 z −3 39. One of the wedges cut from the cylinder x 2 1 9y 2 −a 2 by the planes z −0 and z −mx 40. Above the paraboloid z −x 2 1 y 2 and below the half-cone z −sx 2 1 y 2

41. Consider a lamina that occupies the region D bounded by the parabola x −1 2 y 2 and the coordinate axes in the first quadrant with density function sx, yd −y. (a) Find the mass of the lamina. (b) Find the center of mass. (c) Find the moments of inertia and radii of gyration about the x- and y-axes. 42. A lamina occupies the part of the disk x 2 1 y 2 < a 2 that lies in the first quadrant. (a) Find the centroid of the lamina. (b) Find the center of mass of the lamina if the density function is sx, yd −xy 2. 43. (a) Find the centroid of a solid right circular cone with height h and base radius a. (Place the cone so that its base is in the xy-plane with center the origin and its axis along the positive z-axis.) (b) If the cone has density function sx, y, zd −sx 2 1 y 2 , find the moment of inertia of the cone about its axis (the z-axis). 44. Find the area of the part of the cone z2 −a 2sx 2 1 y 2d between the planes z −1 and z −2. 45. Find the area of the part of the surface z −x 2 1 y that lies above the triangle with vertices (0, 0), (1, 0), and (0, 2). 46. Use a computer algebra system to graph the surface z −x sin y, 23 < x < 3, 2 < y < , and find its surface area correct to four decimal places. 14. Identify the surfaces whose equations are given. (a) −y4 (b) −y4 15. Write the equation in cylindrical coordinates and in spherical coordinates. (a) x 2 1 y 2 1 z 2 −4 (b) x 2 1 y 2 −4 16. Sketch the solid consisting of all points with spherical coor­ dinates s, , d such that 0 < < y2, 0 < < y6, and 0 <  < 2 cos . 17. Describe the region whose area is given by the integral y y2 0 y sin 2 0 r dr d

18. Describe the solid whose volume is given by the integral y y2 0 y y2 0 y | 1 2 sin d d d | 2 and evaluate the integral. 19–20 Calculate the iterated integral by first reversing the order of integration. 19. y 0 y | 1 | x cossy 2d dy dx | 1 20. y 0 y | 1 | sy ye x 2 | 1 x 3 dx dy

21–34 Calculate the value of the multiple integral. 21. yyR ye xy dA, where R −hsx, yd | 0 < x < 2, 0 < y < 3j 22. yyD xy dA, where D −hsx, yd | 0 < y < 1, y 2 < x < y 1 2j 23. y | Dy | y 1 1 x 2 dA, where D is bounded by y −sx , y −0, x −1 24. y | Dy | 1 1 1 x 2 dA, where D is the triangular region with vertices s0, 0d, s1, 1d, and s0, 1d 25. yyD y dA, where D is the region in the first quadrant bounded by the parabolas x −y 2 and x −8 2 y 2 26. yyD y dA, where D is the region in the first quadrant that lies above the hyperbola xy −1 and the line y −x and below the line y −2 27. yyD sx 2 1 y 2d3y2 dA, where D is the region in the first quad­rant bounded by the lines y −0 and y −s3 x and the circle x 2 1 y 2 −9 28. yyD x dA, where D is the region in the first quadrant that lies between the circles x 2 1 y 2 −1 and x 2 1 y 2 −2 29. yyyE xy dV, where E −hsx, y, zd | 0 < x < 3, 0 < y < x, 0 < z < x 1 yj 30. yyyT xy dV, where T is the solid tetrahedron with vertices s0, 0, 0d, (1 3, 0, 0), s0, 1, 0d, and s0, 0, 1d 31. yyyE y 2z2 dV, where E is bounded by the paraboloid x −1 2 y 2 2 z2 and the plane x −0

47. Use polar coordinates to evaluate y | 0 y | 3 | s92x2 2s92x2 sx 3 1 xy 2d dy dx

48. Use spherical coordinates to evaluate

y | 22 y | 2 | s42y2 0 y s42x22y2 2s42x22y2 y 2sx 2 1 y 2 1 z 2 dz dx dy

49. If D is the region bounded by the curves y −1 2 x 2 and y −e x, find the approximate value of the integral yyD y 2 dA. (Use a graph to estimate the points of intersection of the curves.) 50. Use a computer algebra system to find the center of mass of the solid tetrahedron with vertices s0, 0, 0d, s1, 0, 0d, s0, 2, 0d, s0, 0, 3d and density function sx, y, zd −x 2 1 y 2 1 z2. 51. The joint density function for random variables X and Y is f sx, yd −H Csx 1 yd 0 if 0 < x < 3, 0 < y < 2 otherwise

(a) Find the value of the constant C. (b) Find PsX < 2, Y > 1d. (c) Find PsX 1 Y < 1d. 52. A lamp has three bulbs, each of a type with average lifetime 800 hours. If we model the probability of failure of a bulb by an exponential density function with mean 800, find the probability that all three bulbs fail within a total of 1000 hours. 53. Rewrite the integral y | 21 y | 1 | x2 y | 1 | 12y 0 f sx, y, zd dz dy dx

as an iterated integral in the order dx dy dz. ; 54. Give five other iterated integrals that are equal to y | 0 y | 2 | 0 y | y3 | y2 0 f sx, y, zd dz dx dy 55. Use the transformation u −x 2 y, v −x 1 y to evaluate

yy R x 2 y x 1 y dA

where R is the square with vertices s0, 2d, s1, 1d, s2, 2d, and s1, 3d. 56. Use the transformation x −u 2, y −v2, z −w2 to find the volume of the region bounded by the surface sx 1 sy 1 sz −1 and the coordinate planes. 57. Use the change of variables formula and an appropriate transformation to evaluate yyR xy dA, where R is the square with vertices s0, 0d, s1, 1d, s2, 0d, and s1, 21d. 58. (a) Evaluate y | Dy | 1 sx 2 1 y 2dny2 dA

where n is an integer and D is the region bounded by the circles with center the origin and radii r and R, 0 , r , R. (b) For what values of n does the integral in part (a) have a limit as r l 01? (c) Find y y | Ey | 1 sx 2 1 y 2 1 z2dny2 dV

where E is the region bounded by the spheres with center the origin and radii r and R, 0 , r , R. (d) For what values of n does the integral in part (c) have a limit as r l 01?

1. If v xb denotes the greatest integer in x, evaluate the integral

y Ry v x 1 yb dA where R −hsx, yd | 1 < x < 3, 2 < y < 5j. 2. Evaluate the integral y | 0 y | 1 | 1 0 e max hx2, y2j dy dx

where maxhx 2, y 2j means the larger of the numbers x 2 and y 2. 3. Find the average value of the function f sxd −y 1 x cosst 2d dt on the interval [0, 1]. 4. Show that y | 0 y | 2 | 0 2e x 22y 2 dy dx −y | x | 0 y | 2 | 42y y e xy dx dy

5. The double integral y 0 y | 1 | 1 0 1 1 2 xy dx dy is an improper integral and could be defined as the limit of double integrals over the rectangle f0, tg 3 f0, tg as t l 12. But if we expand the integrand as a geometric series, we can express the integral as the sum of an infinite series. Show that y | 0 y | 1 | 1 0 1 1 2 xy dx dy −o `

n−1 1 n2

6. Leonhard Euler was able to find the exact sum of the series in Problem 5. In 1736 he proved that o `

n−1 1 n2 −2 6

In this problem we ask you to prove this fact by evaluating the double integral in Problem 5. Start by making the change of variables

x −u 2 v s2 y −u 1 v s2 This gives a rotation about the origin through the angle y4. You will need to sketch the corresponding region in the uv-plane.  [Hint: If, in evaluating the integral, you encounter either of the expressions s1 2 sin dycos or scos dys1 1 sin d, you might like to use the identity cos −sinssy2d 2 d and the corresponding identity for sin .] 7. (a) Show that y | 0 y | 1 | 0 y | 1 | 1 0 1 1 2 xyz dx dy dz −o `

n−1 1 n 3

(Nobody has ever been able to find the exact value of the sum of this series.) (b) Show that y | 0 y | 1 | 0 y | 1 | 1 0 1 1 1 xyz dx dy dz −o `

n−1 s21dn21 n3

Use this equation to evaluate the triple integral correct to two decimal places. Problems Plus

8. Show that y | 0 arctan x 2 arctan x | ` x dx − 2 ln by first expressing the integral as an iterated integral. 9. (a) Show that when Laplace’s equation

−x 2 1 −2u | −2u | −y 2 1 −2u −z2 −0

is written in cylindrical coordinates, it becomes

−r 2 1 1 | −2u | r −u | −r 1 1 | r 2 −2u | − 2 1 −2u −z2 −0

(b) Show that when Laplace’s equation is written in spherical coordinates, it becomes

− 2 1 2 | −2u |  −u | − 1 cot |  2 −u | − 1 1 |  2 −2u − 2 1 1  2 sin2 −2u − 2 −0

10. (a) A lamina has constant density  and takes the shape of a disk with center the origin and radius R. Use Newton’s Law of Gravitation (see Section 13.4) to show that the magnitude of the force of attraction that the lamina exerts on a body with mass m located at the point s0, 0, dd on the positive z-axis is F −2GmdS 1 d 2 1 sR 2 1 d 2 D [Hint: Divide the disk as in Figure 15.3.4 and first compute the vertical component of the force exerted by the polar subrectangle Rij.] (b) Show that the magnitude of the force of attraction of a lamina with density  that occupies an entire plane on an object with mass m located at a distance d from the plane is

F −2Gm Notice that this expression does not depend on d. 11. If f is continuous, show that

y | 0 y | x | 0 y | y | z 0 f std dt dz dy −1 2 y x 0 sx 2 td2f std dt

12. Evaluate lim n l ` n22 o n

i−1 o n2

j−1 1 sn 2 1 ni 1 j . 13. The plane a 1 y | x | b 1 z c −1 a . 0, b . 0, c . 0 cuts the solid ellipsoid a 2 1 y2 | x 2 | b2 1 z 2 c 2 < 1

into two pieces. Find the volume of the smaller piece.
