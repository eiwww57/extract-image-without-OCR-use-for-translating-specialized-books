# Appendixes

EXAMPLE 1 Describe and sketch the regions given by the following sets. (a) hsx, yd | x > 0j (b) hsx, yd | y −1j (c) hsx, yd | |y| , 1j SOLUTION (a) The points whose x-coordinates are 0 or positive lie on the y-axis or to the right of it as indicated by the shaded region in Figure 3(a).

x 0 y

x 0 y

y=1

x 0 y

y=1

y=_1

(a) x 0 | (b) y=1 | (c) | y |<1

(b) The set of all points with y-coordinate 1 is a horizontal line one unit above the x-axis [see Figure 3(b)]. (c) Recall from Appendix A that |y| , 1 if and only if 21 , y , 1 The given region consists of those points in the plane whose y-coordinates lie between 21 and 1. Thus the region consists of all points that lie between (but not on) the hori­ zontal lines y −1 and y −21. [These lines are shown as dashed lines in Figure 3(c) to indicate that the points on these lines don’t lie in the set.] ■

Recall from Appendix A that the distance between points a and b on a number line is |a 2 b| −|b 2 a|. Thus the distance between points P1sx1, y1d and P3sx2, y1d on a hori­ zontal line must be |x2 2 x1| and the distance between P2sx2, y2d and P3sx2, y1d on a ver­tical line must be |y2 2 y1|. (See Figure 4.) To find the distance |P1P2| between any two points P1sx1, y1d and P2sx2, y2d, we note that triangle P1P2P3 in Figure 4 is a right triangle, and so by the Pythagorean Theorem we have |P1P2| −s|P1P3| | 2 1 |P2P3| | 2 −s|x2 2 x1| | 2 1 |y2 2 y1| 2

−ssx2 2 x1d2 1 sy2 2 y1d2 FIGURE 3

P¡(⁄, ›)

0 | ⁄ | ¤ | x › ﬁ y P™(¤, ﬁ)

P£(¤, ›) |¤-⁄| |ﬁ-›|

FIGURE 4

A12 APPENDIX B Coordinate Geometry and Lines

1 Distance Formula The distance between the points P1sx1, y1d and P2sx2, y2d is |P1P2| −ssx2 2 x1d2 1 sy2 2 y1d2

EXAMPLE 2 The distance between s1, 22d and s5, 3d is

ss5 2 1d 2 1 f3 2 s22dg 2 −s4 2 1 5 2 −s41 ■

■ Lines We want to find an equation of a given line L; such an equation is satisfied by the coor­ dinates of the points on L and by no other point. To find the equation of L we use its slope, which is a measure of the steepness of the line.

2

m −Dy Dx −y2 2 y1 x2 2 x1

The slope of a vertical line is not defined.

Thus the slope of a line is the ratio of the change in y, Dy, to the change in x, Dx. (See Figure 5.) The slope is therefore the rate of change of y with respect to x. The fact that the line is straight means that the rate of change is constant. Figure 6 shows several lines labeled with their slopes. Notice that lines with positive slope slant upward to the right, whereas lines with negative slope slant downward to the right. Notice also that the steepest lines are the ones for which the absolute value of the slope is largest, and a horizontal line has slope 0. Now let’s find an equation of the line that passes through a given point P1sx1, y1d and has slope m. A point Psx, yd with x ± x1 lies on this line if and only if the slope of the line through P1 and P is equal to m; that is,

y 2 y1 x 2 x1 −m

This equation can be rewritten in the form

y 2 y1 −msx 2 x1d

and we observe that this equation is also satisfied when x −x1 and y −y1. Therefore it is an equation of the given line.

3 Point-Slope Form of the Equation of a Line An equation of the line pass­ ing through the point P1sx1, y1d and having slope m is

y 2 y1 −msx 2 x1d FIGURE 5 P™(x™, y™)

P¡(x¡, y¡) L

Îy=ﬁ-› =rise Îx=¤-⁄ =run x 0 y

x 0 y

m=1

m=0

m=_1 m=_2 m=_5 m=2 m=5

m=1 2

m=_ 1 2

FIGURE 6 Definition The slope of a nonvertical line that passes through the points P1sx1, y1d and P2sx2, y2d is

APPENDIX B Coordinate Geometry and Lines A13

EXAMPLE 3 Find an equation of the line through s1, 27d with slope 21 2. SOLUTION Using (3) with m −21 2, x1 −1, and y1 −27, we obtain an equation of the line as y 1 7 −21 2sx 2 1d

which we can rewrite as

2y 1 14 −2x 1 1 or x 1 2y 1 13 −0 ■

EXAMPLE 4 Find an equation of the line through the points s21, 2d and s3, 24d. SOLUTION By Definition 2 the slope of the line is

m −24 2 2 3 2 s21d −2 3 2

Using the point-slope form with x1 −21 and y1 −2, we obtain y 2 2 −23 2sx 1 1d

which simplifies to | 3x 1 2y −1 | ■

Suppose a nonvertical line has slope m and y-intercept b. (See Figure 7.) This means it intersects the y-axis at the point s0, bd, so the point-slope form of the equation of the line, with x1 −0 and y1 −b, becomes

y 2 b −msx 2 0d

This simplifies as follows.

4 Slope-Intercept Form of the Equation of a Line An equation of the line with slope m and y-intercept b is y −mx 1 b

In particular, if a line is horizontal, its slope is m −0, so its equation is y −b, where b is the y-intercept (see Figure 8). A vertical line does not have a slope, but we can write its equation as x −a, where a is the x-intercept, because the x-coordinate of every point on the line is a. Observe that the equation of every line can be written in the form

5 Ax 1 By 1 C −0

because a vertical line has the equation x −a or x 2 a −0 (A −1, B −0, C −2ad and a nonvertical line has the equation y −mx 1 b or 2mx 1 y 2 b −0 (A −2m, B −1, C −2b). Conversely, if we start with a general first-degree equation, that is, an equation of the form (5), where A, B, and C are constants and A and B are not both 0, then we can show that it is the equation of a line. If B −0, the equation becomes Ax 1 C −0 or x −2CyA, which represents a vertical line with x-intercept 2CyA. If B ± 0, the FIGURE 7 x 0 y

b y=mx+b

0 y

b

x a x=a y=b

FIGURE 8

A14 APPENDIX B Coordinate Geometry and Lines

equation can be rewritten by solving for y:

y −2 A B x 2 C B

and we recognize this as being the slope-intercept form of the equation of a line (m −2AyB, b −2CyB). Therefore an equation of the form (5) is called a linear equation or the general equation of a line. For brevity, we often refer to “the line Ax 1 By 1 C −0” instead of “the line whose equation is Ax 1 By 1 C −0.”

EXAMPLE 5 Sketch the graph of the equation 3x 2 5y −15. SOLUTION Since the equation is linear, its graph is a line. To draw the graph, we can simply find two points on the line. It’s easiest to find the intercepts. Substituting y −0 (the equation of the x-axis) in the given equation, we get 3x −15, so x −5 is the x-intercept. Substituting x −0 in the equation, we see that the y-intercept is 23. This allows us to sketch the graph as in Figure 9. ■

EXAMPLE 6 Graph the inequality x 1 2y . 5. SOLUTION We are asked to sketch the graph of the set hsx, yd | x 1 2y . 5j and we begin by solving the inequality for y:

x 1 2y . 5

2y . 2x 1 5 y . 2 1 2 x 1 5 2 Compare this inequality with the equation y −21 2 x 1 5 2, which represents a line with slope 21 2 and y-intercept 5 2. We see that the given graph consists of points whose y-coordinates are larger than those on the line y −21 2 x 1 5 2. Thus the graph is the region that lies above the line, as illustrated in Figure 10. ■

■ Parallel and Perpendicular Lines Slopes can be used to show that lines are parallel or perpendicular. The following facts are proved, for instance, in Precalculus: Mathematics for Calculus, Seventh Edition, by Stewart, Redlin, and Watson (Boston, 2016).

6 Parallel and Perpendicular Lines 1. Two nonvertical lines are parallel if and only if they have the same slope. 2. Two lines with slopes m1 and m2 are perpendicular if and only if m1m2 −21; that is, their slopes are negative reciprocals:

m2 −2 1 m1

EXAMPLE 7 Find an equation of the line through the point s5, 2d that is parallel to the line 4x 1 6y 1 5 −0. SOLUTION The given line can be written in the form y −22 3 x 2 5 6 y

0 | (5, 0) | x

(0, _3) 3x-5y=15

FIGURE 9

FIGURE 10 0 y

2.5

x 5 y=_ x+ 1 2 5 2

APPENDIX B Coordinate Geometry and Lines A15

which is in slope-intercept form with m −22 3. Parallel lines have the same slope, so the required line has slope 22 3 and its equation in point-slope form is y 2 2 −22 3sx 2 5d We can write this equation as 2x 1 3y −16. ■

EXAMPLE 8 Show that the lines 2x 1 3y −1 and 6x 2 4y 2 1 −0 are perpendicular. SOLUTION The equations can be written as y −22 | 3 x 1 1 | 3 and y −3 | 2 x 2 1 4 from which we see that the slopes are m1 −22 3 and m2 −3 2 Since m1m2 −21, the lines are perpendicular. ■

B Exercises

1–6 Find the distance between the points. 1. s1, 1d, s4, 5d 2. s1, 23d, s5, 7d 3. s6, 22d, s21, 3d 4. s1, 26d, s21, 23d 5. s2, 5d, s4, 27d 6. sa, bd, sb, ad

7–10 Find the slope of the line through P and Q. 7. Ps1, 5d, Qs4, 11d 8. Ps21, 6d, Qs4, 23d 9. Ps23, 3d, Qs21, 26d 10. Ps21, 24d, Qs6, 0d

11. Show that the triangle with vertices As0, 2d, Bs23, 21d, and Cs24, 3d is isosceles. 12. (a) Show that the triangle with vertices As6, 27d, Bs11, 23d, and Cs2, 22d is a right triangle using the converse of the Pythagorean Theorem. (b) Use slopes to show that ABC is a right triangle. (c) Find the area of the triangle. 13. Show that the points s22, 9d, s4, 6d, s1, 0d, and s25, 3d are the vertices of a square. 14. (a) Show that the points As21, 3d, Bs3, 11d, and Cs5, 15d are collinear (lie on the same line) by showing that | AB| 1 | BC| −| AC|. (b) Use slopes to show that A, B, and C are collinear. 15. Show that As1, 1d, Bs7, 4d, Cs5, 10d, and Ds21, 7d are vertices of a parallelogram. 16. Show that As1, 1d, Bs11, 3d, Cs10, 8d, and Ds0, 6d are vertices of a rectangle. 17–20 Sketch the graph of the equation. 17. x −3 18. y −22 19. xy −0 20. | y| −1

21–36 Find an equation of the line that satisfies the given conditions. 21. Through s2, 23d, slope 6 22. Through s21, 4d, slope 23 23. Through s1, 7d, slope 2 3 24. Through s23, 25d, slope 27 2 25. Through s2, 1d and s1, 6d 26. Through s21, 22d and s4, 3d 27. Slope 3, y-intercept 22 28. Slope 2 5, y-intercept 4 29. x-intercept 1, y-intercept 23 30. x-intercept 28, y-intercept 6 31. Through s4, 5d, parallel to the x-axis 32. Through s4, 5d, parallel to the y-axis 33. Through s1, 26d, parallel to the line x 1 2y −6 34. y-intercept 6, parallel to the line 2x 1 3y 1 4 −0 35. Through s21, 22d, perpendicular to the line 2x 1 5y 1 8 −0 36. Through ( 1 2, 22 3), perpendicular to the line 4x 2 8y −1

37–42 Find the slope and y-intercept of the line and draw its graph. 37. x 1 3y −0 38. 2x 2 5y −0

A16 APPENDIX C Graphs of Second-Degree Equations

39. y −22 40. 2x 2 3y 1 6 −0 41. 3x 2 4y −12 42. 4x 1 5y −10

43–52 Sketch the region in the xy-plane. 43. hsx, yd | x , 0j 44. hsx, yd | y . 0j 45. hsx, yd | xy , 0j 46. hsx, yd | x > 1 and y , 3j 47. hsx, yd | | x| < 2j 48. hsx, yd | | x| , 3 and | y| , 2j 49. hsx, yd | 0 < y < 4 and x < 2j 50. hsx, yd | y . 2x 2 1j 51. hsx, yd | 1 1 x < y < 1 2 2xj 52. hsx, yd | 2x < y , 1 2sx 1 3dj

53. Find a point on the y-axis that is equidistant from s5, 25d and s1, 1d. 54. Show that the midpoint of the line segment from P1sx1, y1d to P2sx2, y2d is S x1 1 x2 2 , y1 1 y2 2 D 55. Find the midpoint of the line segment joining the given points. (a) s1, 3d and s7, 15d (b) s21, 6d and s8, 212d 56. Find the lengths of the medians of the triangle with vertices As1, 0d, Bs3, 6d, and Cs8, 2d. (A median is a line segment from a vertex to the midpoint of the opposite side.) 57. Show that the lines 2x 2 y −4 and 6x 2 2y −10 are not parallel and find their point of intersection.

58. Show that the lines

3x 2 5y 1 19 −0 and 10x 1 6y 2 50 −0 are perpendicular and find their point of intersection.

59. Find an equation of the perpendicular bisector of the line seg­ ment joining the points As1, 4d and Bs7, 22d. 60. (a) Find equations for the sides of the triangle with vertices Ps1, 0d, Qs3, 4d, and Rs21, 6d. (b) Find equations for the medians of this triangle. Where do they intersect?

61. (a) Show that if the x- and y-intercepts of a line are nonzero numbers a and b, then the equation of the line can be put in the form x a 1 y b −1

This equation is called the two-intercept form of an equation of a line. (b) Use part (a) to find an equation of the line whose x-intercept is 6 and whose y-intercept is 28.

62. A car leaves Detroit at 2:00 pm, traveling at a constant speed west along I-96. It passes Ann Arbor, 65 km from Detroit, at 2:50 pm. (a) Express the distance traveled in terms of the time elapsed. (b) Draw the graph of the equation in part (a). (c) What is the slope of this line? What does it represent?

Graphs of Second-Degree Equations

In Appendix B we saw that a first-degree, or linear, equation Ax 1 By 1 C −0 repre­ sents a line. In this section we discuss second-degree equations such as x 2 1 y 2 −1 y −x 2 1 1 x 2 9 1 y 2 4 −1 x 2 2 y 2 −1 which represent a circle, a parabola, an ellipse, and a hyperbola, respectively. The graph of such an equation in x and y is the set of all points sx, yd that satisfy the equation; it gives a visual representation of the equation. Conversely, given a curve in the xy-plane, we may have to find an equation that represents it, that is, an equation satisfied by the coordinates of the points on the curve and by no other point. This is the other half of the basic principle of analytic geometry as formulated by Descartes and Fermat. The idea is that if a geometric curve can be represented by an algebraic equation, then the rules of alge­bra can be used to analyze the geometric problem.

■ Circles As an example of this type of problem, let’s find an equation of the circle with radius r and center sh, kd. By definition, the circle is the set of all points Psx, yd whose distance C

APPENDIX C Graphs of Second-Degree Equations A17

from the center Csh, kd is r. (See Figure 1.) Thus P is on the circle if and only if |PC| −r. From the distance formula, we have

ssx 2 hd2 1 sy 2 kd2 −r

or equivalently, squaring both sides, we get

sx 2 hd2 1 sy 2 kd2 −r 2

This is the desired equation.

1 Equation of a Circle An equation of the circle with center ­sh, kd and radius r is sx 2 hd2 1 sy 2 kd2 −r 2

In particular, if the center is the origin s0, 0d, the equation is x 2 1 y 2 −r 2

EXAMPLE 1 Find an equation of the circle with radius 3 and center s2, 25d. SOLUTION From Equation 1 with r −3, h −2, and k −25, we obtain sx 2 2d2 1 sy 1 5d2 −9 ■

EXAMPLE 2 Sketch the graph of the equation x 2 1 y 2 1 2x 2 6y 1 7 −0 by first showing that it represents a circle and then finding its center and radius.

SOLUTION We first group the x-terms and y-terms as follows:

sx 2 1 2xd 1 sy 2 2 6yd −27

Then we complete the square within each grouping, adding the appropriate constants (the squares of half the coefficients of x and y) to both sides of the equation:

sx 2 1 2x 1 1d 1 sy 2 2 6y 1 9d −27 1 1 1 9

or sx 1 1d2 1 sy 2 3d2 −3

Comparing this equation with the standard equation of a circle (1), we see that h −21, k −3, and r −s3 , so the given equation represents a circle with center s21, 3d and radius s3 . It is sketched in Figure 2.

x 0 y

1 (_1, 3)

 ■ FIGURE 1 C(h, k)

x 0 y

r P(x, y)

FIGURE 2 x 2 1 y 2 1 2x 2 6y 1 7 −0

A18 APPENDIX C Graphs of Second-Degree Equations

■ Parabolas The geometric properties of parabolas are reviewed in Section 10.5. Here we regard a parabola as a graph of an equation of the form y −ax 2 1 bx 1 c.

EXAMPLE 3 Draw the graph of the parabola y −x 2. SOLUTION We set up a table of values, plot points, and join them by a smooth curve to obtain the graph in Figure 3.

x y −x 2

0 0 61 2 1 4 6 1 1 6 2 4 6 3 | 9 | 0 y

1

x 1 y=≈

FIGURE 3  ■

Figure 4 shows the graphs of several parabolas with equations of the form y −ax 2 for various values of the number a. In each case the vertex—the point where the parabola changes direction—is the origin. We see that the parabola y −ax 2 opens upward if a . 0 and downward if a , 0 (as in Figure 5).

x 0 y

(_x, y) | (x, y) | x 0 y

(a) y=a≈, a>0 (b) y=a≈, a<0 y

x y=2≈ y=≈

y=_≈ y=_2≈ y= ≈ 1 2

y=_ ≈ 1 2

FIGURE 4 FIGURE 5

Notice that if sx, yd satisfies y −ax 2, then so does s2x, yd. This corresponds to the geometric fact that if the right half of the graph is reflected about the y-axis, then the left half of the graph is obtained. We say that the graph is symmetric with respect to the y-axis.

The graph of an equation is symmetric with respect to the y-axis if the equation is unchanged when x is replaced by 2x.

If we interchange x and y in the equation y −ax 2, the result is x −ay 2, which also rep­ resents a parabola. (Interchanging x and y amounts to reflecting about the diagonal line y −x.) The parabola x −ay 2 opens to the right if a . 0 and to the left if a , 0. (See

APPENDIX C Graphs of Second-Degree Equations A19

Figure 6.) This time the parabola is symmetric with respect to the x-axis because if sx, yd satisfies x −ay 2, then so does sx, 2yd.

x 0 y

x 0 y

(a) x=a¥, a>0 (b) x=a¥, a<0

The graph of an equation is symmetric with respect to the x-axis if the equation is unchanged when y is replaced by 2y.

EXAMPLE 4 Sketch the region bounded by the parabola x −y 2 and the line y −x 2 2. SOLUTION First we find the points of intersection by solving the two equations simultane­ ously. Substituting x −y 1 2 into the equation x −y 2, we get y 1 2 −y 2, which gives 0 −y 2 2 y 2 2 −sy 2 2dsy 1 1d so y −2 or 21. Thus the points of intersection are s4, 2d and s1, 21d, and we draw the line y −x 2 2 passing through these points. We then sketch the parabola x −y 2 by referring to Figure 6(a) and having the parabola pass through s4, 2d and s1, 21d. The region bounded by x −y 2 and y −x 2 2 means the finite region whose boundaries are these curves. It is sketched in Figure 7. ■

■ Ellipses The curve with equation

2 x 2 a 2 1 y 2 b 2 −1

where a and b are positive numbers, is called an ellipse in standard position. (Geometric properties of ellipses are discussed in Section 10.5.) Observe that Equation 2 is unchanged if x is replaced by 2x or y is replaced by 2y, so the ellipse is symmetric with respect to both axes. As a further aid to sketching the ellipse, we find its intercepts.

The x-intercepts of a graph are the x-coordinates of the points where the graph intersects the x-axis. They are found by setting y −0 in the equation of the graph. The y-intercepts are the y-coordinates of the points where the graph intersects the y-axis. They are found by setting x −0 in its equation.

If we set y −0 in Equation 2, we get x 2 −a 2 and so the x-intercepts are 6a. Setting x −0, we get y 2 −b 2, so the y-intercepts are 6b. Using this information, together with symmetry, we sketch the ellipse in Figure 8. If a −b, the ellipse is a circle with radius a. FIGURE 6

FIGURE 7 x 0 y

1 2

4 y=x-2 x=¥

(1, _1) (4, 2)

0 x y

(0, b)

(0, _b) (a, 0) (_a, 0)

FIGURE 8 x 2 a 2 1 y 2 b 2 −1

A20 APPENDIX C Graphs of Second-Degree Equations

EXAMPLE 5 Sketch the graph of 9x 2 1 16y 2 −144. SOLUTION We divide both sides of the equation by 144:

x 2 16 1 y 2 9 −1

The equation is now in the standard form for an ellipse (2), so we have a 2 −16, b 2 −9, a −4, and b −3. The x-intercepts are 64; the y-intercepts are 63. The graph is sketched in Figure 9.

0 x y (0, 3)

(4, 0) (_4, 0)

(0, _3)  ■

■ Hyperbolas The curve with equation

3 x 2 a 2 2 y 2 b 2 −1

is called a hyperbola in standard position. Again, Equation 3 is unchanged when x is replaced by 2x or y is replaced by 2y, so the hyperbola is symmetric with respect to both axes. To find the x-intercepts we set y −0 and obtain x 2 −a 2 and x −6a. How­ ever, if we put x −0 in Equation 3, we get y 2 −2b 2, which is impossible, so there is no y-intercept. In fact, from Equation 3 we obtain

x 2 a 2 −1 1 y 2 b 2 > 1

which shows that x 2 > a 2 and so |x| −sx 2 > a. Therefore we have x > a or x < 2a. This means that the hyperbola consists of two parts, called its branches. It is sketched in Figure 10. In drawing a hyperbola it is useful to draw first its asymptotes, which are the lines y −sbyadx and y −2sbyadx shown in Figure 10. Both branches of the hyperbola approach the asymptotes; that is, they come arbitrarily close to the asymptotes. This involves the idea of a limit, which is discussed in Chapter 2. (See also Exercise 4.5.77.) By interchanging the roles of x and y we get an equation of the form

y 2 a 2 2 x 2 b 2 −1
