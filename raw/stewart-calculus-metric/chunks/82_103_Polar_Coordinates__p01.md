# 10.3 Polar Coordinates

# CHAPTER 10    Parametric Equations and Polar Coordinates

85. A string is wound around a circle and then unwound while being held taut. The curve traced by the point P at the end of the string is called the involute of the circle. If the circle has radius r and center O and the initial position of P is sr, 0d, and if the parameter is chosen as in the figure, show that parametric equations of the involute are x −rscos sin y −rssin cos O y r ¨ P T Bézier curves are used in computer-aided design (CAD) and are named after the French mathematician Pierre Bézier (1910–1999), who worked in the automotive industry. A cubic Bézier curve is determined by four control points, P0sx0, y0d, P1sx1, y1d, P2sx2, y2d, and P3sx3, y3d, and is defined by the parametric equations x −x0s1 2 td3 1 3x1ts1 2 td2 1 3x2t 2s1 2 td 1 x3t 3 y −y0s1 2 td3 1 3y1ts1 2 td2 1 3y2t 2s1 2 td 1 y3t 3 where 0 < t < 1. Notice that when t −0 we have sx, yd −sx0, y0d and when t −1 we have sx, yd −sx3, y3d, so the curve starts at P0 and ends at P3. 1. Graph the Bézier curve with control points P0s4, 1d, P1s28, 48d, P2s50, 42d, and P3s40, 5d. Then, on the same screen, graph the line segments P0P1, P1P2, and P2P3. (Exercise 10.1.37 shows how to do this.) Notice that the middle control points P1 and P2 don’t lie on the curve; the curve starts at P0, heads toward P1 and P2 without reaching them, and ends at P3. 2. From the graph in Problem 1, it appears that the tangent at P0 passes through P1 and the tangent at P3 passes through P2. Prove it. 3. Try to produce a Bézier curve with a loop by changing the second control point in Problem 1. 4. Some laser printers use Bézier curves to represent letters and other symbols. Experiment with control points until you find a Bézier curve that gives a reasonable representation of the letter C. 5. More complicated shapes can be represented by piecing together two or more Bézier curves. Suppose the first Bézier curve has control points P0, P1, P2, P3 and the second one has control points P3, P4, P5, P6. If we want these two pieces to join together smoothly, then the tangents at P3 should match and so the points P2, P3, and P4 all have to lie on this common tangent line. Using this principle, find control points for a pair of Bézier curves that represent the letter S. DISCOVERY PROJECT ; BÉZIER CURVES Polar Coordinates A coordinate system represents a point in the plane by an ordered pair of numbers called coordinates. Usually we use Cartesian coordinates, which are directed distances from two perpendicular axes. Here we describe a coordinate system introduced by Newton, called the polar coordinate system, which is more convenient for many purposes. 10.3

SECTION 10.3 Polar Coordinates ■ The Polar Coordinate System We choose a point in the plane that is called the pole (or origin) and is labeled O. Then we draw a ray (half-line) starting at O called the polar axis. This axis is usually drawn hor­izontally to the right and corresponds to the positive x-axis in Cartesian coordinates. If P is any other point in the plane, let r be the distance from O to P and let be the angle (usually measured in radians) between the polar axis and the line OP as in Fig- ­ure 1. Then the point P is represented by the ordered pair sr, d and r, are called polar coordinates of P. We use the convention that an angle is positive if measured in the counterclockwise direction from the polar axis and negative in the clockwise direction. If P −O, then r −0 and we agree that s0, d represents the pole for any value of . We extend the meaning of polar coordinates sr, d to the case in which r is negative by agreeing that, as in Figure 2, the points s2r, d and sr, d lie on the same line through O and at the same distance |r| from O, but on opposite sides of O. If r . 0, the point sr, d lies in the same quadrant as ; if r , 0, it lies in the quadrant on the opposite side of the pole. Notice that s2r, d represents the same point as sr, 1 d. EXAMPLE 1 Plot the points whose polar coordinates are given. (a) s1, 5y4d (b) s2, 3d (c) s2, 22y3d (d) s23, 3y4d SOLUTION The points are plotted in Figure 3. In part (d) the point s23, 3y4d is located three units from the pole in the fourth quadrant because the angle 3y4 is in the second quadrant and r −23 is negative. FIGURE 3 O ”_3, 3π 3π (2, 3π) O 3π ”1, 5π 5π O O ”2, _ ’ 2π 2π _ ’ ’ (a) (b) (c) (d) ■ In the Cartesian coordinate system every point has only one representation, but in the polar coordinate system each point has many representations. For instance, the point s1, 5y4d in Example 1(a) could be written as s1, 23y4d or s1, 13y4d or s21, y4d. (See Figure 4.) O 13π ”1, ’ ’ 13π O _ 3π ”1, _ ’ 3π O 5π O ”_1, π π ”1, 5π 4 ’ FIGURE 4 In fact, since a complete counterclockwise rotation is given by an angle 2, the point rep­resented by polar coordinates sr, d is also represented by sr, 1 2nd and s2r, 1 s2n 1 1dd where n is any integer. FIGURE 1 O ¨ r polar axis P(r, ¨) FIGURE 2 (_r, ¨) O ¨ (r, ¨) ¨+π

# CHAPTER 10    Parametric Equations and Polar Coordinates

■ Relationship between Polar and Cartesian Coordinates The connection between polar and Cartesian coordinates can be seen from Figure 5, in which the pole corresponds to the origin and the polar axis coincides with the positive x-axis. If the point P has Cartesian coordinates sx, yd and polar coordinates sr, d, then, from the figure, we have cos −xyr and sin −yyr. So to find the Cartesian coordinates sx, yd when the polar coordinates sr, d are known, we use the equations x −r cos y −r sin

To find polar coordinates sr, d when the Cartesian coordinates sx, yd are known, we use the equations r 2 −x 2 1 y 2 tan −y which can be deduced from Equations 1 or simply read from Figure 5. Although Equations 1 and 2 were deduced from Figure 5, which illustrates the case where r . 0 and 0 , , y2, these equations are valid for all values of r and . (See the gen­eral definition of sin and cos in Appendix D.) EXAMPLE 2 Convert the point s2, y3d from polar to Cartesian coordinates. SOLUTION Since r −2 and −y3, Equations 1 give x −r cos −2 cos 3 −2 1 2 −1 y −r sin −2 sin 3 −2 s3

−s3

Therefore the point is (1, s3 ) in Cartesian coordinates. ■ EXAMPLE 3 Represent the point with Cartesian coordinates s1, 21d in terms of polar coordinates. SOLUTION If we choose r to be positive, then Equations 2 give r −sx 2 1 y 2 −s12 1 s21d2 −s2 tan −y x −21 Since the point s1, 21d lies in the fourth quadrant, we can choose −2y4 or

−7y4. Thus one possible answer is (s2 , 2y4); another is ss2 , 7y4d. ■ NOTE Equations 2 do not uniquely determine when x and y are given because, as

increases through the interval 0 < , 2, each value of tan occurs twice. Therefore, in converting from Cartesian to polar coordinates, it’s not good enough just to find r and

that satisfy Equations 2. As in Example 3, we must choose so that the point sr, d lies in the correct quadrant. O y ¨ y r P(r, ¨)=P(x, y) FIGURE 5

SECTION 10.3 Polar Coordinates ■ Polar Curves The graph of a polar equation r −fs d, or more generally Fsr, d −0, consists of all points P that have at least one polar representation sr, d whose coordinates satisfy the equation. EXAMPLE 4 What curve is represented by the polar equation r −2 ? SOLUTION The curve consists of all points sr, d with r −2. Since r represents the distance from the point to the pole, the curve r −2 represents the circle with center O and radius 2. In general, the equation r −a represents a circle with center O and radius |a|. (See Figure 6.) ■ EXAMPLE 5 Sketch the polar curve −1. SOLUTION This curve consists of all points sr, d such that the polar angle is 1 radian. It is the straight line that passes through O and makes an angle of 1 radian with the polar axis (see Figure 7). Notice that the points sr, 1d on the line with r . 0 are in the first quadrant, whereas those with r , 0 are in the third quadrant. ■ EXAMPLE 6 (a) Sketch the curve with polar equation r −2 cos . (b) Find a Cartesian equation for this curve. SOLUTION (a) In Figure 8 we find the values of r for some convenient values of and plot the corresponding points sr, d. Then we join these points to sketch the curve, which appears to be a circle. We have used only values of between 0 and , because if we let increase beyond , we obtain the same points again.

r −2 cos

y6 s3

y4 s2

y3 y2 2y3 3y4 2s2

5y6 2s3

(2, 0) ”_1, ’ 2π ”0, ’ π ”1, ’ π ”œ„, ’ π ”œ„, ’ π ”_ œ„, ’ 5π ”_ œ„, ’ 3π (b) To convert the given equation to a Cartesian equation we use Equations 1 and 2. From x −r cos we have cos −xyr, so the equation r −2 cos becomes r −2xyr, which gives 2x −r 2 −x 2 1 y 2 or x 2 1 y 2 2 2x −0 FIGURE 6 r= 1 r=1 r=2 r=4 O (_1, 1) (_2, 1) (1, 1) (2, 1) (3, 1) ¨=1 FIGURE 7 FIGURE 8 Table of values and graph of r −2 cos

# CHAPTER 10    Parametric Equations and Polar Coordinates

Completing the square, we obtain sx 2 1d2 1 y 2 −1 which is an equation of a circle with center s1, 0d and radius 1. ■ O y ¨ r P Q EXAMPLE 7 Sketch the curve r −1 1 sin . SOLUTION Instead of plotting points as in Example 6, we first sketch the graph of r −1 1 sin in Cartesian coordinates in Figure 10 by shifting the sine curve up one unit. This enables us to read at a glance the values of r that correspond to increasing values of . For instance, we see that as increases from 0 to y2, r (the distance from O) increases from 1 to 2 (see the corresponding green arrows in Figures 10 and 11), so we sketch the corresponding part of the polar curve in Figure 11(a). As

increases from y2 to , Figure 10 shows that r decreases from 2 to 1, so we sketch the next part of the curve as in Figure 11(b). As increases from to 3y2, r decreases from 1 to 0 as shown in part (c). Finally, as increases from 3y2 to 2, r increases from 0 to 1 as shown in part (d). If we let increase beyond 2 or decrease beyond 0, we would simply re­trace this path. Putting together the parts of the curve from Figure 11(a) – (d), we sketch the complete curve in part (e). It is called a cardioid because it’s shaped like a heart. (a) (b) (c) (d) (e) O ¨=π ¨=π O ¨=π ¨=3π O ¨=2π ¨= 3π O O ¨=0 ¨=π FIGURE 11 Stages in sketching the cardioid r −1 1 sin

■ EXAMPLE 8 Sketch the curve r −cos 2 . SOLUTION As in Example 7, we first sketch r −cos 2 , 0 < < 2, in Cartesian coordinates in Figure 12. As increases from 0 to y4, Figure 12 shows that r decreases from 1 to 0 and so we draw the corresponding portion of the polar curve in Figure 13 (indicated by ). As increases from y4 to y2, r decreases from 0 to 21. This means that the distance from O increases from 0 to 1, but instead of being in the Figure 9 shows a geometric illustration that the circle in Example 6 has the equation r −2 cos . The angle OPQ is a right angle (why?) and so ry2 −cos . FIGURE 9 r ¨ π 2π 3π π FIGURE 10 r −1 1 sin in Cartesian coordinates, 0 < < 2

SECTION 10.3 Polar Coordinates first quadrant this portion of the polar curve (indicated by ) lies on the opposite side of the pole in the third quadrant. The remainder of the curve is drawn in a similar fashion, with the arrows and numbers indicating the order in which the portions are traced out. The resulting curve has four loops and is called a four-leaved rose. ¨=0 ¨=π ¨=3π ¨=π ¨=π r ¨ 2π π 5π π π 3π 3π 7π ! @ # ^ & % * $ ! @ # $ % & * ^ FIGURE 12 r −cos 2 in Cartesian coordinates FIGURE 13 Four-leaved rose r −cos 2

■ ■ Symmetry When we sketch polar curves it is sometimes helpful to take advantage of symmetry. The following three rules are explained by Figure 14. (a) If a polar equation is unchanged when is replaced by 2 , the curve is sym­metric about the polar axis. (b) If the equation is unchanged when r is replaced by 2r, or when is replaced by

1 , the curve is symmetric about the pole. (This means that the curve remains unchanged if we rotate it through 180° about the origin.) (c) If the equation is unchanged when is replaced by 2 , the curve is sym­metric about the vertical line −y2. O (r, ¨) (_r, ¨) O (r, ¨) (r, _¨) _¨ ¨ (a) (b) (c) O (r, ¨) (r, π-¨) π-¨ ¨ FIGURE 14 The curves sketched in Examples 6 and 8 are symmetric about the polar axis, since coss2 d −cos . The curves in Examples 7 and 8 are symmetric about −y2 because sins 2 d −sin and cos f2s 2 dg −cos 2 . The four-leaved rose is also symmetric about the pole. We could have used these symmetry properties in sketching the curves. For instance, in Example 6 we need only have plotted points for 0 < < y2 and then reflected about the polar axis to obtain the complete circle.

# CHAPTER 10    Parametric Equations and Polar Coordinates

■ Graphing Polar Curves with Technology Although it’s useful to be able to sketch simple polar curves by hand, we need to use a graphing calculator or computer when we are faced with a curve as complicated as the ones shown in Figures 15 and 16. FIGURE 16 r −sin2s3 y2d 1 cos2s2 y3d _2 _2 _1 _1 FIGURE 15 r −sin3s2.5 d 1 cos3s2.5 EXAMPLE 9 Graph the curve r −sins8 y5d. SOLUTION First we need to determine the domain for . So we ask ourselves: how many complete rotations are required until the curve starts to repeat itself ? If the answer is n, then sin 8s 1 2nd −sinS

5 1 16n 5 D −sin 8

and so we require that 16ny5 be an even multiple of . This will first occur when n −5. Therefore we will graph the entire curve if we specify that 0 < < 10. Figure 17 shows the resulting curve. Notice that this curve has 16 loops. ■ EXAMPLE 10 Investigate the family of polar curves given by r −1 1 c sin . How does the shape change as c changes? (These curves are called limaçons, after a French word for snail, because of the shape of the curves for certain values of c.) SOLUTION Figure 18 shows computer-drawn graphs for various values of c. (Note that we obtain the complete graph for 0 < < 2.) For c . 1 there is a loop that decreases _1 _1 FIGURE 17 r −sins8 y5d FIGURE 18 Members of the family of limaçons r −1 1 c sin

c=2.5 c=0 c=_0.2 c=_0.5 c=_0.8 c=_1 c=_2 c=1.7 c=1 c=0.7 c=0.5 c=0.2

SECTION 10.3 Polar Coordinates in size as c decreases. When c −1 the loop disappears and the curve becomes the cardioid that we sketched in Example 7. For c between 1 and 1 2 the cardioid’s cusp is smoothed out and becomes a “dimple.” When c de­creases from 1 2 to 0, the limaçon is shaped like an oval. This oval becomes more circular as c l 0, and when c −0 the curve is just the circle r −1. The remaining parts of Figure 18 show that as c becomes negative, the shapes change in reverse order. In fact, these curves are reflections about the horizontal axis of the corresponding curves with positive c. ■ Limaçons arise in the study of planetary motion. In particular, the trajectory of Mars, as viewed from the planet Earth, has been modeled by a limaçon with a loop, as in the parts of Figure 18 with |c| . 1. Table 1 gives a summary of some common polar curves. In Exercise 55 you are asked to prove analytically what we have discovered from the graphs in Figure 18. Table 1 Common Polar Curves Circles and Spiral Limaçons r −a 6 b sin

r −a 6 b cos

sa . 0, b . 0d Orientation depends on the trigonometric function (sine or cosine) and the sign of b Roses r −a sin n

r −a cos n

n-leaved if n is odd 2n-leaved if n is even Lemniscates Figure-eight-shaped curves r=a circle circle circle spiral r=a sin ¨ r=a cos ¨ r=a¨ limaçon with inner loop cardioid dimpled limaçon convex limaçon a<b a=b a>b a˘2b r=a cos 2¨ four-leaved rose three-leaved rose eight-leaved rose ﬁve-leaved rose r=a cos 3¨ r=a cos 4¨ r=a cos 5¨ r@=a@ sin 2¨ lemniscate lemniscate r@=a@ cos 2¨

# CHAPTER 10    Parametric Equations and Polar Coordinates

10.3 Exercises 1–2 Plot the point whose polar coordinates are given. Then find two other pairs of polar coordinates of this point, one with r . 0 and one with r , 0. 1. (a) s1, y4d (b) s22, 3y2d (c) s3, 2y3d 2. (a) s2, 5y6d (b) s1, 22y3d (c) s21, 5y4d 3–4 Plot the point whose polar coordinates are given. Then find the Cartesian coordinates of the point. 3. (a) s2, 3y2d (b) (s2 , y4) (c) s21, 2y6d 4. (a) (4, 4y3) (b) s22, 3y4d (c) s23, 2y3d 5–6 The Cartesian coordinates of a point are given. (i) Find polar coordinates sr, d of the point, where r . 0 and 0 < , 2. (ii) Find polar coordinates sr, d of the point, where r , 0 and 0 < , 2. 5. (a) s24, 4d (b) (3, 3s3 ) 6. (a) (s3 , 21) (b) s26, 0d 7–12 Sketch the region in the plane consisting of points whose polar coordinates satisfy the given conditions. 7. 1 , r < 3 8. r > 2, 0 < < 9. 0 < r < 1, 2y2 < < y2 10. 3 , r , 5, 2y3 < < 4y3 11. 2 < r , 4, 3y4 < < 7y4 12. r > 0, < < 5y2 13. Find the distance between the points with polar coordinates s4, 4y3d and s6, 5y3d. 14. Find a formula for the distance between the points with polar coordinates sr1, 1d and sr2, 2d. 15–20 Identify the curve by finding a Cartesian equation for the curve. 15. r 2 −5 16. r −4 sec

17. r −5 cos

18.  −y3 19. r 2cos 2 −1 20. r 2 sin 2 −1 21–26 Find a polar equation for the curve represented by the given Cartesian equation. 21. x 2 1 y 2 −7 22. x −21 23. y −s3 x 24. y −22x 2 25. x 2 1 y 2 −4y 26. x 2 2 y 2 −4 27–28 For each of the described curves, decide if the curve would be more easily given by a polar equation or a Cartesian equation. Then write an equation for the curve. 27. (a) A line through the origin that makes an angle of y6 with the positive x-axis

(b) A vertical line through the point s3, 3d 28. (a) A circle with radius 5 and center s2, 3d

(b) A circle centered at the origin with radius 4 29–32 The figure shows a graph of r as a function of in Cartesian coordinates. Use it to sketch the corresponding polar curve. 29. ¨ r π 2π 30. ¨ r π 2π _1 31. ¨ r π 2π _1 _2

SECTION 10.3 Polar Coordinates

(e) r −secs y3d (f ) r −sec

(g) r − 2, 0 < < 8 (h) r −2 1 cos 3

(i) r −2 1 coss3 y2d 57. Show that the polar equation r −a sin 1 b cos , where ab ± 0, represents a circle. Find its center and radius. 58. Show that the curves r −a sin and r −a cos intersect at right angles. 59–64 Graph the polar curve. Choose a parameter interval that produces the entire curve. 59. r −1 1 2 sins y2d (nephroid of Freeth) 60. r −s1 2 0.8 sin 2 (hippopede) 61. r −e sin 2 2 coss4 d (butterfly curve) 62. r −| tan || cot | (valentine curve) 63. r −1 1 cos999 (Pac-Man curve) 64. r −2 1 coss9 y4d 65. How are the graphs of r −1 1 sins 2 y6d and r −1 1 sins 2 y3d related to the graph of r −1 1 sin ? In general, how is the graph of r −f s d related to the graph of r −f s d? 66. Use a graph to estimate the y-coordinate of the highest points on the curve r −sin 2 . Then use calculus to find the exact value. ; ; 32. ¨ r π 2π 33–50 Sketch the curve with the given polar equation by first sketching the graph of r as a function of in Cartesian coordinates. 33. r −22 sin

34. r −1 2 cos

35. r −2s1 1 cos 36. r −1 1 2 cos

37. r − , > 0 38. r − 2, 22 < < 2 39. r −3 cos 3

40. r − 2sin 5

41. r −2 cos 4

42. r −2 sin 6

43. r −1 1 3 cos

44. r −1 1 5 sin

45. r 2 −9 sin 2

46. r 2 −cos 4

47. r −2 1 sin 3

48. r 2 −1 49. r −sin s y2d 50. r −coss y3d 51. Show that the polar curve r −4 1 2 sec (called a conchoid) has the line x −2 as a vertical asymptote by showing that lim r l6` x −2. Use this fact to help sketch the conchoid. 52. Show that the curve r −2 2 csc (a conchoid) has the line y −21 as a horizontal asymptote by showing that lim r l6` y −21. Use this fact to help sketch the conchoid. 53. Show that the curve r −sin tan (called a cissoid of Diocles) has the line x −1 as a vertical asymptote. Show also that the curve lies entirely within the vertical strip 0 < x , 1. Use these facts to help sketch the cissoid. 54. Sketch the curve sx 2 1 y 2d3 −4x 2y 2. 55. (a) In Example 10 the graphs suggest that the limaçon r −1 1 c sin has an inner loop when | c| . 1. Prove that this is true, and find the values of that correspond to the inner loop.

(b) From Figure 18 it appears that the limaçon loses its dimple when c −1 2. Prove this. 56. Match the polar equations with the graphs labeled I–IX. Give reasons for your choices.

(a) r −cos 3

(b) r −ln , 1 < < 6

(c) r −coss y2d (d) r −coss y3d
