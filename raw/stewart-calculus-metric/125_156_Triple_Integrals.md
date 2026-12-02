# 15.6 Triple Integrals

8. The part of the cylinder x 2 1 z 2 −4 that lies above the square with vertices s0, 0d, s1, 0d, s0, 1d, and s1, 1d

9. The part of the hyperbolic paraboloid z −y 2 2 x 2 that lies between the cylinders x 2 1 y 2 −1 and x 2 1 y 2 −4

10. The surface z −2 3sx 3y2 1 y 3y2d, 0 < x < 1, 0 < y < 1

11. The part of the surface z −xy that lies within the cylinder x 2 1 y 2 −1

12. The part of the sphere x 2 1 y 2 1 z2 −4 that lies above the plane z −1

13. The part of the sphere x 2 1 y 2 1 z2 −a 2 that lies within the cylinder x 2 1 y 2 −ax and above the xy-plane

14. The part of the sphere x 2 1 y 2 1 z2 −4z that lies inside the paraboloid z −x 2 1 y 2

15–16 Find the area of the surface correct to four decimal places by first simplifying an expression for area to one in terms of a single integral, and then evaluating the integral numerically. 15. The part of the surface z −1ys1 1 x 2 1 y 2d that lies above the disk x 2 1 y 2 < 1

16. The part of the surface z −cossx 2 1 y 2d that lies inside the cylinder x 2 1 y 2 −1

17. (a) Use the Midpoint Rule for double integrals (see Sec­ tion 15.1) with four squares to estimate the surface area of the portion of the paraboloid z −x 2 1 y 2 that lies above the square f0, 1g 3 f0, 1g. (b) Use a computer algebra system to approximate the surface area in part (a) to four decimal places. Compare with the answer to part (a).

18. (a) Use the Midpoint Rule for double integrals with m −n −2 to estimate the area of the surface z −xy 1 x 2 1 y 2, 0 < x < 2, 0 < y < 2. (b) Use a computer algebra system to approximate the surface area in part (a) to four decimal places. Compare with the answer to part (a). 19. Use a computer algebra system to find the exact area of the surface z −1 1 2x 1 3y 1 4y 2, 1 < x < 4, 0 < y < 1. 20. Use a computer algebra system to find the exact area of the surface z −1 1 x 1 y 1 x 2 22 < x < 1 21 < y < 1 Illustrate by graphing the surface. 21. Use a computer algebra system to find, correct to four decimal places, the area of the part of the surface z −1 1 x 2y 2 that lies above the disk x 2 1 y 2 < 1. 22. Use a computer algebra system to find, correct to four decimal places, the area of the part of the surface z −s1 1 x 2dys1 1 y 2d that lies above the square | x| 1 | y| < 1. Illustrate by graphing this part of the surface. 23. Show that the area of the part of the plane z −ax 1 by 1 c that projects onto a region D in the xy-plane with area AsDd is sa 2 1 b 2 1 1 AsDd. 24. If you attempt to use Formula 2 to find the area of the top half of the sphere x 2 1 y 2 1 z2 −a 2, you have a slight problem because the double integral is improper. In fact, the integrand has an infinite discontinuity at every point of the boundary circle x 2 1 y 2 −a 2. However, the integral can be computed as the limit of the integral over the disk x 2 1 y 2 < t 2 as t l a 2. Use this method to show that the area of a sphere of radius a is 4a 2. 25. Find the area of the finite part of the paraboloid y −x 2 1 z 2 cut off by the plane y −25. [Hint: Project the surface onto the xz-plane.] 26. The figure shows the surface created when the cylinder y 2 1 z 2 −1 intersects the cylinder x 2 1 z 2 −1. Find the area of this surface. z

y x

Triple Integrals

Just as we defined single integrals for functions of one variable and double integrals for functions of two variables, so we can define triple integrals for functions of three variables.

■ Triple Integrals over Rectangular Boxes Let’s first deal with the simplest case where f is defined on a rectangular box: 1 B −5sx, y, zd | a < x < b, c < y < d, r < z < s6 15.6

The first step is to divide B into sub-boxes. We do this by dividing the interval fa, bg into l subintervals fxi21, xig of equal width Dx, dividing fc, dg into m subintervals of width Dy, and dividing fr, sg into n subintervals of width Dz. The planes through the endpoints of these subintervals parallel to the coordinate planes divide the box B into lmn sub-boxes Bi jk −fxi21, xig 3 fyj21, yjg 3 fzk21, zkg

which are shown in Figure 1. Each sub-box has volume DV −Dx Dy Dz. Then we form the triple Riemann sum

2 o l

i−1 o m

j−1 o n

k−1 fsxij k* , yij k* , zij k* d DV

where the sample point sxi jk* , yi jk* , zi jk* d is in Bi jk. By analogy with the definition of a double integral (15.1.5), we define the triple integral as the limit of the triple Riemann sums in (2).

3

y y By fsx, y, zd dV − lim l, m, n l ` o l

i−1 o m

j−1 o n

k−1 fsxi jk* , yi jk* , zi jk* d DV

if this limit exists.

Again, the triple integral always exists if f is continuous. We can choose the sample point to be any point in the sub-box, but if we choose it to be the point sxi, yj, zkd we get a simpler-looking expression for the triple integral:

y y By fsx, y, zd dV − lim l, m, n l ` o l

i−1 o m

j−1 o n

k−1 fsxi, yj, zkd DV

Just as for double integrals, the practical method for evaluating triple integrals is to express them as iterated integrals as follows.

4 Fubini’s Theorem for Triple Integrals If f is continuous on the rectangular box B −fa, bg 3 fc, dg 3 fr, sg, then y y | By fsx, y, zd dV −y | r y | s | c y | d | b a fsx, y, zd dx dy dz

The iterated integral on the right side of Fubini’s Theorem means that we integrate first with respect to x (keeping y and z fixed), then we integrate with respect to y (keeping z fixed), and finally we integrate with respect to z. There are five other possible orders in which we can integrate, all of which give the same value. For instance, if we integrate with respect to y, then z, and then x, we have

y y | By fsx, y, zd dV −y | a y | b | r y | s | d c fsx, y, zd dy dz dx B

Bijk

Îx Îy Îz z

y x

z

y x

FIGURE 1 Definition The triple integral of f over the box B is

EXAMPLE 1 Evaluate the triple integral yyyB xyz2 dV, where B is the rectangular box given by B −5sx, y, zd | 0 < x < 1, 21 < y < 2, 0 < z < 36 SOLUTION We could use any of the six possible orders of integration. If we choose to integrate with respect to x, then y, and then z, we obtain

y y | By xyz2 dV −y | 0 y | 3 | 21 y | 2 | 1 0 xyz2 dx dy dz −y 3

0 y 2

21 F x 2yz2 2 G x−0 x−1 dy dz

−y | 0 y | 3 | 21 yz2 | 2 2 dy dz −y 3

0 F y 2z2 4 G y−21 y−2 dz

−y | 0 3z2 | 3 | 4 dz −z3 4G 0 3 −27 4  ■

■ Triple Integrals over General Regions Now we define the triple integral over a general bounded region E in threedimensional space (a solid) by much the same procedure that we used for double integrals (15.2.2). We enclose E in a box B of the type given by Equation 1. Then we define F so that it agrees with f on E but is 0 for points in B that are outside E. By definition,

y y | Ey fsx, y, zd dV −y y | By Fsx, y, zd dV

This integral exists if f is continuous and the boundary of E is “reasonably smooth.” The triple integral has essentially the same properties as the double integral (Properties 5–8 in Section 15.2). We restrict our attention to continuous functions f and to certain simple types of regions. A solid region E is said to be of type 1 if it lies between the graphs of two continuous functions of x and y, that is,

5 E −5sx, y, zd | sx, yd [ D, u1sx, yd < z < u2sx, yd6 where D is the projection of E onto the xy-plane as shown in Figure 2. Notice that the upper boundary of the solid E is the surface with equation z −u2sx, yd, while the lower boundary is the surface z −u1sx, yd. By the same sort of argument that led to (15.2.3), it can be shown that if E is a type 1 region given by Equation 5, then

6 y y Ey fsx, y, zd dV −y Dy Fy u2sx, yd u1sx, yd fsx, y, zd dzG dA

The meaning of the inner integral on the right side of Equation 6 is that x and y are held fixed, and therefore u1sx, yd and u2sx, yd are regarded as constants, while fsx, y, zd is integrated with respect to z. In particular, if the projection D of E onto the xy-plane is a type I plane region (as in Figure 3), then E −5sx, y, zd | a < x < b, t1sxd < y < t2sxd, u1sx, yd < z < u2sx, yd6 FIGURE 2 A type 1 solid region z

0

x y D z=u™(x, y)

z=u¡(x, y) E

z=u™(x, y)

0

D y=g™(x) y=g¡(x) z

y x a b z=u¡(x, y) E

FIGURE 3 A type 1 solid region where the projection D is a type I plane region

and Equation 6 becomes

7 y y | Ey fsx, y, zd dV −y | a y | b | t1sxdy | t2sxd | u2sx, yd u1sx, yd fsx, y, zd dz dy dx

If, on the other hand, D is a type II plane region (as in Figure 4), then E −5sx, y, zd | c < y < d, h1syd < x < h2syd, u1sx, yd < z < u2sx, yd6 and Equation 6 becomes

8 y y | Ey fsx, y, zd dV −y | c y | d | h1sydy | h2syd | u2sx, yd u1sx, yd fsx, y, zd dz dx dy

EXAMPLE 2 Evaluate yyyE z dV where E is the solid in the first octant bounded by the surface z −12xy and the planes y −x , x −1. SOLUTION When we set up a triple integral it’s wise to draw two diagrams: one of the solid region E (Figure 5) and, for a type 1 region, one of its projection D onto the xy-plane (Figure 6). The lower boundary of the solid E is the plane z −0 and the upper boundary is the surface z −12xy, so we use u1sx, yd −0 and u2sx, yd −12xy in Formula 7. Notice that the projection of E onto the xy-plane is the triangular region shown in Figure 6, and we have 9 E −hsx, y, zd | 0 < x < 1, 0 < y < x, 0 < z < 12xyj

z

x 1 0

z=12xy E y

FIGURE 5 0 1

x 1 y=x D y

FIGURE 6

This description of E as a type 1 region enables us to evaluate the integral as follows:

y y | Ey z dV −y | 0 y | 1 | 0 y | x | 12xy 0 z dz dy dx −y 1

0 y x 0 F z2 2G z−0 z−12xy dy dx

−1 2 y | 0 y | 1 | 0 s12xyd2 dy dx −72 y | x | 0 y | 1 | x 0 x 2y 2 dy dx

−72 y 1

0 Fx 2 y 3 3G y−0 y−x dx −24 y 1 0 x 5 dx −24F x 6 6G x−1

x−0 −4 ■ x 0 z

y c d z=u™(x, y)

x=h™(y) x=h¡(y) z=u¡(x, y)

D E

FIGURE 4 A type 1 solid region with a type II projection

Figure 7 shows how the solid E of Example 2 is swept out by the iterated triple integral if we integrate first with respect to z, then y, then x.

z

x 0 y z

x 1 1 0 y z

x 1 0 y

z varies from 0 to xy while x and y are constant. y varies from 0 to x while x is constant. x varies from 0 to 1.

A solid region E is of type 2 if it is of the form E −5sx, y, zd | sy, zd [ D, u1sy, zd < x < u2sy, zd6 where, this time, D is the projection of E onto the yz-plane (see Figure 8). The back surface is x −u1sy, zd, the front surface is x −u2sy, zd, and we have

10 y y Ey fsx, y, zd dV −y Dy Fy u2sy, zd u1sy, zd fsx, y, zd dxG dA Finally, a type 3 region is of the form E −5sx, y, zd | sx, zd [ D, u1sx, zd < y < u2sx, zd6 where D is the projection of E onto the xz-plane, y −u1sx, zd is the left surface, and y −u2sx, zd is the right surface (see Figure 9). For this type of region we have

11 y y Ey fsx, y, zd dV −y Dy Fy u2sx, zd u1sx, zd fsx, y, zd dyG dA In each of Equations 10 and 11 there may be two possible expressions for the integral depending on whether D is a type I or type II plane region (and corresponding to Equa­ tions 7 and 8).

EXAMPLE 3 Evaluate yyyE sx 2 1 z 2 dV, where E is the region bounded by the paraboloid y −x 2 1 z2 and the plane y −4. SOLUTION The solid E is shown in Figure 10. If we regard it as a type 1 region, then we need to consider its projection D1 onto the xy-plane, which is the parabolic region FIGURE 7

0 z

y x E D

x=u¡(y, z)

x=u™(y, z)

FIGURE 8 A type 2 region

z

y=u™(x, z)

y=u¡(x, z) x 0

y D E

FIGURE 9 A type 3 region

shown in Figures 10 and 11. (The trace of y −x 2 1 z2 in the plane z −0 is the parabola y −x 2.)

0 x y

y=4

y=≈ D¡ 0

E 4 y=≈+z@

D¡

x z

y

FIGURE 10 Region of integration FIGURE 11 Projection onto the xy-plane

From y −x 2 1 z2 we obtain z −6sy 2 x 2 , so the lower boundary surface of E is z −2sy 2 x 2 and the upper surface is z −sy 2 x 2 . Therefore the description of E as a type 1 region is E −5sx, y, zd | 22 < x < 2, x 2 < y < 4, 2sy 2 x 2 < z < sy 2 x 2 6 and so we obtain y y | Ey sx 2 1 z2 | dV −y | 22 y | 2 | x2 y | 4 | sy2x2 2sy2x2 sx 2 1 z2 dz dy dx

Although this expression is correct, it is extremely difficult to evaluate. So let’s instead consider E as a region of a different type. If we regard E as a type 3 region, then we need to consider its projection D3 onto the xz-plane, which is the disk x 2 1 z 2 < 4 shown in Figures 12 and 13. (The trace of y −x 2 1 z 2 in the plane y −4 is the circle x 2 1 z 2 −4.)

x 0 z

≈+z@=4

_2 2 D£

4 D£

x z

y E

FIGURE 12 Region of integration FIGURE 13 Projection onto the xz-plane

Then the left boundary of E is the paraboloid y −x 2 1 z2 and the right boundary is the plane y −4, so taking u1sx, zd −x 2 1 z2 and u2sx, zd −4 in Equation 11, we have

yy Ey sx 2 1 z2 dV −y D3y Fy 4 x21z2 sx 2 1 z2 dyG dA −y D3y s4 2 x 2 2 z2dsx 2 1 z2 dA

Although this integral could be written as

y | 22 y | 2 | s42x2 2s42x2 s4 2 x 2 2 z 2d sx 2 1 z 2 dz dx it’s easier to convert to polar coordinates in the xz-plane: x −r cos , z −r sin . This gives y y Ey sx 2 1 z2 dV −y D3y s4 2 x 2 2 z2dsx 2 1 z2 dA −y | 0 y | 2 | 0 s4 2 r 2dr r dr d −y | 2 | 0 d y | 2 | 0 s4r 2 2 r 4d dr | 2 −2F 4r 3 3 2 r 5 5G 0 2 −128 15 ■

■ Changing the Order of Integration Fubini’s Theorem for Triple Integrals allows us to express a triple integral as an iterated integral, and there are six different orders of integration in which we can do this. Given an iterated integral, it may be advantageous to change the order of integration because evaluating an iterated integral in one order may be simpler than in another. In the next example we investigate equivalent iterated integrals using different orders of integration.

EXAMPLE 4 Express the iterated integral y 1 | 0 y | x2 | 0 y | y 0 fsx, y, zd dz dy dx as a triple integral and then rewrite it as an iterated integral in the following orders. (a) Integrate first with respect to x, then z, and then y. (b) Integrate first with respect to y, then x, and then z.

SOLUTION We can write

y | 0 y | 1 | 0 y | x2 | 0 fsx, y, zd dz dy dx −y | y | Eyy fsx, y, zd dV where E −hsx, y, zd | 0 < x < 1, 0 < y < x 2, 0 < z < yj. From this description of E as a type 1 region we see that E lies between the lower surface z −0 and the upper surface z −y, and its projection onto the xy-plane is hsx, yd | 0 < x < 1, 0 < y < x 2j, as shown in Figures 14 and 15. So E is the solid enclosed by the planes z −0, x −1, y −z and the parabolic cylinder y −x 2 (or x −sy ). Using Figure 14 as a guide, we can write projections onto the three coordinate planes as follows (see Figure 15):

onto the xy-plane: D1 −hsx, yd | 0 < x < 1, 0 < y < x 2j −5sx, yd | 0 < y < 1, sy < x < 16 onto the yz-plane: D2 −hsy, zd | 0 < y < 1, 0 < z < yj −hsy, zd | 0 < z < 1, z < y < 1j

onto the xz-plane: D3 −hsx, zd | 0 < x < 1, 0 < z < x 2j −5sx, zd | 0 < z < 1, sz < x < 16 The most difficult step in evaluating a triple integral is setting up an expression for the region of integration (such as Equation 9 in Example 2). Remem­ber that the limits of integra­tion in the inner integral contain at most two variables, the limits of integration in the middle integral contain at most one variable, and the limits of integration in the outer integral must be constants.

0

1 1

x=1 z=y

y=≈ x y z

E

FIGURE 14 The solid E

0 y 1

x y=≈

1 0 z 1

x z=≈

1 D¡ D£ 0 z 1

y z=y

1 D™



(a) In order to integrate first with respect to x, then z, and then y, we need to consider E as a type 2 region where the back boundary is the surface x −sy and the front boundary is the plane x −1; the projection onto the yz-plane is D2. We describe E by E −5sx, y, zd | 0 < y < 1, 0 < z < y, sy < x < 16 and then y y | Ey fsx, y, zd dV −y | 0 y | 1 | 0 y | y | 1 sy fsx, y, zd dx dz dy

(b) In order to integrate first with respect to y, then x, and then z, we need to consider E as a type 3 region where the left boundary is the plane y −z and the right boundary is the surface y −x 2. The projection onto the xz-plane is D3 and E −5sx, y, zd | 0 < z < 1, sz < x < 1, z < y < x 26 Thus y y | Ey fsx, y, zd dV −y | 0 y | 1 | 1 sz y x2 z fsx, y, zd dy dx dz ■

■ Applications of Triple Integrals Recall that if fsxd > 0, then the single integral y b a fsxd dx represents the area under the curve y −fsxd from a to b, and if fsx, yd > 0, then the double integral yyD fsx, yd dA represents the volume under the surface z −fsx, yd and above D. The corresponding interpretation of a triple integral yyyE fsx, y, zd dV, where fsx, y, zd > 0, is not very useful because it would be the “hypervolume” of a four-dimensional object and, of course, that is very difficult to visualize. (Remember that E is just the domain of the function f; the graph of f lies in four-dimensional space.) Nonetheless, the triple integral yyyE fsx, y, zd dV can be interpreted in different ways in different physical situations, depending on the phys­ical interpretations of x, y, z, and fsx, y, zd. Let’s begin with the special case where fsx, y, zd −1 for all points in E. Then the triple integral does represent the volume of E:

12 VsEd −y y Ey dV

For example, you can see this in the case of a type 1 region by putting fsx, y, zd −1 in Formula 6: y y Ey 1 dV −y Dy Fy u2sx, yd u1sx, yd dzG dA −y Dy fu2sx, yd 2 u1sx, ydg dA and from Section 15.2 we know this represents the volume that lies between the surfaces z −u1sx, yd and z −u2sx, yd. FIGURE 15 Projections of E

EXAMPLE 5 Use a triple integral to find the volume of the tetrahedron T bounded by the planes x 1 2y 1 z −2, x −2y, x −0, and z −0. SOLUTION The tetrahedron T and its projection D onto the xy-plane are shown in Fig­ures 16 and 17. The lower boundary of T is the plane z −0 and the upper boundary is the plane x 1 2y 1 z −2, that is, z −2 2 x 2 2y.

(or y=1- x/2)

y=x/2 ”1, ’ 1 2 D y

0 1

x 1 x+2y=2

(0, 1, 0) (0, 0, 2)

y

x 0 z

x+2y+z=2 x=2y

”1, , 0’ 1 2 T

FIGURE 16 FIGURE 17

Therefore we have VsTd −y y | Ty dV −y | 0 y | 1 | 12xy2 xy2 y 22x22y 0 dz dy dx

−y | 0 y | 1 | 12xy2 xy2 s2 2 x 2 2yd dy dx −1 3

by the same calculation as in Example 15.2.4. (Notice that it is not necessary to use triple integrals to compute volumes. They simply give an alternative method for setting up the calculation.) ■

All the applications of double integrals in Section 15.4 can be ex­tended to triple integrals using analogous reasoning. For example, suppose that a solid object occupying a region E has density sx, y, zd, in units of mass per unit volume, at each point sx, y, zd in E. To find the total mass m of E we divide a rectangular box B containing E into subboxes Bi jk of the same size (as in Figure 18), and consider sx, y, zd to be 0 outside E . If we choose a point sxi jk* , yi jk* , zi jk* d in Bi jk, then the mass of the part of E that occupies Bi jk is approximately sxi jk* , yi jk* , zi jk* d DV, where DV is the volume of Bi jk . We get an approximation to the total mass by adding the (approximate) masses of all the sub-boxes, and if we increase the number of sub-boxes, we obtain the total mass m of E as the limiting value of the approximations:

13 | m − | lim l, m, n l ` o l

i−1 o m

j−1 o n

k−1 sxi jk* , yi jk* , zi jk* d DV −y y Ey sx, y, zd dV Similarly, the moments of E about the three coordinate planes are

14 Myz −y y Ey x sx, y, zd dV Mxz −y y Ey y sx, y, zd dV Mx y −y y Ey z sx, y, zd dV B (x*ijk, y*ijk, z*ijk)

z

y x E Bijk

FIGURE 18 The mass of each sub-box Bi jk is approximated by sxi jk* , yi jk* , zi jk* d DV

The center of mass is located at the point sx, y, zd, where

15 x −Myz m y −Mxz m z −Mxy m If the density is constant, the center of mass of the solid is called the centroid of E. The moments of inertia about the three coordinate axes are

16 Ix −y y Ey sy 2 1 z2d sx, y, zd dV Iy −y y Ey sx 2 1 z2d sx, y, zd dV Iz −y y Eysx 2 1 y 2d sx, y, zd dV As in Section 15.4, the total electric charge on a solid object occupying a region E and having charge density sx, y, zd is

Q −y y Ey sx, y, zd dV If we have three continuous random variables X, Y, and Z, their joint density function is a function of three variables such that the probability that sX, Y, Zd lies in E is

PssX, Y, Zd [ Ed −y y Ey f sx, y, zd dV In particular, Psa < X < b, c < Y < d, r < Z < sd −y a y | b | c y | d | r f sx, y, zd dz dy dx | s

The joint density function satisfies

f sx, y, zd > 0 y ` 2` y ` 2` y ` 2` f sx, y, zd dz dy dx −1

EXAMPLE 6 Find the center of mass of a solid of constant density that is bounded by the parabolic cylinder x −y2 and the planes x −z, z −0, and x −1. SOLUTION The solid E and its projection onto the xy-plane are shown in Figure 19. The lower and upper surfaces of E are the planes z −0 and z −x, so we describe E as a type 1 region: E −5sx, y, zd | 21 < y < 1, y2 < x < 1, 0 < z < x6 Then, if the density is sx, y, zd −, the mass is

m −y y | Ey  dV −y | 21 y | 1 | y2 y | 1 | x 0  dz dx dy

− y | 21 y | 1 | 1 y2 x dx dy − y 1 21 F x 2 2G x−1 x−y2 dy − | 2 y | 21 s1 2 y 4d dy − y | 1 | 1 0 s1 2 y 4d dy −Fy 2 y 5 5G 0 1 −4 5 0

1 E z=x

x z

y

0 y

x x=1 x=¥

D

FIGURE 19

Because of the symmetry of E and  about the xz-plane, we can immediately say that Mxz −0 and therefore y −0. The other moments are

Myz −y y | Ey x dV −y | 21 y | 1 | y2 y | 1 | x 0 x dz dx dy

− y | 21 y | 1 | 1 y2 x 2 dx dy − y 1

21 F x 3 3G x−y2 x−1 dy

−2 3 y | 0 s1 2 y 6d dy −2 | 1 3 Fy 2 y 7 7G 0 1 −4 7

Mxy −y y | Ey z dV −y | 21 y | 1 | y2 y | 1 | x 0 z dz dx dy

− y 1

21 y 1 y2 F z2 2G z−0 z−x dx dy − | 2 y | 21 y | 1 | 1 y2 x 2 dx dy

− | 3 y | 0 s1 2 y 6d dy −2 | 1 7

Therefore the center of mass is s x, y, zd −S Myz | m , Mxz | m , Mxy m D −(5 7, 0, 5 14) ■

15.6 Exercises

1. Evaluate the integral in Example 1, integrating first with respect to y, then z, and then x.

2. Evaluate the integral yyy E sxy 1 z 2d dV, where E −5sx, y, zd | 0 < x < 2, 0 < y < 1, 0 < z < 36 using three different orders of integration.

3–8 Evaluate the iterated integral. 3. y 0 y | 2 | 0 y | z2 | y2z 0 s2x 2 yd dx dy dz

4. y 0 y | 1 | y y | 2y | x1y 0 6xy dz dx dy

5. y 1 y | 2 | 0 y | 2z | 0 xe2y dy dx dz | ln x

6. y 0 y | y2 | 0 y | 2x | x1z 0 cossx 2 2y 1 zd dy dz dx 7. y 1 y | 3 | 21y | 2 | z 2y z y dx dz dy 8. y 0 y | 1 | 0 y | 1 | 22x22y2 0 xye z dz dy dx

9–12 (a) Express the triple integral yyyE f sx, y, zd dV as an iterated integral for the given function f and solid region E. (b) Evaluate the iterated integral.

9. f sx, y, zd −x 10. f sx, y, zd −xy z

y x E z=1-≈ y+z=2

E 0 y=x z=4-¥ z

y x

25. The solid enclosed by the cylinder y −x 2 and the planes z −0 and y 1 z −1

26. The solid enclosed by the cylinder x 2 1 z 2 −4 and the planes y −21 and y 1 z −4

27. (a) Express the volume of the wedge in the first octant that is cut from the cylinder y 2 1 z2 −1 by the planes y −x and x −1 as a triple integral. (b) Use either the Table of Integrals (on Reference Pages 6 –10) or a computer algebra system to find the exact value of the triple integral in part (a).

28–30 Midpoint Rule for Triple Integrals In the Midpoint Rule for triple integrals we use a triple Riemann sum to approximate a triple integral over a box B, where f sx, y, zd is evaluated at the center sxi, yj, zkd of the box Bijk . Use the Midpoint Rule to estimate the value of the integral. Divide B into eight sub-boxes of equal size.

28. yyyB sx 2 1 y 2 1 z 2 dV, where B −hsx, y, zd | 0 < x < 4, 0 < y < 4, 0 < z < 4j

29. yyyB cossxyzd dV, where B −hsx, y, zd | 0 < x < 1, 0 < y < 1, 0 < z < 1j

30. yyyB sx e xyz dV, where B −hsx, y, zd | 0 < x < 4, 0 < y < 1, 0 < z < 2j

31–32 Sketch the solid whose volume is given by the iterated integral.

31. y 0 y | 1 | 12x 0 y 222z 0 dy dz dx

32. y 0 y | 2 | 22y 0 y 42y2 0 dx dz dy

33–36 Express the integral yyyE f sx, y, zd dV as an iterated integral in six different ways, where E is the solid bounded by the given surfaces.

33. y −4 2 x 2 2 4z2, y −0

34. y 2 1 z2 −9, x −22, x −2

35. y −x 2, z −0, y 1 2z −4

36. x −2, y −2, z −0, x 1 y 2 2z −2 11. f sx, y, zd −x 1 y 12. f sx, y, zd −2

x=œy

E 0 x+z=2 z

y x E z=4-x z=4+x

z=4-¥ z

y x

13–22 Evaluate the triple integral. 13. yyyE y dV, where E −hsx, y, zd | 0 < x < 3, 0 < y < x, x 2 y < z < x 1 yj 14. yyy E e zyy dV, where E −5sx, y, zd | 0 < y < 1, y < x < 1, 0 < z < xy6 15. yyyE s1yx3d dV, where E −5sx, y, zd | 0 < y < 1, 0 < z < y 2, 1 < x < z 1 16 16. yyyE sin y dV, where E lies below the plane z −x and above the triangular region with vertices s0, 0, 0d, s, 0, 0d, and s0, , 0d

17. yyyE 6xy dV, where E lies under the plane z −1 1 x 1 y and above the region in the xy-plane bounded by the curves y −sx , y −0, and x −1 18. yyyE sx 2 yd dV, where E is enclosed by the surfaces z −x 2 2 1, z −1 2 x 2, y −0, and y −2

19. yyy T y 2 dV, where T is the solid tetrahedron with vertices s0, 0, 0d, s2, 0, 0d, s0, 2, 0d, and s0, 0, 2d

20. yyyT xz dV, where T is the solid tetrahedron with vertices s0, 0, 0d, s1, 0, 1d, s0, 1, 1d, and s0, 0, 1d

21. yyyE x dV, where E is bounded by the paraboloid x −4y2 1 4z2 and the plane x −4

22. yyyE z dV, where E is bounded by the cylinder y 2 1 z2 −9 and the planes x −0, y −3x, and z −0 in the first octant

23–26 Use a triple integral to find the volume of the given solid. 23. The tetrahedron enclosed by the coordinate planes and the plane 2x 1 y 1 z −4

24. The solid enclosed by the paraboloids y −x 2 1 z 2 and y −8 2 x 2 2 z 2

37. The figure shows the region of integration for the integral

y | 0 y | 1 | sx y | 1 | 12y 0 f sx, y, zd dz dy dx

Rewrite this integral as an equivalent iterated integral in the five other orders.

0 z

1

x 1 y z=1-y

y=œ„x

38. The figure shows the region of integration for the integral

y | 0 y | 1 | 12x2 0 y 12x 0 f sx, y, zd dy dz dx

Rewrite this integral as an equivalent iterated integral in the five other orders.

1

1 1 z=1-≈

y=1-x 0 y

x z

39–40 Write five other iterated integrals that are equal to the given iterated integral. 39. y 0 y | 1 | y y | 1 | 0 f sx, y, zd dz dx dy | y 40. y 0 y | 1 | y y | 1 | 0 f sx, y, zd dx dz dy | z

41–42 Evaluate the triple integral using only geometric interpretation and symmetry. 41. yyyC s4 1 5x 2yz 2d dV, where C is the cylindrical region x 2 1 y 2 < 4, 22 < z < 2 42. yyyB sz 3 1 sin y 1 3d dV, where B is the unit ball x 2 1 y 2 1 z 2 < 1

43–46 Find the mass and center of mass of the solid E with the given density function . 43. E lies above the xy-plane and below the paraboloid z −1 2 x 2 2 y 2; sx, y, zd −3 44. E is bounded by the parabolic cylinder z −1 2 y 2 and the planes x 1 z −1, x −0, and z −0; sx, y, zd −4

45. E is the cube given by 0 < x < a, 0 < y < a, 0 < z < a; sx, y, zd −x 2 1 y 2 1 z2

46. E is the tetrahedron bounded by the planes x −0, y −0, z −0, x 1 y 1 z −1; sx, y, zd −y

47–50 Assume that the solid has constant density k. 47. Find the moments of inertia for a cube with side length L if one vertex is located at the origin and three edges lie along the coordinate axes.

48. Find the moments of inertia for a rectangular brick with dimensions a, b, and c and mass M if the center of the brick is situated at the origin and the edges are parallel to the coordinate axes.

49. Find the moment of inertia about the z-axis of the solid cylinder x 2 1 y 2 < a 2, 0 < z < h.

50. Find the moment of inertia about the z-axis of the solid cone sx 2 1 y 2 < z < h.

51–52 Set up, but do not evaluate, integral expressions for (a) the mass, (b) the center of mass, and (c) the moment of inertia about the z-axis. 51. The solid of Exercise 25; sx, y, zd −sx 2 1 y 2 52. The hemisphere x 2 1 y 2 1 z2 < 1, z > 0; sx, y, zd −sx 2 1 y 2 1 z 2

53. Let E be the solid in the first octant bounded by the cylinder x 2 1 y 2 −1 and the planes y −z, x −0, and z −0 with the density function sx, y, zd −1 1 x 1 y 1 z. Use a computer algebra system to find the exact values of the following quantities for E. (a) The mass (b) The center of mass (c) The moment of inertia about the z-axis

54. If E is the solid of Exercise 22 with density function sx, y, zd −x 2 1 y 2, find the following quantities, correct to three decimal places. (a) The mass (b) The center of mass (c) The moment of inertia about the z-axis

55. The joint density function for random variables X, Y, and Z is f sx, y, zd −Cxyz if 0 < x < 2, 0 < y < 2, 0 < z < 2, and f sx, y, zd −0 otherwise. (a) Find the value of the constant C. (b) Find PsX < 1, Y < 1, Z < 1d. (c) Find PsX 1 Y 1 Z < 1d.
