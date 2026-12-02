# 16.7 Surface Integrals

52–53 Find the area of the surface correct to four decimal places by first simplifying an expression for area to one in terms of a single integral and then evaluating the integral numerically. 52. The part of the surface z −cossx 2 1 y 2d that lies inside the cylinder x 2 1 y 2 −1 53. The part of the surface z −lnsx 2 1 y 2 1 2d that lies above the disk x 2 1 y 2 < 1

54. Use a computer algebra system to find, to four decimal places, the area of the part of the surface z −s1 1 x 2dys1 1 y 2d that lies above the square | x| 1 | y| < 1. Illustrate by graphing this part of the surface. 55. (a) Use the Midpoint Rule for double integrals (see Sec­ tion 15.1) with six squares to estimate the area of the surface z −1ys1 1 x 2 1 y 2d, 0 < x < 6, 0 < y < 4. (b) Use a computer algebra system to approximate the surface area in part (a) to four decimal places. Compare with the answer to part (a). 56. Use a computer algebra system to find the area of the surface with vector equation rsu, vd −kcos3u cos3v, sin3u cos3v, sin3vl 0 < u < , 0 < v < 2. State your answer correct to four decimal places. 57. Use a computer algebra system to find the exact area of the surface z −1 1 2x 1 3y 1 4y 2, 1 < x < 4, 0 < y < 1. 58. (a) Set up, but do not evaluate, a double integral for the area of the surface with parametric equations x −au cos v, y −bu sin v, z −u 2, 0 < u < 2, 0 < v < 2. (b) Eliminate the parameters to show that the surface is an elliptic paraboloid and set up another double integral for the surface area. (c) Use the parametric equations in part (a) with a −2 and b −3 to graph the surface. (d) For the case a −2, b −3, use a computer algebra system to find the surface area correct to four decimal places. 59. (a) Show that the parametric equations x −a sin u cos v, y −b sin u sin v, z −c cos u, 0 < u < , 0 < v < 2, represent an ellipsoid. (b) Use the parametric equations in part (a) to graph the ellipsoid for the case a −1, b −2, c −3. (c) Set up, but do not evaluate, a double integral for the sur­face area of the ellipsoid in part (b). ;

; 60. (a) Show that the parametric equations x −a cosh u cos v, y −b cosh u sin v, z −c sinh u, represent a hyperboloid of one sheet. (b) Use the parametric equations in part (a) to graph the hyperboloid for the case a −1, b −2, c −3. (c) Set up, but do not evaluate, a double integral for the sur­face area of the part of the hyperboloid in part (b) that lies between the planes z −23 and z −3.

61. Find the area of the part of the sphere x 2 1 y 2 1 z2 −4z that lies inside the paraboloid z −x 2 1 y 2.

62. The figure shows the surface created when the cylinder y 2 1 z 2 −1 intersects the cylinder x 2 1 z 2 −1. Find the area of this surface.

z

y x

63. Find the area of the part of the sphere x 2 1 y 2 1 z2 −a 2 that lies inside the cylinder x 2 1 y 2 −ax.

64. (a) Find a parametric representation for the torus obtained by rotating about the z-axis the circle in the xz-plane with center sb, 0, 0d and radius a , b. [Hint: Take as parameters the angles and  shown in the figure.] (b) Use the parametric equations found in part (a) to graph the torus for several values of a and b. (c) Use the parametric representation from part (a) to find the surface area of the torus.

å ¨ 0 (x, y, z)

(b, 0, 0) z

x y ;

;

Surface Integrals

The relationship between surface integrals and surface area is much the same as the relationship between line integrals and arc length. Suppose f is a function of three variables whose domain includes a surface S. We will define the surface integral of f over S in such a way that, in the case where fsx, y, zd −1, the value of the surface integral is equal 16.7

to the surface area of S. We start with parametric surfaces and then deal with the special case where S is the graph of a function of two variables.

■ Parametric Surfaces Suppose that a surface S has a vector equation rsu, vd −xsu, vd i 1 ysu, vd j 1 zsu, vd k su, vd [ D We first assume that the parameter domain D is a rectangle and we divide it into subrectangles Rij with dimensions Du and Dv. Then the surface S is divided into corresponding patches Sij as in Figure 1.

0 √

u Rij

Î√ Îu 0 z

y x P*ij S Sij

D r

We evaluate f at a point Pij* in each patch, multiply by the area DSij of the patch, and form the Riemann sum o m

i−1 o n

j−1 fsPij*d DSij

Then we take the limit as the number of patches increases and define the surface integral of f over the surface S as

1 y | Sy fsx, y, zd dS −lim | m, n l ` o | m i−1 o n

j−1 fsPij*d DSij

Notice the analogy with the definition of a line integral (16.2.2) and also the analogy with the definition of a double integral (15.1.5). To evaluate the surface integral in Equation 1 we approximate the patch area DSij by the area of an approximating parallelogram in the tangent plane. In our discussion of surface area in Section 16.6 we made the approximation DSij < |ru 3 rv|Du Dv

where ru −−x | −u i 1 −y | −u j 1 −z | −u k rv −−x | −v i 1 −y | −v j 1 −z −v k

are the tangent vectors at a corner of Sij . If the components are continuous and ru and rv are nonzero and nonparallel in the interior of D, it can be shown from Definition 1, even when D is not a rectangle, that

2 y | Sy fsx, y, zd dS −y | Dy fsrsu, vdd|ru 3 rv|dA FIGURE 1

We assume that the surface is covered only once as su, vd ranges throughout D. The value of the sur­ face integral does not depend on the parametrization that is used.

This should be compared with the formula for a line integral:

yC fsx, y, zd ds −y | a fsrstdd|r9std|dt | b Observe also that y | Sy 1 dS −y | Dy |ru 3 rv| dA −AsSd

Formula 2 allows us to compute a surface integral by converting it into a double integral over the parameter domain D. When using this formula, remember that fsrsu, vdd is evaluated by writing x −xsu, vd, y −ysu, vd, and z −zsu, vd in the formula for fsx, y, zd.

EXAMPLE 1 Compute the surface integral yyS x 2 dS, where S is the unit sphere x 2 1 y 2 1 z2 −1. SOLUTION As in Example 16.6.4, we use the parametric representation

x −sin  cos | y −sin  sin | z −cos  | 0 <  < | 0 < < 2

that is, rs, d −sin  cos i 1 sin  sin j 1 cos  k

As in Example 16.6.10, we can compute that |r 3 r | −sin  Therefore, by Formula 2,

y Sy x 2 dS −y Dy ssin  cos d2|r 3 r |dA −y | 0 y | 2 0 sin2 cos2 sin  d d −y 2 0 cos2 d y 0 sin3 d −y 0 1 | 2 | 2s1 1 cos 2 d d y 0 ssin  2 sin  cos2d d

−1 2f 1 1 | 2 sin 2 g0 | 2 f2cos  1 1 | 3 cos3g0 | −4 3  ■

Surface integrals have applications similar to those for the integrals we have previously considered. For example, if a thin sheet (say, of aluminum foil) has the shape of a surface S and the density (mass per unit area) at the point sx, y, zd is sx, y, zd, then the total mass of the sheet is m −y Sy sx, y, zd dS and the center of mass is sx, y, zd, where x −1 m y Sy x sx, y, zd dS y −1 m y Sy y sx, y, zd dS z −1 m y Sy z sx, y, zd dS Moments of inertia can also be defined as before (see Exercise 41).

■ Graphs of Functions Any surface S with equation z −tsx, yd can be regarded as a parametric surface with parametric equations x −x y −y z −tsx, yd Here we use the identities cos2 −1 2 s1 1 cos 2 d sin2 −1 2 cos2

Instead, we could use Formulas 64 and 67 in the Table of Integrals.

and so we have rx −i 1S −t −xD k ry −j 1S −t −yD k Thus

3 rx 3 ry −2 −t −x i 2 −t −y j 1 k

and | rx 3 ry| −ÎS −z −xD 2 1S −z −yD 2 1 1

Therefore, in this case, Formula 2 becomes

4 y Sy fsx, y, zd dS −y Dy fsx, y, tsx, yddÎS −z −xD 2 1S −z −yD 2 1 1 dA

Similar formulas apply when it is more convenient to project S onto the yz-plane or xz-plane. For instance, if S is a surface with equation y −hsx, zd and D is its projection onto the xz-plane, then

y Sy fsx, y, zd dS −y Dy fsx, hsx, zd, zdÎS −y −xD 2 1S −y −zD 2 1 1 dA

EXAMPLE 2 Evaluate yyS y dS, where S is the surface z −x 1 y 2, 0 < x < 1, 0 < y < 2. (See Figure 2.)

SOLUTION Since −z −x −1 and −z −y −2y Formula 4 gives

y Sy y dS −y Dy yÎ1 1S −z −xD 2 1S −z −yD 2 dA

−y | 0 y | 1 | 2 0 ys1 1 1 1 4y 2 dy dx −y | 0 dx s2 y | 1 | 2 0 ys1 1 2y 2 dy

−s2 (1 | 4) 2 | 3s1 1 2y 2d3y2g0 2 −13s2 3  ■

If S is a piecewise-smooth surface, that is, a finite union of smooth surfaces S1, S2, . . . , Sn that intersect only along their boundaries, then the surface integral of f over S is defined by y Sy fsx, y, zd dS −y S1y fsx, y, zd dS 1 ∙∙∙1 y Sny fsx, y, zd dS

EXAMPLE 3 Evaluate yyS z dS, where S is the surface whose sides S1 are given by the cylinder x 2 1 y 2 −1, whose bottom S2 is the disk x 2 1 y 2 < 1 in the plane z −0, and whose top S3 is the part of the plane z −1 1 x that lies above S2. y

x z

FIGURE 2

SOLUTION The surface S is shown in Figure 3. (We have changed the usual position of the axes to get a better look at S.) For S1 we use and z as parameters (see Example 16.6.5) and write its parametric equations as

x −cos y −sin z −z where

0 < < 2 and 0 < z < 1 1 x −1 1 cos Therefore r 3 rz −Z i | j | k 2sin | cos | 0 0 0 1 Z −cos i 1 sin j and |r 3 rz| −scos 2 1 sin 2 −1 Thus the surface integral over S1 is y | S1y z dS −y | Dy z|r 3 rz|dA −y | 0 y | 2 | 11cos 0 z dz d −y 0 1 | 2 | 2s1 1 cos d2 d

−1 2 y | 0 f1 1 2 cos 1 1 | 2 | 2s1 1 cos 2 dg d −1 2f3 2 1 2 sin 1 1 4 sin 2 g0 2 −3 2

Since S2 lies in the plane z −0, we have y | S2y z dS −y | S2y 0 dS −0

The top surface S3 lies above the unit disk D and is part of the plane z −1 1 x. So, taking t sx, yd −1 1 x in Formula 4 and converting to polar coordinates, we have

y S3y z dS −y Dy s1 1 xdÎ1 1S −z −xD 2 1S −z −yD 2 dA

−y | 0 y | 2 | 1 0 s1 1 r cos ds1 1 1 1 0 r dr d

−s2 y | 0 y | 2 | 1 0 sr 1 r 2 cos d dr d −s2 y 0 (1 | 2 | 2 1 1 | 3 cos d d

−s2 F 2 1 sin 3 G 0 2 −s2

Therefore y | Sy z dS −y | S1y z dS 1 y | S2y z dS 1 y | S3y z dS

−3 2 1 0 1 s2 −(3 2 1 s2 ) ■ 0 S¡ (≈+¥=1)

S™ S£ (z=1+x)

x z

y

FIGURE 3

■ Oriented Surfaces To define surface integrals of vector fields, we need to rule out nonorientable surfaces such as the Möbius strip shown in Figure 4. [It is named after the German geometer August Möbius (1790–1868).] You can construct one for yourself by taking a long rectangular strip of paper, giving it a half-twist, and taping the short edges together as in Fig­ure 5. If an ant were to crawl along the Möbius strip starting at a point P, it would end up on the “other side” of the strip (that is, with its upper side pointing in the opposite direction). Then, if the ant continued to crawl in the same direction, it would end up back at the same point P without ever having crossed an edge. (If you have constructed a Möbius strip, try drawing a pencil line down the middle.) Therefore a Möbius strip really has only one side. You can graph the Möbius strip using the parametric equations in Exercise 16.6.32.

A B

D C

A B

C D

From now on we consider only orientable (two-sided) surfaces. We start with a surface S that has a tangent plane at every point sx, y, zd on S (except at any boundary point). There are two unit normal vectors n1 and n2 −2n1 at sx, y, zd. (See Figure 6.) If it is possible to choose a unit normal vector n at every such point sx, y, zd so that n varies con­tinuously over S, then S is called an oriented surface and the given choice of n provides S with an orientation. For any orientable surface, there are two possible orientations (see Figure 7). n n

n

n n n nn FIGURE 7 The two orientations of an orientable surface

For a surface z −tsx, yd given as the graph of t, we use Equation 3 to associate with the surface a natural orientation given by the unit normal vector

5 n − 2 −t −x i 2 −t −y j 1 k Î1 1S −t −xD 2 1S −t −yD 2

Since the k-component is positive, this gives the upward orientation of the surface. If S is a smooth orientable surface given in parametric form by a vector function rsu, vd, then it is automatically supplied with the orientation of the unit normal vector

6 n − ru 3 rv |ru 3 rv| FIGURE 4 A MÖbius strip P

FIGURE 5 Constructing a MÖbius strip

n¡

n™ 0

y z

x

FIGURE 6

and the opposite orientation is given by 2n. For instance, in Example 16.6.4 we found the parametric representation rs, d −a sin  cos i 1 a sin  sin j 1 a cos  k for the sphere x 2 1 y 2 1 z2 −a 2. Then in Example 16.6.10 we found that r 3 r −a 2 sin2 cos i 1 a 2 sin2 sin j 1 a 2 sin  cos  k

and |r 3 r | −a 2 sin  So the orientation induced by rs, d is defined by the unit normal vector

n − r 3 r |r 3 r | −sin  cos i 1 sin  sin j 1 cos  k −1 a rs, d Observe that n points in the same direction as the position vector, that is, outward from the sphere (see Figure 8). The opposite (inward) orientation would have been obtained (see Figure 9) if we had reversed the order of the parameters because r 3 r −2r 3 r .

0

y z

x y z

x

FIGURE 8 Positive orientation FIGURE 9 Negative orientation

For a closed surface, that is, a surface that is the boundary of a solid region E, the convention is that the positive orientation is the one for which the normal vectors point outward from E, and inward-pointing normals give the negative orientation (see Figures 8 and 9).

■ Surface Integrals of Vector Fields; Flux Suppose that S is an oriented surface with unit normal vector n, and imagine a fluid with density sx, y, zd and velocity field vsx, y, zd flowing through S. (Think of S as an imaginary surface that doesn’t impede the fluid flow, like a fishing net across a stream.) Then the rate of flow (mass per unit time) per unit area is given by the vector field v. (See Figure 10.)

0

y z

x n F=∏v

S Sij

0

y z

x S F=∏v

FIGURE 10 FIGURE 11

If we divide S into small patches Sij, as in Figure 11 (compare with Figure 1), then Sij is nearly planar and so we can approximate the mass of fluid per unit time crossing Sij in the direction of the normal n by the quantity

s v ndAsSijd

where , v, and n are evaluated at some point on Sij . (Recall that the component of the vector v in the direction of the unit vector n is v n.) By summing these quantities and taking the limit we get, according to Definition 1, the surface integral of the function v n over S:

7 y Sy v n dS −y Sy sx, y, zdvsx, y, zd nsx, y, zd dS and this is interpreted physically as the rate of flow through S. If we write F − v, then F is a vector field on R 3 and the integral given in Equation 7 becomes y Sy F n dS A surface integral of this form occurs frequently in physics, even when F is not v, and is called the surface integral (or flux integral) of F over S.

8

y | Sy F dS −y | Sy F n dS

This integral is also called the flux of F across S.

In words, Definition 8 says that the surface integral of a vector field over S is equal to the surface integral of its normal component over S (as previously defined). If S is given by a vector function rsu, vd, then n is given by Equation 6, and from Defi­ nition 8 and Equation 2 we have

y | Sy F dS −y | Sy F n dS −y | Sy F | ru 3 rv |ru 3 rv| dS

−y Dy FFsrsu, vdd ru 3 rv |ru 3 rv|G|ru 3 rv| dA where D is the parameter domain. Thus we have

9 y | Sy F dS −y | Dy F sru 3 rvd dA

Formula 9 assumes the orientation of S induced by ru 3 rv , as in Equation 6. For the opposite orientation, we multiply by 21. Compare Equation 9 to the similar expression for evaluating line inte­ grals of vector fields in Definition 16.2.13: yC F dr −y b a Fsrstdd r9std dt Definition If F is a continuous vector field defined on an oriented surface S with unit normal vector n, then the surface integral of F over S is

EXAMPLE 4 Find the flux of the vector field Fsx, y, zd −z i 1 y j 1 x k across the unit sphere x 2 1 y 2 1 z2 −1. SOLUTION As in Example 1, we use the parametric representation

rs, d −sin  cos i 1 sin  sin j 1 cos  k 0 <  < 0 < < 2

Then Fsrs, dd −cos  i 1 sin  sin j 1 sin  cos k

and, from Example 16.6.10,

r 3 r −sin2 cos i 1 sin2 sin j 1 sin  cos  k

(You can check that these vectors correspond to the outward orientation of the sphere.) Therefore

Fsrs, dd sr 3 r d −cos  sin2 cos 1 sin3 sin2 1 sin2 cos  cos

and, by Formula 9, the flux is y | Sy F dS −y | Dy F sr 3 r d dA −y | 0 y | 2 0 s2 sin2 cos  cos 1 sin3 sin2 d d d −2 y | 0 sin2 cos  d y | 0 cos d 1 y | 2 | 0 sin3 d y | 2 0 sin2 d

−0 1 y 0 sin3 d y 2 0 sin2 d Ssince y 2 0 cos d −0D −4 3

by the same calculation as in Example 1. ■

If, for instance, the vector field in Example 4 is a velocity field describing the flow of a fluid with density 1, then the answer, 4y3, represents the rate of flow through the unit sphere in units of mass per unit time. In the case of a surface S given by a graph z −tsx, yd, we can think of x and y as parameters and use Equation 3 to write F srx 3 ryd −sPi 1 Q j 1 Rkd S2 −t −x i 2 −t −y j 1 kD Thus Formula 9 becomes

10 y Sy F dS −y Dy S2P −t −x 2 Q −t −y 1 RD dA

This formula assumes the upward orientation of S; for a downward orientation we multiply by 21. Similar formulas can be worked out if S is given by y −hsx, zd or x −ksy, zd. (See Exercises 37 and 38.) Figure 12 shows the vector field F in Example 4 at points on the unit sphere.

y

x z

FIGURE 12

EXAMPLE 5 Evaluate yyS F dS, where Fsx, y, zd −y i 1 x j 1 z k and S is the boundary of the solid region E enclosed by the paraboloid z −1 2 x 2 2 y 2 and the plane z −0. SOLUTION S consists of a parabolic top surface S1 and a circular bottom surface S2. (See Figure 13.) Since S is a closed surface, we use the convention of positive (outward) orientation. This means that S1 is oriented upward and we can use Equation 10 with D being the projection of S1 onto the xy-plane, namely, the disk x 2 1 y 2 < 1. Since Psx, y, zd −y Qsx, y, zd −x Rsx, y, zd −z −1 2 x 2 2 y 2

on S1 and −t −x −22x −t −y −22y we have y S1y F dS −y Dy S2P −t −x 2 Q −t −y 1 RD dA −y Dy f2ys22xd 2 xs22yd 1 1 2 x 2 2 y 2g dA −y Dy s1 1 4xy 2 x 2 2 y 2d dA −y | 0 y | 2 | 1 0 s1 1 4r 2 cos sin 2 r 2d r dr d −y | 0 y | 2 | 1 0 sr 2 r 3 1 4r 3 cos sin d dr d −y | 0 (1 | 2 | 4 1 cos sin ) d −1 | 4s2d 1 0 − 2 The disk S2 is oriented downward, so its unit normal vector is n −2k and we have y | S2y F dS −y | S2y F s2kd dS −y | Dy s2zd dA −y | Dy 0 dA −0

since z −0 on S2. Finally, we compute, by definition, yyS F dS as the sum of the surface integrals of F over the pieces S1 and S2: y | Sy F dS −y | S1y F dS 1 y | S2y F dS − | 2 1 0 − 2  ■

Although we motivated the surface integral of a vector field using the example of fluid flow, this concept also arises in other physical situations. For instance, if E is an electric field (see Example 16.1.5), then the surface integral y Sy E dS is called the electric flux of E through the surface S. One of the important laws of electrostatics is Gauss’s Law, which says that the net charge enclosed by a closed surface S is

11 Q −«0 y Sy E dS S¡

y z

x S™

FIGURE 13

where «0 is a constant (called the permittivity of free space) that depends on the units used. (In the SI system, «0 < 8.8542 3 10212 C 2yNm2.) Therefore, if the vector field F in Example 4 represents an electric field, we can conclude that the charge enclosed by S is Q −4 3«0. Another application of surface integrals occurs in the study of heat flow. Suppose the temperature at a point sx, y, zd in a body is usx, y, zd. Then the heat flow is defined as the vector field F −2K =u where K is an experimentally determined constant called the conductivity of the substance. The rate of heat flow across the surface S in the body is then given by the surface integral y | Sy F dS −2K y | Sy =u dS

EXAMPLE 6 The temperature u in a metal ball is proportional to the square of the distance from the center of the ball. Find the rate of heat flow across a sphere S of radius a with center at the center of the ball.

SOLUTION Taking the center of the ball to be at the origin, we have usx, y, zd −Csx 2 1 y 2 1 z2d where C is the proportionality constant. Then the heat flow is Fsx, y, zd −2K =u −2KCs2x i 1 2y j 1 2z kd where K is the conductivity of the metal. Instead of using the usual parametrization of the sphere as in Example 4, we observe that the outward unit normal to the sphere x 2 1 y 2 1 z2 −a 2 at the point sx, y, zd is n −1 a sx i 1 y j 1 z kd

and so F n −2 2KC a sx 2 1 y 2 1 z2d

But on S we have x 2 1 y 2 1 z2 −a 2, so F n −22aKC. Therefore the rate of heat flow across S is

y | Sy F dS −y | Sy F n dS −22aKC y | Sy dS −22aKCAsSd −22aKCs4a 2d −28KCa 3 ■

16.7 Exercises

1. Let S be the surface of the box enclosed by the planes x −61, y −61, z −61. Approximate yyS cossx 1 2y 1 3zd dS by using a Riemann sum as in Definition 1, taking the patches Sij to be the squares that are the faces of the box S and the points Pij* to be the centers of the squares. 2. A surface S consists of the cylinder x 2 1 y 2 −1, 21 < z < 1, together with its top and bottom disks. Suppose you know that f is a continuous function with

f s61, 0, 0d −2 f s0, 61, 0d −3 f s0, 0, 61d −4

15. yyS x dS, S is the surface y −x 2 1 4z, 0 < x < 1, 0 < z < 1

z

x 1 0 y 1 y=≈+4z

16. yyS y 2 dS, S is the part of the sphere x 2 1 y 2 1 z 2 −1 that lies above the cone z −sx 2 1 y 2 17. yyS sx 2z 1 y 2zd dS, S is the hemisphere x 2 1 y 2 1 z2 −4, z > 0 18. yyS sx 1 y 1 zd dS, S is the part of the half-cylinder x 2 1 z 2 −1, z > 0, that lies between the planes y −0 and y −2 19. yyS xz dS, S is the boundary of the region enclosed by the cylinder y2 1 z2 −9 and the planes x −0 and x 1 y −5

z

x y 5 3 3 ¥+z@=9

x+y=5

20. yyS sx 2 1 y 2 1 z2d dS, S is the part of the cylinder x 2 1 y2 −9 between the planes z −0 and z −2, together with its top and bottom disks

21–32 Evaluate the surface integral yyS F dS for the given vector field F and the oriented surface S. In other words, find the flux of F across S. For closed surfaces, use the positive (outward) orientation. 21. Fsx, y, zd −ze xy i 2 3ze xy j 1 xy k, S is the parallelogram of Exercise 5 with upward orientation 22. Fsx, y, zd −z i 1 y j 1 x k, S is the helicoid of Exercise 7 with upward orientation 23. Fsx, y, zd −xy i 1 yz j 1 zx k, S is the part of the para­boloid z −4 2 x 2 2 y 2 that lies above the square 0 < x < 1, 0 < y < 1, and has upward orientation Estimate the value of yyS f sx, y, zd dS by using a Riemann sum, taking the patches Sij to be four quarter-cylinders and the top and bottom disks. 3. Let H be the hemisphere x 2 1 y 2 1 z2 −50, z > 0, and suppose f is a continuous function with f s3, 4, 5d −7, f s3, 24, 5d −8, f s23, 4, 5d −9, and f s23, 24, 5d −12. By dividing H into four patches, estimate the value of yyH f sx, y, zd dS. 4. Suppose that f sx, y, zd −t(sx 2 1 y 2 1 z 2 ), where t is a function of one variable such that ts2d −25. Evaluate yyS f sx, y, zd dS, where S is the sphere x 2 1 y 2 1 z2 −4. 5–20 Evaluate the surface integral. 5. yyS sx 1 y 1 zd dS, S is the parallelogram with parametric equations x −u 1 v, y −u 2 v, z −1 1 2u 1 v, 0 < u < 2, 0 < v < 1

y z

x 0 1

6. yyS xyz dS, S is the cone with parametric equations x −u cos v, y −u sin v, z −u, 0 < u < 1, 0 < v < y2 7. yyS y dS, S is the helicoid with vector equation rsu, vd −ku cos v, u sin v, vl, 0 < u < 1, 0 < v < 8. yyS sx 2 1 y 2d dS, S is the surface with vector equation rsu, vd −k2uv, u2 2 v2, u2 1 v2l, u 2 1 v2 < 1 9. yyS x 2yz dS, S is the part of the plane z −1 1 2x 1 3y that lies above the rectangle f0, 3g 3 f0, 2g 10. yyS xz dS, S is the part of the plane 2x 1 2y 1 z −4 that lies in the first octant 11. yyS x dS, S is the triangular region with vertices s1, 0, 0d, s0, 22, 0d, and s0, 0, 4d 12. yyS y dS, S is the surface z −2 3sx 3y2 1 y 3y2d, 0 < x < 1, 0 < y < 1 13. yyS z 2 dS, S is the part of the paraboloid x −y 2 1 z 2 given by 0 < x < 1 14. yyS y 2z 2 dS, S is the part of the cone y −sx 2 1 z 2 given by 0 < y < 5

24. Fsx, y, zd −2x i 2 y j 1 z 3 k, S is the part of the cone z −sx 2 1 y 2 between the planes z −1 and z −3 with downward orientation

x z

z=3

z=1

y 0 z=œ„„„„„„ ≈+¥

25. Fsx, y, zd −x i 1 y j 1 z 2 k, S is the sphere with radius 1 and center the origin 26. Fsx, y, zd −y i 2 x j 1 2z k, S is the hemisphere x 2 1 y 2 1 z 2 −4, z > 0, oriented downward 27. Fsx, y, zd −y j 2 z k, S consists of the paraboloid y −x 2 1 z2, 0 < y < 1, and the disk x 2 1 z2 < 1, y −1 28. Fsx, y, zd −yz i 1 zx j 1 xy k, S is the surface z −x sin y, 0 < x < 2, 0 < y < , with upward orientation 29. Fsx, y, zd −x i 1 2y j 1 3z k, S is the cube with vertices s61, 61, 61d 30. Fsx, y, zd −x i 1 y j 1 5 k, S is the boundary of the region enclosed by the cylinder x 2 1 z2 −1 and the planes y −0 and x 1 y −2 31. Fsx, y, zd −x 2 i 1 y 2 j 1 z2 k, S is the boundary of the solid half-cylinder 0 < z < s1 2 y 2 , 0 < x < 2 32. Fsx, y, zd −y i 1 sz 2 yd j 1 x k, S is the surface of the tetrahedron with vertices s0, 0, 0d, s1, 0, 0d, s0, 1, 0d, and s0, 0, 1d

33. Use a computer algebra system to evaluate yyS sx 2 1 y 2 1 z2d dS correct to four decimal places, where S is the surface z −xe y, 0 < x < 1, 0 < y < 1. 34. Use a computer algebra system to find the exact value of yyS xyz dS, where S is the surface z −x 2y 2, 0 < x < 1, 0 < y < 2. 35. Use a computer algebra system to find the value of yyS x 2y 2z2 dS correct to four decimal places, where S is the part of the paraboloid z −3 2 2x 2 2 y 2 that lies above the xy-plane. 36. Use a computer algebra system to find the flux of Fsx, y, zd −sinsxyzd i 1 x 2y j 1 z2e xy5 k across the part of the cylinder 4y 2 1 z2 −4 that lies above the xy-plane and between the planes x −22 and x −2 with upward orientation. Illustrate by graphing the cylinder and the vector field on the same screen. 37. Find a formula for yyS F dS similar to Formula 10 for the case where S is given by y −hsx, zd and n is the unit normal that points toward the left (when the axes are drawn in the usual way). 38. Find a formula for yyS F dS similar to Formula 10 for the case where S is given by x −ksy, zd and n is the unit normal that points forward (that is, toward the viewer when the axes are drawn in the usual way). 39. Find the center of mass of the hemisphere x 2 1 y 2 1 z2 −a 2, z > 0, if it has constant density. 40. Find the mass of a thin funnel in the shape of a cone z −sx 2 1 y 2 , 1 < z < 4, if its density function is sx, y, zd −10 2 z. 41. (a) Give an integral expression for the moment of inertia Iz about the z-axis of a thin sheet in the shape of a surface S if the density function is . (b) Find the moment of inertia about the z-axis of the funnel in Exercise 40. 42. Let S be the part of the sphere x 2 1 y2 1 z2 −25 that lies above the plane z −4. If S has constant density k, find (a) the center of mass and (b) the moment of inertia about the z-axis. 43. A fluid has density 870 kgym3 and flows with velocity v −z i 1 y 2 j 1 x 2 k, where x, y, and z are measured in meters and the components of v in meters per second. Find the rate of flow outward through the cylinder x 2 1 y 2 −4, 0 < z < 1. 44. Seawater has density 1025 kgym3 and flows in a velocity field v −y i 1 x j, where x, y, and z are measured in meters and the components of v in meters per second. Find the rate of flow outward through the hemisphere x 2 1 y 2 1 z 2 −9, z > 0. 45. Use Gauss’s Law to find the charge contained in the solid hemisphere x 2 1 y 2 1 z2 < a 2, z > 0, if the electric field is Esx, y, zd −x i 1 y j 1 2z k 46. Use Gauss’s Law to find the charge enclosed by the cube with vertices s61, 61, 61d if the electric field is Esx, y, zd −x i 1 y j 1 z k 47. The temperature at the point sx, y, zd in a substance with conductivity K −6.5 is usx, y, zd −2y 2 1 2z2. Find the rate of heat flow inward across the cylindrical surface y 2 1 z2 −6, 0 < x < 4. 48. The temperature at a point in a ball with conductivity K is inversely proportional to the distance from the center of the ball. Find the rate of heat flow across a sphere S of radius a with center at the center of the ball. 49. Let F be an inverse square field, that is, Fsrd −cry| r| 3 for some constant c, where r −x i 1 y j 1 z k. Show that the flux of F across a sphere S with center the origin is independent of the radius of S.
