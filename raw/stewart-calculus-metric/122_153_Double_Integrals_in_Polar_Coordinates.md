# 15.3 Double Integrals in Polar Coordinates

77. y Dy s2x 1 3yd dA, D is the rectangle 0 < x < a, 0 < y < b 78. y Dy s2 1 x 2y 3 2 y 2sin xd dA, D −hsx, yd | | x| 1 | y| < 1j 79. y Dy (ax 3 1 by 3 1 sa 2 2 x 2 ) dA, D −f2a, ag 3 f2b, bg

80 – 81 Mean Value Theorem for Double Integrals The Mean Value Theorem for double integrals says that if f is a continuous function on a plane region D that is of type I or type II, then there exists a point sx0, y0d in D such that y Dy f sx, yd dA −f sx0, y0d AsDd 80. Use the Extreme Value Theorem (14.7.8) and Property 15.2.10 of integrals to prove the Mean Value Theorem for double integrals. (Use the proof of the single-variable version in Section 6.5 as a guide.)

81. Suppose that f is continuous on a disk that contains the point sa, bd. Let Dr be the closed disk with center sa, bd and radius r. Use the Mean Value Theorem for double integrals to show that

lim r l 0 1 r 2 y Dr y f sx, yd dA −f sa, bd

82. Graph the solid bounded by the plane x 1 y 1 z −1 and the paraboloid z −4 2 x 2 2 y 2 and find its exact volume. (Use a computer algebra system to find the equations of the boundary curves of the region of integration and to evaluate the double integral.)

Double Integrals in Polar Coordinates Suppose that we want to evaluate a double integral yyR fsx, yd dA, where the region R is a circular disk centered at the origin. In this case the description of R in terms of rectangular coordinates is rather complicated, but R is readily described using polar coor­ dinates. In general, if R is a region that is more easily described using polar coordinates, it is often advantageous to evaluate the double integral by first converting it to polar coordinates.

■ Review of Polar Coordinates Polar coordinates were introduced in Section 10.3. Recall from Figure 1 that the polar coordinates sr, d of a point are related to the rectangular coordinates sx, yd of that point by the equations

r 2 −x 2 1 y 2 x −r cos y −r sin

Equations of circles centered at the origin are particularly simple in polar coordinates. The unit circle has equation r −1; the region enclosed by this circle is shown in Figure 2(a). Figure 2(b) illustrates another region that is conveniently described in polar coordinates.

x 0 y

R ≈+¥=1

(a) R=s(r, ¨) | 0¯r¯1, 0¯¨¯2πd x 0 y

R ≈+¥=4

≈+¥=1

(b) R=s(r, ¨) | 1¯r¯2, 0¯¨¯πd 15.3

O y

x ¨ x y r P(r, ¨)=P(x, y)

FIGURE 1

FIGURE 2

You may wish to review Table 10.3.1 for other common curves suitably described in polar coordinates.

■ Double Integrals in Polar Coordinates The regions in Figure 2 are special cases of a polar rectangle R −hsr, d | a < r < b, < < j which is shown in Figure 3. In order to compute the double integral yyR fsx, yd dA, where R is a polar rectangle, we divide the interval fa, bg into m subintervals fri21, rig of equal width Dr −sb 2 adym and we divide the interval f , g into n subintervals f j21, jg of equal width D −s 2 dyn. Then the circles r −ri and the rays − j divide the polar rectangle R into the small polar rectangles Rij shown in Figure 4.

r=ri-1

O ∫ å r=a ¨=å ¨=∫ r=b

R Î¨ ¨=¨j

(ri*, ¨j*)

r=ri Rij

O ¨=¨j-1

FIGURE 3 Polar rectangle FIGURE 4 Dividing R into polar subrectangles

The “center” of the polar subrectangle Rij −hsr, d | ri21 < r < ri, j21 < < jj has polar coordinates ri* −1 2sri21 1 rid j* −1 2s j21 1 jd We compute the area of Rij using the fact that the area of a sector of a circle with radius r and central angle is 1 2r 2 . Subtracting the areas of two such sectors, each of which has central angle D − j 2 j21, we find that the area of Rij is DAi −1 | 2ri | 2D 2 1 | 2ri21 | 2 D −1 | 2 sri | 2 2 ri21 2 d D −1 2 sri 1 ri21dsri 2 ri21d D −ri* Dr D Although we have defined the double integral yyR fsx, yd dA in terms of ordinary rectangles, it can be shown that, for continuous functions f, we always obtain the same answer using polar rectangles. The rectangular coordinates of the center of Rij are sri* cos j*, ri* sin j*d, so a typical Riemann sum is

1 o m

i−1 o n

j−1 fsri* cos j*, ri* sin j*d DAi −o m

i−1 o n

j−1 fsri* cos j*, ri* sin j*d ri* Dr D

If we write tsr, d −r fsr cos , r sin d, then the Riemann sum in Equation 1 can be written as o m

i−1 o n

j−1 tsri*, j*d Dr D Compare Figure 4 with Figure 15.1.3.

which is a Riemann sum for the double integral

y  y b a tsr, d dr d Therefore we have

y | Ry fsx, yd dA −lim | m, nl ` o | m i−1 o n

j−1 fsri* cos j*, ri* sin j*d DAi

−lim m, nl ` o m

i−1 o n

j−1 tsri*, j*d Dr D −y  y b a tsr, d dr d

−y  y b a fsr cos , r sin d r dr d

2 Change to Polar Coodinates in a Double Integral If f is continuous on a polar rectangle R given by 0 < a < r < b, < < , where 0 <  2 < 2, then y Ry fsx, yd dA −y  y b a fsr cos , r sin d r dr d

The formula in (2) says that we convert from rectangular to polar coordinates in a double integral by writing x −r cos and y −r sin , using the appropriate limits of integration for r and , and replacing dA by r dr d . Be careful not to forget the additional factor r on the right side of Formula 2. A classical method for remembering this is shown in Figure 5, where the “infinitesimal” polar rectangle can be thought of as an ordinary rectangle with dimensions r d and dr and therefore has “area” dA −r dr d .

EXAMPLE 1 Evaluate yyR s3x 1 4y 2d dA, where R is the region in the upper half-plane bounded by the circles x 2 1 y 2 −1 and x 2 1 y 2 −4. SOLUTION The region R can be described as R −hsx, yd | y > 0, 1 < x 2 1 y 2 < 4j It is the half-ring shown in Figure 2(b), and in polar coordinates it is given by 1 < r < 2, 0 < < . Therefore, by Formula 2,

y | Ry s3x 1 4y 2d dA −y | 0 y | 2 1 f3sr cos d 1 4sr sin d2g r dr d

−y | 0 y | 2 1 s3r 2 cos 1 4r 3 sin2 d dr d

−y 0 fr 3 cos 1 r 4 sin2 gr−1 r−2 d −y 0 s7 cos 1 15 sin2 d d

−y | 0 f7 cos 1 15 | 2 s1 2 cos 2 dg d −7 sin 1 15 2 2 15 4 sin 2 G 0 −15 2  ■ O d¨

r d¨ dr dA

r

FIGURE 5

Here we use the trigonometric identity sin2 −1 2s1 2 cos 2 d See Section 7.2 for advice on integrating trigonometric functions.

EXAMPLE 2 Evaluate the double integral y | 21 y | 1 | s12x2 0 sx 2 1 y 2d dy dx

SOLUTION This iterated integral is a double integral over the region R shown in Figure 6 and described by R −hsx, yd | 21 < x < 1, 0 < y < s1 2 x2j The region is a half-disk, so it is more simply described in polar coordinates: R −hsr, d | 0 < < , 0 < r < 1j Therefore we have y | 21 y | 1 | s12x2 0 sx 2 1 y 2d dy dx −y | 0 y | 1 0 sr 2d r dr d

−y 0 F r 4 4G r−1

r−0 d −1 | 4 y | 0 d − 4  ■

EXAMPLE 3 Find the volume of the solid bounded by the plane z −0 and the paraboloid z −1 2 x 2 2 y 2. SOLUTION If we put z −0 in the equation of the paraboloid, we get x 2 1 y 2 −1. This means that the plane intersects the paraboloid in the circle x 2 1 y 2 −1, so the solid lies under the paraboloid and above the circular disk D given by x 2 1 y 2 < 1 [see Figures 7 and 2(a)]. In polar coordinates D is given by 0 < r < 1, 0 < < 2. Since 1 2 x 2 2 y 2 −1 2 r 2, the volume is V −y | Dy s1 2 x 2 2 y 2d dA −y | 0 y | 2 | 1 0 s1 2 r 2d r dr d

−y | 0 d y | 2 | 1 0 sr 2 r 3d dr −2F r 2 2 2 r 4 4G 0 1 − 2  ■

In Example 3, if we had used rectangular coordinates instead of polar coordinates, we would have obtained V −y | Dy s1 2 x 2 2 y 2d dA −y | 21 y | 1 | s12x2 2s12x2 s1 2 x 2 2 y 2d dy dx

which is not easy to evaluate because it involves finding y s1 2 x 2d3y2 dx.

What we have done so far can be extended to the more complicated type of region shown in Figure 8. It’s similar to the type II rectangular regions we considered in Section 15.2. In fact, by combining Formula 2 in this section with Formula 15.2.4, we obtain the following formula.

3 If f is continuous on a polar region of the form D −hsr, d | < < , h1s d < r < h2s dj

then y Dy fsx, yd dA −y  y h2s d h1s d fsr cos , r sin d r dr d x 0 y

R 1 | y=œ„„„„„ | 1-≈

1

FIGURE 6

0

D y (0, 0, 1)

x z

FIGURE 7

O ∫ å r=h¡(¨) ¨=å ¨=∫ r=h™(¨)

D

FIGURE 8 D=s(r, ¨) | å¯¨¯∫, h¡(¨)¯r¯h™(¨)d

In particular, taking fsx, yd −1, h1s d −0, and h2s d −hs d in this formula, we see that the area of the region D bounded by − , −, and r −hs d is AsDd −y Dy 1 dA −y  y hs d 0 r dr d

−y  F r 2 2G 0 hs d d −y 1 |  | 2fhs dg2 d

and this agrees with Formula 10.4.3.

EXAMPLE 4 Use a double integral to find the area enclosed by one loop of the four-leaved rose r −cos 2 . SOLUTION From the sketch of the curve in Figure 9, we see that a loop is given by the region D −hsr, d | 2y4 < < y4, 0 < r < cos 2 j So the area is AsDd −y | Dy dA −y | 2y4 y | y4 | cos 2 0 r dr d

−y | 2y4 f 1 | y4 | 2r 2g0 | cos 2 d −1 2 y y4 2y4 cos2 2 d

−1 4 y 2y4 s1 1 cos 4 d d −1 | y4 | 4f 1 1 | 4 sin 4 g2y4 | y4 | − 8  ■

EXAMPLE 5 Find the volume of the solid that lies under the paraboloid z −x 2 1 y 2, above the xy-plane, and inside the cylinder x 2 1 y 2 −2x. SOLUTION The solid lies above the disk D whose boundary circle has equation x 2 1 y 2 −2x or, after completing the square, sx 2 1d2 1 y 2 −1 (See Figures 10 and 11.) In polar coordinates we have x 2 1 y 2 −r 2 and x −r cos , so the boundary circle x 2 1 y 2 −2x becomes r 2 −2r cos , or r −2 cos . Thus the disk D is given by D −hsr, d | 2y2 < < y2, 0 < r < 2 cos j and, by Formula 3, we have

V −y | Dy sx 2 1 y 2d dA −y | 2y2 y | y2 | 2 cos 0 r 2 r dr d −y y2

2y2 F r 4 4G 0 2 cos d

−4 y | 2y2 cos4 d −8 y | y2 | y2 0 cos4 d −8 y y2

0 S 1 1 cos 2 2 D 2 d

−2 y y2 0 f1 1 2 cos 2 1 1 2s1 1 cos 4 dg d

−2f 3 2 1 sin 2 1 1 8 sin 4 g0 y2 −2S 3 2DS 2D −3 2  ■ ¨=π 4

¨=_π 4

FIGURE 9

0 y

x 1 2 D (x-1)@+¥=1 (or r=2 cos ¨)

FIGURE 10

z=≈+¥

(x-1)@+¥=1

2 z

y x

FIGURE 11

15.3 Exercises

1–6 A region R is shown. Decide whether to use polar coordinates or rectangular coordinates and write yyR f sx, yd dA as an iterated integral, where ­f is an arbitrary continuous function on R. 1.

0 4

_4 y

x R 2.

_1 | 0 | 1 1 y

x R

3.

_3 | _1 | 0 | 1 | 3 y

x R 4.

0 3 y

x R

_3

5.

_2 | 0 | 2 1 y

x R 6.

0 | 8 | 10 10 8 y

x R

7–8 Sketch the region whose area is given by the integral and evaluate the integral. 7. y y4 y | 3y4 | 2 1 r dr d 8. y y2 y 2 sin 0 r dr d

9–16 Evaluate the given integral by changing to polar coordinates. 9. yyD x 2y dA, where D is the top half of the disk with center the origin and radius 5 10. yyR s2x 2 yd dA, where R is the region in the first quadrant enclosed by the circle x 2 1 y 2 −4 and the lines x −0 and y −x 11. yyR sinsx 2 1 y 2d dA, where R is the region in the first quadrant between the circles with center the origin and radii 1 and 3

12. y | Ry | y 2 x 2 1 y 2 dA, where R is the region that lies between the circles x 2 1 y 2 −a2 and x 2 1 y 2 −b2 with 0 , a , b 13. yyD e2x22y2 dA, where D is the region bounded by the semicircle x −s4 2 y 2 and the y-axis 14. yyD cos sx 2 1 y 2 dA, where D is the disk with center the origin and radius 2 15. yyR arctans yyxd dA, where R −hsx, yd | 1 < x 2 1 y 2 < 4, 0 < y < xj 16. yyD x dA, where D is the region in the first quadrant that lies between the circles x 2 1 y 2 −4 and x 2 1 y 2 −2x

17–22 Use a double integral to find the area of the region D. 17.

D r=1-cos ¨

r=1+cos ¨ 18.

D r=œ„¨„

19.

D

r=cos ¨ r=sin ¨ 20.

D

r@=cos 2¨ r=1/œ„2

21. D is the loop of the rose r −sin 3 in the first quadrant. 22. D is the region inside the circle sx 2 1d2 1 y 2 −1 and outside the circle x 2 1 y 2 −1.

23–24 (a) Set up an iterated integral in polar coordinates for the volume of the solid under the surface and above the region D. (b) Evaluate the iterated integral to find the volume of the solid. 23. z

y z=1+xy

D

≈+¥=4, z=0

24.

≈+¥=1, z=0

≈+¥=4, z=0 z=≈+¥

D y x z

25–28 (a) Set up an iterated integral in polar coordinates for the volume of the solid under the graph of the given function and above the region D. (b) Evaluate the iterated integral to find the volume of the solid. 25. f sx, yd −y 26. f sx, yd −xy 2

0 y

x D ≈+¥=9

x D

0 | 2 | 3 y

r=3

r=2 2 3

27. f sx, yd −x 28. f sx, yd −1

x D

0 y r=sin ¨

x D

0 y r=1+cos ¨

29–37 Use polar coordinates to find the volume of the given solid. 29. Under the paraboloid z −x 2 1 y 2 and above the disk x 2 1 y 2 < 25

30. Below the cone z −sx 2 1 y 2 and above the ring 1 < x 2 1 y 2 < 4

31. Below the plane 2x 1 y 1 z −4 and above the disk x 2 1 y 2 < 1 32. Inside the sphere x 2 1 y 2 1 z 2 −16 and outside the cylinder x 2 1 y 2 −4

33. A sphere of radius a 34. Bounded by the paraboloid z −1 1 2x 2 1 2y 2 and the plane z −7 in the first octant 35. Above the cone z −sx 2 1 y 2 and below the sphere x 2 1 y 2 1 z2 −1 36. Bounded by the paraboloids z −6 2 x 2 2 y 2 and z −2x 2 1 2y 2 37. Inside both the cylinder x 2 1 y 2 −4 and the ellipsoid 4x 2 1 4y 2 1 z2 −64

38. (a) A cylindrical drill with radius r1 is used to bore a hole through the center of a sphere of radius r2. Find the volume of the ring-shaped solid that remains. (b) Express the volume in part (a) in terms of the height h of the ring. Notice that the volume depends only on h, not on r1 or r2.

39–42 Evaluate the iterated integral by converting to polar coordinates. 39. y 0 y | 2 | s42x2 0 e2x 22y 2 dy dx 40. y 0 y | a | sa22y2 2sa22y2 s2x 1 yd dx dy

41. y 0 y | 1y2 | s12y2 s3 y xy 2 dx dy

42. y 0 y | 2 | s2x2x2 0 sx 2 1 y 2 dy dx

43–44 Express the double integral in terms of a single integral with respect to r. Then use a calculator (or computer) to evaluate the integral correct to four decimal places. 43. yyD e sx21y2d2 dA, where D is the disk with center the origin and radius 1

44. yyD xys1 1 x 2 1 y 2 dA, where D is the portion of the disk x 2 1 y 2 < 1 that lies in the first quadrant

45. A swimming pool is circular with a 10-meter diameter. The depth is constant along east-west lines and increases linearly from 1 m at the south end to 2 m at the north end. Find the volume of water in the pool.

46. An agricultural sprinkler distributes water in a circular pattern of radius 50 m. It supplies water to a depth of e2r meters per hour at a distance of r meters from the sprinkler. (a) If 0 , R < 50, what is the total amount of water supplied per hour to the region inside the circle of radius R centered at the sprinkler? (b) Determine an expression for the average amount of water per hour per square meter supplied to the region inside the circle of radius R.

47. Find the average value of the function f sx, yd −1ysx 2 1 y2 on the annular region a 2 < x 2 1 y2 < b2, where 0 , a , b.
