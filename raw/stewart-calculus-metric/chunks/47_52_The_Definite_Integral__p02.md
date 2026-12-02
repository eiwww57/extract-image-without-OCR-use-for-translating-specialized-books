# 5.2 The Definite Integral

SOLUTION Because fsxd −e2x 2 is a decreasing function on f0, 1g, its absolute maximum value is M −fs0d −1 and its absolute minimum value is m −fs1d −e21. Thus, by Property 8, e21s1 2 0d < y 1 0 e2x 2 dx < 1s1 2 0d

or e21 < y 1 0 e2x 2dx < 1 Since e21 < 0.3679, we can write 0.367 < y 1 0 e2x 2 dx < 1 n

The result of Example 9 is illustrated in Figure 18. The integral is greater than the area of the lower rectangle and less than the area of the square. y

x 1 0 1 y=1

y=e–x2

y=1/e

FIGURE 18

5.2 Exercises

1. Evaluate the Riemann sum for f sxd −x 2 1, 26 < x < 4, with five subintervals, taking the sample points to be right endpoints. Explain, with the aid of a diagram, what the Riemann sum represents. 2. If fsxd −cos x 0 < x < 3y4 evaluate the Riemann sum with n −6, taking the sample points to be left endpoints. (Give your answer correct to six decimal places.) What does the Riemann sum represent? Illustrate with a diagram. 3. If f sxd −x 2 2 4, 0 < x < 3, evaluate the Riemann sum with n −6, taking the sample points to be midpoints. What does the Riemann sum represent? Illustrate with a diagram. 4. (a) Evaluate the Riemann sum for f sxd −1yx, 1 < x < 2, with four terms, taking the sample points to be right endpoints. (Give your answer correct to six decimal places.) Explain what the Riemann sum represents with the aid of a sketch. (b) Repeat part (a) with midpoints as the sample points. 5. The graph of a function f is given. Estimate y 10 0 f sxd dx using five subintervals with (a) right endpoints, (b) left endpoints, and (c) midpoints.

x y

0 1

1 6. The graph of a function t is shown. Estimate y4 22 tsxd dx with six subintervals using (a) right endpoints, (b) left endpoints, and (c) midpoints.

x y

0 1

1

7. A table of values of an increasing function f is shown. Use the table to find lower and upper estimates for y 30 10 f sxd dx.

x | 10 | 14 | 18 | 22 | 26 | 30

fsxd | 212 | 26 | 22 | 1 | 3 | 8

8. The table gives the values of a function obtained from an experiment. Use them to estimate y 9 3 f sxd dx using three equal subintervals with (a) right endpoints, (b) left end­points, and (c) midpoints. If the function is known to be an increasing function, can you say whether your estimates are less than or greater than the exact value of the integral?

x | 3 | 4 | 5 | 6 | 7 | 8 | 9

fsxd | 23.4 | 22.1 | 20.6 | 0.3 | 0.9 | 1.4 | 1.8

23–24 Show that the definite integral is equal to limn l ` Rn and then evaluate the limit.

23. y 4 0 sx 2 x 2d dx, Rn −4 n o n

i−1 F 4 i n 2 16 i 2 n2 G 24. y 3 1 sx 3 1 5x 2d dx, Rn −2 n o n

i−1 F6 1 26 i n 1 32 i 2 n2 1 8 i 3 n3G

25–26 Express the integral as a limit of Riemann sums using right endpoints. Do not evaluate the limit. 25. y 3 1 s4 1 x2 dx

26. y 5 2 Sx 2 1 1 xD dx

27–34 Use the form of the definition of the integral given in Theorem 4 to evaluate the integral. 27. y 2 0 3x dx 28. y 3 0 x 2 dx

29. y 3 0 s5x 1 2d dx 30. y 4 0 s6 2 x 2d dx

31. y 5 1 s3x 2 1 7xd dx 32. y 2 21 s4x 2 1 x 1 2d dx

33. y 1 0 sx 3 2 3x 2d dx 34. y 2 0 s2x 2 x 3d dx

35. The graph of f is shown. Evaluate each integral by inter-­ preting it in terms of areas. (a) y 2 0 f sxd dx (b) y 5 0 f sxd dx

(c) y 7 5 f sxd dx (d) y 7 3 f sxd dx

(e) y 7 3 | f sxd| dx (f ) y 0 2 f sxd dx

x y

0 2

2 | 4 | 6 | 8 y=ƒ 9–10 Use the Midpoint Rule with n −4 to approximate the integral. 9. y 8 0 x 2 dx 10. y 2 0 s8x 1 3d dx

11–14 Use the Midpoint Rule with the given value of n to approximate the integral. Round the answer to four decimal places. 11. y 3 0 esx dx, n −6 12. y 1 0 sx 3 1 1 dx, n −5

13. y 3 1 x x 2 1 8 dx, n −5 14. y 0 x sin2x dx, n −4

15. Use a computer algebra system that evaluates midpoint approximations and graphs the corresponding rectangles (use RiemannSum or middlesum and middlebox commands in Maple) to check the answer to Exercise 13 and illustrate with a graph. Then repeat with n −10 and n −20.

16. Use a computer algebra system to compute the left and right Riemann sums for the function f sxd −xysx 1 1d on the interval f0, 2g with n −100. Explain why these estimates show that

0.8946 , y 2 0 x x 1 1 dx , 0.9081

17. Use a calculator or computer to make a table of values of right Riemann sums Rn for the integral y 0 sin x dx with n −5, 10, 50, and 100. What value do these numbers appear to be approaching?

18. Use a calculator or computer to make a table of values of left and right Riemann sums Ln and Rn for the integral y2 0 e2x 2 dx with n −5, 10, 50, and 100. Between what two numbers must the value of the integral lie? Can you make a similar statement for the integral y2 21 e2x 2 dx ? Explain.

19–22 Express the limit as a definite integral on the given interval.

19. lim n l ` o n

i−1 e xi 1 1 xi Dx, f0, 1g

20. lim n l ` o n

i−1 xis1 1 x 3 | i Dx, | f2, 5g

21. lim n l ` o n

i−1 f5sxi*d3 2 4xi*g Dx, f2, 7]

22. lim n l ` o n

i−1 xi* sxi*d2 1 4 Dx, f1, 3g

36. The graph of t consists of two straight lines and a semi­- circle. Evaluate each integral by interpreting it in terms of areas. (a) y 2 0 tsxd dx (b) y 6 2 tsxd dx (c) y 7 0 tsxd dx

x y

0 2

4 7 4 y=©

37–38 (a) Use the form of the definition of the integral given in Theorem 4 to evaluate the given integral. (b) Confirm your answer to part (a) graphically by interpreting the integral in terms of areas. 37. y 3 0 4x dx 38. y 21 (2 2 1 | 4 | 2 x) dx

39–40 (a) Find an approximation to the integral using a Riemann sum with right endpoints and n −8. (b) Draw a diagram like Figure 3 to illustrate the approximation in part (a). (c) Use Theorem 4 to evaluate the integral. (d) Interpret the integral in part (c) as a difference of areas and illustrate with a diagram like Figure 4. 39. y 8 0 s3 2 2xd dx 40. y 4 0 sx 2 2 3xd dx

41–46 Evaluate the integral by interpreting it in terms of areas. 41. y 5 22 s10 2 5xd dx 42. y 3 21 s2x 2 1d dx

43. y 3 24 | | 1 | 2 x| dx 44. y 1 0 | 2x 2 1| dx

45. y 0 23 (1 1 s9 2 x 2 ) dx 46. y 24 (2x 2 s16 2 x 2 | 4 | ) dx

47. Prove that y b a x dx −b 2 2 a 2 2 .

48. Prove that y b a x 2 dx −b 3 2 a 3 3 . 49–50 Express the integral as a limit of sums. Then evaluate, using a computer algebra system to find both the sum and the limit. 49. y 0 sin 5x dx 50. y 10 2 x 6 dx

51. Evaluate y 1 1 s1 1 x 4 dx.

52. Given that y 0 sin4 x dx −3 8, what is y 0 sin4 d ?

53. In Example 5.1.2 we showed that y 0 x 2 dx −1 | 1 | 3. Use this fact and the properties of integrals to evaluate y 1 0 s5 2 6x 2d dx.

54. Use the properties of integrals and the result of Example 4 to evaluate y | 1 s2e x 2 1d dx. | 3 55. Use the result of Example 4 to evaluate y 3 1 e x12 dx. 56. Use the result of Exercise 47 and the fact that y y2 0 cos x dx −1 (from Exercise 5.1.33), together with the properties of integrals, to evaluate y y2 0 s2 cos x 2 5xd dx. 57. Write as a single integral in the form yb a f sxd dx :

y | 22 f sxd dx 1 y | 2 | 2 f sxd dx 2 y | 5 | 21 22 f sxd dx

58. If y | 2 f sxd dx −7.3 and y | 8 | 2 f sxd dx −5.9, find y | 4 | 4 f sxd dx. | 8 59. If y | 0 f sxd dx −37 and y | 9 | 0 tsxd dx −16, find | 9

y 9 0 f2 f sxd 1 3tsxdg dx

60. Find y | 0 f sxd dx if | 5 f sxd −H 3 for x , 3 x for x > 3

61. For the function f whose graph is shown, list the following quantities in increasing order, from smallest to largest, and explain your reasoning. (A)	y | 0 f sxd dx | 8 | (B)	y | 0 f sxd dx | 3 | (C)	y | 3 f sxd dx | 8 (D)	y | 4 f sxd dx | 8 | (E) f 9s1d y

0 x 2

5

75–76 Use properties of integrals, together with Exercises 47 and 48, to prove the inequality. 75. y 3 1 sx 4 1 1 dx > 26 3 76. y y2 0 x sin x dx < 2 8

77. Which of the integrals y 1 arctan x dx, y | 2 | 1 arctan sx dx, and | 2 y 2 1 arctanssin xd dx has the largest value? Why? 78. Which of the integrals y 0 cossx 2d dx, y | 0.5 | 0 cos sx dx is larger? | 0.5 Why?

79. Prove Property 3 of integrals.

80. (a) For the function f shown in the graph, verify graphically that the following inequality holds:

uy | a f sxd dx u < y | b | a | f sxd| dx | b

a | 0 | b | x y

f

(b) Prove that the inequality from part (a) holds for any function f that is continuous on [a, b]. (c) Show that

uy | a f sxd sin 2x dx u < y | b | a | f sxd| dx | b

81. Let f sxd −0 if x is any rational number and f sxd −1 if x is any irrational number. Show that f is not integrable on f0, 1g.

82. Let f s0d −0 and f sxd −1yx if 0 , x < 1. Show that f is not integrable on f0, 1g. [Hint: Show that the first term in the Riemann sum, f sx1*d Dx, can be made arbitrarily large.]

83–84 Express the limit as a definite integral.

83. lim n l ` o n

i−1 i 4 n 5 [Hint: Consider f sxd −x 4.]

84. lim n l ` 1 n o n

i−1 1 1 1 siynd2

85. Find y 2 1 x 22 dx. Hint: Choose xi* to be the geometric mean of xi21 and xi (that is, xi* −sxi21xi ) and use the identity

1 msm 1 1d −1 m 2 1 m 1 1 62. If Fsxd −y x 2 f std dt, where f is the function whose graph is given, which of the following values is largest? (A)	Fs0d | (B)	Fs1d | (C)	Fs2d (D)	Fs3d (E)	Fs4d

y

0 | 1 | 2 | 3 | 4 | t y=f(t)

63. Each of the regions A, B, and C bounded by the graph of f and the x-axis has area 3. Find the value of y 2 24 f f sxd 1 2x 1 5g dx

y

_4 | _2 | 0 | 2 | x A B C

64. Suppose f has absolute minimum value m and absolute maximum value M. Between what two values must y 2 0 f sxd dx lie? Which property of integrals allows you to make your conclusion? 65–68 Use the properties of integrals to verify the inequality without evaluating the integrals. 65. y 4 0 sx 2 2 4x 1 4d dx > 0

66. y 1 0 s1 1 x 2 dx < y 1 0 s1 1 x dx

67. 2 < y 1 21 s1 1 x 2 dx < 2s2

68. | 12 < y | y6 sin x dx < s3 | y3 12

69–74 Use Property 8 of integrals to estimate the value of the integral. 69. y 1 0 x3 dx 70. y 3 0 1 x 1 4 dx 71. y y3 y4 tan x dx 72. y 2 0 sx 3 2 3x 1 3d dx

73. y 2 0 xe2x dx 74. y 2 sx 2 2 sin xd dx

1. (a) Draw the line y −2t 1 1 and use geometry to find the area under this line, above the t-axis, and between the vertical lines t −1 and t −3. (b) If x . 1, let Asxd be the area of the region that lies under the line y −2t 1 1 between t −1 and t −x. Sketch this region and use geometry to find an expression for Asxd. (c) Differentiate the area function Asxd. What do you notice? 2. (a) If x > 21, let

Asxd −y x 21 s1 1 t 2d dt

Asxd represents the area of a region. Sketch that region. (b) Use the result of Exercise 5.2.48 to find an expression for Asxd. (c) Find A9sxd. What do you notice? (d) If x > 21 and h is a small positive number, then Asx 1 hd 2 Asxd represents the area of a region. Describe and sketch the region. (e) Draw a rectangle that approximates the region in part (d). By comparing the areas of these two regions, show that

Asx 1 hd 2 Asxd h < 1 1 x 2

(f ) Use part (e) to give an intuitive explanation for the result of part (c). 3. (a) Draw the graph of the function f sxd −cossx 2d in the viewing rectangle f0, 2g by f21.25, 1.25g. (b) If we define a new function t by

tsxd −y x 0 cosst 2d dt

then tsxd is the area under the graph of f from 0 to x [until f sxd becomes negative, at which point tsxd becomes a difference of areas]. Use part (a) to determine the value of x at which tsxd starts to decrease. [Unlike the integral in Problem 2, it is impossible to evaluate the integral defining t to obtain an explicit expression for tsxd.] (c) Use the integration command on a calculator or computer to estimate ts0.2d, ts0.4d, ts0.6d, . . . , ts1.8d, ts2d. Then use these values to sketch a graph of t. (d) Use your graph of t from part (c) to sketch the graph of t9 using the interpretation of t9sxd as the slope of a tangent line. How does the graph of t9 compare with the graph of f? 4. Suppose f is a continuous function on the interval fa, bg and we define a new function t by the equation

tsxd −y x a f std dt

Based on your results in Problems 1– 3, conjecture an expression for t9sxd. ; DISCOVERY PROJECT AREA FUNCTIONS
