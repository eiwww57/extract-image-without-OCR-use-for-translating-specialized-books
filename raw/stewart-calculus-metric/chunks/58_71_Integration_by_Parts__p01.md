# 7.1 Integration by Parts

the Substitution Rule, in Section 5.5. The other general technique, integration by parts, is presented in Section 7.1. Then we learn methods that are special to particular classes of functions, such as trigonometric functions and rational functions. Integration is not as straightforward as differentiation; there are no rules that abso­ lutely guarantee obtaining an indefinite integral of a function. Therefore we discuss a strategy for integration in Section 7.5.

Integration by Parts

Every differentiation rule has a corresponding integration rule. For instance, the Substi­ tution Rule for integration corresponds to the Chain Rule for differentiation. The integra­ tion rule that corresponds to the Product Rule for differentiation is called integration by parts.

■ Integration by Parts: Indefinite Integrals The Product Rule states that if f and t are differentiable functions, then d dx f fsxdtsxdg −fsxdt9sxd 1 tsxd f9sxd In the notation for indefinite integrals this equation becomes y f fsxdt9sxd 1 tsxd f9sxdg dx −fsxdtsxd or y fsxdt9sxd dx 1 y tsxd f9sxd dx −fsxdtsxd We can rearrange this equation as

1 y fsxdt9sxd dx −fsxdtsxd 2 y tsxd f9sxd dx

Formula 1 is called the formula for integration by parts. It is perhaps easier to remem­ ber in the following notation. Let u −fsxd and v −tsxd. Then the differentials are du −f9sxd dx and dv −t9sxd dx, so, by the Substitution Rule, the formula for integra­ tion by parts becomes

2 y u dv −uv 2 y v du

EXAMPLE 1 Find y x sin x dx. SOLUTION USING FORMULA 1 Suppose we choose fsxd −x and t9sxd −sin x. Then f9sxd −1 and tsxd −2cos x. (For t we can choose any antiderivative of t9.) Thus, using Formula 1, we have y x sin x dx −fsxdtsxd 2 y tsxd f9sxd dx −xs2cos xd 2 y s2cos xd dx −2x cos x 1 y cos x dx −2x cos x 1 sin x 1 C 7.1

It’s wise to check the answer by differentiating it. If we do so, we get x sin x, as expected.

SOLUTION USING FORMULA 2 Let

u −x dv −sin x dx

Then | du −dx | v −2cos x

and so

u | d√ | u | √ | √ | du y x sin x dx −y x sin x dx −x s2cos xd 2 y s2cos xd dx −2x cos x 1 y cos x dx −2x cos x 1 sin x 1 C |  | n

NOTE Our aim in using integration by parts is to obtain a simpler integral than the one we started with. Thus in Example 1 we started with y x sin x dx and expressed it in terms of the simpler integral y cos x dx. If we had instead chosen u −sin x and dv −x dx, then du −cos x dx and v −x 2y2, so integration by parts gives

y x sin x dx −ssin xd x 2 2 2 1 2 y x 2 cos x dx Although this is true, y x 2 cos x dx is a more difficult integral than the one we started with. In general, when deciding on a choice for u and dv, we usually try to choose u −fsxd to be a function that becomes simpler when differentiated (or at least not more complicated) as long as dv −t9sxd dx can be readily integrated to give v.

EXAMPLE 2 Evaluate y ln x dx. SOLUTION Here we don’t have much choice for u and dv. Let

u −ln x dv −dx

Then du −1 x dx v −x

Integrating by parts, we get

y ln x dx −x ln x 2 y x ? 1 x dx −x ln x 2 y dx −x ln x 2 x 1 C

Integration by parts is effective in this example because the derivative of the function fsxd −ln x is simpler than f. n It is helpful to use the pattern: u − dv − du − v −

It’s customary to write y 1 dx as y dx.

Check the answer by differentiating it.

EXAMPLE 3 Find y t 2et dt. SOLUTION Notice that et is unchanged when differentiated or integrated whereas t 2 becomes simpler when differentiated, so we choose u −t 2 dv −et dt Then | du −2t dt | v −et

Integration by parts gives

3 y t 2et dt −t 2et 2 2 y tet dt The integral that we obtained, y tet dt, is simpler than the original integral but is still not obvious. Therefore we use integration by parts a second time, this time with u −t and dv −et dt. Then du −dt, v −et, and

y tet dt −tet 2 y et dt −tet 2 et 1 C Putting this in Equation 3, we get

y t 2et dt −t 2et 2 2 y tet dt −t 2et 2 2stet 2 et 1 Cd

−t 2et 2 2tet 1 2et 1 C1 where C1 −22C n

EXAMPLE 4 Evaluate y e x sin x dx. SOLUTION Neither e x nor sin x becomes simpler when differentiated, so let’s try choosing u −e x and dv −sin x dx. (It turns out that, in this example, choosing u −sin x, dv −e x dx also works.) Then du −e x dx and v −2cos x, so integration by parts gives

4 y e x sin x dx −2e x cos x 1 y e x cos x dx The integral that we have obtained, y e x cos x dx, is no simpler than the original one, but at least it’s no more difficult. Having had success in the preceding example integrating by parts twice, we persevere and integrate by parts again. It is important that we again choose u −e x, so dv −cos x dx. Then du −e x dx, v −sin x, and

5 y e x cos x dx −e x sin x 2 y e x sin x dx At first glance, it appears as if we have accomplished nothing because we have arrived at y e x sin x dx, which is where we started. However, if we put the expression for y e x cos x dx from Equation 5 into Equation 4 we get y e x sin x dx −2e x cos x 1 e x sin x 2 y e x sin x dx An easier method, using complex numbers, is given in Exercise 50 in Appendix H.

This can be regarded as an equation to be solved for the unknown integral. Adding y ex sin x dx to both sides, we obtain 2 y e x sin x dx −2e x cos x 1 e x sin x Dividing by 2 and adding the constant of integration, we get

y e x sin x dx −1 2e xssin x 2 cos xd 1 C n

■ Integration by Parts: Definite Integrals If we combine the formula for integration by parts with Part 2 of the Fundamental Theorem of Calculus, we can evaluate definite integrals by parts. Evaluating both sides of Formula 1 between a and b, assuming f9 and t9 are continuous, and using the Funda­ mental Theorem, we obtain

6 y b a fsxdt9sxd dx −fsxdtsxdg a b 2 y b a tsxd f9sxd dx

EXAMPLE 5 Calculate y 1 0 tan21x dx. SOLUTION Let u −tan21x dv −dx

Then du − dx 1 1 x 2 v −x

So Formula 6 gives

y | 0 tan21x dx −x tan21xg0 | 1 | 1 | 2 y | 1 0 x 1 1 x 2 dx −1 tan21 1 2 0 tan21 0 2 y 1 0 x 1 1 x 2 dx − | 4 2 y | 1 0 x 1 1 x 2 dx To evaluate this integral we use the substitution t −1 1 x 2 (since u has another meaning in this example). Then dt −2x dx, so x dx −1 2 dt. When x −0, t −1; when x −1, t −2; so y 1 0 x 1 1 x 2 dx −1 2 y | 1 dt | 2 t −1 2 ln |t|g1 2

−1 | 2sln 2 2 ln 1d −1 | 2 ln 2

Therefore y | 0 tan21x dx − | 1 | 4 2 y | 1 0 1 1 x 2 dx − | x | 4 2 ln 2 2  n

■ Reduction Formulas The preceding examples show that integration by parts often allows us to express one integral in terms of a simpler one. If the integrand contains a power of a function, we can Figure 1 illustrates Example 4 by showing the graphs of f sxd −e x sin x and Fsxd −1 2e xssin x 2 cos xd. As a visual check on our work, notice that f sxd −0 when F has a maximum or minimum.

_3

_4 12

6 F f

FIGURE 1

Since tan21x > 0 for x > 0, the integral in Example 5 can be interpreted as the area of the region shown in Figure 2. y

0 x 1 y=tan–!x

FIGURE 2

sometimes use integration by parts to reduce the power. In this way we can find a reduction formula as in the next example.

EXAMPLE 6 Prove the reduction formula

7 y sinnx dx −2 1 n cos x sinn21x 1 n 2 1 n y sinn22x dx where n > 2 is an integer.

SOLUTION Let u −sinn21x dv −sin x dx Then du −sn 2 1d sinn22x cos x dx v −2cos x and integration by parts gives y sinnx dx −2cos x sinn21x 1 sn 2 1d y sinn22x cos2x dx Since cos2x −1 2 sin2x, we have

y sinnx dx −2cos x sinn21x 1 sn 2 1d y sinn22x dx 2 sn 2 1d y sinnx dx As in Example 4, we solve this equation for the desired integral by taking the last term on the right side to the left side. Thus we have

n y sinnx dx −2cos x sinn21x 1 sn 2 1d y sinn22x dx

or y sinnx dx −2 1 n cos x sinn21x 1 n 2 1 n y sinn22x dx n

The reduction formula (7) is useful because by using it repeatedly we could eventually express y sinnx dx in terms of y sin x dx (if n is odd) or y ssin xd0 dx −y dx (if n is even). Equation 7 is called a reduction formula because the exponent n has been reduced to n 2 1 and n 2 2.

7.1 Exercises

1–4 Evaluate the integral using integration by parts with the indicated choices of u and dv. 1. y xe 2x dx ; u −x, dv −e 2x dx 2. y sx ln x dx ; u −ln x, dv −sx dx 3. y x cos 4x dx ; u −x, dv − cos 4x dx 4. y sin21x dx ; u − sin21x, dv −dx

5–42 Evaluate the integral. 5. y te2t dt 6. y ye2y dy 7. y x sin 10x dx 8. ys 2 xd cos x dx 9. y w ln w dw 10. y ln x x 2 dx 11. y sx 2 1 2xd cos x dx 12. y t 2 sin t dt 13. y cos21x dx 14. y ln sx dx 15. y t 4 ln t dt 16. y tan21s2yd dy 17. y t csc2t dt 18. y x cosh ax dx 19. y sln xd2 dx 20. y z 10 z dz 21. y e3x cos x dx 22. y e x sin x dx 23. y e 2 sin 3 d 24. y e2 cos 2 d

(b) Use part (a) to evaluate y cos2x dx. (c) Use parts (a) and (b) to evaluate y cos4x dx. 55. (a) Use the reduction formula in Example 6 to show that

y y2 0 sinnx dx −n 2 1 n y y2 0 sinn22x dx

where n > 2 is an integer. (b) Use part (a) to evaluate y y2 | 0 sin3x dx and y | y2 | 0 sin5x dx.

(c) Use part (a) to show that, for odd powers of sine,

y y2 0 sin2n11x dx − 2 4 6 ∙∙∙ 2n 3 5 7 ∙∙∙ s2n 1 1d

56. Prove that, for even powers of sine,

y y2 0 sin2nx dx −1 3 5 ∙∙∙ s2n 2 1d 2 4 6 ∙∙∙ 2n 2

57–60 Use integration by parts to prove the reduction formula.

57. y sln xdn dx −xsln xdn 2 n y sln xdn21 dx 58. y x ne x dx −x ne x 2 n y x n21e x dx 59. y tann x dx −tann21 x n 2 1 2 y tann22 x dx sn ± 1d 60. y secnx dx −tan x secn22x n 2 1 1 n 2 2 n 2 1 y secn22x dx sn ± 1d

61. Use Exercise 57 to find y sln xd3 dx. 62. Use Exercise 58 to find y x 4e x dx. 63–64 Find the area of the region bounded by the given curves. 63. y −x 2 ln x, y −4 ln x 64. y −x 2e2x, y −xe2x

65–66 Use a graph to find approximate x-coordinates of the points of intersection of the given curves. Then find (approximately) the area of the region bounded by the curves. 65. y −arcsin ( 1 2x), y −2 2 x 2 66. y −x lnsx 1 1d, y −3x 2 x 2

67–70 Use the method of cylindrical shells to find the volume generated by rotating the region bounded by the curves about the given axis. 67. y −cossxy2d, y −0, 0 < x < 1; about the y-axis 68. y −e x, y −e2x, x −1; about the y-axis 69. y −e2x, y −0, x −21, x −0; about x −1 70. y −e x, x −0, y −3; about the x-axis ; 25. y z 3e z dz 26. y sarcsin xd2 dx 27. y s1 1 x 2d e 3x dx 28. y 1y2 0 sin 3 d

2	9. y 1 0 x 3x dx 30. y 1 0 xe x s1 1 xd2 dx 31. y 2 0 y sinh y dy 32. y 2 1 w 2 ln w dw

33. y 5 1 ln R R2 dR 34. y 2 0 t 2 sin 2t dt

35. y 0 x sin x cos x dx 36. y s3 1 arctans1yxd dx

37. y 5 1 M eM dM 38. y 2 1 sln xd2 x 3 dx

39. y y3 0 sin x lnscos xd dx 40. y 1 0 r 3 s4 1 r 2 dr 41. y 0 cos x sinh x dx 42. y t 0 e s sinst 2 sd ds

43–48 First make a substitution and then use integration by parts to evaluate the integral. 43. y esx dx 44. y cossln xd dx 45. y s sy2 3 coss 2d d 46. y 0 e cos t sin 2t dt

47. y x lns1 1 xd dx 48. y arcsinsln xd x dx

49–52 Evaluate the indefinite integral. Illustrate, and check that your answer is reasonable, by graphing both the function and its antiderivative (take C −0). 49. y xe22x dx 50. y x 3y2 ln x dx 51. y x 3s1 1 x 2 dx 52. y x 2 sin 2x dx

53. (a) Use the reduction formula in Example 6 to show that

y sin2x dx −x 2 2 sin 2x 4 1 C

(b) Use part (a) and the reduction formula to evaluate y sin4x dx. 54. (a) Prove the reduction formula

y cosnx dx −1 n cosn21x sin x 1 n 2 1 n y cosn22x dx ;

71. Calculate the volume generated by rotating the region bounded by the curves y −ln x, y −0, and x −2 about each axis. (a) The y-axis (b) The x-axis 72. Calculate the average value of f sxd −x sec2x on the interval f0, y4g. 73. The Fresnel function Ssxd −y x 0 sin ( 1 2 t 2) dt was discussed in Example 5.3.3 and is used extensively in the theory of optics. Find y Ssxd dx. [Your answer will involve Ssxd.] 74. A Rocket Equation A rocket accelerates by burning its onboard fuel, so its mass decreases with time. Suppose the initial mass of the rocket at liftoff (including its fuel) is m, the fuel is consumed at rate r, and the exhaust gases are ejected with constant velocity ve (rel­ative to the rocket). A model for the velocity of the rocket at time t is given by the equation vstd −2tt 2 ve ln m 2 rt m where t is the acceleration due to gravity and t is not too large. If t −9.8 mys2, m −30,000 kg, r −160 kgys, and ve −3000 mys, find the height of the rocket (a) one minute after liftoff and (b) after it has consumed 6000 kg of fuel.

75. A particle that moves along a straight line has velocity vstd −t 2e2t meters per second after t seconds. How far will it travel during the first t seconds? 76. If f s0d −ts0d −0 and f 0 and t 0 are continuous, show that y a 0 f sxdt0sxd dx −f sadt9sad 2 f 9sadtsad 1 y a 0 f 0sxdtsxd dx

77. Suppose that f s1d −2, f s4d −7, f 9s1d −5, f 9s4d −3, and f 0 is continuous. Find the value of y 4 1 x f 0sxd dx. 78. (a) Use integration by parts to show that y f sxd dx −x f sxd 2 y x f 9sxd dx (b) If f and t are inverse functions and f 9 is continuous, prove that

y b a f sxd dx −bf sbd 2 af sad 2 y f sbd f sad tsyd dy

[Hint: Use part (a) and make the substitution y −f sxd.] (c) In the case where f and t are positive functions and b . a . 0, draw a diagram to give a geometric interpre­ tation of part (b). (d) Use part (b) to evaluate y e 1 ln x dx. 79. (a) Recall that the formula for integration by parts is obtained from the Product Rule. Use similar reasoning to obtain the following integration formula from the Quotient Rule.

y u | v 2 dv −2u | v 1 y 1 v du (b) Use the formula in part (a) to evaluate y ln x x 2 dx. 80. The Wallis Product Formula for p Let In −y y2 0 sinnx dx. (a) Show that I2n12 < I2n11 < I2n. (b) Use Exercise 56 to show that I2n12 I2n −2n 1 1 2n 1 2 (c) Use parts (a) and (b) to show that 2n 1 1 2n 1 2 < I2n11 I2n < 1

and deduce that limn l ` I2n11yI2n −1. (d) Use part (c) and Exercises 55 and 56 to show that

lim n l ` 2 | 1 2 | 3 4 | 3 4 | 5 6 | 5 6 7 ∙∙∙ 2n 2n 2 1 2n 2n 1 1 − 2 This formula is usually written as an infinite product: 2 −2 | 1 2 | 3 4 | 3 4 | 5 6 | 5 6 7 ∙∙∙ and is called the Wallis product. (e) We construct rectangles as follows. Start with a square of area 1 and attach rectangles of area 1 alternately beside or on top of the previous rectangle (see the figure). Find the limit of the ratios of width to height of these rectangles.

81. We arrived at Formula 6.3.2, V −y b a 2x f sxd dx, by using cylindrical shells, but now we can use integration by parts to prove it using the slicing method of Section 6.2, at least for the case where f is one-to-one and therefore has an inverse function t. Use the figure to show that V −b 2d 2 a 2c 2 y d c ftsydg2 dy Make the substitution y −f sxd and then use integration by parts on the resulting integral to prove that

V −y b a 2x f sxd dx

y

0 | a | b | x c d

x=a x=b y=ƒ x=g(y)
