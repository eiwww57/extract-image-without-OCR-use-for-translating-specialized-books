# 3.5 Implicit Differentiation

100. On every exponential curve y −b x sb . 0, b ± 1d, there is exactly one point sx0, y0d at which the tangent line to the curve passes through the origin. Show that in every case, y0 −e. [Hint: You may wish to use Formula 1.5.10.] 101. If F −f + t + h , where f, t, and h are differentiable functions, use the Chain Rule to show that F9sxd −f 9stshsxdd ? t9shsxdd ? h9sxd 102. If F −f + t, where f and t are twice differentiable functions, use the Chain Rule and the Product Rule to show that the second derivative of F is given by F0sxd −f 0stsxdd ? [t9sxd]2 1 f 9stsxdd ? t0sxd 99. Let c be the x-intercept of the tangent line to the curve y −b x sb . 0, b ± 1d at the point sa, bad. Show that the distance between the points sa, 0d and sc, 0d is the same for all values of a.

x y

0 y=bx

(a, ba)

c a

Implicit Differentiation ■ Implicitly Defined Functions The functions that we have met so far can be described by expressing one variable explicitly in terms of another variable —for example, y −sx 3 1 1 or y −x sin x or, in general, y −fsxd. Some functions, however, are defined implicitly by a relation 3.5 An approach path for an aircraft landing is shown in the figure and satisfies the following conditions: (i) The cruising altitude is h when descent starts at a horizontal distance , from touchdown at the origin. (ii) The pilot must maintain a constant horizontal speed v throughout descent. (iii) The absolute value of the vertical acceleration should not exceed a constant k (which is much less than the acceleration due to gravity). 1. Find a cubic polynomial Psxd −ax 3 1 bx 2 1 cx 1 d that satisfies condition (i) by imposing suitable conditions on Psxd and P9sxd at the start of descent and at touchdown. 2. Use conditions (ii) and (iii) to show that

6hv 2 ,2 < k

3. Suppose that an airline decides not to allow vertical acceleration of a plane to exceed k −1385 kmyh2. If the cruising altitude of a plane is 11,000 m and the speed is 480 kmyh, how far away from the airport should the pilot start descent?

4. Graph the approach path if the conditions stated in Problem 3 are satisfied. y

x 0 y=P(x) h

; APPLIED PROJECT WHERE SHOULD A PILOT START DESCENT?

between x and y such as 1 x 2 1 y 2 −25 or 2 x 3 1 y 3 −6xy In some cases it is possible to solve such an equation for y as an explicit function (or several functions) of x. For instance, if we solve Equation 1 for y, we get y −6s25 2 x 2 , so two of the functions determined by the implicit Equation l are fsxd −s25 2 x 2 and tsxd −2s25 2 x 2 . The graphs of f and t are the upper and lower semicircles of the cir­cle x 2 1 y 2 −25. (See Figure 1.)

0 x y

0 x y

0 x y

(a) ≈+¥=25 | (b) ƒ=œ„„„„„„ | 25-≈ | (c) ©=_œ„„„„„„ | 25-≈

It’s not easy to solve Equation 2 for y explicitly as a function of x by hand. (Even if we use technology, the resulting expressions are very complicated.) Nonetheless, (2) is the equation of a curve called the folium of Descartes shown in Figure 2 and it implicitly defines y as several functions of x. The graphs of three such functions are shown in Figure 3. When we say that f is a function defined implicitly by Equa­tion 2, we mean that the equation x 3 1 f fsxdg 3 −6x fsxd is true for all values of x in the domain of f.

FIGURE 2 The folium of Descartes FIGURE 3 Graphs of three functions defined implicitly by the folium of Descartes x y

0 ˛+Á=6xy

x y

0 x y

0 x y

0

■ Implicit Differentiation Fortunately, we don’t need to solve an equation for y in terms of x in order to find the derivative of y. Instead we can use the method of implicit differentiation. This consists of differentiating both sides of the equation with respect to x and then solving the resulting equation for dyydx. In the examples and exercises of this section it is always assumed that the given equation determines y implicitly as a differentiable function of x so that the method of implicit differentiation can be applied. FIGURE 1

EXAMPLE 1 If x 2 1 y 2 −25, find dy dx . Then find an equation of the tangent to the circle x 2 1 y 2 −25 at the point s3, 4d. SOLUTION 1 Differentiate both sides of the equation x 2 1 y 2 −25: d dx sx 2 1 y 2d −d dx s25d d dx sx 2d 1 d dx sy 2d −0

Remembering that y is a function of x and using the Chain Rule, we have

dx sy 2d −d | d | dy sy 2d dy | dx −2y dy dx

Thus 2x 1 2y dy dx −0 Now we solve this equation for dyydx: dy dx −2 x y At the point s3, 4d we have x −3 and y −4, so dy dx −2 3 4 An equation of the tangent to the circle at s3, 4d is therefore y 2 4 −23 4sx 2 3d or 3x 1 4y −25 SOLUTION 2 Solving the equation x 2 1 y 2 −25 for y, we get y −6s25 2 x 2 . The point s3, 4d lies on the upper semicircle y −s25 2 x 2 and so we consider the function fsxd −s25 2 x 2 . Differentiating f using the Chain Rule, we have

f9sxd −1 2s25 2 x 2d21y2 d dx s25 2 x 2d

−1 2s25 2 x 2d21y2s22xd −2 x s25 2 x 2 At the point s3, 4d we have

f9s3d −2 3 s25 2 32 −23 4

and, as in Solution 1, an equation of the tangent is 3x 1 4y −25. ■

NOTE 1 The expression dyydx −2xyy in Solution 1 gives the derivative in terms of both x and y. It is correct no matter which function y is determined by the given equation. For instance, for y −fsxd −s25 2 x 2 we have dy dx −2 x y −2 x s25 2 x 2 Example 1 illustrates that even when it is possible to solve an equation explicitly for y in terms of x, it may be easier to use implicit differentiation.

whereas for y −tsxd −2s25 2 x 2 we have dy dx −2x y −2 x 2s25 2 x 2 − x s25 2 x 2

EXAMPLE 2 (a) Find y9 if x 3 1 y 3 −6xy. (b) Find the tangent to the folium of Descartes x 3 1 y 3 −6xy at the point s3, 3d. (c) At what point in the first quadrant is the tangent line horizontal?

SOLUTION (a) Differentiating both sides of x 3 1 y 3 −6xy with respect to x, regarding y as a function of x, and using the Chain Rule on the term y 3 and the Product Rule on the term 6xy, we get 3x 2 1 3y 2y9 −6xy9 1 6y or x 2 1 y 2y9 −2xy9 1 2y

We now solve for y9: y 2y9 2 2xy9 −2y 2 x 2 sy 2 2 2xdy9 −2y 2 x 2 y9 −2y 2 x 2 y 2 2 2x

(b) When x −y −3, y9 −2 3 2 32 32 2 2 3 −21 and a glance at Figure 4 confirms that this is a reasonable value for the slope at s3, 3d. So an equation of the tangent to the folium at s3, 3d is y 2 3 −21sx 2 3d or x 1 y −6 (c) The tangent line is horizontal if y9 −0. Using the expression for y9 from part (a), we see that y9 −0 when 2y 2 x 2 −0 (provided that y 2 2 2x ± 0d. Substituting y −1 2 x 2 in the equation of the curve, we get x 3 1 (1 | 2x 2) | 3 −6x (1 | 2x 2) which simplifies to x 6 −16x 3. Since x ± 0 in the first quadrant, we have x 3 −16. If x −161y3 −24y3, then y −1 2s28y3d −25y3. Thus the tangent is horizontal at s24y3, 25y3d, which is approximately (2.5198, 3.1748). Looking at Figure 5, we see that our answer is reasonable. ■

NOTE 2 There is a formula for the three solutions of a cubic equation that is like the quad­ratic formula but much more complicated. If we use this formula (or a computer) to solve the equation x 3 1 y 3 −6xy for y in terms of x, we get three functions determined by the equations: y −fsxd −s | 3 21 | 2 x 3 1 s1 | 4 x 6 2 8x 3 1 s | 3 21 | 2 x 3 2 s1 | 4 x 6 2 8x 3 and

y −1 2 f2fsxd 6 s23 (s | 3 21 | 2 x 3 1 s1 | 4 x 6 2 8x 3 2 s | 3 21 | 2 x 3 2 s1 | 4 x 6 2 8x 3 )g We can use either of the notations dyydx or y9 for the derivative of y with respect to x.

0 y

x (3, 3)

FIGURE 4

FIGURE 5 4

0 4

(These are the three functions whose graphs are shown in Figure 3.) You can see that the method of implicit differentiation saves an enormous amount of work in cases such as this. Moreover, implicit differentiation works just as easily for equations such as y 5 1 3x 2y 2 1 5x 4 −12 for which it is impossible to find an expression for y in terms of x.

EXAMPLE 3 Find y9 if sinsx 1 yd −y 2 cos x. SOLUTION Differentiating implicitly with respect to x and remembering that y is a function of x, we get cossx 1 yd s1 1 y9d −y 2s2sin xd 1 scos xds2yy9d (Note that we have used the Chain Rule on the left side and the Product Rule and Chain Rule on the right side.) If we collect the terms that involve y9, we get cossx 1 yd 1 y 2 sin x −s2y cos xdy9 2 cossx 1 yd y9

So y9 − y 2 sin x 1 cossx 1 yd 2y cos x 2 cossx 1 yd Figure 6, drawn by a computer, shows part of the curve sinsx 1 yd −y 2 cos x. As a check on our calculation, notice that y9 −21 when x −y −0 and it appears from the graph that the slope is approximately 21 at the origin. ■

Figures 7, 8, and 9 show three more curves produced by a computer. In Exercises 45–46 you will have an opportunity to create and examine unusual curves of this nature.

15

_15 _15 15 4

_4 _4 4 12

_12 _12 12

FIGURE 7 sx 2 2 1dsx 2 2 4dsx 2 2 9d −y 2sy 2 2 4dsy 2 2 9d FIGURE 8 cossx 2 sin yd −sinsy 2 sin xd FIGURE 9 sinsxyd −sin x 1 sin y

■ Second Derivatives of Implicit Functions The following example shows how to find the second derivative of a function that is defined implicitly.

EXAMPLE 4 Find y99 if x 4 1 y 4 −16. SOLUTION Differentiating the equation implicitly with respect to x, we get 4x 3 1 4y 3y9 −0 Solving for y9 gives

3 y9 −2 x 3 y 3 Abel and Galois The Norwegian mathematician Niels Abel proved in 1824 that no general formula in terms of radicals can be given for the solutions of the equation psxd −0, where p is a polynomial of degree 5 with integer coeffici ts. Later the French mathematician Evariste Galois proved that it is impossible to find a gene al formula in terms of radicals for the solutions of an equation psxd −0, where p is a polynomial of degree n > 5 .

2

_2 _2 2

FIGURE 6

To find y99 we differentiate this expression for y9 using the Quotient Rule and remembering that y is a function of x:

y99 −d dx S2 x 3 y 3D −2 y 3 sdydxdsx 3d 2 x 3 sdydxdsy 3d sy 3d2 −2 y 3 3x 2 2 x 3s3y 2y9d y 6

If we now substitute Equation 3 into this expression, we get

y99 −2 3x 2y 3 2 3x 3y 2S2 x 3 y 3D y 6 −2 3sx 2y 4 1 x 6d y 7 −2 3x 2sy 4 1 x 4d y 7 But the values of x and y must satisfy the original equation x 4 1 y 4 −16. So the answer simplifies to y99 −2 3x 2s16d y 7 −248 x 2 y 7  ■

FIGURE 10 x 2 y

2 0 x$+y$=16 Figure 10 shows the graph of the curve x 4 1 y 4 −16 of Example 4. Notice that it’s a stretched and flat­tened version of the circle x 2 1 y 2 −4. For this reason it’s sometimes called a fat circle. It starts out very steep on the left but quickly becomes very flat. This can be seen from the expression y9 −2 x 3 y 3 −2S x yD 3

3.5 Exercises

1–4 (a) Find y9 by implicit differentiation. (b) Solve the equation explicitly for y and differentiate to get y9 in terms of x. (c) Check that your solutions to parts (a) and (b) are consistent by substituting the expression for y into your solution for part (a). 1. 5x 2 2 y 3 −7 2. 6x 4 1 y 5 −2x

3. sx 1 sy −1 4. 2 x 2 1 y −4

5–22 Find dyydx by implicit differentiation. 5. x 2 2 4xy 1 y 2 −4 6. 2x 2 1 xy 2 y 2 −2 7. x 4 1 x 2y 2 1 y 3 −5 8. x 3 2 xy 2 1 y 3 −1 9. x 2 x 1 y −y 2 1 1 10. xe y −x 2 y

11. sin x 1 cos y −2x 2 3y 12. e x sin y −x 1 y

13. sinsx 1 yd −cos x 1 cos y 14. tansx 2 yd −2xy3 1 1 15. y cos x −x 2 1 y 2 16. sinsxyd −cossx 1 yd 17. 2xe y 1 ye x −3 18. sin x cos y −x 2 2 5y 19. sx 1 y −x 4 1 y 4 20. xy −sx 2 1 y 2 21. e xyy −x 2 y 22. cossx 2 1 y 2d −xe y

23. If f sxd 1 x 2 f f sxdg 3 −10 and f s1d −2, find f 9s1d. 24. If tsxd 1 x sin tsxd −x 2, find t9s0d.

37. (a) The curve with equation y 2 −5x 4 2 x 2 is called a kampyle of Eudoxus. Find an equation of the tangent line to this curve at the point s1, 2d. (b) Illustrate part (a) by graphing the curve and the tangent line on a common screen. (Graph the implicitly defined curve if possible, or you can graph the upper and lower halves separately.) 38. (a) The curve with equation y 2 −x 3 1 3x 2 is called the Tschirnhausen cubic. Find an equation of the tangent line to this curve at the point s1, 22d. (b) At what points does this curve have horizontal tangents? (c) Illustrate parts (a) and (b) by graphing the curve and the tangent lines on a common screen. 39–42 Find y99 by implicit differentiation. Simplify where possible. 39. x 2 1 4y 2 −4 40. x 2 1 xy 1 y 2 −3 41. sin y 1 cos x −1 42. x 3 2 y 3 −7

43. If xy 1 e y −e, find the value of y99 at the point where x −0. 44. If x 2 1 xy 1 y 3 −1, find the value of y999 at the point where x −1. 45. Fanciful shapes can be created by using software that can graph implicitly defined curves. (a) Graph the curve with equation ysy 2 2 1dsy 2 2d −xsx 2 1dsx 2 2d At how many points does this curve have horizontal tangents? Estimate the x-coordinates of these points. (b) Find equations of the tangent lines at the points (0, 1) and (0, 2). (c) Find the exact x-coordinates of the points in part (a). (d) Create even more fanciful curves by modifying the equation in part (a). 46. (a) The curve with equation 2y 3 1 y 2 2 y 5 −x 4 2 2x 3 1 x 2 has been likened to a bouncing wagon. Graph this curve and discover why. (b) At how many points does this curve have horizontal tangent lines? Find the x-coordinates of these points. 47. Find the points on the lemniscate in Exercise 35 where the tangent is horizontal. 48. Show by implicit differentiation that the tangent line to the ellipse

x 2 a 2 1 y 2 b2 −1 at the point sx0, y0d has equation x0x a 2 1 y0y b2 −1 ;

;

;

; 25–26 Regard y as the independent variable and x as the dependent variable and use implicit differentiation to find dxydy. 25. x 4y2 2 x 3y 1 2xy3 −0 26. y sec x −x tan y

27–36 Use implicit differentiation to find an equation of the tangent line to the curve at the given point. 27. yesin x −x cos y, s0, 0d 28. tansx 1 yd 1 secsx 2 yd −2, sy8, y8d 29. x 2y3 1 y 2y3 −4, (23 s3, 1) (astroid) 30. y 2s6 2 xd −x 3, (2, s2 ) (cissoid of Diocles) 31. x 2 2 xy 2 y 2 −1, s2, 1d (hyperbola) 32. x 2 1 2xy 1 4y 2 −12, s2, 1d (ellipse) 33. x2 1 y2 −s2x2 1 2y2 2 xd2, (0, 1 2) (cardioid)

x y

34. x 2y 2 −s y 1 1d2s4 2 y 2d, (2 s3, 1) (conchoid of Nicomedes)

x y

0

35. 2sx 2 1 y 2d2 −25sx 2 2 y 2d, s3, 1d (lemniscate)

x y

0

36. y2sy2 2 4d −x2sx2 2 5d, s0, 22d (devil’s curve)

x y

49. Find an equation of the tangent line to the hyperbola

x 2 a 2 2 y 2 b2 −1 at the point sx0, y0d. 50. Show that the sum of the x- and y-intercepts of any tangent line to the curve sx 1 sy −sc is equal to c. 51. Show, using implicit differentiation, that any tangent line at a point P to a circle with center O is perpendicular to the radius OP. 52. The Power Rule can be proved using implicit differentiation for the case where n is a rational number, n −pyq, and y −f sxd −x n is assumed beforehand to be a differentiable function. If y −x pyq, then y q −x p. Use implicit differentiation to show that y9− p q x s pyqd21

53–56 Orthogonal Trajectories Two curves are orthogonal if their tangent lines are perpendicular at each point of intersection. Show that the given families of curves are orthogonal trajectories of each other; that is, every curve in one family is orthogonal to every curve in the other family. Sketch both families of curves on the same axes. 53. x 2 1 y 2 −r 2, ax 1 by −0 54. x 2 1 y 2 −ax, x 2 1 y 2 −by 55. y −cx 2, x 2 1 2y 2 −k 56. y −ax 3, x 2 1 3y 2 −b

57. Show that the ellipse x 2ya 2 1 y 2yb 2 −1 and the hyperbola x 2yA2 2 y 2yB 2 −1 are orthogonal trajectories if A2 , a 2 and a 2 2 b 2 −A2 1 B 2 (so the ellipse and hyperbola have the same foci). 58. Find the value of the number a such that the families of curves y −sx 1 cd21 and y −asx 1 kd1y3 are orthogonal trajectories. 59. The van der Waals equation for n moles of a gas is SP 1 n 2a V 2DsV 2 nbd −nRT where P is the pressure, V is the volume, and T is the temperature of the gas. The constant R is the universal gas constant and a and b are positive constants that are characteristic of a particular gas. (a) If T remains constant, use implicit differentiation to find dVydP. (b) Find the rate of change of volume with respect to pressure of 1 mole of carbon dioxide at a volume of V −10 L and a pressure of P −2.5 atm. Use a −3.592 L2-atmymole2 and b −0.04267 Lymole. 60. (a) Use implicit differentiation to find y9 if x 2 1 xy 1 y 2 1 1 −0 (b) Plot the curve in part (a). What do you see? Prove that what you see is correct. (c) In view of part (b), what can you say about the expression for y9 that you found in part (a)? 61. The equation x 2 2 xy 1 y 2 −3 represents a “rotated ellipse,” that is, an ellipse whose axes are not parallel to the coordinate axes. Find the points at which this ellipse crosses the x-axis and show that the tangent lines at these points are parallel.

62. (a) Where does the normal line to the ellipse x 2 2 xy 1 y 2 −3 at the point s21, 1d intersect the ellipse a second time? (b) Illustrate part (a) by graphing the ellipse and the normal line. 63. Find all points on the curve x 2y 2 1 xy −2 where the slope of the tangent line is 21.

64. Find equations of both the tangent lines to the ellipse x 2 1 4y 2 −36 that pass through the point s12, 3d.

65. Use implicit differentiation to find dyydx for the equation

x y −y 2 1 1 y ± 0

and for the equivalent equation x −y 3 1 y y ± 0 Show that although the expressions you get for dyydx look different, they agree for all points that satisfy the given equation.

66. The Bessel function of order 0, y −Jsxd, satisfies the differential equation xy99 1 y9 1 xy −0 for all values of x and its value at 0 is Js0d −1. (a) Find J9s0d. (b) Use implicit differentiation to find J99s0d.

67. The figure shows a lamp located three units to the right of the y-axis and a shadow created by the elliptical region x 2 1 4y 2 < 5. If the point s25, 0d is on the edge of the shadow, how far above the x-axis is the lamp located?

?

x y

_5 | 0 | 3 ≈+4¥=5 ;

;
