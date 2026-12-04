# 8.3 Applications to Physics and Engineering

Applications to Physics and Engineering

Among the many applications of integral calculus to physics and engineering, we con­ sider two here: force due to water pressure and centers of mass. As with our previous applications to geometry (areas, volumes, and lengths) and to work, our strategy is to break up the phys­ical quantity into a large number of small parts, approximate each small part, add the results (giving a Riemann sum), take the limit, and then evaluate the result­ ing integral.

■ Hydrostatic Pressure and Force Deep-sea divers know first-hand that water pressure increases as they dive deeper. This is because the weight of the water above them increases. In general, suppose that a thin horizontal plate with area A square meters is sub­ merged in a fluid of density kilograms per cubic meter at a depth d meters below the surface of the fluid as in Figure 1. The fluid directly above the plate (think of a column of liquid) has volume V −Ad, so its mass is m − V − Ad. The force exerted by the fluid on the plate is therefore F −mt − tAd where t is the acceleration due to gravity. The pressure P on the plate is defined to be the force per unit area: P −F A − td The SI unit for measuring pressure is a newton per square meter, which is called a pascal (abbreviation: 1 Nym2 −1 Pa). Since this is a small unit, the kilopascal (kPa) is often used. For instance, because the density of water is −1000 kgym3, the pressure at the bottom of a swimming pool 2 m deep is P − td −1000 kgym3 3 9.8 mys2 3 2 m −19,600 Pa −19.6 kPa When using US Customary units, we write P − gd −d, where  − g is the weight density (as opposed to , which is the mass density). For instance, the weight density of water is  −62.5 lbyft3, so the pressure at the bottom of a swimming pool 8 ft deep is P −d −62.5 lbyft3 3 8 ft −500 lbyft2. 8.3

surface of ﬂuid

A d

FIGURE 1

The pressure exerted on a submerged object by a fluid changes with depth but is independent of the volume of fluid. A fish swimming 0.5 m below the surface experiences the same water pressure whether in a small aquarium or an enormous lake. 2. Find the area of the region shown in the figure at the left.

3. Find a formula (similar to the one in Problem 1) for the volume of the solid obtained by rotating 5 about the line y −mx 1 b. 4. Find the volume of the solid obtained by rotating the region of Problem 2 about the line y −x 2 2. 5. Find a formula for the area of the surface obtained by rotating C about the line y −mx 1 b. 6. Use a computer to find the exact area of the surface obtained by rotating the curve y −sx , 0 < x < 4, about the line y −1 2 x. Then approximate your result to three decimal places. y

x 0 (2π, 2π)

y=x+sin x y=x-2

An important principle of fluid pressure is the experimentally verified fact that at any point in a liquid the pressure is the same in all directions. (A diver feels the same pres­ sure on nose and both ears.) Thus the pressure in any direction at a depth d in a fluid with mass density is given by 1 P − td This helps us determine the hydrostatic force (the force exerted by a fluid at rest) against a vertical plate or wall or dam. This is not a straightforward problem because the pres­ sure is not constant but increases as the depth increases.

EXAMPLE 1 A dam has the shape of the trapezoid shown in Figure 2. The height is 20 m and the width is 50 m at the top and 30 m at the bottom. Find the force on the dam due to hydrostatic pressure if the water level is 4 m from the top of the dam.

SOLUTION We first assign a coordinate system to the dam. One option is to choose a vertical x-axis with origin at the surface of the water and positive direction downward as in Figure 3(a). The depth of the water is 16 m, so we divide the interval f0, 16g into sub­intervals of equal length with endpoints xi and we choose xi*[ fxi21, xig. The ith horizontal strip of the dam is approximated by a rectangle with height Dx and width wi, where, from similar triangles in Figure 3(b),

a 16 2 xi* −10 20 or a −16 2 xi* 2 −8 2 xi* 2

and so wi −2s15 1 ad −2(15 1 8 2 1 2 xi*) −46 2 xi* If Ai is the area of the ith strip, then Ai < wi Dx −s46 2 xi*d Dx If Dx is small, then the pressure Pi on the ith strip is almost constant and we can use Equation 1 to write Pi < 1000txi* The hydrostatic force Fi acting on the ith strip is the product of the pressure and the area: Fi −PiAi < 1000txi*s46 2 xi*d Dx Adding these forces and taking the limit as n l `, we obtain the total hydrostatic force on the dam:

F −lim nl ` o n

i−1 1000txi*s46 2 xi*d Dx −y 16 0 1000txs46 2 xd dx

−1000s9.8d y 16 0 s46x 2 x 2d dx −9800F23x 2 2 x 3 3G 0 16

< 4.43 3 107 N |  | n

In Example 1 we could have alternatively used the usual coordinate system with the origin centered at the bottom of the dam. The equation of the right edge of the dam is y −2x 2 30, so the width of a horizontal strip at position yi* is 2xi* −yi* 1 30. The depth there is 16 2 yi* and so the force on the dam is given by

F −1000s9.8d y 16 0 s y 1 30ds16 2 yd dy < 4.43 3 107 N 50 m

20 m

30 m FIGURE 2

(b) a 10

16-xi* 20 (a) x 16 0 _4 15

15

15 a 10

Îx xi*

FIGURE 3

EXAMPLE 2 Find the hydrostatic force on one end of a cylindrical drum with radius 1 m that is submerged in water 3 m deep.

SOLUTION In this example it is convenient to choose the axes as in Figure 4 so that the origin is placed at the center of the drum. Then the circle has a simple equation, x 2 1 y 2 −1. As in Example 1 we divide the circular region into horizontal strips of equal width. From the equation of the circle, we see that the length of a rectangle that approximates the ith strip is 2s1 2 syi*d2 and so the area of the ith strip is approximately Ai −2s1 2 syi*d2 Dy Because the mass density of water is −1000 kgym3g, the pressure on this strip (by Equation 1) is approximately gdi −s1000ds9.8ds2 2 yi*d

and so the force (pressure 3 area) on the strip is approximately

diAi −s1000ds9.8ds2 2 yi*d 2s1 2 syi*d2 Dy

The total force is obtained by adding the forces on all the strips and taking the limit:

F −lim n l` o n

i−1 s1000ds9.8ds2 2 yi*d 2s1 2 syi*d2 Dy

−19,600 y 1 21 s2 2 yd s1 2 y2 dy

−19,600 2 y | 21s1 2 y2 dy 2 19,600 y | 1 | 1 21 ys1 2 y2 dy

The second integral is 0 because the integrand is an odd function (see Theorem 5.5.7). The first integral can be evaluated using the trigonometric substitution y −1 sin , but it’s simpler to observe that it is the area of a semicircular disk with radius 1. Thus

F −39,200 y 1 21 s1 2 y2 dy −39,200 1 2 s1d2

−39,200 2 < 50,270 N |  | n

■ Moments and Centers of Mass Our main objective here is to find the point P on which a thin plate of any given shape bal­ances horizontally as in Figure 5. This point is called the center of mass (or center of grav­ity) of the plate. We first consider the simpler situation illustrated in Figure 6, where two masses m1 and m2 are attached to a rod of negligible mass on opposite sides of a fulcrum and at distances d1 and d2 from the fulcrum. The rod will balance if

2 m1d1 −m2 d2

This is an experimental fact discovered by Archimedes and called the Law of the Lever. (Think of a lighter person balancing a heavier one on a seesaw by sitting farther away from the center.) œ„„„„„„„ œ1-( yi*)@

x 0 y

3 2 di

≈+¥=1 yi* Îy

FIGURE 4

FIGURE 5

Now suppose that the rod lies along the x-axis with m1 at x1 and m2 at x2 and the center of mass at x. If we compare Figures 6 and 7, we see that d1 −x 2 x1 and d2 −x2 2 x and so Equation 2 gives m1sx 2 x1d −m2sx2 2 xd m1x 1 m2x −m1x1 1 m2x2

3 x −m1x1 1 m2x2 m1 1 m2 The numbers m1x1 and m2x2 are called the moments of the masses m1 and m2 (with respect to the origin), and Equation 3 says that the center of mass x is obtained by adding the moments of the masses and dividing by the total mass m −m1 1 m2.

0 ⁄ | –x | ¤

¤-x– m¡ m™ x –x-⁄

In general, if we have a system of n particles with masses m1, m2, . . . , mn located at the points x1, x2, . . . , xn on the x-axis, it can be shown similarly that the center of mass of the system is located at

4 x − o n

i−1 mixi

o n

i−1 mi − o n

i−1 mixi

m

where m −gmi is the total mass of the system, and the sum of the individual moments

M −o n

i−1 mixi

is called the moment of the system about the origin. Then Equation 4 could be rewritten as mx −M, which says that if the total mass were considered as being concentrated at the center of mass x, then its moment would be the same as the moment of the system. Now we consider a system of n particles with masses m1, m2, . . . , mn located at the points sx1, y1d, sx2, y2d, . . . , sxn, ynd in the xy-plane as shown in Figure 8. By analogy with the one-dimensional case, we define the moment of the system about the y-axis to be

5 My −o n

i−1 mixi

and the moment of the system about the x-axis as

6 Mx −o n

i−1 miyi

Then My measures the tendency of the system to rotate about the y-axis and Mx measures the tendency to rotate about the x-axis. As in the one-dimensional case, the coordinates sx, yd of the center of mass are given in terms of the moments by the formulas

7 x − My m y − Mx m m¡ m™ d¡

fulcrum d™

FIGURE 6

FIGURE 7

FIGURE 8 m£ m¡

m™ y

0 x ‹ y£ ⁄ ›

x2 ﬁ

where m −gmi is the total mass. Because mx −My and my −Mx, the center of mass sx, yd is the point where a single particle of mass m would have the same moments as the system.

EXAMPLE 3 Find the moments and center of mass of the system of objects that have masses 3, 4, and 8 at the points s21, 1d, s2, 21d, and s3, 2d, respectively. SOLUTION We use Equations 5 and 6 to compute the moments:

My −3s21d 1 4s2d 1 8s3d −29

Mx −3s1d 1 4s21d 1 8s2d −15

Since m −3 1 4 1 8 −15, we use Equations 7 to obtain

x −My m −29 15 y − Mx m −15 15 −1

Thus the center of mass is (1 14 15, 1). (See Figure 9.) n

Next we consider a flat plate (called a lamina) with uniform density that occupies a region 5 of the plane. We wish to locate the center of mass of the plate, which is called the centroid of 5. In doing so we use the following physical principles: the symmetry principle says that if 5 is symmetric about a line l, then the centroid of 5 lies on l. (If 5 is reflected about l, then 5 remains the same so its centroid remains fixed. But the only fixed points lie on l.) Thus the centroid of a rectangle is its center. Moments should be defined so that if the entire mass of a region is concentrated at the center of mass, then its moments remain unchanged. Also, the moment of the union of two nonoverlapping regions should be the sum of the moments of the individual regions. Suppose that the region 5 is of the type shown in Figure 10(a); that is, 5 lies between the lines x −a and x −b, above the x-axis, and beneath the graph of f, where f is a continuous function. We divide the interval fa, bg into n subintervals with endpoints x0, x1, . . . , xn and equal width Dx. We choose the sample point xi* to be the midpoint xi of the ith subinterval, that is, xi −sxi21 1 xidy2. This determines the approximation to 5 by rectangles shown in Figure 10(b). The centroid of the ith approximating rectangle Ri is its center Ci(xi, 1 2 fsxid). Its area is fsxid Dx, so its mass is density 3 area: fsxid Dx

The moment of Ri about the y-axis is the product of its mass and the distance from Ci to the y-axis, which is xi. Thus

MysRid −f fsxid Dxg xi − xi fsxid Dx

Adding these moments, we obtain the moment of the polygonal approximation to 5, and then by taking the limit as n l ` we obtain the moment of 5 itself about the y-axis:

My −lim nl ` o n

i−1 xi fsxid Dx − y b a x fsxd dx

In a similar fashion we compute the moment of Ri about the x-axis as the product of its mass and the distance from Ci to the x-axis (which is half the height of Ri):

MxsRid −f fsxid Dxg 1 | 2 fsxid − 1 | 2f fsxidg2 Dx y

0 x 8

4 3 center of mass

FIGURE 9

The centroid of a region 5 is determined solely by the shape of the region. If a plate of uniform density occupies 5, then its center of mass coincides with the centroid of 5. If, however, the density is not uniform, then typically the center of mass is at a different location. We will examine this situation in Section 15.4.

FIGURE 10 Ci”xi, f(xi)’

xi y

0 | a | b | x R¡ R™R£ xi_1 xi {xi, f(xi)} 1 2

(b) y

0 | a | b | x y=ƒ

(a)

Again we add these moments and take the limit to obtain the moment of 5 about the x-axis:

Mx −lim nl ` o n

i−1 1 2f fsxidg2 Dx − y a 1 | b | 2f fsxdg2 dx

Just as for systems of particles, the center of mass sx, yd of the plate is defined so that mx −My and my −Mx . But the mass of the plate is the product of its density and its area: m − A − y b a fsxd dx and so

x −My m − y b a xfsxd dx y b a fsxd dx −y b a xfsxd dx y b a fsxd dx

y −Mx m − y b a 1 2f fsxdg2 dx y b a fsxd dx −y b a 1 2f fsxdg2 dx y b a fsxd dx

Notice the cancellation of the ’s. When density is constant, the location of the center of mass is independent of the density. In summary, the center of mass of the plate (or the centroid of 5) with area A is located at the point sx, yd, where

8 x −1 A y b a xfsxd dx y −1 A y a 1 | b | 2f fsxdg2 dx

EXAMPLE 4 Find the center of mass of a semicircular plate of radius r with uniform density.

SOLUTION In order to use (8) we place the semicircle as in Figure 11 so that fsxd −sr 2 2 x 2 and a −2r, b −r. Here there is no need to use the formula to calculate x because, by the symmetry principle, the center of mass must lie on the y-axis, so x −0. The area of the semicircle is A −1 2 r 2, so y −1 A y 2r 1 | r | 2f fsxdg2 dx

− 1 1 2 r 2 1 2 y | 2r (sr 2 2 x 2 ) | r 2 dx

− 2 r 2 y r 0 sr 2 2 x 2d dx (since the integrand is even)

− 2 r 2Fr 2x 2 x 3 3G 0 r

− 2 r 2 2r 3 3 −4r 3 The center of mass is located at the point s0, 4rys3 dd. ■ x y

_r | 0 | r ”0, ’ 4r 3π y= r@-≈ œ„„„„„

FIGURE 11

EXAMPLE 5 Find the centroid of the region in the first quadrant bounded by the curves y −cos x, y −0, and x −0 . SOLUTION The area of the region is

A −y y2 0 cos x dx −sin xg0 y2 −1

so Formulas 8 give

x −1 A y y2 0 xfsxd dx −y y2 0 x cos x dx

−x sin xg 0 | y2 2 y | y2 0 sin x dx (by integration by parts)

− 2 2 1

y −1 A y y2 0 1 2f fsxdg2 dx −1 2 y y2 0 cos2x dx

−1 4 y y2 0 s1 1 cos 2xd dx −1 4fx 1 1 | 2 sin 2xg 0 | y2 | − 8

The centroid is ( 1 2 2 1, 1 8 ) < s0.57, 0.39d and is shown in Figure 12. ■

If the region 5 lies between two curves y −fsxd and y −tsxd, where fsxd > tsxd, as illustrated in Figure 13, then the same sort of argument that led to Formulas 8 can be used to show that the centroid of 5 is sx, yd, where

9 x −1 A y b a xf fsxd 2 tsxdg dx

y −1 A y b a 1 2hf fsxdg 2 2 ftsxdg 2j dx

(See Exercise 51.)

EXAMPLE 6 Find the centroid of the region bounded by the line y −x and the parabola y −x 2. SOLUTION The region is sketched in Figure 14. We take fsxd −x, tsxd −x 2, a −0, and b −1 in Formulas 9. First we note that the area of the region is

A −y | 0 sx 2 x 2d dx −x 2 | 1 | 2 2 x 3 3G 0 1 −1 6 FIGURE 12 x y 1

0 ” -1, ’ π 8 π 2

π 2 y=cos x

FIGURE 13 xi x y

0 a b y=ƒ

y=© 1 2 Ci”xi, f(xi)+g(xi)’

FIGURE 14 x y

0 ” , ’ 2 5 1 2 y=x

y=≈ (1, 1)

Therefore

x −1 A y | 0 xf fsxd 2 tsxdg dx −1 | 1 1 6 y 1 0 xsx 2 x 2d dx

−6 y 1 0 sx 2 2 x 3d dx −6F x 3 3 2 x 4 4G 0 1 −1 2

y −1 A y 1 0 1 2hf fsxdg2 2 ftsxdg2j dx −1 1 6 y 0 1 | 1 | 2sx 2 2 x 4d dx

−3F x 3 3 2 x 5 5G 0 1 −2 5

The centroid is ( 1 | 2, 2 | 5 ). ■

■ Theorem of Pappus We end this section by showing a surprising connection between centroids and volumes of revolution.

Theorem of Pappus Let 5 be a plane region that lies entirely on one side of a line l in the plane. If 5 is rotated about l, then the volume of the resulting solid is the product of the area A of 5 and the distance d traveled by the centroid of 5. This theorem is named after the Greek mathematician Pappus of Alexandria, who lived in the fourth century ad.

PROOF We give the proof for the special case in which the region lies between y −fsxd and y −tsxd as in Figure 13 and the line l is the y-axis. Using the method of cylindrical shells (see Section 6.3), we have

V −y b a 2 xf fsxd 2 tsxdg dx −2 y b a xf fsxd 2 tsxdg dx

−2 sxAd (by Formulas 9)

−s2 xdA −Ad

where d −2 x is the distance traveled by the centroid during one rotation about the y-axis. n

EXAMPLE 7 A torus is formed by rotating a circle of radius r about a line in the plane of the circle that is a distance R s. rd from the center of the circle (see Figure 15). Find the volume of the torus. SOLUTION The circle has area A − r 2. By the symmetry principle, its centroid is its center and so the distance traveled by the centroid during a rotation is d −2 R. Therefore, by the Theorem of Pappus, the volume of the torus is V −Ad −s2 Rds r 2d −2 2r 2R n

The method of Example 7 should be compared with the method of Exercise 6.2.75. FIGURE 15 r R r

8.3 Exercises

1. An aquarium 1.5 m long, 0.5 m wide, and 1 m deep is full of water. Find (a) the hydrostatic pressure on the bottom of the aquarium, (b) the hydrostatic force on the bottom, and (c) the hydrostatic force on one end of the aquarium. 2. A tank is 8 m long, 4 m wide, 2 m high, and contains kero­ sene with density 820 kgym3 to a depth of 1.5 m. Find (a) the hydrostatic pressure on the bottom of the tank, (b) the hydro­ static force on the bottom, and (c) the hydrostatic force on one end of the tank. 3–11 A vertical plate is submerged (or partially submerged) in

the plate by a Riemann al and evaluate it.

1 m

2.5 m 1 m

3 m 0.5 m

4 m

8 m 12 m 4 m

6 m

4 m m 1 m

2 m

m 1 0.

2a 2a

a h 12. A vertical dam has a semicircular gate as shown in the figure. Find the hydrostatic force against the gate.

12 m 2 m

4 m water level

13. A tanker truck transports gasoline in a horizontal cylindrical tank with diameter 2.5 m and length 12 m. If the tank is full of gasoline with density 753 kgym3, compute the force exerted on one end of the tank.

Rihardzz / Shutterstock.com

14. A trough with a trapezoidal cross-section, as shown in the figure, contains vegetable oil with density 925 kgym3. (a) Find the hydrostatic force on one end of the trough if it is completely full of oil. (b) Compute the force on one end if the trough is filled to a depth of 1.2 m.

3 m 6 m 2 m

15. A cube with 20-cm-long sides is sitting on the bottom of an aquarium in which the water is one meter deep. Find the hydrostatic force on (a) the top of the cube and (b) one of the sides of the cube. 16. A dam is inclined at an angle of 30° from the vertical and has the shape of an isosceles trapezoid 30 m wide at the top and 15 m wide at the bottom and with a slant height of 20 m. Find the hydrostatic force on the dam when the water level is at the top of the dam.

25–28 Visually estimate the location of the centroid of the region shown. Then find the exact coordinates of the centroid. 25. 

x y

0 2 4 2x+y=4 26. 

1 x y y=´

0 _1

27. 

x y

0 2 y=!™≈ 28. 

x y

0 2 y= 1 x

1

29–33 Find the centroid of the region bounded by the given curves. 29. y −x 2, x −y 2 30. y −2 2 x 2, y −x 31. y −sin 2x, y −sin x, 0 < x < y3 32. y −x 3, x 1 y −2, y −0 33. x 1 y −2, x −y 2

34–35 Calculate the moments Mx and My and the center of mass of a lamina with the given density and shape. 34.  −4 35.  −6

x y

0 2 3

x y

0 4 4

_2

36. Use Simpson’s Rule to estimate the centroid of the region shown.

2 4

x y

0 | 2 | 4 | 6 | 8 17. A swimming pool is 10 m wide and 20 m long and its bot­ tom is an inclined plane, the shallow end having a depth of 1 m and the deep end, 3 m. If the pool is full of water, find the hydro­static force on (a) each of the four sides and (b) the bot­ tom of the pool.

18. Suppose that a plate is immersed vertically in a fluid with density and the width of the plate is wsxd at a depth of x meters beneath the surface of the fluid. If the top of the plate is at depth a and the bottom is at depth b, show that the hydrostatic force on one side of the plate is

F −y b a txwsxd dx

19. A metal plate was found submerged vertically in seawater, which has density 1000 kgym3. Measurements of the width of the plate were taken at the indicated depths. Use the formula in Exercise 18 and Simpson’s Rule to estimate the force of the water against the plate.

Depth (m) | 2.1 | 2.3 | 2.4 | 2.5 | 2.6 | 2.7 | 2.8

Plate width (m) | 0.4 | 0.5 | 1.0 | 1.2 | 1.1 | 1.3 | 1.3

20. (a) Use the formula in Exercise 18 to show that F −s txdA where x is the x-coordinate of the centroid of the plate and A is its area. This equation shows that the hydrostatic force against a vertical plane region is the same as if the region were horizontal at the depth of the centroid of the region. (b) Use the result of part (a) to give another solution to Exercise 10.

21–22 Point-masses mi are located on the x-axis as shown. Find the moment M of the system about the origin and the center of mass x.

21.  0 | 10 | 30 | x m¡=6 m™=9

22. 0 | 2 | 8 | x m™=15 m£=20 _3 m¡=12

23–24 The masses mi are located at the points Pi. Find the moments Mx and My and the center of mass of the system. 23. m1 −5, m2 −8, m3 −7; P1s3, 1d, P2s0, 4d, P3s25, 22d

24. m1 −4, m2 −3, m3 −6, m4 −3; P1s6, 1d, P2s3, 21d, P3s22, 2d, P4s22, 25d

37. Find the centroid of the region bounded by the curves y −x 3 2 x and y −x 2 2 1. Sketch the region and plot the centroid to see if your answer is reasonable.

38. Use a graph to find approximate x-coordinates of the points of intersection of the curves y −e x and y −2 2 x 2. Then find (approximately) the centroid of the region bounded by these curves.

39. Prove that the centroid of any triangle is located at the point of intersection of the medians. [Hints: Place the axes so that the vertices are sa, 0d, s0, bd, and sc, 0d. Recall that a median is a line segment from a vertex to the midpoint of the opposite side. Recall also that the medians intersect at a point two-thirds of the way from each vertex (along the median) to the opposite side.]

40–41 Find the centroid of the region shown, not by integration, but by locating the centroids of the rectangles and triangles (from Exercise 39) and using additivity of moments. 40.

x y

_1 | 0 | 1 | 2 1 2 41.

42. A rectangle 5 with sides a and b is divided into two parts 51 and 52 by an arc of a parabola that has its vertex at one corner of 5 and passes through the opposite corner. Find the centroids of both 51 and 52.

x y

0 a 5™

¡ b

43. If x is the x-coordinate of the centroid of the region that lies under the graph of a continuous function f, where a < x < b, show that

y b a scx 1 dd f sxd dx −scx 1 ddy b a f sxd dx

44–46 Use the Theorem of Pappus to find the volume of the given solid. 44. A sphere of radius r (Use Example 4.)

45. A cone with height h and base radius r ;

x y

_1 | 0 | 1

_1 2 1 2

_2 46. The solid obtained by rotating the triangle with vertices s2, 3d, s2, 5d, and s5, 4d about the x-axis

x y

0

47. Centroid of a Curve The centroid of a curve can be found by a process similar to the one we used for finding the cen­ troid of a region. If C is a curve with length L, then the cen­ troid is sx, yd where x −s1yLd y x ds and y −s1yLd y y ds. Here we assign appropriate limits of integration, and ds is as defined in Sections 8.1 and 8.2. (The centroid often doesn’t lie on the curve itself. If the curve were made of wire and placed on a weightless board, the centroid would be the bal­ ance point on the board.) Find the centroid of the quartercircle y −s16 2 x 2 , 0 < x < 4.

48–49 The Second Theorem of Pappus The Second Theorem of Pappus is in the same spirit as Pappus’s Theorem discussed in this section, but for surface area rather than volume: let C be a curve that lies entirely on one side of a line l in the plane. If C is rotated about l, then the area of the resulting surface is the product of the arc length of C and the distance traveled by the centroid of C (see Exercise 47). 48. (a) Prove the Second Theorem of Pappus for the case where C is given by y −f sxd, f sxd > 0, and C is rotated about the x-axis. (b) Use the Second Theorem of Pappus to compute the surface area of the half-sphere obtained by rotating the curve from Exercise 47 about the x-axis. Does your answer agree with the one given by geometric formulas?

49. Use the Second Theorem of Pappus to find the surface area of the torus in Example 7.

50. Let 5 be the region that lies between the curves y −x m y −x n 0 < x < 1 where m and n are integers with 0 < n , m. (a) Sketch the region 5. (b) Find the coordinates of the centroid of 5. (c) Try to find values of m and n such that the centroid lies outside 5.

51. Prove Formulas 9.
