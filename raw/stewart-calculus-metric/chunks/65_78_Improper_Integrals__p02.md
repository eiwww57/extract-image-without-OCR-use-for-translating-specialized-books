# 7.8 Improper Integrals

For the radioactive carbon isotope, 14C, used in radiocarbon dating, the value of k is 20.000121. Find the mean life of a 14C atom.

81. In a study of the spread of illicit drug use from an enthusiastic user to a population of N users, the authors model the number of expected new users by the equation

 −y | 0 cNs1 2 e2ktd | ` k e2t dt

where c , k , and  are positive constants. Evaluate this integral to express  in terms of c , N , k , and  . Source: F. Hoppensteadt et al., “Threshold Analysis of a Drug Use Epidemic Model,” Mathematical Biosciences 53 (1981): 79–87.

82. Dialysis treatment removes urea and other waste products from a patient’s blood by diverting some of the bloodflow externally through a machine called a dialyzer. The rate at which urea is removed from the blood (in mgymin) is often well described by the equation

ustd −r V C0e2rtyV

where r is the rate of flow of blood through the dialyzer (in mLymin), V is the volume of the patient’s blood (in mL), and C0 is the amount of urea in the blood (in mg) at time t −0. Evaluate the integral y ` 0 ustd and interpret it. 69–71 Find the values of p for which the integral converges and evaluate the integral for those values of p. 69. y 1 0 1 x p dx 70. y ` e 1 xsln xd p dx

71. y 1 0 x p ln x dx

72. (a) Evaluate the integral y` 0 x ne2x dx for n −0, 1, 2, and 3. (b) Guess the value of y` 0 x ne2x dx when n is an arbitrary positive integer. (c) Prove your guess using mathematical induction. 73. The Cauchy principal value of the integral y ` 2` f sxd dx is defined by

y ` 2` f sxd dx −lim t l` y t 2t f sxd dx

Show that y ` 2` x dx diverges but the Cauchy principal value of this integral is 0.

74. The average speed of molecules in an ideal gas is

v − 4 s S M 2RTD 3y2 y ` 0 v 3e2Mv 2ys2RT d dv

where M is the molecular weight of the gas, R is the gas con­ stant, T is the gas temperature, and v is the molecular speed. Show that v −Î 8RT M

75. We know from Example 1 that the region 5 −hsx, yd | x > 1, 0 < y < 1yxj has infinite area. Show that by rotating 5 about the x-axis we obtain a solid (called Gabriel’s horn) with finite volume.

76. Use the information and data in Exercise 6.4.35 to find the work required to propel a 1000-kg space vehicle out of the earth’s gravitational field.

77. Find the escape velocity v0 that is needed to propel a rocket of mass m out of the gravitational field of a planet with mass M and radius R. Use Newton’s Law of Gravitation (see Exer­ cise 6.4.35) and the fact that the initial kinetic energy of 1 2mv2 0 supplies the needed work.

78. Astronomers use a technique called stellar stereography to determine the density of stars in a star cluster from the observed (two-dimensional) density that can be analyzed from a photograph. Suppose that in a spherical cluster of radius R the density of stars depends only on the distance r from the center of the cluster. If the perceived star density is

83. Determine how large the number a has to be so that

y ` a 1 x 2 1 1 dx , 0.001 84. Estimate the numerical value of y` 0 e2x 2 dx by writing it as the sum of y4 0 e2x 2 dx and y` 4 e2x 2 dx. Approximate the first integral by using Simpson’s Rule with n −8 and show that the sec­ ond integral is smaller than y` 4 e24x dx, which is less than 0.0000001.

85–87 The Laplace Transform If f std is continuous for t > 0, the Laplace transform of f is the function F defined by

Fssd −y ` 0 f std e2st dt

and the domain of F is the set consisting of all numbers s for which the integral converges. 85. Find the Laplace transform of each of the following functions. (a) f std −1 (b) f std −e t (c) f std −t

86. Show that if 0 < f std < Me at for t > 0, where M and a are constants, then the Laplace transform Fssd exists for s . a.

87. Suppose that 0 < f std < Me at and 0 < f 9std < Ke at for t > 0, where f 9 is continuous. If the Laplace transform of f std is Fssd and the Laplace transform of f 9std is Gssd, show that

Gssd −sFssd 2 f s0d s . a 88. If y` 2` f sxd dx is convergent and a and b are real numbers, show that y | 2` f sxd dx 1 y | a | a f sxd dx −y | ` | 2` f sxd dx 1 y | b | ` b f sxd dx

89. Show that y` | 0 x 2e2x 2 dx −1 | 2 y` | 0 e2x 2 dx. 90. Show that y` 0 e2x 2 dx −y1 0 s2ln y dy by interpreting the integrals as areas.

91. Find the value of the constant C for which the integral

y ` 0 S 1 sx 2 1 4 2 C x 1 2D dx converges. Evaluate the integral for this value of C.

92. Find the value of the constant C for which the integral

y `

0 S x x 2 1 1 2 C 3x 1 1D dx converges. Evaluate the integral for this value of C.

93. Suppose f is continuous on f0, `d and limx l ` f sxd −1. Is it possible that y ` 0 f sxd dx is convergent?

94. Show that if a . 21 and b . a 1 1, then the following integral is convergent.

y ` 0 x a 1 1 x b dx

7 REVIEW

CONCEPT CHECK

1. State the rule for integration by parts. In practice, how do you use it?

2. How do you evaluate y sinmx cosnx dx if m is odd? What if n is odd? What if m and n are both even?

3. If the expression sa 2 2 x 2 occurs in an integral, what substitution might you try? What if sa 2 1 x 2 occurs? What if sx 2 2 a 2 occurs?

4. What is the form of the partial fraction decomposition of a rational function PsxdyQsxd if the degree of P is less than the degree of Q and Qsxd has only distinct linear factors? What if a linear factor is repeated? What if Qsxd has an irreducible quadratic factor (not repeated)? What if the quadratic factor is repeated? Answers to the Concept Check are available at StewartCalculus.com.

5. State the rules for approximating the definite integral yb a f sxd dx with the Midpoint Rule, the Trapezoidal Rule, and Simpson’s Rule. Which would you expect to give the best estimate? How do you approximate the error for each rule?

6. Define the following improper integrals. (a) y ` a f sxd dx (b) y b 2` f sxd dx (c) y ` 2` f sxd dx

7. Define the improper integral yb a f sxd dx for each of the follow­ ing cases. (a) f has an infinite discontinuity at a. (b) f has an infinite discontinuity at b. (c) f has an infinite discontinuity at c, where a , c , b.

8. State the Comparison Theorem for improper integrals.

Determine whether the statement is true or false. If it is true, explain why. If it is false, explain why or give an example that disproves the statement. 1. y tan21x dx can be evaluated using integration by parts. 2. y x 5e x dx can be evaluated by applying integration by parts five times.

3. To evaluate y dx s25 1 x 2 an appropriate trigonometric substitution is x −5 sin .

4. To evaluate y dx s9 1 e 2x we can use the formula in entry 25 of the Table of Integrals to obtain ln(e x 1 s9 1 e 2x ) 1 C. 5. xsx 2 1 4d x 2 2 4 can be put in the form A x 1 2 1 B x 2 2. 6.  x 2 1 4 xsx 2 2 4d can be put in the form A x 1 B x 1 2 1 C x 2 2. 7.  x 2 1 4 x 2sx 2 4d can be put in the form A x 2 1 B x 2 4. 8.  x 2 2 4 xsx 2 1 4d can be put in the form A x 1 B x 2 1 4. 9. y 4 0 x x 2 2 1 dx −1 2 ln 15

10. y | 1 1 | ` x s2 dx is convergent. 11. If y ` 2` f sxd dx is convergent, then y ` 0 f sxd dx is convergent.

12. The Midpoint Rule is always more accurate than the Trapezoidal Rule.

13. (a) Every elementary function has an elementary derivative. (b) Every elementary function has an elementary antide­rivative. 14. If f is continuous on f0, `d and y` 1 f sxd dx is convergent, then y` 0 f sxd dx is convergent.

15. If f is a continuous, decreasing function on f1, `d and limx l ` f sxd −0, then y ` 1 f sxd dx is convergent. 16. If y | a f sxd dx and y | ` | ` a tsxd dx are both convergent, then y ` a f f sxd 1 tsxdg dx is convergent. 17. If y | a f sxd dx and y | ` | ` a tsxd dx are both divergent, then y ` a f f sxd 1 tsxdg dx is divergent. 18. If f sxd < tsxd and y ` 0 tsxd dx diverges, then y ` 0 f sxd dx also diverges. TRUE-FALSE QUIZ

Note: Additional practice in techniques of integration is provided in Exercises 7.5. 1–50 Evaluate the integral. 1. y 2 1 sx 1 1d2 x dx 2. y 2 1 x sx 1 1d2 dx

3. y esin x sec x dx 4. y y6 0 t sin 2t dt

5. y dt 2t 2 1 3t 1 1 6. y 2 1 x 5 ln x dx

7. y y2 0 sin3 cos2 d 8. y dx x 2s16 2 x 2

9. y sinsln td t dt 10. y 1 0 sarctan x 1 1 x 2 dx 11. y x sln xd2 dx 12. y sin x cos x lnscos xd dx 13. y 2 1 sx 2 2 1 x dx 14. y e 2x 1 1 e 4x dx 15. y e s 3 x dx 16. y x 2 1 2 x 1 2 dx

17. y x 2 tan21x dx 18. y sx 1 2d2sx 1 1d20 dx 19. y x 2 1 x 2 1 2x dx 20. y sec 6 tan 2 d

21. y x cosh x dx 22. y x 2 1 8x 2 3 x 3 1 3x 2 dx

23. y dx sx 2 2 4x 24. y 2sx sx dx

25. y x 1 1 9x 2 1 6x 1 5 dx 26. y tan5 sec3 d 27. y 2 0 sx 2 2 2x 1 2 dx 28. y cos st dt 29. y dx xsx 2 1 1 30. y e x cos x dx EXERCISES

31. y x sin(s1 1 x 2 ) s1 1 x 2 dx 32. y dx x 1y2 1 x 1y4

33. y 3x 3 2 x 2 1 6x 2 4 sx 2 1 1dsx 2 1 2d dx 34. y x sin x cos x dx 35. y y2 0 cos3x sin 2x dx 36. y s 3 x 1 1 s 3 x 2 1 dx

37. y 3 23 x 1 1 | x| dx 38. y dx e xs1 2 e22x 39. y ln 10 0 e xse x 2 1 e x 1 8 dx 40. y y4 0 x sin x cos3x dx

41. y x 2 s4 2 x 2d3y2 dx 42. y sarcsin xd2 dx 43. y 1 sx 1 x 3y2 dx 44. y 1 2 tan 1 1 tan d

45. y scos x 1 sin xd2 cos 2x dx 46. y x cos3sx 2dssinsx 2d dx 47. y 1y2 0 xe 2x s1 1 2xd2 dx 48. y y3 y4 stan sin 2 d

49. y 1 se x 2 4 dx 50. y x sin(s1 1 x 2 ) dx

51–60 Evaluate the integral or show that it is divergent. 51. y ` 1 1 s2x 1 1d3 dx 52. y ` 1 ln x x 4 dx

53. y ` 2 dx x ln x 54. y 6 2 y sy 2 2 dy 55. y 4 0 ln x sx dx 56. y 1 0 1 2 2 3x dx

57. y 1 0 x 2 1 sx dx 58. y 1 21 dx x 2 2 2x

59. y ` 2` dx 4x 2 1 4x 1 5 60. y ` 1 tan21x x 2 dx

61–62 Evaluate the indefinite integral. Illustrate, and check that your answer is reasonable, by graphing both the function and its antiderivative (take C −0).

61. y lnsx 2 1 2x 1 2d dx 62. y x 3 sx 2 1 1 dx ; 63. Graph the function f sxd −cos2x sin3x and use the graph to guess the value of the integral y2 0 f sxd dx. Then evaluate the integral to confirm your guess. 64. (a) How would you evaluate y x 5e22x dx by hand? (Don’t actually carry out the integration.) (b) How would you evaluate y x 5e22x dx using a table of integrals? (Don’t actually do it.) (c) Use a computer to evaluate y x 5e22x dx. (d) Graph the integrand and the indefinite integral on the same screen.

65–68 Use the Table of Integrals on Reference Pages 6–10 to evaluate the integral.

65. y s4x 2 2 4x 2 3 dx 66. y csc5t dt 67. y cos x s4 1 sin2 x dx 68. y cot x s1 1 2 sin x dx

69. Verify Formula 33 in the Table of Integrals (a) by differen­ tiation and (b) by using a trigonometric substitution.

70. Verify Formula 62 in the Table of Integrals. 71. Is it possible to find a number n such that y ` 0 x n dx is convergent? 72. For what values of a is y ` 0 e ax cos x dx convergent? Evaluate the integral for those values of a.

73–74 Use (a) the Trapezoidal Rule, (b) the Midpoint Rule, and (c) Simpson’s Rule with n −10 to approximate the given integral. Round your answers to six decimal places.

73. y | 2 1 | 4 ln x dx 74. y 4 1 sx cos x dx

75. Estimate the errors involved in Exercise 73, parts (a) and (b). How large should n be in each case to guarantee an error of less than 0.00001?

76. Use Simpson’s Rule with n −6 to estimate the area under the curve y −e xyx from x −1 to x −4. 77. The speedometer reading (v) on a car was observed at 1-minute intervals and recorded in the chart. Use Simpson’s Rule to estimate the distance traveled by the car.

t (min) | v (kmyh) | t (min) | v (kmyh)

0 | 64 | 6 | 90 1 | 67 | 7 | 91 2 | 72 | 8 | 91 3 | 78 | 9 | 88 4 | 83 | 10 | 90 5 86 ;

78. A population of honeybees increased at a rate of rstd bees per week, where the graph of r is as shown. Use Simpson’s Rule with six subintervals to estimate the increase in the bee population during the first 24 weeks.

r

0 4 | 8 | 12 | 16 | 20 | 24 (weeks) t 4000 8000 12000

79. (a) If f sxd −sinssin xd, use a computer algebra system to compute f s4dsxd and then use a graph to find an upper bound for | f s4dsxd|. (b) Use Simpson’s Rule with n −10 to approximate y 0 f sxd dx and use part (a) to estimate the error. (c) How large should n be to guarantee that the size of the error in using Sn is less than 0.00001?

80. Suppose you are asked to estimate the volume of a football. You measure and find that a football is 28 cm long. You use a piece of string and measure the circumference at its widest point to be 53 cm. The circumference 7 cm from each end is 45 cm. Use Simpson’s Rule to make your estimate.

28 cm

81. Use the Comparison Theorem to determine whether the integral is convergent or divergent. (a) y ` 1 2 1 sin x sx dx (b) y ` 1 1 s1 1 x 4 dx 82. Find the area of the region bounded by the hyperbola y 2 2 x 2 −1 and the line y −3. 83. Find the area bounded by the curves y −cos x and y −cos2x between x −0 and x −.

84. Find the area of the region bounded by the curves y −1y(2 1 sx | ), y −1y(2 2 sx | ), and x −1. 85. The region under the curve y −cos2x, 0 < x < y2, is rotated about the x-axis. Find the volume of the resulting solid.

86. The region in Exercise 85 is rotated about the y-axis. Find the volume of the resulting solid.

87. If f 9 is continuous on f0, `d and lim x l ` f sxd −0, show that

y ` 0 f 9sxd dx −2f s0d

88. We can extend our definition of average value of a continu­ ous function to an infinite interval by defining the average value of f on the interval fa, `d to be

favg −lim t l ` 1 t 2 a y t a f sxd dx

(a) Find the average value of y −tan21x on the interval f0, `d. (b) If f sxd > 0 and y` a f sxd dx is divergent, show that the average value of f on the interval fa, `d is lim x l ` f sxd, if this limit exists. (c) If y ` a f sxd dx is convergent, what is the average value of f on the interval fa, `d? (d) Find the average value of y −sin x on the interval f0, `d.

89. Use the substitution u −1yx to show that

y ` 0 ln x 1 1 x 2 dx −0

90. The magnitude of the repulsive force between two point charges with the same sign, one of size 1 and the other of size q, is

F − q 4«0r 2

where r is the distance between the charges and «0 is a con­ stant. The potential V at a point P due to the charge q is defined to be the work expended in bringing a unit charge to P from infinity along the straight line that joins q and P. Find a formula for V.

EXAMPLE (a) Prove that if f is a continuous function, then

y | 0 fsxd dx −y | a | a 0 fsa 2 xd dx

(b) Use part (a) to show that

y y2 0 sinnx sinnx 1 cosnx dx − 4

for all positive numbers n.

SOLUTION (a) At first sight, the given equation may appear somewhat baffling. How is it possible to connect the left side to the right side? Connections can often be made through one of the principles of problem solving: introduce something extra. Here the extra ingredient is a new variable. We often think of introducing a new variable when we use the Substitution Rule to integrate a specific function. But that technique is still useful in the present circumstance in which we have a general function f. Once we think of making a substitution, the form of the right side suggests that it should be u −a 2 x. Then du −2dx. When x −0, u −a; when x −a, u −0. So

y | 0 fsa 2 xd dx −2y | a | a fsud du −y | 0 | a 0 fsud du

But this integral on the right side is just another way of writing y a 0 fsxd dx. So the given equation is proved. (b) If we let the given integral be I and apply part (a) with a −y2, we get

I −y y2 0 sinnx sinnx 1 cosnx dx −y y2 0 sinnsy2 2 xd sinnsy2 2 xd 1 cosnsy2 2 xd dx

A well-known trigonometric identity tells us that sinsy2 2 xd −cos x and cossy2 2 xd −sin x, so we get

I −y y2 0 cosnx cosnx 1 sinnx dx

Notice that the two expressions for I are very similar. In fact, the integrands have the same denominator. This suggests that we should add the two expressions. If we do so, we get

2I −y y2 0 sinnx 1 cosnx sinnx 1 cosnx dx −y y2 0 1 dx − 2

Therefore I −y4. ■ Cover up the solution to the example and try it yourself first.

PS You may wish to review the Principles of Problem Solving following Chapter 1.

The computer-generated graphs in Figure 1 make it seem plausible that all of the integrals in the example have the same value. The graph of each integrand is labeled with the corresponding value of n.

1

0 1 2 4 3

π 2

FIGURE 1 Problems Plus

1. Three mathematics students have ordered a 36-centimeter pizza. Instead of slicing it in the traditional way, they decide to slice it by parallel cuts, as shown in the figure. Being math­ ematics majors, they are able to determine where to slice so that each gets the same amount of pizza. Where are the cuts made? 2. Evaluate the integral y 1 x 7 2 x dx

 The straightforward approach would be to start with partial fractions, but that would be brutal. Try a substitution.

3. Evaluate y | 0 (s | 1 | 3 1 2 x7 2 s | 7 1 2 x 3 | ) dx. 4. Suppose that f is a function that is continuous and increasing on [0, 1] such that f s0d −0 and f s1d −1. Show that y 1 0 f f sxd 1 f 21sxdg dx −1

5. If f is an even function, r . 0, and a . 0, show that

y | 2r f sxd | r | 1 1 a x dx −y | r 0 f sxd dx

Hint: 1 1 1 u 1 1 1 1 u21 −1. 6. The centers of two disks with radius 1 are one unit apart. Find the area of the union of the two disks. 7. An ellipse is cut out of a circle with radius a. The major axis of the ellipse coincides with a diameter of the circle and the minor axis has length 2b. Prove that the area of the remaining part of the circle is the same as the area of an ellipse with semiaxes a and a 2 b. 8. A man initially standing at the point O walks along a pier pulling a rowboat by a rope of length L. The man keeps the rope straight and taut. The path followed by the boat is a curve called a tractrix and it has the property that the rope is always tangent to the curve (see the figure). (a) Show that if the path followed by the boat is the graph of the function y −f sxd, then

f 9sxd −dy dx −2sL 2 2 x 2 x

(b) Determine the function y −f sxd.

9. A function f is defined by f sxd −y 0 cos t cossx 2 td dt, 0 < x < 2. Find the minimum value of f.

10. If n is a positive integer, prove that y 1 0 sln xdn dx −s21dnn! . 11. Show that y 1 0 s1 2 x 2dn dx − 22nsn!d2 s2n 1 1d! Hint: Start by showing that if In denotes the integral, then

Ik11 −2k 1 2 2k 1 3 Ik ; Problems

36 cm

FIGURE FOR PROBLEM 1

y

x O (L, 0) (x, y) L pier

FIGURE FOR PROBLEM 8

12. Suppose that f is a positive function such that f 9 is continuous. (a) How is the graph of y −f sxd sin nx related to the graph of y −f sxd? What happens as n l `? (b) Make a guess as to the value of the limit

lim n l ` y 1 0 f sxd sin nx dx

based on graphs of the integrand. (c) Using integration by parts, confirm the guess that you made in part (b). [Use the fact that, since f 9 is continuous, there is a constant M such that | f 9sxd| < M for 0 < x < 1.] 13. If 0 , a , b, find

lim t l 0 Hy 1 0 fbx 1 as1 2 xdgt dxJ 1yt

14. Graph f sxd −sinse xd and use the graph to estimate the value of t such that yt11 t f sxd dx is a maximum. Then find the exact value of t that maximizes this integral. 15. Evaluate y ` 21S x 4 1 1 x 6D 2 dx .

16. Evaluate y stan x dx. 17. The circle with radius 1 shown in the figure touches the curve y −| 2x| twice. Find the area of the region that lies between the two curves. 18. A rocket is fired straight up, burning fuel at the constant rate of b kilograms per second. Let v −vstd be the velocity of the rocket at time t and suppose that the velocity u of the exhaust gas is constant. Let M −Mstd be the mass of the rocket at time t and note that M decreases as the fuel burns. If we neglect air resistance, it follows from Newton’s Second Law that

F −M dv dt 2 ub where the force F −2Mt. Thus

1 M dv dt 2 ub −2Mt Let M1 be the mass of the rocket without fuel, M2 the initial mass of the fuel, and M0 −M1 1 M2. Then, until the fuel runs out at time t −M2yb, the mass is M −M0 2 bt. (a) Substitute M −M0 2 bt into Equation 1 and solve the resulting equation for v. Use the initial condition vs0d −0 to evaluate the constant. (b) Determine the velocity of the rocket at time t −M2yb. This is called the burnout velocity. (c) Determine the height of the rocket y −ystd at the burnout time. (d) Find the height of the rocket at any time t. ;

;

FIGURE FOR PROBLEM 17 y=| 2x | y

0 x
