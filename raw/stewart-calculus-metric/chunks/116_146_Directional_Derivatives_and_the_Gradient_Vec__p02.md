# 14.6 Directional Derivatives and the Gradient Vector

1. Level curves for barometric pressure (in millibars) are shown for 6:00 am on a day in November. A deep low with pressure 972 mb is moving over northeast Iowa. The distance along the red line from K (Kearney, Nebraska) to S (Sioux City, Iowa) is 300 km. Estimate the value of the directional derivative of the pressure function at Kearney in the direction of Sioux City. What are the units of the directional derivative?

1012

1012 1008

1008 1004 1000 996 992 988 980 976 984 1016 10201024

972 K S

2. The contour map shows the average maximum temperature for November 2004 (in °C ). Estimate the value of the directional derivative of this temperature function at Dubbo, New South Wales, in the direction of Sydney. What are the units?

Sydney Dubbo 30

27 24 24

21 18 0 | 100 | 200 | 300 (Distance in kilometers)

3. The wind-chill index W is the perceived temperature when the actual temperature is T and the wind speed is v, so we can write W −f sT, vd. The following table of values is an excerpt from Table 1 in Section 14.1. Use the table to estimate the value of Du f s220, 30d, where u −si 1 jdys2 .

18 24 30 37 20 26 33 39 21 27 34 41 22 29 35 42 23 30 36 43 T v | 20 | 30 | 40 | 50 | 60

10 15 20 25 Actual temperature (°C) 70 23 30 37 44 Wind speed (km/h)

4–7 Find the directional derivative of f at the given point in the direction indicated by the angle . 4. f sx, yd −xy 3 2 x 2, s1, 2d, −y3 5. f sx, yd −y cossxyd, s0, 1d, −y4 6. f sx, yd −s2x 1 3y , s3, 1d, −2y6 7. f sx, yd −arctansxyd , s2, 23d, −3y4

8–12 (a) Find the gradient of f. (b) Evaluate the gradient at the point P. (c) Find the rate of change of f at P in the direction of the vector u. 8. f sx, yd −x 2e y, Ps3, 0d, u −1 5s3i 2 4 jd 9. f sx, yd −xyy, Ps2, 1d, u −3 5 i 1 4 5 j 10. f sx, yd −x 2 ln y, Ps3, 1d, u −2 5 13 i 1 12 13 j 11. f sx, y, zd −x 2yz 2 xyz 3, Ps2, 21, 1d, u −k0, 4 5, 23 5 l 12. f sx, y, zd −y 2e xyz, Ps0, 1, 21d, u −k 3 13, 4 | 13, 12 | 13l

13–19 Find the directional derivative of the function at the given point in the direction of the vector v. 13. f sx, yd −e x sin y, s0, y3d, v −k26, 8 l

14. f sx, yd − x x 2 1 y 2, s1, 2d, v −k3, 5 l 15. tss, td −s st , s2, 4d, v −2i 2 j 16. tsu, vd −u 2e2v, s3, 0d, v −3i 1 4 j 17. f sx, y, zd −x 2y 1 y 2z, s1, 2, 3d, v −k2, 21, 2 l

18. f sx, y, zd −xy 2 tan21z, s2, 1, 1d, v −k1, 1, 1 l

19. hsr, s, td −lns3r 1 6s 1 9td, s1, 1, 1d, v −4i 1 12j 1 6k

20. Use the figure to estimate Du f s2, 2d. y

x 0 (2, 2)

±f(2, 2) u

21–25 Find the directional derivative of the function at the point P in the direction of the point Q. 21. f sx, yd −x 2y 2 2 y 3, Ps1, 2d, Qs23, 5d 22. f sx, yd −x y 2, Ps3, 21d, Qs22, 11d 23. f sx, yd −sxy , Ps2, 8d, Qs5, 4d 24. f sx, y, zd −xy 2z 3, Ps2, 1, 1d, Qs0, 23, 5d 25. f sx, y, zd −xy 2 xy 2z 2, Ps2, 21, 1d, Qs5, 1, 7d

26. The contour map of a function f is shown. At points P, Q, and R, draw an arrow to indicate the direction of the gradient vector.

x y

10 8 6 4 2 4 6 6 8 10 8

10 P R

Q

27–32 Find the maximum rate of change of f at the given point and the direction in which it occurs. 27. f sx, yd −5xy 2, s3, 22d

28. f ss, td − s s 2 1 t 2, s21, 1d 29. f sx, yd −sinsxyd, s1, 0d 30. f sx, y, zd −x lnsyzd, (1, 2, 1 2) 31. f sx, y, zd −xysy 1 zd, s8, 1, 3d 32. f sp, q, rd −arctanspqrd, s1, 2, 1d

33. Direction of Most Rapid Decrease (a) Show that a differentiable function f decreases most rapidly at x in the direction opposite the gradient vector, that is, in the direction of 2=f sxd, and that the maximum rate of decrease is 2|=f sxd|. (b) Use the result of part (a) to find the direction in which the function f sx, yd −x 4y 2 x 2y 3 decreases fastest at the point s2, 23d. What is the rate of decrease? 34. Find the directions in which the directional derivative of f sx, yd −x 2 1 xy 3 at the point s2, 1d has the value 2.

35. Find all points at which the direction of greatest rate of change of the function f sx, yd −x 2 1 y 2 2 2x 2 4y is i 1 j.

36. Near a buoy, the depth of a lake at the point with coordi­nates sx, yd is z −200 1 0.02x 2 2 0.001y 3, where x, y, and z are measured in meters. A fisherman in a small boat starts at the point s80, 60d and moves toward the buoy, which is located at s0, 0d. Is the water under the boat getting deeper or shallower when he departs? Explain.

37. The temperature T in a metal ball is inversely proportional to the distance from the center of the ball, which we take to be the origin. The temperature at the point s1, 2, 2d is 120°. (a) Find the rate of change of T at s1, 2, 2d in the direction toward the point s2, 1, 3d. (b) Show that at any point in the ball the direction of greatest increase in temperature is given by a vector that points toward the origin. 38. The temperature at a point sx, y, zd is given by Tsx, y, zd −200e2x223y229z2 where T is measured in °C and x, y, z in meters. (a) Find the rate of change of temperature at the point Ps2, 21, 2d in the direction toward the point s3, 23, 3d. (b) In which direction does the temperature increase fastest at P? (c) Find the maximum rate of increase at P.

39. Suppose that over a certain region of space the electrical potential V is given by Vsx, y, zd −5x 2 2 3xy 1 xyz. (a) Find the rate of change of the potential at Ps3, 4, 5d in the direction of the vector v −i 1 j 2 k. (b) In which direction does V change most rapidly at P? (c) What is the maximum rate of change at P?

40. Suppose you are climbing a hill whose shape is given by the equation z −1000 2 0.005x 2 2 0.01y 2, where x, y, and z are measured in meters, and you are standing at a point with coordinates s60, 40, 966d. The positive x-axis points east and the positive y-axis points north. (a) If you walk due south, will you start to ascend or descend? At what rate? (b) If you walk northwest, will you start to ascend or descend? At what rate? (c) In which direction is the slope largest? What is the rate of ascent in that direction? At what angle above the horizontal does the path in that direction begin?

41. Let f be a function of two variables that has continuous partial derivatives and consider the points As1, 3d, Bs3, 3d, Cs1, 7d, and Ds6, 15d. The directional derivative of f at A in the direction of the vector AB l is 3, and the directional derivative at A in the direction of AC l is 26. Find the directional derivative of f at A in the direction of the vector AD l.

47–52 Find equations of (a) the tangent plane and (b) the normal line to the given surface at the specified point. 47. 2sx 2 2d2 1 sy 2 1d2 1 sz 2 3d2 −10, s3, 3, 5d 48. x −y 2 1 z 2 1 1, s3, 1, 21d 49. xy 2z 3 −8, s2, 2, 1d 50. xy 1 yz 1 zx −5, s1, 2, 1d 51. x 1 y 1 z −e xyz, s0, 0, 1d 52. ­x 4 1 y 4 1 z 4 −3x 2y 2z 2, s1, 1, 1d

53–54 Graph the surface, the tangent plane, and the normal line at the given point on the same screen. Choose a viewpoint so that you get a good view of all three objects. 53. xy 1 yz 1 zx −3, s1, 1, 1d 54. xyz −6, s1, 2, 3d

55. If f sx, yd −xy, find the gradient vector =f s3, 2d and use it to find the tangent line to the level curve f sx, yd −6 at the point s3, 2d. Sketch the level curve, the tangent line, and the gradient vector. 56. If tsx, yd −x 2 1 y 2 2 4x, find the gradient vector =ts1, 2d and use it to find the tangent line to the level curve tsx, yd −1 at the point s1, 2d. Sketch the level curve, the tangent line, and the gradient vector. 57. Show that the equation of the tangent plane to the ellipsoid x 2ya 2 1 y 2yb 2 1 z2yc 2 −1 at the point sx0, y0, z0d can be written as xx0 | a 2 1 yy0 | b 2 1 zz0 c 2 −1

58. Find the equation of the tangent plane to the hyperboloid x 2ya 2 1 y 2yb 2 2 z2yc 2 −1 at sx0, y0, z0d and express it in a form similar to the one in Exercise 57. 59. Show that the equation of the tangent plane to the elliptic paraboloid zyc −x 2ya 2 1 y 2yb 2 at the point sx0, y0, z0d can be written as 2xx0 a 2 1 2yy0 b 2 −z 1 z0 c 60. At what point on the ellipsoid x 2 1 y 2 1 2z2 −1 is the tangent plane parallel to the plane x 1 2y 1 z −1? 61. Are there any points on the hyperboloid x 2 2 y 2 2 z2 −1 where the tangent plane is parallel to the plane z −x 1 y? 62. Show that the ellipsoid 3x 2 1 2y 2 1 z2 −9 and the sphere x 2 1 y 2 1 z2 2 8x 2 6y 2 8z 1 24 −0 are tangent to each other at the point s1, 1, 2d. (This means that they have a common tangent plane at the point.) 63. Show that every plane that is tangent to the cone x 2 1 y 2 −z2 passes through the origin. 64. Show that every normal line to the sphere x 2 1 y 2 1 z2 −r 2 passes through the center of the sphere. ; 42. Shown is a topographic map of Blue River Pine Provincial Park in British Columbia. Draw curves of steepest descent from point A (descending to Mud Lake) and from point B.

2000 m 2200 m 2200 m

2200 m Blue River Blue River

Smoke Creek Smoke Creek

North Thompson River North Thompson River Mud Lake Mud Lake

Mud Creek Mud Creek BLUE RIVER

A

B 1000 m

43. Show that the operation of taking the gradient of a function has the given property. Assume that u and v are differen­tiable functions of x and y and that a, b are constants. (a) =sau 1 bvd −a =u 1 b =v (b) =suvd −u =v 1 v =u (c) =S u vD −v =u 2 u =v v 2 (d) =un −nu n21 =u

44. Sketch the gradient vector =f s4, 6d for the function f whose level curves are shown. Explain how you chose the direction and length of this vector.

2 0 2 4 6

4 | 6 | x y

_1 0 1 3 5 _3 _5 (4, 6)

45 – 46 Second Directional Derivatives The second directional derivative of f sx, yd is Du 2 f sx, yd −DufDu f sx, ydg 45. If f sx, yd −x 3 1 5x 2y 1 y 3 and u −k3 5, 4 5l, calculate Du 2 f s2, 1d. 46. (a) If u −ka, bl is a unit vector and f has continuous second partial derivatives, show that

Du 2 f −fxxa 2 1 2fxyab 1 fyyb2 (b) Find the second directional derivative of f sx, yd −xe 2y in the direction of v −k4, 6 l.
