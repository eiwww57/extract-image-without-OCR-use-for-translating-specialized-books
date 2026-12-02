# 16.9 The Divergence Theorem

under the influence of the force field Fsx, y, zd −z 2 i 1 2xy j 1 4y 2 k Find the work done. 22. Evaluate yC sy 1 sin xd dx 1 sz2 1 cos yd dy 1 x 3 dz where C is the curve rstd −ksin t, cos t, sin 2tl, 0 < t < 2. [Hint: Observe that C lies on the surface z −2xy.] 23. If S is a sphere and F satisfies the hypotheses of Stokes’ Theorem, show that yyS curl F dS −0. 24. Suppose S and C satisfy the hypotheses of Stokes’ Theorem and f, t have continuous second-order partial derivatives. Use Exercises 26 and 28 in Section 16.5 to show the following. (a) yC s f =td dr −yyS s=f 3 =td dS (b) yC s f =f d dr −0 (c) yC s f =t 1 t=f d dr −0 18. Fsx, y, zd −22yz i 1 y j 1 3x k, S is the part of the paraboloid z −5 2 x 2 2 y 2 that lies above the plane z −1, oriented upward

19. Fsx, y, zd −y i 1 z j 1 x k, S is the hemisphere x 2 1 y 2 1 z 2 −1, y > 0, oriented in the direction of the positive y-axis

20. Let C be a simple closed smooth curve that lies in the plane x 1 y 1 z −1. Show that the line integral

yC z dx 2 2x dy 1 3y dz depends only on the area of the region enclosed by C and not on the shape of C or its location in the plane.

21. A particle moves along line segments from the origin to the points s1, 0, 0d, s1, 2, 1d, s0, 2, 1d, and back to the origin

The Divergence Theorem

In Section 16.5 we rewrote Green’s Theorem in a vector version as yC F n ds −y Dy div Fsx, yd dA where C is the positively oriented boundary curve of the plane region D. If we were seeking to extend this theorem to vector fields on R 3, we might make the guess that

1 y | Sy F n dS −y y | Ey div Fsx, y, zd dV where S is the boundary surface of the solid region E. It turns out that Equation 1 is true, under appropriate hypotheses, and is called the Divergence Theorem. Notice its similarity to Green’s Theorem and Stokes’ Theorem in that it relates the integral of a derivative of a function (div F in this case) over a region to the integral of the original function F over the boundary of the region. At this stage you may wish to review the various types of regions over which we were able to evaluate triple integrals in Section 15.6. We state and prove the Diver­gence Theorem for regions E that are simultaneously of types 1, 2, and 3 and we call such regions simple solid regions. (For instance, regions bounded by ellipsoids or rectangular boxes are simple solid regions.) The boundary of E is a closed surface, and we use the convention, introduced in Section 16.7, that the positive orientation is outward; that is, the unit normal vector n is directed outward from E.

The Divergence Theorem Let E be a simple solid region and let S be the boundary surface of E, given with positive (outward) orientation. Let F be a vector field whose component functions have continuous partial derivatives on an open region that contains E. Then y | Sy F dS −y y | Ey div F dV The Divergence Theorem is some­ times called Gauss’s Theorem after the great German mathe­matician Karl Friedrich Gauss (1777–1855), who discovered this theorem during his investigation of electrostatics. In Eastern Europe the Divergence Theo­ rem is known as Ostrogradsky’s Theorem after the Russian mathe­ matician Mikhail Ostrogradsky (1801–1862), who published this result in 1826. 16.9

Thus the Divergence Theorem states that, under the given conditions, the flux of F across the boundary surface of E is equal to the triple integral of the divergence of F over E.

PROOF Let F −P i 1 Q j 1 R k. Then div F −−P | −x 1 −Q | −y 1 −R −z

so y y | Ey div F dV −y y | Ey −P | −x dV 1 y y | Ey −Q | −y dV 1 y y | Ey −R −z dV

If n is the unit outward normal of S, then the surface integral on the left side of the Divergence Theorem is

y | Sy F dS −y | Sy F n dS −y Sy sP i 1 Q j 1 R kd n dS −y | Sy P i n dS 1 y | Sy Q j n dS 1 y | Sy R k n dS

Therefore, to prove the Divergence Theorem, it suffices to prove the following three equations:

2 y | Sy P i n dS − y y | Ey −P −x dV

3 y | Sy Q j n dS −y y | Ey −Q −y dV

4 y | Sy R k n dS −y y | Ey −R −z dV

To prove Equation 4 we use the fact that E is a type 1 region: E −hsx, y, zd | sx, yd [ D, u1sx, yd < z < u2sx, ydj where D is the projection of E onto the xy-plane. By Equation 15.6.6, we have

y y | Ey −R | −z dV −y Dy Fy u2sx, yd u1sx, yd −R −z sx, y, zd dzG dA and therefore, by the Fundamental Theorem of Calculus,

5 y y | Ey −R | −z dV −y Dy fR(x, y, u2sx, yd) 2 R(x, y, u1sx, yd)g dA The boundary surface S consists of three pieces: the bottom surface S1, the top surface S2, and possibly a vertical surface S3, which lies above the boundary curve of D. (See Figure 1. It might happen that S3 doesn’t appear, as in the case of a sphere.) Notice that on S3 we have k n −0, because k is vertical and n is horizontal, and so

y | S3y R k n dS −y | S3y 0 dS −0 0

D E S£ S™ {z=u™(x, y)}

S¡ {z=u¡(x, y)}

y z

x

FIGURE 1

Thus, regardless of whether there is a vertical surface, we can write

6 y | Sy R k n dS −y | S1y R k n dS 1 y | S2y R k n dS

The equation of S2 is z −u2sx, yd, sx, yd [ D, and the outward normal n points upward, so from Equation 16.7.10 (with F replaced by R k) we have

y | S2y R k n dS −y | Dy Rsx, y, u2sx, ydd dA

On S1 we have z −u1sx, yd, but here the outward normal n points downward, so we multiply by 21: y | S1y R k n dS −2y | Dy Rsx, y, u1sx, ydd dA

Therefore Equation 6 gives

y Sy R k n dS −y Dy fRsx, y, u2sx, ydd 2 Rsx, y, u1sx, yddg dA Comparison with Equation 5 shows that

y | Sy R k n dS −y y | Ey −R −z dV

Equations 2 and 3 are proved in a similar manner using the expressions for E as a type 2 or type 3 region, respectively. ■

EXAMPLE 1 Find the flux of the vector field Fsx, y, zd −z i 1 y j 1 x k over the unit sphere x 2 1 y 2 1 z2 −1. SOLUTION First we compute the divergence of F:

div F −− | −x szd 1 − | −y syd 1 − −z sxd −1 The unit sphere S is the boundary of the unit ball B given by x 2 1 y 2 1 z2 < 1. Thus the Divergence Theorem gives the flux as

y | Sy F dS −y y | By div F dV −y y | By 1 dV −VsBd −4 | 3s1d3 −4 3  ■

EXAMPLE 2 Evaluate yyS F dS, where Fsx, y, zd −xy i 1 (y 2 1 e xz2) j 1 sinsxyd k and S is the surface of the region E bounded by the parabolic cylinder z −1 2 x 2 and the planes z −0, y −0, and y 1 z −2. (See Figure 2.) SOLUTION It would be extremely difficult to evaluate the given surface integral directly. (We would have to evaluate four surface integrals corresponding to the four pieces of S.) Furthermore, the divergence of F is much less complicated than F itself:

div F −− | −x sxyd 1 − | −y (y 2 1 e xz2) 1 − −z ssin xyd −y 1 2y −3y Notice that the method of proof of the Divergence Theorem is very similar to that of Green’s Theorem.

The solution in Example 1 should be compared with the solution in Exam­ple 16.7.4.

0

(1, 0, 0) (0, 2, 0) y=2-z

z=1-≈ y z

(0, 0, 1)

x

FIGURE 2

Therefore we use the Divergence Theorem to transform the given surface integral into a triple integral. The easiest way to evaluate the triple integral is to express E as a type 3 region: E −hsx, y, zd | 21 < x < 1, 0 < z < 1 2 x 2, 0 < y < 2 2 zj Then we have

y | Sy F dS −y y | Ey div F dV −y y | Ey 3y dV

−3 y | 21 y | 1 | 12x 2 0 y 22z 0 y dy dz dx −3 y | 21 y | 1 | 12x2 0 s2 2 zd2 2 dz dx

−3 | 2 y | 1 21 F2 s2 2 zd3 3 G 0 12x2 dx −21 2 y | 21 fsx 2 1 1d3 2 8g dx | 1

−2y 1 0 sx 6 1 3x 4 1 3x 2 2 7d dx −184 35  ■

Although we have proved the Divergence Theorem only for simple solid regions, it can be proved for regions that are finite unions of simple solid regions. (The procedure is sim­ilar to the one we used in Section 16.4 to extend Green’s Theorem.) For example, let’s consider the region E that lies between the closed surfaces S1 and S2, where S1 lies inside S2. Let n1 and n2 be outward normals of S1 and S2. Then the boundary surface of E is S −S1 ø S2 and its normal n is given by n −2n1 on S1 and n −n2 on S2. (See Figure 3.) Applying the Divergence Theorem to S, we get

7 y y | Ey div F dV −y | Sy F dS −y | Sy F n dS

−y | S1y F s2n1d dS 1 y | S2y F n2 dS

−2y | S1y F dS 1 y | S2y F dS

EXAMPLE 3 In Example 16.1.5 we considered the electric field

Esxd −«Q |x| 3 x

where the electric charge Q is located at the origin and x −kx, y, zl is a position vector. Use the Divergence Theorem to show that the electric flux of E through any closed surface S that encloses the origin is

y Sy E dS −4«Q

SOLUTION The difficulty is that we don’t have an explicit equation for S because it is any closed surface enclosing the origin. Let S1 be a sphere centered at the origin with n¡

S¡ _n¡ n™

FIGURE 3

radius a, where a is chosen to be small enough so that S1 is contained within S. Let E be the region that lies between S1 and S. Then Equation 7 gives

8 y y | Ey div E dV −2y | S1y E dS 1 y | Sy E dS

You can verify that div E −0. (See Exercise 25.) Therefore from (8) we have

y | Sy E dS −y | S1y E dS

The point of this calculation is that we can compute the surface integral over S1 because S1 is a sphere. The normal vector at x is xy|x|. Therefore E n −«Q |x| 3 x S x |x|D −«Q |x| 4 x x −«Q |x| 2 −«Q a 2

since the equation of S1 is |x| −a. Thus we have y | Sy E dS −y | S1y E n dS −«Q | a 2 y | S1y dS −«Q | a 2 AsS1d −«Q | a 2 4a 2 −4«Q

This shows that the electric flux of E is 4«Q through any closed surface S that contains the origin. [This is a special case of Gauss’s Law (Equation 16.7.11) for a single charge. The relationship between « and «0 is « −1ys4«0d.] ■

Another application of the Divergence Theorem occurs in fluid flow. Let vsx, y, zd be the velocity field of a fluid with constant density . Then F − v is the rate of flow per unit area. If P0sx0, y0, z0d is a point in the fluid and Ba is a ball with center P0 and very small radius a, then div FsPd < div FsP0d for all points P in Ba since div F is continuous. We approximate the flux over the boundary sphere Sa as follows:

y | Say F dS −y y | Bay div F dV < y y Bay div FsP0d dV −div FsP0dVsBad

This approximation becomes better as a l 0 and suggests that

9 | div FsP0d −lim | a l 0 VsBad y | 1 | Say F dS

Equation 9 says that div FsP0d is the net rate of outward flux per unit volume at P0. (This is the reason for the name divergence.) If div FsPd . 0, the net flow is outward near P and P is called a source. If div FsPd , 0, the net flow is inward near P and P is called a sink. For the vector field in Figure 4, it appears that the vectors that end near P1 are shorter than the vectors that start near P1. Thus the net flow is outward near P1, so div FsP1d . 0 and P1 is a source. Near P2, on the other hand, the incoming arrows are longer than the outgoing arrows. Here the net flow is inward, so div FsP2d , 0 and P2 is a sink. We can use the formula for F to confirm this impression. Since F −x 2 i 1 y 2 j, we have div F −2x 1 2y, which is positive when y . 2x. So the points above the line y −2x are sources and those below are sinks. P¡

P™ y

x

FIGURE 4 The vector field F −x2 i 1 y2 j

16.9 Exercises

1–4 Verify that the Divergence Theorem is true for the vector field F on the region E. 1. Fsx, y, zd −3x i 1 xy j 1 2xz k, E is the cube bounded by the planes x −0, x −1, y −0, y −1, z −0, and z −1

2. Fsx, y, zd −y 2z 3 i 1 2yz j 1 4z 2 k, E is the solid enclosed by the paraboloid z −x 2 1 y 2 and the plane z −9

3. Fsx, y, zd −kz, y, xl, E is the solid ball x 2 1 y 2 1 z 2 < 16

4. Fsx, y, zd −kx 2, 2y, zl, E is the solid cylinder y 2 1 z2 < 9, 0 < x < 2

5–17 Use the Divergence Theorem to calculate the surface integral yyS F dS; that is, calculate the flux of F across S. 5. Fsx, y, zd −xyez i 1 xy 2z3 j 2 yez k, S is the surface of the box bounded by the coordinate planes and the planes x −3, y −2, and z −1

6. Fsx, y, zd −x 2yz i 1 xy 2z j 1 xyz2 k, S is the surface of the box enclosed by the planes x −0, x −a, y −0, y −b, z −0, and z −c, where a, b, and c are positive numbers

7. Fsx, y, zd −3xy 2 i 1 xe z j 1 z3 k, S is the surface of the solid bounded by the cylinder y 2 1 z2 −1 and the planes x −21 and x −2

8. Fsx, y, zd −sx 3 1 y 3d i 1 sy 3 1 z3d j 1 sz3 1 x 3d k, S is the sphere with center the origin and radius 2

9. Fsx, y, zd −xe y i 1 sz 2 e yd j 2 xy k, S is the ellipsoid x 2 1 2y 2 1 3z 2 −4

10. Fsx, y, zd −e y tan z i 1 x 2y j 1 e x cos y k, S is the surface of the solid that lies above the xy-plane and below the surface z −2 2 x 2 y 3, 21 < x < 1, 21 < y < 1

11. Fsx, y, zd −s2x 3 1 y 3d i 1 sy 3 1 z 3d j 1 3y 2z k, S is the surface of the solid bounded by the paraboloid z −1 2 x 2 2 y 2 and the xy-plane

12. Fsx, y, zd −sxy 1 2xzd i 1 sx 2 1 y 2d j 1 sxy 2 z 2d k, S is the surface of the solid bounded by the cylinder x 2 1 y 2 −4 and the planes z −y 2 2 and z −0 13. Fsx, y, zd −x 2z i 1 xz 3 j 1 y lnsx 1 1d k, S is the surface of the solid bounded by the planes x 1 2z −4, y −3, x −0, y −0, and z −0

x y z

x+2z=4 y=3

14. Fsx, y, zd −sxy 2 z 2d i 1 x 3 sz j 1 sxy 1 z 2d k, S is the surface of the solid bounded by the cylinder x −y 2 and the planes x 1 z −1 and z −0

z

x y x=¥ x+z=1

15. Fsx, y, zd −z i 1 y j 1 zx k, S is the surface of the tetrahedron enclosed by the coordinate planes and the plane

a 1 y | x | b 1 z c −1

where a, b, and c are positive numbers

z

(0, 0, c)

(0, b, 0)

(a, 0, 0) x 0 y + + =1 x a y b z c

16. F −| r| 2 r, where r −x i 1 y j 1 z k, S is the sphere with radius R and center the origin

25. Verify that div E −0 for the electric field Esxd −«Q | x| 3 x.

26. ­Use the Divergence Theorem to evaluate y Sy s2x 1 2y 1 z 2d dS where S is the sphere x 2 1 y 2 1 z2 −1. 27–32 Prove each identity, assuming that S and E satisfy the conditions of the Divergence Theorem and the scalar functions and components of the vector fields have continuous secondorder partial derivatives. 27. y Sy a n dS −0, where a is a constant vector 28. VsEd −1 3 y Sy F dS, where Fsx, y, zd −x i 1 y j 1 z k 29. y | Sy curl F dS −0 | 30. y | Sy Dn f dS −y y | Ey = 2f dV 31. y Sy s f =td n dS −y y Ey s f = 2t 1 =f =td dV 32. y Sy s f =t 2 t=f d n dS −y y Ey s f = 2t 2 t= 2f d dV

33. Suppose S and E satisfy the conditions of the Divergence Theorem and f is a scalar function with continuous partial derivatives. Prove that y | Sy f n dS −y y | Ey =f dV These surface and triple integrals of vector functions are vectors defined by integrating each component function. [Hint: Start by applying the Divergence Theorem to F −f c, where c is an arbitrary constant vector.] 34. A solid occupies a region E with surface S and is immersed in a liquid with constant density . We set up a coordinate system so that the xy-plane coincides with the surface of the liquid, and positive values of z are measured downward into the liquid. Then the pressure at depth z is p − tz, where t is the acceleration due to gravity (see Section 8.3). The total buoyant force on the solid due to the pressure distribution is given by the surface integral F −2y Sy pn dS where n is the outer unit normal. Use the result of Exer­ cise 33 to show that F −2Wk, where W is the weight of the liquid displaced by the solid. (Note that F is directed upward because z is directed downward.) The result is Archimedes’ Principle: the buoyant force on an object equals the weight of the dis­placed liquid. 17. F −| r| r, where r −x i 1 y j 1 z k, S consists of the hemisphere z −s1 2 x 2 2 y 2 and the disk x 2 1 y 2 < 1 in the xy-plane

18. Plot the vector field Fsx, y, zd −sin x cos2y i 1 sin3y cos4z j 1 sin5z cos6x k in the cube cut from the first octant by the planes x −y2, y −y2, and z −y2. Then use a computer algebra system to compute the flux across the surface of the cube. 19. Use the Divergence Theorem to evaluate yyS F dS, where Fsx, y, zd −z2x i 1 (1 3 y 3 1 tan21z) j 1 sx 2z 1 y 2d k and S is the top half of the sphere x 2 1 y 2 1 z2 −1. [Hint: Note that S is not a closed surface. First compute integrals over S1 and S2, where S1 is the disk x 2 1 y 2 < 1, oriented downward, and S2 −S ø S1.] 20. Let Fsx, y, zd −z tan21sy 2d i 1 z3 lnsx 2 1 1d j 1 z k. Find the flux of F across the part of the paraboloid x 2 1 y 2 1 z −2 that lies above the plane z −1 and is oriented upward. 21. A vector field F is shown. Use the interpretation of divergence derived in this section to determine whether the points P1 and P2 are sources or sinks. 2

_2 _2 2 P¡

P™

22. (a) Are the points P1 and P2 sources or sinks for the vector field F shown in the figure? Give an explanation based solely on the picture. (b) Given that Fsx, yd −kx, y 2l, use the definition of divergence to verify your answer to part (a). 2

_2 _2 2 P¡

P™

23–24 Plot the vector field and guess where div F . 0 and where div F , 0. Then calculate div F to check your guess. 23. Fsx, yd −kxy, x 1 y 2l 24. Fsx, yd −kx 2, y 2l ;
