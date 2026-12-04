# 6.2 Volumes

1. (a) Show that the Gini index G is twice the area between the Lorenz curve and the line y −x, that is, G −2 y 1 0 fx 2 Lsxdg dx

(b) What is the value of G for a perfectly egalitarian society (everybody has the same income)? What is the value of G for a perfectly totalitarian society (a single person receives all the income)?

2. The following table (derived from data supplied by the US Census Bureau) shows values of the Lorenz function for income distribution in the United States for the year 2016.

x | 0.0 | 0.2 | 0.4 | 0.6 | 0.8 | 1.0

Lsxd | 0.000 | 0.031 | 0.114 | 0.256 | 0.485 | 1.000

(a) What percentage of the total US income was received by the richest 20% of the population in 2016? (b) Use a calculator or computer to fit a quadratic function to the data in the table. Graph the data points and the quadratic function. Is the quadratic model a reasonable fit? (c) Use the quadratic model for the Lorenz function to estimate the Gini index for the United States in 2016.

3. The following table gives values for the Lorenz function in the years 1980, 1990, 2000, and 2010. Use the method of Problem 2 to estimate the Gini index for the United States for those years and compare with your answer to Problem 2(c). Do you notice a trend?

x | 0.0 | 0.2 | 0.4 | 0.6 | 0.8 | 1.0

1980 | 0.000 | 0.042 | 0.144 | 0.312 | 0.559 | 1.000

1990 | 0.000 | 0.038 | 0.134 | 0.293 | 0.533 | 1.000

2000 | 0.000 | 0.036 | 0.125 | 0.273 | 0.503 | 1.000

2010 | 0.000 | 0.033 | 0.118 | 0.264 | 0.498 | 1.000

4. A power model often provides a more accurate fit than a quadratic model for a Lorenz function. Use a calculator or computer to fit a power function s y −ax kd to the data in Problem 2 and use it to estimate the Gini index for the United States in 2016. Compare with your answer to parts (b) and (c) of Problem 2.

Volumes

In trying to find the volume of a solid we face the same type of problem as in finding areas. We have an intuitive idea of what volume means, but we must make this idea precise by using calculus to give an exact definition of volume. ■ Definition of Volume We start with a simple type of solid called a cylinder (or, more precisely, a right cylin­ der). As illustrated in Figure 1(a), a cylinder is bounded by a plane region B1, called the 6.2

base, and a congruent region B2 in a parallel plane. The cylinder consists of all points on line segments that are perpendicular to the base and join B1 to B2. If the area of the base is A and the height of the cylinder (the distance from B1 to B2) is h, then the volume V of the cylinder is defined as V −Ah

In particular, if the base is a circle with radius r, then the cylinder is a circular cylinder with volume V −r 2h [see Figure 1(b)], and if the base is a rectangle with length l and width w, then the cylinder is a rectangular box (also called a rectangular parallelepiped ) with volume V −lwh [see Figure 1(c)].

(a) Cylinder V=Ah h B¡ B™

(b) Circular cylinder V=πr@h h

r

(c) Rectangular box V=lwh h

l w

For a solid S that isn’t a cylinder we first “cut” S into pieces and approximate each piece by a cylinder. We estimate the volume of S by adding the volumes of the cylinders. We arrive at the exact volume of S through a limiting process in which the number of pieces becomes large. We start by intersecting S with a plane and obtaining a plane region that is called a cross-section of S. Let Asxd be the area of the cross-section of S in a plane Px perpendicular to the x-axis and passing through the point x, where a < x < b. (See Figure 2. Think of slicing S with a knife through x and computing the area of this slice.) The crosssectional area Asxd will vary as x increases from a to b.

y

0 | a | x | b | x S

A(a) A(x) Px

A(b)

Let’s divide S into n “slabs” of equal width Dx by using the planes Px1 , Px2 , . . . to slice the solid. (Think of slicing a loaf of bread.) If we choose sample points xi* in fxi21, xig, FIGURE 1

FIGURE 2

we can approximate the ith slab Si (the part of S that lies between the planes Pxi21 and Pxi ) by a cylinder with base area Asxi*d and “height” Dx. (See Figure 3.)

xi-1 xi y

0 | x*i | x Îx

S

a b y

0 | a=x¸ | ⁄ | x™ | ‹ | x¢ | x∞ | xß | x¶=b | x

The volume of this cylinder is Asxi*d Dx, so an approximation to our intuitive conception of the volume of the ith slab Si is

VsSid < Asxi*d Dx

Adding the volumes of these slabs, we get an approximation to the total volume (that is, what we think of intuitively as the volume):

V < o n

i−1 Asxi*d Dx

This approximation appears to become better and better as n l `. (Think of the slices as becoming thinner and thinner.) Therefore we define the volume as the limit of these sums as n l `. But we recognize the limit of Riemann sums as a definite integral and so we have the following definition.

Definition of Volume Let S be a solid that lies between x −a and x −b. If the cross-sectional area of S in the plane Px , through x and perpendicular to the x-axis, is Asxd, where A is a continuous function, then the volume of S is

V −lim n l ` o n

i−1 Asxi *d Dx −y b a Asxd dx It can be proved that this definition is independent of how S is situated with respect to the x-axis. In other words, no matter how we slice S with parallel planes, we always get the same answer for V.

When we use the volume formula V −y b a Asxd dx , it is important to remember that Asxd is the area of a moving cross-section obtained by slicing through x perpendicular to the x-axis. Notice that, for a cylinder, the cross-sectional area is constant: Asxd −A for all x. So our definition of volume gives V −y b a A dx −Asb 2 ad; this agrees with the formula V −Ah.

EXAMPLE 1 Show that the volume of a sphere of radius r is V −4 3 r 3. SOLUTION If we place the sphere so that its center is at the origin, then the plane Px intersects the sphere in a circle whose radius (from the Pythagorean Theorem) is FIGURE 3

y −sr 2 2 x 2 . (See Figure 4.) So the cross-sectional area is Asxd −y 2 −sr 2 2 x 2d Using the definition of volume with a −2r and b −r, we have V −y | 2r Asxd dx −y | r | 2r sr 2 2 x 2d dx | r −2 y r 0 sr 2 2 x 2d dx (The integrand is even.) −2Fr 2x 2 x 3 3G 0 r −2Sr 3 2 r 3 3D −4 3 r 3 n

Figure 5 illustrates the definition of volume when the solid is a sphere with radius r −1. From the result of Example 1, we know that the volume of the sphere is 4 3, which is approximately 4.18879. Here the slabs are circular cylinders, or disks, and the three parts of Figure 5 show the geometric interpretations of the Riemann sums

o n

i−1 Asxid Dx −o n

i−1 s12 2 x i 2d Dx

when n −5, 10, and 20 if we choose the sample points x i* to be the midpoints xi. Notice that as we increase the number of approximating cylinders, the corresponding Riemann sums become closer to the true volume.

(a) Using 5 disks, VÅ4.2726 (b) Using 10 disks, VÅ4.2097 (c) Using 20 disks, VÅ4.1940 FIGURE 5 Approximating the volume of a sphere with radius 1

■ Volumes of Solids of Revolution If we revolve a region about a line, we obtain a solid of revolution. In the following examples we see that for such a solid, cross-sections perpendicular to the axis of rotation are circular.

EXAMPLE 2 Find the volume of the solid obtained by rotating about the x-axis the region under the curve y −sx from 0 to 1. Illustrate the definition of volume by sketching a typical approximating cylinder.

SOLUTION The region is shown in Figure 6(a) on the following page. If we rotate about the x-axis, we get the solid shown in Figure 6(b). When we slice through the point x, we get a disk with radius sx . The area of this cross-section is Asxd −(sx | ) | 2 −x j radius FIGURE 4 y

0 _r x r r y

x

and the volume of the approximating cylinder (a disk with thickness Dx) is Asxd Dx −x Dx The solid lies between x −0 and x −1, so its volume is

V −y | 0 Asxd dx −y | 1 | 0 x dx − x 2 | 1 2G 0 1 − 2

(a) x 0 x y y=œ„x

1 œ„x

(b) Îx 0 x y

1

 n

EXAMPLE 3 Find the volume of the solid obtained by rotating the region bounded by y −x 3, y −8, and x −0 about the y-axis. SOLUTION The region is shown in Figure 7(a) and the resulting solid is shown in Fig­ure 7(b). Because the region is rotated about the y-axis, it makes sense to slice the solid perpendicular to the y-axis (obtaining circular cross-sections) and therefore to integrate with respect to y. If we slice at height y, we get a circular disk with radius x, where x −s 3 y . So the area of a cross-section through y is Asyd −sxd 2 −(s 3 y )2 −y 2y3 j j radius radius

y=8

x=0 y=˛ or

(a) 0 (x, y) Îy

(b) x y

0 x y

8

x=œ„y 3 x x=œ„y 3 Did we get a reasonable answer in Example 2? As a check on our work, let’s replace the given region by a square with base f0, 1g and height 1. If we rotate this square, we get a cylinder with radius 1, height 1, and volume 12 1 −. We computed that the given solid has half this volume. That seems about right.

FIGURE 6

FIGURE 7

and the volume of the approximating cylinder pictured in Figure 7(b) is

Asyd Dy −y 2y3 Dy

Since the solid lies between y −0 and y −8, its volume is

V −y | 0 Asyd dy −y | 8 | 0 y 2y3 dy −f3 | 8 | 5 y 5y3g0 | 8 −96 5 n

In the following examples we see that some solids of revolution have a hollow core surrounding the axis of revolution.

EXAMPLE 4 The region 5 enclosed by the curves y −x and y −x 2 is rotated about the x-axis. Find the volume of the resulting solid. SOLUTION The curves y −x and y −x 2 intersect at the points s0, 0d and s1, 1d. The region between them, the solid of rotation, and a cross-section perpendicular to the x-axis are shown in Figure 8. A cross-section in the plane Px has the shape of a washer (an annular ring) with inner radius x 2 and outer radius x [see Figure 8(c)], so we find the cross-sectional area by subtracting the area of the inner circle from the area of the outer circle:

Asxd −sxd2 2 sx 2d2 −sx 2 2 x 4d j j outer inner radius radius

Therefore we have V −y | 0 Asxd dx −y | 1 | 0 sx 2 2 x 4d dx | 1 −F x 3 3 2 x 5 5G 0 1 −2 15

(1, 1)

y=≈ y=x

(a) | (b) | (c) x ≈ A(x)

x y

(0, 0) x y

0

 n

The next example shows that when a solid of revolution is created by rotating about an axis other than a coordinate axis, we must determine the radii of cross-sections carefully. FIGURE 8

EXAMPLE 5 Find the volume of the solid obtained by rotating the region in Example 4 about the line y −2. SOLUTION The solid and a cross-section are shown in Figure 9. Again the crosssection is a washer, but this time the inner radius is 2 2 x and the outer radius is 2 2 x 2.

0 y=2 y=2 4

2

x 1 x y=≈ y=x y

x x 2-≈

≈ 2-x

x

The cross-sectional area is Asxd −s2 2 x 2d2 2 s2 2 xd2 J J outer inner radius radius

and so the volume of S is

V −y 1 0 Asxd dx − y 1 0 fs2 2 x 2d2 2 s2 2 xd2g dx − y | 0 sx 4 2 5x 2 1 4xd dx | 1 −F x 5 | 5 2 5 x 3 | 3 1 4 x 2 2G 0 1 −8 15  n

NOTE In general, we calculate the volume of a solid of revo­lution by using the basic defining formula V −y b a Asxd dx or V −y d c Asyd dy and we find the cross-sectional area Asxd or Asyd in one of the following ways: ● If the cross-section is a disk (as in Examples 1–3), we find the radius of the disk (in terms of x or y) and use A −sradiusd2 FIGURE 9

● If the cross-section is a washer (as in Examples 4 and 5), we find the inner radius rin and outer radius rout from a sketch (as in Figures 8, 9, and 10) and compute the area of the washer by subtracting the area of the inner disk from the area of the outer disk: A −souter radiusd2 2 sinner radiusd2

rin rout

The next example gives a further illustration of the procedure.

EXAMPLE 6 Find the volume of the solid obtained by rotating the region in Example 4 about the line x −21. SOLUTION Figure 11 shows a horizontal cross-section. It is a washer with inner radius 1 1 y and outer radius 1 1 sy , so the cross-sectional area is

Asyd −souter radiusd2 2 sinner radiusd2 −(1 1 sy )2 2 s1 1 yd2 The volume is

V −y | 0 Asyd dy − y | 1 | 1 0 f(1 1 sy )2 2 s1 1 yd2g dy

− y 1 0 (2sy 2 y 2 y 2) dy −F 4y 3y2 3 2 y 2 2 2 y 3 3G 0 1 − 2

x=_1 y y

x 0 x=œ„y y

x=y y

1 y 1+y 1+œ„

 n FIGURE 10

FIGURE 11

■ Finding Volume Using Cross-Sectional Area We now find the volumes of solids that are not solids of revolution but whose crosssections have areas that are readily computable.

EXAMPLE 7 Figure 12 shows a solid with a circular base of radius 1. Parallel crosssections perpendicular to the base are equilateral triangles. Find the volume of the solid. SOLUTION Let’s take the circle to be x 2 1 y 2 −1. The solid, its base, and a typical cross-section at a distance x from the origin are shown in Figure 13.

A B(x, y) y=œ„„„„„„ 1-≈

(b) Its base x y

0 y

x

y y 60° 60° B A C

œ„3y

(c) A cross-section (a) The solid 0

A x 1 _1 x y C

Since B lies on the circle, we have y −s1 2 x 2 and so the base of the triangle ABC is |AB| −2y −2s1 2 x 2 . Since the triangle is equilateral, we see from Figure 13(c) that its height is s3 y −s3s1 2 x 2 . The cross-sectional area is therefore

Asxd −1 2 2s1 2 x 2 s3s1 2 x 2 −s3 s1 2 x 2d

and the volume of the solid is V −y | 21 Asxd dx −y | 1 | 1 21 s3 s1 2 x 2d dx

−2 y 1 0 s3 s1 2 x 2d dx −2s3Fx 2 x 3 3G 0 1 −4s3 3  n

EXAMPLE 8 Find the volume of a pyramid whose base is a square with side L and whose height is h.

SOLUTION We place the origin O at the vertex of the pyramid and the x-axis along its central axis as in Figure 14. Any plane Px that passes through x and is perpendicular to

O x | h | s | L O P

x y

x y

x h

FIGURE 14 FIGURE 15 FIGURE 12 Computer-generated picture of the solid in Example 7 y

x

FIGURE 13

the x-axis intersects the pyramid in a square with side of length s, say. We can express s in terms of x by observing from the similar triangles in Figure 15 that

h −sy2 | x | Ly2 −s L

and so s −Lxyh. [Another method is to observe that the line OP has slope Lys2hd and so its equation is y −Lxys2hd.] Therefore the cross-sectional area is

Asxd −s 2 −L2 h 2 x 2

The pyramid lies between x −0 and x −h, so its volume is

V −y | 0 Asxd dx −y | h | 0 L2 | h | h 2 x 2 dx −L2 h 2 x 3 3G 0 h −L2h 3  n

NOTE We didn’t need to place the vertex of the pyramid at the origin in Example 8; we did so merely to make the equations simple. If, instead, we had placed the center of the base at the origin and the vertex on the positive y-axis, as in Figure 16, you can verify that we would have obtained the integral

V −y | 0 L2 | h | h 2 sh 2 yd2 dy −L2h 3

EXAMPLE 9 A wedge is cut out of a circular cylinder of radius 4 by two planes. One plane is perpendicular to the axis of the cylinder. The other intersects the first at an angle of 30° along a diameter of the cylinder. Find the volume of the wedge.

SOLUTION If we place the x-axis along the diameter where the planes meet, then the base of the solid is a semicircle with equation y −s16 2 x 2 , 24 < x < 4. A cross-section perpendicular to the x-axis at a distance x from the origin is a triangle ABC, as shown in Figure 17, whose base is y −s16 2 x 2 and whose height is |BC| −y tan 308 −s16 2 x 2 ys3. So the cross-sectional area is

Asxd −1 2s16 2 x 2 1 s3 s16 2 x 2

−16 2 x 2 2s3 and the volume is

V −y | 24 Asxd dx −y | 4 | 24 16 2 x 2 | 4 2s3 dx

− 1 s3 y 4 0 s16 2 x 2d dx − 1 s3F16x 2 x 3 3G 0 4 −128 3s3

For another method see Exercise 77. n h

x y

FIGURE 16

y=œ„„„„„„ 16-≈

x y A B C

4

A B C

y 30°

FIGURE 17

6.2 Exercises

1–4 A solid is obtained by revolving the shaded region about the specified line. (a) Sketch the solid and a typical disk or washer. (b) Set up an integral for the volume of the solid. (c) Evaluate the integral to find the volume of the solid. 1. About the x-axis 2. About the x-axis

x y

3 0 y=≈+5

5

x y

0 (4, 2)

y=œ„x

1 2 y= x

3. About the y-axis 4. About the y-axis

0 x y

y=9

y=˛+1 1 x y (4, 2) (1, 2)

(2, 1) y=2/x y=x/2 0

5–10 Set up, but do not evaluate, an integral for the volume of the solid obtained by rotating the region bounded by the given curves about the specified line. 5. y −ln x, y −0, x −3; about the x-axis 6. x −s5 2 y , y −0, x −0; about the y-axis 7. 8y −x 2, y −sx ; about the y-axis 8. y −sx 2 2d2, y −x 1 10; about the x-axis 9. y −sin x, y −0, 0 < x < ; about y −22 10. y −sx , y −0, x −4; about x −6

11–28 Find the volume of the solid obtained by rotating the region bounded by the given curves about the specified line. Sketch the region, the solid, and a typical disk or washer. 11. y −x 1 1, y −0, x −0, x −2; about the x-axis 12. y −1yx, y −0, x −1, x −4; about the x-axis 13. y −sx 2 1 , y −0, x −5; about the x-axis 14. y −e x, y −0, x −21, x −1; about the x-axis 15. x −2sy , x −0, y −9; about the y-axis 16. 2x −y2, x −0, y −4; about the y-axis 17. y −x 2, y −2x; about the y-axis 18. y −6 2 x 2, y −2; about the x-axis 19. y −x 3, y −sx ; about the x-axis 20. x −2 2 y2, x −y4; about the y-axis 21. y −x 2, x −y 2; about y −1 22. y −x3, y −1, x −2; about y −23 23. y −1 1 sec x, y −3; about y −1 24. y −sin x, y −cos x, 0 < x < y4; about y −21 25. y −x 3, y −0, x −1; about x −2 26. xy −1, ­y −0, x −1, x −2; about x −21 27. x −y 2, x −1 2 y 2; about x −3 28. y −x, y −0, x −2, x −4; about x −1

29–40 Refer to the figure and find the volume generated by rotating the given region about the specified line.

O x y B(1, 1)

A(1, 0) C(0, 1) T™

T¡ T£ y=œ„x $ y=x

29. 51 about OA 30. 51 about OC 31. 51 about AB 32. 51 about BC 33. 52 about OA 34. 52 about OC 35. 52 about AB 36. 52 about BC 37. 53 about OA 38. 53 about OC 39. 53 about AB 40. 53 about BC

41–44 Set up an integral for the volume of the solid obtained by rotating the region bounded by the given curves about the specified line. Then use a calculator or computer to evaluate the integral correct to five decimal places. 41. y −e2x 2, y −0, x −21, x −1 (a) About the x-axis (b) About y −21 42. y −0, y −cos2x, 2y2 < x < y2 (a) About the x-axis (b) About y −1 43. x 2 1 4y 2 −4 (a) About y −2 (b) About x −2

are listed in the table. Use the Midpoint Rule with n −5 to estimate the volume of the log.

x (m) | A sm2d | x (m) | A sm2d

0 | 0.68 | 6 | 0.53 1 | 0.65 | 7 | 0.55 2 | 0.64 | 8 | 0.52 3 | 0.61 | 9 | 0.50 4 | 0.58 | 10 | 0.48 5 0.59

57. (a) If the region shown in the figure is rotated about the x-axis to form a solid, use the Midpoint Rule with n −4 to estimate the volume of the solid.

0 4 4

2 | 6 | 8 | 10 2 y

x

(b) Estimate the volume if the region is rotated about the y-axis. Again use the Midpoint Rule with n −4. 58. (a) A model for the shape of a bird’s egg is obtained by rotating about the x-axis the region under the graph of f sxd −sax 3 1 bx 2 1 cx 1 dds1 2 x 2 Use a computer algebra system to find the volume of such an egg. (b) For a red-throated loon, a −20.06, b −0.04, c −0.1, and d −0.54. Graph f and find the volume of an egg of this species.

59–74 Find the volume of the described solid S. 59. A right circular cone with height h and base radius r 60. A frustum of a right circular cone with height h, lower base radius R, and top radius r

h r

61. A cap of a sphere with radius r and height h

r h 44. y −x 2, x 2 1 y 2 −1, y > 0 (a) About the x-axis (b) About the y-axis

45–46 Use a graph to find approximate x-coordinates of the points of intersection of the given curves. Then use a calculator or computer to find (approxi­mately) the volume of the solid obtained by rotating about the x-axis the region bounded by these curves. 45. y −lnsx 6 1 2d, y −s3 2 x 3 46. y −1 1 xe2x3, y −arctan x 2

47–48 Use a computer algebra system to find the exact volume of the solid obtained by rotating the region bounded by the given curves about the specified line. 47. y −sin2x, y −0, 0 < x < ; about y −21 48. y −x, y −xe12sxy2d; about y −3

49–54 Each integral represents the volume of a solid of revolution. Describe the solid.

49. y y2 0 sin2x dx 50. y ln 2 0 e 2x dx

51. y | 0 sx 4 2 x 6d dx | 1 | 52. y | 1 21 s1 2 y 2d2 dy

53. y 4 0 y dy 54. y | 1 f32 2 (3 2 sx ) | 4 | 2g dx

55. A CAT scan produces equally spaced cross-sectional views n

s s, i me

Suttha Burawonk / Shutterstock.com

56. A log 10 m long is cut at 1-meter intervals and its cross-­ sectional areas A (at a distance x from the end of the log)

62. A frustum of a pyramid with square base of side b, square top of side a, and height h a

b

What happens if a −b? What happens if a −0? 63. A pyramid with height h and rectangular base with dimensions b and 2b 64. A pyramid with height h and base an equilateral triangle with side a (a tetrahedron)

a

a a

65. A tetrahedron with three mutually perpendicular faces and three mutually perpendicular edges with lengths 3 cm, 4 cm, and 5 cm 66. The base of S is a circular disk with radius r. Parallel crosssections perpendicular to the base are squares.

67. The base of S is an elliptical region with boundary curve 9x 2 1 4y 2 −36. Cross-sections perpendicular to the x-axis are isosceles right triangles with hypotenuse in the base. 68. The base of S is the triangular region with vertices s0, 0d, s1, 0d, and s0, 1d. Cross-sections perpendicular to the y-axis are equilateral triangles. 69. The base of S is the same base as in Exercise 68, but crosssections perpendicular to the x-axis are squares. 70. The base of S is the region enclosed by the parabola y −1 2 x 2 and the x-axis. Cross-sections perpendicular to the y-axis are squares. 71. The base of S is the same base as in Exercise 70, but crosssections perpendicular to the x-axis are isosceles triangles with height equal to the base. 72. The base of S is the region enclosed by y −2 2 x 2 and the x-axis. Cross-sections perpendicular to the y-axis are quarter-circles.

y x y=2-≈

73. The solid S is bounded by circles that are perpendicular to the x-axis, intersect the x-axis, and have centers on the parabola y −1 2s1 2 x 2d, 21 < x < 1.

x y

x y

74. Cross-sections of the solid S in planes perpendicular to the x-axis are circles with diameters extending from the curve y −1 2sx to the curve y −sx for 0 < x < 4.

x y

0 4 2 y=œ„x

1 2 y= œ„x

75. (a) Set up an integral for the volume of a solid torus (the donut-shaped solid shown in the figure) with radii r and R. (b) By interpreting the integral as an area, find the volume of the torus.

r R

water is poured into the bowl to a depth of h centimeters. Find the volume of water in the bowl. 83. A hole of radius r is bored through the middle of a cylinder of radius R . r at right angles to the axis of the cylinder. Set up, but do not evaluate, an integral for the volume that is cut out. 84. A hole of radius r is bored through the center of a sphere of radius R . r. Find the volume of the remaining portion of the sphere. 85. Some of the pioneers of calculus, such as Kepler and Newton, were inspired by the problem of finding the volumes of wine barrels. (Kepler published a book Stereometria doliorum in 1615 devoted to methods for finding the volumes of barrels.) They often approximated the shape of the sides by parabolas. (a) A barrel with height h and maximum radius R is constructed by rotating about the x-axis the parabola y −R 2 cx 2, 2hy2 < x < hy2, where c is a positive constant. Show that the radius of each end of the barrel is r −R 2 d, where d −ch 2y4. (b) Show that the volume enclosed by the barrel is

V −1 | 3h(2R2 1 r 2 2 2 | 5d 2)

86. Suppose that a region 5 has area A and lies above the x-axis. When 5 is rotated about the x-axis, it sweeps out a solid with volume V1. When 5 is rotated about the line y −2k (where k is a positive number), it sweeps out a solid with volume V2. Express V2 in terms of V1, k, and A. 87. A dilation of the plane with scaling factor c is a transformation that maps the point sx, yd to the point scx, cyd. Applying a dilation to a region in the plane produces a geometrically similar shape. A manufacturer wants to produce a 5-liter (5000 cm3 ) terra-cotta pot whose shape is geometrically similar to the solid obtained by rotating the region 51 shown in the figure about the y-axis. (a) Find the volume V1 of the pot obtained by rotating the region 51. (b) Show that applying a dilation with scaling factor c transforms the region 51 into the region 52. (c) Show that the volume V2 of the pot obtained by rotating the region 52 is c 3V1. (d) Find the scaling factor c that produces a 5-liter pot.

0 | x (cm) | x (cm) y=8

y=˛

y=1

0 y=8c

y=˛/c@ y=c y (cm) y (cm)

T™ T¡ 76. The base of a solid S is a circular disk with radius r. Parallel cross-sections perpendicular to the base are isosceles triangles with height h and unequal side in the base. (a) Set up an integral for the volume of S. (b) By interpreting the integral as an area, find the volume of S.

77. Solve Example 9 taking cross-sections to be parallel to the line of intersection of the two planes.

78–79 Cavalieri’s Principle Cavalieri’s Principle states that if a family of parallel planes gives equal cross-sectional areas for two solids S1 and S2, then the volumes of S1 and S2 are equal. 78. (a) Prove Cavalieri’s Principle. (b) Use Cavalieri’s Principle to find the volume of the oblique cylinder shown in the figure.

h

r

79. Use Cavalieri’s Principle to show that the volume of a solid hemisphere of radius r is equal to the volume of a cylinder of radius r and height r with a cone removed, as shown in the figure.

U U U

80. Find the volume common to two circular cylinders, each with radius r, if the axes of the cylinders intersect at right angles.

81. Find the volume common to two spheres, each with radius r, if the center of each sphere lies on the surface of the other sphere.

82. A bowl is shaped like a hemisphere with diameter 30 cm. A heavy ball with diameter 10 cm is placed in the bowl and
