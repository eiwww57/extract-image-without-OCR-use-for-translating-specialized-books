# 12.1 Three-Dimensional Coordinate Systems

Three-Dimensional Coordinate Systems

To locate a point in a plane, we need two numbers. We know that any point in the plane can be represented as an ordered pair sa, bd of real numbers, where a is the x-coordinate and b is the y-coordinate. For this reason, a plane is called two-dimensional. To locate a point in space, three numbers are required. We represent any point in space by an ordered triple sa, b, cd of real numbers.

■ 3D Space In order to represent points in space, we first choose a fixed point O (the origin) and three directed lines through O that are perpendicular to each other, called the coordinate axes and labeled the x-axis, y-axis, and z-axis. Usually we think of the x- and y-axes as being horizontal and the z-axis as being vertical, and we draw the orientation of the axes as in Figure 1. The direction of the z-axis is determined by the right-hand rule as illustrated in Figure 2: if you curl the fingers of your right hand around the z-axis in the direction of a 90° counterclockwise rotation from the positive x-axis to the positive y-axis, then your thumb points in the positive direction of the z-axis. The three coordinate axes determine the three coordinate planes illustrated in Figure 3(a). The xy-plane is the plane that contains the x- and y-axes; the yz-plane contains the y- and z-axes; the xz-plane contains the x- and z-axes. These three coordinate planes divide space into eight parts, called octants. The first octant, in the foreground, is determined by the positive axes.

(a) Coordinate planes y z

x yz

xy -plane xz

(b) z

O right wall left wall y x floor O -plane -plane

Because many people have some difficulty visualizing diagrams of three-dimensional figures, you may find it helpful to do the following [see Figure 3(b)]. Look at any bottom corner of a room and call the corner the origin. The wall on your left is in the xz-plane, the wall on your right is in the yz-plane, and the floor is in the xy-plane. The x-axis runs along the intersection of the floor and the left wall. The y-axis runs along the intersection of the floor and the right wall. The z-axis runs up from the floor toward the ceiling along the intersection of the two walls. You are situated in the first octant, and you can now imagine seven other rooms situated in the other seven octants (three on the same floor and four on the floor below), all connected by the common corner point O. Now if P is any point in space, let a be the (directed) distance from the yz-plane to P, let b be the distance from the xz-plane to P, and let c be the distance from the xy-plane to P. We represent the point P by the ordered triple sa, b, cd of real numbers and we call a, b, and c the coordinates of P; a is the x-coordinate, b is the y-coordinate, and c is the z-coordinate. Thus, to locate the point sa, b, cd, we can start at the origin O and move a units along the x-axis, then b units parallel to the y-axis, and then c units parallel to the z-axis as in Figure 4. 12.1

O z

y x FIGURE 1 Coordinate axes

x z

y

FIGURE 2 Right-hand rule

FIGURE 3

z

y x O

b a c P(a, b, c)

FIGURE 4

The point Psa, b, cd determines a rectangular box as in Figure 5. If we drop a perpendicular from P to the xy-plane, we get a point Q with coordinates sa, b, 0d called the projection of P onto the xy-plane. Similarly, Rs0, b, cd and Ssa, 0, cd are the projections of P onto the yz-plane and xz-plane, respectively. As numerical illustrations, the points s24, 3, 25d and s3, 22, 26d are plotted in Figure 6.

(3, _2, _6) y z

x 0

_6 3 _2 _5 y z

x 0

(_4, 3, _5) 3 _4 (0, 0, c) R(0, b, c) P(a, b, c)

(0, b, 0) z

y x 0 S(a, 0, c)

Q(a, b, 0) (a, 0, 0)

FIGURE 5 FIGURE 6

The Cartesian product R 3 R 3 R −hsx, y, zd | x, y, z [ Rj is the set of all ordered triples of real numbers and is denoted by R 3. We have given a one-to-one correspondence between points P in space and ordered triples sa, b, cd in R 3. It is called a threedimensional rectangular coordinate system. Notice that, in terms of coordinates, the first octant can be described as the set of points whose coordinates are all positive.

■ Surfaces and Solids In two-dimensional analytic geometry, the graph of an equation involving x and y is a curve in R 2. In three-dimensional analytic geometry, an equation in x, y, and z represents a surface in R 3.

EXAMPLE 1 What surface in R 3 is represented by each of the following equations? (a) z −3 (b) y −5 SOLUTION (a) The equation z −3 represents the set hsx, y, zd | z −3j, which is the set of all points in R 3 whose z-coordinate is 3 (x and y can each be any value). This is the horizontal plane that is parallel to the xy-plane and three units above it as in Figure 7(a).

(b) y=5, a plane in R# (a) z=3, a plane in R# y 0 z

x 5 0 z

y x 3

(b) The equation y −5 represents the set of all points in R 3 whose y-coordinate is 5. This is the vertical plane that is parallel to the xz-plane and five units to the right of it as in Figure 7(b). ■ FIGURE 7

NOTE When an equation is given, we must understand from the context whether it represents a curve in R 2 or a surface in R 3. For example, x −2 represents a plane in R 3, but of course x −2 can also represent a line in R 2 if we are dealing with two-dimensional analytic geometry. See Figure 8. In general, if k is a constant, then x −k represents a plane parallel to the yz-plane, y −k is a plane parallel to the xz-plane, and z −k is a plane parallel to the xy-plane. In Figure 5, the faces of the rectangular box are formed by the three coordinate planes x −0 (the yz-plane), y −0 (the xz-plane), and z −0 (the xy-plane), and the planes x −a, y −b, and z −c.

EXAMPLE 2 (a) Which points sx, y, zd satisfy the equations x 2 1 y 2 −1 and z −3 (b) What does the equation x 2 1 y 2 −1 represent as a surface in R 3? (c) What solid region in R 3 is represented by the inequalities x 2 1 y 2 < 1, 2 < z < 4?

SOLUTION (a) Because z −3, the points lie in the horizontal plane z −3 from Example 1(a). Because x 2 1 y 2 −1, the points lie on the circle with radius 1 and center on the z-axis. See Figure 9. (b) Given that x 2 1 y 2 −1, with no restriction on z, we see that the point sx, y, zd could lie on a circle in any horizontal plane z −k. So the surface x 2 1 y 2 −1 in R 3 consists of all possible horizontal circles x 2 1 y 2 −1, z −k, and is therefore the circular cylinder with radius 1 whose axis is the z-axis. See Figure 10. (c) Because x 2 1 y 2 < 1, any point sx, y, zd in the region must lie on or inside the circle of radius 1, centered on the z-axis, in a horizontal plane z −k. We are given that 2 < z < 4, so the given inequalities represent the portion of the solid circular cylinder of radius 1, with axis the z-axis, that lies on or between the planes z −2 and z −4. See Figure 11.

0 3 z

x y 0

x y z

x y z

(0, 0, 4)

0 (0, 0, 2)

FIGURE 9 The circle x 2 1 y 2 −1, z −3 FIGURE 10 The cylinder x 2 1 y 2 −1 FIGURE 11 The solid region x 2 1 y 2 < 1, 2 < z < 4 ■ (a) In R#, x=2 is a plane. 0 z

y x

(2, 0, 0)

0 y

2 x

(b) In R@, x=2 is a line. FIGURE 8

EXAMPLE 3 Describe and sketch the surface in R 3 represented by the equation y −x. SOLUTION The equation represents the set of all points in R 3 whose x- and y-coordinates are equal, that is, hsx, x, zd | x [ R, z [ Rj. This is a vertical plane that intersects the xy-plane in the line y −x, z −0. The portion of this plane that lies in the first octant is sketched in Figure 12. ■

■ Distance and Spheres The familiar formula for the distance between two points in a plane is easily extended to the following three-dimensional formula.

Distance Formula in Three Dimensions The distance |P1P2| between the points P1sx1, y1, z1d and P2sx2, y2, z2d is |P1P2| −ssx2 2 x1d2 1 sy2 2 y1d2 1 sz2 2 z1d2

To see why this formula is true, we construct a rectangular box as in Figure 13, where P1 and P2 are opposite vertices and the faces of the box are parallel to the coordinate planes. If Asx2, y1, z1d and Bsx2, y2, z1d are the vertices of the box indicated in the figure, then |P1A| −|x2 2 x1| |AB| −|y2 2 y1| |BP2| −|z2 2 z1| Because triangles P1BP2 and P1AB are both right-angled, two applications of the Pythago­ rean Theorem give |P1P2| | 2 −|P1B| | 2 1 |BP2| 2

and |P1B| | 2 −|P1A| | 2 1 |AB| 2

Combining these equations, we get

|P1P2| | 2 −|P1A| | 2 1 |AB| | 2 1 |BP2| 2

−|x2 2 x1| | 2 1 |y2 2 y1| | 2 1 |z2 2 z1| 2

−sx2 2 x1d2 1 sy2 2 y1d2 1 sz2 2 z1d2

Therefore |P1P2| −ssx2 2 x1d2 1 sy2 2 y1d2 1 sz2 2 z1d2 EXAMPLE 4 The distance from the point Ps2, 21, 7d to the point Qs1, 23, 5d is |PQ| −ss1 2 2d2 1 s23 1 1d2 1 s5 2 7d2 −s1 1 4 1 4 −3 ■

A sphere with radius r and center Csh, k, ld is defined as the set of all points Psx, y, zd whose distance from C is r. (See Figure 14.) Thus P is on the sphere if and only if |PC| −r, that is ssx 2 hd2 1 s y 2 kd2 1 sz 2 l d2 −r

Squaring both sides, we have the following result. 0 y z

x FIGURE 12 Part of the plane y −x

0 z

y x P¡(⁄, ›, z¡)

A( , ›, z¡) P™( , ﬁ, z™)

B( , ﬁ, z¡)

FIGURE 13

0 z

x y r P(x, y, z)

C(h, k, l)

FIGURE 14

Equation of a Sphere An equation of a sphere with center Csh, k, ld and radius r is sx 2 hd2 1 sy 2 kd2 1 sz 2 ld2 −r 2 In particular, if the center is the origin O, then an equation of the sphere is x 2 1 y 2 1 z2 −r 2

EXAMPLE 5 Find an equation of the sphere with center s3, 21, 6d that passes through the point s5, 2, 3d.

SOLUTION The radius r of the sphere is the distance between the points s3, 21, 6d and s5, 2, 3d:

r −ss5 2 3d2 1 f2 2 s21dg2 1 s3 2 6d2 −s22

Then an equation of the sphere is

sx 2 3d2 1 f y 2 s21dg 2 1 sz 2 6d2 −(s22 )2

or sx 2 3d2 1 s y 1 1d 2 1 sz 2 6d2 −22 ■

EXAMPLE 6 Show that x 2 1 y 2 1 z2 1 4x 2 6y 1 2z 1 6 −0 is the equation of a sphere, and find its center and radius.

SOLUTION We can rewrite the given equation in the form of an equation of a sphere if we complete squares:

sx 2 1 4x 1 4d 1 sy 2 2 6y 1 9d 1 sz2 1 2z 1 1d −26 1 4 1 9 1 1 sx 1 2d2 1 sy 2 3d2 1 sz 1 1d2 −8

Comparing this equation with the standard form, we see that it is the equation of a sphere with center s22, 3, 21d and radius s8 −2s2 . ■

EXAMPLE 7 What region in R 3 is represented by the following inequalities?

1 < x 2 1 y 2 1 z2 < 4 z < 0

SOLUTION The inequalities

1 < x 2 1 y 2 1 z2 < 4

can be rewritten as 1 < sx 2 1 y 2 1 z 2 < 2

so they represent the points sx, y, zd whose distance from the origin is at least 1 and at most 2. But we are also given that z < 0, so the points lie on or below the xy-plane. Thus the given inequalities represent the region that lies between (or on) the spheres x 2 1 y 2 1 z2 −1 and x 2 1 y 2 1 z2 −4 and beneath (or on) the xy-plane. It is sketched in Figure 15. ■ 0 1 2 z

y x

FIGURE 15

12.1 Exercises

1. Suppose you start at the origin, move along the x-axis a distance of 4 units in the positive direction, and then move downward a distance of 3 units. What are the coordinates of your position? 2. Sketch the points s1, 5, 3d, s0, 2, 23d, s23, 0, 2d, and s2, 22, 21d on a single set of coordinate axes. 3. Which of the points As24, 0, 21d, Bs3, 1, 25d, and Cs2, 4, 6d is closest to the yz-plane? Which point lies in the xz-plane? 4. What are the projections of the point (2, 3, 5) on the xy-, yz-, and xz-planes? Draw a rectangular box with the origin and s2, 3, 5d as opposite vertices and with its faces parallel to the coordinate planes. Label all vertices of the box. Find the length of the diagonal of the box. 5. What does the equation x −4 represent in R2 ? What does it represent in R3? Illustrate with sketches. 6. What does the equation y −3 represent in R3 ? What does z −5 represent? What does the pair of equations y −3, z −5 represent? In other words, describe the set of points sx, y, zd such that y −3 and z −5. Illustrate with a sketch. 7. Describe and sketch the surface in R3 represented by the equation x 1 y −2. 8. Describe and sketch the surface in R3 represented by the equation x 2 1 z 2 −9. 9–10 Find the distance between the given points. 9. s3, 5, 22d, s21, 1, 24d 10. s26, 23, 0d, s2, 4, 5d

11–12 Find the lengths of the sides of the triangle PQR. Is it a right triangle? Is it an isosceles triangle? 11. Ps3, 22, 23d, Qs7, 0, 1d, Rs1, 2, 1d 12. Ps2, 21, 0d, Qs4, 1, 1d, Rs4, 25, 4d

13. Determine whether the points lie on a straight line. (a) As2, 4, 2d, Bs3, 7, 22d, Cs1, 3, 3d (b) Ds0, 25, 5d, Es1, 22, 4d, Fs3, 4, 2d 14. Find the distance from s4, 22, 6d to each of the following. (a) The xy-plane (b) The yz-plane (c) The xz-plane (d) The x-axis (e) The y-axis (f ) The z-axis 15. Find an equation of the sphere with center s23, 2, 5d and radius 4. What is the intersection of this sphere with the yz-plane? 16. Find an equation of the sphere with center s2, 26, 4d and radius 5. Describe its intersection with each of the coordinate planes. 17. Find an equation of the sphere that passes through the point s4, 3, 21d and has center s3, 8, 1d. 18. Find an equation of the sphere that passes through the origin and whose center is s1, 2, 3d. 19–22 Show that the equation represents a sphere, and find its center and radius. 19. x 2 1 y 2 1 z 2 1 8x 2 2z −8 20. x 2 1 y 2 1 z 2 −6x 2 4y 2 10z 21. 2x 2 1 2y 2 1 2z 2 2 2x 1 4y 1 1 −0 22. 4x 2 1 4y 2 1 4z 2 −16x 2 6y 2 12

23. Midpoint Formula Prove that the midpoint of the line segment from P1sx1, y1, z1d to P2sx2, y2, z2d is S x1 1 x2 2 , y1 1 y2 2 , z1 1 z2 2 D 24. Use the Midpoint Formula in Exercise 23 to find the center of a sphere if one of its diameters has endpoints s5, 4, 3d and s1, 6, 29d. Then find an equation of the sphere. 25. Find an equation of the sphere with center s21, 4, 5d that just touches (at only one point) the (a) xy-plane, (b) yz-plane, and (c) xz-plane. 26. Which coordinate plane is closest to the point s7, 3, 8d? Find an equation of the sphere with center s7, 3, 8d that just touches (at one point) that coordinate plane. 27–42 Describe in words the region of R 3 represented by the equation(s) or inequalities. 27. z −22 28. x −3 29. y > 1 30. x , 4 31. 21 < x < 2 32. z −y 33. x 2 1 y 2 −4, z −21 34. x 2 1 y 2 −4 35. y2 1 z2 < 25 36. x2 1 z2 < 25, 0 < y < 2 37. x 2 1 y 2 1 z 2 −4 38. x 2 1 y 2 1 z 2 < 4 39. 1 < x 2 1 y 2 1 z 2 < 5 40. 1 < x 2 1 y 2 < 5 41. 0 < x < 3, 0 < y < 3, 0 < z < 3 42. x 2 1 y 2 1 z 2 . 2z

43–46 Write inequalities to describe the region. 43. The region between the yz-plane and the vertical plane x −5 44. The solid cylinder that lies on or below the plane z −8 and on or above the disk in the xy-plane with center the origin and radius 2 45. The region consisting of all points between (but not on) the spheres of radius r and R centered at the origin, where r , R
