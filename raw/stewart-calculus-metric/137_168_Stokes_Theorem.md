# 16.8 Stokes' Theorem

Stokes’ Theorem

Stokes’ Theorem can be regarded as a higher-dimensional version of Green’s Theo­rem. Whereas Green’s Theorem relates a double integral over a plane region D to a line integral around its plane boundary curve, Stokes’ Theorem relates a surface integral over a surface S to a line integral around the boundary curve of S (which is a space curve). Figure 1 shows an oriented surface with unit normal vector n. The orientation of S induces the positive orientation of the boundary curve C shown in the figure. This means that if you walk in the positive direction around C with your head pointing in the direction of n, then the surface will always be on your left.

Stokes’ Theorem Let S be an oriented piecewise-smooth surface that is bounded by a simple, closed, piecewise-smooth boundary curve C with positive orientation. Let F be a vector field whose components have continuous partial derivatives on an open region in R 3 that contains S. Then yC F dr −y Sy curl F dS

Since yC F dr −yC F T ds and y Sy curl F dS −y Sy curl F n dS Stokes’ Theorem says that the line integral around the boundary curve of S of the tangential component of F is equal to the surface integral over S of the normal component of the curl of F. The positively oriented boundary curve of the oriented surface S is often written as −S, so Stokes’ Theorem can be expressed as

1 y Sy curl F dS −y−S F dr There is an analogy among Stokes’ Theorem, Green’s Theorem, and the Fundamental Theorem of Calculus. As before, there is an integral involving derivatives on the left side of Equation 1 (recall that curl F is a sort of derivative of F) and the right side involves the values of F only on the boundary of S. In fact, in the special case where the surface S is flat and lies in the xy-plane with upward orientation, the unit normal is k, the surface integral becomes a double integral, and Stokes’ Theorem becomes yC F dr −y | Sy curl F dS −y | Sy scurl Fd k dA

This is precisely the vector form of Green’s Theorem given in Equation 16.5.12. Thus we see that Green’s Theorem is really a special case of Stokes’ Theorem. Although Stokes’ Theorem is too difficult for us to prove in its full generality, we can give a proof when S is a graph and F, S, and C are well behaved.

PROOF OF A SPECIAL CASE OF STOKES’ THEOREM We assume that the equation of S is z −tsx, yd, sx, yd [ D, where t has continuous second-order partial derivatives and D is a simple plane region whose boundary curve C1 corresponds to C. If the orientation 16.8

S

y z

x C 0 n n n

FIGURE 1

George Stokes Stokes’ Theorem is named after the Irish mathematical physicist Sir George Stokes (1819–1903). Stokes was a professor at Cambridge University (in fact he held the same position as Newton, Lucasian Professor of Mathematics) and was especially noted for his studies of fluid flow and light. What we call Stokes’ Theorem was actually discovered by the Scottish physicist Sir William Thomson (1824–1907, known as Lord Kelvin). Stokes learned of this theorem in a letter from Thomson in 1850 and asked students to prove it on an examination at Cambridge University in 1854. We don’t know if any of those students was able to do so.

of S is upward, then the positive orientation of C corresponds to the positive orientation of C1. (See Figure 2.) We are also given that F −P i 1 Q j 1 R k, where the partial derivatives of P, Q, and R are continuous. Since S is a graph of a function, we can apply Formula 16.7.10 with F replaced by curl F. The result is 2 y Sy curl F dS −y Dy F2S −R −y 2 −Q −zD −z −x 2S −P −z 2 −R −xD −z −y 1S −Q −x 2 −P −yDG dA where the partial derivatives of P, Q, and R are evaluated at sx, y, tsx, ydd. If x −xstd y −ystd a < t < b is a parametric representation of C1, then a parametric representation of C is x −xstd y −ystd z −tsxstd, ystdd a < t < b This allows us, with the aid of the Chain Rule, to evaluate the line integral as follows:

yC F dr −y b

a SP dx dt 1 Q dy dt 1 R dz dtD dt −y b

a FP dx dt 1 Q dy dt 1 RS −x dx | −z | dt 1 −z | −y dy dtDG dt −y b

a FSP 1 R −z | −xD dx | dt 1SQ 1 R −z | −yD dy | dtG dt −yC1 SP 1 R −z | −xD dx 1SQ 1 R −z | −yD dy −y Dy F − −x SQ 1 R −z | −yD 2 − | −y SP 1 R −z | −xDG dA where we have used Green’s Theorem in the last step. Then, using the Chain Rule again and remembering that P, Q, and R are functions of x, y, and z and that z is itself a function of x and y, we get

yC F dr −y Dy FS −Q | −x 1 −Q | −z −z | −x 1 −R | −x −z | −y 1 −R | −z −z | −x −z | −y 1 R −2z −x −yD 2 S −P | −y 1 −P | −z −z | −y 1 −R | −y −z | −x 1 −R | −z −z | −y −z | −x 1 R −2z −y −xDG dA Four of the terms in this double integral cancel and the remaining six terms can be arranged to coincide with the right side of Equation 2. Therefore

yC F dr −y Sy curl F dS ■ 0

D C S z=g(x, y)

C¡ n

y z

x

FIGURE 2

EXAMPLE 1 Evaluate yC F dr, where Fsx, y, zd −2y 2 i 1 x j 1 z2 k and C is the curve of intersection of the plane y 1 z −2 and the cylinder x 2 1 y 2 −1. (Orient C to be counterclockwise when viewed from above.) SOLUTION The curve C (an ellipse) is shown in Figure 3. Although yC F dr could be evaluated directly, it’s easier to use Stokes’ Theorem. We first compute

curl F − i | j | k − −x − −y − −z 2y2 | x | z2 −s1 1 2yd k

Stokes’ Theorem allows us to choose any (oriented, piecewise-smooth) surface with boundary curve C. Among the many possible such surfaces, the most convenient choice is the elliptical region S in the plane y 1 z −2 that is bounded by C. If we orient S upward, then C has the induced positive orientation. The projection D of S onto the xy-plane is the disk x 2 1 y 2 < 1 and so using Equation 16.7.10 with z −tsx, yd −2 2 y, we have yC F dr −y | Sy curl F dS −y | Dy s1 1 2yd dA

−y | 0 y | 2 | 1 0 s1 1 2r sin d r dr d

−y 2

0 F r 2 2 1 2 r 3 3 sin G 0 1 d −y | 0 ( 1 | 2 2 1 2 3 sin ) d

−1 | 2s2d 1 0 − |  ■

NOTE Stokes’ Theorem allows us to compute a surface integral simply by knowing the values of F on the boundary curve C. This means that if we have another oriented surface with the same boundary curve C, then we get exactly the same value for the surface integral. In general, if S1 and S2 are oriented surfaces with the same oriented boundary curve C and both satisfy the hypotheses of Stokes’ Theorem, then

3 y S1y curl F dS −yC F dr −y S2y curl F dS This fact is useful when it is difficult to integrate over one surface but easy to integrate over the other.

EXAMPLE 2 Use Stokes’ Theorem to compute the integral yyS curl F dS, where Fsx, y, zd −xz i 1 yz j 1 xy k and S is the part of the sphere x 2 1 y 2 1 z2 −4 that lies inside the cylinder x 2 1 y 2 −1 and above the xy-plane. (See Figure 4.) SOLUTION 1 To find the boundary curve C we solve the equations x 2 1 y 2 1 z2 −4 and x 2 1 y 2 −1. Subtracting, we get z2 −3 and so z −s3 (since z . 0). Thus C is the circle given by the equations x 2 1 y 2 −1, z −s3 . A vector equation of C is rstd −cos t i 1 sin t j 1 s3 k 0 < t < 2

so r9std −2sin t i 1 cos t j C S y+z=2

D 0 y z

x ≈+¥=1

FIGURE 3

0 S ≈+¥+z@=4

C

≈+¥=1 y z

x FIGURE 4

Also, we have Fsrstdd −s3 cos t i 1 s3 sin t j 1 cos t sin t k Therefore, by Stokes’ Theorem,

y Sy curl F dS −yC F dr −y 2 0 Fsrstdd r9std dt

−y 2 0 (2s3 cos t sin t 1 s3 sin t cos t) dt −s3 y 2 0 0 dt −0

SOLUTION 2 Let S1 be the disk in the plane z −s3 inside the cylinder x 2 1 y 2 −1, as shown in Figure 5. Since S1 and S have the same boundary curve C, it follows by Stokes’ Theorem that

y | Sy curl F dS −y | S1y curl F dS

Because S1 is part of a horizontal plane, its upward normal is k. We calculate that curl F −sx 2 yd i 1 sx 2 yd j, so

y | Sy curl F dS −y | S1y curl F dS −y | S1y curl F n dS −y S1y fsx 2 yd i 1 sx 2 yd jg k dS −y S1y 0 dS −0 ■

We now use Stokes’ Theorem to shed some light on the meaning of the curl vector. Suppose that C is an oriented closed curve and v represents the velocity field in fluid flow. Consider the line integral yC v dr −yC v T ds and recall that v T is the component of v in the direction of the unit tangent vector T. This means that the closer the direction of v is to the direction of T, the larger the value of v T. (Recall that if v and T point in generally opposite directions, then v T is negative.) Thus yC v dr is a measure of the tendency of the fluid to move around C in the same direction as the orientation of C, and is called the circulation of v around C. (See Figure 6.)

0 y

C™

C¡ T

T v

v x 0 S¡ ≈+¥+z@=4

C

≈+¥=1 y z

x

FIGURE 5

FIGURE 6 yC1 v dr . 0, positive circulation yC2 v dr , 0, negative circulation

Now let P0sx0, y0, z0d be a point in the fluid and let Sa be a small disk with radius a and center P0. Then (curl FdsPd < scurl FdsP0d for all points P on Sa because curl F is contin­ uous. Thus, by Stokes’ Theorem, we get the following approximation to the circulation around the boundary circle Ca:

yCa v dr −y | Say curl v dS −y | Say curl v n dS < y Say curl vsP0d nsP0d dS −curl vsP0d nsP0da 2 This approximation becomes better as a l 0 and we have

4 curl vsP0d nsP0d −lim a l 0 1 a 2 yCa v dr

Equation 4 gives the relationship between the curl and the circulation. It shows that curl v n is a measure of the rotating effect of the fluid about the axis n. The curling effect is greatest about the axis parallel to curl v.

Finally, we mention that Stokes’ Theorem can be used to prove Theorem 16.5.4 (which states that if curl F −0 on all of R 3, then F is conservative). From our pre­vious work (Theorems 16.3.3 and 16.3.4), we know that F is conservative if yC F dr −0 for every closed path C. Given C, suppose we can find an orientable surface S whose boundary is C. (This can be done, but the proof requires advanced techniques.) Then Stokes’ Theorem gives yC F dr −y | Sy curl F dS −y | Sy 0 dS −0

A curve that is not simple can be broken into a number of simple curves, and the integrals around these simple curves are all 0. Adding these integrals, we obtain yC F dr −0 for any closed curve C. curl v

FIGURE 7 Imagine a tiny paddle wheel placed in the fluid at a point P, as in Figure 7; the paddle wheel rotates fastest when its axis is parallel to curl v.

16.8 Exercises

1. A disk D, a hemisphere H, and a portion P of a paraboloid are shown. Suppose F is a vector field on R3 whose components have continuous partial derivatives. Explain why this statement is true:

y | Dy curl F dS −y | Hy curl F dS −y | Py curl F dS

z

D

y x 2 4

2 z

H

y x 2 4

2 z

P

y x 2 4

2 2–6 Use Stokes’ Theorem to evaluate yyS curl F dS. 2. Fsx, y, zd −x 2 sin z i 1 y 2 j 1 xy k, S is the part of the paraboloid z −1 2 x 2 2 y 2 that lies above the xy-plane, oriented upward

3. Fsx, y, zd −ze y i 1 x cos y j 1 xz sin y k, S is the hemisphere x 2 1 y 2 1 z 2 −16, y > 0, oriented in the direction of the positive y-axis

4. Fsx, y, zd −tan21sx 2yz2d i 1 x 2y j 1 x 2z2 k, S is the cone x −sy 2 1 z2 , 0 < x < 2, oriented in the direction of the positive x-axis

5. Fsx, y, zd −xyz i 1 xy j 1 x 2yz k, S consists of the top and the four sides (but not the bottom) of the cube with vertices s61, 61, 61d, oriented outward

6. Fsx, y, zd −e xy i 1 e xz j 1 x 2z k, S is the half of the ellipsoid 4x 2 1 y 2 1 4z 2 −4 that lies to the right of the xz-plane, oriented in the direction of the positive y-axis

z

y

x 0 S

4≈+¥+4z@=4

7–14 Use Stokes’ Theorem to evaluate yC F dr. In each case C is oriented counterclockwise as viewed from above, unless otherwise stated. 7. Fsx, y, zd −sx 1 y 2d i 1 sy 1 z2d j 1 sz 1 x 2d k, C is the triangle with vertices (1, 0, 0), (0, 1, 0), and (0, 0, 1)

8. Fsx, y, zd −i 1 sx 1 yzd j 1 (xy 2 sz ) k, C is the boundary of the part of the plane 3x 1 2y 1 z −1 in the first octant

9. Fsx, y, zd −xy i 1 yz j 1 zx k, C is the boundary of the part of the paraboloid z −1 2 x 2 2 y 2 in the first octant

z=1-≈-¥ C z

y

x

10. Fsx, y, zd −2y i 1 xz j 1 sx 1 yd k, C is the curve of intersection of the plane z −y 1 2 and the cylinder x 2 1 y 2 −1

11. Fsx, y, zd −k2yx 2, xy 2, e xyl, C is the circle in the xy-plane of radius 2 centered at the origin

12. Fsx, y, zd −ze x i 1 sz 2 y 3d j 1 sx 2 z 3d k, C is the circle y 2 1 z 2 −4, x −3, oriented clockwise as viewed from the origin 13. Fsx, y, zd −x 2y i 1 x 3 j 1 e z tan21z k, C is the curve with parametric equations x −cos t, y −sin t, z −sin t, 0 < t < 2

z

x y (_1, 0, 0)

(1, 0, 0) C

14. Fsx, y, zd −kx 3 2 z, xy, y 1 z 2l, C is the curve of intersection of the paraboloid z −x 2 1 y 2 and the plane z −x

z

x y z=≈+¥

z=x

15. (a) Use Stokes’ Theorem to evaluate yC F dr, where Fsx, y, zd −x 2z i 1 xy 2 j 1 z2 k and C is the curve of intersection of the plane x 1 y 1 z −1 and the cylinder x 2 1 y 2 −9, oriented counterclockwise as viewed from above. (b) Graph both the plane and the cylinder with domains chosen so that you can see the curve C and the surface that you used in part (a). (c) Find parametric equations for C and use them to graph C. 16. (a) Use Stokes’ Theorem to evaluate yC F dr, where Fsx, y, zd −x 2y i 1 1 3x 3 j 1 xy k and C is the curve of intersection of the hyperbolic paraboloid z −y 2 2 x 2 and the cylinder x 2 1 y 2 −1, oriented counterclockwise as viewed from above. (b) Graph both the hyperbolic paraboloid and the cylinder with domains chosen so that you can see the curve C and the surface that you used in part (a). (c) Find parametric equations for C and use them to graph C. 17–19 Verify that Stokes’ Theorem is true for the given vector field F and surface S. 17. Fsx, y, zd −2y i 1 x j 2 2 k, S is the cone z 2 −x 2 1 y2, 0 < z < 4, oriented downward ;

;

;

;
