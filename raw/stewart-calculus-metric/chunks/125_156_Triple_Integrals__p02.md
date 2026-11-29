# 15.6 Triple Integrals

If the density is constant, the center of mass of the solid is called the centroid of E. The moments of inertia about the three coordinate axes are 16 Ix −y y Ey sy 2 1 z2d sx, y, zd dV Iy −y y Ey sx 2 1 z2d sx, y, zd dV Iz −y y Eysx 2 1 y 2d sx, y, zd dV As in Section 15.4, the total electric charge on a solid object occupying a region E and having charge density sx, y, zd is Q −y y Ey sx, y, zd dV If we have three continuous random variables X, Y, and Z, their joint density function is a function of three variables such that the probability that sX, Y, Zd lies in E is PssX, Y, Zd [ Ed −y y Ey f sx, y, zd dV In particular, Psa < X < b, c < Y < d, r < Z < sd −y b a y c y s r f sx, y, zd dz dy dx The joint density function satisfies f sx, y, zd > 0 y ` 2` y ` 2` y ` 2` f sx, y, zd dz dy dx −1 EXAMPLE 6 Find the center of mass of a solid of constant density that is bounded by the parabolic cylinder x −y2 and the planes x −z, z −0, and x −1. SOLUTION The solid E and its projection onto the xy-plane are shown in Figure 19. The lower and upper surfaces of E are the planes z −0 and z −x, so we describe E as a type 1 region: E −5sx, y, zd | 21 < y < 1, y2 < x < 1, 0 < z < x6 Then, if the density is sx, y, zd −, the mass is m −y y Ey  dV −y 21 y y2 y 0  dz dx dy − y 21 y y2 x dx dy − y 21 F x 2 2G x−1 x−y2 dy − 2 y 21 s1 2 y 4d dy − y 0 s1 2 y 4d dy −Fy 2 y 5 5G −4 E z=x z y y x=1 x=¥ FIGURE 19

# CHAPTER 15    Multiple Integrals

Because of the symmetry of E and  about the xz-plane, we can immediately say that Mxz −0 and therefore y −0. The other moments are Myz −y y Ey x dV −y 21 y y2 y 0 x dz dx dy − y 21 y y2 x 2 dx dy − y F x 3 3G x−y2 x−1 dy −2 3 y 0 s1 2 y 6d dy −2 3 Fy 2 y 7 7G −4 Mxy −y y Ey z dV −y 21 y y2 y 0 z dz dx dy − y y y2 F z2 2G z−0 z−x dx dy − 2 y 21 y y2 x 2 dx dy − 3 y 0 s1 2 y 6d dy −2 Therefore the center of mass is

s x, y, zd −S Myz m , Mxz m , Mxy m D −(5 7, 0, 5 14) ■ 15.6 Exercises 1. Evaluate the integral in Example 1, integrating first with respect to y, then z, and then x. 2. Evaluate the integral yyy E sxy 1 z 2d dV, where E −5sx, y, zd | 0 < x < 2, 0 < y < 1, 0 < z < 36 using three different orders of integration. 3–8 Evaluate the iterated integral. 3. y 0 y z2 0 y y2z s2x 2 yd dx dy dz 4. y 0 y 2y y y x1y 6xy dz dx dy 5. y 1 y 2z 0 y ln x 0 xe2y dy dx dz 6. y y2 0 y 2x 0 y x1z cossx 2 2y 1 zd dy dz dx 7. y 1 y 21y z 2y z y dx dz dy 8. y 0 y 0 y 22x22y2 xye z dz dy dx 9–12 (a) Express the triple integral yyyE f sx, y, zd dV as an iterated integral for the given function f and solid region E. (b) Evaluate the iterated integral. 9. f sx, y, zd −x 10. f sx, y, zd −xy

z y E z=1-≈ y+z=2 E y=x z=4-¥ z y

SECTION 15.6 Triple Integrals 25. The solid enclosed by the cylinder y −x 2 and the planes z −0 and y 1 z −1 26. The solid enclosed by the cylinder x 2 1 z 2 −4 and the planes y −21 and y 1 z −4 27. (a) Express the volume of the wedge in the first octant that is cut from the cylinder y 2 1 z2 −1 by the planes y −x and x −1 as a triple integral.

(b) Use either the Table of Integrals (on Reference Pages 6 –10) or a computer algebra system to find the exact value of the triple integral in part (a). 28–30 Midpoint Rule for Triple Integrals In the Midpoint Rule for triple integrals we use a triple Riemann sum to approximate a triple integral over a box B, where f sx, y, zd is evaluated at the center sxi, yj, zkd of the box Bijk . Use the Midpoint Rule to estimate the value of the integral. Divide B into eight sub-boxes of equal size. 28. yyyB sx 2 1 y 2 1 z 2 dV, where

B −hsx, y, zd | 0 < x < 4, 0 < y < 4, 0 < z < 4j 29. yyyB cossxyzd dV, where

B −hsx, y, zd | 0 < x < 1, 0 < y < 1, 0 < z < 1j 30. yyyB sx e xyz dV, where

B −hsx, y, zd | 0 < x < 4, 0 < y < 1, 0 < z < 2j 31–32 Sketch the solid whose volume is given by the iterated integral. 31. y 0 y 12x y 222z dy dz dx 32. y 0 y 22y y 42y2 dx dz dy 33–36 Express the integral yyyE f sx, y, zd dV as an iterated integral in six different ways, where E is the solid bounded by the given surfaces. 33. y −4 2 x 2 2 4z2, y −0 34. y 2 1 z2 −9, x −22, x −2 35. y −x 2, z −0, y 1 2z −4 36. x −2, y −2, z −0, x 1 y 2 2z −2 11. f sx, y, zd −x 1 y 12. f sx, y, zd −2

x=œy E x+z=2 z y E z=4-x z=4+x z=4-¥ z y 13–22 Evaluate the triple integral. 13. yyyE y dV, where

E −hsx, y, zd | 0 < x < 3, 0 < y < x, x 2 y < z < x 1 yj 14. yyy E e zyy dV, where

E −5sx, y, zd | 0 < y < 1, y < x < 1, 0 < z < xy6 15. yyyE s1yx3d dV, where

E −5sx, y, zd | 0 < y < 1, 0 < z < y 2, 1 < x < z 1 16 16. yyyE sin y dV, where E lies below the plane z −x and above the triangular region with vertices s0, 0, 0d, s, 0, 0d, and s0, , 0d 17. yyyE 6xy dV, where E lies under the plane z −1 1 x 1 y and above the region in the xy-plane bounded by the curves y −sx , y −0, and x −1 18. yyyE sx 2 yd dV, where E is enclosed by the surfaces z −x 2 2 1, z −1 2 x 2, y −0, and y −2 19. yyy T y 2 dV, where T is the solid tetrahedron with vertices s0, 0, 0d, s2, 0, 0d, s0, 2, 0d, and s0, 0, 2d 20. yyyT xz dV, where T is the solid tetrahedron with vertices s0, 0, 0d, s1, 0, 1d, s0, 1, 1d, and s0, 0, 1d 21. yyyE x dV, where E is bounded by the paraboloid x −4y2 1 4z2 and the plane x −4 22. yyyE z dV, where E is bounded by the cylinder y 2 1 z2 −9 and the planes x −0, y −3x, and z −0 in the first octant 23–26 Use a triple integral to find the volume of the given solid. 23. The tetrahedron enclosed by the coordinate planes and the plane 2x 1 y 1 z −4 24. The solid enclosed by the paraboloids y −x 2 1 z 2 and y −8 2 x 2 2 z 2

# CHAPTER 15    Multiple Integrals

37. The figure shows the region of integration for the integral y 0 y sx y 12y f sx, y, zd dz dy dx

Rewrite this integral as an equivalent iterated integral in the five other orders. z y z=1-y y=œ„x 38. The figure shows the region of integration for the integral y 0 y 12x2 y 12x f sx, y, zd dy dz dx

Rewrite this integral as an equivalent iterated integral in the five other orders. z=1-≈ y=1-x y z 39–40 Write five other iterated integrals that are equal to the given iterated integral. 39. y 0 y y y y 0 f sx, y, zd dz dx dy 40. y 0 y y y z 0 f sx, y, zd dx dz dy 41–42 Evaluate the triple integral using only geometric interpretation and symmetry. 41. yyyC s4 1 5x 2yz 2d dV, where C is the cylindrical region

x 2 1 y 2 < 4, 22 < z < 2 42. yyyB sz 3 1 sin y 1 3d dV, where B is the unit ball

x 2 1 y 2 1 z 2 < 1 43–46 Find the mass and center of mass of the solid E with the given density function . 43. E lies above the xy-plane and below the paraboloid z −1 2 x 2 2 y 2; sx, y, zd −3 44. E is bounded by the parabolic cylinder z −1 2 y 2 and the planes x 1 z −1, x −0, and z −0; sx, y, zd −4 45. E is the cube given by 0 < x < a, 0 < y < a, 0 < z < a; sx, y, zd −x 2 1 y 2 1 z2 46. E is the tetrahedron bounded by the planes x −0, y −0, z −0, x 1 y 1 z −1; sx, y, zd −y 47–50 Assume that the solid has constant density k. 47. Find the moments of inertia for a cube with side length L if one vertex is located at the origin and three edges lie along the coordinate axes. 48. Find the moments of inertia for a rectangular brick with dimensions a, b, and c and mass M if the center of the brick is situated at the origin and the edges are parallel to the coordinate axes. 49. Find the moment of inertia about the z-axis of the solid cylinder x 2 1 y 2 < a 2, 0 < z < h. 50. Find the moment of inertia about the z-axis of the solid cone sx 2 1 y 2 < z < h. 51–52 Set up, but do not evaluate, integral expressions for (a) the mass, (b) the center of mass, and (c) the moment of inertia about the z-axis. 51. The solid of Exercise 25; sx, y, zd −sx 2 1 y 2 52. The hemisphere x 2 1 y 2 1 z2 < 1, z > 0;

sx, y, zd −sx 2 1 y 2 1 z 2 53. Let E be the solid in the first octant bounded by the cylinder x 2 1 y 2 −1 and the planes y −z, x −0, and z −0 with the density function sx, y, zd −1 1 x 1 y 1 z. Use a computer algebra system to find the exact values of the following quantities for E.

(a) The mass

(b) The center of mass

(c) The moment of inertia about the z-axis 54. If E is the solid of Exercise 22 with density function sx, y, zd −x 2 1 y 2, find the following quantities, correct to three decimal places.

(a) The mass

(b) The center of mass

(c) The moment of inertia about the z-axis 55. The joint density function for random variables X, Y, and Z is f sx, y, zd −Cxyz if 0 < x < 2, 0 < y < 2, 0 < z < 2, and f sx, y, zd −0 otherwise.

(a) Find the value of the constant C.

(b) Find PsX < 1, Y < 1, Z < 1d.

(c) Find PsX 1 Y 1 Z < 1d.
