# Appendixes

A1 Appendixes

A Numbers, Inequalities, and Absolute Values

B Coordinate Geometry and Lines

C Graphs of Second-Degree Equations

D Trigonometry

E Sigma Notation

F Proofs of Theorems

G The Logarithm Defined as an Integral

H Answers to Odd-Numbered Exercises

A2 APPENDIX A Numbers, Inequalities, and Absolute Values

Numbers, Inequalities, and Absolute Values Calculus is based on the real number system. We start with the integers:

. . . , | 23, | 22, | 21, | 0, | 1, | 2, | 3, | 4, | . . .

Then we construct the rational numbers, which are ratios of integers. Thus any rational number r can be expressed as

r −m n where m and n are integers and n ± 0 Examples are 1 2 23 7 46 −46 1 0.17 −17 100

(Recall that division by 0 is always ruled out, so expressions like 3 0 and 0 0 are undefined.) Some real numbers, such as s2 , can’t be expressed as a ratio of integers and are there­ fore called irrational numbers. It can be shown, with varying degrees of difficulty, that the following are also irrational numbers:

s3 | s5 | s | 3 2 sin 1° log10 2

The set of all real numbers is usually denoted by the symbol R. When we use the word number without qualification, we mean “real number.” Every number has a decimal representation. If the number is rational, then the corre­ sponding decimal is repeating. For example,

1 | 2 −0.5000 . . . −0.50 | 2 | 3 −0.66666 . . . −0.6

157 495 −0.317171717 . . . −0.317 9 7 −1.285714285714 . . . −1.285714

(The bar indicates that the sequence of digits repeats forever.) On the other hand, if the number is irrational, the decimal is nonrepeating:

s2 −1.414213562373095 . . . −3.141592653589793 . . .

If we stop the decimal expansion of any number at a certain place, we get an approxima­ tion to the number. For instance, we can write

< 3.14159265

where the symbol < is read “is approximately equal to.” The more decimal places we retain, the better the approximation we get. The real numbers can be represented by points on a line as in Figure 1. The positive direction (to the right) is indicated by an arrow. We choose an arbitrary reference point O, called the origin, which corresponds to the real number 0. Given any convenient unit of measurement, each positive number x is represented by the point on the line a distance of x units to the right of the origin, and each negative number 2x is represented by the point x units to the left of the origin. Thus every real number is represented by a point on the line, and every point P on the line corresponds to exactly one real number. The num­ ber associated with the point P is called the coordinate of P and the line is then called a A

APPENDIX A Numbers, Inequalities, and Absolute Values A3

coordinate line, or a real number line, or simply a real line. Often we identify the point with its coordinate and think of a number as being a point on the real line.

_3 | _2 | _1 | 0 | 1 | 2 | 3 | 4 _2.63 | 2 | π _ œ„ 1 2 3 7

The real numbers are ordered. We say a is less than b and write a , b if b 2 a is a pos­itive number. Geometrically this means that a lies to the left of b on the number line. (Equiv­alently, we say b is greater than a and write b . a.) The symbol a < b (or b > a) means that either a , b or a −b and is read “a is less than or equal to b.” For instance, the fol­lowing are true inequalities:

7 , 7.4 , 7.5 23 . 2 s2 , 2 s2 < 2 2 < 2

In what follows we need to use set notation. A set is a collection of objects, and these objects are called the elements of the set. If S is a set, the notation a [ S means that a is an element of S, and a Ó S means that a is not an element of S. For example, if Z rep­ resents the set of integers, then 23 [ Z but Ó Z. If S and T are sets, then their union S ø T is the set consisting of all elements that are in S or T (or in both S and T). The intersection of S and T is the set S > T consisting of all elements that are in both S and T. In other words, S > T is the common part of S and T. The empty set, denoted by ∅, is the set that contains no element. Some sets can be described by listing their elements between braces. For instance, the set A consisting of all positive integers less than 7 can be written as

A −h1, 2, 3, 4, 5, 6j

We could also write A in set-builder notation as A −hx | x is an integer and 0 , x , 7j which is read “A is the set of x such that x is an integer and 0 , x , 7.”

■ Intervals Certain sets of real numbers, called intervals, occur frequently in calculus and corre­ spond geometrically to line segments. For example, if a , b, the open interval from a to b consists of all numbers between a and b and is denoted by the symbol sa, bd. Using set-builder notation, we can write

sa, bd −hx | a , x , bj Notice that the endpoints of the interval—namely, a and b—are excluded. This is indi­ cated by the round brackets s d and by the open dots in Figure 2. The closed interval from a to b is the set fa, bg −hx | a < x < bj Here the endpoints of the interval are included. This is indicated by the square brackets f g and by the solid dots in Figure 3. It is also possible to include only one endpoint in an inter­val, as shown in Table 1. FIGURE 1

a b

a b FIGURE 2 Open interval sa, bd

FIGURE 3 Closed interval fa, bg

A4 APPENDIX A Numbers, Inequalities, and Absolute Values

We also need to consider infinite intervals such as

sa, `d −hx | x . aj This does not mean that ` (“infinity”) is a number. The notation sa, `d stands for the set of all numbers that are greater than a, so the symbol ` simply indicates that the inter­ val extends indefinitely far in the positive direction.

Notation | Set description | Picture

sa, bd hx | a , x , bj fa, bg hx | a < x < bj fa, bd hx | a < x , bj sa, bg hx | a , x < bj sa, `d hx | x . aj fa, `d hx | x > aj s2`, bd hx | x , bj s2`, bg hx | x < bj s2`, `d R (set of all real numbers) a a a a a a b b b b b b

■ Inequalities When working with inequalities, note the following rules.

2 Rules for Inequalities 1. If a , b, then a 1 c , b 1 c. 2. If a , b and c , d, then a 1 c , b 1 d. 3. If a , b and c . 0, then ac , bc. 4. If a , b and c , 0, then ac . bc. 5. If 0 , a , b, then 1ya . 1yb.

Rule 1 says that we can add any number to both sides of an inequality, and Rule 2 says that two inequalities can be added. However, we have to be careful with multiplication. Rule 3 says that we can multiply both sides of an inequality by a positive number, but Rule 4 says that if we multiply both sides of an inequality by a negative number, then we reverse the direction of the inequality. For example, if we take the inequality 3 , 5 and multiply by 2, we get 6 , 10, but if we multiply by 22, we get 26 . 210. Finally, Rule 5 says that if we take reciprocals, then we reverse the direction of an inequality (provided the numbers are positive).

EXAMPLE 1 Solve the inequality 1 1 x , 7x 1 5. SOLUTION The given inequality is satisfied by some values of x but not by others. To solve an inequality means to determine the set of numbers x for which the inequality is true. This is called the solution set. Table 1 lists the nine possible types of intervals. When these intervals are discussed, it is always assumed that a is less than b. 1 Table of Intervals

APPENDIX A Numbers, Inequalities, and Absolute Values A5

First we subtract 1 from each side of the inequality (using Rule 1 with c −21):

x , 7x 1 4

Then we subtract 7x from both sides (Rule 1 with c −27x):

26x , 4 Now we divide both sides by 26 (Rule 4 with c −21 6): x . 24 6 −22 3

These steps can all be reversed, so the solution set consists of all numbers greater than 22 3. In other words, the solution of the inequality is the interval (22 3, `). ■

EXAMPLE 2 Solve the inequalities 4 < 3x 2 2 , 13. SOLUTION Here the solution set consists of all values of x that satisfy both inequali­ ties. Using the rules given in (2), we see that the following inequalities are equivalent:

4 < 3x 2 2 , 13

6 < 3x , 15 (add 2)

2 < x , 5 (divide by 3) Therefore the solution set is f2, 5d. ■

EXAMPLE 3 Solve the inequality x 2 2 5x 1 6 < 0. SOLUTION First we factor the left side:

sx 2 2dsx 2 3d < 0

We know that the corresponding equation sx 2 2dsx 2 3d −0 has the solutions 2 and 3. The numbers 2 and 3 divide the real line into three intervals:

s2`, 2d s2, 3d s3, `d

On each of these intervals we determine the signs of the factors. For instance,

x [ s2`, 2d ? x , 2 ? x 2 2 , 0

Then we record these signs in the following chart:

Interval | x 2 2 | x 2 3 | sx 2 2dsx 2 3d

x , 2 | 2 | 2 | 1 2 , x , 3 | 1 | 2 | 2 x . 3 | 1 | 1 | 1

Another method for obtaining the information in the chart is to use test values. For instance, if we use the test value x −1 for the interval s2`, 2d, then substitution in x 2 2 5x 1 6 gives 12 2 5s1d 1 6 −2 FIGURE 4 x 0 y y=≈-5x+6

1 | 2 | 3 | 4 A visual method for solving Exam­ple 3 is to graph the parabola y −x 2 2 5x 1 6 (as in Figure 4; see Appendix C) and observe that the curve lies on or below the x-axis when 2 < x < 3.

A6 APPENDIX A Numbers, Inequalities, and Absolute Values

The polynomial x 2 2 5x 1 6 doesn’t change sign inside any of the three intervals, so we conclude that it is positive on s2`, 2d. Then we read from the chart that sx 2 2dsx 2 3d is negative when 2 , x , 3. Thus the solution of the inequality sx 2 2dsx 2 3d < 0 is hx | 2 < x < 3j −f2, 3g Notice that we have included the endpoints 2 and 3 because we are looking for values of x such that the product is either negative or zero. The solution is illustrated in Figure 5. ■

EXAMPLE 4 Solve x 3 1 3x 2 . 4x. SOLUTION First we take all nonzero terms to one side of the inequality sign and factor the resulting expression:

x 3 1 3x 2 2 4x . 0 or xsx 2 1dsx 1 4d . 0

As in Example 3 we solve the corresponding equation xsx 2 1dsx 1 4d −0 and use the solutions x −24, x −0, and x −1 to divide the real line into four intervals s2`, 24d, s24, 0d, s0, 1d, and s1, `d. On each interval the product keeps a constant sign, which we list in the following chart:

Interval | x | x 2 1 | x 1 4 | x sx 2 1dsx 1 4d

x , 24 | 2 | 2 | 2 | 2 24 , x , 0 | 2 | 2 | 1 | 1 0 , x , 1 | 1 | 2 | 1 | 2 x . 1 | 1 | 1 | 1 | 1

Then we read from the chart that the solution set is hx | 24 , x , 0 or x . 1j −s24, 0d ø s1, `d The solution is illustrated in Figure 6. ■

■ Absolute Value The absolute value of a number a, denoted by |a|, is the distance from a to 0 on the real number line. Distances are always positive or 0, so we have |a| > 0 for every number a For example, |3| −3 |23| −3 |0| −0 |s2 2 1| −s2 2 1 |3 2 | − 2 3 In general, we have

3 |a| −a if a > 0 |a| −2a if a , 0 FIGURE 5 0 | 2 | 3 + | - | + x

FIGURE 6 _4 | 0 | 1

Remember that if a is negative, then 2a is positive.

APPENDIX A Numbers, Inequalities, and Absolute Values A7

EXAMPLE 5 Express |3x 2 2| without using the absolute-value symbol. SOLUTION |3x 2 2| −H 3x 2 2 2s3x 2 2d if 3x 2 2 > 0 if 3x 2 2 , 0 −H 3x 2 2 2 2 3x if x > 2 3 if x , 2 3  ■

Recall that the symbol s means “the positive square root of.” Thus sr −s means s 2 −r and s > 0. Therefore the equation sa 2 −a is not always true. It is true only when a > 0. If a , 0, then 2a . 0, so we have sa 2 −2a. In view of (3), we then have the equation

4 sa 2 −|a|

which is true for all values of a. Hints for the proofs of the following properties are given in the exercises.

5 Properties of Absolute Values Suppose a and b are any real numbers and n is an integer. Then 1. |ab| −|a||b| 2. Z a b Z −|a| |b| sb ± 0d 3. |a n| −|a| n

For solving equations or inequalities involving absolute values, it’s often very helpful to use the following statements.

6 Suppose a . 0. Then 4. |x| −a if and only if x −6a 5. | x| , a if and only if 2a , x , a 6. |x| . a if and only if x . a or x , 2a

For instance, the inequality |x| , a says that the distance from x to the origin is less than a, and you can see from Figure 7 that this is true if and only if x lies between 2a and a. If a and b are any real numbers, then the distance between a and b is the absolute value of the difference, namely, |a 2 b|, which is also equal to |b 2 a|. (See Figure 8.) EXAMPLE 6 Solve |2x 2 5| −3. SOLUTION By Property 4 of (6), |2x 2 5| −3 is equivalent to 2x 2 5 −3 or 2x 2 5 −23 So 2x −8 or 2x −2. Thus x −4 or x −1. ■ |a-b| a b

|a-b | b a FIGURE 8 Length of a line segment −| a 2 b| _a | x | 0 | a a a

|x|

FIGURE 7

A8 APPENDIX A Numbers, Inequalities, and Absolute Values

EXAMPLE 7 Solve |x 2 5| , 2. SOLUTION 1 By Property 5 of (6), |x 2 5| , 2 is equivalent to 22 , x 2 5 , 2

Therefore, adding 5 to each side, we have

3 , x , 7

and the solution set is the open interval s3, 7d. SOLUTION 2 Geometrically the solution set consists of all numbers x whose distance from 5 is less than 2. From Figure 9 we see that this is the interval s3, 7d. ■

EXAMPLE 8 Solve |3x 1 2| > 4. SOLUTION By Properties 4 and 6 of (6), |3x 1 2| > 4 is equivalent to 3x 1 2 > 4 or 3x 1 2 < 24

In the first case 3x > 2, which gives x > 2 3. In the second case 3x < 26, which gives x < 22. So the solution set is hx | x < 22 or x > 2 3j −s2`, 22g ø f 2 3, `) ■

Another important property of absolute value, called the Triangle Inequality, is used frequently in calculus and throughout mathematics in general.

7 The Triangle Inequality If a and b are any real numbers, then |a 1 b| < |a| 1 |b|

Observe that if the numbers a and b are both positive or both negative, then the two sides in the Triangle Inequality are actually equal. But if a and b have opposite signs, the left side involves a subtraction and the right side does not. This makes the Tri­angle Inequality seem reasonable, but we can prove it as follows. Notice that 2|a| < a < |a| is always true because a equals either |a| or 2|a|. The corresponding statement for b is 2|b| < b < |b| Adding these inequalities, we get 2(|a| 1 |b|) < a 1 b < |a| 1 |b| If we now apply Properties 4 and 5 (with x replaced by a 1 b and a by |a| 1 |b|), we obtain |a 1 b| < |a| 1 |b| which is what we wanted to show. 3 | 5 | 7 2 2

FIGURE 9

APPENDIX A Numbers, Inequalities, and Absolute Values A9

EXAMPLE 9 If |x 2 4| , 0.1 and |y 2 7| , 0.2, use the Triangle Inequality to estimate |sx 1 yd 2 11|. SOLUTION In order to use the given information, we use the Triangle Inequality with a −x 2 4 and b −y 2 7: |sx 1 yd 2 11| −|sx 2 4d 1 s y 2 7d| < |x 2 4| 1 |y 2 7| , 0.1 1 0.2 −0.3 Thus |sx 1 yd 2 11| , 0.3 ■

A Exercises

1–12 Rewrite the expression without using the absolute-value symbol. 1. | 5 2 23| 2. | 5| 2 | 223| 3. | 2| 4. | 2 2| 5. | s5 2 5| 6. || 22| 2 | 23|| 7. | x 2 2| if x , 2 8. | x 2 2| if x . 2 9. | x 1 1| 10. | 2x 2 1| 11. | x 2 1 1| 12. | 1 2 2x 2|

13–38 Solve the inequality in terms of intervals and illustrate the solution set on the real number line. 13. 2x 1 7 . 3 14. 3x 2 11 , 4 15. 1 2 x < 2 16. 4 2 3x > 6 17. 2x 1 1 , 5x 2 8 18. 1 1 5x . 5 2 3x 19. 21 , 2x 2 5 , 7 20. 1 , 3x 1 4 < 16 21. 0 < 1 2 x , 1 22. 25 < 3 2 2x < 9 23. 4x , 2x 1 1 < 3x 1 2 24. 2x 2 3 , x 1 4 , 3x 2 2 25. sx 2 1dsx 2 2d . 0 26. s2x 1 3dsx 2 1d > 0 27. 2x 2 1 x < 1 28. x 2 , 2x 1 8 29. x 2 1 x 1 1 . 0 30. x 2 1 x . 1 31. x 2 , 3 32. x 2 > 5 33. x 3 2 x 2 < 0 34. sx 1 1dsx 2 2dsx 1 3d > 0 35. x 3 . x 36. x 3 1 3x , 4x 2 37. 1 x , 4 38. 23 , 1 x < 1

39. The relationship between the Celsius and Fahrenheit tem­per­ ature scales is given by C −5 9sF 2 32d, where C is the temperature in degrees Celsius and F is the temperature in degrees Fahrenheit. What interval on the Celsius scale corre­ sponds to the temperature range 50 < F < 95 ?

40. Use the relationship between C and F given in Exercise 39 to find the interval on the Fahrenheit scale corresponding to the temperature range 20 < C < 30.

41. As dry air moves upward, it expands and in so doing cools at a rate of about 1°C for each 100-meter rise, up to about 12 km. (a) If the ground temperature is 20°C, write a formula for the temperature at height h. (b) What range of temperature can be expected if a plane takes off and reaches a maximum height of 5 km?

42. If a ball is thrown upward from the top of a building 30 m high with an initial velocity of 10 mys, then the height h above the ground t seconds later will be

h −30 1 10t 2 5t 2

During what time interval will the ball be at least 15 m above the ground?

43–46 Solve the equation for x. 43. | 2x| −3 44. | 3x 1 5| −1 45. | x 1 3| −| 2x 1 1| 46. Z 2x 2 1 x 1 1 Z −3

47–56 Solve the inequality. 47. | x| , 3 48. | x| > 3 49. | x 2 4| , 1 50. | x 2 6| , 0.1 51. | x 1 5| > 2 52. | x 1 1| > 3 53. | 2x 2 3| < 0.4 54. | 5x 2 2| , 6 55. 1 < | x| < 4 56. 0 , | x 2 5| , 1 2

A10 APPENDIX B Coordinate Geometry and Lines

57–58 Solve for x, assuming a, b, and c are positive constants. 57. asbx 2 cd > bc 58. a < bx 1 c , 2a

59–60 Solve for x, assuming a, b, and c are negative constants.

59. ax 1 b , c 60. ax 1 b c < b

61. Suppose that | x 2 2| , 0.01 and | y 2 3| , 0.04. Use the Triangle Inequality to show that | sx 1 yd 2 5| , 0.05. 62. Show that if | x 1 3| , 1 2, then | 4x 1 13| , 3. 63. Show that if a , b, then a , a 1 b 2 , b.

64. Use Rule 3 to prove Rule 5 of (2). 65. Prove that | ab| −| a|| b|. [Hint: Use Equation 4.] 66. Prove that Z a b Z −| a| | b| .

67. Show that if 0 , a , b, then a 2 , b 2. 68. Prove that | x 2 y| > | x| 2 | y|. [Hint: Use the Triangle Inequality with a −x 2 y and b −y.]

69. Show that the sum, difference, and product of rational num­ bers are rational numbers.

70. (a) Is the sum of two irrational numbers always an irrational number? (b) Is the product of two irrational numbers always an irrational number?

Coordinate Geometry and Lines

Just as the points on a line can be identified with real numbers by assigning them coor­ dinates, as described in Appendix A, so the points in a plane can be identified with ordered pairs of real numbers. We start by drawing two perpendicular coordinate lines that intersect at the origin O on each line. Usually one line is horizontal with positive direction to the right and is called the x-axis; the other line is vertical with positive direc­ tion upward and is called the y-axis. Any point P in the plane can be located by a unique ordered pair of numbers as fol­ lows. Draw lines through P perpendicular to the x- and y-axes. These lines intersect the axes in points with coordinates a and b as shown in Figure 1. Then the point P is assigned the ordered pair sa, bd. The first number a is called the x-coordinate of P; the second number b is called the y-coordinate of P. We say that P is the point with coordinates sa, bd, and we denote the point by the symbol Psa, bd. Several points are labeled with their coordinates in Figure 2.

0 x _3 | _2 | _1 | 1 | 2 | 3 | 4 | 5 1 2 3 4

_2 _3 _1 y

_4 (5, 0) (1, 3) (_2, 2)

(_3, _2)

(2, _4) x _3 | _2 | _1 | 1 | 2 | 3 | 4 | 5 a O 2 4

_2 _1 b y

1 3 P(a, b)

I II

IV III _3 _4

FIGURE 1 FIGURE 2

By reversing the preceding process we can start with an ordered pair sa, bd and arrive at the corresponding point P. Often we identify the point P with the ordered pair sa, bd and refer to “the point sa, bd.” [Although the notation used for an open interval sa, bd is B

APPENDIX B Coordinate Geometry and Lines A11

the same as the notation used for a point sa, bd, you will be able to tell from the context which meaning is intended.] This coordinate system is called the rectangular coordinate system or the Cartesian coordinate system in honor of the French mathematician René Descartes (1596–1650), even though another Frenchman, Pierre Fermat (1601–1665), invented the principles of analytic geometry at about the same time as Descartes. The plane supplied with this coordinate system is called the coordinate plane or the Cartesian plane and is denoted by R 2. The x- and y-axes are called the coordinate axes and divide the Cartesian plane into four quadrants, which are labeled I, II, III, and IV in Figure 1. Notice that the first quad­ rant consists of those points whose x- and y-coordinates are both positive.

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

which also represents a hyperbola and is sketched in Figure 11. FIGURE 9 9x 2 1 16y 2 −144

y

0 x (0, a)

(0, _a) y=_ x a b y= x a b 0 y

(_a, 0) | (a, 0) | x y=_ x b a y= x b a

FIGURE 10 The hyperbola x 2 a 2 2 y 2 b 2 −1

FIGURE 11 The hyperbola y 2 a 2 2 x 2 b 2 −1

APPENDIX C Graphs of Second-Degree Equations A21

EXAMPLE 6 Sketch the curve 9x 2 2 4y 2 −36. SOLUTION Dividing both sides by 36, we obtain x 2 4 2 y 2 9 −1 which is the standard form of the equation of a hyperbola (Equation 3). Since a 2 −4, the x-intercepts are 62. Since b 2 −9, we have b −3 and the asymptotes are y −63 2 x. The hyperbola is sketched in Figure 12.

0 y

(_2, 0) | (2, 0) | x y= x 3 2 y=_ x 3 2

 ■

If b −a, a hyperbola has the equation x 2 2 y 2 −a 2 (or y 2 2 x 2 −a 2 ) and is called an equilateral hyperbola [see Figure 13(a)]. Its asymptotes are y −6x, which are perpendi­cular. If an equilateral hyperbola is rotated by 45°, the asymptotes become the x- and y-axes, and it can be shown that the new equation of the hyperbola is xy −k, where k is a constant [see Figure 13(b)].

(a) ≈-¥=a@ (b) xy=k (k>0) 0 y

x 0 y

x y=x y=_x

■ Shifted Conics Recall that an equation of the circle with center the origin and radius r is x 2 1 y 2 −r 2, but if the center is the point sh, kd, then the equation of the circle becomes sx 2 hd2 1 sy 2 kd2 −r 2 Similarly, if we take the ellipse with equation

4 x 2 a 2 1 y 2 b 2 −1 FIGURE 12 The hyperbola 9x2 2 4y2 −36

FIGURE 13 Equilateral hyperbolas

A22 APPENDIX C Graphs of Second-Degree Equations

and translate it (shift it) so that its center is the point sh, kd, then its equation becomes

5 sx 2 hd2 a 2 1 sy 2 kd2 b 2 −1

(See Figure 14.)

(0, 0) y

(x-h, y-k) (h, k)

(x, y)

x ¥ b@ ≈ a@ + =1 (x-h)@ a@ (y-k)@ b@ + =1

b

a h b

k a

Notice that in shifting the ellipse, we replaced x by x 2 h and y by y 2 k in Equation 4 to obtain Equation 5. We use the same procedure to shift the parabola y −ax 2 so that its vertex (the origin) becomes the point sh, kd as in Figure 15. Replacing x by x 2 h and y by y 2 k, we see that the new equation is y 2 k −asx 2 hd2 or y −asx 2 hd2 1 k

y

(h, k) y=a(x-h)@+k

y=a≈

0 x

EXAMPLE 7 Sketch the graph of the equation y −2x 2 2 4x 1 1. SOLUTION First we complete the square: y −2sx 2 2 2xd 1 1 −2sx 2 1d2 2 1 In this form we see that the equation represents the parabola obtained by shifting y −2x 2 so that its vertex is at the point s1, 21d. The graph is sketched in Figure 16.

x 0 y

1

1 | 2 | 3

(1, _1)  ■ FIGURE 14

FIGURE 15

FIGURE 16 y −2x 2 2 4x 1 1

APPENDIX C Graphs of Second-Degree Equations A23

EXAMPLE 8 Sketch the curve x −1 2 y 2. SOLUTION This time we start with the parabola x −2y 2 (as in Figure 6 with a −21) and shift one unit to the right to get the graph of x −1 2 y 2. (See Figure 17.)

(a) x=_¥ 0 y

x

(b) x=1-¥ x 1 0 y

FIGURE 17 |  | ■

C Exercises

1–4 Find an equation of a circle that satisfies the given conditions. 1. Center s3, 21d, radius 5 2. Center s22, 28d, radius 10 3. Center at the origin, passes through s4, 7d 4. Center s21, 5d, passes through s24, 26d

5–9 Show that the equation represents a circle and find the center and radius. 5. x 2 1 y 2 2 4x 1 10y 1 13 −0 6. x 2 1 y 2 1 6y 1 2 −0 7. x 2 1 y 2 1 x −0 8. 16x 2 1 16y 2 1 8x 1 32y 1 1 −0 9. 2x 2 1 2y 2 2 x 1 y −1

10. Under what condition on the coefficients a, b, and c does the equation x 2 1 y 2 1 ax 1 by 1 c −0 represent a circle? When that condition is satisfied, find the center and radius of the circle.

11–32 Identify the type of curve and sketch the graph. Do not plot points. Just use the standard graphs given in Figures 5, 6, 8, 10, and 11 and shift if necessary. 11. y −2x 2 12. y 2 2 x 2 −1 13. x 2 1 4y 2 −16 14. x −22y 2 15. 16x 2 2 25y 2 −400 16. 25x 2 1 4y 2 −100 17. 4x 2 1 y 2 −1 18. y −x 2 1 2 19. x −y 2 2 1 20. 9x 2 2 25y 2 −225 21. 9y 2 2 x 2 −9 22. 2x 2 1 5y 2 −10 23. xy −4 24. y −x 2 1 2x 25. 9sx 2 1d2 1 4sy 2 2d2 −36 26. 16x 2 1 9y 2 2 36y −108 27. y −x 2 2 6x 1 13 28. x 2 2 y 2 2 4x 1 3 −0 29. x −4 2 y 2 30. y 2 2 2x 1 6y 1 5 −0 31. x 2 1 4y 2 2 6x 1 5 −0 32. 4x 2 1 9y 2 2 16x 1 54y 1 61 −0

33–34 Sketch the region bounded by the curves. 33. y −3x, y −x 2 34. y −4 2 x 2, x 2 2y −2

35. Find an equation of the parabola with vertex s1, 21d that passes through the points s21, 3d and s3, 3d. 36. Find an equation of the ellipse with center at the origin that passes through the points (1, 210s2 y3) and (22, 5s5 y3). 37–40 Sketch the graph of the set. 37. hsx, yd | x 2 1 y 2 < 1j 38. hsx, yd | x 2 1 y 2 . 4j 39. hsx, yd | y > x 2 2 1j 40. hsx, yd | x 2 1 4y 2 < 4j

A24 APPENDIX D Trigonometry

Trigonometry ■ Angles Angles can be measured in degrees or in radians (abbreviated as rad). The angle given by a complete revolution contains 360°, which is the same as 2 rad. Therefore

1 rad −180°

and

2 1 rad −S 180 D ° < 57.3° 1° − 180 rad < 0.017 rad

EXAMPLE 1 (a) Find the radian measure of 60°. (b) Express 5y4 rad in degrees. SOLUTION (a) From Equation 1 or 2 we see that to convert from degrees to radians we multiply by y180. Therefore | 60° −60S | 180D −

3 rad

(b) To convert from radians to degrees we multiply by 180y. Thus

5 4 rad −5 4 S 180 D −225° ■

In calculus we use radians to measure angles except when otherwise indicated. The fol­lowing table gives the correspondence between degree and radian measures of some common angles.

Degrees | 0 ° | 30 ° | 45 ° | 60 ° | 90 ° | 120 ° | 135 ° | 150 ° | 180 ° | 270 ° | 360 °

Radians 0 6 | 4 | 3 | 2 2 3 3 4 5 6 3 2 2

Figure 1 shows a sector of a circle with central angle and radius r subtending an arc with length a. Since the length of the arc is proportional to the size of the angle, and since the entire circle has circumference 2r and central angle 2, we have

2 − a 2r

Solving this equation for and for a, we obtain

3 −a r a −r

Remember that Equations 3 are valid only when is measured in radians. D

r

r a

¨

FIGURE 1

APPENDIX D Trigonometry A25

In particular, putting a −r in Equation 3, we see that an angle of 1 rad is the angle sub­ tended at the center of a circle by an arc equal in length to the radius of the circle (see Figure 2).

EXAMPLE 2 (a) If the radius of a circle is 5 cm, what angle is subtended by an arc of 6 cm? (b) If a circle has radius 3 cm, what is the length of an arc subtended by a central angle of 3y8 rad? SOLUTION (a) Using Equation 3 with a −6 and r −5, we see that the angle is

−6 5 −1.2 rad

(b) With r −3 cm and −3y8 rad, the arc length is a −r −3S 3 8 D −9 8 cm ■

The standard position of an angle occurs when we place its vertex at the origin of a coor­dinate system and its initial side on the positive x-axis as in Figure 3. A positive angle is obtained by rotating the initial side counterclockwise until it coincides with the terminal side. Likewise, negative angles are obtained by clockwise rotation as in Figure 4.

0 y

x ¨ initial side terminal side 0 y

x ¨ initial side

terminal side

FIGURE 3 > 0 FIGURE 4 , 0

Figure 5 shows several examples of angles in standard position. Notice that different angles can have the same terminal side. For instance, the angles 3y4, 25y4, and 11y4 have the same initial and terminal sides because

3 4 2 2 −2 5 4 3 4 1 2 −11 4

and 2 rad represents a complete revolution.

y

x 0

¨=_ 5π 4 0 y

x ¨=11π 4

0 y

x ¨=3π 4 0 y

x ¨=_ π 2 0 y

x ¨=1 r r r

1 rad

FIGURE 2

FIGURE 5 Angles in standard position

A26 APPENDIX D Trigonometry

■ The Trigonometric Functions For an acute angle the six trigonometric functions are defined as ratios of lengths of sides of a right triangle as follows (see Figure 6).

4 sin −opp hyp csc −hyp opp

cos −adj hyp sec −hyp adj

tan −opp adj cot −adj opp

This definition doesn’t apply to obtuse or negative angles, so for a general angle in stan­dard position we let Psx, yd be any point on the terminal side of and we let r be the dis­tance |OP| as in Figure 7. Then we define

5 sin − y r csc −r y

cos −x r sec −r x

tan − y x cot −x y

Since division by 0 is not defined, tan and sec are undefined when x −0 and csc and cot are undefined when y −0. Notice that the definitions in (4) and (5) are consis­ tent when is an acute angle. If is a number, the convention is that sin means the sine of the angle whose radian measure is . For example, the expression sin 3 implies that we are dealing with an angle of 3 rad. When finding a calculator approximation to this number, we must remember to set our calculator in radian mode, and then we obtain

sin 3 < 0.14112

If we want to know the sine of the angle 3° we would write sin 3° and, with our calculator in degree mode, we find that

sin 3° < 0.05234

The exact trigonometric ratios for certain angles can be read from the triangles in Fig­ ure 9. For instance,

sin 4 − 1 s2 sin 6 −1 2 sin 3 −s3 2

cos 4 − 1 s2 cos 6 −s3 2 cos 3 −1 2

tan 4 −1 tan 6 − 1 s3 tan 3 −s3 opposite hypotenuse

adjacent ¨

FIGURE 6

P(x, y)

O y

x r ¨

FIGURE 7

If we put r −1 in Definition 5 and draw a unit circle with center the origin and label as in Figure 8, then the coordinates of P are scos , sin d.

O y

x 1 1 ¨ P(cos ¨, sin ¨)

FIGURE 8

1

1 2 œ„ π 4 π 4 1 2 π 3

œ„3 π 6

FIGURE 9

APPENDIX D Trigonometry A27

The signs of the trigonometric functions for angles in each of the four quadrants can be remembered by means of the rule “All Students Take Calculus” shown in Figure 10.

EXAMPLE 3 Find the exact trigonometric ratios for −2y3. SOLUTION From Figure 11 we see that a point on the terminal line for −2y3 is P(21, s3 ). Therefore, taking x −21 y −s3 r −2

in the definitions of the trigonometric ratios, we have

sin 2 3 −s3 2 cos 2 3 −2 1 2 tan 2 3 −2s3

csc 2 3 − 2 s3 sec 2 3 −22 cot 2 3 −2 1 s3  ■

The following table gives some values of sin and cos found by the method of Example 3.

0 6 | 4 | 3 | 2 2 3 3 4 5 6 3 2 2

sin 0 1 2 1 s2 s3 2 1 s3 2 1 s2 1 2 0 | 21 | 0

cos 1 s3 2 1 s2 1 2 0 2 1 2 2 1 s2 2 s3 2 21 | 0 | 1

EXAMPLE 4 If cos −2 5 and 0 , , y2, find the other five trigonometric functions of . SOLUTION Since cos −2 5, we can label the hypotenuse as having length 5 and the adjacent side as having length 2 in Figure 12. If the opposite side has length x, then the Pythagorean Theorem gives x 2 1 4 −25 and so x 2 −21, x −s21. We can now use the diagram to write the other five trigonometric functions:

sin −s21 5 tan −s21 2

csc − 5 s21 sec −5 2 cot − 2 s21  ■

EXAMPLE 5 Use a calculator to approximate the value of x in Figure 13. SOLUTION From the diagram we see that tan 40° −16 x

Therefore x − 16 tan 40° < 19.07 ■ 0 y

x sin ¨>0

tan ¨>0 all ratios>0

cos ¨>0 FIGURE 10

FIGURE 11 y

0 x 2π 3 π 3 2 œ„3

1 P{_1, œ„3}

FIGURE 12 5

2 ¨ x=œ„„ 21

FIGURE 13 16

40° x

A28 APPENDIX D Trigonometry

If is an acute angle, then the height of the triangle in Figure 14 is h −b sin , so the area A of the triangle is

A −1 | 2sbasedsheightd −1 | 2 ab sin

If is obtuse, as in Figure 15, then the height is h −b sins 2 d −b sin (see Exer­ cise 44). Thus in either case, the area of a triangle with sides of lengths a and b and with included angle is

6 | A −1 | 2 ab sin

EXAMPLE 6 Find the area of an equilateral triangle with sides of length a. SOLUTION Each angle of an equilateral triangle has measure y3 and is included by sides of lengths a, so the area of the triangle is

A −1 2 a 2 sin 3 −s3 4 a 2 ■

■ Trigonometric Identities A trigonometric identity is a relationship among the trigonometric functions. The most ele­mentary are the following, which are immediate consequences of the definitions of the trig­onometric functions.

7 csc − 1 sin sec − 1 cos cot − 1 tan

tan −sin cos cot −cos sin

For the next identity we refer back to Figure 7. The distance formula (or, equivalently, the Pythagorean Theorem) tells us that x 2 1 y 2 −r 2. Therefore

sin2 1 cos2 − y 2 | r 2 1 x 2 | r 2 −x 2 1 y 2 r 2 −r 2 r 2 −1

We have therefore proved one of the most useful of all trigonometric identities:

8 sin2 1 cos2 −1

If we now divide both sides of Equation 8 by cos2 and use Equations 7, we get

9 tan2 1 1 −sec2

Similarly, if we divide both sides of Equation 8 by sin2 , we get

10 1 1 cot2 −csc2 FIGURE 14 ¨ h

a b

FIGURE 15 ¨

π-¨ h

a b

APPENDIX D Trigonometry A29

The identities

11a sins2 d −2sin coss2 d −cos 11b

show that sine is an odd function and cosine is an even function. They are easily proved by drawing a diagram showing and 2 in standard position (see Exercise 39). Since the angles and 1 2 have the same terminal side, we have 12 sins 1 2d −sin coss 1 2d −cos These identities show that the sine and cosine functions are periodic with period 2. The remaining trigonometric identities are all consequences of two basic identities called the addition formulas:

13a sinsx 1 yd −sin x cos y 1 cos x sin y cossx 1 yd −cos x cos y 2 sin x sin y 13b

The proofs of these addition formulas are outlined in Exercises 89, 90, and 91. By substituting 2y for y in Equations 13a and 13b and using Equations 11a and 11b, we obtain the following subtraction formulas:

14a sinsx 2 yd −sin x cos y 2 cos x sin y cossx 2 yd −cos x cos y 1 sin x sin y 14b

Then, by dividing the formulas in Equations 13 or Equations 14, we obtain the cor­ responding formulas for tansx 6 yd:

15a tansx 1 yd − tan x 1 tan y 1 2 tan x tan y

tansx 2 yd − tan x 2 tan y 1 1 tan x tan y 15b

If we put y −x in the addition formulas (13), we get the double-angle formulas:

16a sin 2x −2 sin x cos x cos 2x −cos2x 2 sin2x 16b

Then, by using the identity sin2x 1 cos2x −1, we obtain the following alternate forms of the double-angle formulas for cos 2x:

17a cos 2x −2 cos2x 2 1 cos 2x −1 2 2 sin2x 17b Odd functions and even functions are discussed in Section 1.1.

A30 APPENDIX D Trigonometry

If we now solve these equations for cos2x and sin2x, we get the following half-angle formulas, which are useful in integral calculus:

18a cos2x −1 1 cos 2x 2

sin2x −1 2 cos 2x 2 18b

Finally, we state the product identities, which can be deduced from Equations 13 and 14:

19a 19b sin x cos y −1 2fsinsx 1 yd 1 sinsx 2 ydg cos x cos y −1 2fcossx 1 yd 1 cossx 2 ydg sin x sin y −1 2fcossx 2 yd 2 cossx 1 ydg 19c

There are many other trigonometric identities, but those we have stated are the ones used most often in calculus. If you forget any of the identities 14–19, remember that they can all be deduced from Equations 13a and 13b.

EXAMPLE 7 Find all values of x in the interval f0, 2g such that sin x −sin 2x. SOLUTION Using the double-angle formula (16a), we rewrite the given equation as sin x −2 sin x cos x or sin xs1 2 2 cos xd −0 Therefore there are two possibilities:

sin x −0 | or | 1 2 2 cos x −0 x −0, , 2 cos x −1 2

− x − 3 , 5 3

The given equation has five solutions: 0, y3, , 5y3, and 2. ■

■ The Law of Sines and the Law of Cosines The Law of Sines states that in any triangle the lengths of the sides are proportional to the sines of the corresponding opposite angles. We let A, B, C denote the vertices of the triangle as well as the angles at these vertices, as appropriate, and we follow the conven­ tion of labeling the lengths of the corresponding opposite sides as a, b, and c, as shown in Figure 16.

Law of Sines In any triangle ABC

sin A a −sin B b −sin C c FIGURE 16 a b

A | c | B C

APPENDIX D Trigonometry A31

PROOF By Formula 6 the area of the triangle ABC in Figure 16 is 1 2ab sin C. By the same formula the area is also 1 2 ac sin B and 1 2 bc sin A. So 1 | 2bc sin A −1 | 2ac sin B −1 | 2ab sin C

and multiplying by 2yabc gives the Law of Sines. ■

The Law of Cosines expresses the length of a side of a triangle in terms of the other two side lengths and the included angle.

Law of Cosines In any triangle ABC a 2 −b 2 1 c 2 2 2bc cos A b 2 −a 2 1 c 2 2 2ac cos B c2 −a 2 1 b 2 2 2ab cos C

PROOF We prove the first formula; the remaining two are proved similarly. Place the triangle in the coordinate plane so that vertex A is at the origin, as shown in Figure 17. The coordinates of vertices B and C are sc, 0d and sb cos A, b sin Ad, respectively. (You should check that the coordinates of these points will be the same if we draw angle A as an acute angle.) By the distance formula we have

a 2 −sb cos A 2 cd2 1 sb sin A 2 0d2 −b 2 cos2A 2 2bc cos A 1 c 2 1 b 2 sin2A

−b 2s cos2A 1 sin2Ad 2 2bc cos A 1 c 2 −b 2 1 c 2 2 2bc cos A (by Formula 8) ■

The Law of Cosines can be used to prove the following area formula in which we need only know the side lengths of a triangle.

Heron’s Formula The area A of any triangle ABC is given by

A −ssss 2 adss 2 bdss 2 cd where s −1 2sa 1 b 1 cd is the semiperimeter of the triangle.

PROOF First, by the Law of Cosines,

1 1 cos C −1 1 a 2 1 b 2 2 c 2 2ab −2ab 1 a 2 1 b 2 2 c 2 2ab −sa 1 bd2 2 c 2 2ab −sa 1 b 1 cdsa 1 b 2 cd 2ab FIGURE 17 A(0,0) y C(b cos A, b sin A)

a

c b

B(c, 0) x

A32 APPENDIX D Trigonometry

Similarly,

1 2 cos C − sc 1 a 2 bdsc 2 a 1 bd 2ab

Then, by Formula 6, A2 −1 | 4a 2b 2 sin2 −1 | 4a 2b 2s1 2 cos2 d

−1 4a 2b 2s1 1 cos ds1 2 cos d

−1 4 a 2b 2 sa 1 b 1 cdsa 1 b 2 cd 2ab sc 1 a 2 bdsc 2 a 1 bd 2ab

−sa 1 b 1 cd 2 sa 1 b 2 cd 2 sc 1 a 2 bd 2 sc 2 a 1 bd 2

−sss 2 cdss 2 bdss 2 ad

Taking the square root of each side gives Heron’s formula. ■

■ Graphs of the Trigonometric Functions The graph of the function fsxd −sin x, shown in Figure 18(a), is obtained by plotting points for 0 < x < 2 and then using the periodic nature of the function (from Equa-­ tion 12) to complete the graph. Notice that the zeros of the sine function occur at the integer multiples of , that is,

sin x −0 whenever x −n, n an integer

y 1

_1 x x

π _π 2π 3π 0 _π 2 π 2 3π 2 5π 2

(b) ©=cos x y 1

_1 _π | 0 | π 2π 3π _π 2 π 2 3π 2 5π 2

(a) ƒ=sin x

Because of the identity cos x −sinSx 1 2D (which can be verified using Equation 13a), the graph of cosine is obtained by shifting the graph of sine by an amount y2 to the left [see Figure 18(b)]. Note that for both the FIGURE 18

APPENDIX D Trigonometry A33

sine and cosine functions the domain is s2`, `d and the range is the closed interval f21, 1g. Thus, for all values of x, we have

21 < sin x < 1 21 < cos x < 1

The graphs of the remaining four trigonometric functions are shown in Figure 19 and their domains are indicated there. Notice that tangent and cotangent have range s2`, `d, whereas cosecant and secant have range s2`, 21g ø f1, `d. All four functions are periodic: tangent and cotangent have period , whereas cosecant and secant have period 2.

(c) y=csc x y

1

_1 0 x π y=sin x

_π 2 π 2 3π 2

(d) y=sec x y

0 x π _π

_1 1 y=cos x

_π 2 π 2 3π 2 (a) y=tan x (b) y=cot x y

_π | _π | 0 | π | x 2 π 2 3π 2 y

1

_1 0 x π _π _π 2 π 2 3π 2

FIGURE 19

D Exercises 1–6 Convert from degrees to radians. 1. 210° | 2.	300° | 3. 9° 4. 2315° | 5.	900° | 6. 36°

7–12 Convert from radians to degrees.

7. 4 8.	2 7 2 9. 5 12 10. 8 3 11.	2 3 8 12. 5

13. Find the length of a circular arc subtended by an angle of y12 rad if the radius of the circle is 36 cm.

14. If a circle has radius 10 cm, find the length of the arc sub­ tended by a central angle of 72°.

A34 APPENDIX D Trigonometry

15. A circle has radius 1.5 m. What angle is subtended at the cen­ ter of the circle by an arc 1 m long?

16. Find the radius of a circular sector with angle 3y4 and arc length 6 cm.

17–22 Draw, in standard position, the angle whose measure is given. 17. 315° 18. 2150°

19. 2 3 4 rad 20. 7 3 rad

21. 2 rad 22. 23 rad

23–28 Find the exact trigonometric ratios for the angle whose radian measure is given. 23. 3 4 24. 4 3

25. 9 2 26. 25

27. 5 6 28. 11 4

29–34 Find the remaining trigonometric ratios. 29. sin −3 5, 0 , , 2

30. tan −2, 0 , , 2

31. sec −21.5, 2 , ,

32. cos x −2 1 3 , , x , 3 2

33. cot  −3, ,  , 2

34. csc −2 4 3 , 3 2 , , 2

35–38 Find, correct to five decimal places, the length of the side labeled x. 35. 10 cm x 35° 36.

25 cm x 40° 37.

8 cm x 2π 5 38. 22 cm x 3π 8

39–41 Prove each equation. 39. (a) Equation 11a (b) Equation 11b

40. (a) Equation 15a (b) Equation 15b

41. (a) Equation 19a (b) Equation 19b (c) Equation 19c

42–58 Prove the identity. 42. cosS 2 2 xD −sin x 43. sinS 2 1 xD −cos x 44. sins 2 xd −sin x

45. sin cot −cos 46. ssin x 1 cos xd2 −1 1 sin 2x

47. sec y 2 cos y −tan y sin y

48. tan2 2 sin2 −tan2 sin2

49. cot2 1 sec2 −tan2 1 csc2

50. 2 csc 2t −sec t csc t

51. tan 2 − 2 tan 1 2 tan2

52. 1 1 2 sin 1 1 1 1 sin −2 sec2

53. sin x sin 2x 1 cos x cos 2x −cos x

54. sin2x 2 sin2y −sinsx 1 yd sinsx 2 yd

55. sin 1 2 cos −csc 1 cot

56. tan x 1 tan y −sinsx 1 yd cos x cos y

57. sin 3 1 sin −2 sin 2 cos

58. cos 3 −4 cos3 2 3 cos

APPENDIX D Trigonometry A35

80. In triangle ABC, a −100, c −200, and /B −160°. Find b and /A, correct to two decimal places.

81. Find the area of triangle ABC, correct to five decimal places, if | AB| −10 cm | BC| −3 cm /B −107° 82. In triangle ABC, a −4, b −5, and c −7. Find the area of the triangle. 83–88 Graph the function by starting with the graphs in Fig­ ures 18 and 19 and applying the transformations of Section 1.3 where appropriate. 83. y −cosSx 2 3D 84. y −tan 2x

85. y −1 3 tanSx 2 2D 86. y −1 1 sec x 87. y −| sin x| 88. y −2 1 sinSx 1 4D 89. Use the figure to prove the subtraction formula

coss 2 d −cos cos  1 sin sin 

[Hint: Compute c 2 in two ways (using the Law of Cosines and the distance formula) and compare the two expressions.]

0 y

B(cos ∫, sin ∫)

∫ 1 A(cos å, sin å)

1

å c

x

90. Use the formula in Exercise 89 to prove the addition formula for cosine (13b).

91. Use the addition formula for cosine and the identities cosS 2 2 D −sin sinS 2 2 D −cos to prove the subtraction formula (14a) for the sine function. 59–64 If sin x −1 3 and sec y −5 4, where x and y lie between 0 and y2, evaluate the expression. 59. sinsx 1 yd 60. cossx 1 yd

61. cossx 2 yd 62. sinsx 2 yd

63. sin 2y 64. cos 2y

65–72 Find all values of x in the interval f0, 2g that satisfy the equation. 65. 2 cos x 2 1 −0 66. 3 cot2x −1

67. 2 sin2x −1 68. | tan x| −1 69. sin 2x −cos x

70. 2 cos x 1 sin 2x −0

71. sin x −tan x

72. 2 1 cos 2x −3 cos x

73–76 Find all values of x in the interval f0, 2g that satisfy the inequality. 73. sin x < 1 | 2 | 74. 2 cos x 1 1 . 0

75. 21 , tan x , 1 76. sin x . cos x

77. In triangle ABC, /A −50°, /B −68°, and c −230. Use the Law of Sines to find the remaining side lengths and angles, correct to two decimal places.

78. In triangle ABC, a −3.0, b −4.0, and /C −53°. Use the Law of Cosines to find c, correct to two decimal places. 79. In order to find the distance | AB| across a small inlet, a point C was located as in the figure and the following measure­ ments were recorded: /C −103° | AC| −820 m | BC| −910 m Use the Law of Cosines to find the required distance.

A

C

B

A36 APPENDIX E Sigma Notation

Sigma Notation A convenient way of writing sums uses the Greek letter (capital sigma, corresponding to our letter S) and is called sigma notation.

1

o n

i−m ai −am 1 am11 1 am12 1 ∙∙∙1 an21 1 an

With function notation, Definition 1 can be written as

o n

i−m fsid −fsmd 1 fsm 1 1d 1 fsm 1 2d 1 ∙∙∙1 fsn 2 1d 1 fsnd

Thus the symbol n i−m indicates a summation in which the letter i (called the index of summation) takes on consecutive integer values beginning with m and ending with n, that is, m, m 1 1, . . . , n. Other letters can also be used as the index of summation.

EXAMPLE 1 (a) o 4

i−1 i 2 −12 1 22 1 32 1 42 −30

(b) o n

i−3 i −3 1 4 1 5 1 ∙∙∙1 sn 2 1d 1 n

(c) o 5

j−0 2 j −20 1 21 1 22 1 23 1 24 1 25 −63

(d) o n

k−1 1 | k −1 1 1 | 2 1 1 | 3 1 ∙∙∙1 1 n

(e) o 3

i−1 i 2 1 | i 2 1 3 −1 2 1 | 12 1 3 1 2 2 1 | 22 1 3 1 3 2 1 | 32 1 3 −0 1 1 | 7 1 1 | 6 −13 42

(f ) o 4

i−1 2 −2 1 2 1 2 1 2 −8 ■

EXAMPLE 2 Write the sum 23 1 33 1 ∙∙∙1 n 3 in sigma notation. SOLUTION There is no unique way of writing a sum in sigma notation. We could write

23 1 33 1 ∙∙∙1 n 3 −o n

i−2 i 3

or 23 1 33 1 ∙∙∙1 n 3 −o n21

j−1 s j 1 1d3

or 23 1 33 1 ∙∙∙1 n 3 −o n22

k−0 sk 1 2d3 ■

The following theorem gives three simple rules for working with sigma notation. E

This tells us to end with i=n. This tells us to add. This tells us to start with i=m. µ ai n

i m Definition If am, am11, . . . , an are real numbers and m and n are integers such that m < n, then

APPENDIX E Sigma Notation A37

2 Theorem If c is any constant (that is, it does not depend on i ), then

(a) o n

i−m cai −c o n

i−m ai (b) o n

i−m sai 1 bid −o n

i−m ai 1 o n

i−m bi

(c) o n

i−m sai 2 bid −o n

i−m ai 2 o n

i−m bi

PROOF To see why these rules are true, all we have to do is write both sides in expanded form. Rule (a) is just the distributive property of real numbers:

cam 1 cam11 1 ∙ ∙ ∙1 can −csam 1 am11 1 ∙ ∙ ∙1 and

Rule (b) follows from the associative and commutative properties:

sam 1 bmd 1 sam11 1 bm11d 1 ∙ ∙ ∙1 san 1 bnd −sam 1 am11 1 ∙ ∙ ∙1 and 1 sbm 1 bm11 1 ∙ ∙ ∙1 bnd

Rule (c) is proved similarly. ■

EXAMPLE 3 Find o n

i−1 1.

SOLUTION o n

i−1 1 −1 1 1 1 ∙∙∙1 1 −n ■

EXAMPLE 4 Prove the formula for the sum of the first n positive integers:

o n

i−1 i −1 1 2 1 3 1 ∙∙∙1 n −nsn 1 1d 2

SOLUTION This formula can be proved by mathematical induction or by the following method used by the German mathematician Karl Friedrich Gauss (1777–1855) when he was ten years old. Write the sum S twice, once in the usual order and once in reverse order:

S −1 1 | 2 | 1 | 3 | 1 ∙∙∙1 sn 2 1d 1 n S −n 1 sn 2 1d 1 sn 2 2d 1 ∙∙∙1 2 1 1

Adding all columns vertically, we get

2S −sn 1 1d 1 sn 1 1d 1 sn 1 1d 1 ∙∙∙1 sn 1 1d 1 sn 1 1d

On the right side there are n terms, each of which is n 1 1, so

2S −nsn 1 1d or S −nsn 1 1d 2  ■

EXAMPLE 5 Prove the formula for the sum of the squares of the first n positive integers: o n

i−1 i 2 −12 1 22 1 32 1 ∙∙∙1 n 2 −nsn 1 1ds2n 1 1d 6 n terms

Mathematical induction is discussed in Principles of Problem Solving following Chapter 1.

A38 APPENDIX E Sigma Notation

SOLUTION 1 Let S be the desired sum. We start with the telescoping sum (or collapsing sum):

o n

i−1 fs1 1 id3 2 i 3g −s23 2 13d 1 s33 2 23d 1 s43 2 33d 1 ∙∙∙1 fsn 1 1d3 2 n 3g

−sn 1 1d3 2 13 −n 3 1 3n 2 1 3n

On the other hand, using Theorem 2 and Examples 3 and 4, we have

o n

i−1 fs1 1 id3 2 i 3g −o n

i−1 f3i 2 1 3i 1 1g −3 o n

i−1 i 2 1 3 o n

i−1 i 1 o n

i−1 1

−3S 1 3 nsn 1 1d 2 1 n −3S 1 3 | 2n 2 1 5 | 2n

Thus we have n 3 1 3n 2 1 3n −3S 1 3 2n 2 1 5 2n

Solving this equation for S, we obtain

3S −n 3 1 3 2n 2 1 1 2n

or S −2n 3 1 3n 2 1 n 6 −nsn 1 1ds2n 1 1d 6

SOLUTION 2 Let Sn be the given formula.

1. S1 is true because 12 −1s1 1 1ds2 1 1 1d 6 2. Assume that Sk is true; that is,

12 1 22 1 32 1 ∙∙∙1 k 2 −ksk 1 1ds2k 1 1d 6 Then

12 1 22 1 32 1 ∙∙∙1 sk 1 1d2 −s12 1 22 1 32 1 ∙∙∙1 k 2d 1 sk 1 1d2 −ksk 1 1ds2k 1 1d 6 1 sk 1 1d2

−sk 1 1d ks2k 1 1d 1 6sk 1 1d 6 −sk 1 1d 2k 2 1 7k 1 6 6

−sk 1 1dsk 1 2ds2k 1 3d 6

−sk 1 1dfsk 1 1d 1 1gf2sk 1 1d 1 1g 6

So Sk11 is true.

By the Principle of Mathematical Induction, Sn is true for all n. ■ Most terms cancel in pairs.

Principle of Mathematical Induction Let Sn be a statement involving the positive integer n. Suppose that 1. S1 is true. 2. If Sk is true, then Sk11 is true. Then Sn is true for all positive integers n.

APPENDIX E Sigma Notation A39

We list the results of Examples 3, 4, and 5 together with a similar result for cubes (see Exercises 37–40) as Theorem 3. These formulas are needed for finding areas and evaluating integrals in Chapter 5.

3 Theorem Let c be a constant and n a positive integer. Then

(a) o n

i−1 1 −n (b) o n

i−1 c −nc

(c) o n

i−1 i −nsn 1 1d 2 (d) o n

i−1 i 2 −nsn 1 1ds2n 1 1d 6

(e) o n

i−1 i 3 −F nsn 1 1d 2 G 2

EXAMPLE 6 Evaluate o n

i−1 is4i 2 2 3d.

SOLUTION Using Theorems 2 and 3, we have

o n

i−1 is4i 2 2 3d −o n

i−1 s4i 3 2 3id −4 o n

i−1 i 3 2 3 o n

i−1 i −4F nsn 1 1d 2 G 2 2 3 nsn 1 1d 2

−nsn 1 1df2nsn 1 1d 2 3g 2 −nsn 1 1ds2n 2 1 2n 2 3d 2  ■

EXAMPLE 7 Find lim n l ` o n

i−1 3 n FS i nD 2 1 1G. SOLUTION

lim n l ` o n

i−1 3 n FS i nD 2 1 1G −lim n l ` o n i−1F 3 n 3 i 2 1 3 nG −lim n l ` F 3 n 3 o n

i−1 i 2 1 3 n o n

i−1 1G −lim n l ` F 3 n 3 nsn 1 1ds2n 1 1d 6 1 3 n nG −lim n l ` F 1 2 n n S n 1 1 n DS 2n 1 1 n D 1 3G −lim n l ` F 1 2 1S1 1 1 | nDS2 1 1 | nD 1 3G −1 | 2 1 1 2 1 3 −4 |  ■ The type of calculation in Example 7 arises in Chapter 5 when we compute areas.

A40 APPENDIX E Sigma Notation

E Exercises

1–10 Write the sum in expanded form.

1. o 5

i−1 si 2. o 6

i−1 1 i 1 1

3. o 6

i−4 3i 4. o 6

i−4 i 3

5. o 4

k−0 2k 2 1 2k 1 1 6. o 8

k−5 x k

7. o n

i−1 i 10 8. o n13

j−n j 2

9. o n21

j−0 s21d j 10. o n

i−1 f sxid Dxi

11–20 Write the sum in sigma notation. 11. 1 1 2 1 3 1 4 1 ∙∙∙1 10 12. s3 1 s4 1 s5 1 s6 1 s7 13. 1 | 2 1 2 | 3 1 3 | 4 1 4 | 5 1 ∙∙∙1 19 20 14. 3 | 7 1 4 | 8 1 5 | 9 1 6 | 10 1 ∙∙∙1 23 27 15. 2 1 4 1 6 1 8 1 ∙∙∙1 2n 16. 1 1 3 1 5 1 7 1 ∙∙∙1 s2n 2 1d

17. 1 1 2 1 4 1 8 1 16 1 32 18. 1 | 1 1 1 | 4 1 1 | 9 1 1 | 16 1 1 | 25 1 1 36 19. x 1 x 2 1 x 3 1 ∙∙∙1 x n 20. 1 2 x 1 x 2 2 x 3 1 ∙∙∙1 s21dnx n

21–35 Find the value of the sum.

21. o 8

i−4 s3i 2 2d 22. o 6

i−3 isi 1 2d

23. o 6

j−1 3 j11 24. o 8

k−0 cos k

25. o 20

n−1 s21dn 26. o 100

i−1 4

27. o 4

i−0 s2i 1 i 2d 28. o 4

i−22 232i

29. o n

i−1 2i 30. o n

i−1 s2 2 5id

31. o n

i−1 si 2 1 3i 1 4d 32. o n

i−1 s3 1 2id2

33. o n

i−1 si 1 1dsi 1 2d 34. o n

i−1 isi 1 1dsi 1 2d 35. o n

i−1 si 3 2 i 2 2d

36. Find the number n such that o n

i−1 i −78.

37. Prove formula (b) of Theorem 3. 38. Prove formula (e) of Theorem 3 using mathematical induction. 39. Prove formula (e) of Theorem 3 using a method similar to that of Example 5, Solution 1 [start with s1 1 id4 2 i 4g. 40. Prove formula (e) of Theorem 3 using the following method published by Abu Bekr Mohammed ibn Alhusain Alkarchi in about ad 1010. The figure shows a square ABCD in which sides AB and AD have been divided into segments of lengths 1, 2, 3, . . . , n. Thus the side of the square has length nsn 1 1dy2 so the area is fnsn 1 1dy2g2. But the area is also the sum of the areas of the n “gnomons” G1, G2, . . . , Gn shown in the figure. Show that the area of Gi is i 3 and con­ clude that formula (e) is true.

1 2 3 | 4 | 5 . . . A | n | B 1 2 3 4 5 n D

... C

Gn

G™ G£ G¢ G∞ . ..

41. Evaluate each telescoping sum.

(a) o n

i−1 fi 4 2 si 2 1d4g (b) o 100

i−1 s5i 2 5i21d

(c) o 99

i−3 S 1 i 2 1 i 1 1D (d) o n

i−1 sai 2 ai21d

42. Prove the generalized triangle inequality: Zo n

i−1 ai Z < o n i−1| ai| 43–46 Find the limit.

43. lim n l ` o n

i−1 1 n S i nD 2 44. lim n l ` o n

i−1 1 n FS i nD 3 1 1G 45. lim n l ` o n

i−1 2 n FS 2i nD 3 1 5S 2i nDG

APPENDIX F Proofs of Theorems A41

48. Evaluate o n

i−1 3 2i21.

49. Evaluate o n

i−1 s2i 1 2i d.

50. Evaluate o m i−1Fo n

j−1 si 1 jdG. 46. lim n l ` o n

i−1 3 n FS1 1 3i nD 3 2 2S1 1 3i nDG 47. Prove the formula for the sum of a finite geometric series with first term a and common ratio r ± 1:

o n

i−1 ar i21 −a 1 ar 1 ar 2 1 ∙∙∙1 ar n21 −asr n 2 1d r 2 1

Proofs of Theorems

In this appendix we present proofs of several theorems that are stated in the main body of the text. The sections in which they occur are indicated in the margin.

Limit Laws Suppose that c is a constant and the limits lim x l a fsxd −L and lim x l a tsxd −M exist. Then 1. lim x l a f fsxd 1 tsxdg −L 1 M 2. lim x l a f fsxd 2 tsxdg −L 2 M

3. lim | x l a fcfsxdg −cL | 4. lim | x l a f fsxdtsxdg −LM

5. lim x l a fsxd tsxd −L M if M ± 0 Section 2.3

PROOF OF LAW 4 Let « . 0 be given. We want to find  . 0 such that if 0 , |x 2 a| ,  then | fsxdtsxd 2 LM| , « In order to get terms that contain | fsxd 2 L| and |tsxd 2 M|, we add and subtract Ltsxd as follows: | fsxdtsxd 2 LM| −| fsxdtsxd 2 Ltsxd 1 Ltsxd 2 LM| −|f fsxd 2 Lg tsxd 1 Lftsxd 2 Mg| < |f fsxd 2 Lg tsxd| 1 |Lftsxd 2 Mg| (Triangle Inequality) −| fsxd 2 L||tsxd| 1 |L||tsxd 2 M| We want to make each of these terms less than «y2. Since lim x l a tsxd −M, there is a number 1 . 0 such that if 0 , |x 2 a| , 1 then |tsxd 2 M| , « 2(1 1 |L|) Also, there is a number 2 . 0 such that if 0 , |x 2 a| , 2, then |tsxd 2 M| , 1 and therefore |tsxd| −|tsxd 2 M 1 M| < |tsxd 2 M| 1 |M| , 1 1 |M| F

A42 APPENDIX F Proofs of Theorems

Since lim x l a fsxd −L, there is a number 3 . 0 such that if 0 , |x 2 a| , 3 then | fsxd 2 L| , « 2(1 1 |M|) Let  −minh1, 2, 3j. If 0 , |x 2 a| , , then we have 0 , |x 2 a| , 1, 0 , |x 2 a| , 2, and 0 , |x 2 a| , 3, so we can combine the inequalities to obtain | fsxdtsxd 2 LM| < | fsxd 2 L||tsxd| 1 |L||tsxd 2 M| , « 2(1 1 |M|) (1 1 |M|) 1 |L| « 2(1 1 |L|) , « 2 1 « 2 −« This shows that lim x l a f fsxd tsxdg −LM. ■

PROOF OF LAW 3 If we take tsxd −c in Law 4, we get

x l a fcfsxdg −lim | lim | x l a ftsxd fsxdg −lim | x l a tsxd lim | x l a fsxd

−lim | x l a c lim | xl a fsxd

−c lim | xla fsxd | (by Law 8) | ■

PROOF OF LAW 2 Using Law 1 and Law 3 with c −21, we have

lim x l a f fsxd 2 tsxdg −lim x l a f fsxd 1 s21dtsxdg −lim xl a fsxd 1 lim x l a s21dtsxd

−lim | x l a fsxd 1 s21d lim | x l a tsxd −lim | x l a fsxd 2 lim | x l a tsxd  | ■

PROOF OF LAW 5 First let us show that

lim x l a 1 tsxd −1 M

To do this we must show that, given « . 0, there exists  . 0 such that if 0 , |x 2 a| ,  then Z 1 tsxd 2 1 M Z , «

Observe that Z 1 tsxd 2 1 M Z −|M 2 tsxd| |Mtsxd| We know that we can make the numerator small. But we also need to know that the denominator is not small when x is near a. Since lim x l a tsxd −M, there is a number 1 . 0 such that, whenever 0 , |x 2 a| , 1, we have |tsxd 2 M| , |M| 2

and therefore |M| −|M 2 tsxd 1 tsxd| < |M 2 tsxd| 1 |tsxd| , |M| 2 1 |tsxd|

APPENDIX F Proofs of Theorems A43

This shows that if 0 , |x 2 a| , 1 then |tsxd| . |M| 2

and so, for these values of x,

1 |Mtsxd| − 1 |M||tsxd| , 1 |M| 2 |M| − 2 M 2

Also, there exists 2 . 0 such that if 0 , |x 2 a| , 2 then |tsxd 2 M| , M 2 2 « Let  −minh1, 2j. Then, for 0 , |x 2 a| , , we have Z 1 tsxd 2 1 M Z −|M 2 tsxd| |Mtsxd| , 2 M 2 M 2 2 « −«

It follows that lim x l a 1ytsxd −1yM. Finally, using Law 4, we obtain

lim x l a fsxd tsxd −lim x l a Sfsxd 1 tsxdD −lim x l a fsxd lim x l a 1 | tsxd −L 1 | M −L M  ■

2 Theorem If fsxd < tsxd for all x in an open interval that contains a (except possibly at a) and lim x l a fsxd −L and lim x l a tsxd −M

then L < M.

PROOF We use the method of proof by contradiction. Suppose, if possible, that L . M. Law 2 of limits says that

lim x l a ftsxd 2 fsxdg −M 2 L

Therefore, for any « . 0, there exists  . 0 such that if 0 , |x 2 a| ,  then |ftsxd 2 fsxdg 2 sM 2 Ld| , « In particular, taking « −L 2 M (noting that L 2 M . 0 by hypothesis), we have a number  . 0 such that if 0 , |x 2 a| ,  then |ftsxd 2 fsxdg 2 sM 2 Ld| , L 2 M Since b < |b| for any number b, we have if 0 , |x 2 a| ,  then ftsxd 2 fsxdg 2 sM 2 Ld , L 2 M which simplifies to if 0 , |x 2 a| ,  then tsxd , fsxd But this contradicts fsxd < tsxd. Thus the inequality L . M must be false. Therefore L < M. ■

A44 APPENDIX F Proofs of Theorems

3 The Squeeze Theorem If fsxd < tsxd < hsxd for all x in an open interval that contains a (except possibly at a) and x l a fsxd −lim | lim | x l a hsxd −L

then | x l a tsxd −L | lim

PROOF Let « . 0 be given. Since lim x l a fsxd −L, there is a number 1 . 0 such that if 0 , |x 2 a| , 1 then | fsxd 2 L| , « that is, if 0 , |x 2 a| , 1 then L 2 « , fsxd , L 1 « Since lim x l a hsxd −L, there is a number 2 . 0 such that if 0 , |x 2 a| , 2 then |hsxd 2 L| , « that is, if 0 , |x 2 a| , 2 then L 2 « , hsxd , L 1 « Let  −minh1, 2j. If 0 , |x 2 a| , , then 0 , |x 2 a| , 1 and 0 , |x 2 a| , 2, so L 2 « , fsxd < tsxd < hsxd , L 1 « In particular, L 2 « , tsxd , L 1 « and so |tsxd 2 L| , «. Therefore lim x l a tsxd −L. ■

Theorem If f is a one-to-one continuous function defined on an interval sa, bd, then its inverse function f 21 is also continuous. Section 2.5

PROOF First we show that if f is both one-to-one and continuous on sa, bd, then it must be either increasing or decreasing on sa, bd. If it were neither increasing nor decreasing, then there would exist numbers x1, x2, and x3 in sa, bd with x1 , x2 , x3 such that fsx2d does not lie between fsx1d and fsx3d. There are two possibilities: either (1) fsx3d lies between fsx1d and fsx2d or (2) fsx1d lies between fsx2d and fsx3d. (Draw a picture.) In case (1) we apply the Intermediate Value Theorem to the continuous function f to get a number c between x1 and x2 such that fscd −fsx3d. In case (2) the Intermediate Value Theorem gives a number c between x2 and x3 such that fscd −fsx1d. In either case we have contradicted the fact that f is one-to-one. Let us assume, for the sake of definiteness, that f is increasing on sa, bd. We take any number y0 in the domain of f 21 and we let f 21sy0d −x0; that is, x0 is the number in sa, bd such that fsx0d −y0. To show that f 21 is continuous at y0 we take any « . 0 such that the interval sx0 2 «, x0 1 «d is contained in the interval sa, bd. Since f is increasing, it maps the numbers in the interval sx0 2 «, x0 1 «d onto the numbers in the interval s fsx0 2 «d, fsx0 1 «dd and f 21 reverses the correspondence. If we let  denote the smaller of the numbers 1 −y0 2 fsx0 2 «d and 2 −fsx0 1 «d 2 y0, then the interval sy0 2 , y0 1 d is contained in the interval s fsx0 2 «d, fsx0 1 «dd and so is

APPENDIX F Proofs of Theorems A45

mapped into the interval sx0 2 «, x0 1 «d by f 21. (See the arrow diagram in Figure 1.) We have therefore found a number  . 0 such that if |y 2 y0| ,  then | f 21syd 2 f 21sy0d| , « This shows that lim y l y0 f 21syd −f 21sy0d and so f 21 is continuous at any number y0 in its domain.

x y

x¸ y¸

f f –!

b a f(x¸-∑) f(x¸+∑)

x¸-∑ x¸+∑ ∂¡ ∂™ }

{ | { | } | } {

f

 ■

8 Theorem If f is continuous at b and lim x la tsxd −b, then

lim x l a f (tsxd) −fsbd

PROOF Let « . 0 be given. We want to find a number  . 0 such that if 0 , |x 2 a| ,  then | f (tsxd) 2 fsbd| , « Since f is continuous at b, we have

lim y l b fsyd −fsbd

and so there exists 1 . 0 such that if 0 , |y 2 b| , 1 then | fsyd 2 fsbd| , « Since lim x l a tsxd −b, there exists  . 0 such that if 0 , |x 2 a| ,  then |tsxd 2 b| , 1 Combining these two statements, we see that whenever 0 , |x 2 a| ,  we have |tsxd 2 b| , 1, which implies that | f (tsxd) 2 fsbd| , «. Therefore we have proved that limx l a f (tsxd) −fsbd. ■

The proof of the following result was promised when we proved that lim l 0 sin −1.

Theorem If 0 , , y2, then < tan .

PROOF Figure 2 shows a sector of a circle with center O, central angle , and radius 1. Then |AD| −|OA| tan −tan FIGURE 1

Section 3.3

A46 APPENDIX F Proofs of Theorems

We approximate the arc AB by an inscribed polygonal path consisting of n equal line segments and we look at a typical segment PQ. We extend the lines OP and OQ to meet AD in the points R and S. Then we draw RT ||PQ as in Figure 2. Observe that /RTO −/PQO , 90°

and so /RTS . 90°. Therefore we have |PQ| , |RT| , |RS| If we add n such inequalities, we get Ln , |AD| −tan where Ln is the length of the inscribed polygonal path. Thus, by Theorem 2.3.2, we have

lim nl ` Ln < tan

But the arc length is defined in Equation 8.1.1 as the limit of the lengths of inscribed polygonal paths, so

−lim | n l ` Ln < tan  | ■

Theorem If f is a one-to-one differentiable function with inverse function f 21 and f9s f 21sadd ± 0, then the inverse function is differentiable at a and

s f 21d9sad − 1 f9s f 21sadd Section 3.6

PROOF Write the definition of derivative as in Equation 2.7.5:

s f 21d9sad −lim x l a f 21sxd 2 f 21sad x 2 a

If fsbd −a, then f 21sad −b. And if we let y −f 21sxd, then fsyd −x. Since f is dif­ ferentiable, it is continuous, so f 21 is continuous (see Section 2.5). Thus if x l a, then f 21sxd l f 21sad, that is, y l b. Therefore

s f 21d9sad −lim x l a f 21sxd 2 f 21sad x 2 a −lim x l b y 2 b fsyd 2 fsbd

−lim y l b 1 fsyd 2 fsbd y 2 b − 1

lim y l b fsyd 2 fsbd y 2 b

− 1 f9sbd − 1 f9s f 21sadd  ■ Q T S ° ° B D

° ° P R

O | 1 | A ¨

FIGURE 2

APPENDIX F Proofs of Theorems A47

Concavity Test (a) If f 0sxd . 0 for on an interval I, then the graph of f is concave upward on I. (b) If f 0sxd , 0 for on an interval I, then the graph of f is concave downward on I. Section 4.3

PROOF OF (a) Let a be any number in I. We must show that the curve y −fsxd lies above the tangent line at the point sa, fsadd. The equation of this tangent is

y −fsad 1 f9sadsx 2 ad So we must show that fsxd . fsad 1 f9sadsx 2 ad

whenever x [ I sx ± ad. (See Figure 3.) First let us take the case where x . a. Applying the Mean Value Theorem to f on the interval fa, xg, we get a number c, with a , c , x, such that

1 fsxd 2 fsad −f9scdsx 2 ad

Since f 0 . 0 on I, we know from the Increasing / Decreasing Test that f9 is increasing on I. Thus, since a , c, we have f9sad , f9scd

and so, multiplying this inequality by the positive number x 2 a, we get

2 f9sadsx 2 ad , f9scdsx 2 ad

Now we add fsad to both sides of this inequality:

fsad 1 f9sadsx 2 ad , fsad 1 f9scdsx 2 ad

But from Equation 1 we have fsxd −fsad 1 f9scdsx 2 ad. So this inequality becomes

3 fsxd . fsad 1 f9sadsx 2 ad

which is what we wanted to prove. For the case where x , a we have f9scd , f9sad, but multiplication by the negative number x 2 a reverses the inequality, so we get (2) and (3) as before. ■

In order to give the promised proof of l’Hospital’s Rule, we first need a generalization of the Mean Value Theorem. The following theorem is named after another French mathe­ matician, Augustin-Louis Cauchy (1789–1857).

1 Cauchy’s Mean Value Theorem Suppose that the functions f and t are con­ tinuous on fa, bg and differentiable on sa, bd, and t9sxd ± 0 for all x in sa, bd. Then there is a number c in sa, bd such that

f9scd t9scd − fsbd 2 fsad tsbd 2 tsad See the biographical sketch of Cauchy in Section 2.4. a x f(a)+fª(a)(x-a) ƒ y=ƒ

x y

0

FIGURE 3

Section 4.4

A48 APPENDIX F Proofs of Theorems

Notice that if we take the special case in which tsxd −x, then t9scd −1 and Theo­ rem 1 is just the ordinary Mean Value Theorem. Furthermore, Theorem 1 can be proved in a sim­ilar manner. You can verify that all we have to do is change the function h given by Equation 4.2.4 to the function

hsxd −fsxd 2 fsad 2 fsbd 2 fsad tsbd 2 tsad ftsxd 2 tsadg

and apply Rolle’s Theorem as before.

L’Hospital’s Rule Suppose f and t are differentiable and t9sxd ± 0 on an open interval I that contains a (except possibly at a). Suppose that

lim x l a fsxd −0 and lim x l a tsxd −0

or that lim x l a fsxd −6` and lim x l a tsxd −6` (In other words, we have an indeterminate form of type 0 0 or ``.) Then

lim x l a fsxd tsxd −lim x l a f9sxd t9sxd

if the limit on the right side exists (or is ` or 2`).

PROOF OF L’HOSPITAL’S RULE We are assuming that lim x l a fsxd −0 and lim x l a tsxd −0. Let

L −lim x l a f9sxd t9sxd

We must show that lim x l a fsxdytsxd −L. Define Fsxd −H fsxd 0 if x ± a if x −a Gsxd −H tsxd 0 if x ± a if x −a

Then F is continuous on I since f is continuous on hx [ I | x ± aj and x l a Fsxd −lim | lim | x l a fsxd −0 −Fsad

Likewise, G is continuous on I. Let x [ I and x . a. Then F and G are continuous on fa, xg and differentiable on sa, xd and G9 ± 0 there (since F9 −f9 and G9 −t9). There­ fore, by Cauchy’s Mean Value Theorem, there is a number y such that a , y , x and

G9syd −Fsxd 2 Fsad | F9syd | Gsxd 2 Gsad −Fsxd Gsxd

APPENDIX F Proofs of Theorems A49

Here we have used the fact that, by definition, Fsad −0 and Gsad −0. Now, if we let x l a1, then y l a1 (since a , y , x), so

lim x l a1 fsxd tsxd −lim x l a1 Fsxd Gsxd −lim y l a1 F9syd G9syd −lim y l a1 f9syd t9syd −L

A similar argument shows that the left-hand limit is also L. Therefore

lim x l a fsxd tsxd −L

This proves l’Hospital’s Rule for the case where a is finite. If a is infinite, we let t −1yx. Then t l 01 as x l `, so we have

lim x l ` fsxd tsxd −lim t l 01 fs1ytd ts1ytd

−lim t l 01 f9s1ytds21yt 2d t9s1ytds21yt 2d (by l’Hospital’s Rule for finite a)

−lim t l 01 f9s1ytd t9s1ytd −lim x l ` f9sxd t9sxd  ■

7 Theorem If lim n l ` an −L and the function f is continuous at L, then lim n l ` fsand −fsLd

PROOF Let « . 0 be given. Since f is continuous at L, we have lim x lL fsxd −fsLd. Thus there exists  . 0 such that 1 if 0 , |x 2 L| ,  then | fsxd 2 fsLd| , « Now, since lim n l` an −L and  is a positive number, there exists an integer N such that 2 if n . N then |an 2 L| ,  Combining (1) and (2), we have if n . N then | fsand 2 fsLd| , « so by Definition 11.1.2, lim n l` fsand −fsLd. ■

In order to prove Theorem 11.8.4, we first need the following results.

Theorem 1. If a power series cnx n converges when x −b (where b ± 0), then it converges whenever |x| , |b|. 2. If a power series cnx n diverges when x −d (where d ± 0), then it diverges whenever |x| . |d|. Section 11.1

Section 11.8

A50 APPENDIX F Proofs of Theorems

PROOF OF 1 Suppose that cnb n converges. Then, by Theorem 11.2.6, we have lim n l ` cnb n −0. According to Definition 11.1.2 with « −1, there is a positive integer N such that |cnb n| , 1 whenever n > N. Thus, for n > N, we have |cnx n| −Z cnb nx n b n Z −|cnb n|Z x b Z n , Z x b Z n

If |x| , |b|, then |xyb| , 1, so |xyb| n is a convergent geometric series. Therefore, by the Direct Comparison Test, the series ` n−N |cnx n| is convergent. Thus the series cnx n is absolutely convergent and therefore convergent. ■

PROOF OF 2 Suppose that cnd n diverges. If x is any number such that |x| . |d|, then cnx n cannot converge because, by part 1, the convergence of cnx n would imply the convergence of cnd n. Therefore cnx n diverges whenever |x| . |d|. ■

Theorem For a power series cnxn there are only three possibilities: (i) The series converges only when x −0. (ii) The series converges for all x. (iii) There is a positive number R such that the series converges if |x| , R and diverges if |x| . R.

PROOF Suppose that neither case (i) nor case (ii) is true. Then there are nonzero numbers b and d such that cnx n converges for x −b and diverges for x −d. There­ fore the set S −hx | cnx n convergesj is not empty. By the preceding theorem, the series diverges if |x| . |d|, so |x| < |d| for all x [ S. This says that |d| is an upper bound for the set S. Thus, by the Completeness Axiom (see Section 11.1), S has a least upper bound R. If |x| . R, then x Ó S, so cnx n diverges. If |x| , R, then |x| is not an upper bound for S and so there exists b [ S such that b . |x|. Since b [ S, cnx n converges, so by the preceding theorem cnx n converges. ■

We are now ready to prove Theorem 11.8.4.

4 Theorem For a power series cnsx 2 adn there are only three possibilities: (i) The series converges only when x −a. (ii) The series converges for all x. (iii) There is a positive number R such that the series converges if |x 2 a| , R and diverges if |x 2 a| . R.

PROOF If we make the change of variable u −x 2 a, then the power series becomes cnu n and we can apply the preceding theorem to this series. In case (iii) we have convergence for |u| , R and divergence for |u| . R. Thus we have convergence for |x 2 a| , R and divergence for |x 2 a| . R. ■

APPENDIX F Proofs of Theorems A51

Clairaut’s Theorem Suppose f is defined on a disk D that contains the point sa, bd. If the functions fxy and fyx are both continuous on D, then fxysa, bd −fyxsa, bd. Section 14.3

PROOF For small values of h, h ± 0, consider the difference

Dshd −f fsa 1 h, b 1 hd 2 fsa 1 h, bdg 2 f fsa, b 1 hd 2 fsa, bdg Notice that if we let tsxd −fsx, b 1 hd 2 fsx, bd, then Dshd −tsa 1 hd 2 tsad By the Mean Value Theorem, there is a number c between a and a 1 h such that

tsa 1 hd 2 tsad −t9scdh −hf fxsc, b 1 hd 2 fxsc, bdg Applying the Mean Value Theorem again, this time to fx, we get a number d between b and b 1 h such that

fxsc, b 1 hd 2 fxsc, bd −fxysc, ddh

Combining these equations, we obtain

Dshd −h 2fxysc, dd

If h l 0, then sc, dd l sa, bd, so the continuity of fxy at sa, bd gives

lim h l 0 Dshd h 2 − lim sc, dd l sa, bd fxysc, dd −fxysa, bd

Similarly, by writing

Dshd −f fsa 1 h, b 1 hd 2 fsa, b 1 hdg 2 f fsa 1 h, bd 2 fsa, bdg

and using the Mean Value Theorem twice and the continuity of fyx at sa, bd, we obtain

lim h l 0 Dshd h 2 −fyxsa, bd

It follows that fxysa, bd −fyxsa, bd. ■

8 Theorem If the partial derivatives fx and fy exist near sa, bd and are continu­ ous at sa, bd, then f is differentiable at sa, bd. Section 14.4

PROOF Let Dz −fsa 1 Dx, b 1 Dyd 2 fsa, bd

According to Definition 14.4.7, to prove that f is differentiable at sa, bd we have to show that we can write Dz in the form

Dz −fxsa, bd Dx 1 fysa, bd Dy 1 «1 Dx 1 «2 Dy

where «1 and «2 l 0 as sDx, Dyd l s0, 0d.

A52 APPENDIX F Proofs of Theorems

Referring to Figure 4, we write

1 Dz −f fsa 1 Dx, b 1 Dyd 2 fsa, b 1 Dydg 1 f fsa, b 1 Dyd 2 fsa, bdg

x y

0 R (a, √) (a, b+Îy) (a+Îx, b+Îy) (u, b+Îy)

(a, b)

Observe that the function of a single variable

tsxd −fsx, b 1 Dyd is defined on the interval fa, a 1 Dxg and t9sxd −fxsx, b 1 Dyd. If we apply the Mean Value Theorem to t, we get tsa 1 Dxd 2 tsad −t9sud Dx

where u is some number between a and a 1 Dx. In terms of f, this equation becomes

fsa 1 Dx, b 1 Dyd 2 fsa, b 1 Dyd −fxsu, b 1 Dyd Dx

This gives us an expression for the first part of the right side of Equation 1. For the second part we let hsyd −fsa, yd. Then h is a function of a single variable defined on the interval fb, b 1 Dyg and h9syd −fysa, yd. A second application of the Mean Value Theorem then gives hsb 1 Dyd 2 hsbd −h9svd Dy

where v is some number between b and b 1 Dy. In terms of f, this becomes

fsa, b 1 Dyd 2 fsa, bd −fysa, vd Dy

We now substitute these expressions into Equation 1 and obtain

Dz −fxsu, b 1 Dyd Dx 1 fysa, vd Dy

−fxsa, bd Dx 1 f fxsu, b 1 Dyd 2 fxsa, bdg Dx 1 fysa, bd Dy

− 1 f fysa, vd 2 fysa, bdg Dy

−fxsa, bd Dx 1 fysa, bd Dy 1 «1 Dx 1 «2 Dy

where «1 −fxsu, b 1 Dyd 2 fxsa, bd «2 −fysa, vd 2 fysa, bd

Since su, b 1 Dyd l sa, bd and sa, vd l sa, bd as sDx, Dyd l s0, 0d and since fx and fy are continuous at sa, bd, we see that «1 l 0 and «2 l 0 as sDx, Dyd l s0, 0d. Therefore f is differentiable at sa, bd. ■ FIGURE 4

APPENDIX G The Logarithm Defined as an Integral A53

The Logarithm Defined as an Integral

Our treatment of exponential and logarithmic functions until now has relied on our intu­ ition, which is based on numerical and visual evidence. (See Sections 1.4, 1.5, and 3.1.) Here we use the Fundamental Theorem of Calculus to give an alternative treatment that provides a surer footing for these functions. Instead of starting with b x and defining logb x as its inverse, this time we start by defining ln x as an integral and then define the exponential function as its inverse. You should bear in mind that we do not use any of our previous definitions and results con­ cerning exponential and logarithmic functions.

■ The Natural Logarithm We first define ln x as an integral.

1 The natural logarithmic function is the function defined by

ln x −y | 1 1 | x t dt x . 0

The existence of this function depends on the fact that the integral of a continuous function always exists. If x . 1, then ln x can be interpreted geometrically as the area under the hyperbola y −1yt from t −1 to t −x. (See Figure 1.) For x −1, we have

ln 1 −y | 1 1 | 1 t dt −0

For 0 , x , 1, ln x −y | 1 1 | x | t dt −2y | x 1 | 1 t dt , 0

and so ln x is the negative of the area shown in Figure 2.

EXAMPLE 1 (a) By comparing areas, show that 1 2 , ln 2 , 3 4. (b) Use the Midpoint Rule with n −10 to estimate the value of ln 2. SOLUTION (a) We can interpret ln 2 as the area under the curve y −1yt from 1 to 2. From Fig­ ure 3 we see that this area is larger than the area of rectangle BCDE and smaller than the area of trapezoid ABCD. Thus we have

1 | 2 1 , ln 2 , 1 1 | 2(1 1 1 | 2)

1 2 , ln 2 , 3 4

(b) If we use the Midpoint Rule with fstd −1yt, n −10, and Dt −0.1, we get

ln 2 −y | 1 1 | 2 t dt < s0.1df fs1.05d 1 fs1.15d 1 ∙∙∙1 fs1.95dg −s0.1dS 1 1.05 1 1 1.15 1 ∙∙∙1 1 1.95D < 0.693  ■ G

y=1 t

0 y

1 x t area=ln x

FIGURE 1

FIGURE 2 y=1 t

0 y

1 x t area=_ln x

FIGURE 3 y=1 t

0 y

1 | 2 | t A

B C D E Definition

A54 APPENDIX G The Logarithm Defined as an Integral

Notice that the integral that defines ln x is exactly the type of integral discussed in Part 1 of the Fundamental Theorem of Calculus (see Section 5.3). In fact, using that theo­ rem, we have dx y | d | 1 1 | x | t dt −1 x and so

2 d dx sln xd −1 x

We now use this differentiation rule to prove the following properties of the logarithm function.

3 Laws of Logarithms If x and y are positive numbers and r is a rational num­ ber, then 1. lnsxyd −ln x 1 ln y 2. lnS x yD −ln x 2 ln y 3. lnsx rd −r ln x

PROOF 1. Let fsxd −lnsaxd, where a is a positive constant. Then, using Equation 2 and the Chain Rule, we have f9sxd −1 | ax d | dx saxd −1 | ax a −1 x Therefore fsxd and ln x have the same derivative and so they must differ by a constant:

lnsaxd −ln x 1 C

Putting x −1 in this equation, we get ln a −ln 1 1 C −0 1 C −C. Thus

lnsaxd −ln x 1 ln a

If we now replace the constant a by any number y, we have

lnsxyd −ln x 1 ln y

2. Using Law 1 with x −1yy, we have

ln 1 y 1 ln y −lnS 1 y yD −ln 1 −0 and so ln 1 y −2ln y

Using Law 1 again, we have lnS x yD −lnSx 1 yD −ln x 1 ln 1 y −ln x 2 ln y

The proof of Law 3 is left as an exercise. ■

APPENDIX G The Logarithm Defined as an Integral A55

In order to graph y −ln x, we first determine its limits:

4 (a) lim x l ` ln x −` (b) lim xl 01 ln x −2`

PROOF (a) Using Law 3 with x −2 and r −n (where n is any positive integer), we have lns2nd −n ln 2. Now ln 2 . 0, so this shows that lns2nd l ` as n l `. But ln x is an increasing function since its derivative 1yx . 0. Therefore ln x l ` as x l `. (b) If we let t −1yx, then t l ` as x l 01. Thus, using (a), we have

lim x l 01 ln x −lim t l ` lnS 1 tD −lim t l ` s2ln td −2` ■

If y −ln x, x . 0, then

dy dx −1 x . 0 and d 2y dx 2 −2 1 x 2 , 0

which shows that ln x is increasing and concave downward on s0, `d. Putting this infor­ mation together with (4), we draw the graph of y −ln x in Figure 4. Since ln 1 −0 and ln x is an increasing continuous function that takes on arbitrarily large values, the Intermediate Value Theorem shows that there is a number where ln x takes on the value 1. (See Figure 5.) This important number is denoted by e.

5 e is the number such that ln e −1.

We will show (in Theorem 19) that this definition is consistent with our previous defi­ nition of e.

■ The Natural Exponential Function Since ln is an increasing function, it is one-to-one and therefore has an inverse function, which we denote by exp. Thus, according to the definition of an inverse function,

6 | expsxd −y | &? | ln y −x

and the cancellation equations are

7 | expsln xd −x | and | ln | sexp xd −x

In particular, we have

exps0d −1 since ln 1 −0 exps1d −e since ln e −1

We obtain the graph of y −exp x by reflecting the graph of y −ln x about the line 0 y

x 1 y=ln x

FIGURE 4

0 y 1

1 | e | x

y=ln x

FIGURE 5

f 21sxd −y | &? | f syd −x

f 21s f sxdd −x f s f 21sxdd −x Definition

A56 APPENDIX G The Logarithm Defined as an Integral

y −x. (See Figure 6.) The domain of exp is the range of ln, that is, s2`, `d; the range of exp is the domain of ln, that is, s0, `d. If r is any rational number, then the third law of logarithms gives

lnse rd −r ln e −r

Therefore, by (6), expsrd −e r

Thus expsxd −e x whenever x is a rational number. This leads us to define e x, even for irrational values of x, by the equation

e x −expsxd

In other words, for the reasons given, we define e x to be the inverse of the function ln x. In this notation (6) becomes

8 | e x −y | &? | ln y −x

and the cancellation equations (7) become

9 | eln x −x | x . 0

10 | lnse xd −x | for all x

The natural exponential function fsxd −e x is one of the most frequently occurring functions in calculus and its applications, so it is important to be familiar with its graph (Figure 7) and its properties (which follow from the fact that it is the inverse of the natu­ ral logarithmic function).

Properties of the Exponential Function The exponential function fsxd −ex is an increasing continuous function with domain R and range s0, `d. Thus ex . 0 for all x. Also lim x l2` e x −0 lim x l ` e x −` So the x-axis is a horizontal asymptote of fsxd −e x.

We now verify that f has the other properties expected of an exponential function.

11 Laws of Exponents If x and y are real numbers and r is rational, then 1. e x1y −e xe y 2. e x2y −e x e y 3. se xdr −e rx y

1

0 x y=x

y=ln x y=exp x

1

FIGURE 6

y=´

x 0 1 y

1

FIGURE 7 The natural exponential function

APPENDIX G The Logarithm Defined as an Integral A57

PROOF OF LAW 1 Using the first law of logarithms and Equation 10, we have

lnse xe yd −lnse xd 1 lnse yd −x 1 y −lnse x1yd

Since ln is a one-to-one function, it follows that e xe y −e x1y. Laws 2 and 3 are proved similarly (see Exercises 6 and 7). As we will soon see, Law 3 actually holds when r is any real number. ■

We now prove the differentiation formula for e x.

12 d dx se xd −e x

PROOF The function y −e x is differentiable because it is the inverse function of y −ln x, which we know is differentiable with nonzero derivative. To find its deriva­ tive, we use the inverse function method. Let y −e x. Then ln y −x and, differentiating this latter equation implicitly with respect to x, we get

1 y dy dx −1

dy dx −y −e x ■

■ General Exponential Functions If b . 0 and r is any rational number, then by (9) and (11),

b r −se ln bdr −e r ln b

Therefore, even for irrational numbers x, we define

13 b x −e x ln b

Thus, for instance,

2 s3 −e s3 ln 2 < e1.20 < 3.32

The function fsxd −b x is called the exponential function with base b. Notice that b x is positive for all x because e x is positive for all x. Definition 13 allows us to extend one of the laws of logarithms. We already know that lnsb rd −r ln b when r is rational. But if we now let r be any real number we have, from Definition 13,

ln b r −lnse r ln bd −r ln b

Thus

14 | ln b r −r ln b | for any real number r

A58 APPENDIX G The Logarithm Defined as an Integral

The general laws of exponents follow from Definition 13 together with the laws of exponents for e x.

15 Laws of Exponents If x and y are real numbers and a, b . 0, then 1. b x1y −b xb y 2. b x2y −b xyb y 3. sb xdy −b xy 4. sabdx −a xb x

PROOF 1. Using Definition 13 and the laws of exponents for e x, we have

b x1y −e sx1yd ln b −e x ln b 1 y ln b −e x ln be y ln b −b xb y

3. Using Equation 14 we obtain

sb xdy −e y lnsb xd −eyx ln b −e xy ln b −b xy

The remaining proofs are left as exercises. ■

The differentiation formula for exponential functions is also a consequence of Defi­ni- ­tion 13:

16 d dx sb xd −b x ln b

PROOF

d dx sb xd −d dx se x ln bd −e x ln b d dx sx ln bd −b x ln b ■

If b . 1, then ln b . 0, so sdydxd b x −b x ln b . 0, which shows that y −b x is increasing (see Figure 8). If 0 , b , 1, then ln b , 0 and so y −b x is decreasing (see Figure 9).

■ General Logarithmic Functions If b . 0 and b ± 1, then fsxd −b x is a one-to-one function. Its inverse function is called the logarithmic function with base b and is denoted by log b. Thus

17 logb x −y &? by −x

In particular, we see that

loge x −ln x x lim b®=`, lim b®=0 x | _` | x | ` 0 y

1

FIGURE 9 y −b x, 0 , b , 1 x lim b®=0, lim b®=` x | _` | x | ` 0 y

1

FIGURE 8 y −b x, b . 1

APPENDIX G The Logarithm Defined as an Integral A59

The laws of logarithms are similar to those for the natural logarithm and can be deduced from the laws of exponents (see Exercise 10). To differentiate y −logb x, we write the equation as b y −x. From Equation 14 we have y ln b −ln x, so logb x −y −ln x ln b

Since ln b is a constant, we can differentiate as follows:

dx slogb xd −d | d | dx ln x ln b − 1 ln b d dx sln xd − 1 x ln b

18 d dx slogb xd − 1 x ln b

■ The Number e Expressed as a Limit In this appendix we defined e as the number such that ln e −1. The next theorem shows that this is the same as the number e defined in Section 3.1 (see Equation 3.6.5).

19 e −lim xl0 s1 1 xd1yx

PROOF Let fsxd −ln x. Then f9sxd −1yx, so f9s1d −1. But, by the definition of derivative,

f9s1d −lim hl 0 fs1 1 hd 2 fs1d h −lim xl 0 fs1 1 xd 2 fs1d x

−lim x l 0 lns1 1 xd 2 ln 1 x −lim xl 0 1 x lns1 1 xd −lim xl 0 lns1 1 xd1yx

Because f9s1d −1, we have lim x l 0 lns1 1 xd1yx −1

Then, by Theorem 2.5.8 and the continuity of the exponential function, we have e −e1 −elimxl0 lns11xd1yx −lim xl 0 elns11xd1yx −lim x l 0 s1 1 xd1yx ■

G Exercises

1. (a) By comparing areas, show that 1 3 , ln 1.5 , 5 12 (b) Use the Midpoint Rule with n −10 to estimate ln 1.5. 2. Refer to Example 1. (a) Find the equation of the tangent line to the curve y −1yt that is parallel to the secant line AD. (b) Use part (a) to show that ln 2 . 0.66. 3. By comparing areas, show that

1 | 2 1 1 | 3 1 ∙∙∙1 1 | n , ln n , 1 1 1 | 2 1 1 3 1 ∙∙∙1 1 n 2 1

4. (a) By comparing areas, show that ln 2 , 1 , ln 3. (b) Deduce that 2 , e , 3.

A60 APPENDIX G Trigonometry

9. Prove the fourth law of exponents [see (15)].

10. Deduce the following laws of logarithms from (15): (a) logbsxyd −logb x 1 logb y (b) logbsxyyd −logb x 2 logb y (c) logbsx yd −y logb x 5. Prove the third law of logarithms. [Hint: Start by showing that both sides of the equation have the same derivative.] 6. Prove the second law of exponents for e x [see (11)]. 7. Prove the third law of exponents for e x [see (11)]. 8. Prove the second law of exponents [see (15)].

APPENDIX H Answers to Odd-Numbered Exercises A61

# CHAPTER 1

EXERCISES 1.1 ■ PAGE 17 1. Yes 3. (a) 2, 22, 1, 2.5 (b) 24 (c) f24, 4g (d) f24, 4g, f22, 3g (e) f0, 2g 5. f285, 115g 7. Yes 9. No 11. Yes 13. No 15. No 17. Yes, f23, 2g, f23, 22d ø f21, 3g 19. (a) 13.8°C (b) 1990 (c) 1910, 2000 (d) f13.5, 14.4g 21. T

0 t

23. (a) 500 MW; 730 MW (b) 4 am; noon; yes 25. T

midnight | noon | t

27.

0 amount

price

29. height of grass

Wed. | Wed. | Wed. | Wed. | Wed. t 31. (a) T

0 2 | 4 | 6 | 8 10 12 14 | t (hours) 18 21 24 27 30 (° C) (b) 23°C

33. 12, 16, 3a2 2 a 1 2, 3a2 1 a 1 2, 3a2 1 5a 1 4, 6a2 2 2a 1 4, 12a2 2 2a 1 2, 3a4 2 a2 1 2, 9a4 2 6a3 1 13a2 2 4a 1 4, 3a2 1 6ah 1 3h2 2 a 2 h 1 2 35. 23 2 h 37. 21ysaxd 39. s2`, 23d ø s23, 3d ø s3, `d 41. s2`, `d 43. s2`, 0d ø s5, `d 45. f0, 4g 47. f22, 2g, f0, 2g 49. 11, 0, 2

y

x 0 2

2 _2 y

x 0 2

51. 22, 0, 4 53.

x y

1 1 0 y

0 | 1 | x 2

55. y

0 | 1 | t 3 1  | 57. | y

x 1 1

_1 _1

59. f sxd −5 2 x 2 11 2 , 1 < x < 5 61. f sxd −1 2 s2x 63. f sxd −H 2x 1 3 2x 2 6 if 0 < x < 3 if 3 , x < 5 65. AsLd −10L 2 L2, 0 , L , 10 67. Asxd −s3x 2y4, x . 0 69. Ssxd −x 2 1 s8yxd, x . 0 71. Vsxd −4x 3 2 64x 2 1 240x, 0 , x , 6 73. Fsxd −H 15s40 2 xd 0 15sx 2 65d if 0 < x , 40 if 40 < x < 65 if x . 65

0 | 40 | 65 | 100 600 (100, 525) F

x H Answers to Odd-Numbered Exercises

A62 APPENDIX H Answers to Odd-Numbered Exercises

75. (a) R (%)

0 | 10,000 | 20,000 | I (in dollars) 10 15 (b) $400, $1900

(c) T (in dollars)

0 | 10,000 20,000 | I (in dollars) 1000 2500

30,000 77. f is odd, t is even 79. (a)

x 0 y (b)

x 0 y

81. Odd 83. Neither 85. Even 87. Even; odd; neither (unless f −0 or t −0)

EXERCISES 1.2 ■ PAGE 33 1. (a) Polynomial, degree 3 (b) Trigonometric (c) Power (d) Exponential (e) Algebraic (f ) Logarithmic 3. (a) h (b) f (c) t 5. hx| x ± y2 1 2nj, n an integer 7. (a) y −2x 1 b, y

x b=3 b=0 b=_1

y=2x+b where b is the y-intercept.

(b) y −mx 1 1 2 2m, y

x m=_1 m=1

m=0

y-1=m(x-2) (2, 1) where m is the slope.

(c) y −2x 2 3 9. Their graphs have slope 21. y

x c=_2 c=_1

0 c=2 c=1 c=0

11. f sxd −2x2 2 12x 1 18 13. f sxd −23xsx 1 1dsx 2 2d 15. (a) 8.34, change in mg for every 1 year change (b) 8.34 mg

17. (a) F

C (100, 212)

F= C+32 9 5

(_40, _40) 32

(b) 9 5, change in 8F for every 18C change; 32, Fahrenheit temperature corresponding to 08C 19. (a) C −13x 1 900 C

x 0 1000 1000

100 | 200 | 300 2000 3000 4000 5000

(b) 13; cost (in dollars) of producing each additional chair (c) 900; daily fixed costs 21. (a) P −0.1d 1 1.05 (b) 59.5 m 23. Four times brighter 25. (a) 8 (b) 4 (c) 605,000 W; 2,042,000 W; 9,454,000 W 27. (a) Cosine (b) Linear 29. (a) 15

0 61,000 A linear model is appropriate.

APPENDIX H Answers to Odd-Numbered Exercises A63

(b) y −20.000105x 1 14.521 15

0 61,000 (b) (c)

(c) y −20.00009979x 1 13.951 (d) About 11.5 per 100 population (e) About 6% (f ) No

31. (a) See the graph in part (b). (b) y −1.88074x 1 82.64974

35 55 150 180

Height (cm)

Femur length (cm)

(c) 182.3 cm 33. (a) A linear model is appropriate. See the graph in part (b). (b) y −1124.86x 1 60,119.86

0 95,000

55,000 30 Years since 1985 Thousands of barrels per day

(c) In thousands of barrels per day: 79,242 and 96,115 35. (a) 2 (b) 334 m2

EXERCISES 1.3 ■ PAGE 42 1. (a) y −f sxd 1 3 (b) y −f sxd 2 3 (c) y −f sx 2 3d (d) y −f sx 1 3d (e) y −2f sxd (f ) y −f s2xd (g) y −3f sxd (h) y −1 3 f sxd 3. (a) 3 (b) 1 (c) 4 (d) 5 (e) 2 5. (a) y

0 x 1 1 (b) y

0 x 1 2 (c) y

0 x 1 1 (d) y

0 | 1 | x 1

7. y −2s2x 2 2 5x 2 4 2 1 9. y

x 0 1 y=1+≈

11. y

x 0 2

_2 y=|x+2|

13. y

x 0 y=2 y=1+2 x

15. y

x 0 y=sin 4x

π 2

17. y

x 0 2

_1 3 y=2+œ„„„„ x+1

19. y

x 0 4 5

1 y=≈-2x+5

A64 APPENDIX H Answers to Odd-Numbered Exercises

21. y

x 0 2

_2 2 y=2-|x|

23. y

x 0 1

π 4π 4

_2 y=3 sin !™x+1

25. y

x 0 1

1 y=|cos πx|

2 27. Lstd −12 1 2 sinF 2 365 st 2 80dG 29. Dstd −5 cosfsy6dst 2 6.75dg 1 7 31. (a) The portion of the graph of y −f sxd to the right of the y-axis is reflected about the y-axis. (b) (c)

x y y=sin |x|

0 y

x 0 y=œ„„ |x|

33. (a) s f 1 tdsxd −s25 2 x 2 1 sx 1 1 , f21, 5g (b) s f 2 tdsxd −s25 2 x 2 2 sx 1 1 , f21, 5g (c) s f tdsxd −s2x 3 2 x 2 1 25x 1 25 , f21, 5g (d) s fytdsxd −Î 25 2 x 2 x 1 1 , s21, 5g 35. (a) s f + tdsxd −x 1 5, s2`, `d (b) st + f dsxd −s 3 x 3 1 5 , s2`, `d (c) s f + f dsxd −sx 3 1 5d3 1 5, s2`, `d (d) st + tdsxd −s 9 x , s2`, `d 37. (a) s f + tdsxd − 1 sx 1 1 , s21, `d

(b) st + f dsxd − 1 sx 1 1, s0, `d

(c) s f + f dsxd −s 4 x , s0, `d (d) st + tdsxd −x 1 2, s2`, `d 39. (a) s f 8 tdsxd − 2 sin x, hx | x ± nj, n an integer (b) st 8 f dsxd −sinS 2 xD, {x | x ± 0j (c) s f 8 f dsxd −x, {x | x ± 0j (d) st 8 tdsxd −sinssin xd, R 41. s f 8 t 8 hdsxd −3 sinsx 2d 2 2 43. s f 8 t 8 hdsxd −sx 6 1 4x 3 1 1 45. tsxd −2x 1 x 2, f sxd −x 4 47. tsxd −s 3 x , fsxd −xys1 1 xd 49. tstd −t 2, f std −sec t tan t 51. hsxd −sx , tsxd −x 2 1, f sxd −sx 53. hstd −cos t, tstd −sin t, f std −t 2 55. (a) 6 (b) 5 (c) 5 (d) 3 57. (a) 4 (b) 3 (c) 0 (d) Does not exist; f s6d −6 is not in the domain of t. (e) 4 (f ) 22 59. (a) rstd −60t (b) sA 8 rdstd −3600t 2; the area of the circle as a function of time 61. (a) s −sd 2 1 36 (b) d −30t (c) s f 8 tdstd −s900t 2 1 36; the distance between the lighthouse and the ship as a function of the time elapsed since noon 63. (a) H

t 1

0 (b) V

t 120

0 Vstd −120Hstd (c) V

t 240

0 5 Vstd −240Hst 2 5d

65. Yes; m1m2 67. (a) fsxd −x 2 1 6 (b) tsxd −x 2 1 x 2 1 69. Yes 71. (d) f sxd −1 | 2Esxd 1 1 | 2Osxd, where Esxd −2 x 1 22x 1 sx 2 3d2 1 sx 1 3d2 and Osxd −2 x 2 22x 1 sx 2 3d2 2 sx 1 3d2

EXERCISES 1.4 ■ PAGE 52 1. (a) 21 (b) 326 − 1 729 (c) x25/4 −1/(x s 4 x ) (d) x 2 (e) b5y9 (f ) 2x 6ys9yd 3. (a) f sxd −b x, b . 0 (b) R (c) s0, `d (d) See Figures 4(c), 4(b), and 4(a), respectively. 5. y=20® y=5® y=´ y=2® 5

_1 2 0 All approach 0 as x l 2`, all pass through s0, 1d, and all are increasing. The larger the base, the faster the rate of increase.

APPENDIX H Answers to Odd-Numbered Exercises A65

7. 5

_2 2 y=3® y=10®

0 y=” ’® 1 3 y=” ’® 1 10 

The functions with base greater than 1 are increasing and those with base less than 1 are decreasing. The latter are reflections of the former about the y-axis.

9. y

x 0 (0, 2) y=3x+1

y=1 11. y

x 0 (0, _1) y=_e_x

13.

x y

0

y=1- e–® y=1

1 2 ”0, ’ 1 2

15. (a) y −e x 2 2 (b) y −e x22 (c) y −2e x (d) y −e2x (e) y −2e2x 17. (a) s2`, 21d ø s21, 1d ø s1, `d (b) s2`, `d 19. f sxd −3 ? 2x 25. At x < 35.8 27. (a) See graph in part (c). (b) f std −36.89301 ? s1.06614dt (c)

25 0 190 Bacteria count (CFU/ml)

t (hours) About 10.87 h

29. (a) 32,000 (b) y −500 ? 22t (c) 1260 (d) 3.82 h 31. 3.5 days 35. The minimum value is a, and the graph becomes flatter near the y-axis as a increases.

EXERCISES 1.5 ■ PAGE 64 1. (a) See Definition 1. (b) It must pass the Horizontal Line Test. 3. No 5. No 7. Yes 9. Yes 11. Yes 13. No 15. No 17. (a) 6 (b) 3 19. 0 21. F −9 5 C 1 32; the Fahrenheit temperature as a function of the Celsius temperature; f2273.15, `d 23. f 21sxd −s1 2 x 25. t21sxd −sx 2 2d2 2 1, x > 2 27. y −1 2 ln x 29. y −(s 5 x 2 2) 3

31. f 21sxd −1 | 4sx 2 2 3d, x > 0 | 10

_1 10 _1 f f–!

33.

x y

f f–!

0

35. (a) f 21sxd −s1 2 x 2 , 0 < x < 1; f 21 and f are the same function. (b) Quarter-circle in the first quadrant 37. (a) It’s defined as the inverse of the exponential function with base b, that is, logb x −y &? b y −x. (b) s0, `d (c) R (d) See Figure 11. 39. (a) 4 (b) 24 (c) 1 2 41. (a) 1 (b) 22 (c) 24 43. (a) 2 log10 x 1 3 log10 y 1 log10 z (b) 4 ln x 2 1 | 2 lnsx 1 2d 2 1 | 2 lnsx 2 2d 45. (a) log10 2 (b) ln ac3 b2 47. (a) 1.430677 (b) 0.917600 49. 3

5 4 y=log1.5 x

y=log10 x 0 y=ln x

y=log50 x

All graphs approach 2` as x l 01, all pass through s1, 0d, and all are increasing. The larger the base, the slower the rate of increase. 51. About 335,544 km 53. (a)

_5 | _4 | x y

0 y=log10 (x+5) (b)

1 x y

0 y=-ln x

A66 APPENDIX H Answers to Odd-Numbered Exercises

55. (a) s0, `d; s2`, `d (b) e22 (c)

x y

ƒ=ln x+2

e–@ x=0

0

57. (a) 1 4 se 3 2 2d < 4.521 (b) 1 2 s3 1 ln 12d < 2.742 59. (a) 1 2 s1 1 s5 d < 1.618 (b) 1 2 2 ln 9 2 ln 5 < 20.183 61. (a) 0 , x , 1 (b) x . ln 5 63. (a) sln 3, `d (b) f 21sxd −lnse x 1 3d; R 65. The graph passes the Horizontal Line Test.

f 21sxd −21 | 6 s | 3 4 (s | 3 D 2 27x 2 1 20 2 s | 3 D 1 27x 2 2 20 1 s | 3 2 | ), where D −3s3 s27x 4 2 40x 2 1 16 ; two of the expressions are complex. 67. (a) f 21snd −s3yln 2d lnsny100d; the time elapsed when there are n bacteria (b) After about 26.9 h 69. (a) (b) y6 71. (a) y4 (b) y2 73. (a) 5y6 (b) y3 77. xys1 1 x 2 79. y=sin–! x

π 2 π 2 _ y=sin x

π 2 _ π 2

81. f22 3, 0g, f2y2, y2g 83. (a) Shifts downward; t21sxd −f 21sxd 2 c (b) h21sxd −s1ycd f 21sxd

# CHAPTER 1 REVIEW  ■  PAGE 67

True-False Quiz 1. False 3. False 5. True 7. False 9. True 11. False 13. False 5

_1 4 _2

The second graph is the reflection of the first graph about the line y −x. Exercises 1. (a) 2.7 (b) 2.3, 5.6 (c) f26, 6g (d) f24, 4g (e) f24, 4g (f ) No; it fails the Horizontal Line Test. (g) Odd; its graph is symmetric about the origin. 3. 2a 1 h 2 2 5. (2`, 1 3) ø (1 3, `), s2`, 0d ø s0, `d 7. s26, `d, s2`, `d 9. (a) Shift the graph 5 units upward. (b) Shift the graph 5 units to the left. (c) Stretch the graph vertically by a factor of 2, then shift 1 unit upward. (d) Shift the graph 2 units to the right and 2 units downward. (e) Reflect the graph about the x-axis. (f ) Reflect the graph about the line y −x (assuming f is one-to-one). 11. y

x 0 2 y=˛+2 13. y

x 0 _2 y=œ„„„„ x+2

15. y

0 | π | x y=1+cos 2x 2

17. y

x 0 (0, 2) y=1 y=1+0.5x

19. (a) Neither (b) Odd (c) Even (d) Neither (e) Even (f ) Neither 21. (a) s f 8 tdsxd −lnsx 2 2 9d, s2`, 23d ø s3, `d (b) st 8 f dsxd −sln xd2 2 9, s0, `d (c) s f 8 f dsxd −ln ln x, s1, `d (d) st 8 tdsxd −sx 2 2 9d2 2 9, s2`, `d 23. y −0.2441x 2 413.3960; about 82.1 years 25. 1 27. (a) ln x 1 1 2 lnsx 1 1d (b) 1 2 log2sx 2 1 12 2 1 2 log2sx 2 1d 29. (a) 25 (b) 3 (c) 4 3 31. 1 2 ln 3 < 0.549 33. lnsln 10d < 0.834 35. 61ys3 < 60.577

APPENDIX H Answers to Odd-Numbered Exercises A67

37. (a) 6.5 RNA copies ymL (b) Vstd −52.0(1 2)ty8 (c) tsV d −28 log2 sVy52.0d; the time required for the viral load to reach a given number V (d) 37.6 days

PRINCIPLES OF PROBLEM SOLVING ■ PAGE 75 1. a −4sh 2 2 16yh, where a is the length of the altitude and h is the length of the hypotenuse 3. 22 3, 4 3 5.

1 x y | 7. | y

x 0

9. (a)

ƒ=max{x, 1/x} 1 _1 y

x

(b) ƒ=max{sin x, cos x} 1

_œ„2/2 0 y

x _7π 4 _3π 4 5π 4 π 4

(c)

ƒ=max{≈, 2+x, 2-x}

_2 | 0 | 2 4 y

x

13. 0 15. x [ f21, 1 2 s3) ø (1 1 s3, 3 g 17. 66.7 kmyh 21. fnsxd −x 2 n11

# CHAPTER 2

EXERCISES 2.1 ■ PAGE 82 1. (a) 244.4, 238.8, 227.8, 222.2, 216.6 (b) 233.3 (c) 233 1 3 3. (a) (i) 2 (ii) 1.111111 (iii) 1.010101 (iv) 1.001001 (v) 0.666667 (vi) 0.909091 (vii) 0.990099 (viii) 0.999001 (b) 1 (c) y −x 2 3 5. (a) (i) 240 mys (ii) 239.4 mys (iii) 239.3 mys (b) 239 mys 7. (a) (i) 8.9 mys (ii) 9.9 mys (iii) 13.9 mys (iv) 14.9 mys (b) 8.9 mys 9. (a) 0, 1.7321, 21.0847, 22.7433, 4.3301, 22.8173, 0, 22.1651, 22.6061, 25, 3.4202; no (c) 231.4

EXERCISES 2.2 ■ PAGE 92 1. Yes 3. (a) lim x l23 f sxd −` means that the values of f sxd can be made arbitrarily large (as large as we please) by taking x sufficiently close to 23 (but not equal to 23). (b) lim x l 41 f sxd −2` means that the values of f sxd can be made arbitrarily large negative by taking x sufficiently close to 4 through values larger than 4. 5. (a) 2 (b) 1 (c) 4 (d) Does not exist (e) 3 7. (a) 4 (b) 5 (c) 2, 4 (d) 4 9. (a) 2` (b) ` (c) ` (d) 2` (e) ` (f ) x −27, x −23, x −0, x −6 11. lim x l a f sxd exists for all a except a −0. 13. (a) 21 (b) 1 (c) Does not exist 15. y

0 x 1 3 2 17. y

0 x _1 2 3 2 1

19. 1 2 21. 5 23. 0.25 25. 1.5 27. 1 29. ` 31. ` 33. 2` 35. 2` 37. ` 39. 2` 41. x −22 43. 2`; ` 45. (a) 2.71828 (b) 6

4 _4

_2

47. (a) 0.998000, 0.638259, 0.358484, 0.158680, 0.038851, 0.008928, 0.001465; 0 (b) 0.000572, 20.000614, 20.000907, 20.000978, 20.000993, 20.001000; 20.001 49. x < 60.90, 62.24; x −6sin21sy4d, 6s 2 sin21sy4dd 51. m l `

A68 APPENDIX H Answers to Odd-Numbered Exercises

EXERCISES 2.3 ■ PAGE 102 1. (a) 26 (b) 28 (c) 2 (d) 26 (e) Does not exist (f ) 0 3. 75 5. 88 7. 5 9. 2 1 27 11. 213 13. 6 15. Does not exist 17. 5 7 19. 9 2 21. 26 23. 1 6 25. 21 9 27. 1 29. 1 128 31. 21 2 33. 3x 2 35. (a), (b) 2 3 39. 7 43. 8 45. 24 47. Does not exist 49. (a)

x 1 y

0 (b) (i) 1 (ii) 21 (iii) Does not exist (iv) 1

51. (a) (i) 5 (ii) 25 (b) Does not exist (c)

_3 _3 0 (2, 5)

(2, _5) y

x

53. 7 55. (a) (i) 22 (ii) Does not exist (iii) 23 (b) (i) n 2 1 (ii) n (c) a is not an integer. 61. 8 67. 15; 21

EXERCISES 2.4 ■ PAGE 113 1. 0.1 (or any smaller positive number) 3. 1.44 (or any smaller positive number) 5. 0.4269 (or any smaller positive number) 7. 0.0219 (or any smaller positive number); 0.011 (or any smaller positive number) 9. (a) 0.01 (or any smaller positive number)

(b) lim x l21 1 lnsx 2 1d −` 11. (a) s1000y cm (b) Within approximately 0.0445 cm (c) Radius; area; s1000y ; 1000; 5; <0.0445 13. (a) 0.025 (b) 0.0025 35. (a) 0.093 (b) d −sB 2y3 2 12dys6B 1y3d 2 1, where B −216 1 108« 1 12s336 1 324« 1 81«2 41. Within 0.1

EXERCISES 2.5 ■ PAGE 124 1. lim x l 4 f sxd −f s4d 3. (a) 24, 22, 2, 4; f s24d is not defined and lim x l a f sxd does not exist for a −22, 2, and 4 (b) 24, neither; 22, left; 2, right; 4, right 5. (a) 1 (b) 1, 3 (c) 3 7. y

0 x 2 _2

9. y

0 x 3

11. (a)

0 | 7 10 | 16 19 | 24 5 7 T

t

19. f s22d is undefined.

0 y

x

x=_2 y= 1 x+2

21. lim xl21 f sxd does not exist. 23. lim x l 0 f sxd ± f s0d y

-1 | 0 | x y=x+3 y=2® y

0 _π | 1 | x

25. (b) Define f s3d −1 6. 27. s2`, `d 29. s2`, 0d ø s0, `d 31. s21, 1d 33. s2`, 21g ø s0, `d 35. 8 37. ln 2 39. x − 2 1 2n, n any integer 3

0 7π 2 5π 2 _ π 2 5π 2 3π 2 _ f

APPENDIX H Answers to Odd-Numbered Exercises A69

43. 21, right 45. 0, right; 1, left y

0 x (_1, 1) (1, 1)

(_1, _1) y

x 0 (1, e)

(1, 1) (0, 1) (0, 2)

47. 2 3 49. 4 51. (a) tsxd −x 3 1 x 2 1 x 1 1 (b) tsxd −x 2 1 x 59. (b) s0.86, 0.87d 61. (b) 70.347 71. None

EXERCISES 2.6 ■ PAGE 137 1. (a) As x becomes large, f sxd approaches 5. (b) As x becomes large negative, f sxd approaches 3. 3. (a) 22 (b) 2 (c) ` (d) 2` (e) x −1, x −3, y −22, y −2 5. y

0 x 2 2 4

_4 _2

7. y

0 x 3 1

_1

9. y

0 x 1 _1

11. 0 13. 2 5 15. 4 5 17. 0 19. 21 3 21. 21 23. s3 4 25. 22 27. 2` 29. 0 31. 1 2sa 2 bd 33. 2` 35. 0 37. 21 2 39. 0 41. ` 43. (a) (i) 0 (ii) 2` (iii) ` (b) ` (c) y

0 x y=

x=1 x lnx

45. (a), (b) 21 2 47. y −4, x −23 49. y −2; x −22, x −1 51. x −5 53. y −3 55. (a) 0 (b) 6`

57. f sxd − 2 2 x x 2sx 2 3d 59. (a) 5 4 (b) 5 61. 2`, 2` 63. 2`, `

0 1 y

x

0 1 3 y

x 65. (a) 0 (b) An infinite number of times

_0.5 1

-25 25

67. 5 69. (a) v* (b) 1.2

0 1 <0.47 s

71. N > 15 73. N < 29, N < 219 75. (a) x > 100

EXERCISES 2.7 ■ PAGE 149 1. (a) f sxd 2 f s3d x 2 3 (b) lim x l 3 f sxd 2 f s3d x 2 3 3. (a) 1 (b) y −x 2 1 (c) 1

2

_4 _4

A70 APPENDIX H Answers to Odd-Numbered Exercises

5. y −7x 2 17 7. y −25x 1 6 9. (a) 8a 2 6a 2 (b) y −2x 1 3, y −28x 1 19 (c) 10

_3 4 _2

11. (a) 2.5 s (b) 24.5 mys 13. 22ya3 mys; 22 mys; 21 4 mys; 2 2 27 mys 15. (a) Right: 0 , t , 1 and 4 , t , 6; left: 2 , t , 3; standing still: 1 , t , 2 and 3 , t , 4

(b)

t (seconds) v (m/s)

0 1 1

17. t9s0d, 0, t9s4d, t9s2d, t9s22d 19. 2 | 5 21. 5 | 9 23. 4a 2 5

25. 2 2a sa 2 1 1d2 27. y −21 2x 1 3 29. y −3x 2 1

31. (a) 23 | 5; y −23 | 5 x 1 16 | 5 (b) 4

_2 6 _1

33. f s2d −3; f 9s2d −4 35. 32 mys; 32 mys 37. Temperature (in °C)

0 Time (in hours) 1 3 2 22 Greater (in magnitude)

39. y

x 1

1 41. y

0 1 _2 | 5 | x x=_5 (5, 3)

43. f sxd −sx , a −9 45. f sxd −x 6, a −2 47. f sxd −tan x, a −y4 49. (a) (i) $20.25yunit (ii) $20.05yunit (b) $20yunit 51. (a) The rate at which the cost is changing per ounce of gold produced; dollars per ounce (b) When the 22nd kilogram of gold is produced, the cost of production is $17ykg (c) Decrease in the short term; increase in the long term 53. (a) The rate at which the oxygen solubility changes with respect to the water temperature; smgyLdy°C (b) S9s16d < 20.25; as the temperature increases past 16°C, the oxygen solubility is decreasing at a rate of 0.25 smgyLdy°C. 55. (a) In sgydLdyh: (i) 20.015 (ii) 20.012 (iii) 20.012 (iv) 20.011 (b) 20.012 sgydLdyh; After 2 hours, the BAC is decreasing at a rate of 0.012 sgydLdyh. 57. Does not exist 59. (a) 4

_4 2π _2π Slope appears to be 1.

(b) 0.25

_0.25 0.4 _0.4 Yes

(c) 0.005

_0.005 0.008 _0.008 Yes; 0

APPENDIX H Answers to Odd-Numbered Exercises A71

EXERCISES 2.8 ■ PAGE 161 1. (a) 0.5 (b) 0 (c) 21 (d) 21.5 (e) 21 (f ) 0 (g) 1 (h) 1

0 1

1 | 2 | 3 | 4 | 5 | 6 | 7

_1 y

x fª

3. (a) II (b) IV (c) I (d) III 5.

x y

0 fª

7.

x y

0 fª

9.

x y

fª 0

11.

x y 0 fª

13. (a) The instantaneous rate of change of percentage of full capacity with respect to elapsed time in hours (b)

0 | 2 | 4 | 6 | 8 | 10 | 12 20 40 y

t y=Cª(t) The rate of change of percentage of full capacity is decreasing and approaching 0. 15. y

0 t 2 10

_10 4 6 8 | 10 | 12 y=fª(t) When t 5.25

17. y

x 1 1

0 f, fª f 9sxd −e x

19. (a) 0, 1, 2, 4 (b) 21, 22, 24 (c) f 9sxd −2x 21. f 9sxd −3 , R, R 23. f 9std −5t 1 6, R, R 25. A9s pd −12p2 1 3, R, R 27. f 9sxd −2 2x sx2 2 4d2, s2`, 22d ø s22, 2d ø s2, `d, s2`, 22d ø s22, 2d ø s2, `d

29. t9sud −2 5 s4u 2 1d2, (2`, 1 | 4) ø (1 | 4, `), (2`, 1 | 4) ø (1 | 4, `)

31. f 9sxd −2 1 2s1 1 xd3y2, s21, `d, s21, `d 33. (a) (b), (d) y

0 x _3 1 f y

0 x 1 _3 1 fª

(c) f 9sxd − 1 2sx 1 3 , f23, `d, s23, `d

35. (a) f 9sxd −4x 3 1 2 37. t | 14 | 21 | 28 | 35 | 42 | 49 H9std | 0.57 | 0.43 | 0.33 | 0.29 | 0.14 | 0.5

y

0 t y=Hª(t)

7 | 14 | 21 | 28 | 35 | 42 | 49 0.5 1

A72 APPENDIX H Answers to Odd-Numbered Exercises

39. (a) The rate at which the percentage of electrical power produced by solar panels is changing, in percentage points per year. (b) On January 1, 2022, the percentage of electrical power produced by solar panels was increasing at a rate of 3.5 percentage points per year. 41. 24 scornerd; 0 sdiscontinuityd 43. 1 snot definedd; 5 svertical tangentd 45. 2

_1 _2 1 Differentiable at 21; not differentiable at 0

47. f 0s1d 49. a −f, b −f 9, c −f 0 51. a −acceleration, b −velocity, c −position 53. 6x 1 2; 6 7

_1 4 fª f· f

_4

55. 3

6 4

7 f

fª f·

fªªª f 9sxd −4x 2 3x 2, f 0sxd −4 2 6x, f 999sxd −26, f s4dsxd −0

57. (a) 1 3a22y3 59. f 9sxd −H 21 1 if x , 6 if x . 6

x y

0 6 1

_1 y=fª(x)

or f 9sxd − x 2 6 | x 2 6|

61. (a)

x 0 y (b) All x (c) f 9sxd −2| x| 65. (a) 21, 1 (b)

x y x=5

4 0 y=ƒ

(c) 0, 5 (d) 0, 4, 5 67. (a)

0 3 | 8 10 | 15 | 19 s

t (b)

0 3 | 8 10 | 15 | 19 y=ds/dt y

t

# CHAPTER 2 REVIEW  ■  PAGE 167

True-False Quiz 1. False 3. True 5. True 7. False 9. True 11. False 13. False 15. False 17. True 19. False 21. True 23. True 25. False

Exercises 1. (a) (i) 3 (ii) 0 (iii) Does not exist (iv) 2 (v) ` (vi) 2` (vii) 4 (viii) 21 (b) y −4, y −21 (c) x −0, x −2 (d) 23, 0, 2, 4 3. 1 5. 3 2 7. 3 9. ` 11. 5 7 13. 1 2 15. 2` 17. 2 19. y2 21. x −0, y −0 23. 1 29. (a) (i) 3 (ii) 0 (iii) Does not exist (iv) 0 (v) 0 (vi) 0 (b) At 0 and 3 (c)

x 0 y 3

3 31. R 35. (a) 28 (b) y −28x 1 17 37. (a) (i) 3 mys (ii) 2.75 mys (iii) 2.625 mys (iv) 2.525 mys (b) 2.5 mys 39. (a) 10 (b) y −10x 2 16 (c)

4 – 4

–12 12

41. (a) The rate at which the cost changes with respect to the interest rate; dollarsy(percent per year) (b) As the interest rate increases past 10%, the cost is increasing at a rate of $1200y(percent per year). (c) Always positive

APPENDIX H Answers to Odd-Numbered Exercises A73

43.

x y

0 fª

45. f 9sxd −24yx 3, s2`, 0d ø s0, `d 47. (a) f 9sxd −2 5 2 s3 2 5xd21y2 (b) (2`, 3 5g, (2`, 3 5) (c) 6

1 _3

_6 f

fª

49. 24 (discontinuity), 21 (corner), 2 (discontinuity), 5 (vertical tangent) 51. y

0 | 1 | x 1

53. The rate at which the number of US $20 bills in circulation is changing with respect to time; 0.28 billion bills per year 55. 0

PROBLEMS PLUS ■ PAGE 171 1. 2 3 3. 24 5. (a) Does not exist (b) 1 7. (a) s2`, 0d ø f1, `d, s0, 2d (b) 1 9. 3 4 11. (b) Yes (c) Yes; no 13. (a) 0 (b) 1 (c) f 9sxd −x 2 1 1

# CHAPTER 3

EXERCISES 3.1 ■ PAGE 181

1. (a) e is the number such that lim h l 0 e h 2 1 h −1.

(b) 0.99, 1.03; 2.7 , e , 2.8 3. t9sxd −4 5. f 9sxd −75x 74 2 1 7. f 9std −22e t 9. W9svd −25.4v24 11. f 9sxd −3 2 x 1y2 2 3x24 13. s9std −2 1 t 2 2 2 t 3 15. y9 −2 1 1/(2sx ) 17. t9sxd −21 2 x23y2 1 1 4 x23y4 19. f 9sxd −4x 3 1 9x 2 21. y9 −3e x 2 4 3x24y3 23. f 9sxd −3 1 2x 25. G9srd −3 2r21y2 1 3 2r1y2 27. j9sxd −2.4x 1.4 29. F9szd −2 2A z 3 2 B z 2 31. D9std −2 3 64t 4 2 1 4t 2 33. P9swd −3sw 2 1 2 w 21y2 2 2w23y2 35. dyydx −2tx 1 t 3; dyydt −x 2 1 3t 2x 37. y −4x 2 1 39. y −1 2x 1 2 41. Tangent: y −2x 1 2; normal: y −21 2x 1 2 43. y −3x 2 1 45. f 9sxd −4x 3 2 6x 2 1 2x 47. (a) 50

10 3 5 f

(c) 4x 3 2 9x 2 2 12x 1 7 100

40 3 5 fª

49. f 9sxd −0.005x 4 2 0.06x 2, f 99sxd −0.02x 3 2 0.12x 51. f 9sxd −2 2 15 | 4 x21y4, f 99sxd −15 | 16 x25y4 53. (a) vstd −3t 2 2 3, astd −6t (b) 12 mys2 (c) as1d −6 mys2 55. 4.198; at 12 years, the length of the fish is increasing at a rate of 4.198 cmyyear 57. (a) V −5.3yP (b) 20.00212; instantaneous rate of change of the volume with respect to the pressure at 258C; m3ykPa 59. s23, 37d, s1, 5d 63. y −3x 2 3, y −3x 2 7 65. y −22x 1 3 67. s62, 4d 71. Psxd −x 2 2 x 1 3 73. y −3 | 16 x 3 2 9 | 4 x 1 3 75. No

x (1, 2) y=ƒ 0 y

x 0 y 2 1

1 y=fª(x)

77. (a) Not differentiable at 3 or 23 f 9sxd −H 2x 22x if | x| . 3 if | x| , 3 (b)

3 | 3 | x 0 y ƒ

3 | 0 | 3 | x 9 y ƒ

79. y −2x 2 2 x 81. a −21 2, b −2 83. 21 3 85. m −4, b −24 87. 1000 89. (0, 21 4) 91. 3; 1

A74 APPENDIX H Answers to Odd-Numbered Exercises

EXERCISES 3.2 ■ PAGE 189 1. 1 2 2x 1 6x 2 2 8x 3 3. y9 −24x 2 1 40x 1 6 5. y9 −e xsx 3 1 3x 2d 7. f 9sxd −e xs3x 2 1 x 2 5d 9. y9 −1 2 x e x 11. t9std − 217 s5t 1 1d2

13. f 9std − 210t 3 2 5 st 3 2 t 2 1d2 15. y9 −3 2 2ss 2s 5y2 17. J9sud −2S u 2 1 2 | 1 | u 3 1 3 u 4D 19. H9sud −2u 2 1 21. V9std −3t 1 2e t 1 4te t 2st 23. y9 −e p(1 1 3 2sp 1 p 1 psp ) 25. f9std − 22t 2 3 3t 2y3st 2 3d2 27. f 9sxd −xe xsx 3 1 2e xd sx 2 1 e xd2

29. f 9sxd − 2cx sx 2 1 cd2 31. e xsx 2 1 2xd; e xsx 2 1 4x 1 2d 33. 2x 2 2 1 sx 2 2 1d2; 2x 3 1 6x sx 2 2 1d3 35. y −3 4x 2 1 4

37. y −21 | 3x 1 5 | 6; y −3x 2 5 2 39. (a) y −1 | 2 x 1 1 | (b)

(_1, 0.5) 1.5

0.5 4 4

41. (a) e xsx 3 1 3x 2 2 x 2 1d (b) 2

fª

f

_2 2 10

43. 1 4 45. (a) 216 (b) 2 20 9 (c) 20 47. 7 49. y −22x 1 18 51. (a) 3 (b) 2 7 12 53. (a) y9 −xt9sxd 1 tsxd (b) y9 −tsxd 2 xt9sxd ftsxdg 2 (c) y9 −xt9sxd 2 tsxd x 2 55. Two, (22 6 s3, 1 2(1 7 s3)) 57. 1 59. $359.6 millionyyear 61. 0.0021 s0.015 1 [S]d2; the rate of change of the rate of an enzymatic reaction with respect to the concentration of a substrate S. 63. (c) 3e3x 65. f 9sxd −sx 2 1 2xde x, f 99sxd −sx 2 1 4x 1 2de x, f -sxd −sx 2 1 6x 1 6de x, f s4dsxd −sx 2 1 8x 1 12de x, f s5dsxd −sx 2 1 10x 1 20de x; f sndsxd −fx 2 1 2nx 1 nsn 2 1dge x

EXERCISES 3.3 ■ PAGE 197 1. f 9sxd −3 cos x 1 2 sin x 3. y9 −2x 2 csc2x 5. h9s d − s cos 1 2 sin d 7. y9 −sec ssec2 1 tan2 d 9. f 9s d − cos 2 cos2 1 sin 1 sin2 11. H9std −22 sin t cos t 13. f 9s d − 1 1 1 cos 15. y9 −2 2 tan x 1 x sec2x s2 2 tan xd2 17. f 9swd −2 sec w tan w s1 2 sec wd2 19. y9 −st 2 1 tdcos t 1 sin t s1 1 td2 21. f 9s d −1 2 sin 2 1 cos 2 27. y −x 1 1 29. y −2x 1 1 31. (a) y −2x (b)

π 0 3π 2

” , π’ π 2

33. (a) sec x tan x 2 1 35. cos 2 sin 2 ; 2 2 sin 2 2 cos 1 2 sin 3 37. (a) f 9sxd −s1 1 tan xdysec x (b) f 9sxd −cos x 1 sin x 39. s2n 1 1d 6 1 3, n an integer 41. (a) vstd −8 cos t, astd −28 sin t (b) 4s3 | , 24, 24s3 | ; to the left 43. 3 myrad 45. 5 3 47. 3 49. 0 51. 2 53. 23 | 4 55. 1 | 2 57. 21 | 4 59. 2s2 61. 2cos x 63. A −2 3 10, B −2 1 10

65. (a) sec2x − 1 cos2x (b) sec x tan x −sin x cos2x (c) cos x 2 sin x −cot x 2 1 csc x 67. 1

EXERCISES 3.4 ■ PAGE 206

1. dy/dx −212x 3s5 2 x 4d2 3. dy/dx −2sin x cosscos xd 5. dy/dx −esx 2sx 7. f 9sxd −10xs2x 3 2 5x 2 1 4d4s3x 2 5d 9. f 9sxd − 5 2s5x 1 1 11. t9std − 24 s2t 1 1d3 13. f 9s d −22 sin s 2d 15. t9sxd −e x22xs2x 2 1d

APPENDIX H Answers to Odd-Numbered Exercises A75

17. y9 −xe23xs2 2 3xd 19. f 9std −e atsb cos bt 1 a sin btd 21. F9sxd −4s4x 1 5d2sx 2 2 2x 1 5d3s11x 2 2 4x 1 5d 23. y9 − 1 2sx sx 1 1d3/2 25. y9 −ssec2 d e tan 27. g9sud −48u 2su 3 2 1d7 su 3 1 1d9 29. r9std −sln 10d10 2st st 31. H9srd −2sr 2 2 1d2sr 2 1 3r 1 5d s2r 1 1d6 33. F9std −e t sin 2ts2t cos 2t 1 sin 2td 35. G9sxd −2Csln 4d 4C/x x 2 37. f 9sxd − 2x sin x sins1 2 x 2d 1 cos x coss1 2 x 2d 39. F9std −t sec2s1 1 t 2 s1 1 t 2 41. y9 −4x sinsx 2 1 1d cossx 2 1 1d

43. t9sxd − e x s1 1 e xd2 cosS e x 1 1 e xD 45. f 9std −2sec2ssecscos tdd secscos td tanscos td sin t 47. f 9sxd −4x sinsx 2d cossx 2desin2sx2d 49. y9 −28x sln 3d sinsx 2d 3cossx2ds3cossx2d 2 1d3 51. y9 −2 cosstan xd sec2sxd sinssinstan xd 2ssinstan xd 53. y9 −23 cos 3 sinssin 3 d; y99 −29 cos2s3 d cosssin 3 d 1 9ssin 3 d sinssin 3 d 55. y9 − 2sin x 2scos x ; y0 −2 1 1 cos2x 4scos x23y2 57. y −sln 2dx 1 1 59. y −2x 1 61. (a) y −1 | 2 x 1 1 (b) | 3

_1.5 _3 3 (0, 1)

63. (a) f 9sxd −2 2 2x 2 s2 2 x 2 65. ssy2d 1 2n, 3d, ss3y2d 1 2n, 21d, n an integer 67. 24 69. (a) 30 (b) 36 71. (a) 1 4 (b) 22 (c) 21 2 73. 21 6s2 75. (a) F9sxd −e x f 9se xd (b) G9sxd −e f sxd f 9sxd 77. 120 79. 96 83. 2250 cos 2x 85. vstd −5 2 coss10td cmys 87. (a) dB | dt −7 | 54 cos 2t 5.4 (b) 0.16 89. vstd −2e21.5t s2 cos 2t 2 1.5 sin 2td 2

1 s 15

7 √

91. (a) 0.00075 sgydLdymin (b) 0.00030 sgydLdymin 93. dvydt is the rate of change of velocity with respect to time; dvyds is the rate of change of velocity with respect to displacement

EXERCISES 3.5 ■ PAGE 214 1. (a) y9 −10x 3y 2 (b) y −s 3 5x 2 2 7 , y9 − 10x 3s5x 2 2 7d2y3 3. (a) y9 −2sy ysx (b) y −(1 2 sx ) 2, y9 −1 2 1ysx 5. y9 −2y 2 x y 2 2x 7. y9 −22xs2x 2 1 y 2d ys2x 2 1 3yd

9. y9 − xsx 1 2yd 2x 2y 1 4xy 2 1 2y 3 1 x 2 11. y9 −2 2 cos x 3 2 sin y 13. y9 −2 cos sx 1 yd 1 sin x cos sx 1 yd 1 sin y 15. y9 −2x 1 y sin x cos x 2 2y 17. y9 −2 2e y 1 ye x 2xe y 1 e x 19. y9 −1 2 8x 3sx 1 y 8y 3sx 1 y 2 1 21. y9 −ysy 2 e xyyd y 2 2 xe xyy 23. 216 13 25. x9 −22x4y 1 x3 2 6xy2 4x3y2 2 3x 2y 1 2y3 27. y −x

29. y − 1 s3 x 1 4 31. y −3 | 4x 2 1 | 2 33. y −x 1 1 | 2

35. y −2 9 13 x 1 40 13 37. (a) y −9 | 2 x 2 5 | 2 (b) | 5

2 _2

_2 (1, 2)

39. 21ys4y 3d 41. cos2y cos x 1 sin2x sin y cos3y 43. 1ye 2

A76 APPENDIX H Answers to Odd-Numbered Exercises

45. (a) 4

5 _2

_3 Eight; x < 0.42, 1.58

(b) y −2x 1 1; y −1 | 3 x 1 2 (c) 1 7 1 | 3s3 47. (65 | 4s3 | , 65 4) 49. sx0 xya 2d 2 sy0yyb 2d −1 53.

x y 55.

x y

59. (a) V 3snb 2 Vd PV 3 2 n2aV 1 2n3ab (b) 24.04 Lyatm 61. (6s3 , 0) 63. s21, 21d, s1, 1d

65. y9 − y x 1 2y 3 ; y9 − 1 3y 2 1 1 67. 2 units

EXERCISES 3.6 ■ PAGE 224 1. The differentiation formula is simplest.

3. f 9sxd − 2x 1 3 x 2 1 3x 1 5 5. f 9sxd −cossln xd x 7. f 9sxd −21 x 9. t9sxd −1 x 2 2 11. F9std −ln t Sln t cos t 1 2 sin t t D 13. y9 − 2x 1 3 sx 2 1 3xd ln 8 15. F9ssd − 1 s ln s 17. T9szd −2zS 1 z ln 2 1 ln zD 19. y9 −210x 4 3 2 2x 5

21. y9 − 2x 1 1 x 23. h9sxd −e x 2s2x 2 1 1d 25. y9 −a x 2 ln b 29. y9 −s2 1 ln xdy(2sx | ); y0 −2ln xy(4xsx | ) 31. y9 −tan x; y0 −sec2x 33. f 9sxd −2x 2 1 2 sx 2 1d lnsx 2 1d sx 2 1df1 2 lnsx 2 1dg 2 ;

s1, 1 1 ed ø s1 1 e, `d 35. f 9sxd −2sx 2 1d xsx 2 2d ; s2`, 0d ø s2, `d 37. 2 39. y −3x 2 9 41. cos x 1 1yx 43. 7 45. y9 −sx 2 1 2d2sx 4 1 4d4S 4x x 2 1 2 1 16x 3 x 4 1 4D 47. y9 −Î x 2 1 x 4 1 1 S 1 2x 2 2 2 2x 3 x 4 1 1D 49. y9 −x xs1 1 ln xd 51. y9 −x sin xS sin x x 1 ln x cos xD 53. y9 −scos xdxs2x tan x 1 ln cos xd 55. y9 −s2x ln xdln x x 57. y9 − 2x x 2 1 y 2 2 2y 59. f sndsxd −s21dn21sn 2 1d! sx 2 1dn 63. f 9sxd − 5 s1 2 25x 2 65. y9 − 1 2xsx 2 1 67. y9 −2 tan21x 1 1 x 2 69. h9sxd −arcsin x x 1 ln x s1 2 x 2 71. f 9szd −2zearcsinsz2d s1 2 z 4 73. h9std −0 75. y9 −sin21x 77. y9 − a x 2 1 a 2 1 a x 2 2 a 2 79. 1 2 x arcsin x s1 2 x 2 85. 1 2

EXERCISES 3.7 ■ PAGE 235 1. (a) 3t 2 2 18t 1 24 (b) 9 mys (c) t −2, 4 (d) 0 < t , 2, t . 4 (e) 44 m (f)

t=0 s=0 t=2 s=20 t=4 s=16

s t=6 s=36

(g) 6t 2 18; 212 mys2 (h)

a √ s 40

0 6

_20 (i) Speeding up when 2 , t , 3 and t . 4; slowing down when 0 < t , 2 and 3 , t , 4

3. (a) (y2) cos(ty2) (b) 0 mys (c) t −2n 1 1, n a nonnegative integer (d) 0 , t , 1, 3 , t , 5, 7 , t , 9, and so on (e) 6 m (f)

s t=0 s=0 t=6 s=0

t=1 s=1 t=5 s=1 t=3 s=_1 (g) (2 2 y4) sin(ty2); 2 2 y4 mys 2

APPENDIX H Answers to Odd-Numbered Exercises A77

(h) 3

0 6

_3 s √

a

(i) Speeding up when 1 , t , 2, 3 , t , 4, and 5 , t , 6; slowing down when 0 , t , 1, 2 , t , 3, and 4 , t , 5 5. (a) Speeding up when 0 , t , 1 and 2 , t , 3; slowing down when 1 , t , 2 (b) Speeding up when 1 , t , 2 and 3 , t , 4; slowing down when 0 , t , 1 and 2 , t , 3 7. Traveling forward when 0 , t , 5; traveling backward when 7 , t , 8; not moving 9. (a) 4.9 mys; 214.7 mys (b) After 2.5 s (c) 32 5 8 m (d) <5.08 s (e) <225.3 mys 11. (a) 7.56 mys (b) 6.24 mys; 26.24 mys 13. (a) 30 mm2ymm; the rate at which the area is increasing with respect to side length as x reaches 15 mm (b) DA < 2x Dx 15. (a) (i) 5 (ii) 4.5 (iii) 4.1 (b) 4 (c) DA < 2r Dr 17. (a) 160 cm2ycm (b) 320 cm2ycm (c) 480 cm2ycm The rate increases as the radius increases. 19. (a) 6 kgym (b) 12 kgym (c) 18 kgym At the right end; at the left end 21. (a) 4.75 A (b) 5 A; t −2 3 s 25. (a) dVydP −2CyP 2 (b) At the beginning 27. 400s3td; <6850 bacteriayh 29. (a) 16 millionyyear; 78.5 millionyyear (b) Pstd −at 3 1 bt 2 1 ct 1 d, where a < 20.0002849, b < 0.5224331, c < 26.395641, d < 1720.586 (c) P9std −3at 2 1 2bt 1 c (d) 14.16 millionyyear (smaller); 71.72 millionyyear (smaller) (e) f 9std −(1.43653 3 109) (1.01395) t ln 1.01395 (f) 26.25 millionyyear (larger); 60.28 millionyyear (smaller) (g) P9s85d < 76.24 millionyyear, f 9s85d −64.61 millionyyear 31. (a) 0.926 cmys; 0.694 cmys; 0 (b) 0; 292.6 scmysdycm; 2185.2 scmysdycm (c) At the center; at the edge 33. (a) C9sxd −3 1 0.02x 1 0.0006x 2 (b) $11ypair; the rate at which the cost is changing as the 100th pair of jeans is being produced; the cost of the 101st pair (c) $11.07 35. (a) fxp9sxd 2 psxdgyx 2; the average productivity increases as new workers are added. 37. dt dc − 3s9c2 2 8c 1 9c 2 4 s9c 2 2 8c (3c 1 s9c 2 2 8c ) ; the rate of change

of duration of dialysis required with respect to the initial urea concentration 39. 20.2436 Kymin 41. (a) 0 and 0 (b) C −0 (c) s0, 0d, s500, 50d; it is possible for the species to coexist. 43. (a) 1 D ln 2; decreases

(b) 2 1 W ln 2; difficulty decreases with increasing width; increases

EXERCISES 3.8 ■ PAGE 245 1. About 8.7 million 3. (a) 50e1.9803t (b) 19,014 (c) 37,653 cellsyh (d) 4.30 h 5. (a) 1508 million, 1871 million (b) 2161 million (c) 3972 million; wars in the first half of century, increased life expectancy in second half 7. (a) Ce20.0005t (b) 22000 ln 0.9 < 211 s 9. (a) 100 3 22ty30 mg (b) < 9.92 mg (c) <199.3 years 11. <2500 years 13. Yes; 12.5 billion years 15. (a) <588C (b) < 89 min 17. (a) 13.3°C (b) <67.74 min 19. (a) <64.5 kPa (b) <39.9 kPa 21. (a) (i) $4362.47 (ii) $4364.11 (iii) $4365.49 (iv) $4365.70 (v) $4365.76 (vi) $4365.77 (b) dAydt −0.0175A, As0d −4000

EXERCISES 3.9 ■ PAGE 251 1. (a) dVydt −3x 2 dxydt (b) 2700 cm3ys 3. 48 cm2ys 5. 128 cm2ymin 7. 3ys25d mymin 9. (a) 23 | 8 (b) 8 | 3 11. 23.41 Nys 13. (a) The plane’s altitude is 2 km and its speed is 800 kmyh. (b) The rate at which the distance from the plane to the station is increasing when the plane is 3 km from the station (c)

y x 2 (d) y 2 −x 2 1 4 (e) 800y3s5 kmyh

15. (a) The height of the pole (6 m), the height of the man (2 m), and the speed of the man s1.5 mysd (b) The rate at which the tip of the man’s shadow is moving when he is 10 m from the pole (c)

y x 6 2 (d) 6 2 −x 1 y y (e) 9 4 mys

17. 78 kmyh 19. 8064ys8,334,400 < 2.79 mys 21. 21.6 cmymin 23. 9.8 mys 25. s10,000 1 800,000y9d < 2.89 3 105 cm3ymin 27. 10 3 cmymin 29. 4ys3d < 0.42 mymin 31. 150s3 cm2ymin 33. 20.3 mys 35. 21 2 radys 37. 80 cm3ymin 39. 107 810 < 0.132 Vys 41. 87.2 kmyh 43. s7 y21 < 0.396 mymin 45. (a) 120 msys (b) < 0.107 radys

A78 APPENDIX H Answers to Odd-Numbered Exercises

47. 10 9 kmymin 49. 1650ys31 < 296 kmyh 51. 7 4s15 < 6.78 mys

EXERCISES 3.10 ■ PAGE 258 1. Lsxd −16x 1 23 3. Lsxd −1 12x 1 4 3 5. s1 2 x < 1 2 1 | 2 x; | 3

3 _3

_1 (0, 1)

(1, 0) y=œ„„„„ 1-x y=1- x 1 2 s0.9 < 0.95, s0.99 < 0.995

7. 20.731 , x , 0.731 9. 20.368 , x , 0.677

11. dy −5e5xdx 13. dy − 21 s1 1 3ud2 du

15. dy − 3 2 2x sx 2 2 3xd2 dx 17. dy −cot d 19. (a) dy −1 10 e xy10 dx (b) 0.01 21. (a) dy − x s3 1 x 2 dx (b) 20.05 23. Dy −1.25, dy −1 y

0 | 3 | x

_3 y=x@-4x

dy Îy dx=Îx

25. Dy < 0.34, dy −0.4 y

0 1 | 2 | 3 | x 1 dy Îy

dx=Îx

y=œ„„„„„ x-2

27. Dy < 0.1655, dy −0.15; Dy < 0.0306, dy −0.03; yes 29. Dy < 20.012539, dy −20.0125; Dy < 20.002502, dy −20.0025; yes 31. 15.968 33. 10.003 35. 1.1 41. (a) 270 cm3, 0.01, 1% (b) 36 cm2, 0.006, 0.6% 43. (a) 84y < 27 cm2; 1 84 < 0.012 −1.2% (b) 1764y 2 < 179 cm3; 1 56 < 0.018 −1.8% 45. (a) 2rh Dr (b) sDrd2h 51. (a) 4.8, 5.2 (b) Too large EXERCISES 3.11 ■ PAGE 266 1. (a) 0 (b) 1 3. (a) 13 5 (b) 1 2se 5 1 e25d < 74.20995 5. (a) 1 (b) 0 7. 13 2 e x 2 3 2e2x 9. x 2 2 1 2x 25. sech x −3 | 5, sinh x −4 | 3, csch x −3 | 4, tanh x −4 | 5, coth x −5 | 4 27. (a) 1 (b) 21 (c) ` (d) 2` (e) 0 (f) 1 (g) ` (h) 2` (i) 0 (j) 1 2 35. f 9sxd −3 sinh 3x 37. h9sxd −2x coshsx 2d 39. G9std −t 2 1 1 2t 2 41. f 9sxd −sech2sx 2sx 43. y9 −sech3x 2 sech x tanh2x 45. t9std −coth st 2 1 1 2 t 2 st 2 1 1 csch2st 2 1 1

47. f 9sxd − 22 s1 1 4x 2 49. y9 − sec

51. G9sud − 1 s1 1 u 2 53. y9 −sinh21sxy3d 59. (a) 0.3572 (b) 70.34° 61. (a) 1176 N; 164.50 m (b) 120 m; 164.13 m 63. (b) y −2 sinh 3x 2 4 cosh 3x 65. (ln (1 1 s2 | ), s2 | )

# CHAPTER 3 REVIEW  ■  PAGE 269

True-False Quiz 1. True 3. True 5. False 7. False 9. True 11. True 13. True 15. True

Exercises 1. 4x 7sx 1 1d3s3x 1 2d 3. 3 2 sx 2 1 2sx 2 1 sx 3 5. xsx cos x 1 2 sin xd 7. 8t 3 st 4 1 1d2 9. 1 1 ln x x ln x 11. cossx 2 sx sin sx 2sx 13. 2 e1yxs1 1 2xd x 4 15. 2xy 2 cos y 1 2 x sin y 2 x 2

17. 1 2sarctan x s1 1 x 2d 19. 1 2 t 2 s1 1 t 2d2 sec2S t 1 1 t 2D 21. 3x ln xsln 3ds1 1 ln xd 23. 2sx 2 1d22 25. 2x 2 y cossxyd x cossxyd 1 1 27. 2 s1 1 2xd ln 5

29. cot x 2 sin x cos x 31. 4x 1 1 16x 2 1 tan21s4xd 33. 5 sec 5x 35. 26x csc2 s3x2 1 5d 37. cos(tan s1 1 x 3 )(sec2s1 1 x 3 ) 3x 2 2s1 1 x 3 39. 25 x 2 1 1 41. tan21x 43. 2 cos tanssin d sec2ssin d 45. s2 2 xd4s3x 2 2 55x 2 52d 2sx 1 1sx 1 3d8 47. 2x 2 coshsx 2d 1 sinhsx 2d

APPENDIX H Answers to Odd-Numbered Exercises A79

49. 3 tanh 3x 51. cosh x ssinh2x 2 1 53. 23 sin(estan 3x )estan 3x sec2s3xd 2stan 3x 55. 2 4 27

57. 25x 4yy 11 61. y −2s3 x 1 1 2 s3 y3 63. y −2x 1 1 65. y −2x 1 2; y −x 1 2 67. (a) 10 2 3x 2s5 2 x (b) y −7 | 4 x 1 1 | 4, y −2x 1 8

(c) (4, 4) 10

_10 _10 10 (1, 2)

ƒ

69. (y4, s2 | ), (5y4, 2s2 | ) 73. (a) 4 (b) 6 (c) 7 9 (d) 12 75. x 2t9sxd 1 2xtsxd 77. 2tsxdt9sxd 79. t9se xde x 81. t9sxdytsxd 83. f9sxdftsxdg 2 1 t9sxd f fsxdg 2 f f sxd 1 tsxdg 2 85. f9stssin 4xddt9ssin 4xdscos 4xds4d 87. s23, 0d 89. y −22 3 x 2 1 14 3 x 91. vstd −2Ae2ctf sins t 1 d 1 c coss t 1 dg, astd −Ae2ctfsc 2 2 2d coss t 1 d 1 2c sins t 1 dg 93. (a) vstd −3t 2 2 12; astd −6t (b) t . 2; 0 < t , 2 (c) 23 (d) 20

0 3

15 a √

position t y

(e) t . 2; 0 , t , 2 95. 4 kgym 97. (a) 200s3.24dt (b) <22,040 (c) 25,910 cellsyh (d) sln 50dysln 3.24d < 3.33 h 99. (a) C0e2kt (b) <100 h 101. 4 3 cm2ymin 103. 117ys666 < 4.53 mys 105. 400 myh 107. (a) Lsxd −1 1 x; s 3 1 1 3x | < 1 1 x; s | 3 1.03 < 1.01 (b) 20.235 , x , 0.401 109. 12 1 3 2 < 16.7 cm2 111. F d dx s 4 x G x−16 −1 32 113. 1 | 4 115. 1 | 8x 2

PROBLEMS PLUS ■ PAGE 275 1. (6s3y2, 1 4) 5. 3s2 11. (0, 5 4) 13. 3 lines; s0, 2d, (4 | 3s2 , 2 | 3) and (2 | 3s2 , 10 | 3 ), (24 | 3s2 , 2 | 3) and (22 | 3s2 , 10 | 3 ) 15. (a) 4s3 ys11 radys (b) 40(cos 1 s8 1 cos2 ) cm (c) 2480 sin (1 1 scos yds8 1 cos2 ) cmys 19. xT [ s3, `d, yT [ s2, `d, xN [ (0, 5 3), yN [ (25 2, 0) 21. (b) (i) 538 (or 127°d (ii) 638 (or 117°) 23. R approaches the midpoint of the radius AO. 25. 2sin a 27. 2se 31. s1, 22d, s21, 0d 33. s29 | y58 35. 2 1 375 | 128 < 11.204 cm3ymin

# CHAPTER 4

EXERCISES 4.1 ■ PAGE 286 Abbreviations: abs, absolute; loc, local; max, maximum; min, minimum 1. Abs min: smallest function value on the entire domain of the function; loc min at c: smallest function value when x is near c 3. Abs max at s, abs min at r, loc max at c, loc min at b and r, neither a max nor a min at a and d 5. Abs max fs4d −5, loc max fs4d −5 and fs6d −4, loc min fs2d −2 and f s1d −fs5d −3 7. y

0 | 1 | 2 | 3 | 4 | 5 | x 3 2 1 9. y

0 | 1 | 2 | 3 | 4 | 5 | x 1 2 3 4

11. (a) y

0 | 1 | x _1 2 1

3 (b) y

0 | 1 | x _1 2 1

3

(c) y

0 | 1 | x _1 2 1 2

3

13. (a) y

0 | 2 | x _1 (b) y

0 x

15. Abs max f s21d −5 17. Abs max f s1d −1 19. Abs min f s0d −0 21. Abs max f sy2d −1; abs min f s2y2d −21

A80 APPENDIX H Answers to Odd-Numbered Exercises

23. Abs max f s2d −ln 2 25. Abs max f s0d −1 27. Abs min f s1d −21; loc min f s0d −0 29. 21 6 31. 24, 0, 2 33. None 35. 0, 2 37. 21, 2 39. 0, 4 | 9 41. 0, 8 | 7, 4 43. 0, 4 | 3, 4 45. n sn an integerd 47. 1yse 49. 10 51. f s2d −16, f s5d −7 53. f s21d −8, f s2d −219 55. f s22d −33, f s2d −231 57. f s0.2d −5.2, f s1d −2 59. f s4d −4 2 s | 3 4 | , f (s3 y9) −22s3 y9 61. fsy6d −3 2s3, fsy2d −0 63. fse1/2d −1ys2ed, f(1 2) −24 ln 2 65. f s1d −ln 3, f (21 | 2) −ln 3 | 4 67. fS a a 1 bD − a abb sa 1 bda1b 69. (a) 2.19, 1.81 (b) 6 25s3 5 1 2, 2 6 25s3 5 1 2 71. (a) 0.32, 0.00 (b) 3 16s3 , 0 73. 0.0177 gydL; 21.4 min 75. <3.96658C 77. About 4.1 months after Jan. 1 79. (a) r −2 | 3r0 (b) v −4 | 27kr 0 | 3 (c) √

0 r kr#¸ 4 27

r¸ 2 3 r¸

EXERCISES 4.2 ■ PAGE 295 1. 1, 5 3. (a) t is continuous on f0, 8g and differentiable on s0, 8d. (b) 2.2, 6.4 (c) 3.7, 5.5 5. No 7. Yes; 3.8 9. 1 11. 13. f is not differentiable on s21, 1d 15. 1 17. 3yln 4 19. 1; yes

0 3

4 21. f is not continous at 3 29. 16 31. No 37. No

EXERCISES 4.3 ■ PAGE 305 Abbreviations: CD, concave downward; CU, concave upward; dec, decreasing; inc, increasing; HA, horizontal asymptote; IP, inflection point; VA, vertical asymptote 1. (a) s1, 3d, s4, 6d (b) s0, 1d, s3, 4d (c) s0, 2d (d) s2, 4d, s4, 6d (e) s2, 3d 3. (a) I/D Test (b) Concavity Test (c) Find points at which the concavity changes. 5. (a) Inc on s0,1d, s3,5d; dec on s1,3d, s5,6d (b) Loc max at x −1, x −5; loc min at x −3 7. (a) 3, 5 (b) 2, 4, 6 (c) 1, 7 9. Inc on s2`,1d, s4, `d; dec on s1, 4d; loc max f s1d −6; loc min f s4d −221 11. Inc on s2, `d; dec on s2`, 2d; loc min f s2d −231 13. Inc on s2`, 4d, s6, `d; dec on s4, 5d, s5, 6d; loc max f s4d −8; loc min f s6d −12 15. Inc on s0, y4d, s5y4, 2d; dec on sy4, 5y4d; loc max fsy4d −s2 ; loc min fs5y4d −2s2 17. CU on s1, `d; CD on s2`, 1d; IP s1, 27d 19. CU on s0, y4d, s3y4, d; CD on sy4, 3y4d; IP (y4, 1 | 2 ), (3y4, 1 | 2 ) 21. CU on (2s5, s5 ); CD on (2`, 2s5 ), (s5, `); IP (6s5, ln 10) 23. (a) Inc on s21, 0d, s1, `d; dec on s2`, 21d, s0, 1d (b) Loc max f s0d −3; loc min f s61d −2 (c) CU on (2`, 2s3 | y3), (s3 | y3, `); CD on (2s3 | y3, s3 | y3); IP (6s3 | y3, 22 | 9 ) 25. (a) Inc on s1, `d; dec on s0, 1d (b) Loc min f s1d −0 (c) CU on s0, `d; No IP 27. (a) Inc on (21 | 2, `); dec on (2`, 21 | 2 ) (b) Loc min f (21 2) −2 1 2e (c) CU on s21, `d; CD on s2`, 21d; IP S21, 2 1 e2D 29. Loc max f s1d −2; loc min f s0d −1 31. s23, `d 33. (a) f has a local maximum at 2. (b) f has a horizontal tangent at 6. 35. (a) y

0 x  (b) y

0 x

37.

x y

0 | 1 | 2 | 3 | 4  39.

x y

0 2 3

5 8

41. y

0 | 2 | x 5 y=8

(2, 5)

APPENDIX H Answers to Odd-Numbered Exercises A81

43. (a) Inc on (0, 2), (4, 6), s8, `d;

x y

0 | 2 | 4 | 6 | 8 dec on (2, 4), (6, 8) (b) Loc max at x −2, 6; loc min at x −4, 8 (c) CU on (3, 6), s6, `d; CD on (0, 3) (d) 3 (e) See graph at right. 45. (a) Inc on s2`, 0d, s2, `d; y

0 x 1 2 2 4

(1, 2) dec on s0, 2d (b) Loc max f s0d −4; loc min f s2d −0 (c) CU on s1, `d; CD on s2`, 1d; IP s1, 2d (d) See graph at right.

47. (a) Inc on s22, 0d, s2, `d; dec on s2`, 22d, s0, 2d (b) Loc max f s0d −3; loc min f s62d −25 (c) CU on S2`, 2 2 s3 D, S 2 s3 , `D; CD on S2 2 s3 , 2 s3 D; IPs S6 2 s3 , 213 9D (d) y

_2 | 0 | 2 | x 5 10

_5 (0, 3)

(_2, _5) (2, _5) IP IP

49. (a) Inc on s2, `d; dec on s2`, 2d y

0 (0, 12)

(2, –4) t 2 68 27 4 3 ” | , | ’ (b) Loc min f s2d −24 (c) CU on s2`, 0d, ( 4 3, `); CD on (0, 4 | 3); IPs s0, 12d, ( 4 | 3, 68 | 27) (d) See graph at right.

51. (a) Inc on s2`, 0d, s2, `d; y

z 2 (0, 0)

(2, _320) IP dec on s0, 2d (b) Loc max f s0d −0; loc min f s2d −2320 (c) CU on (s | 5 16 | 3 , `); CD on (2`, s | 5 16 | 3 ); IP (s | 5 16 | 3 , 2320 | 3 s | 5 256 | 9 ) < s1.398, 2208.4d (d) See graph at right. 53. (a) Inc on s2`, 4d; { }

4 y

0 | 6 | x 4, 4œ„2 dec on s4, 6d (b) Loc max F s4d −4s2 (c) CD on s2`, 6d; No IP (d) See graph at right.

55. (a) Inc on s21, `d;

x y

_4 0 {2, 6Œ„2 }

(_1, _3) dec on s2`, 21d (b) Loc min Cs21d −23 (c) CU on s2`, 0d, s2, `d; CD on s0, 2d; IPs s0, 0d, (2, 6s | 3 2 | ) (d) See graph at right.

57. (a) Inc on s, 2d;

¨ (π, _1) ” , ’ y

π 3 5 4 ” , ’ 5π 3 5 4 1

_1 0 | π | 2π dec on s0, d (b) Loc min fsd −21 (c) CU on sy3, 5y3d; CD on s0, y3d, s5y3, 2d; IPs (y3, 5 | 4), (5y3, 5 | 4) (d) See graph at right. 59. (a) VA x −0; HA y −1 y

0 | 2 | 3 y=1

x (2, 5/4) (b) Inc on s0, 2d; dec on s2`, 0d, s2, `d (c) Loc max f s2d −5 4 (d) CU on s3, `d; CD on s2`, 0d, s0, 3d; IP s3, 11 9 d (e) See graph at right. 61. (a) VA x −0; HA y −1 y

0 x y=1

(1, 1/e@) (b) Inc on s2`, 0d, s0, `d (c) None (d) CU on s2`, 0d, s0, 1d; CD on s1, `d; IP s1, 1ye2d (e) See graph at right.

63. (a) HA y −0

_1 | 1 | x y

0 (b) Inc on s2`, 0d; dec on s0, `d (c) Loc max f s0d −1 (d) CU on (2`, 21ys2 ), s1ys2 , `d; CD on s21ys2 , 1ys2 d; IPs s61ys2 , e21y2d (e) See graph at right. 65. (a) VAs x −0, x −e y

0 x (1, 0) 1 (b) Dec on s0, ed | x=0 | x=e (c) None (d) CU on (0, 1); CD on s1, ed; IP (1, 0) (e) See graph at right.

A82 APPENDIX H Answers to Odd-Numbered Exercises

67. f is CU on s2`, `d for all c . 0. As c increases, the minimum point gets farther away from the origin. 69. (a) Loc and abs max f s1d −s2 , no min (b) 1 | 4(3 2 s17 | ) 71. (b) CD on s0, 0.85d, s1.57, 2.29d; CU on s0.85, 1.57d, s2.29, d; IPs s0.85, 0.74d, s1.57, 0d, s2.29, 20.74d 73. CU on s2`, 20.6d, s0.0, `d; CD on s20.6, 0.0d 75. (a) The rate of increase is initially very small, increases to a maximum at t < 8 h, then decreases toward 0 . (b) When t −8 (c) CU on s0, 8d; CD on s8, 18d (d) s8, 350d 77. If Dstd is the size of the deficit as a function of time, then at the time of the speech D9std . 0, but D0std , 0. 79. Ks3d 2 Ks2d; CD 81. 28.57 min, when the  2000

250 0 rate of increase of drug level in the bloodstream is greatest; 85.71 min, when rate of decrease is greatest

83. f sxd −1 9s2x 3 1 3x 2 2 12x 1 7d

EXERCISES 4.4 ■ PAGE 316 1. (a) Indeterminate (b) 0 (c) 0 (d) `, 2`, or does not exist (e) Indeterminate 3. (a) 2` (b) Indeterminate (c) ` 5. 9 4 7. 1 9. 6 11. 7 3 13. s2 y2 15. 2 17. 1 4 19. 0 21. 2` 23. 21 3 25. 3 27. 2 29. 1 31. 1 33. 1yln 3 35. 0 37. 0 39. ayb 41. 1 24 43. 45. 5 3 47. 0 49. 22y 51. 1 2 53. 1 2 55. 0 57. 1 59. e22 61. 1ye 63. 1 65. e 4 67. e 3 69. 0 71. e 2 73. 1 4 77. 1 79. f has an absolute minimum for c . 0. As c increases, the minimum points get farther away from the origin. 83. (a) M; the population should approach its maximum size as time increases (b) P0e kt; exponential 85. 16 | 9 a 87. 1 | 2 89. (a) One possibility: f sxd −7yx 2, tsxd −1yx 2 (b) One possibility: f sxd −7 1 s1yx 2d, tsxd −1yx 2 91. (a) 0

EXERCISES 4.5 ■ PAGE 327 Abbreviations: int, intercept; SA, slant asymptote 1. A. R B. y-int 0; x-int 23, 0 y

x (_2, 4)

(_1, 2) (0, 0) C. None D. None E. Inc on s2`, 22d, s0, `d; dec on s22, 0d F. Loc max f s22d −4; loc min f s0d −0 G. CU on s21, `d; CD on s2`, 21d; IP s21, 2d H. See graph at right. 3. A. R B. y-int 0; x-int 0, s 3 4

x y

(1, _3) 0 C. None D. None E. Inc on s1, `d; dec on s2`, 1d F. Loc min f s1d −23 G. CU on s2`, `d H. See graph at right.

5. A. R B. y-int 0; x-int 0, 4

x y

0 (4, 0) (2, _16)

(1, _27) C. None D. None E. Inc on s1, `d; dec on s2`, 1d F. Loc min f s1d −227 G. CU on s2`, 2d, s4, `d; CD on s2, 4d; IPs s2, 216d, s4, 0d H. See graph at right. 7. A. R B. y-int 0; x-int 0

x y

(0, 0) {_2, _ } 256 15 {2, } 256 15 C. About s0, 0d D. None E. Inc on s2`, `d F. None G. CU on s22, 0d, s2, `d; CD on s2`, 22d, s0, 2d; IPs s22, 2256 | 15 d, s0, 0d, s2, 256 | 15 d H. See graph at right. 9. A. s2`, 22d ø s22, `d y

0 x y=2

x=_2 B. y-int 3 2; x-int 23 2 C. None D. VA x −22, HA y −2 E. Inc on s2`, 22d, s22, `d F. None G. CU on s2`, 22d; CD on s22, `d H. See graph at right.

11. A. s2`, 1d ø s1, 2d ø s2, `d

x y

(1, 1) x=2

y=_1 0 B. y-int 0; x-int 0 C. None D. VA x −2; HA y −21 E. Inc on s2`, 1d, s1, 2d, s2, `d F. None G. CU on s2`, 1d, s1, 2d; CD on s2, `d H. See graph at right. 13. A. s2`, 22d ø s22, 2d ø s2, `d B. y-int 0; x-int 0 C. About s0, 0d D. VA x −62; HA y −0 E. Dec on s2`, 22d, s22, 2d, s2, `d y

x x=_2

x=2 (0, 0) F. No local extrema G. CU on s22, 0d, s2, `d; CD on s2`, 22d, s0, 2d; IP s0, 0d H. See graph at right.

APPENDIX H Answers to Odd-Numbered Exercises A83

15. A. R B. y-int 0; x-int 0

x y

(0, 0) y=1

1 4 ”1, ’ 1 4 ”_1, ’ C. About y-axis D. HA y −1 E. Inc on s0, `d; dec on s2`, 0d F. Loc min f s0d −0 G. CU on s21, 1d; CD on s2`, 21d, s1, `d; IPs s61, 1 4d H. See graph at right. 17. A. s2`, 0d ø s0, `d B. x-int 1 ”3, ’ 2 9 x y

0 1 ”2, ’ 1 4 C. None D. VA x −0; HA y −0 E. Inc on s0, 2d; dec on s2`, 0d, s2, `d F. Loc max f s2d −1 4 G. CU on s3, `d; CD on s2`, 0d, s0, 3d; IP s3, 2 9d H. See graph at right. 19. A. s2`, 21d ø s21, `d y

x

x=_1 y=1 (0, 0) 1 3 Œ„„„ 1/2 B. y-int 0; x-int 0 C. None D. VA x −21; HA y −1 E. Inc on s2`, 21d, s21, `d; F. None G. CU on s2`, 21d, (0, s 3 1 2 ); CD on s21, 0d, (s 3 1 2 , `); IPs s0, 0d, (s 3 1 2 , 1 3) H. See graph at right. 21. A. f0, `d B. y-int 0; x-int 0, 3

x y

(1, _2) 3 0 C. None D. None E. Inc on s1, `d; dec on s0, 1d F. Loc min f s1d −22 G. CU on s0, `d H. See graph at right.

23. A. s2`, 22g ø f1, `d y

0 _2 | 1 | x B. x-int 22, 1 C. None D. None E. Inc on s1, `d; dec on s2`, 22d F. None G. CD on s2`, 22d, s1, `d H. See graph at right. 25. A. R B. y-int 0; x-int 0

x y

(0, 0) y=_1 y=1 C. About s0, 0d D. HA y −61 E. Inc on s2`, `d F. None G. CU on s2`, 0d; CD on s0, `d; IP s0, 0d H. See graph at right. 27. A. f21, 0d ø s0, 1g B. x-int 61 C. About (0, 0) D. VA x −0

1 1 x y

0 E. Dec on s21, 0d, s0, 1d F. None G. CU on (21, 2s2y3), (0, s2y3); CD on (2s2y3, 0), (s2y3, 1); IPs (6s2y3, 61ys2 ) H. See graph at right. 29. A. R B. y-int 0; x-int 63s3 , 0 C. About s0, 0d D. None E. Inc on s2`, 21d, s1, `d; dec on s21, 1d F. Loc max f s21d −2;

x y

0 _3œ„3, 0 3œ„3, 0

1, _2 _1, 2 0, 0 loc min f s1d −22 G. CU on s0, `d; CD on s2`, 0d; IP s0, 0d H. See graph at right.

31. A. R B. y-int 21; x-int 61 y

(_1, 0) | 0 | (1, 0) | x (0, _1) C. About the y-axis D. None E. Inc on s0, `d; dec on s2`, 0d F. Loc min f s0d −21 G. CU on s21, 1d; CD on s2`, 21d, s1, `d; IPs s61, 0d H. See graph at right.

33. A. R B. y-int 0; x-int n (n an integer) C. About s0, 0d, period 2 D. None E–G answers for 0 < x < : E. Inc on s0, y2d; dec on sy2, d F. Loc max f sy2d −1 G. Let  −sin21s2y3 ; CU on s0, d, s 2 , d; CD on s, 2 d; IPs at x −0, , , 2  H.

x y

_2π | 0 | 2π 4π

35. A. s2y2, y2d B. y-int 0; x-int 0 C. About y-axis D. VA x −6y2

x y

0 x π 2 x π 2 E. Inc on s0, y2d; dec on s2y2, 0d F. Loc min f s0d −0 G. CU on s2y2, y2d H. See graph at right.

A84 APPENDIX H Answers to Odd-Numbered Exercises

37. A. f22, 2g B. y-int s3 ; x-int 24y3, 2y3, 2y3, 5y3 C. Period 2 D. None E. Inc on s22, 211y6d, s25y6, y6d, s7y6, 2d; dec on s211y6, 25y6d, sy6, 7y6d F. Loc max f s211y6d −f sy6d −2; loc min f s25y6d −f s7y6d −22 G. CU on s24y3, 2y3d, y

0 x 2

_2 _2π 2π 4π 3 π 3 π 6

2π 3

7π 6 5π 3

5π 6 11π 6 ” ,2’

” ,_2’ ” ,_2’ ” ,2’ s2y3, 5y3d; CD on s22, 24y3d, s2y3, 2y3d, s5y3, 2d; IPs s24y3, 0d, s2y3, 0d, s2y3, 0d, s5y3, 0d H. See graph at right.

39. A. All reals except s2n 1 1d (n an integer) B. y-int 0; x-int 2n C. About the origin, period 2 D. VA x −s2n 1 1d E. Inc on ss2n 2 1d, s2n 1 1dd F. None G. CU on s2n, s2n 1 1dd; CD on ss2n 2 1d, 2nd; IPs s2n, 0d H.

x y

_2π | 0 | 2π x=_3π | x=_π | x=π | x=3π

41. A. R B. y-int y4

x y y=π/2

y=0 (0, π/4)

0 C. None D. HA y −0, y −y2 E. Inc on s2`, `d F. None G. CU on s2`, 0d; CD on s0, `d; IP s0, y4d H. See graph at right. 43. A. R B. y-int 1 2 C. None

x y

0 y 1 D. HA y −0, y −1 E. Inc on R F. None G. CU on s2`, 0d; CD on s0, `d; IP s0, 1 2d H. See graph at right. 45. A. s0, `d B. None y

0 1 | 2 | 3 | 4 | x 1 2 3 4

(1, 1) 1 2 ”2, +ln 2’ C. None D. VA x −0 E. Inc on s1, `d; dec on s0, 1d F. Loc min f s1d −1 G. CU on s0, 2d; CD on s2, `d; IP (2, 1 2 1 ln 2) H. See graph at right. 47. A. R B. y-int 1 4 y

0 x y=1

”ln , ’ 4 9 1 2 C. None D. HA y −0, y −1 E. Dec on R F. None G. CU on (ln 1 2, `); CD on s2`, ln 1 | 2d; IP sln 1 | 2, 4 | 9d H. See graph at right. 49. A. All x in s2n, s2n 1 1dd (n an integer) B. x-int y2 1 2n C. Period 2 D. VA x −n E. Inc on s2n, y2 1 2nd; dec on sy2 1 2n, s2n 1 1dd F. Loc max f sy2 1 2nd −0 G. CD on s2n, s2n 1 1dd H.

x y

_4π _3π _2π | _π | π | 2π | 3π | 4π 0

51. A. s2`, 0d ø s0, `d

x (0, 0) (_1, _e) y B. None C. None D. VA x −0 E. Inc on s2`, 21d, s0, `d; dec on s21, 0d F. Loc max f s21d −2e G. CU on s0, `d; CD on s2`, 0d H. See graph at right. 53. A. R B. y-int 1 y

0 _2 | 2 | 4 | 6 | 8 | x 1 2 3 4

arctan(1/2) y=e

y=e _π/2 π/2

1 2 ” , e ’ C. None D. HA y −e6y2 E. Inc on R F. None G. CU on (2`, 1 | 2); CD on ( 1 | 2, `); IP (1 2, e arctans1y2d) H. See graph at right.

55. (a) s2`, 7]; s2`, 3d ø s3, 7d (b) 3, 5 (c) 21ys3 < 20.58 (d) HA y −s2 57. (a) R; s2`, 3d ø s3, 7d ø s7, `d (b) 3, 5, 7, 9 (c) 22 (d) HA y −1, y −2 59. m

0 √ (0, m¸) √=c

APPENDIX H Answers to Odd-Numbered Exercises A85

61. (a) When t −sln adyk (b) When t −sln adyk (c)

t y

0 ln a k 1

1/2 y=p(t)

63. y

0 | L/2 | L | x

65. y −x 2 1 67. y −2x 2 3 69. A. s2`, 1d ø s1, `d

x y

(0, 0) (2, 4)

y=x+1 B. y-int 0; x-int 0 C. None D. VA x −1; SA y −x 1 1 E. Inc on s2`, 0d, s2, `d; dec on s0, 1d, s1, 2d F. Loc max f s0d −0; loc min f s2d −4 G. CU on s1, `d; CD on s2`, 1d H. See graph at right. 71. A. s2`, 0d ø s0, `d

x y

_2 (2, 3) y=x

0 B. x-int 2s 3 4 C. None D. VA x −0; SA y −x E. Inc on s2`, 0d, s2, `d; dec on s0, 2d F. Loc min f s2d −3 G. CU on s2`, 0d, s0, `d H. See graph at right. 73. A. R B. y-int 2

x y

2 1

1 0 y=1+ x 1 2 {ln 2, + ln 2} 3 2 1 2 C. None D. SA y −1 1 1 2x E. Inc on sln 2, `d; dec on s2`, ln 2d F. Loc min f sln 2d −3 | 2 1 1 | 2 ln 2 G. CU on s2`, `d H. See graph at right. 75.

x y

0 y x π 2

y x π 2  79. VA x −0, asymptotic to y −x 3

2 | 2 | x 10

10 y

0 ƒ

y=˛ EXERCISES 4.6 ■ PAGE 334 1. Inc on s2`, 21.50d, s0.04, 2.62d, s2.84, `d; dec on s21.50, 0.04d, s2.62, 2.84d; loc max f s21.50d < 36.47, f s2.62d < 56.83; loc min f s0.04d < 20.04, f s2.84d < 56.73; CU on s20.89, 1.15d, s2.74, `d; CD on s2`, 20.89d, s1.15, 2.74d; IPs s20.89, 20.90d, s1.15, 26.57d, s2.74, 56.78d 150

_100 5 _3 f 1

_1 0.3 _0.2 f

60

2.3 3.3 55 f

3. Inc on s21.31, 20.84d, s1.06, 2.50d, s2.75, `d; dec on s2`, 21.31d, s20.84, 1.06d, s2.50, 2.75d; loc max f s20.84d < 23.71, f s2.50d < 211.02; loc min f s21.31d < 20.72, f s1.06d < 233.12, f s2.75d < 211.33; CU on s2`, 21.10d, s0.08, 1.72d, s2.64, `d; CD on s21.10, 0.08d, s1.72, 2.64d; IPs s21.10, 22.09d, s0.08, 23.88d, s1.72, 222.53d, s2.64, 211.18d

50

_40 4 _2 f

5. Inc on s2`, 21.47d, s21.47, 0.66d; dec on s0.66, `d; loc max f s0.66d < 0.38; CU on s2`, 21.47d, s20.49, 0d, s1.10, `d; CD on s21.47, 20.49d, s0, 1.10d; IPs s20.49, 20.44d, s1.10, 0.31d, s0, 0d

3

_3 3 _4

xÅ_1.47 f

A86 APPENDIX H Answers to Odd-Numbered Exercises

7. Inc on s21.40, 20.44d, s0.44, 1.40d; dec on s2, 21.40d, s20.44, 0d, s0, 0.44d, s1.40, d; loc max f s20.44d < 24.68, f s1.40d < 6.09; loc min f s21.40d < 26.09, f s0.44d < 4.68; CU on s2, 20.77d, s0, 0.77d; CD on s20.77, 0d, s0.77, d; IPs s20.77, 25.22d, s0.77, 5.22d

8

_8 π _π f

9. Inc on s28 2 s61, 28 1 s61d; dec on s2`, 28 2 s61d, s28 1 s61, 0d, s0, `d; CU on (212 2 s138 , 212 1 s138 ), s0, `d; CD on (2`, 212 2 s138 ), s212 1 s138, 0d 1

0.95 f

_100 _1 75

_10 f

_1 1

11. (a) 1

_0.25 _0.25 1.75 ,  1 2e 1 œ„e

(b) limx l 01 f sxd −0 (c) Loc min f (1yse ) −21ys2ed; CD on s0, e23y2d; CU on se23y2, `d 13. Loc max f s25.6d < 0.018, f s0.82d < 2281.5, f s5.2d < 0.0145; loc min f s3d −0 y

x 1 0.02

3.5 8

0.04

500

2 1

1500 0.03

8 2.5 0 15. f 9sxd −2 xsx 1 1d2sx 3 1 18x 2 2 44x 2 16d sx 2 2d3sx 2 4d5 f 0sxd −2 sx11dsx 6136x 51 6x 4 2 628x 3 1 684x 2 1 672x164d sx 2 2d4sx 2 4d6 CU on s235.3, 25.0d, s21, 20.5d, s20.1, 2d, s2, 4d, s4, `d; CD on s2`, 235.3d, s25.0, 21d, s20.5, 20.1d; IPs s235.3, 20.015d, s25.0, 20.005d, s21, 0d, s20.5, 0.00001d, s20.1, 0.0000066d 17. Inc on s29.41, 21.29d, s0, 1.05d; dec on s2`, 29.41d, s21.29, 0d, s1.05, `d; loc max f s21.29d < 7.49, f s1.05d < 2.35; loc min f s29.41d < 20.056, f s0d −0.5; CU on s213.81, 21.55d, s21.03, 0.60d, s1.48, `d; CD on s2`, 213.81d, s21.55, 21.03d, s0.60, 1.48d; IPs s213.81, 20.05d, s21.55, 5.64d, s21.03, 5.39d, s0.60, 1.52d, s1.48, 1.93d 8 f

_1 6 _6 1

_0.1 0 _15 f

19. Inc on s24.91, 24.51d, s0, 1.77d, s4.91, 8.06d, s10.79, 14.34d, s17.08, 20d; dec on s24.51, 24.10d, s1.77, 4.10d, s8.06, 10.79d, s14.34, 17.08d; loc max fs24.51d < 0.62, f s1.77d < 2.58, f s8.06d < 3.60, f s14.34d < 4.39; loc min f s10.79d < 2.43, f s17.08d < 3.49; CU on s9.60, 12.25d, s15.81, 18.65d; CD on s24.91, 24.10d, s0, 4.10d, s4.91, 9.60d, s12.25, 15.81d, s18.65, 20d; IPs s9.60, 2.95d, s12.25, 3.27d, s15.81, 3.91d, s18.65, 4.20d

5

f

0 20 _5

21. Inc on s2`, 0d, s0, `d;

_3 3

_1 1 ƒ

ƒ CU on s2`, 20.42d, s0, 0.42d; CD on s20.42, 0d, s0.42, `d; IPs s 70.42, 60.83d

APPENDIX H Answers to Odd-Numbered Exercises A87

23. 0.6

0 2 _2  0.01

0 3 2

25. (a) 2

_1 0 8

(b) limx l 01 x 1yx −0, lim x l ` x 1yx −1 (c) Loc max f sed −e 1ye (d) IPs at x < 0.58, 4.37 27. Max f s0.59d < 1, f s0.68d < 1, f s1.96d < 1; min f s0.64d < 0.99996, f s1.46d < 0.49, f s2.73d < 20.51; IPs s0.61, 0.99998d, s0.66, 0.99998d, s1.17, 0.72d, s1.75, 0.77d, s2.28, 0.34d 1.2

–1.2 0 π f

1

0.9997 0.55 0.73 1.2

_1.2 _2π 2π f f

29. For c , 0, there is a loc min that moves toward s23, 29d as c increases. For 0 , c , 8, there is a loc min that moves toward s23, 29d and a loc max that moves toward the origin as c decreases. For all c . 0, there is a first-quadrant loc min that moves toward the origin as c decreases. c −0 is a transitional value that gives the graph of a parabola. For all nonzero c, the y-axis is a VA and there is an IP that moves toward the origin as | c| l 0. c < 0:

40

_40 4 _10 c=0 c=_1 c=_10 c=_32 c=_50 c=_1 c=_10 c=_32 c=_50

(_3, _9)

c > 0:

40

_40 4 _10 c=1 c=8 c=20 c=30

c=1 c=8 c=20 c=30 (_3, _9) c=0

31. For c , 0, there is no extreme point and one IP, which decreases along the x-axis. For c . 0, there is no IP, and one minimum point.

10

10 _10

_10 c=5

c=0 c=_5 c=_ 1 5 c= 1 5

33. For c . 0, the maximum and minimum values are always 61 2, but the extreme points and IPs move closer to the y-axis as c increases. c −0 is a transitional value: when c is replaced by 2c, the curve is reflected in the x-axis.

0.6

0.6 5 5 0.2 0.5 1 2

1 4

A88 APPENDIX H Answers to Odd-Numbered Exercises

35. For | c| , 1, the graph has loc max and min values; for |c| > 1 it does not. The function increases for c > 1 and decreases for c < 21. As c changes, the IPs move vertically but not horizontally. 10

_10 _15 | 1 | 5 c=3 c=1 c=0.5

c=_3 c=_1 c=_0.5 c=0

37. 3

3 _3

_3 _2 1 0

1 2

For c . 0, lim x l ` f sxd −0 and lim x l2` f sxd −2`. For c , 0, lim x l ` f sxd −` and lim x l2` f sxd −0. As | c| increases, the max and min points and the IPs get closer to the origin. 39. c −0; c −21.5

_2.7 2.5

_8 8 2 3 2 0 _3 _5 _

EXERCISES 4.7 ■ PAGE 342 1. (a) 11, 12 (b) 11.5, 11.5 3. 10, 10 5. 9 4 7. 25 m by 25 m 9. N −1 11. (a)

30 48 1440 m@ 100 20 2,000 m@

50 40 2,000 m@

(b)

y x (c) A −xy (d) 5x 1 2y −300 (e) Asxd −150x 2 5 2 x 2 (f) 2250 m 2 13. 100 m by 150 m, middle fence parallel to short side 15. 20 m by 600 m 19. 4000 cm3 21. $163.54 23. 45 cm by 45 cm by 90 cm. 25. s26 | 5, 3 | 5d 27. (21 | 3, 64 3s2 ) 29. Square, side s2 r 31. Ly2, s3 | Ly4 33. Base s3 | r, height 3ry2 37. 4r 3y(3s3 ) 39. r 2(1 1 s5 ) 41. 24 cm by 36 cm 43. (a) Use all of the wire for the square (b) 40s3 | y(9 1 4s3 | ) m for the square 45. 30 cm 47. V −2R3y(9s3 ) 51. E 2ys4rd 53. (a) 3 2s 2 csc scsc 2 s3 cot d (b) cos21(1ys3 ) < 558 (c) 6sfh 1 sy(2s2 )g 55. Row directly to B 57. <4.85 km east of the refinery 59. 10s | 3 3 | y(1 1 s | 3 3 ) < 5.91 m from the stronger source 61. sa 2y3 1 b 2y3d3y2 63. 2s6 65. (b) (i) $342,491; $342.49yunit; $389.74yunit (ii) 400 (iii) $320yunit 67. (a) psxd −19 2 | 3000 x (b) $9.50 | 1 69. (a) psxd −500 2 1 8 x (b) $250 (c) $310 75. 9.35 m 79. x −15 cm 81. y6 83. At a distance 5 2 2s5 < 0.53 from A 85. 1 2sL 1 Wd2 87. (a) About 5.1 km from B (b) C is close to B; C is close to D; WyL −s25 1 x 2 yx, where x −| BC| (c) <1.07; no such value (d) s41y4 < 1.6

EXERCISES 4.8 ■ PAGE 354 1. (a) x2 < 7.3, x3 < 6.8 (b) Yes 3. 9 2 5. a, b, c 7. 1.5215 9. 21.25 11. 2.94283096 13. (b) 2.630020 15. 21.914021 17. 1.934563 19. 21.257691, 0.653483 21. 21.428293, 2.027975 23. 21.69312029, 20.74466668, 1.26587094 25. 0.76682579 27. 20.87828292, 0.79177077 29. (b) 31.622777 35. (a) 21.293227, 20.441731, 0.507854 (b) 22.0212 37. s1.519855, 2.306964d 39. s0.410245, 0.347810d 41. 0.76286%

EXERCISES 4.9 ■ PAGE 361 1. (a) Fsxd −6x (b) Gstd −t 3 3. (a) Hsqd −sin q (b) Fsxd −e x 5. Fsxd −2x 2 1 7x 1 C 7. Fsxd −1 2x 4 2 2 | 9x 3 1 5 | 2x 2 1 C 9. Fsxd −4x 3 1 4x 2 1 C 11. Gsxd −12x1y3 2 3 4x 8y3 1 C 13. Fsxd −2x 3y2 2 3 2x 4y3 1 C 15. Fstd −4 3t 3y2 2 8st 1 3t 1 C 17. Fsxd −2 5 ln | x| 1 3 x 1 C 19. Gstd −7e t 2 e 3t 1 C

APPENDIX H Answers to Odd-Numbered Exercises A89

21. Fs d −22 cos 2 3 sec 1 C 23. Fsrd −4 tan21r 2 5 9r 9y5 1 C 25. Fsxd −2xyln 2 1 4 cosh x 1 C 27. Fsxd −2e x 2 3x 2 2 1 29. f sxd −4x 3 1 Cx 1 D 31. f sxd −1 | 5x 5 1 4x 3 2 1 | 2x 2 1 Cx 1 D 33. f sxd −1 3x 3 1 3e x 1 Cx 1 D 35. f std −2t 3 1 cos t 1 Ct 2 1 Dt 1 E 37. f sxd −2x 4 1 ln x 2 5 39. f std −4 arctan t 2 41. f sxd −3x 5y3 2 75 43. f std −tan t 1 sec t 2 2 2 s2 45. f sxd −2x 2 1 2x 3 2 x 4 1 12x 1 4 47. f s d −2sin 2 cos 1 5 1 4 49. f sxd −2x 2 1 x 3 1 2x 4 1 2x 1 3 51. f sxd −e x 1 2 sin x 2 2 (ey2 1 4)x 1 2 53. f sxd −2ln x 1 sln 2dx 2 ln 2 55. 8 57. b 59. y

0 x 1 F

1

61. y

0 | 1 | x _1 2 1 2

3 (1, 1) (2, 2)

(3, 1) 63.

x 0 F

2π _2π y

65. sstd −2 sin t 2 4 cos t 1 7 67. sstd −1 | 3t 3 1 1 | 2t 2 2 2t 1 3 69. sstd −2sin t 1 cos t 1 8 t 2 1 71. (a) sstd −450 2 4.9t 2 (b) s450y4.9 < 9.58 s (c) 29.8s450y4.9 < 293.9 mys (d) About 9.09 s 75. 81.6 m 77. $742.08 79. 130 11 < 11.8 s 81. 1.79 mys2 83. 62,500 kmyh2 < 4.82 mys2 85. (a) 101.0 km (b) 87.7 km (c) 21 min 50 s (d) 172 km

# CHAPTER 4 REVIEW  ■  PAGE 364

True-False Quiz 1. False 3. False 5. True 7. False 9. True 11. True 13. False 15. True 17. True 19. True 21. False Exercises 1. Abs max f s2d −f s5d −18, abs min f s0d −22, loc max f s2d −18, loc min f s4d −14 3. Abs max f s2d −2 | 5, abs and loc min f (21 | 3) −29 2 5. Abs and loc max f sy6d −y6 1 s3 , abs min f s2d −2 2 2, loc min f s5y6d −5y6 2 s3 7. 1 9. 4 11. 0 13. 1 2 15. y

0 x 1 2 9 12 x 6

17. y

x y=_2 y=2

19. A. R B. y-int 2 y

x 2 C. None D. None E. Dec on s2`, `d F. None G. CU on s2`, 0d; CD on s0, `d; IP s0, 2d H. See graph at right.

21. A. R B. y-int 2 y

0 | 1 | x 5

2 _1 (0, 2) (1, 1) 2 3 38 27 ” , ’ C. None D. None E. Inc on s1, `d; dec on s2`, 1d F. Loc min f s1d −1 G. CU on s2`, 0d, ( 2 3, `); CD on (0, 2 | 3); IPs s0, 2d, ( 2 | 3, 38 | 27) H. See graph at right.

23. A. s2`, 0d ø s0, 3d ø s3, `d y

0 x

x=3 B. None C. None D. HA y −0; VA x −0, x −3 E. Inc on s1, 3d; dec on s2`, 0d, s0, 1d, s3, `d F. Loc min f s1d −1 4 G. CU on s0, 3d, s3, `d; CD on s2`, 0d H. See graph at right.

A90 APPENDIX H Answers to Odd-Numbered Exercises

25. A. s2`, 0d ø s0, `d y

0 x 4 2 _2

-4 (1, 0)

x=0 ”_2, _ ’ 27 4 y=x-3 B. x-int 1 C. None D. VA x −0; SA y −x 2 3 E. Inc on s2`, 22d, s0, `d; dec on s22, 0d F. Loc max f s22d −227 4 G. CU on s1, `d; CD on s2`, 0d, s0, 1d; IP s1, 0d H. See graph at right. 27. A. f22, `d y

x ”_ , _ ’ 4 3 4œ„6 9 B. y-int 0; x-int 22, 0 C. None D. None E. Inc on (24 | 3, `), dec on s22, 2 4 | 3 d F. Loc min f (24 | 3) −24 | 9 s6 G. CU on s22, `d H. See graph at right. 29. A. f2, g B. y-int 0; x-int 2, 0, C. None D. None E. Inc on s2y4, 3y4d; dec on s2, 2y4d, s3y4, d F. Loc max f s3y4d −1 2s2 e3y4, loc min f s2y4d −21 2s2 e2y4 G. CU on s2y2, y2d; CD on s2, 2y2d, sy2, d; IPs s2y2, 2e2y2d, sy2, ey2d H.

x y

_π | 0 | π { , e#π/4} 3π 4 œ„2 2

{_ , _ e_π/4} π 4 œ„2 2

31. A. s2`, 21g ø f1, `d

x y

_1 | 0 | 1 π 2

π 2 _ B. None C. About (0, 0) D. HA y −0 E. Dec on s2`, 21d, s1, `d F. None G. CU on s1, `d; CD on s2`, 21d H. See graph at right. 33. A. R

x y

0

_2 1 2 {3, e_#} B. y-int 22; x-int 2 C. None D. HA y −0 E. Inc on s2`, 3d; dec on s3, `d F. Loc max f s3d −e23 G. CU on s4, `d; CD on s2`, 4d; IP s4, 2e24d H. See graph at right. 35. Inc on (2s3 | , 0), (0, s3 | ); ƒ 1.5

_1.5 _5 5 dec on (2`, 2s3 | ), (s3 | , `); loc max f (s3 | ) −2 | 9 s3 | , loc min f (2s3 | ) −2 2 | 9 s3 | ; CU on (2s6 | , 0), (s6 | , `); CD on (2`, 2s6 | ), (0, s6 | ); IPs (s6 | , 5 | 36 s6 | ), (2s6 | , 2 5 | 36 s6 | ) 37. Inc on s20.23, 0d, s1.62, `d; dec on s2`, 20.23d, s0, 1.62d; loc max f s0d −2; loc min f s20.23d < 1.96, f s1.62d < 219.2; CU on s2`, 20.12d, s1.24, `d; CD on s20.12, 1.24d; IPs s20.12, 1.98d, s1.24, 212.1d

f 15

2.1 _1

_20 2.5

0.4 _0.5 1.5 f

39.

5 0 _5 1 s60.82, 0.22d; (6s2y3, e23y2)

41. Loc max at x < 22.96, 20.18, 3.01; loc min at x < 21.57, 1.57; IP at x < 22.16, 20.75, 0.46, 2.21 43. For c . 21, f is periodic with period 2 and has local maxima at 2n 1 y2, n an integer. For c < 21, f has no graph. For 21 , c < 1, f has vertical asymptotes. For c . 1, f is continuous on R. As c increases, f moves upward and its oscillations become less pronounced. 49. (a) 0 (b) CU on R 53. 3s3 r 2 55. 4ys3 cm from D 57. L −C 59. $11.50 61. 1.297383 63. 1.16718557 65. Fsxd −8 3x 3y2 2 2x 3 1 3x 1 C 67. F std −22 cos t 2 3e t 1 C 69. f std −t 2 1 3 cos t 1 2 71. f sxd −1 2x 2 2 x 3 1 4x 4 1 2x 1 1 73. sstd −t 2 2 tan21t 1 1 75. (b) 0.1e x 2 cos x 1 0.9 (c) 5

4 _1 _4 F

77. No 79. (b) About 25.44 cm by 5.96 cm (c) 2s300 cm by 2s600 cm

APPENDIX H Answers to Odd-Numbered Exercises A91

85. tan21S2 2 D 1 180° < 147.5° 87. (a) 10s2 < 14 m (b) dI dt − 260ksh 2 1d fsh 2 1d2 1 400g25y2, where k is the constant of proportionality

PROBLEMS PLUS ■ PAGE 369 3. Abs max f s25d −e 45, no abs min 7. 24 9. s22, 4d, s2, 24d 13. (1 1 s5 )y2 15. smy2, m 2y4d 17. a < e 1ye 21. (a) T1 −Dyc1, T2 −s2h sec dyc1 1 sD 2 2h tan dyc2, T3 −s4h2 1 D 2 yc1 (c) c1 < 3.85 kmys, c2 < 7.66 kmys, h < 0.42 km 25. 3y(s | 3 2 | 2 1) < 111 2 h

# CHAPTER 5

EXERCISES 5.1 ■ PAGE 381 1. (a) Lower < 12, upper < 22 y

0 | 4 | x 4

2

8 y=ƒ

y

0 | 4 | x 4

2

8 y=ƒ

(b) Lower < 14.4, upper < 19.4 y

0 | 4 | x 4

2

8 y=ƒ

y

0 | 4 | x 4

2

8 y=ƒ 3. (a) 0.6345, underestimate (b) 0.7595, overestimate y

0 1 | 2 | x f(x)=1/x

1 y

0 1 | 2 | x 1 f(x)=1/x

5. (a) 8, 6.875 (b) 5, 5.375 y

0 | 1 | x 2 y

0 | 1 | x 2  y

0 | 1 | x 2 y

x 0 2

1

(c) 5.75, 5.9375 y

x 0 2

1 y

0 | 1 | x 2

(d) M6 7. n −2: upper −24, lower −8

x y

2 4 6

_2 | 0 | 2

n −4: upper −22, lower −14

x y

2 4 6

_2 | 0 | 2

A92 APPENDIX H Answers to Odd-Numbered Exercises

n −8: upper −20.5, lower −16.5

x y

2 4 6

_2 | 0 | 2

9. 10.55 m, 13.65 m 11. 63.2 L, 70 L 13. 39 m

15. 7840 17. lim n l ` o n

i−1 f2 1 sin2siynd n

19. lim n l ` o n

i−1 s1 1 4iyndss1 1 4iynd3 1 8 4 n

21. The region under the graph of y − 1 1 1 x from 0 to 2 23. The region under the graph of y −tan x from 0 to y4 25. (a) Ln , A , Rn 27. 0.2533, 0.2170, 0.2101, 0.2050; 0.2 29. (a) Left: 0.8100, 0.7937, 0.7904; right: 0.7600, 0.7770, 0.7804 (b)

0 1.1

1 0 1.1

1

0 1.1

1 0 1.1

1

0 1.1

1 0 1.1

1

31. (a) lim n l ` 64 n 6 o n

i−1 i 5 (b) n 2sn 1 1d2s2n 2 1 2n 2 1d 12 (c) 32 3 33. sin b, 1 EXERCISES 5.2 ■ PAGE 394 1. 210 y

0 x 2

f(x)=x-1 _6 | _4 | _2 4 1

_3 _5 3 The Riemann sum represents the sum of the areas of the two rectangles above the x-axis minus the sum of the areas of the three rectangles below the x-axis; that is, the net area of the rectangles with respect to the x-axis. 3. 249 | 16 | y

x 1 1.5 0.5 2.5 3

f(x)=≈-4 1 _1 _2 _3 2 3 4 The Riemann sum represents the sum of the areas of the two rectangles above the x-axis minus the sum of the areas of the four rectangles below the x-axis.

5. (a) 4 (b) 2 (c) 6 7. Lower −264; upper −16 9. 168 11. 10.2857 13. 0.3186 15. 0.3181, 0.3180 17. The values of Rn appear to be approaching 2.

19. y 1 0 e x 1 1 x dx 21. y7 2 s5x 3 2 4xd dx

23. 240 | 3 25. lim | nl` o n

i−1 s4 1 s1 1 2iynd ? 2 n 27. 6 29. 57 2 31. 208 33. 23 4 35. (a) 4 (b) 10 (c) 23 (d) 0 (e) 6 (f) 24 37. (a) 18 39. (a) 248 (b) y

0 x 2 | 4 | 6 | 8 3

-13 +

_ (c) 240

41. 35 | 2 43. 25 | 4 45. 3 1 9 | 4

49. lim n l ` o n

i−1 Ssin 5i n D n −2 5 51. 0 53. 3 55. e 5 2 e 3 57. y 5 21 f sxd dx 59. 122 61. B , E , A , D , C 63. 15 69. 0 < y 1 0 x 3 dx < 1 71. | 12 < y | y4 tan x dx < | y3 12 s3 n Rn

5 1.933766 10 1.983524 50 1.999342 100 1.999836

APPENDIX H Answers to Odd-Numbered Exercises A93

73. 0 < y 2 0 xe2x dx < 2ye 77. y 2 1 arctan x dx 83. y | 0 x 4 dx 85. 1 | 1 2

EXERCISES 5.3 ■ PAGE 406 1. One process undoes what the other one does. See the Fundamental Theorem of Calculus. 3. (a) 0, 2, 5, 7, 3 (d) y

0 x g

1 1 (b) (0, 3) (c) x −3

5. (a) tsxd −3x 7.

0 1 y

t x y=t@ (a), (b) x 2

9. t9sxd −sx 1 x 3 11. t9swd −sins1 1 w3d 13. F9sxd −2s1 1 sec x 15. h9sxd −xe x 17. y9 − 3s3x 1 2d 1 1 s3x 1 2d3 19. y9 −21 2 tan sx 21. 3.75

x y

0 2 1 y=˛

23. 22 y

0 x 2

_2 π 2 π 2π +

_

25. 26 3 27. 2 29. 52 3 31. 512 15 33. 21 35. 237 6 37. 82 5 39. 8 1 ln 3 41. 1 43. 15 4 45. ln 2 1 7 47. 1 e 1 1 1 e 2 1 49. 4y3 51. 15 ln 2 53. 0 55. 16 3 57. 32 | 3 59. 243 | 4 61. 2 63. The function f sxd −x 24 is not continuous on the interval f22, 1g, so FTC2 cannot be applied. 65. The function f s d −sec tan is not continuous on the interval fy3, g, so FTC2 cannot be applied. 67. t9sxd −22s4x 2 2 1d 4x 2 1 1 1 3s9x 2 2 1d 9x 2 1 1 69. F9sxd −2xe x 4 2 e x 2 71. y9 −sin x lns1 1 2 cos xd 1 cos x lns1 1 2 sin xd 73. s24, 0d 75. y −e 4x 2 2e 4 77. 1 79. 29 81. (a) 22sn | , s4n 2 2 | , n an integer . 0 (b) s0, 1d, (2s4n 2 1, 2s4n 2 3 ), and ss4n 2 1, s4n 1 1d, n an integer . 0 (c) 0.74 83. (a) Loc max at 1 and 5;

x 2 | 4 | 6 | 8 1

0 _1 y

_2 loc min at 3 and 7 (b) x −9 (c) (1 2, 2), s4, 6d, s8, 9d (d) See graph at right.

85. 7 10 93. f sxd −x 3y2, a −9 95. (b) Average expenditure over f0, tg; to minimize average expenditure

EXERCISES 5.4 ■ PAGE 415 5. x 3 1 2x 2 1 x 1 C 7. 1 2 x 2 1 sin x 1 C 9. 1 2.3x 2.3 1 2x3.5 1 C 11. 5x 1 2 9x 3 1 3 16x 4 1 C 13. 2 3u3 1 9 2u2 1 4u 1 C 15. ln | x| 1 2sx 1 x 1 C 17. ex 1 ln | x| 1 C 19. 2cos x 1 cosh x 1 C 21. 1 tan 1 C 23. 23 cot t 1 C 25. sin x 1 1 4x 2 1 C

20 10 _5 0 5

_6 10 _10

27. 210 3 29. 505.5 31. 22 33. 20 1 ln 3 35. 36 37. 8ys3 39. 55 63 41. 3 4 2 2 ln 2 43. 2 sinh 2 45. 1 1 y4 47. 4s3 2 6 49. y3 51. y6 53. 23.5 55. <1.36 57. 4 3 59. The increase in the child’s weight (in kilograms) between the ages of 5 and 10 61. Number of liters of oil leaked in the first 2 hours (120 minutes) 63. Increase in revenue when production is increased from 1000 to 5000 units

A94 APPENDIX H Answers to Odd-Numbered Exercises

65. Total number of heart beats during the first 30 min of exercise 67. Newton-meters (or joules) 69. (a) 23 2 m (b) 41 6 m 71. (a) vstd −1 2t 2 1 4t 1 5 mys (b) 416 2 3 m 73. 46 2 3 kg 75. 2.3 km 77. $58,000 79. 12.1 mys 81. 5443 bacteria 83. 332.6 gigawatt-hours

EXERCISES 5.5 ■ PAGE 425 1. 1 2 sin 2x 1 C 3. 2 9sx 3 1 1d3y2 1 C 5. 1 4 ln | x 4 2 5| 1 C 7. 2 sin st 1 C 9. 21 3s1 2 x 2d3y2 1 C 11. 21 4 e2t 4 1 C 13. 2s3yd cossty3d 1 C 15. 1 4 ln | 4x 1 7| 1 C 17. ln | 1 1 sin | 1 C 19. 21 4 cos4 1 C 21. 1 1 2 e u 1 C 23. 2 3s3ax 1 bx 3 1 C 25. 1 3sln xd3 1 C 27. 1 4 tan4 1 C 29. 1 12Sx 2 1 2 xD 6 1 C 31. 2 15 s2 1 3erd5y2 1 C 33. ln| tan | 1 C 35. 1 3sarctan xd3 1 C 37. 2 1 ln 5 coss5td 1 C 39. 1 5 sins1 1 5td 1 C

41. 22 3scot xd3y2 1 C 43. 1 3 sinh3x 1 C 45. 2lns1 1 cos2xd 1 C 47. ln|sin x| 1 C 49. ln| sin21x| 1 C 51. tan21x 1 1 2 lns1 1 x 2d 1 C 53. 1 | 40s2x 1 5d10 2 5 | 36s2x 1 5d9 1 C 55. 1 | 8sx 2 2 1d4 1 C | 57. 2ecos x 1 C 1

_1 2 _2 F

f 2

_3 2π 0 f

F

59. 2y 61. 45 | 28 63. 2ys3 | 2 1 65. e 2 se 67. 0 69. 3 71. 1 3(2s2 | 2 1)a 3 73. 16 | 15 75. 2 77. lnse 1 1d 79. 1 6 81. s3 | 2 1 | 3 83. 6 85. All three areas are equal. 87. <4512 L 89. 5 4S1 2 cos 2t 5 D L 91. C0s1 2 e230ryV d; the total amount of urea removed from the blood in the first 30 minutes of dialysis treatment 93. 5 99. 2y4

# CHAPTER 5 REVIEW  ■  PAGE 428

True-False Quiz 1. True 3. True 5. False 7. True 9. False 11. True 13. False 15. True 17. False 19. False Exercises 1. (a) 8 (b) 5.7

x 0 y

2 2 6 y=ƒ

x 0 y

y=ƒ

6 2 2

3. 1 2 1 y4 5. 3 7. f is c, f 9 is b, y x 0 f std dt is a. 9. 3, 0 11. 213 6 13. 9 10 15. 276 17. 21 4 19. Does not exist 21. 1 3 sin 1 23. 0 25. 1 2 lnsx 2 1 1d 1 C 27. sx2 1 4x 1 C 29. f1ys2dg sin2t 1 C 31. 2esx 1 C 33. 21 2flnscos xdg2 1 C 35. 1 4 lns1 1 x 4d 1 C 37. ln | 1 1 sec | 1 C 39. 23 5 s1 2 xd5y3 1 3 8 s1 2 xd8y3 1 C 41. 23 3 43. 2s1 1 sin x 1 C 45. 64 | 5 47. 124 | 3 49. (a) 2 (b) 6 51. F9sxd −x 2ys1 1 x 3d 53. t9sxd −4x 3 cossx 8d 55. y9 −(2e x 2 e sx )ys2xd 57. 4 < y | 1 sx 2 1 3 | 3 | dx < 4s3 | 63. 0.2810 65. Number of barrels of oil consumed from Jan. 1, 2015, through Jan. 1, 2020 67. 72,400 69. 3 71. c < 1.62 73. f sxd −e2xs2x 2 1dys1 2 e2xd

PROBLEMS PLUS ■ PAGE 433 1. y2 3. 2k 5. 21 7. e22 9. f21, 2g 11. (a) 1 2sn 2 1dn (b) 1 | 2 vbb s2b 2 vbb 2 1d 2 1 | 2 vab s2a 2 vab 2 1d 17. y −22b a2 x 2 1 3b a x 19. 2(s2 2 1)

# CHAPTER 6

EXERCISES 6.1 ■ PAGE 442 1. (a) y 2 0 s2x 2 x 2d dx (b) 4 3 3. (a) y 1 21 se y 2 y 2 1 2d dy (b) e 2 s1yed 1 10 3 5. 8 7. y 1 0 s3x 2 2xd dx 9. y 2 1 s2x 2 1 3x 2 2d dx 11. 23 | 6 13. ln 2 2 1 | 2 15. 9 | 2 17. 8 | 3 19. 72 21. 32 3 23. 4 25. 9 27. 1 2 29. 6s3 31. 13 | 5 33. s4yd 2 1 | 2 35. ln 2 37. (a) 39 (b) 15 39. 1 6 ln 2 41. 5 2 43. 3 2s3 2 1 45. 0, 0.896; 0.037 47. 21.11, 1.25, 2.86; 8.38 49. 2.80123 51. 0.25142 53. 12s6 2 9 55. 36 m 57. 4232 cm2

APPENDIX H Answers to Odd-Numbered Exercises A95

59. (a) Day 12 st < 11.26d (b) Day 18 st < 17.18d (c) 706 scellsymLd days 61. (a) Car A (b) The distance by which car A is ahead of car B after 1 minute (c) Car A (d) t < 2.2 min 63. 24 5 s3 65. 42y3 67. 66 69. 32 27

EXERCISES 6.2 ■ PAGE 456 1. (a)

x y

0

(b) y 3 0 sx 4 1 10x 2 1 25d dx (c) 1068y5 3. (a)

0 x y

(b) y 9 1 s y 2 1d2y3 dy (c) 96y5 5. y 3 1 sln xd2 dx 7. y 2 0 s8y 2 y4d dy 9. y 0 fs2 1 sin xd2 2 4g dx 11. 26y3 y

1

0 | y=0 | 2 | x x=0 x=2 y

0 x y=x+1

13. 8

x y y=œ„„„„ x-1

1 5 x=5

0 | y=0 | x y

0 15. 162 y

0 x (6, 9)

x=2œ„y y=9

x=0 y

0 x

17. 8y3 y

0 x y

0 x y=2x (2, 4)

y=≈

2 4

19. 5y14 y

0 x 1 1 y

0 x y=˛ y=œ„x„

21. 11y30

x y

0 1 y=1 y=≈

x=y@ x y

0 1 2 y=1

23. 2(4 3 2 s3) y

0 x y=1 y=1 y=3

y=1+sec x y

0 x ” , 3’ π 3 ”_ , 3’ π 3

A96 APPENDIX H Answers to Odd-Numbered Exercises

25. 3y5

x y

0 1

1 | 3 | 4 x=2 x y

0 y=x#

1

1 x=2

27. 10s2 y3

x y

0 1 x=3 x y

y=1-¥ 0 1 1 2 1 2 { , œ„ }

x=¥ x=3

29. y3 31. y3 33. y3 35. 13y45 37. y3 39. 17y45 41. (a) 2 y | 0 e22x 2 dx < 3.75825 | 1 (b) 2 y 1 0 (e22x 2 1 2e2x 2) dx < 13.14312 43. (a) 2 y 2 0 8s1 2 x 2y4 dx < 78.95684 (b) 2 y 1 0 8s4 2 4y 2 dy < 78.95684 45. 24.091, 21.467, 1.091; 89.023 47. 11 8 2 49. Solid obtained by rotating the region 0 < x < y2, 0 < y < sin x about the x-axis 51. Solid obtained by rotating the region 0 < x < 1, x 3 < y < x 2 about the x-axis 53. Solid obtained by rotating the region 0 < y < 4, 0 < x < sy about the y-axis 55. 1110 cm3 57. (a) 196 (b) 838 59. 1 3r 2h 61. h2(r 2 1 3h) 63. 2 3b 2h 65. 10 cm3 67. 24 69. 1 3 71. 8 15 73. 4y15 75. (a) 8R y r 0 sr 2 2 y 2 dy (b) 2 2r 2R 77. y 4 0 2 s3 y s16 2 y 2 dy −128 3s3 81. 5 12r 3

83. 8 y r 0 sR 2 2 y 2 sr 2 2 y 2 dy 87. (a) 93y5 (d) s 3 25,000ys93d < 4.41 EXERCISES 6.3 ■ PAGE 464 1. Circumference −2x, height −xsx 2 1d2; y15

3. (a) ysy2 0 2x cossx 2d dx (b) 5. y 2 1 2x ln x dx 7. y y2 0 2s3 2 yd sin y dy 9. 128y5 11. 6 13. 2 3 (27 2 5s5 ) 15. 4 17. 192 19. 16y3 21. 384y5 23. (a) y

x 4 x=_2

(b) y 4 0 2sx 1 2ds4x 2 x 2d dx (c) 256y3 25. 264y5 27. 8y3 29. 13y3 31. (a) 2 y 2 0 x 2e2x dx (b) 4.06300 33. (a) 4 y y2 2y2 s 2 xd cos4x dx (b) 46.50942 35. (a) y 0 2s4 2 ydssin y dy (b) 36.57476 37. 3.68 39. Solid obtained by rotating the region 0 < y < x 4, 0 < x < 3 about the y-axis 41. Solid obtained (using shells) by rotating the region 0 < x < 1yy 2, 1 < y < 4 about the line y −22 43. 0, 2.175; 14.450 45. 1 32 3 47. (a) y 1 0 2xS 1 1 1 x 2 2 x 2 D dx (b) (ln 2 2 1 3) 49. (a) y 0 sin x dx (b) 2 51. (a) y 1y2 0 2sx 1 2dsx 2 2 x 3d dx (b) 59y480 53. 8 55. 4s3 57. 4y3 59. 117y5 61. 4 3 r 3 63. 1 3r 2h

EXERCISES 6.4 ■ PAGE 470 1. 980 J 3. 4.5 J 5. 180 J 7. 81 16 J 9. (a) 25 24 < 1.04 J (b) 10.8 cm 11. W2 −3W1 13. (a) 6615 8 J (b) 620 J 15. 845,250 J 17. 73.5 J 19. 3857 J 21. 2450 J 23. 1.06 3 106 J 25. 176,000 J 27. 2.0 m 33. 32.14 mys 35. (a) Gm1m2S 1 a 2 1 bD (b) 8.50 3 109 J

APPENDIX H Answers to Odd-Numbered Exercises A97

EXERCISES 6.5 ■ PAGE 475 1. 7 3. 6y 5. 9 2 tan212 7. 2ys5d 9. (a) 1 | 3 (b) s3 (c) | y

0 x 1 | c | 2 | 3 1 y=1/≈ y=1/≈

3, 1/3 {œ„ }

11. (a) 4y (b) 1.24, 2.81 (c)

15. 9 8 17. s10 1 8yd°C < 12.5°C 19. 6 kgym 21. About 4056 million (or 4 billion) people 23. 5ys4d < 0.40 L

# CHAPTER 6 REVIEW  ■  PAGE 479

True-False Quiz 1. False 3. False 5. True 7. False 9. True 11. True

Exercises 1. 64 | 3 3. 7 | 12 5. 4 3 1 4y 7. 64y15 9. 1656y5 11. 4 3 s2ah 1 h 2d3y2 13. y y3 2y3 2(y2 2 x)(cos2x 2 1 4) dx 15. 189y5 17. (a) 2y15 (b) y6 (c) 8y15 19. (a) 0.38 (b) 0.87 21. Solid obtained by rotating the region 0 < y < cos x, 0 < x < y2 about the y-axis 23. Solid obtained by rotating the region 0 < y < 2 2 sin x, 0 < x < about the x-axis 25. 36 27. 125 | 3 s3 | m3 29. 3.2 J 31. (a) 10,640 J (b) 0.7 m 33. 4y 35. (a) No (b) Yes (c) No (d) Yes

PROBLEMS PLUS ■ PAGE 481 1. f sxd −s2xy 3. y −32 9 x 2 7. 2ys5 9. (a) V −y | 0 f f sydg2 dy | h (c) f syd −skAysCd y 1y4. Advantage: the markings on the container are equally spaced. 11. b −2a 13. B −16A

# CHAPTER 7

EXERCISES 7.1 ■ PAGE 490 1. 1 | 2xe 2x 2 1 | 4e 2x 1 C 3. 1 | 4x sin 4x 1 1 | 16 cos 4x 1 C 5. 1 | 2te 2t 2 1 | 4e 2t 1 C 7. 2 1 | 10 x cos 10x 1 | 100 sin 10x 1 C | 1 9. 1 | 2w 2 ln w 2 1 | 4w 2 1 C 11. sx 2 1 2xd sin x 1 s2x 1 2d cos x 2 2 sin x 1 C 13. x cos21x 2 s1 2 x 2 1 C 15. 1 5 t 5 ln t 2 1 25 t 5 1 C 17. 2t cot t 1 ln | sin t | 1 C 19. xsln xd2 2 2x ln x 1 2x 1 C 21. 1 | 10e3x sin x 1 3 | 10e3x cos x 1 C 23. 1 13e 2 s2 sin 3 2 3 cos 3 d 1 C 25. z3e z 2 3z2e z 1 6ze z 2 6e z 1 C 27. 1 | 3x 2e3x 2 2 | 9xe3x 1 11 | 27e3x 1 C 29. 3 ln 3 2 2 s ln 3d2 31. 2 cosh 2 2 sinh 2 33. 4 5 2 1 5 ln 5 35. 2y4 37. 2e21 2 6e25 39. 1 2 ln 2 2 1 2 41. 21 | 2s1 1 cosh d −21 | 4s2 1 e 1 e2d 43. 2(sx 2 1)esx 1 C 45. 21 2 2 y4 47. 1 | 2sx 2 2 1d lns1 1 xd 2 1 | 4x 2 1 1 | 2x 1 3 | 4 1 C 49. 21 | 2 xe22x 2 1 | 4e22x 1 C 1

_1 3 _1 f

F

51. 1 | 3x 2s1 1 x 2d3y2 2 2 | 15s1 1 x 2d5y2 1 C 4

_4 2 _2 F

f

53. (b) 2 1 | 4 cos x sin3x 1 3 | 8 x 2 3 | 16 sin 2x 1 C 55. (b) 2 | 3, 8 | 15 61. xfsln xd3 2 3sln xd2 1 6 ln x 2 6g 1 C 63. 16 3 ln 2 2 29 9 65. 21.75119, 1.17210; 3.99926 67. 4 2 8y 69. 2e 71. (a) 2(2 ln 2 2 3 4) (b) 2fsln 2d2 2 2 ln 2 1 1g 73. x Ssxd 1 1 cos(1 2 x 2) 1 C 75. 2 2 e2tst 2 1 2t 1 2d m 77. 2 79. (b) 2 ln x x 2 1 x 1 C

A98 APPENDIX H Answers to Odd-Numbered Exercises

EXERCISES 7.2 ■ PAGE 498 1. 1 | 5 cos5x 2 1 | 3 cos3x 1 C 3. | 1 210 5. 2 1 | 14 cos7s2td 1 1 | 5 cos5s2td 2 1 | 6 cos3s2td 1 C 7. y4 9. 3y8 11. y16 13. 2 7 scos d7y2 2 2 3 scos d3y2 1 C 15. 1 4 sec4x 1 C 17. ln | sin x | 2 1 2sin2x 1 C 19. 1 2sin4x 1 C 21. 1 3 sec3x 1 C 23. tan x 2 x 1 C 25. 1 | 9 tan9x 1 2 | 7 tan7x 1 1 | 5 tan5x 1 C 27. 1 3 sec3x 2 sec x 1 C 29. 1 8 tan8x 1 1 | 3 tan6x 1 1 | 4 tan4x 1 C 31. 1 4 sec4x 2 tan2x 1 ln | sec x| 1 C 33. 1 2 sin 2x 1 C 35. 21 4 2 ln (s2y2) 37. s3 2 1 3 39. 22 | 105s2 2 | 8 105 41. ln | csc x 2 cot x| 1 C 43. 2 1 6 cos 3x 2 1 26 cos 13x 1 C 45. 1 15 47. 21ys2td 1 1 4 sin s2ytd 1 C 49. 1 2s2 51. 1 | 4t 2 2 1 | 4t sin 2t 2 1 | 8 cos 2t 1 C 53. x tan x 2 ln | sec x| 2 1 2x 2 1 C 55. csc x 1 cot x 1 C 57. 1 | 4x 2 2 1 | 4 sinsx 2d cossx 2d 1 C π

_π π _π F

f

59. 1 | 6 sin 3x 2 1 | 18 sin 9x 1 C

ƒ 1

1 _2 2 F

61. 1 8(s2 2 7I) 63. 0 65. 1 2 2 4 3 67. 0 69. 2y4 71. (2s2 2 5 2) 73. s −s1 2 cos3 tdys3 d

EXERCISES 7.3 ■ PAGE 505 1. (a) x −tan (b) y tan3 sec d 3. (a) x −s2 sec (b) y 2 sec3 d 5. 2s1 2 x 2 1 1 3s1 2 x 2 d3y2 1 C 7. s4x2 2 25 2 5 sec21(2 5x) 1 C 9. 1 15s16 1 x2d3y2 s3x2 2 32d 1 C 11. 1 3 sx 2 2 1d3y2 x 3 1 C 13. 1 s2 a 2 15. 2 | 3s3 | 2 3 | 4s2 | 17. 1 | 12 19. 1 | 6 sec21sxy3d 2 sx 2 2 9 | ys2x 2d 1 C 21. 1 16 a4 23. sx 2 2 7 1 C 25. ln |(s1 1 x 2 2 1)yx| 1 s1 1 x 2 1 C 27. 9 500 29. ln | sx 2 1 2x 1 5 1 x 1 1| 1 C 31. 4 sin21S x 2 1 2 D 1 1 4sx 2 1d3s3 1 2x 2 x 2 2 2 3 s3 1 2x 2 x 2d3y2 1 C 33. 1 2sx 1 1dsx 2 1 2x 2 1 2 ln |x 1 1 1 sx 2 1 2x | 1 C 35. 1 | 4 sin21sx 2d 1 1 | 4 x 2s1 2 x 4 1 C 39. 1 6(s48 2 sec21 7) 43. 3 82 1 3 4 47. 2 2Rr 2 49. rsR 2 2 r 2 1 r 2y2 2 R 2 arcsinsryRd

EXERCISES 7.4 ■ PAGE 515

1. (a) A x 2 3 1 B x 1 5 (b) A x 2 2 1 B sx 2 2d2 1 Cx 1 D x 2 1 2 3. (a) A x 1 B x 2 1 1 C x 2 2 (b) A x 1 B 2x 2 1 1 s2x 2 1d2 1 Dx 1 E | C | x 2 1 3 1 Fx 1 G sx 2 1 3d2 5. (a) A x 1 B x 2 1 1 Cx 1 D x 2 1 1 1 Ex 1 F sx 2 1 1d2

(b) 1 1 A x 2 2 1 B x 1 3 7. ln |x 2 1| 2 ln |x 1 4| 1 C 9. 1 2 ln | 2x 1 1| 1 2 ln| x 2 1| 1 C 11. 2 ln 3 2 13. 21 | a ln | x| 1 1 | a ln | x 2 a| 1 C 15. 1 2 x 2 1 x 1 ln | x 2 1| 1 C 17. 27 | 5 ln 2 2 9 | 5 ln 3 (or 9 | 5 ln 8 | 3) 19. 1 2 2 5 ln 2 1 3 ln 3 (or 1 2 1 ln 27 32) 21. 1 4Fln | t1 1| 2 t 1 1 2 ln | t 2 1| 2 | 1 | 1 t 2 1G 1 C 23. ln | x 2 1| 2 1 2 lnsx 2 1 9d 2 1 3 tan21sxy3d 1 C 25. 5 | 2 2 ln 2 2 ln 3 (or 5 | 2 2 ln 6) 27. 22 ln | x 1 1| 1 lnsx 2 1 1d 1 2 tan21x 1 C 29. 1 2 lnsx 2 1 1d 1 tan21x 2 1 2 tan21sxy2d 1 C

31. 1 2 lnsx 2 1 2x 1 5d 1 3 2 tan21S x 1 1 2 D 1 C 33. 1 | 3 ln | x 2 1| 2 1 | 6 lnsx 2 1 x 1 1d 2 1 s3 tan21 2x 1 1 s3 1 C

35. 1 | 4 ln 8 | 3 37. 2 ln | x| 1 3 2 lnsx 2 1 1d 1 1 2 tan21x 1 x 2sx 2 1 1d 1 C 39. 7 8s2 tan21S x 2 2 s2 D 1 3x 2 8 4sx 2 2 4x 1 6d 1 C 41. 2 tan21sx 2 1 1 C 43. 22 ln sx 2 2 sx 1 2 ln(sx 1 1) 1 C

APPENDIX H Answers to Odd-Numbered Exercises A99

45. 3 | 10sx 2 1 1d5y3 2 3 | 4sx 2 1 1d2y3 1 C 47. 2sx | 1 3s | 3 x | 1 6s | 6 x | 1 6 ln | s | 6 x | 2 1| 1 C 49. 4 ln |sx 2 2| 2 2 ln |sx 2 1| 1 C 51. ln se x 1 2d2 e x 1 1 1 C 53. ln | tan t 1 1| 2 ln | tan t 1 2| 1 C 55. x 2 lnse x 1 1d 1 C 57. (x 2 1 2) lnsx 2 2 x 1 2d 2 2x 1 s7 tan21S 2x 2 1 s7 D 1 C 59. 2 1 2 ln 3 < 20.55

61. 1 2 lnZ x 2 2 x Z 1 C 65. 1 5 ln Z 2 tansxy2d 2 1 tansxy2d 1 2 Z 1 C 67. 4 ln 2 3 1 2 69. 21 1 11 3 ln 2 71. t −ln 10,000 P 1 11 ln P 2 9000 1000 73. (a) 24,110 4879 1 5x 1 2 2 668 323 1 2x 1 1 2 9438 80,155 1 3x 2 7

1 1 260,015 22,098x 1 48,935 x 2 1 x 1 5 (b) 4822 | 4879 ln | 5x 1 2| 2 334 | 323 ln | 2x 1 1|

2 3146 80,155 ln | 3x 2 7| 1 11,049 260,015 lnsx 2 1 x 1 5d

1 75,772 260,015s19 tan21 2x 1 1 s19 1 C

The CAS omits the absolute value signs and the constant of integration. 77. 1 a nsx 2 ad 2 1 a nx 2 1 an21x 2 2 ∙∙∙2 1 ax n EXERCISES 7.5 ■ PAGE 521 1. (a) 1 2 lns1 1 x 2d 1 C (b) tan21x 1 C (c) 1 | 2 ln |1 1 x| 2 1 | 2 ln |1 2 x| 1 C 3. (a) 1 2sln xd2 1 C (b) x ln s2xd 2 x 1 C (c) 1 | 2x 2 ln x 2 1 | 4x 2 1 C 5. (a) 1 2 ln | x 2 3| 2 1 2 ln | x 2 1| 1 C (b) 2 1 x 2 2 1 C (c) tan21sx 2 2d 1 C 7. (a) 1 3e x 3 1 C (b) e xsx 2 2 2x 1 2d 1 C (c) 1 2e x 2sx 2 2 1d 1 C 9. 2lns1 2 sin xd 1 C 11. 32 3 ln 2 2 28 9 13. ln y flnsln yd 2 1g 1 C 15. 1 6 tan21( 1 3 x 2) 1 C 17. 4 | 5 ln 2 1 1 | 5 ln 3 (or 1 | 5 ln 48) 19. 1 2 sec21x 1 sx 2 2 1 2x 2 1 C 21. 21 4 cos4x 1 C 23. x sec x 2 ln | sec x 1 tan x| 1 C 25. 1 4 2 27. eex 1 C 29. sx 1 1d arctan sx 2 sx 1 C 31. 4097 45 33. 4 2 ln 4 35. x 2 lns1 1 e xd 1 C 37. x ln(x 1 sx 2 2 1) 2 sx 2 2 1 1 C 39. sin21x 2 s1 2 x 2 1 C 41. 2 sin21S x 1 1 2 D 1 x 1 1 2 s3 2 2x 2 x 2 1 C 43. 0 45. 1 4 47. ln | sec 2 1| 2 ln | sec | 1 C 49. tan 2 1 2 2 2 ln | sec | 1 C 51. 2 3 tan21sx 3y2d 1 C 53. 2 3x 3y2 2 x 1 2sx 2 2 lns1 1 sx d 1 C 55. ln | x 2 1| 2 3sx 2 1d21 2 3 2sx 2 1d22 2 1 3sx 2 1d23 1 C 57. ln Z s4x 1 1 2 1 s4x 1 1 1 1 Z 1 C 59. 2ln Z s4x 2 1 1 1 1 2x Z 1 C 61. 1 | m x 2 cosh mx 2 2 | m2 x sinh mx 1 2 m3 cosh mx 1 C 63. 2 ln sx 2 2 ln(1 1 sx ) 1 C 65. 3 | 7sx 1 cd7y3 2 3 | 4csx 1 cd4y3 1 C 67. 1 32 ln Z x 2 2 x 1 2 Z 2 1 16 tan21S x 2D 1 C 69. csc 2 cot 1 C or tans y2d 1 C 71. 2(x 2 2sx | 1 2)esx | 1 C 73. 2tan21scos2xd 1 C 75. 2 3fsx 1 1d3y2 2 x 3y2g 1 C 77. s2 2 2ys3 1 ln(2 1 s3) 2 ln(1 1 s2) 79. e x 2 lns1 1 e xd 1 C 81. 2s1 2 x 2 1 1 2sarcsin xd2 1 C 83. ln | ln x 2 1| 1 C 85. 2sx 2 2ds1 1 e x 1 2 ln s1 1 e x 1 1 s1 1 e x 2 1 1 C

87. 1 | 3 x sin3x 1 1 | 3 cos x 2 1 | 9 cos3x 1 C 89. 2s1 1 sin x 1 C 91. 2s2 93. (3 2 s3 )y2 or 1 2 s1 2 ss3y2d 95. xe x 2 1 C

EXERCISES 7.6 ■ PAGE 527 1. 2 5 | 21 3. 1 | 2x 2 sin21sx 2d 1 1 | 2 s1 2 x 4 | 1 C 5. 1 | 4y 2s4 1 y 4 | 2 ln(y 2 1 s4 1 y 4 | ) 1 C 7. 8 arctan 4 2 1 | 4 ln(1 1 1 | 16 2) 9. 1 6 ln Z sin x 2 3 sin x 1 3 Z 1 C 11. 2s9x 2 1 4 x 1 3 ln(3x 1 s9x 2 1 4 ) 1 C 13. 5y16 15. 2sx arctan sx 2 lns1 1 xd 1 C 17. 2ln | sinhs1/yd| 1 C 19. 2y 2 1 8 s6 1 4y 2 4y 2 1 7 8 sin21S 2y 2 1 s7 D 2 1 12s6 1 4y 2 4y 2d3y2 1 C 21. 1 9 sin3x f3 lnssin xd 2 1g 1 C

A100 APPENDIX H Answers to Odd-Numbered Exercises

23. 2ln(cos2 1 scos4 1 4 ) 1 C 25. 1 8e 2x(4x 3 2 6x 2 1 6x 2 3) 1 C 27. 1 15 sin y (3 cos4y 1 4 cos2y 1 8) 1 C 29. 21 | 2x 22 cos21sx 22d 1 1 | 2s1 2 x 24 1 C 31. se 2x 2 1 2 cos21se2xd 1 C 33. 1 | 5 ln | x 5 1 sx 10 2 2 | | 1 C 35. 3 | 8 2 39. 1 | 3 tan x sec2x 1 2 | 3 tan x 1 C 41. 1 4xsx 2 1 2dsx 2 1 4 2 2 ln(sx 2 1 4 1 x) 1 C 43. 1 | 4 cos3x sin x 1 3 | 8x 1 3 | 8 sin x cos x 1 C 45. 2ln| cos x| 2 1 2 tan2x 1 1 4 tan4x 1 C 47. (a) 2lnZ 1 1 s1 2 x 2 x Z 1 C; both have domain s21, 0d ø s0, 1d

EXERCISES 7.7 ■ PAGE 539 1. (a) L2 −6, R2 −12, M2 < 9.6 (b) L2 is an underestimate, R2 and M2 are overestimates. (c) T2 −9 , I (d) Ln , Tn , I , Mn , Rn 3. (a) T4 < 0.895759 (underestimate) (b) M4 < 0.908907 (overestimate); T4 , I , M4 5. (a) M6 < 3.177769 , EM < 20.036176 (b) S6 < 3.142949 , ES < 20.001356 7. (a) 1.116993 (b) 1.108667 (c) 1.111363 9. (a) 1.777722 (b) 0.784958 (c) 0.780895 11. (a) 10.185560 (b) 10.208618 (c) 10.201790 13. (a) 22.364034 (b) 22.310690 (c) 22.346520 15. (a) 0.243747 (b) 0.243748 (c) 0.243751 17. (a) 8.814278 (b) 8.799212 (c) 8.804229 19. (a) T8 < 0.902333, M8 < 0.905620 (b) | ET| < 0.0078, | EM| < 0.0039 (c) n −71 for Tn, n −50 for Mn 21. (a) T10 < 1.983524, ET < 0.016476; M10 < 2.008248, EM < 20.008248; S10 < 2.000110, ES < 20.000110 (b) | ET| < 0.025839, | EM| < 0.012919, | ES| < 0.000170 (c) n −509 for Tn, n −360 for Mn, n −22 for Sn 23. (a) 2.8 (b) 7.954926518 (c) 0.2894 (d) 7.954926521 (e) Actual error is much smaller. (f) 10.9 (g) 7.953789422 (h) 0.0593 (i) Actual error is smaller. (j) n > 50 25. n | Ln | Rn | Tn | Mn

5 | 0.742943 | 1.286599 | 1.014771 | 0.992621 10 | 0.867782 | 1.139610 | 1.003696 | 0.998152 20 | 0.932967 | 1.068881 | 1.000924 | 0.999538 n | EL | ER | ET | EM

5 | 0.257057 | 20.286599 | 20.014771 | 0.007379 10 | 0.132218 | 20.139610 | 20.003696 | 0.001848 20 | 0.067033 | 20.068881 | 20.000924 | 0.000462

Observations are the same as those following Example 1. 27. n | Tn | Mn | Sn

6 | 6.695473 | 6.252572 | 6.403292 12 | 6.474023 | 6.363008 | 6.400206

n | ET | EM | ES

6 20.295473 | 0.147428 | 20.003292 12 20.074023 | 0.036992 | 20.000206

Observations are the same as those following Example 1. 29. (a) 19 (b) 18.6 (c) 18.6 31. (a) 14.4 (b) 0.5 33. 21.6 Degrees Celsius 35. 18.8 mys 37. 10,177 megawatt-hours 39. (a) 190 (b) 828 41. 28 43. 59.4 45.

0 x y 1

0.5 | 1 | 1.5 | 2

EXERCISES 7.8 ■ PAGE 549 Abbreviations: C, convergent; D, divergent 1. (a), (c) Infinite discontinuity (b), (d) Infinite interval 3. 1 2 2 1ys2t 2d; 0.495, 0.49995, 0.4999995; 0.5 5. 1 7. 1 2 9. D 11. 2 13. 21 4 15. 11 6 17. 1 2 19. 0 21. D 23. D 25. ln 2 27. 21 4 29. D 31. 2y8 33. 2 35. D 37. 32 3 39. D 41. 9 2 43. D 45. 21 4 47. 22ye 49. 1ye | 51. 1 | 2 ln 2

x y

0 1 x=1 y=e_x 2

0 3 y= 1 ˛+x

APPENDIX H Answers to Odd-Numbered Exercises A101

53. Infinite area 20

0 π 2 y=sec@x

55. (a) t y t 1 fssin2xdyx 2g dx 2 0.447453 5 0.577101 10 0.621306 100 0.668479 1,000 0.672957 10,000 0.673407

It appears that the integral is convergent. (c) 1

0.1 1 10 ©=sin@x ≈ ƒ= 1 ≈

57. C 59. D 61. D 63. D 65. D 67. 69. p , 1, 1ys1 2 pd 71. p . 21, 21ysp 1 1d2 75. 77. s2GMyR 79. (a) 1

0 | 700 | t (in hours) y

y=F(t)

(b) The rate at which the fraction Fstd increases as t increases (c) 1; all bulbs burn out eventually

81.  − cN sk 1 d 83. 1000 85. (a) Fssd −1ys, s . 0 (b) Fssd −1yss 2 1d, s . 1 (c) Fssd −1ys 2, s . 0 91. C −1; ln 2 93. No

# CHAPTER 7 REVIEW  ■  PAGE 553

True-False Quiz 1. True 3. False 5. False 7. False 9. False 11. True 13. (a) True (b) False 15. False 17. False Exercises 1. 7 2 1 ln 2 3. e sin x 1 C 5. ln| 2t 1 1| 2 ln| t 1 1| 1 C 7. 2 15 9. 2cossln td 1 C 11. 1 4x 2f2sln xd2 2 2 ln x 1 1g 1 C 13. s3 2 1 3 15. 3e s 3 xsx 2y3 2 2x 1y3 1 2d 1 C 17. 1 6f2x 3 tan21x 2 x 2 1 lns1 1 x 2dg 1 C 19. 21 | 2 ln | x| 1 3 | 2 ln | x 1 2| 1 C 21. x sinh x 2 cosh x 1 C 23. ln | x 2 2 1 sx 2 2 4x | 1 C 25. 1 18 lns9x 2 1 6x 1 5d 1 1 9 tan21f1 2(3x 1 1)g 1 C 27. s2 1 lnss2 1 1d 29. ln Z sx 2 1 1 2 1 x Z 1 C 31. 2cos(s1 1 x 2 ) 1 C 33. 3 2 lnsx 2 1 1d 2 3 tan21x 1 s2 tan21(xys2 ) 1 C 35. 2 5 37. 0 39. 6 2 3 2

41. x s4 2 x 2 2 sin21S x 2D 1 C 43. 4s1 1 sx | 1 C 45. 1 | 2 sin 2x 2 1 | 8 cos 4x 1 C 47. 1 | 8e 2 1 | 4 49. tan21( 1 2se x 2 4 ) 1 C 51. 1 36 53. D 55. 4 ln 4 2 8 57. 24 3 59. y4 61. sx 1 1d lnsx 2 1 2x 1 2d 1 2 arctansx 1 1d 2 2x 1 C

2 _4

_2 4 F

f

63. 0 65. 1 4s2x 2 1ds4x 2 2 4x 2 3 2 ln | 2x 2 1 1 s4x 2 2 4x 2 3 | 1 C 67. 1 2 sin xs4 1 sin2x 1 2 ln(sin x 1 s4 1 sin2x ) 1 C 71. No 73. (a) 1.925444 (b) 1.920915 (c) 1.922470 75. (a) 0.01348, n > 368 (b) 0.00674, n > 260 77. 13.7 km 79. (a) 3.8 (b) 1.786721, 0.000646 (c) n > 30 81. (a) D (b) C 83. 2 85. 3 16 2

PROBLEMS PLUS ■ PAGE 557 1. About 4.7 centimeters from the center 3. 0 9. f sd −2y2 13. sb ba2ad1ysb2ade21 15. 1 8 2 1 12 17. 2 2 sin21(2ys5)

A102 APPENDIX H Answers to Odd-Numbered Exercises

# CHAPTER 8

EXERCISES 8.1 ■ PAGE 565

1. 4s5 | 3. y | 0 s1 1 9x4 | 2 dx 5. y 4 1Î1 1S1 2 1 xD 2 dx

7. y y2 0 s1 1 cos2y | dy 9. 2s3 2 2 | 3 11. 5 | 3 13. 59 | 24 15. 1 2 fln(1s3) 2 ln(s2 2 1)g 17. ln(s2 1 1) 19. 32 | 3 21. 3 | 4 1 1 2 ln 2 23. ln 3 2 1 2 25. s2 1 ln(1 1 s2 ) 27. 10.0556 29. 3.0609 31. 1.0054 33. 15.498085; 15.374568 35. (a), (b)

L1 −4, L2 < 6.43, L4 < 7.50 (c) y 4 0 s1 1 f4s3 2 xdys3s4 2 xd2y3dg2 dx (d) 7.7988 37. s1 1 e 4 2 ln(1 1 s1 1 e 4 ) 1 2 2 s2 1 ln(1 1 s2 ) 39. 6 41. ssxd −2 27fs1 1 9xd3y2 2 10s10g 43. ssxd −2s2 | (s1 1 x | 2 1) 45. 209.1 m 47. 62.55 cm 49. 7.42 m above the ground 53. 12.4

EXERCISES 8.2 ■ PAGE 573 1. (a) y | 1 2 s | 8 | 3 xs1 1 1 | 9 x24y3 | dx (b) y | 1 2ys1 1 9y 4 dy | 2 3. (a) y | 0 se x 2 1ds1 1 1 | ln 3 | 4e2x | dx (b) y 1 0 2yÎ1 1 4 s2y 1 1d2 dy 5. (a) y 8 1 2xÎ1 1 16 x 4 dx (b) y 4 1y2 8 y Î1 1 16 y 4 dy 7. (a) y y2 0 2xs1 1 cos2x dx (b) y 2 1 2 sin21sy 2 1dÎ1 1 1 2y 2 y 2 dy 9. 1 | 27(145s145 | 2 1) 11. 1 | 6(17s17 | 2 5s5 | )

13. s5 1 4 lnS 1 1 s5 2 D 15. 21 2 17. 3712 15

19. a 2 21. y 1 21 2e2x2s1 1 4x 2 e22x2 dx ; 11.0753 23. y 1 0 2sy 1 y3ds1 1 s1 1 3y2d2 dy ; 13.5134 25. y | 1 2y s1 1 f2y 1 | 4 | s1yydg2 dy ; 286.9239 27. 1 4 f4 ln(s17 1 4) 2 4 ln(s2 | 1 1) 2 s17 | 1 4s2 | g 29. 1 6fln(s10 1 3) 1 3s10g 31. 1,230,507 35. (a) 1 | 3a 2 (b) 56 | 45s3 | a 2 37. (a) 2Fb 2 1 a 2b sin21(sa 2 2 b 2 ya) sa 2 2 b 2 G (b) 2a2 1 2ab 2 sa 2 2 b 2 ln a 1 sa 2 2 b 2 b 39. (a) y b a 2fc 2 f sxdgs1 1 f f 9sxdg2 dx (b) y 4 0 2 (4 2 sx)s1 1 1ys4xd dx < 80.6095 41. 4 2r 2 45. Both equal y a (e | b | xy2 1 e | 2xy2)2 dx.

EXERCISES 8.3 ■ PAGE 584 1. (a) 915.5 kgym2 (b) 8340 N (c) 2502 N 3. 31136 N 5. 2.36 3 10 7 N 7. 470,400 N 9. 1793 kg 11. 2 3 ah2 13. 9450 N 15. (a) 314 N (b) 353 N 17. (a) 4.93104 N (shallow end), < 3 105 N (deep end), and < 4.2 3 105 N (one of the sides) (b) 3.93106 N (bottom of the pool) 19. 8372 kg 21. 330; 22 23. 23; 220; s21, 1.15d 25. ( 2 3, 4 | 3) 27. ( 3 | 2, 3 | 5) 29. ( 9 | 20, 9 | 20) 31. ( 2 3 | 2 s3 , 3 | 8 s3 ) 33. ( 8 | 5, 21 | 2) 35. S 28 3s 1 2d , 10 3s 1 2dD 37. (21 5, 212 35)

41. (0, 1 12) 45. 1 3r 2h 47. S 8 , 8 D 49. 4 2rR

EXERCISES 8.4 ■ PAGE 590 1. $21,104 3. $140,000; $60,000 5. $11,332.78 7. p −25 2 1 30 x; $1500 9. $6.67 11. $55,735 13. (a) 3800 (b) $324,900 15. 2 3(16s2 2 8) < $9.75 million 17. $65,230.48 19. s1 2 kdsb 22k 2 a 22kd s2 2 kdsb12k 2 a12kd 21. 1.19 3 1024 cm3ys 23. 6.59 Lymin 25. 5.77 Lymin

EXERCISES 8.5 ■ PAGE 598 1. (a) The probability that a randomly chosen tire will have a lifetime between 50,000 and 65,000 kilometers (b) The probability that a randomly chosen tire will have a lifetime of at least 40,000 kilometers 3. (a) f sxd > 0 for all x and y ` 2` f sxd dx −1 (b) 17 81 5. (a) 1y (b) 1 2 7. (a) f sxd > 0 for all x and y ` 2` f sxd dx −1 (b) 5 11. (a) 0.465 (b) 0.153 (c) About 4.8 s 13. (a) 19 32 (b) 40 min 15. 36% 17. (a) 0.0668 (b) <5.21% 19. <0.9545

APPENDIX H Answers to Odd-Numbered Exercises A103

21. (b) 0; a0 (c) 1x1010

0 4x10–10 (d) 1 2 41e28 < 0.986 (e) 3 2a0

# CHAPTER 8 REVIEW  ■  PAGE 600

True-False Quiz 1. True 3. False 5. True 7. True Exercises 1. 1 | 54(109s109 | 2 1) 3. 53 | 6 5. (a) 3.5121 (b) 22.1391 (c) 29.8522 7. 3.8202 9. 124 5 11. 6533 N 13. ( 4 3, 4 3) 15. (8 5, 1) 17. 2 2 19. $7166.67 21. (a) f sxd > 0 for all x and y ` 2` f sxd dx −1 (b) <0.3455 (c) 5; yes 23. (a) 1 2 e23y8 < 0.313 (b) e25y4 < 0.287 (c) 8 ln 2 < 5.55 min

PROBLEMS PLUS ■ PAGE 602 1. 2 | 3 2 1 | 2s3 3. (a) 2rsr 6 dd (b) < 8.69 3 106 km2 (c) < 2.03 3 108 km2 5. (a) Pszd −P0 1 t y | 0 sxd dx | z (b) sP0 2 0tHdsr 2d 1 0tHe LyH y r 2r e xyH 2sr 2 2 x 2 dx 7. Height s2 | b, volume (28 | 27 s6 2 2)b 3 9. 0.14 m 11. 2y; 1y 13. s0, 21d

# CHAPTER 9

EXERCISES 9.1 ■ PAGE 610 1. drydt −kyr 3. dvydt −ksM 2 vd 5. dyydt −ksN 2 yd 7. Yes 9. No 11. Yes 15. (a) 1 2, 21 17. (d) 19. (a) It must be either 0 or decreasing (c) y −0 (d) y −1ysx 1 2d 21. (a) 0 , P , 4200 (b) P . 4200 (c) P −0, P −4200 25. (a) III (b) I (c) IV (d) II 27. (a) At the beginning; stays positive, but decreases (c)

0 M P(t)

t P(0)

29. It approaches 0 as c approaches cs.

EXERCISES 9.2 ■ PAGE 619 1. (a)

_2 | _1 | 0 | 1 | 2 | x 0.5 1.0 1.5 2.0 y

(i) (ii) (iii) (iv)

(b) y −0.5, y −1.5 3. III 5. IV

7. y

0 x 4

2 _2 2 (c) y(0)=3.5 (b) y(0)=2.5 (a) y(0)=1

9.

_3 | 0 | 3 | x

_3 3 y

A104 APPENDIX H Answers to Odd-Numbered Exercises

11. y

_3 | 3 | x 3

_3 13. y

_3 | 3 | x 3

_3

15. 4

_3 | 0 | 2

17. y

0

_2 _1 | 1 | t 2 c=3

c=_3 c=_1 c=1 22 < c < 2; 22, 0, 2

19. (a) (i) 1.4 (ii) 1.44 (iii) 1.4641 (b) y

0 | 0.1 | 0.2 | 0.3 | 0.4 | x y=´ h=0.1 h=0.2 h=0.4

1.0 1.1 1.2 1.3 1.4 1.5 Underestimates

(c) (i) 0.0918 (ii) 0.0518 (iii) 0.0277 It appears that the error is also halved (approximately). 21. 21, 23, 26.5, 212.25 23. 1.7616 25. (a) (i) 3 (ii) 2.3928 (iii) 2.3701 (iv) 2.3681 (c) (i) 20.6321 (ii) 20.0249 (iii) 20.0022 (iv) 20.0002 It appears that the error is also divided by 10 (approximately). 27. (a), (d) (b) 3

Q

0 2

2 | 4 | t 4 6 (c) Yes, Q −3

 (e) 2.77 C

EXERCISES 9.3 ■ PAGE 626 1. y −21ysx 3 1 Cd, y −0 3. y −( 1 4x 2 1 C)2, y −0 5. y −6sx 2 1 2 ln | x| 1 C 7. e y 2 y −2x 1 sin x 1 C 9. p −Kest3y3d2t 2 1 11. sin 1 cos −21 2e2t 2 1 C 13. y −2ln(1 2 1 2x 2) 15. A −b3e b sin br 17. u −2st 2 1 tan t 1 25 19. 1 | 2y 2 1 1 | 3s3 1 y 2d3y2 −1 | 2x 2 ln x 2 1 | 4x 2 1 41 12 21. y −sx 2 1 4 23. y −Ke x 2 x 2 1 25. (a) sin21y −x 2 1 C (b) y −sinsx 2d, 2sy2 | < x < sy2 | (c) No 1

0 y=sin (≈)

_œ„„„ | _œ | π/2 | œ | π/2 | „„„

27. cos y −cos x 2 1 5

2.5 0 2.5

29. (a), (c)

_3 | 0 | 3 | x

_3 3 y (b) y − 1 K 2 x

APPENDIX H Answers to Odd-Numbered Exercises A105

31. y −Cx 2 4

4

_4 _4

33. x 2 2 y2 −C ≈-¥=C

xy=k 4 4

_4

_4

35. y −1 1 e22sx2y2d 37. y −( 1 2 x 2 1 2) 2

39. Qstd −3 2 3e24t; 3 41. Pstd −M 2 Me2kt; M 43. (a) x −a 2 4 (kt 1 2ysa | ) | 2

(b) t − 2 ksa 2 b Stan21Î b a 2 b 2 tan21Î b 2 x a 2 b D 45. (a) Cstd −sC0 2 rykde2kt 1 ryk (b) ryk; the concentration approaches ryk regardless of the value of C0. 47. (a) 15e2ty100 kg (b) 15e20.2 < 12.3 kg 49. About 4.9% 51. tyk 53. (a) L1 −KL k 2 (b) B −KV 0.0794 55. (a) dAydt −ksA sM 2 Ad (b) Astd −MS Ce sM kt 2 1 Ce sM kt 1 1D 2 , where C −sM 1 sA0 sM 2 sA0 and

A0 −As0d 57. (b) ve −s2tR (c) ve < 11,173 mys < 11.2 kmys

EXERCISES 9.4 ■ PAGE 638 1. (a) 1200; 0.04 (b) Pstd − 1200 1 1 19e20.04t (c) 87 3. (a) 100; 0.05 (b) Where P is close to 0 or 100; on the line P −50; 0 , P0 , 100; P0 . 100 (c) P¸=140 P¸=120

P¸=80

P¸=40 P¸=20 P¸=60

0 t P

20 | 40 | 60 150

100

50 Solutions approach 100; some increase and some decrease, some have an inflection point but others don’t; solutions with P0 −20 and P0 −40 have inflection points at P −50. (d) P −0, P −100; other solutions move away from P −0 and toward P −100. 5. (a) 3.23 3 107 kg (b) <1.55 years 7. 9000 9. (a) dP dt − 1 305 PS1 2 P 20D (b) 6.24 billion (c) 7.57 billion; 13.87 billion 11. (a) dy dt −kys1 2 yd (b) y − y0 y0 1 s1 2 y0de2kt (c) 3:36 PM 15. (a) 1300

0 50 900 t (years since 1970) P (thousands)

(b) f std − 345.5899 1 1 7.9977e20.2482t

(c) Pstd −900 1 345.5899 1 1 7.9977e20.2482t 1300

0 50 900 t (years since 1970) P (thousands)

(d) Population approaches 1.246 million 17. (a) Pstd −m k 1SP0 2 m kDe kt (b) m , kP0 (c) m −kP0, m . kP0 (d) Declining 19. (a) Fish are caught at a rate of 15 per week. (b) See part (d). (c) P −250, P −750

(d)

0 t P

40 | 80 | 120 1200

800

400 0 , P0 , 250: P l 0; P0 −250: P l 250; P0 . 250: P l 750

A106 APPENDIX H Answers to Odd-Numbered Exercises

(e) Pstd −250 2 750ke ty25 1 2 ke ty25

0 120 1200 P

t where k −1 11, 21 9

21. (b)

0 t P

60 | 80 | 100 1400

800

400

40 20 600

200 1200 1000 	0 , P0 , 200: P l 0;  P0 −200: P l 200; P0 . 200: P l 1000; P −200, P −1000

(c) Pstd −msM 2 P0d 1 MsP0 2 mde sM2mdskyMdt M 2 P0 1 sP0 2 mde sM2mdskyMdt 23. (a) Pstd −P0e skyrdfsinsrt 2 d 1 sin g (b) Does not exist

EXERCISES 9.5 ■ PAGE 646 1. No 3. Yes; du dt 2 e t st u −2st 5. y −1 1 Ce2x 7. y −x 2 1 1 Ce2x 9. y −2 3sx 1 Cyx 11. y −x 2sln x 1 Cd 13. y −1 3t23s1 1 t 2d3y2 1 Ct23 15. y −e2sin x y x e sin x dx 1 Ce2sin x 17. y −x2 1 3yx 19. y −1 | x ln x 2 1 | x 1 3 x 2 21. u −2t 2 1 t 3 23. y −2x cos x 2 x 25. y −sx 2 1de x 1 C x 2 5

_5 3 _3

C=_1 C=_1 C=_3 C=_3 C=1 C=3 C=3 C=5 C=5 C=7 C=7

C=_5 C=_5

29. y −6SCx 4 1 2 5xD 21y2

31. (a) Istd −4 2 4e25t (b) 4 2 4e21y2 < 1.57 A 33. Qstd −3s1 2 e24td, Istd −12e24t 35. Pstd −M 1 Ce2kt

0 M P(t)

t P(0)

37. y −2 5s100 1 2td 2 40,000s100 1 2td23y2; 0.2275 kgyL 39. (b) mtyc (c) smtycdft 1 smycde2ctymg 2 m 2tyc 2 41. (b) Pstd − M 1 1 MCe2kt

EXERCISES 9.6 ■ PAGE 653 1. (a) x −predators, y −prey; growth is restricted only by predators, which feed only on prey. (b) x −prey, y −predators; growth is restricted by carrying capacity and by predators, which feed only on prey. 3. (a) Competition (b) (i) x −0, y −0: zero populations (ii) x −0, y −400: In the absence of an x-population, the y-population stabilizes at 400. (iii) x −125, y −0: In the absence of a y-population, the x-population stabilizes at 125. (iv) x −50, y −300: Both populations are stable. 5. (a) The rabbit population starts at about 300, increases to 2400, then decreases back to 300. The fox population starts at 100, decreases to about 20, increases to about 315, decreases to 100, and the cycle starts again. (b)

0 t R

2000

t¡ 1000 F

200

t™t£ 1500

500 2500 300

100 R F

7.

0 Species 1 Species 2

50 200

100

50

100 | 150 | 200 | 250 t=3

t=0, 5 150

t=1 t=2

t=4

9. (b) 160

3000 0 W

R 11. (a) Population stabilizes at 5000. (b) (i) W −0, R −0: Zero populations (ii) W −0, R −5000: In the absence of wolves, the rabbit population is always 5000. (iii) W −64, R −1000: Both populations are stable. (c) The populations stabilize at 1000 rabbits and 64 wolves.

APPENDIX H Answers to Odd-Numbered Exercises A107

(d)

0 t R

1000 W

40 1500

500 60

20 80 W

R

# CHAPTER 9 REVIEW  ■  PAGE 656

True-False Quiz 1. True 3. False 5. True 7. False 9. True

Exercises 1. (a) 6

0 | 1 | t y

2 4

(i) (ii) (iv) (iii)

(b) 0 < c < 4; y −0, y −2, y −4 3. (a)

0 x y

_2 | _1 | 1 | 2 1 2

3 _3 3 ys0.3d < 0.8

(b) 0.75676 (c) y −x and y −2x; there is a loc max or loc min. 5. y −( 1 2x 2 1 C)e2sin x 7. y −6slnsx 2 1 2x 3y2 1 Cd 9. rstd −5et2t 2 11. y −1 2xsln xd2 1 2x 13. x −C 2 1 2y2 15. (a) Pstd − 2000 1 1 19e20.1t ; <560 (b) t −210 ln 2 57 < 33.5 17. (a) Lstd −L` 2 fL` 2 Ls0dge2kt (b) Lstd −53 2 43e20.2t 19. 15 days 21. k ln h 1 h −s2RyVdt 1 C 23. (a) Stabilizes at 200,000 (b) (i) x −0, y −0: Zero populations (ii) x −200,000, y −0: In the absence of birds, the insect population is always 200,000. (iii) x −25,000, y −175: Both populations are stable. (c) The populations stabilize at 25,000 insects and 175 birds. (d)

0 t x

35,000

15,000 y

150 25,000

5,000 45,000 200

100 250 (insects) (birds)

50 birds

insects

PROBLEMS PLUS ■ PAGE 659 1. f sxd −610e x 5. y −x 1yn 7. 20°C 9. (b) f sxd −x 2 2 L 2 4L 2 L 2 lnS x LD (c) No 11. (a) 9.5 h (b) 2,700 < 8482 m2; 471 m2yh (c) 5.5 h 13. x 2 1 sy 2 6d2 −25 15. y −Kyx, K ± 0

# CHAPTER 10

EXERCISES 10.1 ■ PAGE 668 1. (2, 1 3), s0, 1d, s0, 3d, s2, 9d, s6, 27d 3. y

0 x 1 1

_1 _1 _3

_3 _2 _2 t=2, (_3, 0) t=1, (0, 1)

t=0, (1, 0)

t=_1, (0, _3)

5. y

x 1

0 | 1 | 2 | 3 | 4 | 5 2 3 4 5

t=3 (5, 3.125) t=_3, (3.125, 5)

t=0 (1, 1) t=1 (1, 1.5)

t=_1, (1.5, 1)

7. (a) y

0 _5 | 5 | x 2

t=_4, (_9, _1) t=0, (_1, 1)

t=_2, (_5, 0) t=2, (3, 2) t=4, (7, 3) (b) y −1 4x 1 5 4

A108 APPENDIX H Answers to Odd-Numbered Exercises

9. (a) y

0 x _2 2

_4 4

4

_2 2 6 t=1, (_2, 3) t=_1, (_2, 1) t=3, (6, 5)

t=_3, (6, _1) (b) x −y 2 2 4y 1 1, 21 < y < 5

11. (a) y

0 x (0, 1) t=0 (1, 0) t=1

(2, _3) t=4 (b) y −1 2 x 2, x > 0

13. (a) x 2 1 y 2 −9, y > 0 (b)

0 3 3 y

x _3

15. (a) y −1yx 2, 0 , x < 1 (b) y

0 x 1 1

17. (a) y −1yx, x . 0 | (b) | y

0 x 1 1

19. (a) y −e xy2, x > 0 (b) y

0 x 1 1 21. (a) x 1 y −1, 0 < x < 1 (b) y

0 x 1 1

23. 2 seconds; clockwise 25. Moves counterclockwise along the circle sx 2 5d2 1 s y 2 3d2 −4 from s3, 3d to s7, 3d 27. Moves 3 times clockwise around the ellipse sx 2y25d 1 sy 2y4d −1, starting and ending at s0, 22d 29. It is contained in the rectangle described by 1 < x < 4 and 2 < y < 3. 31. y

0 1 | 2 | x 1

_1 t=0 (0, 0) t=_1 (1, 1)

t=1 (1, _1) 33. y

0 x 1 1 t=_1, 1 (0, 1)

t=0 (1, 0)

35. π

_π 4 _4

37. (b) x −22 1 5t, y −7 2 8t, 0 < t < 1 39. One option: x −5 sinsty2d, y −5 cossty2d where t is time in seconds 41. (a) x −2 cos t, y −1 2 2 sin t, 0 < t < 2 (b) x −2 cos t, y −1 1 2 sin t, 0 < t < 6 (c) x −2 cos t, y −1 1 2 sin t, y2 < t < 3y2 45. (b) y

0 x 1 1 y

0 x 1 1

y

0 x 1 1 y

0 x 1 1 (i)

(iii) (ii)

(iv)

APPENDIX H Answers to Odd-Numbered Exercises A109

47. The curve y −x 2y3 is generated in (a). In (b), only the portion with x > 0 is generated, and in (c) we get only the portion with x . 0.

49. y

0 x y

x d<r

d>r

51. x −a cos , y −b sin ; sx 2ya 2d 1 sy 2yb 2d −1, ellipse 53. y

0 x 2a

55. (a) No (b) Yes; s6, 11d when t −1 57. (a) s0, 0d; t −1, t −21 (b) s21, 21d; t −1 1 s5 2 , t −1 2 s5 2 59. For c −0, there is a cusp; for c . 0, there is a loop whose size increases as c increases. 3

0 1.5

_3 c=_1 c=0 0 1.5 1

_1 c=1 1 2 c=

61. The curves roughly follow the line y −x and start having loops when a is between 1.4 and 1.6 (more precisely, when a . s2 ); the loops increase in size as a increases. 63. As n increases, the number of oscillations increases; a and b determine the width and height.

EXERCISES 10.2 ■ PAGE 679 1. 6t 2 1 3, 4 2 10t, 4 2 10t 6t 2 1 3 3. etst 1 1d, 1 1 cos t, 1 1 cos t etst 1 1d 5. ln 2 2 1 4

7. y −2x 9. y −1 2x 1 3 2 11. y −2x 1 5 4 13. y −3x 1 3 5

0 3 _2 (0, 3)

15. 2t 1 1 2t , 2 1 4t 3, t , 0 17. e22ts1 2 td, e23ts2t 2 3d, t . 3 2 19. t 1 1 t 2 1, 22t st 2 1d3, 0 , t , 1 21. Horizontal at s0, 23d, vertical at s62, 22d 23. Horizontal at (1 | 2, 21) and (21 | 2, 1), no vertical 25. s0.6, 2d; (5 626y5, e6 21y5) 27. 7.5

1 8.5 3

29. y −x, y −2x 1

_1 1.2 _1.2

31. (a) d sin ysr 2 d cos d 33. s4,0d 35. 24 5 37. 4 3 39. ab 41. 2r 2 1 d 2 43. y 3 21 ss6t 2 3t 2d2 1 s2t 2 2d2 dt < 15.2092 45. y 4 0 s5 2 4 cos t dt < 26.7298 47. 2 3 (10 s10 2 1) 49. 1 | 2s2 | 1 1 | 2 ln(1 1 s2 | ) 51. s2 | se 2 1d | 8

0 25 2.5

A110 APPENDIX H Answers to Odd-Numbered Exercises

53. 16.7102 1.4

_1.4 2.1 _2.1

55. 6s2 | , s2 | 57. s293 < 17.12 mys 59. s5 e < 6.08 mys 61. (a) v0 mys (b) v0 cos  mys 63. (a) 15

15 15 15 t [ f0, 4g

(b) 294 65. 3 | 8 a2 67. y | y2 0 2t cos t st 2 1 1 dt < 4.7394 69. y 1 0 2e2ts1 1 2e t 1 e 2t 1 e22t dt < 10.6705 71. 2 1215(247s13 1 64) 73. 6 5a 2 75. 24 | 5 (949s26 | 1 1) 81. 1 4

EXERCISES 10.3 ■ PAGE 692 1. (a)

O ”1, ’ π 4 π 4 (b)

O ”_2, ’ 3π 2

3π 2

s1, 9y4d, s21, 5y4d s2, y2d, s22, 7y2d

(c)

O

”3, ’ π 3 _ π 3 _

s3, 5y3d, s23, 2y3d 3. (a)

O

”2, ’ 3π 2 (b)

O ”œ„, ’ π 4 2

π 4

s0, 22d s1, 1d (c) O

”_1, _ ’ π 6 _

π 6

(2s3 y2, 1y2) 5. (a) (i) (4s2 | , 3y4) (ii) (24s2 | , 7y4) (b) (i) s6, y3d (ii) s26, 4y3d 7. r=3

r=1

O 9.

O r=1 ¨=π 2

¨=_π 2

11.

O

r=4 ¨=3π 4

¨=7π 4 r=2 O

13. 2s7 15. x 2 1 y 2 −5; circle, center O, radius s5 17. x 2 1 y 2 −5x; circle, center s5y2, 0d, radius 5y2 19. x 2 2 y 2 −1; hyperbola, center O, foci on x-axis 21. r −s7 23. −y3 25. r −4 sin 27. (a) −y6 (b) x −3 29.

O 1 1 2 31.

O | 1 | 2 1

33. O

(2, 3π/2) 35.

O (4, 0)

APPENDIX H Answers to Odd-Numbered Exercises A111

37.

O (2π, 2π) 39.

(3, 0) ¨=π 6

41. ¨=π 8

(2, 0) 43.

(_2, π) (4, 0)

45.

O (3, π/4) 47.

O (3, π/6)

49.

(1, π) (_1, 3π) ”œ„2/2, ’ π 2 51.

(2, 0) (6, 0)

53.

O x=1

55. (a) For c , 21, the inner loop begins at −sin21 s21ycd and ends at − 2 sin21 s21/cd; for c . 1, it begins at − 1 sin21s1ycd and ends at −2 2 sin21s1ycd. 57. Center sby2, ay2d, radius sa 2 1 b 2 y2 59.

_3.4 1.8

_2.6 2.6 |  | 61.

_3 3

_2.5 3.5

63.

65. By counterclockwise rotation through angle y6, y3, or  about the origin 67. For c −0, the curve is a circle. As c increases, the left side gets flatter, then has a dimple for 0.5 , c , 1, a cusp for c −1, and a loop for c . 1.

EXERCISES 10.4 ■ PAGE 699 1. 2y8 3. y2 5. 1 2 7. 41 4 9. 4 11. 11

(4, 0) O 1

O (3, 0) (3, π) (1, π/2)

(5, 3π/2)

13. 9 | 2 | 3

_3 4 _4

15. 3 | 2 | 1.4

_1.4 2.1 _2.1

17. 4 | 3 19. 1 | 16 21. 2 3 | 2s3 | 23. 4 | 3 1 2s3 25. 4s3 2 4 3 27. 29. 9 8 2 9 | 4 31. 1 | 2 2 1 33. 2s3 | 1 2 1 1 | 3 35. 1 | 4( 1 3s3 | )

A112 APPENDIX H Answers to Odd-Numbered Exercises

37. (1 | 2, y6), (1 | 2, 5y6), and the pole 39. s1, d where −y12, 5y12, 13y12, 17y12 and s21, d where −7y12, 11y12, 19y12, 23y12 41. s1, y6d, s1, 5y6d, s1, 7y6d, s1, 11y6d 43. 21y2 45. y8 47. Intersection at < 0.89, 2.25; area < 3.46 49. 2 51. 8 3fs 2 1 1d3y2 2 1g 53. 6 s2 1 12 55. 16 | 3 57. y | scos2s y5d 1 1 | 4 | 25 sin2 s y5d | d 59. 2.4221 61. 8.0091 63. 1ys3 65. 2 67. 1 69. Horizontal at s0, 0d fthe poleg, s1, y2d; vertical at s1ys2 , y4d, s1ys2 , 3y4d 71. Horizontal at (3 2, y3), s0, d [the pole], and (3 2, 5y3); vertical at (2, 0), (1 | 2, 2y3), (1 | 2, 4y3) 75. (b) 2(2 2 s2 )

EXERCISES 10.5 ■ PAGE 708 1. s0, 0d, s0, 2d, y −22 3. s0, 0d, (2 5 12, 0), x −5 12 y

0 x 6 6

(0, 2)

y=_2 y

0 x 1 1 5 12 ”_ , 0’ 5 12 x=

5. s3, 21d, s7, 21d, x −21 7. s4, 23d, ( 7 2, 23), x −9 2 y

0 x 10 10

(7, _1)

x=_1 y 0 x _4 1

x=9 2 7 2 ” , _3’

9. x −2y 2, focus (21 4, 0), directrix x −1 4 11. s0, 65d, s0, 63d 13. s63, 0d, (6s6 , 0) y

0 x 4 _4 5

3

_5 _3  y

0 x 3 _3 œ„3

œ„6

œ„ _ 3 œ„ _ 6 15. s65, 1d, (6s21, 1) 17. x 2 4 1 y 2 9 −1, foci (0, 6s5 ) y

0 x (5, 1) (_5, 1) 3

{_œ„„ | 21, 1} | {œ„„ | 21, 1}

_1

19. s0, 65d, (0, 6s34 ), y −65 3 x

x y 5 3 y= x

5 3 y=_ x (0, _5) (0, 5) {0, | œ„„ | 34}

{0, _ | œ„„ | 34} (3, 5)

21. s610, 0d, (610s2 , 0), y −6x

x y

(_10, 0) (10, 0) y=x

y=_x {_10œ„2 | , 0} | {10œ„2 | , 0} (10, 10)

23. s61, 1d, (6s2 | , 1), y 2 1 −6x | y

x (_1, 0) ”_œ„, 1’ (1, 0) (1, 2) y=x+1

y=_x+1 2 | ”œ„, 1’ | 2

25. x 2 9 2 y 2 9 −1; (63 s2 , 0), y −6x 27. Hyperbola, s61, 0d, (6s5 , 0) 29. Ellipse, (6s2, 1), s61, 1d 31. Parabola, s1, 22d, (1, 211 6 ) 33. y 2 −4x 35. y 2 −212sx 1 1d 37. sy 1 1d2 −21 2sx 2 3d 39. x 2 | 25 1 y 2 | 21 −1 41. x 2 | 12 1 sy 2 4d2 16 −1

43. sx 1 1d2 12 1 sy 2 4d2 16 −1 45. x 2 9 2 y 2 16 −1 47. sy 2 1d2 25 2 sx 1 3d2 39 −1 49. x 2 9 2 y 2 36 −1

APPENDIX H Answers to Odd-Numbered Exercises A113

51. x 2 3,763,600 1 y 2 3,753,196 −1 53. (a) 1.30x 2 10,000 1 5.83y 2 100,000 −1 (b) < 399 km 57. (a) Ellipse (b) Hyperbola (c) No curve 61. 15.9 63. b2c a 1 ab lnS a b 1 cD where c 2 −a 2 1 b2 65. s0, 4yd 69. x 2 16 1 y 2 15 −1

EXERCISES 10.6 ■ PAGE 717

1. r − 2 1 1 cos 3. r − 8 1 2 2 sin

5. r − 10 3 2 2 cos 7. r − 6 1 1 sin 9. VI 11. II 13. IV 15. (a) 4 5 (b) Ellipse (c) y −21 (d)

x y (4, π/2)

O ” , π’ 4 5 ” , 0’ 4 5

” , ’ 4 9 3π 2 y=_1

17. (a) 1 (b) Parabola (c) y −2 3 (d)

x y

” , ’ 1 3 π 2

O ” , π’ 2 3 ” , 0’ 2 3 y=2/3

19. (a) 1 3 (b) Ellipse (c) x −9 2 (d)

O x=9 2 ” , ’ π 2 3 2 ” , 0’ 9 8 ” , π’ 9 4

” , ’ 3π 2 3 2 21. (a) 2 (b) Hyperbola (c) x −23 8 (d)

O

x=_3 8 ”- , 0’ 3 4 ” , π’ 1 4

23. (a) 2, y −21 | 2 | 1

_3 _2 2 y= | - | 1 2

(b) r − 1 1 2 2 sins 2 3y4d 2

_2 _2 2

25. The ellipse is nearly circular when e is close to 0 and becomes more elongated as e l 12. At e −1, the curve becomes a parabola. e=0.4 e=1.0

e=0.8 e=0.6

31. r − 2.26 3 108 1 1 0.093 cos 33. r − 1.07 1 1 0.97 cos ; 35.64 AU 35. 7.0 3 107 km 37. 3.6 3 108 km

# CHAPTER 10 REVIEW  ■  PAGE 719

True-False Quiz 1. False 3. False 5. False 7. True 9. True 11. True

A114 APPENDIX H Answers to Odd-Numbered Exercises

Exercises 1. x −y 2 2 8y 1 12, 1 < y < 6 3. y −e 2x y

x (0, 6), t=_4

(5, 1), t=1 y

0 x t=2 (ln 2, 4)

t=1 (0, 1)

5. y −1yx, 0 , x < 1

x y

(1, 1), ¨=0

7. x −t, y −st ; x −t 4, y −t 2; x −tan2t, y −tan t, 0 < t , y2 9. (a)

O 2π 3 ”4, ’ 2π 3 (22, 2s3 )

(b) (3s2 | , 3y4), (23s2 | , 7y4) 11.

O (2, π/2)

(1, 0) (1, π) 13. ¨=π 6 (1, 0)

15.

O 1

_1 (2, π) (2, 0) 17. ”_3, ’ 3π 2

”1, ’ π 2 3 2 y=

O 19. r − 2 cos 1 sin  | 21. | 0.75

-0.3 1.2

-0.75 r=sin ¨ ¨

23. 2 25. 21 27. 1 1 sin t 1 1 cos t, 1 1 cos t 1 sin t s1 1 cos td3 29. ( 11 8 , 3 4 ) 31. Vertical tangent at

x y

0 (3a, 0) (a, 0) ( 3 | 2a, 61 | 2s3 a), s23a, 0d; horizontal tangent at sa, 0d, (21 2 a, 63 2 s3 a)

33. 18 35. s2, 6y3d 37. 1 2s 2 1d 39. 2(5s5 2 1) 41. 2s 2 1 1 2 s4 2 1 1 2 1 lnS 2 1 s4 2 1 1 1 s 2 1 1 D 43. (a) s90 < 9.49 mys (b) 1 24 (65 s65 2 1) < 21.79 mys 45. 471,295y1024 47. All curves have the vertical asymptote x −1. For c , 21, the curve bulges to the right; at c −21, the curve is the line x −1; and for 21 , c , 0, it bulges to the left. At c −0 there is a cusp at (0, 0) and for c . 0, there is a loop. 49. s61, 0d, s63, 0d | 51. (2 25 | 24, 3), s21, 3d

x y

0 (1, 0) 2œ„2

2œ„2 3 3 x (_1, 3) y

0

53. x 2 25 1 y 2 9 −1 55. y 2 72y5 2 x 2 8y5 −1 57. x 2 25 1 s8y 2 399d2 160,801 −1 59. r − 4 3 1 cos

PROBLEMS PLUS ■ PAGE 722 1. 2 3 1 2 2 2s3 3. f23 4s3 | , 3 | 4s3 g 3 f21, 2g

APPENDIX H Answers to Odd-Numbered Exercises A115

# CHAPTER 11

EXERCISES 11.1 ■ PAGE 735 Abbreviations: C, convergent; D, divergent 1. (a) A sequence is an ordered list of numbers. It can also be defined as a function whose domain is the set of positive integers. (b) The terms an approach 8 as n becomes large. (c) The terms an become large as n becomes large. 3. 0, 7, 26, 63, 124 5. 6, 11, 20, 37, 70 7. 1, 21 4, 1 | 9, 2 1 | 16, 1 | 25. 9. 21, 1, 21, 1, 21 11. 21, 2 3, 21 | 3, 2 | 15, 2 2 | 45 13. 1, 3, 7, 15, 31 15. 2, 2 3, 2 | 5, 2 | 7, 2 | 9 17. an −1ys2nd 19. an −23(2 2 3) n21 21. an −s21dn11 n 2 n 1 1 23. 0.4286, 0.4615, 0.4737, 0.4800, 0.4839, 0.4865, 0.4884, 0.4898, 0.4909, 0.4918; yes; 1 2 25. 0.5000, 1.2500, 0.8750, 1.0625, 0.9688, 1.0156, 0.9922, 1.0039, 0.9980, 1.0010; yes; 1 27. 0 29. 2 31. D 33. 0 35. 1 37. 2 39. D 41. 0 43. 0 45. D 47. 0 49. 0 51. 1 53. e 2 55. ln 2 57. y2 59. D 61. D 63. D 65. y4 67. D 69. 0 71. (a) 1060, 1123.60, 1191.02, 1262.48, 1338.23 (b) D 73. (b) 5734 75. 21 , r , 1 77. Convergent by the Monotonic Sequence Theorem; 5 < L , 8 79. Decreasing; yes 81. Not monotonic; no 83. Increasing; yes 85. 2 87. 1 | 2(3 1 s5 | ) 89. (b) 1 | 2(1 1 s5 | ) 91. (a) 0 (b) 9, 11

EXERCISES 11.2 ■ PAGE 747 1. (a) A sequence is an ordered list of numbers whereas a series is the sum of a list of numbers. (b) A series is convergent if the sequence of partial sums is a convergent sequence. A series is divergent if it is not convergent. 3. 2 5. 1, 1.125, 1.1620, 1.1777, 1.1857, 1.1903, 1.1932, 1.1952; C 7. 0.8415, 1.7508, 1.8919, 1.1351, 0.1762, 20.1033, 0.5537, 1.5431; D 9. 0.5, 0.55, 0.5611, 0.5648, 0.5663, 0.5671, 0.5675, 0.5677; C 11. 22, 21.33333, 21.55556, 21.48148, 21.50617, 21.49794, 21.50069, 21.49977, 21.50008, 21.49997; convergent, sum −21.5

ssnd 1

0 11

_3 sand 13. 0.44721, 1.15432, 1.98637, 2.88080, 3.80927, 4.75796, 5.71948, 6.68962, 7.66581, 8.64639; divergent 10

0 11 ssnd

sand

15. (a) Yes (b) No 17. 23 2 19. 11 6 21. e 2 1 23. D 25. 25 3 27. 400 | 9 29. 1 | 7 31. D 33. D 35. 2 3 37. D 39. 9 41. D 43. sin 100 1 2 sin 100 < 20.336 45. D 47. D 49. eyse 2 1d 51. (b) 1 (c) 2 (d) All rational numbers with a terminating decimal representation, except 0 53. 8 9 55. 838 333 57. 45,679y37,000 59. 21 | 5 , x , 1 | 5; 25x 1 1 5x

61. 21 , x , 5; 3 5 2 x

63. x . 2 or x , 22; x x 2 2 65. x , 0; 1 1 2 e x

67. 1 69. a1 −0, an − 2 nsn 1 1d for n . 1, sum −1 71. (a) 125 mg; 131.25 mg (b) Qn11 −100 1 0.25Qn (c) 133.3 mg 73. (a) 157.875 mg; 3000 19 s1 2 0.05nd (b) 3000 19 < 157.895 mg 75. (a) Sn −Ds1 2 c nd 1 2 c (b) 5 77. 1 2(s3 2 1)

83. 1 nsn 1 1d 85. The series is divergent. 91. hsnj is bounded and increasing. 93. (a) 0, 1 | 9, 2 | 9, 1 | 3, 2 | 3, 7 | 9, 8 | 9, 1

95. (a) 1 | 2, 5 | 6, 23 | 24, 119 120; sn 1 1d! 2 1 sn 1 1d! (c) 1

EXERCISES 11.3 ■ PAGE 758 1. C

0 x y

1 . . . a™ a£ a¢ a∞ 2 | 3 | 4 y= 1 x1.5

3. C 5. D 7. D 9. C 11. C 13. C

A116 APPENDIX H Answers to Odd-Numbered Exercises

15. D 17. C 19. C 21. D 23. D 25. C 27. C 29. f is neither positive nor decreasing. 31. p . 1 33. p , 21 35. s1, `d 37. (a) 9 | 10 4 (b) 1 | 90 4 2 17 16 39. (a) 1.54977, error < 0.1 (b) 1.64522, error < 0.005 (c) 1.64522 compared to 1.64493 (d) n . 1000 41. 0.00145 47. b , 1ye

EXERCISES 11.4 ■ PAGE 764 1. (a) Nothing (b) C 5. (c) 7. C 9. D 11. C 13. D 15. C 17. C 19. D 21. D 23. C 25. D 27. C 29. D 31. C 33. C 35. C 37. D 39. C 41. 0.1993, error , 2.5 3 1025 43. 0.0739, error , 6.4 3 1028 53. Yes 55. (a) False (b) False (c) True

EXERCISES 11.5 ■ PAGE 772 Abbreviations: AC, absolutely convergent; CC, conditionally convergent 1. (a) A series whose terms are alternately positive and negative (b) 0 , bn11 < bn and limn l ` bn −0, where bn −| an| (c) | Rn| < bn11 3. D 5. C 7. D 9. C 11. C 13. D 15. C 17. C 19. C 21. (a) The series an is absolutely convergent if |an| converges. (b) The series an is conditionally convergent if an converges but |an| diverges. (c) It converges absolutely. 23. CC 25. CC 27. AC 29. AC 31. CC 33. CC 35. 20.5507 37. 5 39. 5 41. 20.4597 43. 20.1050 45. An underestimate 47. p is not a negative integer. 49. hbnj is not decreasing. 53. (b) o `

n−2 s21dn n ln n ; o `

n−1 s21dn21 n

EXERCISES 11.6 ■ PAGE 778 1. (a) D (b) C (c) May converge or diverge 3. AC 5. D 7. AC 9. AC 11. D 13. AC 15. AC 17. AC 19. D 21. AC 23. AC 25. D 27. CC 29. AC 31. D 33. AC 35. D 37. AC 39. (a) and (d) 43. (a) 661 960 < 0.68854, error , 0.00521 (b) n > 11, 0.693109

EXERCISES 11.7 ■ PAGE 781 1. (a) C (b) C 3. (a) C (b) D 5. (a) D (b) C 7. (a) C (b) D 9. D 11. CC 13. D 15. D 17. C 19. C 21. C 23. C 25. C 27. C 29. D 31. D 33. D 35. C 37. C 39. C 41. D 43. C 45. D 47. C EXERCISES 11.8 ■ PAGE 786 1. A series of the form `n−0 cnsx 2 adn, where x is a variable and a and the cn’s are constants 3. 1, f21, 1d 5. 1, s21, 1d 7. 5, s25, 5d 9. 3, f23, 3d 11. 1, f21, 1d 13. `, s2`, `d 15. 4, f24, 4g 17. 1 4, (21 4, 1 4g 19. 2, f22, 2d 21. 1, f1, 3g 23. 2, f24, 0d 25. `, s2`, `d 27. 1, f21, 1d 29. b, sa 2 b, a 1 bd 31. 0, h1 2j 33. 1 5, f 3 5, 1g 35. `, s2`, `d 37. (a) Yes (b) No 39. k k 41. No 45. 2

EXERCISES 11.9 ■ PAGE 793 1. 10 3. o `

n−0 s21dnx n, s21, 1d 5. o `

n−0 x 2n, s21, 1d

7. 2 o `

n−0 1 3 n11 x n, s23, 3d 9. o `

n−0 s21dn x 4n12 2 4n14 , s22, 2d

11. 21 | 2 2 o | ` n−1 s21dn 3x n 2n11 , s22, 2d

13. o `

n−0 S21 2 1 3n11D x n, s21, 1d 15. (a) o `

n−0 s21dnsn 1 1dx n, R −1

(b) 1 2 o `

n−0 s21dnsn 1 2dsn 1 1dx n, R −1

(c) 1 2 o `

n−2 s21dnnsn 2 1dx n, R −1

17. o `

n−0 s21dn4nsn 1 1dx n11, R −1 4

19. o `

n−0 s2n 1 1dx n, R −1 21. ln 5 2 o `

n−1 x n n5n , R −5 23. o `

n−0 s21dnx 2n12, R −1 1

_1 | 0 | 1 f s¡

s£

s™ s¢ s∞

25. o `

n−0 2x 2n11 2n 1 1 , R −1 3

2

3 2 s¡ f s£ s™

27. C 1 o `

n−0 t 8n12 8n 1 2, R −1

APPENDIX H Answers to Odd-Numbered Exercises A117

29. C 1 o `

n−1 s21dn21 x n13 nsn 1 3d , R −1 31. 0.044522 33. 0.000395 35. 0.19740 39. (b) 0.920 41. (a) s2`, `d (b), (c) s^ s¢ s@

s% s# s! A _7 2

_2 2

43. s21, 1d, f sxd −s1 1 2xdys1 2 x 2d 45. f21, 1g, f21, 1d, s21, 1d 47. o `

n−1 n 2x n, R −1

EXERCISES 11.10 ■ PAGE 808 1. b8 −f s8ds5dy8! 3. o `

n−0 sn 1 1dx n, R −1

5. x 1 x 2 1 1 | 2 x 3 1 1 | 6 x 4 7. 2 1 1 | 12 sx 2 8d 2 | 288 sx 2 8d2 1 | 1 | 20,736sx 2 8d3 | 5 9. 1 2 1 s3 2 Sx 2 | 6D 2 1 | 4Sx 2 | 6D 2 2 s3 12Sx 2 6D 3

11. o `

n−0 sn 1 1dx n, R −1 13. o `

n−0 s21dn x 2n s2nd! , R −` 15. 3 2 3x 2 1 2x 4, R −` 17. o `

n−0 sln 2dn n! x n, R −`

19. o `

n−0 x 2n11 s2n 1 1d! , R −` 21. 50 1 105sx 2 2d 1 92sx 2 2d2 1 42sx 2 2d3 1 10sx 2 2d4 1 sx 2 2d5, R −` 23. ln 2 1 o `

n−1 s21d n11 1 n2n sx 2 2dn, R −2 25. o `

n−0 2ne6 n! sx 2 3dn, R −` 27. o `

n−0 s21dn11 s2n 1 1d! sx 2 d2n11, R −` 29. o `

n−0 s21dn 22n11 s2n 1 1d! sx 2 d2n11, R −` 35. 1 2 1 | 4 x 2 o | ` n−2 3 7 ∙∙∙ s4n 2 5d 4 n n! x n, R −1

37. o `

n−0 s21dn sn 1 1dsn 1 2d 2n14 x n, R −2

39. o `

n−0 s21dn 1 2n 1 1 x 4n12, R −1 41. o `

n−0 s21dn 22n s2nd! x 2n11, R −` 43. o `

n−0 s21dn 1 2 2ns2nd! x 4n11, R −` 45. 1 | 2 x 1 o | ` n−1 s21dn 1 3 5 ∙∙∙ s2n 2 1d n!23n11 x 2n11, R −2

47. o `

n−1 s21dn11 22n21 s2nd! x 2n, R −` 51. o `

n−0 s21dn 1 s2nd! x 4n, R −`

1.5

1.5

_1.5 _1.5 Tˆ=T˜=T¡¸=T¡¡

T¢=T∞=Tß=T¶ T¸=T¡=T™=T£

f

53. o `

n−1 s21dn21 sn 2 1d! x n, R −`

6

_6 4 _3 T¡

T¡ T£

T£ T™ T™ T¢

T¢ Tß

Tß T∞

T∞ f

f

55. 0.99619 57. (a) 1 1 o `

n−1 1 3 5 ∙∙∙ s2n 2 1d 2nn! x 2n

(b) x 1 o `

n−1 1 3 5 ∙∙∙ s2n 2 1d s2n 1 1d2nn! x 2n11

59. C 1 o `

n−0 S 1 2 nD x 3n11 3n 1 1, R −1 61. C 1 o `

n−1 s21dn 1 2ns2nd! x 2n, R −` 63. 0.0059 65. 0.40102 67. 1 2 69. | 120 71. 3 | 1 5 73. 1 2 3 | 2 x 2 1 25 | 24 x 4 75. 1 1 1 | 6x 2 1 | 360x 4 | 7 77. x 2 2 3 x 4 1 23 45 x 6 79. e2x 4 81. tan21sxy2d 83. 1ye 85. ln 8 5 87. 1ys2 89. e 3 2 1 93. 203! 101!

A118 APPENDIX H Answers to Odd-Numbered Exercises

EXERCISES 11.11 ■ PAGE 818 1. (a) T0sxd −0, T1sxd −T2sxd −x, T3sxd −T4sxd −x 2 1 6 x 3, T5sxd −x 2 1 | 6 x 3 1 | 120 x 5 | 1 5

_5 2π _2π f T¸ T¡=T™

T£=T¢ T∞=Tß

(b) x | f | T0 | T1 −T2 | T3 −T4 | T5

y4 | 0.7071 | 0 | 0.7854 | 0.7047 | 0.7071 y2 | 1 | 0 | 1.5708 | 0.9248 | 1.0045 0 | 0 | 3.1416 | 22.0261 | 0.5240

(c) As n increases, Tnsxd is a good approximation to f sxd on a larger and larger interval. 3. e 1 esx 2 1d 1 1 | 2esx 2 1d2 1 1 | 6esx 2 1d3 12

_1 | 0 | 2.5 f T£ 5. 2Sx 2 | 2D 1 1 | 6Sx 2 | 2D 3

1.1

_1.1 T£

T£ f

f π 0 π 2

7. sx 2 1d 2 1 | 2sx 2 1d2 1 1 | 3sx 2 1d3

T£ 2

_4 3 _1 f 9. x 2 2x 2 1 2x 3

_4 f 3

_1 1.5

T£ 11. T5sxd −1 2 2Sx 2 | 4D 1 2Sx 2 | 4D 2 2 8 3Sx 2 4D 3

1 10 3Sx 2 4D 4 2 64 15Sx 2 4D 5

5

_2 T™ T¢

T™ T£

T£ T¢ T∞

T∞ f

f 2 0 π 4 π 2

13. (a) 1 2 sx 2 1d 1 sx 2 1d2 (b) 0.112 453 15. (a) 1 1 2 | 3sx 2 1d 2 1 | 9sx 2 1d2 1 4 | 81sx 2 1d3 (b) 0.000 097 17. (a) 1 1 1 2x 2 (b) 0.001 447 19. (a) 1 1 x 2 (b) 0.000 053 21. (a) x 2 2 1 6x 4 (b) 0.041 667 23. 0.17365 25. Four 27. 21.037 , x , 1.037 29. 20.86 , x , 0.86 31. 21 m, no 37. (c) Corrections differ by about 8 3 1029 km.

# CHAPTER 11 REVIEW  ■  PAGE 822

True-False Quiz 1. False 3. True 5. False 7. False 9. False 11. True 13. True 15. False 17. True 19. True 21. True

Exercises 1. 1 2 3. D 5. 0 7. e 12 9. 2 11. C 13. C 15. D 17. C 19. C 21. C 23. CC 25. AC 27. 1 11 29. y4 31. e2e 35. 0.9721 37. 0.189 762 24, error , 6.4 3 1027 41. 4, f26, 2d 43. 0.5, [2.5, 3.5) 45. 1 2 o `

n−0 s21dnF 1 s2nd! Sx 2 6D 2n 1 s3 s2n 1 1d! Sx 2 | 6D | 2n11G 47. o `

n−0 s21dnx n12, R −1 49. ln 4 2 o `

n−1 x n n4n , R −4

APPENDIX H Answers to Odd-Numbered Exercises A119

51. o `

n−0 s21dn x 8n14 s2n 1 1d! , R −` 53. 1 | 2 1 o | ` n−1 1 5 9 ∙∙∙ s4n 2 3d n!26n11 x n, R −16

55. C 1 ln | x| 1 o `

n−1 x n n n! 57. (a) 1 1 1 | 2sx 2 1d 2 1 | 8sx 2 1d2 1 1 | 16sx 2 1d3

(b) 1.5

2 0 T£

f (c) 0.000 006

59. 2 1 6

PROBLEMS PLUS ■ PAGE 825 1. (b) 0 if x −0, s1yxd 2 cot x if x ± k, k an integer 3. (a) sn −3 4n, ln −1y3n, pn −4ny3n21 (c) 2 5s3 7. 3 4 9. s21, 1d, x 3 1 4x 2 1 x s1 2 xd4 11. ln 1 2

15. (a) 250 101se2sn21dy5 2 e2ny5d (b) 250 101

17. 2s3 2 1 19. 2S 2 2 kD 2 , where k is a positive integer

# CHAPTER 12

EXERCISES 12.1 ■ PAGE 835 1. s4, 0, 23d 3. C ; A 5. A line parallel to the y-axis and 4 units to the right of it; a vertical plane parallel to the yz-plane and 4 units in front of it.

x y

0 | 4 | y

x 4 0 z 7. A vertical plane that z

y 2 x 2 0 y=2-x

y=2-x, z=0 intersects the xy-plane in the line y −2 2 x, z −0

9. 6 11. |PQ| −6, | QR| −2s10, | RP| −6; isosceles triangle 13. (a) No (b) Yes 15. sx 1 3d2 1 sy 2 2d2 1 sz 2 5d2 −16; sy 2 2d2 1 sz 2 5d2 −7, x −0 (a circle) 17. sx 2 3d2 1 sy 2 8d2 1 sz 2 1d2 −30 19. s24, 0, 1d, 5 21. ( 1 2, 21, 0), s3 y2 25. (a) sx 1 1d2 1 s y 2 4d2 1 sz 2 5d2 −25 (b) sx 1 1d2 1 s y 2 4d2 1 sz 2 5d2 −1 (c) sx 1 1d2 1 s y 2 4d2 1 sz 2 5d2 −16 27. A horizontal plane 2 units below the xy-plane 29. A half-space consisting of all points on or to the right of the plane y −1 31. All points on or between the vertical planes x −21 and x −2 33. All points on a circle with radius 2 and center on the z-axis that is contained in the plane z −21 35. All points on or inside a circular cylinder of radius 5 with axis the x-axis 37. All points on a sphere with radius 2 and center s0, 0, 0d 39. All points on or between spheres with radii 1 and s5 and centers s0, 0, 0d 41. All points on or inside a cube with edges along the coordinate axes and opposite vertices at the origin and s3, 3, 3d 43. 0 , x , 5 45. r 2 , x 2 1 y 2 1 z2 , R2

47. (a) (2, 1, 4) (b)

P

A C

B 0 z

y x L™ L¡

49. 14x 2 6y 2 10z −9; a plane perpendicular to AB 51. 2s3 2 3

EXERCISES 12.2 ■ PAGE 843 1. (a) Scalar (b) Vector (c) Vector (d) Scalar 3. AB l −DC | l , DA | l −CB | l , DE | l −EB | l , EA | l −CE | l

A120 APPENDIX H Answers to Odd-Numbered Exercises

5.

a+b a (a) | (b) | (c)

(d) | (e) | (f) b+c b c a+c c

a

a _c

a-c

b a c b+a+c _b _c a-b-c a b

7. c −1 | 2 a 1 1 | 2 b, d −1 | 2 b 2 1 | 2 a 9. a −k 3, 1 l 11. a −k21, 4 l

x y

A(_2, 1)

0 B(1, 2)

a x y

A(3, _1) 0 B(2, 3) a

13. a −k23, 5, 24 l z

0 y A(1, _2, 4)

B(_2, 3, 0)

x a

15. k5, 2 l 17. k3, 8, 1 l

x 0 y k6, _2l

k5, 2l k_1, 4l y z

k3, 8, 1l

k0, 8, 0l k3, 0, 1l

x

19. k6, 3 l, k6, 14 l, 5, 13 21. 6i 2 3j 2 2 k, 20 i 2 12 j, s29 , 7 23. K 3 s10 , 2 1 s10 L 25. 8 9 i 2 1 | 9 j 1 4 | 9 k 27. 60°

29. k22s3, 2l 31. 15.32 mys, 12.86 mys 33. 100s7 < 264.6 N, <139.1° 35. 2177.39 i 1 211.41 j, 177.39 i 1 138.59 j; 275.97 N, 225.11 N 37. 26.1 N 39. N 41.6° W, 237.3 kmyh 41. 6si 1 4 jdys17 43. 0 45. (a), (b) y

x 0 a

b c sa

tb (d) s −9 7, t −11 7

47. A sphere with radius 1, centered at sx0, y0, z0d

EXERCISES 12.3 ■ PAGE 852 1. (b), (c), (d) are meaningful 3. 23.6 5. 19 7. 1 9. 14 s3 | 11. u v −1 | 2, u w −21 2 15. cos21S 17 13s2 D < 22° 17. cos21(25 6) < 146° 19. cos21S 22 3s70 D < 95° 21. 48°, 75°, 57° 23. (a) Orthogonal (b) Neither (c) Parallel (d) Orthogonal 25. Yes 27. si 2 j 2 kdys3 for s2i 1 j 1 kdys3g 29. 36.9° 31. 0° at s0, 0d, 8.1° at s1, 1d 33. 4 | 9, 1 | 9, 8 | 9; 63.6°, 83.6°, 27.3° 35. 3ys14 , 21ys14 , 22ys14 ; 36.7°, 105.5°, 122.3° 37. 1ys3, 1ys3, 1ys3; 54.7°, 54.7°, 54.7° 39. 4, k220 13, 48 13l 41. 1 | 9, k 4 | 81, 7 | 81, 2 4 81l 43. 27ys19 , 221 19 i 1 21 | 19 j 2 7 | 19 k 47. k0, 0, 22s10 l or any vector of the form ks, t, 3s 2 2s10l, s, t [ R 49. 144 J 51. 2400 coss40°d < 1839 J 53. 13 5 55. <54.7°

EXERCISES 12.4 ■ PAGE 861 1. 15 i 2 10 j 2 3 k 3. 14 i 1 4 j 1 2 k 5. 23 | 2 i 1 7 | 4 j 1 2 | 3 k 7. s3t 3 2 2t 2d i 1 st 2 2 3t 4d j 1 s2t 4 2 t 3d k 9. 0 11. i 1 j 1 k 13. (a) Scalar (b) Meaningless (c) Vector (d) Meaningless (e) Meaningless (f ) Scalar 15. 6; into the page 17. k27, 10, 8 l, k 7, 210, 28 l 19. K2 1 3s3 , 2 1 3s3 , 5 3s3 L, K 1 3s3 , 1 3s3 , 2 5 3s3 L 27. 20 29. (a) k210, 11, 3 l (b) 1 2s230 31. (a) k12, 21, 17 l (b) 1 2s434 33. 9 35. 16 39. 10.8 sin 80° < 10.6 Nm 41. <417 N 43. 60° 45. (b) s97y3 53. (a) No (b) No (c) Yes

APPENDIX H Answers to Odd-Numbered Exercises A121

EXERCISES 12.5 ■ PAGE 872 1. (a) True (b) False (c) True (d) False (e) False (f ) True (g) False (h) True (i) True (j) False (k) True 3. r −s2i 1 8 j 1 7 kd 1 t( 1 2 i 1 1 | 3 j 1 1 | 4 k); x −21 1 1 | 2 t, y −8 1 1 | 3 t, z −7 1 1 | 4 t 5. r −s5 i 1 7 j 1 kd 1 ts3 i 2 2 j 1 2 kd; x −5 1 3t, y −7 2 2t, z −1 1 2t 7. x −8t, y −2t, z −3t; xy8 −2y −zy3 9. x −12 2 19t, y −9, z −213 1 24t; sx 2 12dys219d −sz 1 13dy24, y −9 11. x −26 1 2t, y −2 1 3t, z −3 1 t; sx 1 6dy2 −sy 2 2dy3 −z 2 3 13. Yes 15. (a) sx 2 1dys21d −s y 1 5dy2 −sz 2 6dys23d (b) s21, 21, 0d, (23 | 2 , 0, 23 | 2), s0, 23, 3d 17. rstd −s6i 2 j 1 9kd 1 tsi 1 7j 2 9kd, 0 < t < 1 19. Skew 21. s4, 21, 25d 23. 5x 1 4y 1 6z −29 25. 2x 1 2y 1 3z −3 27. 4x 2 y 1 5z −24 29. 2x 2 y 1 3z −20.2 or 10x 2 5y 1 15z −21 31. x 1 y 1 z −2 33. 5x 2 3y 2 8z −29 35. 8x 1 y 2 2z −31 37. x 2 2y 2 z −23 39. 3x 2 8y 2 z −238 41.

0 z

y

x (0, 0, 10)

(5, 0, 0) (0, 2, 0) 43.

0 z

y x ”0, 0, ’

(1, 0, 0) (0, _2, 0) 3 2

45. s22, 6, 3d 47. (2 5, 4, 0) 49. 1, 0, 21 51. Perpendicular 53. Neither, cos21S2 1 s6 D < 114.1° 55. Parallel 57. (a) x −1, y −2t, z −t (b) cos21S 5 3s3D < 15.8° 59. x −1, y 2 2 −2z 61. x 1 2y 1 z −5 63. sxyad 1 syybd 1 szycd −1 65. x −3t, y −1 2 t, z −2 2 2t 67. P2 and P3 are parallel, P1 and P4 are identical 69. s61y14 71. 18 7 73. 5y(2s14) 77. 1ys6 79. 13ys69 81. (a) x −325 1 440t, y −810 2 135t, z −561 1 38t, 0 < t < 1 (b) No EXERCISES 12.6 ■ PAGE 881 1. (a) Parabola (b) Parabolic cylinder with rulings parallel to the z-axis (c) Parabolic cylinder with rulings parallel to the x-axis 3. Circular cylinder of radius 2 5. Parabolic cylinder

y z

x (2, 0, 0)  z

x y

7. Hyperbolic cylinder

y x y

9. z −cos x 11. (a) x −k, y2 2 z2 −1 2 k2, hyperbola sk ±61d; y −k, x 2 2 z2 −1 2 k2, hyperbola sk ±61d; z −k, x 2 1 y 2 −1 1 k2, circle (b) The hyperboloid is rotated so that its axis is the y-axis. (c) The hyperboloid is shifted one unit in the negative y-direction. 13. Elliptic paraboloid with axis the x-axis

x z

y

15. Elliptic cone with axis the x-axis z

y x

A122 APPENDIX H Answers to Odd-Numbered Exercises

17. Hyperboloid of one sheet with axis the x-axis

z

y x

19. Ellipsoid

x y z (0, 0, 2)

(3, 0, 0) (0, 5, 0)

21. Hyperbolic paraboloid z

y

x

23. VII 25. II 27. VI 29. VIII

31. Circular paraboloid z

y

x

33. y 2 −x 2 1 z2 9

y

x z

Elliptic cone with axis the y-axis 35. y −z2 2 x 2 2 z

x y Hyperbolic paraboloid

37. z −sx 2 1d2 1 sy 2 3d2 z

x | (1, 3, 0) | y Circular paraboloid with vertex s1, 3, 0d and axis the vertical line x −1, y −3

39. sx 2 2d2 5 2 y2 5 1 sz 2 1d2 5 −1 z

y

x Hyperboloid of one sheet with center s2, 0, 1d and axis the horizontal line x −2, z −1

41.

_4 0 4 x _4 0 4 y _4 0 z 4 43.

_2 0 2 _2 | 0 | 2 | x y z

_2 0 2

45. z

y x 0 z=œ„„„„„ ≈+¥ z=2

47. x −y 2 1 z2 49. 24x −y 2 1 z2, paraboloid

51. (a) x 2 s6378.137d2 1 y 2 s6378.137d2 1 z2 s6356.523d2 −1 (b) Circle (c) Ellipse

APPENDIX H Answers to Odd-Numbered Exercises A123

55.

2 1 0

y 1 0 1 x 1 0 1 z

# CHAPTER 12 REVIEW  ■  PAGE 884

True-False Quiz 1. False 3. False 5. True 7. True 9. True 11. True 13. True 15. False 17. False 19. False 21. True

Exercises 1. (a) sx 1 1d2 1 sy 2 2d2 1 sz 2 1d2 −69 (b) sy 2 2d2 1 sz 2 1d2 −68, x −0 (c) Center s4, 21, 23d, radius 5 3. u v −3s2; | u 3 v| −3s2; out of the page 5. 22, 24 7. (a) 2 (b) 22 (c) 22 (d) 0 9. cos21( 1 3) < 71° 11. (a) k4, 23, 4 l (b) s41y2 13. 166 N, 114 N 15. x −4 2 3t, y −21 1 2t, z −2 1 3t 17. x −22 1 2t, y −2 2 t, z −4 1 5t 19. 24x 1 3y 1 z −214 21. (1, 4, 4) 23. Skew 25. x 1 y 1 z −4 27. 22ys26 29. Plane 31. Cone

z

y x x y z

33. Hyperboloid of two sheets 35. Ellipsoid

z

x y (0, 2, 0) z

x y (0, 1, 2)

(0, 2, 0)

(1, 1, 0) (0, 1, -2)

37. 4x 2 1 y 2 1 z2 −16

PROBLEMS PLUS ■ PAGE 887 1. (s3 2 3 2) m 3. (a) sx 1 1dys22cd −sy 2 cdysc 2 2 1d −sz 2 cdysc 2 1 1d (b) x 2 1 y 2 −t 2 1 1, z −t (c) 4y3 5. 20

# CHAPTER 13

EXERCISES 13.1 ■ PAGE 895 1. s21, 3d 3. i 1 j 1 k 5. k21, y2, 0 l

7. y

x 1 π 2 9. y

_3 | 3 | x

_2 2

11.

x y z

(0, 2, 0) 13. z

x y (3, 0, 2)

15.

x z

y y=≈ 17. z

y 0

19.

x 2π y

1

_1 _2π

x z 2

_2 2π _2π

y z 2

_2 _1 1

x y z

(0, 0, 2)

A124 APPENDIX H Answers to Odd-Numbered Exercises

21. k22 1 7t, 1 1 t, 23t l, 0 < t < 1; x −22 1 7t, y −1 1 t, z −23t, 0 < t < 1 23. k3.5 2 1.7t, 21.4 1 1.7t, 2.1l, 0 < t < 1; x −3.5 2 1.7t, y −21.4 1 1.7t, z −2.1, 0 < t < 1 25. II 27. V 29. IV 31. y −4 33. z −2y

35. z

y x 0 37. y −exy2, z −ex, z −y 2

39. s0, 0, 0d, s1, 0, 1d 41. 43.

1

1 1 0 x _1 0

0 z

y _1 _1 x y z

0 0 0

1 2 3 _1

0.5 _0.5

45. 47.

_1 _1 0 1 1 0 x _1 0 z

y 1

0 2 2 2 0 2

2 0 x y z

51. rstd −t i 1 1 | 2st 2 2 1d j 1 1 | 2st 2 1 1d k

53. rstd − cos t i 1 sin t j 1 cos 2t k, 0 < t < 2

55. x −2 cos t, y −2 sin t, z −4 cos2t, 0 < t < 2

57. Yes 59. (a)

2

0

_2

_1 0 1 _1 0 1

EXERCISES 13.2 ■ PAGE 902 1. (a) y

0 | 1 | x 1 R C

Q

P r(4.5) r(4.2)

r(4) r(4.5)-r(4)

r(4.2)-r(4)

(b), (d)

y

0 | 1 | x 1 R C

Q

P r(4.5) r(4.2)

r(4) r(4.5)-r(4) 0.5 r(4.2)-r(4) 0.2

T(4)

(c) r9s4d −lim h l 0 rs4 1 hd 2 rs4d h ; Ts4d − r9s4d | r9s4d|

3. (a), (c) y

0 x r(_1) rª(_1) (_3, 2) (b) r9std −k1, 2t l

5. (a), (c)

x y

0 rª(0)

r(0) (1, 1) (b) r9std −2e 2t i 1 e t j

APPENDIX H Answers to Odd-Numbered Exercises A125

7. (a), (c) y

0 x 4 2 r(3π/4) rª(3π/4) ”2œ„2, œ„2’

(b) r9std −4 cos t i 1 2 sin t j 9. r9std −K 1 2st 2 2 , 0, 2 2 t 3L 11. r9std −2t i 2 2 t sinst 2d j 1 2 sin t cos t k 13. r9std −st cos t 1 sin td i 1 etscos t 2 sin td j  1 scos2t 2 sin2td k 15. r9std −b 1 2tc 17. k 2 7, 3 | 7, 6 | 7 l 19. 3 | 5 j 1 4 | 5 k 21. k3ys34 , 3ys34 , 24ys34 l 23. k4t 3, 1, 2tl, k4ys21 , 1ys21 , 2ys21 l, k12t 2, 0, 2l, k2, 16t 3, 212t 2l 25. x −2 1 2t, y −4 1 2t, z −1 1 t 27. x −1 2 t, y −t, z −1 2 t 29. rstd −s3 2 4td i 1 s4 1 3td j 1 s2 2 6td k 31. x −t , y −1 2 t , z −2t 33. x −2 2 t, y − 1 t, z −2t 35. 66° 37. 2 i 2 4 j 1 32 k 39. sln 2d i 1 sy4d j 1 1 2 ln 2 k 41. tan21 t i 1 1 | 2e t2j 1 2 | 3t 3y2 k 1 C 43. t 2 i 1 t 3 j 1 ( 2 | 3t 3y2 2 2 | 3) k 49. 2t cos t 1 2 sin t 2 2 cos t sin t 51. 35

EXERCISES 13.3 ■ PAGE 913 1. (a) 2s21 3. 10s10 5. e 2 e21 7. 1 27s13 3y2 2 8d 9. 18.6833 11. 10.3311 13. 42 15. (a) sstd −s26 st 2 1d; rstssdd −S4 2 s s26 D i 1S 4s s26 1 1D j 1S 3s s26 1 3D k (b) S4 2 s26 , 16 | 4 | s26 1 1, 12 s26 1 3D 17. s3 sin 1, 4, 3 cos 1d 19. (a) 1 s5 k2, sin t, cos tl, k0, cos t, 2sin tl (b) 1ys5td

21. (a) 1 s1 1 4t 2 k1, 2t, 0l, 1 s1 1 4t 2 k22t, 1, 0l

(b) 2ys1 1 4t 2d3y2

23. (a) 1 s1 1 5t 2 k1, t, 2tl, 1 s5 1 25t 2 k25t, 1, 2l

(b) s5 ys1 1 5t 2d3y2 25. 6t 2ys9t 4 1 4t 2d3y2 27. s6 2s3t 2 1 1d2 29. 1 7s19y14 31. 12x 2ys1 1 16x 6d3y2 33. e x| x 1 2|yf1 1 sxe x 1 e xd2g3y2 35. (21 2 ln 2, 1ys2); approaches 0 37. (a) P (b) 1.3, 0.7 39. 4

_4 4

_1 y=k(x) y=x–@

41.

5

_5 0 250 500 100 50 0 0 z

y x 0.6

_5 | 0 | 5 | t (t)

43. a is y −f sxd, b is y −sxd 45. std −6s4 cos2t 2 12 cos t 1 13 s17 2 12 cos td3y2

k(t)

0 | 2π | 4π | 6π | t largest at integer multiples of 2

47. 6t 2ys4t 2 1 9t 4d3y2 49. 1y(s2et) 51. k 2 3, 2 | 3, 1 | 3l, k21 | 3, 2 | 3, 2 2 | 3l, k22 | 3, 1 | 3, 2 | 3l 53. x 2 2z −24, 2x 1 z −2 55. (x 1 5 | 2) | 2 1 y 2 −81 | 4 , x 2 1 (y 2 5 | 3) | 2 −16 9 5

2.5 7.5

5 57. s21, 23, 1d 59. 2x 1 y 1 4z −7, 6x 2 8y 2 z −23 67. 0 69. 22yse 2t 1 e22t 1 4d, 2 1 3 75. (b) restd −2cos t i 2 sin t j 1 t k (c) restd −24t 3 i 1 (3t 2 1 1 2 ) j or ye −1 2 1 3sxy4d2y3 77. 2.07 3 1010 Å < 2 m

A126 APPENDIX H Answers to Odd-Numbered Exercises

EXERCISES 13.4 ■ PAGE 923 1. (a) 1.8i 2 3.8j 2 0.7k, 2.0i 2 2.4j 2 0.6k, 2.8i 1 1.8j 2 0.3k, 2.8i 1 0.8j 2 0.4k (b) 2.4i 2 0.8j 2 0.5k, 2.58 3. vstd −k2t, 1 l (_2, 2)

0 y

x v(2)

a(2) astd −k21, 0 l | vstd| −st 2 1 1

5. vstd −23 sin t i 1 2 cos t j

0 y

x v” ’ π 3

a” ’ π 3 ” , œ„3’ 3 2 (0, 2)

(3, 0) astd −23 cos t i 2 2 sin t j | vstd| −s5 sin2 t 1 4

7. vstd −i 1 2t j

(1, 1, 2) z

y

x a(1) v(1) astd −2 j | vstd| −s1 1 4t 2

9. k2t 1 1, 2t 2 1, 3t 2 l, k2, 2, 6t l, s9t 4 1 8t 2 1 2 11. s2 i 1 e t j 2 e2t k, e t j 1 e2t k, e t 1 e2t 13. e tfscos t 2 sin tdi 1 ssin t 1 cos tdj 1 st 1 1dkg, e tf22 sin t i 1 2 cos t j 1 st 1 2dkg, e tst 2 1 2t 1 3­ 15. vstd −s2t 1 3d i 2 j 1 t 2 k, rstd −st 2 1 3td i 1 s1 2 td j 1 ( 1 3t 3 1 1) k 17. (a) rstd −( 1 3t 3 1 t) i 1 st 2 sin t 1 1d j 1 ( 1 4 2 1 4 cos 2t) k (b)

_200 0 200 x _10 0 10 y z 0 0.2 0.4 0.6

19. t −4 21. rstd −t i 2 t j 1 5 2t 2 k, | vstd| −s25t 2 1 2 23. (a) <3535 m (b) <1531 m (c) 200 mys 25. 30 mys 27. < 198 mys 29. 13.0° , , 36.0°, 55.4° , , 85.5° 31. s250, 250, 0d; 10s93 < 96.4 mys 33. (a) 16 m (b) <23.6° upstream

40 _4 0 20

40

_12 0 12

35. The path is contained in a circle that lies in a plane perpendicular to c with center on a line through the origin in the direction of c. 37. 4 1 18t 2 s4 1 9t 2 , 6t s4 1 9t 2 39. 0, 1

41. 7 s30 , Î 131 30

43. 4.5 cmys2, 9.0 cmys2 45. t −1

# CHAPTER 13 REVIEW  ■  PAGE 927

True-False Quiz 1. True 3. False 5. False 7. False 9. True 11. False 13. True 15. True

Exercises 1. (a) z

y x (0, 1, 0)

(2, 1, 0)

(b) r9std −i 2 sin t j 1 cos t k, r0std −2 2 cos t j 2 2 sin t k 3. rstd −4 cos t i 1 4 sin t j 1 s5 2 4 cos tdk, 0 < t < 2 5. 1 3 i 2 s2y 2dj 1 s2ydk 7. 86.631 9. 90° 11. (a) 1 s13 k3 sin t, 23 cos t, 2l (b) kcos t, sin t, 0l (c) 1 s13 k22 sin t, 2 cos t, 3l (d) 3 13 sin t cos t or 3 13 sec t csc t (e) 2 13 sin t cos t or 2 13 sec t csc t 13. 12y173y2 15. x 2 2y 1 2 −0 17. vstd −s1 1 ln td i 1 j 2 e2t k, | vstd| −s2 1 2 ln t 1 sln td2 1 e22t , astd −s1ytdi 1 e2t k 19. rstd −st 3 1 td i 1 st 4 2 td j 1 (3t 2 t 3) k 21. 37.3°, 157.4 m 23. (c) 22e2t vd 1 e2t R

APPENDIX H Answers to Odd-Numbered Exercises A127

PROBLEMS PLUS ■ PAGE 930 1. (a) v − Rs2sin t i 1 cos t jd (c) a −2 2r 3. (a) 90°, v0 2ys2td 5. (a) <0.25 m to the right of the table’s edge, < 4.9 mys (b) < 5.9° (c) < 0.56 m to the right of the table’s edge 7. 56° 9. sa2b3 2 a3b2dsx 2 c1d 1 sa3b1 2 a1b3dsy 2 c2d 1 sa1b2 2 a2b1dsz 2 c3d −0

# CHAPTER 14

EXERCISES 14.1 ■ PAGE 946

1. (a) 23 | 7 (b) 4 | 5 (c) sx 1 hd2y 2sx 1 hd 2 y 2 (d) x 2 2 2 x 3. (a) 9 ln 4 (b) hsx, yd| y . 2xj y

0 x y=_x

(c) R 5. (a) 1 (b) hsx, y, zd| z ⩽xy2, y < 0j, the points on or below the plane z −xy2 that are to the right of the xz-plane 7. hsx, yd | x > 2, y > 1j y

0 x 2 1

9. 5sx, yd | x 2 1 1 4 y 2 < 1, x > 06 y

0 | 1 | x 2

_2 ≈+ ¥=1 1 4

11. hsx, yd | y ± 2xj y

0 x y=_x 13. hsx, yd | xy > 0, x ± 21j y

0 x _1

15. hsx, y, zd |22 < x < 2, 23 < y < 3, 21 < z < 1j z

y x (2, 0, 0) (0, 3, 0) (0, 0, 1)

17. (a) < 1.90 m2; the surface area of a person 178 cm tall who weighs 73 kg is approximately 1.90 square meters. 19. (a) 227; a temperature of 215°C with wind blowing at 40 kmyh feels equivalent to about 227°C without wind. (b) When the temperature is 220°C, what wind speed gives a wind chill of 230°C? 20 kmyh (c) With a wind speed of 20 kmyh, what temperature gives a wind chill of 249°C? 235°C (d) A function of wind speed that gives wind-chill values when the temperature is 25°C (e) A function of temperature that gives wind-chill values when the wind speed is 50 kmyh 21. (a) 2.4; a 40 km/h wind blowing in the open sea for 15 h will create waves about 2.4 m high. (b) f s30, td is a function of t giving the wave heights produced by 30 km/h winds blowing for t hours. (c) f sv, 30d is a function of v giving the wave heights produced by winds of speed v blowing for 30 hours. 23. z −y, plane through the x-axis z

x y 0

A128 APPENDIX H Answers to Odd-Numbered Exercises

25. 4x 1 5y 1 z −10, plane

0 z

y x (0, 0, 10)

(2.5, 0, 0) (0, 2, 0)

27. z −sin x, cylinder z

y x

29. z −x 2 1 4y 2 1 1, elliptic paraboloid

z

y x (0, 0, 1)

31. z −s4 2 4x 2 2 y 2 ,

x y z (0, 0, 2)

(1, 0, 0) (0, 2, 0) top half of ellipsoid

33. <56, <35 35. 11°C, 19.5°C 37. Steep; nearly flat

39. h

0 m 20 | 40 | 60 | 80 | 100 120 140 0.5 1 1.5 2 2.5

k=40 k=30 k=25 k=18.5 B(m, h)=k No 41. 43. z

14

y x 5

y x z

45. x 2 2 y 2 −k y

x 3 | 2 | 1 | 0

_3 _2 _1 0 1 2 3 _1 _2 _3

47. y −2sx 1 k 49. y −ke2x y

x

0 _1 _2 1 2 y

x 0 0 1 2 3

_1 _2 _3

51. x 2 1 y 2 −k 3 sk > 0d y

x 1 0 2 3 4 5

53. x 2 1 9y 2 −k y

0 x 1 | 2 | 3 | 4

y x z z=4

z=3

z=2

z=1

APPENDIX H Answers to Odd-Numbered Exercises A129

55. y

0 x

57.

0

_2 | 0 | 2 2 | 0 | _2 y x z

59.

1.0

0.5 z

0.0

4 0 x _4 4 0 y _4

61. (a) C (b) II 63. (a) F (b) I 65. (a) B (b) VI 67. Family of parallel planes 69. k −0: cone with axis the z-axis; k . 0: family of hyperboloids of one sheet with axis the z-axis; k , 0: family of hyperboloids of two sheets with axis the z-axis 71. (a) Shift the graph of f upward 2 units (b) Stretch the graph of f vertically by a factor of 2 (c) Reflect the graph of f about the xy-plane (d) Reflect the graph of f about the xy-plane and then shift it upward 2 units

73.

0 20 0 _20 _40 y 5 _5 | 0 | 5 | x _5 z

f appears to have a maximum value of about 15. There are two local maximum points but no local minimum point.

75. 10 5 0 _5 _10

y 2 0 _2 x 2 0 _2 z The function values approach 0 as x, y become large; as sx, yd approaches the origin, f approaches 6` or 0, depending on the direction of approach. 77. If c −0, the graph is a cylindrical surface. For c . 0, the level curves are ellipses. The graph curves upward as we leave the origin, and the steepness increases as c increases. For c , 0, the level curves are hyperbolas. The graph curves upward in the y-direction and downward, approaching the xy-plane, in the x-direction giving a saddle-shaped appearance near (0, 0, 1). 79. c −22, 0, 2 81. (b) y −0.75x 1 0.01

EXERCISES 14.2 ■ PAGE 960 1. Nothing; if f is continuous, then f s3, 1d −6 3. 25 2 5. 56 7. 26 9. y2 11. 21 2 19. 125 21. 0 23. Does not exist 25. 2 27. 22 29. Does not exist 31. 0 33. 0 35. The graph shows that the function approaches different numbers along different lines. 37. hsx, yd −s2x 1 3y 2 6d2 1 s2x 1 3y 2 6 ; hsx, yd | 2x 1 3y > 6j 39. Along the line y −x 41. R2 43. hsx, yd | x 2 1 y 2 ± 1j 45. hsx, yd | x 2 1 y 2 < 1, x > 0j 47. hsx, y, zd | x 2 1 y 2 1 z 2 < 1j 49. hsx, yd | sx, yd ± s0, 0dj 51. 0 53. 21 55.

0 _4 1

0 0 _4 _2 2 _2 2 4 4 x y z

EXERCISES 14.3 ■ PAGE 969 1. fTs34, 75d < 2°C; for a temperature of 34°C and relative humidity of 60%, the apparent temperature rises by 2°C for each degree the actual temperature increases. fHs34, 75d < 0.3°C; for a temperature of 34°C and relative humidity of 60%, the apparent temperature rises by 0.3°C for each percent that the relative humidity increases. 3. (a) The rate of change of temperature as longitude varies, with latitude and time fixed; the rate of change as only latitude varies; the rate of change as only time varies (b) Positive, negative, positive 5. (a) Negative (b) Negative 7. fxs1, 2d −28 −slope of C1, fys1, 2d −24 −slope of C2

A130 APPENDIX H Answers to Odd-Numbered Exercises

z

y 0

x (1, 2, 8) C¡

(1, 2) 2 16

4 z

y 0

x (1, 2, 8) C™

(1, 2) 2 16

4

9. fxsx, yd −4x 3 1 5y 3, fysx, yd −15xy 2 11. txsx, yd −3x 2 sin y, tysx, yd −x 3 cos y 13. −z −x − 1 x 1 t 2, −z −t − 2t x 1 t 2 15. fxsx, yd −y 2e xy, fysx, yd −e xy 1 xye xy 17. txsx, yd −5ys1 1 2xydsx 1 x 2yd4, tysx, yd −5x 2ysx 1 x 2yd4 1 sx 1 x 2yd5 19. fxsx, yd −sad 2 bcdy scx 1 dyd2 , fysx, yd −sbc 2 addx scx 1 dyd2 21. tusu, vd −10uvsu2v 2 v 3d4, tvsu, vd −5su 2 2 3v 2dsu2v 2 v 3d 4 23. Rpsp, qd − q 2 1 1 p2q4, Rqsp, qd − 2pq 1 1 p2q4 25. Fxsx, yd −cosse xd, Fysx, yd −2cosse yd 27. fx −3x 2yz 2, fy −x 3z 2 1 2z, fz −2x 3yz 1 2y 29. −wy−x −1ysx 1 2y 1 3zd, −wy−y −2ysx 1 2y 1 3zd, −wy−z −3ysx 1 2y 1 3zd 31. −py−t −2t 3yst 4 1 u 2 cos v , −py−u −u cos vyst 4 1 u 2 cos v , −py−v −2u 2 sin vy(2st 4 1 u 2 cos v ) 33. hx −2xy cosszytd, hy −x 2 cosszytd, hz −s2x 2yytd sinszytd, ht −sx 2yzyt 2d sinszytd 35. −uy−xi −xiysx1 | 2 1 x2 | 2 1 ∙∙∙1 xn2 37. 1 39. 1 6 41. −z | −x −2 x | 3z , −z | −y −2 2y 3z 43. −z −x − yz e z 2 xy, −z −y − xz e z 2 xy 45. (a) f 9sxd, t9syd (b) f 9sx 1 yd, f 9sx 1 yd 47. fxx −12x 2y 2 12xy 2, fxy −4x 3 2 12x 2y −fyx , fyy −24x 3 49. zxx − 8y s2x 1 3yd3, zxy − 6y 2 4x s2x 1 3yd3 −zyx ,

zyy −2 12x s2x 1 3yd3 51. vss −2 cosss 2 2 t 2d 2 4s 2 sinss 2 2 t 2d, vst −4st sinss 2 2 t 2d −vts, vtt −22 cosss 2 2 t 2d 2 4t 2 sinss 2 2 t 2d 57. 24xy 2 2 6y, 24x 2y 2 6x 59. s2x 2y 2z 5 1 6xyz 3 1 2zde xyz 2 61. 3 4 vsu 1 v 2d25y2 63. 4ysy 1 2zd3, 0 65. fxsx, yd −y 2 2 3x 2y, fysx, yd −2xy 2 x 3 67. 6yz 2 69. c −f, b −fx, a −fy 71.

_2 0 2 x 0 2 y _20 0 20 z

_2

f sx, yd −x 2y 3

_2 x | 0 | 2 | _2 0 2 y _20 0 20 z

fxsx, yd −2xy 3

_2 0 2 x 0 2 y 0 20 40

_2 z

fysx, yd −3x 2y 2

73. <12.2, <16.8, <23.25 83. R 2yR1 2

85. −T −P −V 2 nb nR , −P −V −2n 2a V 3 2 nRT sV 2 nbd2 87. (a) 0.0035; for a person 178 cm tall who weighs 73 kg, an increase in weight causes the surface area to increase at a rate of about 0.0035 m2ykg. (b) 0.0145; for a person 178 cm tall who weighs 73 kg, an increase in height (with no change in weight) causes the surface area to increase at a rate of about 0.0145 m2ykg of height. 89. −Py−v −3Av 2 2 Bsmtyxd2 v 2 is the rate of change of the

power needed during flapping mode with respect to the bird’s velocity when the mass and fraction of flapping time remain constant; −Py−x −22Bm2t 2 x 3v is the rate at which the power

changes when only the fraction of time spent in flapping mode varies; −Py−m −2Bmt2 x 2v is the rate of change of the power when

only the mass varies.

APPENDIX H Answers to Odd-Numbered Exercises A131

93. x −1 1 t, y −2, z −2 2 2t 95. No 99. 22

101. (a)

_0.2 0.2 0

_1 0 1 y 1 0 _1 x z

(b) fxsx, yd −x 4y 1 4x 2y 3 2 y 5 sx 2 1 y 2d2 , fysx, yd −x 5 2 4x 3y 2 2 xy 4 sx 2 1 y 2d2 (c) 0, 0 (e) No, because fxy and fyx are not continuous.

EXERCISES 14.4 ■ PAGE 981 1. z −24x 2 4y 1 24 3. z −4x 2 y 2 6 5. z −x 2 y 1 1 7. z −22x 2 y 2 3 9. x 1 y 1 z −0 11.

400

200

0

y 5 0 _5 x 10 0 _10 z

13.

y x z

0 | 1 | 1.5 1

1 2 3

0.5

15. 12x 2 16y 1 32 17. 6x 1 4y 2 23 19. 2x 1 y 2 1 21. 2x 1 2y 1 2 4 25. 6.3 27. 3 | 7 x 1 2 | 7y 1 6 7z; 6.9914 29. 2T 1 0.3H 2 40.5; 44.4°C 31. dm −5p4q3 dp 1 3p5q2 dq 33. dz −22e22x cos 2t dx 2 2e22x sin 2t dt 35. dH −2xy 4 dx 1 s4x 2y 3 1 3y 2z 5d dy 1 5y 3z 4 dz 37. dR − 2 cos  d 1 2 cos  d 2  2 sin  d 39. Dz −0.9225, dz −0.9 41. 5.4 cm2 43. 16 cm3 45. (a) 5.89« m3 (b) 0.0015 m < 0.15 cm 47. <20.0165mt; decrease 49. 1 17 < 0.059 V 51. (a) 0.8264m 2 34.56h 1 38.02 (b) 18.801

EXERCISES 14.5 ■ PAGE 991 1. 36t 3 1 15t4 3. 2tsy 3 2 2xy 1 3xy 2 2 x 2d 5. 1 2 st cos x cos y 1 1 t 2 sin x sin y 7. e yyzf2t 2 sxyzd 2 s2xyyz2dg 9. −zy−s −10s 1 14t, −zy−t −14s 1 20t

11. −zy−s −5sx 2 yd4s2st 2 t 2d, −zy−t −5sx 2 yd4ss 2 2 2std 13. −z −s −3 sin t 2 2t sin s 3x 1 2y , −z −t −3s cos t 1 2 cos s 3x 1 2y 15. −z −s −2t sin r 2 1 2s cos r , −z −t −2s sin r 2 1 2t cos r 17. 42 19. 7, 2 21. −u | −r −−u | −x −x | −r 1 −u | −y −y | −r , −u | −s −−u | −x −x | −s 1 −u | −y −y −s , −u | −t −−u | −x −x | −t 1 −u | −y −y −t 23. −T | −x −−T | −p −p | −x 1 −T | −q −q | −x 1 −T | −r −r −x, −T | −y −−T | −p −p | −y 1 −T | −q −q | −y 1 −T | −r −r −y, −T | −z −−T | −p −p | −z 1 −T | −q −q | −z 1 −T | −r −r −z 25. 1582, 3164, 2700 27. 2, 22

29. | 144, 2 5 | 5 | 96, 5 144 31. 2x 1 y sin x cos x 2 2y 33. 1 1 x 4y 2 1 y 2 1 x 4y 4 2 2xy x 2 2 2xy 2 2x 5y 3 35. 2 x 3z , 2 2y 3z 37. yz e z 2 xy, xz e z 2 xy 39. 2°Cys 41. < 20.33 mys per minute 43. (a) 6 m3ys (b) 10 m2ys (c) 0 mys 45. <20.27 Lys 47. 21y(12s3) radys 49. (a) −zy−r −s−zy−xd cos 1 s−zy−yd sin , −zy− −2s−zy−xd r sin 1 s−zy−yd r cos 53. 4rs −2z | −x 2 1 s4r 2 1 4s 2d −2z | −x −y 1 4rs −2z | −y 2 1 2 −z −y

EXERCISES 14.6 ■ PAGE 1005 1. <20.08 mbykm 3. <0.778 5. s2 y2 7. 5s2 y74 9. (a) =f sx, yd −s1yydi 2 sxyy 2dj (b) i 2 2j (c) 21 11. (a) k2xyz 2 yz 3, x 2z 2 xz 3, x 2y 2 3xyz 2l (b) k23, 2, 2l (c) 2 5 13. 4 2 3s3 10 15. 7y(2s5 ) 17. 1 19. 23 42 21. 256 | 5 23. 2 | 5 25. 218 7 27. 20s10 , k20, 260l 29. 1, k0, 1l 31. 3 4, k1, 22, 22l 33. (b) k212, 92l, 24s538 35. All points on the line y −x 1 1 37. (a) 240y(3s3) 39. (a) 32ys3 (b) k38, 6, 12l (c) 2s406 41. 327 13 45. 774 25

A132 APPENDIX H Answers to Odd-Numbered Exercises

47. (a) x 1 y 1 z −11 (b) x 2 3 −y 2 3 −z 2 5 49. (a) x 1 2y 1 6z −12 (b) x 2 2 −y 2 2 2 −z 2 1 6 51. (a) x 1 y 1 z −1 (b) x −y −z 2 1 53.

1 _1 0 1 2

1 x | 2 | 2 z

y 55. k2, 3l, 2x 1 3y −12 y

x 0 2x+3y=12 xy=6

(3, 2) f (3, 2) Î

61. No 65. (25 | 4, 25 | 4, 25 | 8 ) 69. x −21 2 10t, y −1 2 16t, z −2 2 12t 71. s21, 0, 1d; 7.8° 75. If u −ka, bl and v −kc, d l, then afx 1 bfy and cfx 1 dfy are known, so we solve linear equations for fx and fy .

EXERCISES 14.7 ■ PAGE 1016 1. (a) f has a local minimum at s1, 1d. (b) f has a saddle point at s1, 1d. 3. Local minimum at s1, 1d, saddle point at s0, 0d 5. Minimum f (1 | 3, 22 | 3) −21 3 7. Minima f s22, 21d −23, f s8, 4d −2128, saddle point at s0, 0d 9. Saddle points at s1, 1d, s21, 21d 11. Maximum f s1, 4d −14 13. Maximum f s21, 0d −2, minimum f s1, 0d −22, saddle points at s0, 61d 15. Maximum f s0, 21d −2, minima f s61, 1d −23, saddle points at s0, 1d, s61, 21d 17. Maximum f( 1 | 3, 1 | 3) −1 27, saddle points at s0, 0d, s1, 0d, s0, 1d 19. None 21. Minima f s0, 1d −f s, 21d −f s2, 1d −21, saddle points at sy2, 0d, s3y2, 0d 25. Minima f s1, 61d −f s21, 61d −3 27. Maximum f sy3, y3d −3s3y2, minimum f s5y3, 5y3d −23s3y2, saddle point at s, d 29. Minima f s0, 20.794d < 21.191, f s61.592, 1.267d < 21.310, saddle points s60.720, 0.259d, lowest points s61.592, 1.267, 21.310d 31. Maximum f s0.170, 21.215d < 3.197, minima f s21.301, 0.549d < 23.145, f s1.131, 0.549d < 20.701, saddle points s21.301, 21.215d, s0.170, 0.549d, s1.131, 21.215d, no highest or lowest point 33. Maximum f s0, 62d −4, minimum f s1, 0d −21 35. Maximum f s61, 1d −7, minimum f s0, 0d −4 37. Maximum f s0, 3d −f s2, 3d −7, minimum f s1, 1d −22 39. Maximum f s1, 0d −2, minimum f s21, 0d −22 41.

_3 _2 _1 0

_1 | 0 | 1 _2 2 4

x y z (_1, 0, 0) (1, 2, 0)

43. 2ys3 45. (2, 1, s5), (2, 1, 2s5) 47. 100 3 , 100 | 3 , 100 | 3 49. 8r 3y(3s3) 51. 4 3 53. Cube, edge length cy12 55. Square base of side 40 cm, height 20 cm 57. L 3y(3s3) 59. (a) H −2p1 ln p1 2 p2 ln p2 2 s1 2 p1 2 p2d lns1 2 p1 2 p2d (b) hsp1, p2d | 0 , p1 , 1, p2 , 1 2 p1j (c) ln 3; p1 −p2 −p3 −1 3

EXERCISES 14.8 ■ PAGE 1026 1. <59, 30 3. Maximum f s61, 0d −1, minimum f s0, 61d −21 5. Maximum f s1, 2d −f s21, 22d −2, minimum f s1, 22d −f s21, 2d −22 7. Maximum f(1ys2 , 61ys2 ) −f(21ys2 , 61ys2 ) −4, minimum f s61, 0d −2 9. Maximum f s2, 2, 1d −9, minimum f s22, 22, 21d −29 11. Maximum f(1, 6s2 , 1) −f(21, 6s2 , 21) −2, minimum f(1, 6s2 , 21) −f(21, 6s2 , 1) −22 13. Maximum s3, minimum 1 15. Maximum f ( 1 | 2, 1 | 2, 1 | 2, 1 | 2) −2, minimum f (21 | 2, 21 | 2, 21 | 2, 21 | 2) −22 17. 10, 10 19. 25 m by 25 m 21. (26 | 5, 3 | 5) 23. Minimum f s1, 1d −f s21, 21d −2 25. Maximum f s2, 2d −e4 27. Maximum f (3ys2 , 23ys2 ) −9 1 12s2 , minimum f s22, 2d −28 29. Maximum f (61ys2, 71y(2s2)) −e 1y4, minimum f (61ys2, 61y(2s2)) −e21y4 31. Maximum f(0, 1, s2 ) −1 1 s2 , minimum f(0, 1, 2s2 ) −1 2 s2 33. Maximum 3 2, minimum 1 2 41–53. See Exercises 43–57 in Section 14.7. 57. Nearest ( 1 | 2, 1 | 2, 1 | 2), farthest s21, 21, 2d 59. Maximum <9.7938, minimum <25.3506 61. Maximum f (6s3 , 3) −18, minimum f s0, 0d −0 63. (a) cyn (b) When x1 −x2 −∙∙∙−xn

APPENDIX H Answers to Odd-Numbered Exercises A133

# CHAPTER 14 REVIEW  ■  PAGE 1031

True-False Quiz 1. True 3. False 5. False 7. True 9. False 11. True Exercises 1. hsx, yd| y . 2x 2 1j 3.

x y z

1 1 y

x _1 _1

y=_x-1

5. y

x 123 4 5 0 7.

0 | 1 | 2 | x y 2

1

9. 2 3 11. (a) <3.5°Cym, 23.0°Cym (b) < 0.35°Cym by Equation 14.6.9 (Definition 14.6.2 gives <1.1°Cym.) (c) 20.25 13. fx −32xys5y 3 1 2x 2yd7, fy −s16x 2 1 120y 2ds5y 3 1 2x 2yd7 15. F − 2 3  2 1  2 1 2 lns 2 1  2d, F − 2 2  2 1  2 17. Su −arctan(vsw ), Sv − usw 1 1 v2w, Sw − uv 2sw s1 1 v2wd 19. f xx −24x, f xy −22y −f yx, f yy −22x 21. f xx −ksk 2 1dx k22y lz m, f xy −klx k21y l21z m −f yx , f xz −kmx k21y lz m21 −f zx, f yy −lsl 2 1dx ky l22z m, f yz −lmx ky l21z m21 −f zy, f zz −msm 2 1dx ky lz m22 25. (a) z −8x 1 4y 1 1 (b) x −1 1 8t, y −22 1 4t, z −1 2 t 27. (a) 2x 2 2y 2 3z −3 (b) x −2 1 4t, y −21 2 4t, z −1 2 6t 29. (a) x 1 2y 1 5z −0 (b) x −2 1 t, y −21 1 2t, z −5t 31. (2, 1 | 2, 21), (22, 21 | 2, 1) 33. 60x 1 24 | 5 y 1 32 | 5 z 2 120; 38.656 35. 2xy 3s1 1 6pd 1 3x 2y 2s pe p 1 e pd 1 4z 3s p cos p 1 sin pd 37. 247, 108 43. k2xe yz2, x 2z 2e yz2, 2x 2yzeyz2l 45. 24 5 47. s145y2, k4, 9 2l 49. < 0.72 kmyh 51. Minimum f s24, 1d −211 53. Maximum f s1, 1d −1; saddle points at (0, 0), (0, 3), (3, 0) 55. Maximum f s1, 2d −4, minimum f s2, 4d −264 57. Maximum f s21, 0d −2, minima f s1, 61d −23, saddle points at s21, 61d, s1, 0d 59. Maximum f (6s2y3, 1ys3) −2y(3s3), minimum f (6s2y3, 21ys3) −22y(3s3) 61. Maximum 1, minimum 21 63. (6321y4, 321y4s2, 631y4), (6321y4, 2321y4s2, 631y4) 65. P(2 2 s3), P(3 2 s3)y6, P(2s3 2 3)y3

PROBLEMS PLUS ■ PAGE 1035 1. L2W 2, 1 4L2W 2 3. (a) x −wy3, base −wy3 (b) Yes 7. s3y2, 3ys2

# CHAPTER 15

EXERCISES 15.1 ■ PAGE 1049 1. (a) 288 (b) 144 3. (a) 0.990 (b) 1.151 5. U , V , L 7. (a) <248 (b) <15.5 9. 24s2 11. 3 13. 2 1 8y 2, 3x 1 27x 2 15. 222 17. 5 2 2 e21 19. 18 21. 15 | 2 ln 2 1 3 | 2 ln 4 or 21 | 2 ln 2 23. 6 25. 31 30 27. 2 29. 9 ln 2 31. 1 | 2(s3 2 1) 2 1 | 12 33. 1 | 2e26 1 5 2

35. z

y x 0 1 1 4 37. z

y x 0 z=4-≈

2 3 _1 _2 4

39. (a) y | 0 y | 2 | 0 xy dx dy (b) 4 | 2 41. (a) y | 1 y | 2 | 1 0 s1 1 ye xyd dx dy (b) e 2 2 e 43. 51 45. 166 | 27 47. 8 | 3 49. 64 3

51. 21e 2 57

2

0 y 1 0 x 1 0 z

53. 5 6 55. 0

A134 APPENDIX H Answers to Odd-Numbered Exercises

57. Fubini’s Theorem does not apply. The integrand has an infinite discontinuity at the origin.

EXERCISES 15.2 ■ PAGE 1059 1. 868 | 3 3. 1 | 6se 2 1d 5. 1 | 3 sin 1 7. (a) y | 0 y | 2 | 3x2x 2 x 2y dy dx (b) 56 15 9. (a) y | 0 y | 2 | y 2 xy dx dy (b) 6 | y12 11. 1 | 4 ln 17 13. 1 | 2s1 2 e29d 15. (a) (b)

0 x y

D

0 x y

D

17. Type I: D −hsx, yd | 0 < x < 1, 0 < y < xj, type II: D −hsx, yd | 0 < y < 1, y < x < 1j; 1 3 19. y | 0 ysx | 1 2sx y dy dx 1 y | 1 ysx | 4 | x22 y dy dx −y | 21 y | 2 | y 2 y dx dy −9 | y12 4 21. y | 0 y | 1 | cos21y 0 sin2x dx dy −y | 0 y | y2 | cos x 0 sin 2x dy dx −1 3 23. 1 2s1 2 cos 1d 25. 11 3 27. 0 29. (a) y | 0 y | 1 | y 0 s1 1 xyd dx dy (b) 5 8 31. 3 4 33. 31 | 8 35. 16 | 3 37. 128 | 15 39. 1 | 3 41. 0, 1.213; 0.713 43. 64 3

45. 10 3s2 or 5s2 3

47.

0 z

y

x (0, 0, 1)

(1, 0, 0) (0, 1, 0)

49.

0 z

y x y=x 3 z=œ„„„„„ 9-≈

y=3

3 3

51. 13,984,735,616y14,549,535 53. y2 55.

x y

0 y=x (0, 1) (1, 1) y | 0 y | 1 | x f sx, yd dy dx | 1

57.

x y

y=sin x y=1

x=sin_1y or

π 2 1

0 y | 0 y | 1 | sin21 y 0 f sx, yd dx dy

59. y

x 0 x=2 y=ln x or x=e† ln 2

1 2 y=0 y | 0 y | ln 2 | e y f sx, yd dx dy | 2

61. 1 | 6se 9 2 1d 63. 2 | 9(2s2 2 1) 65. 1 3(2s2 2 1) 67. 1 69. s3 2 < yys s4 2 x 2y 2 dA < 71. 3 4 75. 9 77. a 2b 1 3 2ab 2 79. a 2b

EXERCISES 15.3 ■ PAGE 1067 1. y 3y2 0 y 4 0 f sr cos , r sin d r dr d 3. y | 0 y | 3 1 f sr cos , r sin d r dr d 5. y | 0 y | 1 | 2y22 f sx, yd dx dy | 222y

7.

x y

_2 | _1 | 0 | 1 | 2 ¨=3π 4 ¨=π 4 R 3y4

9. 1250 3 11. sy4dscos 1 2 cos 9d 13. sy2ds1 2 e24d 15. 3 64 2 17. 3 | 2 2 4 19. 3 | 8 1 1 4 21. y12 23. (a) y | 0 y | y2 | 2 0 sr 1 r 3 cos sin d dr d (b) 1 2 25. (a) y 3y2 0 y 3 0 r 2 sin dr d (b) 9 27. (a) y | 0 y | y2 | sin 0 r 2 cos dr d (b) 1 12 29. 625 2 31. 4 33. 4 3a 3 35. sy3d(2 2 s2) 37. s8y3d(64 2 24s3) 39. sy4ds1 2 e24d 41. 1 120 43. 4.5951

APPENDIX H Answers to Odd-Numbered Exercises A135

45. 38 m3 47. 2ysa 1 bd 49. 15 16 51. (a) s y4 (b) s y2

EXERCISES 15.4 ■ PAGE 1078 1. 285 C 3. ( 3 4, 1 2) 5. 42k, (2, 85 28) 7. 6, ( 3 | 4, 3 | 2)

9. 8 | 15 k, (0, 4 | 7) 11. 1 8s1 2 3e22d, S e 2 2 5 e 2 2 3, 8se 3 2 4d 27se 3 2 3edD 13. (3 8, 3y16) 15. s0, 45ys14dd 17. s2ay5, 2ay5d if vertex is (0, 0) and sides are along positive axes 19. 409.2k, 182k, 591.2k 21. 7ka6y180, 7ka6y180, 7ka6y90 if vertex is s0, 0d and sides are along positive axes 23. bh3y3, b3hy3; bys3, hys3 25. a4y16, a4y16; ay2, ay2 27. m −3y64, sx, yd −S 16384s2 10395 , 0D, Ix −5 384 2 4 105, Iy −5 384 1 4 105, I0 −5 192 29. (a) 1 2 (b) 0.375 (c) 5 48 < 0.1042 31. (b) (i) e20.2 < 0.8187 (ii) 1 1 e21.8 2 e20.8 2 e21 < 0.3481 (c) 2, 5 33. (a) <0.500 (b) <0.632 35. (a) yyD kf1 2 1 20ssx 2 x0d2 1 sy 2 y0d2g dA, where D is the disk with radius 10 km centered at the center of the city (b) 200ky3 < 209k, 200(y2 2 8 9)k < 136k; on the edge

EXERCISES 15.5 ■ PAGE 1081 1. 13 3 s2 3. 12s35 5. 3s14 7. sy6d(13s13 2 1) 9. sy6d(17s17 2 5s5) 11. s2y3d(2s2 2 1) 13. a 2s 2 2d 15. 3.6258 17. (a) <1.83 (b) <1.8616 19. 45 8 s14 1 15 16 lnf(11s5 1 3s70)y(3s5 1 s70)g 21. 3.3213 25. sy6d(101s101 2 1)

EXERCISES 15.6 ■ PAGE 1092 1. 27 | 4 3. 16 | 15 5. 5 | 3 7. 3 ln 3 1 3 9. (a) y | 21 y | 1 | 12x 2 0 y 22z 0 x dy dz dx (b) 0 11. (a) y | 0 y | 2 | 22x 0 y x 2 0 sx 1 yd dy dz dx (b) 8 3 13. 27 | 2 15. y8 2 1 | 3 17. 65 | 28 19. 8 15 21. 16y3 23. 16 3 25. 8 15 27. (a) y | 0 y | 1 | 0 ys12y 2 | x 0 dz dy dx (b) 1 4 2 1 3

29. 0.985 31. z

y x 0 1 2 1 33. y | 22 y | 2 | 42x 2 0 ys42x 22y y2 2s42x 22y y2 f sx, y, zd dz dy dx −y | 0 ys42y | 4 | 2s42y ys42x 22y y2 2s42x 22y y2 f sx, y, zd dz dx dy −y | 21 y | 1 | 424z2 0 ys42y24z2 2s42y24z2 f sx, y, zd dx dy dz −y | 0 ys42yy2 | 4 | 2s42y y2 ys42y24z2 2s42y24z2 f sx, y, zd dx dz dy −y | 22 ys42x 2 y2 | 2 | 2s42x 2 y2 y | 42x 224z2 0 f sx, y, zd dy dz dx −y | 21 ys424z2 | 1 | 2s424z2 y | 42x 224z2 0 f sx, y, zd dy dx dz 35. y | 22 y | 2 | x 2 y | 4 | 22yy2 0 f sx, y, zd dz dy dx −y | 0 ysy | 4 | 2sy y | 22yy2 0 f sx, y, zd dz dx dy −y | 0 y | 2 | 422z 0 ysy 2sy f sx, y, zd dx dy dz −y | 0 y | 4 | 22yy2 0 ysy 2sy f sx, y, zd dx dz dy −y | 22 y | 2 | 22x 2y2 0 y 422z x 2 f sx, y, zd dy dz dx −y | 0 ys422z | 2 | 2s422z y | 422z x 2 f sx, y, zd dy dx dz 37. y | 0 y | 1 | sx y | 1 | 12y 0 f sx, y, zd dz dy dx −y | 0 y | 1 | 0 y | y 2 | 12y 0 f sx, y, zd dz dx dy − y | 0 y | 1 | 0 y | 12z | y 2 0 f sx, y, zd dx dy dz −y 0 y | 1 | 12y 0 y | 0 f sx, y, zd dx dz dy | y 2 − y | 0 y | 1 | 12sx 0 y 12z sx f sx, y, zd dy dz dx −y 0 y | 1 | s12zd2 0 y | sx f sx, y, zd dy dx dz | 12z 39. y | 0 y | 1 | y y | 1 | y 0 f sx, y, zd dz dx dy −y 0 y | 1 | 0 y | x | 0 f sx, y, zd dz dy dx | y

−y | 0 y | 1 | z y | 1 | 1 y f sx, y, zd dx dy dz −y 0 y | 1 | 0 y | y | y f sx, y, zd dx dz dy | 1

−y | 0 y | 1 | 0 y | x | x z f sx, y, zd dy dz dx −y 0 y | 1 | z y | 1 | z f sx, y, zd dy dx dz | x

41. 64 43. 3 | 2, (0, 0, 1 | 3) 45. a 5, s7ay12, 7ay12, 7ay12d 47. Ix −Iy −Iz −2 | 3kL5 49. 1 | 2kha 4 51. (a) m −y | 21 y | 1 | x 2 y | 1 | 12y 0 sx 2 1 y 2 dz dy dx (b) sx, y, zd, where x −s1ymd y | 21 y | 1 | x 2 y | 1 | 12y 0 xsx 2 1 y 2 dz dy dx, y −s1ymd y | 21 y | 1 | x 2 y | 1 | 12y 0 ysx 2 1 y 2 dz dy dx, and z −s1ymd y | 21 y | 1 | x 2 y | 1 | 12y 0 zsx 2 1 y 2 dz dy dx (c) y | 21 y | 1 | x 2 y | 1 | 12y 0 sx 2 1 y 2d3y2 dz dy dx 53. (a) 3 | 32 1 11 | 24 (b) S 9 1 44 , 30 1 128 | 28 | 45 1 220 , 45 1 208 135 1 660D (c) | 240s68 1 15d | 1 55. (a) 1 | 8 (b) 1 | 64 (c) | 5760 57. L3y8 | 1 59. (a) The region bounded by the ellipsoid x 2 1 2y 2 1 3z2 −1 (b) 4s6y45

EXERCISES 15.7 ■ PAGE 1100 1. (a)

x z

y 5 2 π 2 0 ”5, , 2’ π 2 (b)

y z

_3 6 0

x π 4 _

”6, _ , _3’ π 4 (0, 5, 2) (3s2 , 23s2 , 23)

A136 APPENDIX H Answers to Odd-Numbered Exercises

3. (a) (4 s2 , y4, 23) (b) (10, 2y6, s3 ) 5. Circular cylinder with radius 2 and axis the z-axis 7. Sphere, radius 2, centered at the origin 9. (a) z 2 −1 1 r cos 2 r 2 (b) z −r 2 cos 2

11.

x z

y z=8-r@

z=r@ 8

13. Cylindrical coordinates: 6 < r < 7, 0 < < 2, 0 < z < 20 15. (a) y | 0 y | 0 y | 1 | 22r 2 0 r 3 dz dr d (b) y3 17.

y z

x z=≈+¥ z=9 81 4

19. 384 21. 8 3 1 128 15 23. 2y5 25. 4 3(s2 2 1) 27. (a) 512 | 3 (b) (0, 0, 23 | 2 ) 29. Ka 2y8, s0, 0, 2ay3d 31. 0 33. (a) yyyC hsPdtsPd dV, where C is the cone (b) < 4.4 3 1018 J

EXERCISES 15.8 ■ PAGE 1106 1. (a)

x z

y ”2, , ’ 3π 4 π 2 2 π 2 0 3π 4 (b)

x z

y 4

π 3 π 4

_ ”4, _ , ’ π 3 π 4

(2s2 , s2 , 0) (s2 , 2 s6 , 2 s2 ) 3. (a) (3s2, y4, y2) (b) s4, 2y3, y6d 5. Bottom half of a cone 7. Horizontal plane 9. (a)  −3 (b)  2ssin2 cos 2 2 cos2d −1 11.

x z

y ∏=1

˙=π 6 1 13.

x z

y 0 ∏=3

∏=1

15. y4 <  < y2, 0 <  < 4 cos  17.

x y z

π 6 3 s9y4d(2 2 s3)

19. y | 0 y | y2 | 0 y | 3 | 2 0 f sr cos , r sin , zd r dz dr d 21. (a) y | y2 y | y2 y | 3y2 | 3 2 3 sin  d d d (b) 65 4 23. 312,500y7 25. 1688y15 27. y8 29. (s3 2 1)a 3y3 31. (a) 10 (b) (0, 0, 2.1) 33. (a) (0, 0, 7 12) (b) 11Ky960 35. (a) (0, 0, 3 8a) (b) 4Ka 5y15 (K is the density) 37. 1 3(2 2 s2), (0, 0, 3yf8(2 2 s2)g ) 39. (a) Ka4hy2 (K is the density) (b) Ka 2hs3a 2 1 4h2dy12 41. 5y6 43. (4s2 2 5)y15 45. 4096y21 47. 49. 136y99

EXERCISES 15.9 ■ PAGE 1116 1. (a) VI (b) I (c) IV (d) V (e) III (f) II 3. The parallelogram with vertices (0, 0), (6, 3), (12, 1), s6, 22d 5. The region bounded by the line y −1, the y-axis, and y −sx 7. x −1 3sv 2 ud, y −1 3su 1 2vd is one possible transformation, where S −hsu, vd | 21 < u < 1, 1 < v < 3j 9. x −u cos v, y −u sin v is one possible transformation, where S −5su, vd | 1 < u < s2, 0 < v < y26

APPENDIX H Answers to Odd-Numbered Exercises A137

11. 26 13. s 15. 2uvw 17. 23 19. 6 21. 2 ln 3 23. (a) 4 3abc (b) 1.083 3 1012 km3 (c) 4 15sa2 1 b2dabck 25. 8 5 ln 8 27 3 2 sin 1 29. e 2 e21

# CHAPTER 15 REVIEW  ■  PAGE 1118

True-False Quiz 1. True 3. True 5. True 7. True 9. False

Exercises 1. <64.0 3. 4e 2 2 4e 1 3 5. 1 2 sin 1 7. 2 3 9. y | 0 y | 4 2 f sr cos , r sin d r dr d 11. (s3, 3, 2), s4, y3, y3d 13. (2s2, 2s2, 4s3), (4, y4, 4s3) 15. (a) r 2 1 z 2 −4,  −2 (b) r −2,  sin  −2 17. The region inside the loop of the four-leaved rose r −sin 2 in the first quadrant 19. 1 | 2 sin 1 21. 1 | 2e 6 2 7 | 2 23. 1 | 4 ln 2 25. 8 27. 81y5 29. 81 2 31. y96 33. 64 15 35. 176 37. 2 3 39. 2ma 3y9 41. (a) 1 | 4 (b) ( 1 | 3, 8 | 15) (c) Ix −1 | 12, Iy −1 | 24; y −1ys3, x −1ys6 43. (a) s0, 0, hy4d (b) a 5hy15 45. ln(s2 1 s3) 1 s2y3 47. 486 5 49. 0.0512 51. (a) 1 | 15 (b) 1 | 3 (c) 1 45 53. y | 0 y | 1 | 0 ysy | 12z 2sy f sx, y, zd dx dy dz 55. 2ln 2 57. 0

PROBLEMS PLUS ■ PAGE 1121 1. 30 3. 1 2 sin 1 7. (b) 0.90 13. abcS 2 3 2 8 9s3D

# CHAPTER 16

EXERCISES 16.1 ■ PAGE 1129 1.

1

0 | 1 | x y 3.

0 x y

1 1

5.

x y

2

_2 _2 2 7. y

x 0

9.

x z

y 11.

x z

y

13. IV 15. I 17. III 19. IV 21. III

23. 4.5

4.5 4.5 4.5 The line y −2x

25. =f sx, yd −y 2 cossxyd i 1 fxy cossxyd 1 sinsxydg j 27. =f sx, y, zd − x sx 2 1 y 2 1 z2 i 1 y sx 2 1 y 2 1 z2 j 1 z sx 2 1 y 2 1 z2 k 29. =f sx, yd −sx 2 yd i 1 sy 2 xd j y

x 2 4

4

_4 _4 _2 _2 2

A138 APPENDIX H Answers to Odd-Numbered Exercises

31. III 33. II 35. 4

_4 4 _4

37. s2.04, 1.03d 39. (a) y

x 0 y −Cyx

(b) y −1yx, x . 0

EXERCISES 16.2 ■ PAGE 1141 1. 4 3s10 3y2 2 1d 3. 1638.4 5. 1 3 6 1 2 7. 5 2 9. s2y3 11. 1 12s14se 6 2 1d 13. 2 5se 2 1d 15. y2 2 1 | 6 s2 17. 35 | 3 19. (a) Positive (b) Negative 21. 1 20 23. 6 5 2 cos 1 2 sin 1 25. 0.5424 27. 94.8231 29. 3 1 2 | 3 | 2.5

2.5 2.5 | 2 | .5

31. (a) 11 8 2 1ye (b)

0 2.1 2.1

_0.2 F”r” ’’ F{r(1)}

F{r(0)} 1 œ„2

33. 172,704 5,632,705 s2s1 2 e214d 35. 2k, s4y, 0d 37. (a) x −s1ymd yC xsx, y, zd ds, y −s1ymd yC ysx, y, zd ds, z −s1ymd yC zsx, y, zd ds, where m −yC sx, y, zd ds (b) s0, 0, 3d 39. Ix −k(1 | 2 2 4 | 3), Iy −k(1 | 2 2 2 3) 41. 2 2 43. 7 3 45. (a) 2ma i 1 6mbt j, 0 < t < 1 (b) 2ma 2 1 9 2mb 2 47. < 2.26 3 104 J 49. (b) Yes 53. <22 J

EXERCISES 16.3 ■ PAGE 1151 1. 40 3. Not conservative 5. f sx, yd −ye xy 1 K 7. f sx, yd −ye x 1 x sin y 1 K 9. f sx, yd −y 2 sin x 1 x cos y 1 K 11. (b) 16 13. (a) 16 (b) f sx, yd −x 3 1 xy 2 1 K 15. (a) f sx, yd −e xy 1 K (b) e2 2 1 17. (a) f sx, yd −x 2 1 2y 2 (b) 221 19. (a) f sx, yd −1 3x 3y 3 (b) 29 21. (a) f sx, y, zd −x 2y 1 y 2z (b) 30 23. (a) f sx, y, zd −ye xz (b) 4 25. 4ye 27. It doesn’t matter which curve is chosen. 29. 31 4 31. No 33. Conservative 37. (a) Yes (b) Yes (c) Yes 39. (a) No (b) Yes (c) Yes

EXERCISES 16.4 ■ PAGE 1159 1. 120 3. 2 3 5. 4se3 2 1d 7. 29 5 9. 1 3 11. 224 13. 14 15. 216 3 17. 4 19. 1 | 154 2 4144 | 11252 1 7,578,368 | 253,125 < 0.0779 21. 2 1 12 23. 3 25. (c) 9 2 27. s4ay3, 4ay3d if the region is the portion of the disk x 2 1 y 2 −a 2 in the first quadrant 31. 0

EXERCISES 16.5 ■ PAGE 1168 1. (a) 0 (b) y 2z 2 1 x 2z 2 1 x 2y 2 3. (a) zex i 1 sxyez 2 yzexd j 2 xez k (b) yse z 1 e xd

5. (a) 2 sz s1 1 yd2 i 2 sx s1 1 zd2 j 2 sy s1 1 xd2 k

(b) 1 2sx s1 1 zd 1 1 2sy s1 1 xd 1 1 2sz s1 1 yd 7. (a) k2e y cos z, 2e z cos x, 2e x cos yl (b) e x sin y 1 e y sin z 1 e z sin x 9. (a) Negative (b) curl F −0 11. (a) Zero (b) curl F points in the negative z-direction. 15. f sx, y, zd −x 2y 3z 2 1 K 17. f sx, y, zd −x ln y 1 y ln z 1 K 19. Not conservative 21. No

EXERCISES 16.6 ■ PAGE 1180 1. P: yes; Q: no 3. Plane through s0, 3, 1d containing vectors k1, 0, 4l, k1, 21, 5l 5. Circular cone with axis the z-axis

APPENDIX H Answers to Odd-Numbered Exercises A139

7.

√ constant

z

y x 2

_2 0

0 0

1 1 u constant

9.

_1 0 x 1 0 y 1 _1 _1 0 z 1

√ constant u constant

11.

_1 0 x 1 _1 0 y 1 _1 0 z 1

√ constant

u constant

13. IV 15. I 17. III 19. x −u, y −v 2 u, z −2v 21. y −y, z −z, x −s1 1 y 2 1 1 4z 2 23. x −2 sin  cos , y −2 sin  sin , z −2 cos , 0 <  < y4, 0 < < 2 for x −x, y −y, z −s4 2 x 2 2 y 2, x 2 1 y 2 < 2g 25. x −6 sin  cos , y −6 sin  sin , z −6 cos , y6 <  < y2, 0 < < 2 29. x −x, y − 1 1 1 x 2 cos , y − 1 1 1 x 2 sin , 22 < x < 2, 0 < < 2

_2 0 x 2 0 y 1 _1 0 z 1 31. (a) Direction reverses (b) Number of coils doubles 33. 3x 2 y 1 3z −3 35. s3 2 x 2 1 2 y 1 z − 3 37. 2x 1 2z −1 39. 3s14 41. s14 43. 4 15s35y2 2 27y2 1 1d 45. s2y3d(2s2 2 1) 47. sy6ds653y2 2 1d 49. 4 51. R 2 < AsSd < s3 R 2 53. 3.5618 55. (a) 24.2055 (b) 24.2476

57. 45 8 s14 1 15 16 lnf(11s5 1 3s70)y(3s5 1 s70)g 59. (b) 2

0

2

2 1 0 | 2 | 1 | 0 z

y x

(c) y | 0 y | 2 0 s36 sin4u cos2v 1 9 sin4u sin2v 1 4 cos2u sin2u du dv 61. 4 63. 2a 2s 2 2d

EXERCISES 16.7 ■ PAGE 1192 1. 26.93 3. 900 5. 11s14 7. 2 3(2s2 2 1) 9. 171s14 11. s21y3 13. sy120d(25s5 1 1) 15. 7 4s21 2 17 12s17 17. 16 19. 0 21. 4 23. 713 180 25. 8 3 27. 0 29. 48 31. 2 1 8 3 33. 4.5822 35. 3.4895 37. yyS F dS −yyD fPs−hy−xd 2 Q 1 Rs−hy−zdg dA, where D −projection of S onto xz-plane 39. s0, 0, ay2d 41. (a) Iz −yyS sx 2 1 y 2dsx, y, zd dS (b) 4329s2y5 43. 0 kgys 45. 8 3a 3«0 47. 1248

EXERCISES 16.8 ■ PAGE 1199 3. 16 5. 0 7. 21 9. 217 20 11. 8 13. y2 15. (a) 81y2 (b)

2 5

0

5 z

0 y 2 2 | 2 | 0 x

A140 APPENDIX H Answers to Odd-Numbered Exercises

(c) x −3 cos t, y −3 sin t, z −1 2 3scos t 1 sin td, 0 < t < 2

_2 0 2 4

_2 0 | 2 | 2 | 0 _2 z

y x

17. 232 19. 2 21. 3

EXERCISES 16.9 ■ PAGE 1206 1. 9 2 3. 256y3 5. 9 2 7. 9y2 9. 0 11. 13. 16 15. 1 24 abcsa 1 4d 17. 2 19. 13y20 21. Negative at P1, positive at P2 23. div F . 0 in quadrants I, II; div F , 0 in quadrants III, IV

# CHAPTER 16 REVIEW  ■  PAGE 1209

True-False Quiz 1. False 3. True 5. False 7. False 9. True 11. True 13. False

Exercises 1. (a) Negative (b) Positive 3. 6s10 5. 4 15 7. 110 3 9. 11 12 2 4ye 11. f sx, yd −e y 1 xe xy 1 K 13. 0 15. 0 17. 28 25. 1 6(27 2 5s5) 27. sy60d(391s17 1 1) 29. 264y3 31. 0 33. 21 2 35. 4 37. 24 39. 21

PROBLEMS PLUS ■ PAGE 1213 7. (d) 4 s2 2 25 (e) 2 2r 2R

APPENDIXES

EXERCISES A ■ PAGE A9 1. 18 3. 5. 5 2 s5 7. 2 2 x 9. | x 1 1| −H x 1 1 2x 2 1 for x > 21 for x , 21 11. x 2 1 1 13. s22, `d 15. f21, `d

_2 | 0 | _1 | 0

17. s3, `d 19. s2, 6d

3 | 2 | 6

21. s0, 1g 23. f21, 1 2)

0 | 1 | _1 | 1 2 25. s2`, 1d ø s2, `d 27. f21, 1 2g

1 | 2 | _1 | 1 2

29. s2`, `d 31. (2s3, s3)

_œ„3 | 0 | œ„3

33. s2`, 1g 35. s21, 0d ø s1, `d

0 | 1 | _1 | 0 | 1 37. s2`, 0d ø ( 1 4, `)

0 1 4

39. 10 < C < 35 41. (a) T −20 2 10h, 0 < h < 12 (b) 230 °C < T < 20 °C 43. 6 3 2 45. 2, 24 3 47. s23, 3d 49. s3, 5d 51. s2`, 27g ø f23, `d 53. f1.3, 1.7g 55. f24, 21g ø f1, 4g 57. x > sa 1 bdcysabd 59. x . sc 2 bdya

EXERCISES B ■ PAGE A15 1. 5 3. s74 | 5. 2s37 | 7. 2 9. 29 2 17.

0 | 3 | x y x=3 19.

0 x y

xy=0

21. y −6x 2 15 23. 2x 2 3y 1 19 −0 25. 5x 1 y −11 27. y −3x 2 2 29. y −3x 2 3 31. y −5 33. x 1 2y 1 11 −0 35. 5x 2 2y 1 1 −0 37. m −21 | 3, | 39. m −0, | 41. m −3 | 4, b −0 | b −22 | b −23

0 x y

0

_2 x y

y=_2 0 x y

_3

43.

0 y

x 45.

0 y

x

APPENDIX H Answers to Odd-Numbered Exercises A141

47.

0 y

_2 | 2 | x 49.

0 y

x x 2 y 4

51.

0 y

x y=1-2x y=1+x 0, 1

53. s0, 24d 55. (a) s4, 9d (b) s3.5, 23d 57. s1, 22d 59. y −x 2 3 61. (b) 4x 2 3y 2 24 −0

EXERCISES C ■ PAGE A23 1. sx 2 3d2 1 sy 1 1d2 −25 3. x 2 1 y 2 −65 5. s2, 25d, 4 7. (21 2, 0), 1 | 2 9. (1 | 4, 21 | 4), s10 | y4 11. Parabola 13. Ellipse

0 x y

0 x y

_4 4 2

_2

15. Hyperbola 17. Ellipse

0 x y

_5 5

y=_ x 4 5 y= x 4 5

0 x y 1

_1 1 2 1 2 _

19. Parabola 21. Hyperbola

0 x y

_1 1 _1 y

0 x y=x 3 y=_ x 3 1

_1 23. Hyperbola 25. Ellipse

y

0 x y

0 x (1, 2)

27. Parabola 29. Parabola

(3, 4) y

0 x y

0 x 2

2 4

31. Ellipse 33.

0 x y

1 | 3 | 5

0 x y

(3, 9)

35. y −x 2 2 2x 37. 39. y

0 x 1

1 y

0 x _1 1

EXERCISES D ■ PAGE A33 1. 7y6 3. y20 5. 5 7. 720° 9. 75° 11. 267.5 8 13. 3 cm 15. 2 3 rad −s120yd° 17.

0 x y

315° 19.

0 x y

_ 3π 4

A142 APPENDIX H Answers to Odd-Numbered Exercises

21.

0 x y

2 rad

23. sins3y4d −1ys2 | , coss3y4d −21ys2 | , tans3y4d −21, cscs3y4d −s2 | , secs3y4d −2s2 | , cots3y4d −21 25. sins9y2d −1, coss9y2d −0, cscs9y2d −1, cots9y2d −0, tans9y2d and secs9y2d undefined 27. sins5y6d −1 | 2, coss5y6d −2s3 | y2, tans5y6d −21ys3 | , cscs5y6d −2, secs5y6d −22ys3 , cots5y6d −2s3 29. cos −4 | 5, tan −3 | 4, csc −5 | 3, sec −5 | 4, cot −4 3 31. sin  −s5 | y3, cos  −22 | 3, tan  −2s5 | y2, csc  −3ys5 , cot  −22ys5 33. sin  −21ys10 | , cos  −23ys10 | , tan  −1 | 3, csc  −2s10 | , sec  −2s10 | y3 35. 5.73576 cm 37. 24.62147 cm 59. 1 | 15(4 1 6s2 | ) 61. 1 | 15(3 1 8s2 | ) 63. 24 25 65. y3, 5y3 67. y4, 3y4, 5y4, 7y4 69. y6, y2, 5y6, 3y2 71. 0, , 2 73. 0 < x < y6 and 5y6 < x < 2 75. 0 < x , y4, 3y4 , x , 5y4, 7y4 , x < 2 77. /C −62°, a < 199.55, b < 241.52 79. 1355 m 81. 14.34457 cm2 83. y

0 x 1 1 2 π 3 5π 6 85. y

0 | 3π | x 2 π | π | 2π 2 5π 2 3π

87. y

0 x 1

_π | π | 2π

EXERCISES E ■ PAGE A40 1. s1 1 s2 | 1 s3 | 1 s4 | 1 s5 | 3. 34 1 35 1 36 5. 21 1 1 | 3 1 3 | 5 1 5 | 7 1 7 9 7. 110 1 210 1 310 1 ∙∙∙1 n10 9. 1 2 1 1 1 2 1 1 ∙∙∙1 s21dn21 11. o 10

i−1 i

13. o 19

i−1 i 1 1 15. o | i | n

i−1 2i 17. o 5

i−0 2i 19. o n

i−1 x i

21. 80 23. 3276 25. 0 27. 61 29. nsn 1 1d 31. nsn 2 1 6n 1 17dy3 33. nsn 2 1 6n 1 11dy3 35. nsn 3 1 2n 2 2 n 2 10dy4 41. (a) n 4 (b) 5100 2 1 (c) 97 300 (d) an 2 a0 43. 1 3 45. 14 49. 2n11 1 n 2 1 n 2 2

EXERCISES G ■ PAGE 000 1. (b) 0.405
