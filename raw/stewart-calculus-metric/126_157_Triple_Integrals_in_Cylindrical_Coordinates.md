# 15.7 Triple Integrals in Cylindrical Coordinates

57. Find the average value of the function f sx, y, zd −xyz over the cube with side length L that lies in the first octant with one vertex at the origin and edges parallel to the coordinate axes. 58. Find the average height of the points in the solid hemisphere x 2 1 y 2 1 z 2 < 1, z > 0.

59. (a) Find the region E for which the triple integral

y y Ey s1 2 x 2 2 2y 2 2 3z 2d dV is a maximum. (b) Use a computer algebra system to calculate the exact maximum value of the triple integral in part (a). 56. Suppose X, Y, and Z are random variables with joint density function f sx, y, zd −Ce2s0.5x10.2y10.1zd if x > 0, y > 0, z > 0, and f sx, y, zd −0 otherwise. (a) Find the value of the constant C. (b) Find PsX < 1, Y < 1d. (c) Find PsX < 1, Y < 1, Z < 1d.

57–58 Average Value The average value of a function f sx, y, zd over a solid region E is defined to be

favg − VsEd y y | 1 | Ey fsx, y, zd dV

where VsEd is the volume of E. For instance, if  is a density function, then avg is the average density of E.

Triple Integrals in Cylindrical Coordinates

In plane geometry the polar coordinate system is used to give a convenient description of certain curves and regions. (See Section 10.3.) Figure 1 enables us to recall the connection between polar and Cartesian coordinates. If the point P has Cartesian coordinates sx, yd and polar coordinates sr, d, then, from the figure, x −r cos y −r sin r 2 −x 2 1 y 2 tan −y x

In three dimensions there is a coordinate system, called cylindrical coordinates, that is similar to polar coordinates and gives convenient descriptions of some commonly 15.7

O y

x ¨ x y r P(r, ¨)=P(x, y)

FIGURE 1 In this project we find formulas for the volume enclosed by a hypersphere in n-dimensional space. The hypersphere in Rn of radius r centered at the origin has equation

x1 | 2 1 x2 | 2 1 x3 | 2 1 ∙∙∙1 xn 2 −r 2 Let Vnsrd denote the volume enclosed by this hypersphere. A hypersphere in R2 is a circle and in R3, a sphere.

1. Use a double integral and trigonometric substitution, together with Formula 64 in the Table of Integrals, to find the area enclosed by a circle of radius r in R2. 2. Use a triple integral and trigonometric substitution to find the volume V3srd enclosed by a sphere with radius r in R3. 3. Use a quadruple integral to find the (4-dimensional) volume V4srd enclosed by the hypersphere of radius r in R4. (Use only trigonometric substitution and the reduction formulas for y sinnx dx or y cosnx dx .) 4. Use an n-tuple integral to find the volume Vnsrd enclosed by a hypersphere of radius r in Rn. [Hint: The formulas are different for n even and n odd.] 5. Show that the volume Vns1d enclosed by the unit hypersphere in Rn approaches zero as n increases. DISCOVERY PROJECT VOLUMES OF HYPERSPHERES

occurring surfaces and solids. As we will see, some triple integrals are much easier to evaluate in cylindrical coordinates.

■ Cylindrical Coordinates In the cylindrical coordinate system, a point P in three-dimensional space is represented by the ordered triple sr, , zd, where r and are polar coordinates of the projection of P onto the xy-plane and z is the directed distance from the xy-plane to P. (See Figure 2.) To convert from cylindrical to rectangular coordinates, we use the equations

1 x −r cos y −r sin z −z

whereas to convert from rectangular to cylindrical coordinates, we use

2 r 2 −x 2 1 y 2 tan −y x z −z

EXAMPLE 1 (a) Plot the point with cylindrical coordinates s2, 2y3, 1d and find its rectangular coordinates. (b) Find cylindrical coordinates of the point with rectangular coordinates s3, 23, 27d. SOLUTION (a) The point with cylindrical coordinates s2, 2y3, 1d is plotted in Figure 3. From Equations 1, its rectangular coordinates are

x −2 cos 2 3 −2S2 1 2D −21 y −2 sin 2 3 −2S s3 2 D −s3 z −1

So the point is (21, s3 , 1) in rectangular coordinates. (b) From Equations 2 and noting that is in quadrant IV of the xy-plane, we have

r −s3 2 1 s23d2 −3s2

tan −23 3 −21 so −7 4 1 2n

z −27

Therefore one set of cylindrical coordinates is (3s2 , 7y4, 27). Another is (3s2 , 2y4, 27). As with polar coordinates, there are infinitely many choices. ■

Cylindrical coordinates are useful in problems that involve symmetry about an axis, and the z-axis is chosen to coincide with this axis of symmetry. For instance, the axis of the circular cylinder with Cartesian equation x 2 1 y 2 −c 2 is the z-axis. In cylindrical O r z ¨

(r, ¨, 0) P(r, ¨, z)

x z

y

FIGURE 2 The cylindrical coordinates of a point

”2, , 1’ 2π 3

0 2π 3 2 1

x y z

FIGURE 3

coordinates this cylinder has the very simple equation r −c. (See Figure 4.) This is the reason for the name “cylindrical” coordinates. The graph of the equation −c is a vertical plane through the origin (see Figure 5), and the graph of the equation z −c is a horizontal plane (see Figure 6). z

y

x (0, c, 0)

(c, 0, 0) 0

c z

x y 0 z

y x c

FIGURE 4 r −c, a cylinder FIGURE 5 −c, a vertical plane FIGURE 6 z −c, a horizontal plane

EXAMPLE 2 Describe the surface whose equation in cylindrical coordinates is z −r. SOLUTION The equation says that the z-value, or height, of each point on the surface is the same as r, the distance from the point to the z-axis. Because doesn’t appear, it can vary. So any horizontal trace in the plane z −k sk . 0d is a circle of radius k. These traces suggest that the surface is a cone. This prediction can be confirmed by converting the equation into rectangular coordinates. From the first equation in (2) we have z2 −r 2 −x 2 1 y 2 We recognize the equation z2 −x 2 1 y 2 (by comparison with Table 1 in Section 12.6) as being a circular cone whose axis is the z-axis (see Figure 7). ■

■ Triple Integrals in Cylindrical Coordinates Suppose that E is a type 1 region whose projection D onto the xy-plane is conveniently described in polar coordinates (see Figure 8). In particular, suppose that f is continuous and E −5sx, y, zd | sx, yd [ D, u1sx, yd < z < u2sx, yd6 where D is given in polar coordinates by D −5sr, d | < < , h1s d < r < h2s d6 We know from Equation 15.6.6 that

3 y y Ey fsx, y, zd dV −y Dy Fy u2sx, yd u1sx, yd fsx, y, zd dzG dA But we also know how to evaluate double integrals in polar coordinates. In fact, combining Equation 3 with Equation 15.3.3, we obtain

4 | y y | Ey fsx, y, zd dV −y | y |  | h1s d y | h2s d | u2sr cos , r sin d u1sr cos , r sin d fsr cos , r sin , zd r dz dr d 0 z

x y

FIGURE 7 z −r, a cone

z

x y 0

D

r=h™(¨) ¨=∫ ¨=å r=h¡(¨) z=u™(x, y)

z=u¡(x, y)

FIGURE 8

Formula 4 is the formula for triple integration in cylindrical coordinates. It says that we convert a triple integral from rectangular to cylindrical coordinates by writing x −r cos , y −r sin , leaving z as it is, using the appropriate limits of integration for z, r, and , and replacing dV by r dz dr d . (Figure 9 shows how to remember this.) It is worthwhile to use this formula when E is a solid region easily described in cylindrical coordinates, and especially when the function fsx, y, zd involves the expression x 2 1 y2.

EXAMPLE 3 Evaluate yyyE x 2 dV, where E is the solid that lies under the paraboloid z −4 2 x 2 2 y 2 and above the xy-plane (see Figure 10). SOLUTION Because E is symmetric about the z-axis, we use cylindrical coordinates. In addition, cylindrical coordinates are appropriate because the paraboloid z −4 2 x 2 2 y 2 −4 2 sx 2 1 y 2d is easily expressed in cylindrical coordinates as z −4 2 r 2. The paraboloid intersects the xy-plane in the circle r 2 −4 or, equivalently, r −2, so the projection of E onto the xy-plane is the disk r < 2. Thus the region E is given by 5sr, , zd | 0 < < 2, 0 < r < 2, 0 < z < 4 2 r 26 and from Formula 4 we have

y y Ey x 2 dV −y 0 y | 2 | 0 y | 2 | 42r 2 0 sr cos d2 r dz dr d

−y | 0 y | 2 | 2 0 sr 3 cos2 dgs4 2 r 2d dr d

−y | 0 cos2 d y | 2 | 0 s4r 3 2 r 5d dr | 2 −1 2 f 1 1 | 2 sin 2 g0 | 2 fr 4 2 1 | 6 r 6g 2 0

−1 | 2s2d(16 2 32 | 3 ) −16 3 |  | ■

Figure 11 shows how the solid E in Example 3 is swept out by the iterated triple integral if we integrate first with respect to z, then r, then .

z

x y z

x y 0

z varies from 0 to 4-r@ while r and ¨ are constant. r varies from 0 to 2 while ¨ is constant. ¨ varies from 0 to 2π. z

x y FIGURE 9 z

dz

dr r d¨ d¨

r

Volume element in cylindrical coordinates: dV=r dz dr d¨

z

4-≈-¥

x y 2 2

FIGURE 10

FIGURE 11

EXAMPLE 4 A solid E lies within the cylinder x 2 1 y 2 −1 to the right of the xz-plane, below the plane z −4, and above the paraboloid z −1 2 x 2 2 y 2. (See Figure 12.) The density at any point is proportional to its distance from the axis of the cylinder. Find the mass of E.

SOLUTION In cylindrical coordinates the cylinder is r −1 and the paraboloid is z −1 2 r 2, so we can write E −5sr, , zd | 0 < < , 0 < r < 1, 1 2 r 2 < z < 46 Since the density at sx, y, zd is proportional to the distance from the z-axis, the density function is sx, y, zd −Ksx 2 1 y 2 −Kr

where K is the proportionality constant. Therefore, from Formula 15.6.13, the mass of E is

m −y y | Ey Ksx 2 1 y 2 dV −y | 0 y | 0 y | 1 | 4 12r 2 sKrd r dz dr d

−y | 0 y | 1 0 Kr 2 f4 2 s1 2 r 2dg dr d −K y 0 d y | 0 s3r 2 1 r 4d dr | 1 −K Fr 3 1 r 5 5G 1

0 −6K 5  ■

EXAMPLE 5 Evaluate y | 22 y | 2 | s42x2 2s42x2 y 2 sx 21y 2 sx 2 1 y 2d dz dy dx.

SOLUTION This iterated integral is a triple integral over the solid region E −5sx, y, zd | 22 < x < 2, 2s4 2 x 2 < y < s4 2 x 2 , sx 2 1 y 2 < z < 26 and the projection of E onto the xy-plane is the disk x 2 1 y 2 < 4. The lower sur­face of E is the cone z −sx 2 1 y 2 and its upper surface is the plane z −2. (See Fig­ure 13.) This region has a much simpler description in cylindrical coordinates: E −5sr, , zd | 0 < < 2, 0 < r < 2, r < z < 26 Therefore we have

y | 22 y | 2 | s42x2 2s42x2 y 2 sx 21y 2 sx 2 1 y 2d dz dy dx −y y Ey sx 2 1 y 2d dV −y | 0 y | 2 | 0 y | 2 | 2 r r 2 r dz dr d

−y | 0 d y | 2 | 2 0 r 3s2 2 rd dr −2 f 1 2r 4 2 1 5r 5g0 2 −16 5  ■ (1, 0, 0) (0, 0, 1) (0, 0, 4) z=4

z=1-r@ z

x y

FIGURE 12

z=œ„„„„„ ≈+¥ z=2

2 z

x 2 y 2

FIGURE 13

15.7 Exercises

1–2 Plot the point whose cylindrical coordinates are given. Then find the rectangular coordinates of the point. 1. (a) s5, y2, 2d (b) s6, 2y4, 23d

2. (a) s2, 5y6, 1d (b) s8, 22y3, 5d

3–4 Change from rectangular to cylindrical coordinates. 3. (a) s4, 4, 23d (b) (5s3 , 25, s3 ) 4. (a) (0, 22, 9) (b) (21, s3 , 6)

5–6 Describe in words the surface whose equation is given. 5. r −2 6. −y6

7–8 Identify the surface whose equation is given. 7. r 2 1 z 2 −4 8. r −2 sin

9–10 Write the equations in cylindrical coordinates. 9. (a) x 2 2 x 1 y 2 1 z 2 −1 (b) z −x 2 2 y 2

10. (a) 2x 2 1 2y 2 2 z 2 −4 (b) 2x 2 y 1 z −1

11–12 Sketch the solid described by the given inequalities. 11. r 2 < z < 8 2 r 2

12. 0 < < y2, r < z < 2

13. A cylindrical shell is 20 cm long, with inner radius 6 cm and outer radius 7 cm. Write inequalities that describe the shell in an appropriate coordinate system. Explain how you have positioned the coordinate system with respect to the shell.

14. Use graphing software to draw the solid enclosed by the paraboloids z −x 2 1 y 2 and z −5 2 x 2 2 y 2.

15–16 (a) Express the triple integral yyyE f sx, y, zd dV as an iterated integral in cylindrical coordinates for the given function f and solid region E. (b) Evaluate the iterated integral. ; 15. f sx, y, zd −x 2 1 y 2 16. f sx, y, zd −xy

E z=2-≈-¥

≈+¥=1 E z=6-≈-¥

0 z=œ„„„„„ ≈+¥ z z

x y x y

17–18 Sketch the solid whose volume is given by the integral and evaluate the integral. 17. y y2 y | 3y2 | 0 y | 3 | 9 r 2 r dz dr d 18. y 0 y | 2 | 0 y | 2 | r 0 r dz d dr

19–30 Use cylindrical coordinates. 19. Evaluate yyyE sx 2 1 y 2 dV, where E is the region that lies inside the cylinder x 2 1 y 2 −16 and between the planes z −25 and z −4. 20. Evaluate yyyE z dV, where E is enclosed by the paraboloid z −x 2 1 y 2 and the plane z −4. 21. Evaluate yyyE sx 1 y 1 zd dV, where E is the solid in the first octant that lies under the paraboloid z −4 2 x 2 2 y 2. 22. Evaluate yyyE sx 2 yd dV, where E is the solid that lies between the cylinders x 2 1 y 2 −1 and x 2 1 y 2 −16, above the xy-plane, and below the plane z −y 1 4. 23. Evaluate yyyE x 2 dV, where E is the solid that lies within the cylinder x 2 1 y 2 −1, above the plane z −0, and below the cone z2 −4x 2 1 4y 2. 24. Find the volume of the solid that lies within both the cylinder x 2 1 y 2 −1 and the sphere x 2 1 y 2 1 z2 −4. 25. Find the volume of the solid that is enclosed by the cone z −sx 2 1 y 2 and the sphere x 2 1 y 2 1 z 2 −2. 26. Find the volume of the solid that lies between the paraboloid z −x 2 1 y 2 and the sphere x 2 1 y 2 1 z 2 −2. 27. (a) Find the volume of the region E that lies between the paraboloid z −24 2 x 2 2 y 2 and the cone z −2sx 2 1 y 2 . (b) Find the centroid of E (the center of mass in the case where the density is constant).

DISCOVERY PROJECT The Intersection of Three Cylinders

in the shape of a right circular cone. Suppose that the weight density of the material in the vicinity of a point P is tsPd and the height is hsPd. (a) Find a definite integral that represents the total work done in forming the mountain. (b) Assume that Mount Fuji in Japan is in the shape of a right circular cone with radius 19,000 m, height 3800 m, and density a constant 3200 kgym3. How much work was done in forming Mount Fuji if the land was initially at sea level?

S.R. Lee Photo Traveller/Shutterstock.ocm 28. (a) Find the volume of the solid that the cylinder r −a cos cuts out of the sphere of radius a centered at the origin. (b) Illustrate the solid of part (a) by graphing the sphere and the cylinder on the same screen. 29. Find the mass and center of mass of the solid S bounded by the paraboloid z −4x 2 1 4y 2 and the plane z −a sa . 0d if S has constant density K. 30. Find the mass of a ball B given by x 2 1 y 2 1 z2 < a 2 if the density at any point is proportional to its distance from the z-axis.

31–32 Evaluate the integral by changing to cylindrical coordinates. 31. y 22 y | 2 | 2s42y 2 y | s42y 2 | 2 sx 21y 2 xz dz dx dy 32. y 23 y | 3 | s92x 2 0 y 92x 22y 2 0 sx 2 1 y 2 dz dy dx

33. When studying the formation of mountain ranges, geologists estimate the amount of work required to lift a moun­ tain from sea level. Consider a mountain that is essentially ;

The figure shows the solid enclosed by three circular cylinders with the same diameter that intersect at right angles. In this project we compute its volume and determine how its shape

1. Sketch carefully the solid enclosed by the three cylinders x 2 1 y 2 −1, x 2 1 z 2 −1, and y 2 1 z 2 −1. Indicate the positions of the coordinate axes and label the faces with the equations of the corresponding cylinders. 2. Find the volume of the solid in Problem 1. 3. Use graphing software to draw the edges of the solid. 4. What happens to the solid in Problem 1 if the radius of the first cylinder is different from 1? Illustrate with a hand-drawn sketch or a computer graph. 5. If the first cylinder is x 2 1 y 2 −a 2, where a , 1, set up, but do not evaluate, a double integral for the volume of the solid. What if a . 1? DISCOVERY PROJECT THE INTERSECTION OF THREE CYLINDERS
