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
