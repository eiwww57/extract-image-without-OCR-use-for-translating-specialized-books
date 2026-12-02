# 15.8 Triple Integrals in Spherical Coordinates

Triple Integrals in Spherical Coordinates

Another useful coordinate system in three dimensions is the spherical coordinate system. It simplifies the evaluation of triple integrals over regions bounded by spheres or cones.

■ Spherical Coordinates The spherical coordinates s, , d of a point P in space are shown in Figure 1, where  −|OP| is the distance from the origin to P, is the same angle as in cylindrical coordi­nates, and is the angle between the positive z-axis and the line segment OP. Note that

 > 0 0 < <

The spherical coordinate system is especially useful in problems where there is symmetry about a point, and the origin is placed at this point. For example, the sphere with center the origin and radius c has the simple equation  −c (see Figure 2): this is the reason for the name “spherical” coordinates. The graph of the equation −c is a vertical half-plane (see Figure 3), and the equation −c represents a half-cone with the z@axis as its axis (see Figure 4).

0 c 0 0 c

0<c<π/2 0 c

π/2<c<π z

x y z

x y z

y

x z

y

x

FIGURE 2  −c, a sphere FIGURE 3 −c, a half-plane FIGURE 4 −c, a half-cone

The relationship between rectangular and spherical coordinates can be seen from Fig­ ure 5. From triangles OPQ and OPP9 we have

z − cos r − sin

But x −r cos and y −r sin , so to convert from spherical to rectangular coordinates, we use the equations

1 x − sin cos y − sin sin z − cos

Also, the distance formula shows that

2 2 −x 2 1 y 2 1 z2

We use this equation in converting from rectangular to spherical coordinates.

EXAMPLE 1 The point s2, y4, y3d is given in spherical coordinates. Plot the point and find its rectangular coordinates. 15.8

P(∏, ¨, ˙)

O z

∏

¨ ˙

x y

FIGURE 1 The spherical coordinates of a point

P(x, y, z) P(∏, ¨, ˙)

Pª(x, y, 0) O ¨

y x z ˙

r ∏

x y z

˙ Q

FIGURE 5

SOLUTION We plot the point in Figure 6. From Equations 1 we have

x − sin cos −2 sin 3 cos 4 −2S s3 2 DS 1 s2 D −Î 3 2

y − sin sin −2 sin 3 sin 4 −2S s3 2 DS 1 s2 D −Î 3 2 z − cos −2 cos | 3 −2(1 | 2) −1

Thus the point s2, y4, y3d is (s3y2 , s3y2 , 1) in rectangular coordinates. ■

EXAMPLE 2 The point (0, 2s3 , 22) is given in rectangular coordinates. Find spherical coordinates for this point. SOLUTION From Equation 2 we have  −sx 2 1 y 2 1 z 2 −s0 1 12 1 4 −4 and so Equations 1 give cos −z  −22 4 −21 2 −2 3

cos − x  sin −0 − 2 (Note that ± 3y2 because y −2s3 . 0.) Therefore spherical coordinates of the given point are s4, y2, 2y3d. ■

■ Triple Integrals in Spherical Coordinates In the spherical coordinate system the counterpart of a rectangular box is a spherical wedge E −5s, , d | a <  < b, < < , c < < d 6 where a > 0 and  2 < 2, and d 2 c < . Although we defined triple integrals by dividing solids into small boxes, it can be shown that dividing a solid into small spherical wedges always gives the same result. So we divide E into smaller spherical wedges Eijk by means of equally spaced spheres  −i, half-planes − j, and half-cones − k. Figure 7 shows that Eijk is approximately a rectangular box with dimensions D, i D (arc of a circle with radius i, angle D ), and i sin k D (arc of a circle with radius i sin k, angle D ). So an approximation to the volume of Eijk is given by DVijk < sDdsi D dsi sin k D d −i 2 sin k D D D z

0

x y

ri=∏i sin ˙k ri Î¨=∏i sin ˙k Î¨ ∏i Î˙ ∏i sin ˙k Î¨ Î∏

Î˙ ˙k

Î¨

(a) A spherical wedge ∏i

(b) Side view (c) Top view Î¨

x y

ri =∏i sin ˙k ri Î¨=∏i sin ˙k Î¨ 0 z

Î˙ ˙k ∏i Î∏

∏i Î˙

ri =∏i sin ˙k

FIGURE 7 0 2 π 3

π 4 (2, π/4, π/3) z

x y

FIGURE 6

WARNING There is not universal agreement on the notation for spherical coordinates. Most books on physics reverse the meanings of and and use r in place of .

In fact, it can be shown, with the aid of the Mean Value Theorem (Exercise 51), that the volume of Eijk is given exactly by

DVijk − ~ i 2 sin | ~ | k D D D

where s | ~ | i, | ~ | j, | ~ kd is some point in Eijk. Let sx ijk*, y ijk* , zijk* d be the rectangular coordinates of this point. Then

y y Ey fsx, y, zd dV − lim l, m, n l ` o l

i−1 o m

j−1 o n

k−1 fsxijk* , yijk* , zijk* d DVijk

− lim l, m, n l ` o l i−1o m j−1o n

k−1 fs | ~ | i sin | ~ | k cos | ~ | j ,  | ~ | i sin | ~ | k sin | ~ | j ,  | ~ | i cos | ~ | k d  | ~ i 2 sin | ~ | k D D D

But this sum is a Riemann sum for the function Fs, , d −f s sin cos ,  sin sin ,  cos d 2 sin

Consequently, we have arrived at the following formula for triple integration in spheri­ cal coordinates.

3 y y Ey fsx, y, zd dV −y | c y | d  y b a fs sin cos ,  sin sin ,  cos d 2 sin d d d

where E is a spherical wedge given by E −5s, , d | a <  < b, < < , c < < d 6 Formula 3 says that we convert a triple integral from rectangular coordinates to spheri­ cal coordinates by writing

x − sin cos y − sin sin z − cos using the appropriate limits of integration and replacing dV by 2 sin d d d . This is illustrated in Figure 8. This formula can be extended to include more general spherical regions such as E −5s, , d | < < , c < < d, t1s , d <  < t2s , d6 In this case the formula is the same as in (3) except that the limits of integration for  are t1s , d and t2s , d. Usually, spherical coordinates are used in triple integrals when surfaces such as cones and spheres form the boundary of the region of integration.

EXAMPLE 3 Evaluate yyyB esx21y21z2d3/2 dV, where B is the unit ball: B −5sx, y, zd | x 2 1 y 2 1 z2 < 16 SOLUTION Since the boundary of B is a sphere, we use spherical coordinates: B −5s, , d | 0 <  < 1, 0 < < 2, 0 < < 6 In addition, spherical coordinates are appropriate because x 2 1 y 2 1 z2 −2 FIGURE 8 Volume element in spherical coordinates: dV −2 sin d d d z

0

x y ∏ d˙ ∏sin ˙ Î¨ d∏

d˙ ˙

d¨ ∏

Thus (3) gives y y By esx 21y21z2d3/2 dV −y 0 y 2 0 y 1 0 es 2d3y22 sin d d d

−y | 0 sin d y | 0 d y | 2 | 1 0 2e 3 d −f2cos g0 | s2d f1 | 3 e 3g0 | 1−4 3 se 2 1d ■

NOTE It would have been extremely awkward to evaluate the integral in Example 3 without spherical coordinates. In rectangular coordinates the iterated integral would have been y | 21 y | 1 | 2s12x 2 y | s12x 2 | s12x 22y 2 2s12x 22y 2 esx 21y21z2d3/2 dz dy dx EXAMPLE 4 Use spherical coordinates to find the volume of the solid that lies above the cone z −sx 2 1 y 2 and below the sphere x 2 1 y 2 1 z2 −z. (See Figure 9.) SOLUTION Notice that the sphere passes through the origin and has center (0, 0, 1 2). We write the equation of the sphere in spherical coordinates as 2 − cos or  −cos The equation of the cone can be written as  cos −s2 sin 2 cos 2 1 2 sin 2 sin 2 − sin This gives sin −cos , or −y4. Therefore the description of the solid E in spherical coordinates is E −5s, , d | 0 < < 2, 0 < < y4, 0 <  < cos 6 Figure 10 shows how E is swept out if we integrate first with respect to , then , and then . The volume of E is VsEd −y y | Ey dV −y | 0 y | 2 | y4 0 y cos 0 2 sin d d d

−y | 0 d y | 2 | y4 0 sin F 3 3G −0 −cos d

−2 3 y y4 0 sin cos3 d −2 3 F2 cos4 4 G 0 y4 − 8

¨ varies from 0 to 2π. z

y x z

y x ∏ varies from 0 to cos ˙ while ˙ and ¨ are constant. z

y x ˙ varies from 0 to π/4 while¨ is constant. FIGURE 10  ■ (0, 0, 1) ≈+¥+z@=z

z=œ„„„„„ ≈+¥ π 4

y x z

FIGURE 9

15.8 Exercises

1–2 Plot the point whose spherical coordinates are given. Then find the rectangular coordinates of the point. 1. (a) s2, 3y4, y2d (b) s4, 2y3, y4d

2. (a) s5, y2, y3d (b) s6, 0, 5y6d

3–4 Change from rectangular to spherical coordinates. 3. (a) s3, 3, 0d | (b) (1, 2s3 , 2 s3 | )

4. (a) s0, 4, 24d | (b) (22, 2, 2 s6 | )

5–6 Describe in words the surface whose equation is given. 5. −3y4 6.  2 2 3 1 2 −0

7–8 Identify the surface whose equation is given. 7.  cos −1 8.  −cos

9–10 Write the equation in spherical coordinates. 9. (a) x 2 1 y 2 1 z 2 −9 (b) x 2 2 y 2 2 z 2 −1

10. (a) z −x 2 1 y 2 (b) z −x 2 2 y 2

11–14 Sketch the solid described by the given inequalities. 11.  < 1, 0 < < y6, 0 < <

12. 1 <  < 2, y2 < <

13. 1 <  < 3, 0 < < y2, < < 3y2

14.  < 2,  < csc

15. A solid lies inside the sphere x 2 1 y 2 1 z2 −4z and outside the cone z −sx 2 1 y 2 . Write a description of the solid in terms of inequalities involving spherical coordinates.

16. (a) Find inequalities that describe a hollow ball with diameter 30 cm and thickness 0.5 cm. Explain how you have positioned the coordinate system that you have chosen. (b) Suppose the ball is cut in half. Write inequalities that describe one of the halves.

17–18 Sketch the solid whose volume is given by the integral and evaluate the integral. 17. y y6 0 y y2 0 y | 0 2 sin d d d | 3 18. y 0 y | y4 | 0 y | 2 | sec 0  2 sin d d d 19–20 Set up the triple integral of an arbitrary continuous function f sx, y, zd in cylindrical or spherical coordinates over the solid shown.

19. 20. z

x y z

x y 2 1 3

2

21–22 (a) Express the triple integral yyyE f sx, y, zd dV as an iterated integral in spherical coordinates for the given function f and solid region E. (b) Evaluate the iterated integral. 21. f sx, y, zd −sx 2 1 y 2 1 z 2 22. f sx, y, zd −xy

≈+¥+z@=4

≈+¥+z@=9 E

x z

y ≈+¥ =œ„„„„„„ ≈+¥+z@=8

x 0 z

y E

23–36 Use spherical coordinates. 23. Evaluate yyyB sx2 1 y2 1 z2d2 dV, where B is the ball with center the origin and radius 5. 24. Evaluate yyyE y2z 2 dV, where E lies above the cone −y3 and below the sphere  −1. 25. Evaluate yyyE sx 2 1 y2d dV, where E lies between the spheres x 2 1 y 2 1 z 2 −4 and x 2 1 y 2 1 z 2 −9. 26. Evaluate yyyE y 2 dV, where E is the solid hemisphere x 2 1 y 2 1 z2 < 9, y > 0. 27. Evaluate yyyE xe x 21y21z2 dV, where E is the portion of the unit ball x 2 1 y 2 1 z 2 < 1 that lies in the first octant. 28. Evaluate yyyE sx 2 1 y 2 1 z 2 dV, where E lies above the cone z −sx 2 1 y 2 and between the spheres x 2 1 y 2 1 z 2 −1 and x 2 1 y 2 1 z 2 −4. 29. Find the volume of the part of the ball  < a that lies between the cones −y6 and −y3.

43–45 Evaluate the integral by changing to spherical coordinates. 43. y 0 y | 1 | s12x 2 0 y s22x 22y 2 sx 21y 2 xy dz dy dx

44. y 2a y | a | 2sa 22y 2 y | sa 22y 2 | sa 22x 22y 2 2sa 22x 22y 2 sx 2z 1 y 2z 1 z3d dz dx dy

45. y 22 y | 2 | 2s42x 2 y | s42x 2 | 21s42x 22y 2 22s42x 22y 2 sx 2 1 y 2 1 z 2d3y2 dz dy dx

46. A model for the density  of the earth’s atmosphere near its surface is

 −619.09 2 0.000097 where  (the distance from the center of the earth) is measured in meters and  is measured in kilograms per cubic meter. If we take the surface of the earth to be a sphere with radius 6370 km, then this model is a reasonable one for 6.370 3 106 <  < 6.375 3 106. Use this model to estimate the mass of the atmosphere between the ground and an altitude of 5 km.

47. Use graphing software to draw a silo consisting of a cylinder with radius 3 and height 10 surmounted by a hemisphere.

48. The latitude and longitude of a point P in the Northern Hemisphere are related to spherical coordinates , , as follows. We take the origin to be the center of the earth and the positive z-axis to pass through the North Pole. The positive x-axis passes through the point where the prime meridian (the meridian through Greenwich, England) intersects the equator. Then the latitude of P is −90° 2 ° and the longitude is  −360° 2 °. Find the great-circle distance from Los Angeles (lat. 34.06° N, long. 118.25° W) to Montréal (lat. 45.50° N, long. 73.60° W). Take the radius of the earth to be 6370 km. (A great circle is the circle of intersection of a sphere and a plane through the center of the sphere.)

49. The surfaces  −1 1 1 5 sin m sin n have been used as models for tumors. The “bumpy sphere” with m −6 and n −5 is shown. Use a computer algebra system to find the volume it encloses. ; 30. Find the average distance from a point in a ball of radius a to its center. 31. (a) Find the volume of the solid that lies above the cone −y3 and below the sphere  −4 cos . (b) Find the centroid of the solid in part (a). 32. Find the volume of the solid that lies within the sphere x 2 1 y 2 1 z 2 −4, above the xy-plane, and below the cone z −sx 2 1 y 2 . 33. (a) Find the centroid of the solid in Example 4. (Assume constant density K.) (b) Find the moment of inertia about the z-axis for this solid. 34. Let H be a solid hemisphere of radius a whose density at any point is proportional to its distance from the center of the base. (a) Find the mass of H. (b) Find the center of mass of H. (c) Find the moment of inertia of H about its axis. 35. (a) Find the centroid of a solid homogeneous hemisphere of radius a. (b) Find the moment of inertia of the solid in part (a) about a diameter of its base. 36. Find the mass and center of mass of a solid hemisphere of radius a if the density at any point is proportional to its distance from the base.

37–42 Use cylindrical or spherical coordinates, whichever seems more appropriate. 37. Find the volume and centroid of the solid E that lies above the cone z −sx 2 1 y 2 and below the sphere x 2 1 y 2 1 z2 −1. 38. Find the volume of the smaller wedge cut from a sphere of radius a by two planes that intersect along a diameter at an angle of y6. 39. A solid cylinder with constant density has base radius a and height h. (a) Find the moment of inertia of the cylinder about its axis. (b) Find the moment of inertia of the cylinder about a diameter of its base. 40. A solid right circular cone with constant density has base radius a and height h. (a) Find the moment of inertia of the cone about its axis. (b) Find the moment of inertia of the cone about a diameter of its base. 41. Evaluate yyyE z dV, where E lies above the paraboloid z −x 2 1 y 2 and below the plane z −2y. Use either the Table of Integrals (on Reference Pages 6–10) or a computer algebra system to evaluate the integral. 42. (a) Find the volume enclosed by the torus  −sin . (b) Use graphing software to draw the torus. ;

50. Show that y | 2` y | ` | 2` y | ` | ` 2` sx 2 1 y 2 1 z2 e2sx 21y 21z2d dx dy dz −2 (The improper triple integral is defined as the limit of a triple integral over a solid sphere as the radius of the sphere increases indefinitely.) 51. (a) Use cylindrical coordinates to show that the volume of the solid bounded above by the sphere r 2 1 z2 −a 2 and below by the cone z −r cot 0 (or − 0), where 0 , 0 , y2, is V −2a 3 3 s1 2 cos 0d (b) Deduce that the volume of the spherical wedge given by 1 <  <  2, 1 < < 2, 1 < < 2 is

DV − 2 3 2 1 3

3 scos 1 2 cos 2ds 2 2 1d

(c) Use the Mean Value Theorem to show that the volume in part (b) can be written as

DV − ~ 2 sin ~ D D D

where  ~ lies between 1 and  2, ~ lies between 1 and 2, D − 2 2 1, D − 2 2 1, and D − 2 2 1.

Suppose that a solid ball (a marble), a hollow ball (a squash ball), a solid cylinder (a steel bar), and a hollow cylinder (a lead pipe) roll down a slope. Which of these objects reaches the bottom first? (Make a guess before proceeding.) To answer this question, we consider a ball or cylinder with mass m, radius r, and moment of inertia I (about the axis of rotation). If the vertical drop is h, then the potential energy at the top is mth. Suppose the object reaches the bottom with velocity v and angular velocity , so v −r. The kinetic energy at the bottom consists of two parts: 1 2mv2 from translation (moving down the slope) and 1 2I2 from rotation. If we assume that energy loss from rolling friction is negligible, then conservation of energy gives mth −1 | 2mv2 1 1 | 2I2 1. Show that v2 − 2th 1 1 I* where I* − I mr 2

2. If ystd is the vertical distance traveled at time t, then the same reasoning as used in Problem 1 shows that v2 −2tyys1 1 I*d at any time t. Use this result to show that y satisfies the differential equation

dy dt −Î 2t 1 1 I* ssin dsy

where is the angle of inclination of the plane.

3. By solving the differential equation in Problem 2, show that the total travel time is T −Î 2hs1 1 I*d t sin2 This shows that the object with the smallest value of I* wins the race. 4. Show that I* −1 2 for a solid cylinder and I* −1 for a hollow cylinder. 5. Calculate I* for a partly hollow ball with inner radius a and outer radius r. Express your answer in terms of b −ayr. What happens as a l 0 and as a l r? 6. Show that I* −2 5 for a solid ball and I* −2 3 for a hollow ball. Thus the objects finish in the following order: solid ball, solid cylinder, hollow ball, hollow cylinder. å h APPLIED PROJECT ROLLER DERBY
