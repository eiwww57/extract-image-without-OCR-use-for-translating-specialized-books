# 14.8 Lagrange Multipliers

48. Find the direction in which f sx, y, zd −ze x y increases most rapidly at the point s0, 1, 2d. What is the maximum rate of increase? 49. The contour map shows wind speed in km/h during Hurricane Andrew on August 24, 1992. Use it to estimate the value of the directional derivative of the wind speed at Homestead, Florida, in the direction of the eye of the hurricane. Key West Distance in kilometers Homestead 50. Find parametric equations of the tangent line at the point s22, 2, 4d to the curve of intersection of the surface z −2x 2 2 y 2 and the plane z −4. 51–54 Find the local maximum and minimum values and saddle points of the function. You are encouraged to graph the function with a domain and viewpoint that reveals all the important aspects of the function. 51. f sx, yd −x 2 2 xy 1 y 2 1 9x 2 6y 1 10 52. f sx, yd −x 3 2 6xy 1 8y 3 53. f sx, yd −3xy 2 x 2y 2 xy 2 54. f sx, yd −sx 2 1 yde yy2 55–56 Find the absolute maximum and minimum values of f on the set D. 55. f sx, yd −4xy 2 2 x 2y 2 2 xy 3; D is the closed triangular region in the xy-plane with vertices s0, 0d, s0, 6d, and s6, 0d 56. f sx, yd −e2x 22y 2sx 2 1 2y 2d; D is the disk x 2 1 y 2 < 4 57. Use a graph or level curves or both to estimate the local maximum and minimum values and saddle points of f sx, yd −x 3 2 3x 1 y 4 2 2y 2. Then use calculus to find these values precisely. ; 58. Use a graphing calculator or computer (or Newton’s method) to find the critical points of f sx, yd −12 1 10y 2 2x 2 2 8xy 2 y 4

correct to three decimal places. Then classify the critical points and find the highest point on the graph. 59–62 Use Lagrange multipliers to find the maximum and minimum values of f subject to the given constraint(s). 59. f sx, yd −x 2y, x 2 1 y 2 −1 60. f sx, yd −1 x 1 1 y , 1 x 2 1 1 y 2 −1 61. f sx, y, zd −xyz, x 2 1 y 2 1 z 2 −3 62. f sx, y, zd −x 2 1 2y 2 1 3z2;

x 1 y 1 z −1, x 2 y 1 2z −2 63. Find the points on the surface xy 2z3 −2 that are closest to the origin. 64. In this problem we identify a point sa, bd on the line 16x 1 15y −100 such that the sum of the distances from s23, 0d to sa, bd and from sa, bd to s3, 0d is a minimum.

(a) Write a function f that gives the sum of the distances from s23, 0d to a point sx, yd and from sx, yd to s3, 0d. Let tsx, yd −16x 1 15y. Following the method of Lagrange multipliers, we wish to find the minimum value of f subject to the constraint tsx, yd −100. Graph the constraint curve along with several level curves of f, and then use the graph to estimate the minimum value of f. What point sa, bd on the line minimizes f ?

(b) Verify that the gradient vectors =f sa, bd and =tsa, bd are parallel. 65. A pentagon is formed by placing an isosceles triangle on a rectangle, as shown in the figure. If the pentagon has fixed perimeter P, find the lengths of the sides of the pentagon that maximize the area of the pentagon. = = ¨ ; ;

1. A rectangle with length L and width W is cut into four smaller rectangles by two lines parallel to the sides. Find the maximum and minimum values of the sum of the squares of the areas of the smaller rectangles. 2. Marine biologists have determined that when a shark detects the presence of blood in the water, it will swim in the direction in which the concentration of the blood increases most rapidly. Based on certain tests, the concentration of blood (in parts per million) at a point Psx, yd on the surface of seawater is approximated by Csx, yd −e2sx212y2dy104

where x and y are measured in meters in a rectangular coordinate system with the blood source at the origin.

(a) Identify the level curves of the concentration function and sketch several members of this family together with a path that a shark will follow to the source.

(b) Suppose a shark is at the point sx0, y0d when it first detects the presence of blood in the water. Find an equation of the shark’s path by setting up and solving a differential equation. 3. A long piece of galvanized sheet metal with width w is to be bent into a symmetric form with three straight sides to make a rain gutter. A cross-section is shown in the figure.

(a) Determine the dimensions that allow the maximum possible flow; that is, find the dimensions that give the maximum possible cross-sectional area.

(b) Would it be better to bend the metal into a gutter with a semicircular cross-section? ¨ ¨ w-2x 4. For what values of the number r is the function f sx, y, zd −H sx 1 y 1 zdr x 2 1 y 2 1 z 2 if sx, y, zd ± s0, 0, 0d if sx, y, zd −s0, 0, 0d

continuous on R 3 ? 5. Suppose f is a differentiable function of one variable. Show that all tangent planes to the surface z −x f syyxd intersect in a common point. 6. (a) Newton’s method for approximating a solution of an equation f sxd −0 (see Section 4.8) can be adapted to approximating a solution of a system of equations f sx, yd −0 and tsx, yd −0. The surfaces z −f sx, yd and z −tsx, yd intersect in a curve that intersects the xy-plane at the point sr, sd, which is the solution of the system. If an initial approximation sx1, y1d is close to this point, then the tangent planes to the surfaces at sx1, y1d intersect in a straight line that intersects the xy-plane in a point sx2, y2d, which should be closer to sr, sd. (Compare with Figure 4.8.2.) Show that x2 −x1 2 fty 2 fyt fx ty 2 fy tx and y2 −y1 2 fxt 2 ftx fx ty 2 fy tx

where f, t, and their partial derivatives are evaluated at sx1, y1d. If we continue this procedure, we obtain successive approximations sxn, ynd.

(b) It was Thomas Simpson (1710 –1761) who formulated Newton’s method as we know it today and who extended it to functions of two variables as in part (a). (See the Problems Plus

biography of Simpson in Section 7.7.) The example that he gave to illustrate the method was to solve the system of equations x x 1 y y −1000 x y 1 y x −100

In other words, he found the points of intersection of the curves in the figure. Use the method of part (a) to find the coordinates of the points of intersection correct to six decimal places. y xx+yy=1000 xy+yx=100 7. If the ellipse x 2ya 2 1 y 2yb 2 −1 is to enclose the circle x 2 1 y 2 −2y, what values of a and b minimize the area of the ellipse? 8. Show that the maximum value of the function f sx, yd −sax 1 by 1 cd2 x 2 1 y 2 1 1

is a 2 1 b 2 1 c 2.

 Hint: One method for attacking this problem is to use the Cauchy-Schwarz Inequality: | a b| < | a|| b|

(See Exercise 12.3.61.)
