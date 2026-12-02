# 4.9 Antiderivatives

71. A stone is dropped from the upper observation deck (the Space Deck) of the CN Tower, 450 m above the ground. (a) Find the distance of the stone above ground level at time t. (b) How long does it take the stone to reach the ground? (c) With what velocity does it strike the ground? (d) If the stone is thrown downward with a speed of 5 mys, how long does it take to reach the ground? 72. Show that for motion in a straight line with constant acceleration a, initial velocity v0, and initial displacement s0, the dis­placement after time t is s −1 2at 2 1 v0t 1 s0. 73. An object is projected upward with initial velocity v0 meters per second from a point s0 meters above the ground. Show that fvstdg2 −v0 2 2 19.6fsstd 2 s0g 74. Two balls are thrown upward from the edge of the cliff in Example 7. The first is thrown with a speed of 15 mys and ;

;

84. A model rocket is fired vertically upward from rest. Its acceler­ation for the first three seconds is astd −18t, at which time the fuel is exhausted and it becomes a freely “falling” body. Fourteen seconds later, the rocket’s parachute opens, and the (downward) velocity slows linearly to 25.5 mys in 5 seconds. The rocket then “floats” to the ground at that rate. (a) Determine the position function s and the velocity function v (for all times t). Sketch the graphs of s and v. (b) At what time does the rocket reach its maximum height, and what is that height? (c) At what time does the rocket land? 85. A particular bullet train accelerates and decelerates at the rate of 1.2 mys2. Its maximum cruising speed is 145 kmyh. (a) What is the maximum distance the train can travel if it accelerates from rest until it reaches its cruising speed and then runs at that speed for 20 minutes? (b) Suppose that the train starts from rest and must come to a complete stop in 20 minutes. What is the maximum distance it can travel under these conditions? (c) Find the minimum time that the train takes to travel between two consecutive stations that are 72 km apart. (d) The trip from one station to the next takes 37.5 minutes. How far apart are the stations?

4 REVIEW

CONCEPT CHECK

1. Explain the difference between an absolute maximum and a local maximum. Illustrate with a sketch.

2. (a) What does the Extreme Value Theorem say? (b) Explain how the Closed Interval Method works.

3. (a) State Fermat’s Theorem. (b) Define a critical number of f.

4. (a) State Rolle’s Theorem. (b) State the Mean Value Theorem and give a geometric interpretation.

5. (a) State the Increasing/Decreasing Test. (b) What does it mean to say that f is concave upward on an interval I? (c) State the Concavity Test. (d) What are inflection points? How do you find them?

6. (a) State the First Derivative Test. (b) State the Second Derivative Test. (c) What are the relative advantages and disadvantages of these tests?

7. (a) What does l’Hospital’s Rule say? (b) How can you use l’Hospital’s Rule if you have a product f sxd tsxd where f sxd l 0 and tsxd l ` as x l a ? (c) How can you use l’Hospital’s Rule if you have a difference f sxd 2 tsxd where f sxd l ` and tsxd l ` as x l a ? (d) How can you use l’Hospital’s Rule if you have a power f f sxdgtsxd where f sxd l 0 and tsxd l 0 as x l a ? 8. State whether each of the following limit forms is indeterminate. Where possible, state the limit. (a) 0 0 (b) ` ` (c) 0 ` (d) ` 0 (e) ` 1 ` | (f ) ` 2 ` | (g) ` ` | (h) ` 0

( i ) 00 | ( j) 0` | (k) `0 | (l) 1` 9. If you have a graphing calculator or computer, why do you need calculus to graph a function? 10. (a) Given an initial approximation x1 to a solution of the equation f sxd −0, explain geometrically, with a diagram, how the second approximation x2 in Newton’s method is obtained. (b) Write an expression for x2 in terms of x1, f sx1d, and f 9sx1d. (c) Write an expression for xn11 in terms of xn, f sxnd, and f 9sxnd. (d) Under what circumstances is Newton’s method likely to fail or to work very slowly? 11. (a) What is an antiderivative of a function f ? (b) Suppose F1 and F2 are both antiderivatives of f on an interval I. How are F1 and F2 related? Answers to the Concept Check are available at StewartCalculus.com.

Determine whether the statement is true or false. If it is true, explain why. If it is false, explain why or give an example that disproves the statement. 1. If f 9scd −0, then f has a local maximum or minimum at c. 2. If f has an absolute minimum value at c, then f 9scd −0. 3. If f is continuous on sa, bd, then f attains an absolute maximum value f scd and an absolute minimum value f sdd at some numbers c and d in sa, bd.

4. If f is differentiable and f s21d −f s1d, then there is a number c such that | c| , 1 and f 9scd −0. TRUE-FALSE QUIZ

14. If f and t are positive increasing functions on an interval I, then ft is increasing on I. 15. If f is increasing and f sxd . 0 on I, then tsxd −1yf sxd is decreasing on I.

16. If f is even, then f 9 is even.

17. If f is periodic, then f 9 is periodic.

18. The most general antiderivative of f sxd −x 22 is

Fsxd −2 1 x 1 C

19. If f 9sxd exists and is nonzero for all x, then f s1d ± f s0d.

20. If lim | xl` f sxd −1 and lim | xl` tsxd −`, then

lim xl` f f sxdg tsxd −1

21. lim x l 0 x e x −1 5. If f 9sxd , 0 for 1 , x , 6, then f is decreasing on (1, 6). 6. If f 0s2d −0, then s2, f s2dd is an inflection point of the curve y −f sxd. 7. If f 9sxd −t9sxd for 0 , x , 1, then f sxd −tsxd for 0 , x , 1. 8. There exists a function f such that f s1d −22, f s3d −0, and f 9sxd . 1 for all x. 9. There exists a function f such that f sxd . 0, f 9sxd , 0, and f 0sxd . 0 for all x. 10. There exists a function f such that f sxd , 0, f 9sxd , 0, and f 0sxd . 0 for all x. 11. If f and t are increasing on an interval I, then f 1 t is increasing on I. 12. If f and t are increasing on an interval I, then f 2 t is increasing on I. 13. If f and t are increasing on an interval I, then ft is increasing on I.

1–6 Find the local and absolute extreme values of the function on the given interval. 1. f sxd −x 3 2 9x 2 1 24x 2 2, f0, 5g 2. f sxd −xs1 2 x , f21, 1g 3. f sxd −3x 2 4 x 2 1 1 , f22, 2g 4. f sxd −sx 2 1 x 1 1 , f22, 1g 5. f sxd −x 1 2 cos x, f2, g 6. f sxd −x2e2x, f21, 3g

7–14 Evaluate the limit.

7. lim x l 0 e x 2 1 tan x 8. lim xl 0 tan 4x x 1 sin 2x

9. lim xl 0 e2x 2 e22x lnsx 1 1d 10. lim xl ` e2x 2 e22x lnsx 1 1d 11. lim | x l 2` sx 2 2 x 3de 2x | 12. lim xl 2 sx 2 d csc x

13. lim x l 11 S x x 2 1 2 1 ln xD 14. lim x l sy2d2stan xdcos x

15–17 Sketch the graph of a function that satisfies the given conditions. 15. f s0d −0, f 9s22d −f 9s1d −f 9s9d −0, lim x l ` f sxd −0, lim x l 6 f sxd −2`, f 9sxd , 0 on s2`, 22d, s1, 6d, and s9, `d, f 9sxd . 0 on s22, 1d and s6, 9d, f 0sxd . 0 on s2`, 0d and s12, `d, f 0sxd , 0 on s0, 6d and s6, 12d

16. f s0d −0, f is continuous and even, f 9sxd −2x if 0 , x , 1, f 9sxd −21 if 1 , x , 3, f 9sxd −1 if x . 3

17. f is odd, f 9sxd , 0 for 0 , x , 2, f 9sxd . 0 for x . 2, f 0sxd . 0 for 0 , x , 3, f 0sxd , 0 for x . 3, lim x l ` f sxd −22

18. The figure shows the graph of the derivative f 9of a function f. (a) On what intervals is f increasing or decreasing? (b) For what values of x does f have a local maximum or minimum? (c) Sketch the graph of f 0. (d) Sketch a possible graph of f.

0 y

x y=fª(x)

2 EXERCISES

19–34 Use the guidelines of Section 4.5 to sketch the curve. 19. y −2 2 2x 2 x 3 20. y −22x 3 2 3x 2 1 12x 1 5

21. y −3x 4 2 4x 3 1 2 22. y − x 1 2 x 2

23. y − 1 xsx 2 3d2 24. y −1 x 2 2 1 sx 2 2d2 25. y −sx 2 1d3 x 2 26. y −s1 2 x 1 s1 1 x

27. y −xs2 1 x 28. y −x 2y3sx 2 3d2

29. y −e x sin x, 2 < x <

30. y −4x 2 tan x, 2y2 , x , y2 31. y −sin21s1yxd 32. y −e2x2x 2 33. y −sx 2 2de2x 34. y −x 1 lnsx 2 1 1d

35–38 Produce graphs of f that reveal all the important aspects of the curve. Use graphs of f 9 and f 0 to estimate the intervals of increase and decrease, extreme values, intervals of concavity, and inflection points. In Exercise 35 use calculus to find these quantities exactly. 35. f sxd −x 2 2 1 x 3 36. f sxd −x 3 1 1 x 6 1 1 37. f sxd −3x 6 2 5x 5 1 x 4 2 5x 3 2 2x 2 1 2 38. f sxd −x 2 1 6.5 sin x, 25 < x < 5

39. Graph f sxd −e 21yx 2 in a viewing rectangle that shows all the main aspects of this function. Estimate the inflection points. Then use calculus to find them exactly.

40. (a) Graph the function f sxd −1ys1 1 e 1yxd. (b) Explain the shape of the graph by computing the limits of f sxd as x approaches `, 2`, 01, and 02. (c) Use the graph of f to estimate the coordinates of the inflection points. (d) Use a computer algebra system to compute and graph f 0. (e) Use the graph in part (d) to estimate the inflection points more accurately.

41–42 Use the graphs of f, f 9, and f 0 to estimate the x-coordinates of the maximum and minimum points and inflection points of f.

41. f sxd − cos2 x sx 2 1 x 1 1 , 2 < x < 42. fsxd −e20.1x lnsx 2 2 1d ;

; 43. Investigate the family of functions f sxd −lnssin x 1 cd. What features do the members of this family have in common? How do they differ? For which values of c is f continuous on s2`, `d? For which values of c does f have no graph at all? What happens as c l `? 44. Investigate the family of functions f sxd −cxe2cx 2. What happens to the maximum and minimum points and the inflection points as c changes? Illustrate your conclusions by graphing several members of the family.

45. Show that the equation 3x 1 2 cos x 1 5 −0 has exactly one real solution. 46. Suppose that f is continuous on f0, 4g, f s0d −1, and 2 < f 9sxd < 5 for all x in s0, 4d. Show that 9 < f s4d < 21. 47. By applying the Mean Value Theorem to the function f sxd −x 1y5 on the interval f32, 33g , show that 2 , s 5 33 , 2.0125 48. For what values of the constants a and b is s1, 3d a point of inflection of the curve y −ax 3 1 bx 2 ? 49. Let tsxd −f sx 2d, where f is twice differentiable for all x, f 9sxd . 0 for all x ± 0, and f is concave downward on s2`, 0d and concave upward on s0, `d. (a) At what numbers does t have an extreme value? (b) Discuss the concavity of t. 50. Find two positive integers such that the sum of the first number and four times the second number is 1000 and the product of the numbers is as large as possible. 51. Show that the shortest distance from the point sx1, y1d to the straight line Ax 1 By 1 C −0 is | Ax1 1 By1 1 C| sA2 1 B2 52. Find the point on the hyperbola xy −8 that is closest to the point s3, 0d. 53. Find the smallest possible area of an isosceles triangle that is circumscribed about a circle of radius r.

54. Find the volume of the largest circular cone that can be inscribed in a sphere of radius r. 55. In DABC, D lies on AB, CD AB, | AD| −| BD| −4 cm, and | CD| −5 cm. Where should a point P be chosen on CD so that the sum | PA| 1 | PB| 1 | PC| is a minimum? 56. Solve Exercise 55 when | CD| −2 cm. 57. The velocity of a wave of length L in deep water is v −KÎ L C 1 C L

where K and C are known positive constants. What is the length of the wave that gives the minimum velocity? ;

;

73–74 A particle is moving along a straight line with the given data. Find the position of the particle. 73. vstd −2t 2 1ys1 1 t 2d, ss0d −1

74. astd −sin t 1 3 cos t, ss0d −0, vs0d −2

75. (a) If f sxd −0.1e x 1 sin x, 24 < x < 4, use a graph of f to sketch a rough graph of the antiderivative F of f that satisfies Fs0d −0. (b) Find an expression for Fsxd. (c) Graph F using the expression in part (b). Compare with your sketch in part (a).

76. Investigate the family of curves given by

f sxd −x 4 1 x 3 1 cx 2

In particular you should determine the transitional value of c at which the number of critical numbers changes and the transitional value at which the number of inflection points changes. Illustrate the various possible shapes with graphs.

77. A canister is dropped from a helicopter hovering 500 m above the ground. Its parachute does not open, but the canister has been designed to withstand an impact velocity of 100 mys. Will it burst?

78. In an automobile race along a straight road, car A passed car B twice. Prove that at some time during the race their accelera­tions were equal. State the assumptions that you make.

79. A rectangular beam will be cut from a cylindrical log of radius 30 centimeters. (a) Show that the beam of maximal cross-sectional area is a square. (b) Four rectangular planks will be cut from the four sections of the log that remain after cutting the square beam. Determine the dimensions of the planks that will have maximal cross-sectional area. (c) Suppose that the strength of a rectangular beam is proportional to the product of its width and the square of its depth. Find the dimensions of the strongest beam that can be cut from the cylindrical log.

depth

width 30 ;

; 58. A metal storage tank with volume V is to be constructed in the shape of a right circular cylinder surmounted by a hemisphere. What dimensions will require the least amount of metal?

59. A hockey team plays in an arena that seats 15,000 spectators. With the ticket price set at $12, average attendance at a game has been 11,000. A market survey indicates that for each dollar the ticket price is lowered, average attendance will increase by 1000. How should the owners of the team set the ticket price to maximize their revenue from ticket sales?

60. A manufacturer determines that the cost of making x units of a commodity is Csxd −1800 1 25x 2 0.2x 2 1 0.001x 3 and the demand function is psxd −48.2 2 0.03x. (a) Graph the cost and revenue functions and use the graphs to estimate the production level for maximum profit. (b) Use calculus to find the production level for maximum profit. (c) Estimate the production level that minimizes the average cost.

61. Use Newton’s method to find the solution of the equation x5 2 x4 1 3x2 2 3x 2 2 −0 in the interval f1, 2g correct to six decimal places.

62. Use Newton’s method to find all solutions of the equation sin x −x 2 2 3x 1 1 correct to six decimal places.

63. Use Newton’s method to find the absolute maximum value of the function f std −cos t 1 t 2 t 2 correct to eight decimal places.

64. Use the guidelines in Section 4.5 to sketch the curve y −x sin x, 0 < x < 2. Use Newton’s method when necessary.

65–68 Find the most general antiderivative of the function.

65. f sxd −4sx 2 6x 2 1 3 66. tsxd −1 x 1 1 x 2 1 1

67. f std −2 sin t 2 3e t 68. f sxd −x23 1 cosh x

69–72 Find f. 69. f 9std −2t 2 3 sin t, f s0d −5 70. f 9sud −u2 1 su u , f s1d −3

71. f 0sxd −1 2 6x 1 48x 2, f s0d −1, f 9s0d −2 72. f 0sxd −5x 3 1 6x 2 1 2, f s0d −3, f s1d −22 ;

80. If a projectile is fired with an initial velocity v at an angle of inclination from the horizontal, then its trajectory, neglecting air resistance, is the parabola

y −stan dx 2 t 2v2 cos2 x 2 0 , , 2

(a) Suppose the projectile is fired from the base of a plane that is inclined at an angle , . 0, from the horizontal, as shown in the figure. Show that the range of the projectile, measured up the slope, is given by

Rs d −2v 2 cos sins 2 d t cos2

(b) Determine so that R is a maximum. (c) Suppose the plane is at an angle below the horizontal. Determine the range R in this case, and determine the angle at which the projectile should be fired to maximize R.

¨ å x y

0 R

81. If an electrostatic field E acts on a liquid or a gaseous polar dielectric, the net dipole moment P per unit volume is

PsEd −e E 1 e2E e E 2 e2E 2 1 E

 | Show that lim E l | 01 PsEd −0.

82. If a metal ball with mass m is projected in water and the force of resistance is proportional to the square of the velocity, then the distance the ball travels in time t is

­sstd −m c ln coshÎ tc mt

where c is a positive constant. Find lim c l 01 sstd.

83. Show that, for x . 0,

x 1 1 x 2 , tan21x , x 84. Sketch the graph of a function f such that f 9sxd , 0 for all x, f 0sxd . 0 for | x| . 1, f 0sxd , 0 for | x| , 1, and lim x l6` f f sxd 1 xg −0.

85. The figure shows an isosceles triangle with equal sides of length a surmounted by a semicircle. What should the measure of angle be in order to maximize the total area?

¨ a a

86. Water is flowing at a constant rate into a spherical tank. Let Vstd be the volume of water in the tank and Hstd be the height of the water in the tank at time t. (a) What are the meanings of V9std and H9std? Are these derivatives positive, negative, or zero? (b) Is V 0std positive, negative, or zero? Explain. (c) Let t1, t2, and t3 be the times when the tank is one-quarter full, half full, and three-quarters full, respectively. Are each of the values H0st1d, H0st2d, and H0st3d positive, negative, or zero? Why?

87. A light is to be mounted atop a pole of height h feet to illuminate a busy traffic circle, which has a radius of 20 m. The intensity of illumination I at any point P on the circle is directly proportional to the cosine of the angle (see the figure) and inversely proportional to the square of the distance d from the source. (a) How tall should the light pole be to maximize I? (b) Suppose that the light pole is h meters tall and that a woman is walking away from the base of the pole at the rate of 1 mys. At what rate is the intensity of the light at the point on her back 1 m above the ground decreasing when she reaches the outer edge of the traffic circle?

h ¨ d 20 P

1. If a rectangle has its base on the x-axis and two vertices on the curve y −e2x 2, show that the rectangle has the largest possible area when the two vertices are at the points of inflection of the curve. 2. Show that | sin x 2 cos x| < s2 for all x. 3. Does the function f sxd −e10| x22|2x 2 have an absolute maximum? If so, find it. What about an absolute minimum? 4. Show that x 2y 2s4 2 x 2ds4 2 y 2d < 16 for all numbers x and y such that | x| < 2 and | y| < 2. 5. Show that the inflection points of the curve y −ssin xdyx lie on the curve y 2sx 4 1 4d −4. 6. Find the point on the parabola y −1 2 x 2 at which the tangent line cuts from the first quadrant the triangle with the smallest area.

7. If a, b, c, and d are constants such that lim x l 0 ax 2 1 sin bx 1 sin cx 1 sin dx 3x 2 1 5x 4 1 7x 6 −8, find the value of the sum a 1 b 1 c 1 d.

8. Evaluate lim xl` sx 1 2d1yx 2 x 1yx sx 1 3d1yx 2 x1yx . 9. Find the highest and lowest points on the curve x 2 1 xy 1 y 2 −12. 10. Show that if f is a differentiable function that satisfies

fsx 1 nd 2 fsxd n −f9sxd

for all real numbers x and all positive integers n, then f is a linear function. 11. If Psa, a 2d is any first-quadrant point on the parabola y −x 2, let Q be the point where the normal line at P intersects the parabola again (see the figure). (a) Show that the y-coordinate of Q is smallest when a −1ys2 . (b) Show that the line segment PQ has the shortest possible length when a −1ys2 . 12. For what values of c does the curve y −cx 3 1 e x have inflection points? 13. An isosceles triangle is circumscribed about the unit circle so that the equal sides meet at the point s0, ad on the y-axis (see the figure). Find the value of a that minimizes the lengths of the equal sides. (You may be surprised that the result does not give an equilateral triangle.). 14. Sketch the region in the plane consisting of all points sx, yd such that 2xy < | x 2 y| < x 2 1 y 2 15. The line y −mx 1 b intersects the parabola y −x 2 in points A and B. (See the figure.) Find the point P on the arc AOB of the parabola that maximizes the area of the triangle PAB. 16. ABCD is a square piece of paper with sides of length 1 m. A quarter-circle is drawn from B to D with center A. The piece of paper is folded along EF, with E on AB and F on AD, so that A falls on the quarter-circle. Determine the maximum and minimum areas that the triangle AEF can have. 17. For which positive numbers a does the curve y −a x intersect the line y −x ? 18. For what value of a is the following equation true?

lim x l ` S x 1 a x 2 aD x −e 0 x y

P Q

FIGURE FOR PROBLEM 11

FIGURE FOR PROBLEM 13

O y

x y=≈

y=mx+b P B A

FIGURE FOR PROBLEM 15 Problems Plus

19. Let f sxd −a1 sin x 1 a2 sin 2x 1 ∙∙∙1 an sin nx, where a1, a2 , . . . , an are real numbers and n is a positive integer. If it is given that | f sxd| < | sin x| for all x, show that | a1 1 2a2 1 ∙∙∙1 nan| < 1 20. An arc PQ of a circle subtends a central angle as in the figure. Let As d be the area between the chord PQ and the arc PQ. Let Bs d be the area between the tangent lines PR, QR, and the arc. Find

lim l 01 As d Bs d

21. The speeds of sound c1 in an upper layer and c2 in a lower layer of rock and the thick­ness h of the upper layer can be determined by seismic exploration if the speed of sound in the lower layer is greater than the speed in the upper layer. A dynamite charge is detonated at a point P and the transmitted signals are recorded at a point Q, which is a distance D from P. The first signal to arrive at Q travels along the surface and takes T1 seconds. The next signal travels from P to a point R, from R to S in the lower layer, and then to Q, taking T2 seconds. The third signal is reflected off the lower layer at the midpoint O of RS and takes T3 seconds to reach Q. (See the figure.) (a) Express T1, T2, and T3 in terms of D, h, c1, c2, and . (b) Show that T2 is a minimum when sin −c1yc2 . (c) Suppose that D −1 km, T1 −0.26 s, T2 −0.32 s, and T3 −0.34 s. Find c1, c2, and h.  Note: Geophysicists use this technique when studying the structure of the earth’s crust— searching for oil or examining fault lines, for example.

22. For what values of c is there a straight line that intersects the curve y −x 4 1 cx 3 1 12x 2 2 5x 1 2

in four distinct points?

23. One of the problems posed by the Marquis de l’Hospital in his calculus textbook Analyse des infiniment petits concerns a pulley that is attached to the ceiling of a room at a point C by a rope of length r. At another point B on the ceiling, at a distance d from C (where d . r), a rope of length , is attached and passed through the pulley at F and connected to a weight W. The weight is released and comes to rest at its equilibrium position D. (See the figure.) As l’Hospital argued, this happens when the distance | ED| is maximized. Show that when the system reaches equilibrium, the value of x is

r 4d (r 1 sr 2 1 8d 2 )

Notice that this expression is independent of both W and ,.

24. Given a sphere with radius r, find the height of a pyramid of minimum volume whose base is a square and whose base and triangular faces are all tangent to the sphere. What if the base of the pyramid is a regular n-gon? (A regular n-gon is a polygon with n equal sides and angles.) (Use the fact that the volume of a pyramid is 1 3 Ah, where A is the area of the base.) 25. Assume that a snowball melts so that its volume decreases at a rate proportional to its surface area. If it takes three hours for the snowball to decrease to half its original volume, how much longer will it take for the snowball to melt completely?

26. A hemispherical bubble is placed on a spherical bubble of radius 1. A smaller hemispherical bubble is then placed on the first one. This process is continued until n chambers, including the sphere, are formed. (The figure shows the case n −4.) Use mathematical induction to prove that the maximum height of any bubble tower with n chambers is 1 1 sn . FIGURE FOR PROBLEM 20 P

Q ¨ | A(¨) | B(¨) | R

FIGURE FOR PROBLEM 21 D

h

R ¨

speed of sound=c™ Q

O S ¨ speed of sound=c¡ P

FIGURE FOR PROBLEM 23 r C

F

D d B | E | x

FIGURE FOR PROBLEM 26

Copyright 2021 Cengage Learning. All Rights Reserved. May not be copied, scanned, or duplicated, in whole or in part. Due to electronic rights, some third party content may be suppressed from the eBook and/or eChapter(s). Editorial review has deemed that any suppressed content does not materially affect the overall learning experience. Cengage Learning reserves the right to remove additional content at any time if subsequent rights restrictions require it.
