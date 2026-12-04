# 10.6 Conic Sections in Polar Coordinates

69. The graph shows two red circles with centers s21, 0d and s1, 0d and radii 3 and 5, respectively. Consider the collection of all circles tangent to both of these circles. (Some of these are shown in blue.) Show that the centers of all such circles lie on an ellipse with foci s61, 0d. Find an equation of this ellipse.

0 x y

1

1 the lines PF1, PF2 and the hyperbola as shown in the figure. Prove that − . This shows that light aimed at a focus F2 of a hyperbolic mirror is reflected toward the other focus F1.

0 x y

å ∫

F™ F¡ P

F™ F¡ P

Conic Sections in Polar Coordinates

In Section 10.5 we defined the parabola in terms of a focus and directrix, but we defined the ellipse and hyperbola in terms of two foci. In this section we give a more unified treatment of all three types of conic sections in terms of a focus and directrix.

■ A Unified Description of Conics If we place the focus at the origin, then a conic section has a simple polar equation, which provides a convenient description of the motion of planets, satellites, and comets.

1 Theorem Let F be a fixed point (called the focus) and l be a fixed line (called the directrix) in a plane. Let e be a fixed positive number (called the eccentricity). The set of all points P in the plane such that |PF| |Pl| −e

(that is, the ratio of the distance from F to the distance from l is the constant e) is a conic section. The conic is

(a) an ellipse if e , 1 (b) a parabola if e −1 (c) a hyperbola if e . 1 10.6

PROOF Notice that if the eccentricity is e −1, then |PF| −|Pl| and so the given condition simply becomes the definition of a parabola as given in Section 10.5. Let us place the focus F at the origin and the directrix parallel to the y-axis and d units to the right. Thus the directrix has equation x −d and is perpendicular to the polar axis. If the point P has polar coordinates sr, d, we see from Figure 1 that |PF| −r |Pl| −d 2 r cos Thus the condition |PF|y|Pl| −e, or |PF| −e|Pl|, becomes 2 r −esd 2 r cos d

If we square both sides of this polar equation and convert to rectangular coordinates, we get x 2 1 y 2 −e 2sd 2 xd2 −e 2sd 2 2 2dx 1 x 2d

or s1 2 e 2dx 2 1 2de 2x 1 y 2 −e 2d 2

After completing the square, we have

3 Sx 1 e 2d 1 2 e 2D 2 1 y 2 1 2 e 2 − e 2d 2 s1 2 e 2d2

If e , 1, we recognize Equation 3 as the equation of an ellipse. In fact, it is of the form

sx 2 hd2 a 2 1 y 2 b 2 −1

where

4 h −2 e 2d 1 2 e 2 a 2 − e 2d 2 s1 2 e 2d2 b 2 − e 2d 2 1 2 e 2

In Section 10.5 we found that the foci of an ellipse are at a distance c from the center, where

5 c 2 −a 2 2 b 2 − e 4d 2 s1 2 e 2d2

This shows that c − e 2d 1 2 e 2 −2h

and confirms that the focus as defined in Theorem 1 means the same as the focus defined in Section 10.5. It also follows from Equations 4 and 5 that the eccentricity is given by e −c a

If e . 1, then 1 2 e 2 , 0 and we see that Equation 3 represents a hyperbola. Just as we did before, we could rewrite Equation 3 in the form

sx 2 hd2 a 2 2 y 2 b 2 −1 y

x F l (directrix)

x=d

r cos ¨ P

¨ r

d

C

FIGURE 1

and see that e −c a where | c 2 −a 2 1 b 2 | ■

■ Polar Equations of Conics In Figure 1, the focus of the conic section is located at the origin and the directrix has equation x −d. By solving Equation 2 for r, we see that the polar equation of this conic can be written as

r − ed 1 1 e cos

If the directrix is chosen to be to the left of the focus as x −2d, or if the directrix is cho­sen to be parallel to the polar axis as y −6d, then the polar equation of the conic is given by the following theorem, which is illustrated by Figure 2. (See Exercises 27–29.)

(a) r= ed 1+e cos ¨ y

x F x=d directrix

(b) r= ed 1-e cos ¨ x F y

x=_d directrix

(c) r= ed 1+e sin ¨ y

F x y=d directrix

(d) r= ed 1-e sin ¨ x y

y=_d directrix F

6 Theorem A polar equation of the form

r − ed 1 6 e cos or r − ed 1 6 e sin

represents a conic section with eccentricity e. The conic is an ellipse if e , 1, a parabola if e −1, or a hyperbola if e . 1.

EXAMPLE 1 Find a polar equation for a parabola that has its focus at the origin and whose directrix is the line y −26. SOLUTION Using Theorem 6 with e −1 and d −6, and using part (d) of Figure 2, we see that the equation of the parabola is

r − 6 1 2 sin ■

EXAMPLE 2 A conic is given by the polar equation

r − 10 3 2 2 cos

Find the eccentricity, identify the conic, locate the directrix, and sketch the conic. FIGURE 2 Polar equations of conics

SOLUTION Dividing numerator and denominator by 3, we write the equation as

r − 10 3 1 2 2 3 cos From Theorem 6 we see that this represents an ellipse with e −2 3. Since ed −10 3 , we have

d − 10 3 e − 10 3 2 3 −5

and so the directrix has Cartesian equation x −25. We find the values for r when −0, y2, , and 3y2, as shown in the table. The ellipse is sketched in Figure 3.

y

0 x r= 10 3-2 cos ¨ x=_5 (directrix)

(10, 0) (2, π) focus

” , ’ 3π 2 10 3 ” , ’ π 2 10 3

■

EXAMPLE 3 Sketch the conic r − 12 2 1 4 sin .

SOLUTION Writing the equation in the form

r − 6 1 1 2 sin

we see that the eccentricity is e −2 and the equation therefore represents a hyperbola. Since ed −6, we have d −3 and the directrix has equation y −3. We find the values for r when −0, y2, , and 3y2 as shown in the table. The vertices occur when −y2 and 3y2, so they are s2, y2d and s26, 3y2d −s6, y2d. The x-intercepts occur when −0, ; in both cases r −6. For additional accuracy we draw the asymptotes. Note that r l 6` when 1 1 2 sin l 01 or 02 and 1 1 2 sin −0 when sin −2 1 2. Thus the asymptotes are parallel to the rays −7y6 and −11y6. The hyperbola is sketched in Figure 4.

x 0 y

(6, π) (6, 0) y=3 (directrix)

focus ”2, ’ π 2 ”6, ’ π 2

■

When rotating conic sections, we find it much more convenient to use polar equations than Cartesian equations. We just use the fact (see Exercise 10.3.65) that the graph of FIGURE 3

r − 10 3 2 2 cos r

0 10

2 10 3 2

3 2 10 3

r

0 6

2 2

6 3 2 26 FIGURE 4

r − 12 2 1 4 sin

r −fs 2 d is the graph of r −fs d rotated counterclockwise about the origin through an angle .

EXAMPLE 4 If the ellipse of Example 2 is rotated through an angle y4 about the origin, find a polar equation and graph the resulting ellipse. SOLUTION We get the equation of the rotated ellipse by replacing with 2 y4 in the equation given in Example 2. So the new equation is

r − 10 3 2 2 coss 2 y4d

We use this equation to graph the rotated ellipse in Figure 5. Notice that the ellipse has been rotated about its left focus. ■

In Figure 6 we use a computer to sketch a number of conics to demonstrate the effect of varying the eccentricity e. Notice that when e is close to 0 the ellipse is nearly circular, whereas it becomes more elongated as e l 12. When e −1, of course, the conic is a parabola.

e=1 | e=1.1 | e=1.4 | e=4 e=0.1 | e=0.5 | e=0.68 | e=0.86 | e=0.96

■ Kepler’s Laws In 1609 the German mathematician and astronomer Johannes Kepler, on the basis of huge amounts of astronomical data, published the following three laws of planetary motion.

Kepler’s Laws 1. A planet revolves around the sun in an elliptical orbit with the sun at one focus. 2. The line joining the sun to a planet sweeps out equal areas in equal times. 3. The square of the period of revolution of a planet is proportional to the cube of the length of the major axis of its orbit. FIGURE 5 11

_6 _5 15 r= 10 3-2 cos(¨-π/4)

r= 10 3-2 cos ¨

FIGURE 6

Although Kepler formulated his laws in terms of the motion of planets around the sun, they apply equally well to the motion of moons, comets, satellites, and other bodies that orbit subject to a single gravitational force. In Section 13.4 we will show how to deduce Kepler’s Laws from Newton’s Laws. Here we use Kepler’s First Law, together with the polar equation of an ellipse, to calculate quantities of interest in astronomy. For purposes of astronomical calculations, it’s useful to express the equation of an ellipse in terms of its eccentricity e and its semimajor axis a. We can write the distance d from the focus to the directrix in terms of a if we use (4):

a2 − e2d 2 s1 2 e 2d2 ? d 2 −a 2s1 2 e2d2 e2 ? d −as1 2 e2d e

So ed −as1 2 e2d. If the directrix is x −d, then the polar equation is

r − ed 1 1 e cos −as1 2 e2d 1 1 e cos

7 The polar equation of an ellipse with focus at the origin, semimajor axis a, eccentricity e, and directrix x −d can be written in the form

r −as1 2 e2d 1 1 e cos

The positions of a planet that are closest to and farthest from the sun are called its peri­helion and aphelion, respectively, and correspond to the vertices of the ellipse (see Figure 7). The distances from the sun to the perihelion and aphelion are called the perihelion distance and aphelion distance, respectively. In Figure 1 the sun is at the focus F, so at perihelion we have −0 and, from Equation 7,

r − as1 2 e2d 1 1 e cos 0 −as1 2 eds1 1 ed 1 1 e −as1 2 ed

Similarly, at aphelion − and r −as1 1 ed.

8 The perihelion distance from a planet to the sun is as1 2 ed and the aphelion distance is as1 1 ed.

EXAMPLE 5 (a) Find an approximate polar equation for the elliptical orbit of the earth around the sun (at one focus) given that the eccentricity is about 0.017 and the length of the major axis is about 2.99 3 108 km. (b) Find the distance from the earth to the sun at perihelion and at aphelion. FIGURE 7 perihelion aphelion sun planet

¨ r

SOLUTION (a) The length of the major axis is 2a −2.99 3 108, so a −1.495 3 108. We are given that e −0.017 and so, from Equation 7, an equation of the earth’s orbit around the sun is r −as1 2 e2d 1 1 e cos −s1.495 3 108d f1 2 s0.017d2g 1 1 0.017 cos

or, approximately,

r − 1.49 3 108 1 1 0.017 cos

(b) From (8), the perihelion distance from the earth to the sun is

as1 2 ed < s1.495 3 108ds1 2 0.017d < 1.47 3 108 km

and the aphelion distance is

as1 1 ed < s1.495 3 108ds1 1 0.017d < 1.52 3 108 km ■

10.6 Exercises

1–8 Write a polar equation of a conic with the focus at the origin and the given data. 1. Parabola, directrix x −2

2. Ellipse, eccentricity 1 3, directrix y −6

3. Hyperbola, eccentricity 2, directrix y −24

4. Hyperbola, eccentricity 5 2, directrix x −23

5. Ellipse, eccentricity 2 3, vertex s2, d

6. Ellipse, eccentricity 0.6, directrix r −4 csc

7. Parabola, vertex s3, y2d

8. Hyperbola, eccentricity 2, directrix r −22 sec

9–14 Match the polar equations with the graphs labeled I–VI. Give reasons for your answer.

9. r − 3 1 2 sin 10. r − 9 1 1 2 cos

11. r − 12 8 2 7 cos 12. r − 12 4 1 3 sin

13. r − 5 2 1 3 sin 14. r − 3 2 2 2 cos y

x y

x I II

y

x y

x III IV

y

x y

x V VI

15–22 (a) Find the eccentricity, (b) identify the conic, (c) give an equation of the directrix, and (d) sketch the conic.

15. r − 4 5 2 4 sin 16. r − 1 2 1 sin

17. r − 2 3 1 3 sin 18. r − 5 2 2 4 cos

19. r − 9 6 1 2 cos 20. r − 1 3 2 3 sin

21. r − 3 4 2 8 cos 22. r − 4 2 1 3 cos

23. (a) Find the eccentricity and directrix of the conic r −1ys1 2 2 sin d and graph the conic and its directrix.  (b) If this conic is rotated counterclockwise about the origin through an angle 3y4, write the resulting equation and graph its curve.

24. Graph the conic

r − 4 5 1 6 cos

and its directrix. Also graph the conic obtained by rotating this curve about the origin through an angle y3.

25. Graph the conics

r − e 1 2 e cos

with e −0.4, 0.6, 0.8, and 1.0 on a common screen. How does the value of e affect the shape of the curve?

26. (a) Graph the conics

r − ed 1 1 e sin

for e −1 and var­ious values of d. How does the value of d affect the shape of the conic? (b) Graph these conics for d −1 and various values of e. How does the value of e affect the shape of the conic?

27. Show that a conic with focus at the origin, eccentricity e, and directrix x −2d has polar equation

r − ed 1 2 e cos ;

;

;

; 28. Show that a conic with focus at the origin, eccentricity e, and directrix y −d has polar equation

r − ed 1 1 e sin

29. Show that a conic with focus at the origin, eccentricity e, and directrix y −2d has polar equation

r − ed 1 2 e sin

30. Show that the parabolas r −cys1 1 cos d and r −dys1 2 cos d intersect at right angles. 31. The orbit of Mars around the sun is an ellipse with eccentricity 0.093 and semimajor axis 2.28 3 108 km. Find a polar equation for the orbit. 32. Jupiter’s orbit has eccentricity 0.048 and the length of the major axis is 1.56 3 109 km. Find a polar equation for the orbit. 33. The orbit of Halley’s comet, last seen in 1986 and due to return in 2061, is an ellipse with eccentricity 0.97 and one focus at the sun. The length of its major axis is 36.18 AU. [An astronomical unit (AU) is the mean distance between the earth and the sun, about 150 million kilometers.] Find a polar equation for the orbit of Halley’s comet. What is the maximum distance from the comet to the sun? 34. Comet Hale-Bopp, discovered in 1995, has an elliptical orbit with eccentricity 0.9951. The length of the orbit’s major axis is 356.6 AU. Find a polar equation for the orbit of this comet. How close to the sun does it come?

© Dean Ketelsen

35. The planet Mercury travels in an elliptical orbit with eccentricity 0.206. Its minimum distance from the sun is 4.6 3 107 km. Find its maximum distance from the sun. 36. The distance from the dwarf planet Pluto to the sun is 4.43 3 109 km at perihelion and 7.37 3 109 km at aphelion. Find the eccentricity of Pluto’s orbit. 37. Using the data from Exercise 35, find the distance traveled by the planet Mercury during one complete orbit around the sun. (Evaluate the resulting definite integral numerically, using a calculator or computer, or use Simpson’s Rule.)

10 REVIEW

CONCEPT CHECK

1. (a) What is a parametric curve? (b) How do you sketch a parametric curve?

2. (a) How do you find the slope of a tangent to a parametric curve? (b) How do you find the area under a parametric curve?

3. Write an expression for each of the following: (a) The length of a parametric curve (b) The area of the surface obtained by rotating a parametric curve about the x-axis (c) The speed of a particle traveling along a parametric curve

4. (a) Use a diagram to explain the meaning of the polar coordinates sr, d of a point. (b) Write equations that express the Cartesian coordinates sx, yd of a point in terms of the polar coordinates. (c) What equations would you use to find the polar coordi­ nates of a point if you knew the Cartesian coordinates?

5. (a) How do you find the area of a region bounded by a polar curve? (b) How do you find the length of a polar curve? (c) How do you find the slope of a tangent line to a polar curve? 6. (a) Give a geometric definition of a parabola. (b) Write an equation of a parabola with focus s0, pd and directrix y −2p. What if the focus is sp, 0d and the directrix is x −2p? 7. (a) Give a definition of an ellipse in terms of foci. (b) Write an equation for the ellipse with foci s6c, 0d and vertices s6a, 0d. 8. (a) Give a definition of a hyperbola in terms of foci. (b) Write an equation for the hyperbola with foci s6c, 0d and vertices s6a, 0d. (c) Write equations for the asymptotes of the hyperbola in part (b). 9. (a) What is the eccentricity of a conic section? (b) What can you say about the eccentricity if the conic section is an ellipse? A hyperbola? A parabola? (c) Write a polar equation for a conic section with eccentricity e and directrix x −d. What if the directrix is x −2d ? y −d ? y −2d ? Answers to the Concept Check are available at StewartCalculus.com.

Determine whether the statement is true or false. If it is true, explain why. If it is false, explain why or give an example that disproves the statement. 1. If the parametric curve x −f std, y −tstd satisfies t9s1d −0, then it has a horizontal tangent when t −1. 2. If x −f std and y −tstd are twice differentiable, then

d 2y dx 2 −d 2yydt 2 d 2xydt 2

3. The length of the curve x −f std, y −tstd, a < t < b, is y b a sf f 9stdg 2 1 ft9stdg 2 dt

4. If the position of a particle at time t is given by the parametric equations x −3t 1 1, y −2t 2 1 1, then the speed of the particle at time t −3 is the value of dyydx when t −3. 5. If a point is represented by sx, yd in Cartesian coordinates (where x ± 0) and sr, d in polar coordinates, then −tan 21s yyxd. 6. The polar curves

r −1 2 sin 2 r −sin 2 2 1 have the same graph. 7. The equations r −2, x 2 1 y 2 −4, and x −2 sin 3t, y −2 cos 3t s0 < t < 2d all have the same graph. 8. The parametric equations x −t 2, y −t 4 have the same graph as x −t 3, y −t 6. 9. The graph of y 2 −2y 1 3x is a parabola. 10. A tangent line to a parabola intersects the parabola only once. 11. A hyperbola never intersects its directrix. TRUE-FALSE QUIZ

1–5 Sketch the parametric curve and eliminate the parameter to find a Cartesian equation of the curve. 1. x −t 2 1 4t, y −2 2 t, 24 < t < 1 2. x −1 1 e 2t, y −e t 3. x −ln t, y −t 2 4. x −2 cos , y −1 1 sin 5. x −cos , y −sec , 0 < , y2

6. Describe the motion of a particle with position sx, yd, where x −2 1 4 cos t and y −23 1 4 sin t, as t increases from 0 to 4. 7. Write three different sets of parametric equations for the curve y −sx . 8. Use the graphs of x −f std and y −tstd to sketch the parametric curve x −f std, y −tstd. Indicate with arrows the direction in which the curve is traced as t increases.

t x

_1 1 x=f(t)

t y

1

1 y=g(t)

9. (a) Plot the point with polar coordinates s4, 2y3d. Then find its Cartesian coordinates. (b) The Cartesian coordinates of a point are s23, 3d. Find two sets of polar coordinates for the point. 10. Sketch the region consisting of points whose polar coordinates satisfy 1 < r , 2 and y6 < < 5y6. 11–18 Sketch the polar curve. 11. r −1 1 sin 12. r −sin 4 13. r −cos 3 14. r −3 1 cos 3 15. r −1 1 cos 2 16. r −2 coss y2d

17. r − 3 1 1 2 sin 18. r − 3 2 2 2 cos

19–20 Find a polar equation for the curve represented by the given Cartesian equation. 19. x 1 y −2 20. x 2 1 y 2 −2

21. The curve with polar equation r −ssin dy is called a cochleoid. Use a graph of r as a function of in Cartesian coordinates to sketch the cochleoid by hand. Then graph it with a calculator or computer to check your sketch. ; 22. The figure shows a graph of r as a function of in Cartesian coordinates. Use it to sketch the corresponding polar curve.

¨ r

π 2π 0 2

_2

23–26 Find the slope of the tangent line to the given curve at the point corresponding to the specified value of the parameter. 23. x −ln t, y −1 1 t 2; t −1 24. x −t 3 1 6t 1 1, y −2t 2 t 2; t −21 25. r −e 2 ; − 26. r −3 1 cos 3 ; −y2

27–28 Find dyydx and d 2yydx 2. 27. x −t 1 sin t, y −t 2 cos t 28. x −1 1 t 2, y −t 2 t 3

29. Use a graph to estimate the coordinates of the lowest point on the curve x −t 3 2 3t, y −t 2 1 t 1 1. Then use calculus to find the exact coordinates. 30. Find the area enclosed by the loop of the curve in Exercise 29. 31. At what points does the curve

x −2a cos t 2 a cos 2t y −2a sin t 2 a sin 2t have vertical or horizontal tangents? Use this information to help sketch the curve. 32. Find the area enclosed by the curve in Exercise 31. 33. Find the area enclosed by the curve r 2 −9 cos 5 . 34. Find the area enclosed by the inner loop of the curve r −1 2 3 sin . 35. Find the points of intersection of the curves r −2 and r −4 cos . 36. Find the points of intersection of the curves r −cot and r −2 cos . 37. Find the area of the region that lies inside both of the circles r −2 sin and r −sin 1 cos . 38. Find the area of the region that lies inside the curve r −2 1 cos 2 but outside the curve r −2 1 sin . ; EXERCISES

53. Find an equation of the ellipse with foci s64, 0d and vertices s65, 0d.

54. Find an equation of the parabola with focus s2, 1d and directrix x −24.

55. Find an equation of the hyperbola with foci s0, 64d and asymptotes y −63x.

56. Find an equation of the ellipse with foci s3, 62d and major axis with length 8.
