# 7.5 Strategy for Integration

78. If f is a quadratic function such that f s0d −1 and

y f sxd x 2sx 1 1d3 dx

is a rational function, find the value of f 9s0d. (b) Use part (a) to evaluate y | sx 2 1 1d2 and y | dx | dx sx 2 1 1d3 77. If a ± 0 and n is a positive integer, find the partial fraction decomposition of f sxd −1ysx nsx 2 add . [Hint: First find the coefficient of 1ysx 2 ad. Then subtract the resulting term and simplify what is left.]

Strategy for Integration

As we have seen, integration is more challenging than differentiation. In finding the deriv­ative of a function it is obvious which differentiation formula we should apply. But it may not be obvious which technique we should use to integrate a given function.

■ Guidelines for Integration Until now individual techniques have been applied in each section. For instance, we usu­ ally used substitution in Exercises 5.5, integration by parts in Exercises 7.1, and partial frac­tions in Exercises 7.4. But in this section we present a collection of miscellaneous integrals in random order and the main challenge is to recognize which technique or formula to use. No hard and fast rules can be given as to which method applies in a given situation, but we give some general guidelines that you may find useful. A prerequisite for applying a strategy is a knowledge of the basic integration formu­ las. In the following table we have collected the integrals from our previous list together with several additional formulas that we have learned in this chapter.

Table of Integration Formulas Constants of integration have been omitted. 1. y x n dx − x n11 n 1 1 sn ± 21d 2. y 1 x dx −ln|x| 3. y e x dx −e x 4. y b x dx −b x ln b 5. y sin x dx −2cos x 6. y cos x dx −sin x 7. y sec2x dx −tan x 8. y csc2x dx −2cot x 9. y sec x tan x dx −sec x 10. y csc x cot x dx −2csc x 11. y sec x dx −ln|sec x 1 tan x| 12. y csc x dx −ln|csc x 2 cot x| 13. y tan x dx −ln|sec x| 14. y cot x dx −ln|sin x| 15. y sinh x dx −cosh x 16. y cosh x dx −sinh x 17. y | x 2 1 a 2 −1 | dx a tan21S x aD 18. y dx sa 2 2 x 2 −sin21S x aD, a . 0 *19. y | x 2 2 a2 −1 | dx 2a ln Z x 2 a x 1 a Z *20. y dx sx 2 6 a2 −ln |x 1 sx 2 6 a2 | 7.5

Most of these formulas should be memorized. It is useful to know them all, but the ones marked with an asterisk need not be memorized since they are easily derived. For­ mula 19 can be avoided by using partial fractions, and trigonometric substitutions can be used in place of Formula 20. Once you are armed with these basic integration formulas, if you don’t immediately see how to attack a given integral, you might try the following four-step strategy. 1. Simplify the Integrand If Possible Sometimes the use of algebraic manipulation or trigonometric identities will simplify the integrand and make the method of integration obvious. Here are some examples:

y sx (1 1 sx ) dx −y (sx 1 x) dx y tan sec2 d −y sin cos cos2 d −y sin cos d −1 2 y sin 2 d y ssin x 1 cos xd2 dx −y ssin2x 1 2 sin x cos x 1 cos2xd dx −y s1 1 2 sin x cos xd dx 2. Look for an Obvious Substitution Try to find some function u −tsxd in the integrand whose differential du −t9sxd dx also occurs, apart from a constant factor. For instance, in the integral

y x x 2 2 1 dx

we notice that if u −x 2 2 1, then du −2x dx. Therefore we use the substitution u −x 2 2 1 instead of the method of partial fractions. 3. Classify the Integrand According to Its Form If Steps 1 and 2 have not led to the solution, then we take a look at the form of the integrand fsxd. (a) Trigonometric functions. If fsxd is a product of powers of sin x and cos x, of tan x and sec x, or of cot x and csc x, then we use the substitutions recommended in Section 7.2. (b) Rational functions. If f is a rational function, we use the procedure of Section 7.4 involving partial fractions. (c) Integration by parts. If fsxd is a product of a power of x (or a polynomial) and a transcendental function (such as a trigonometric, exponential, or logarithmic function), then we try integration by parts, choosing u and dv according to the advice given in Section 7.1. If you look at the functions in Exercises 7.1, you will see that most of them are the type just described. (d) Radicals. Particular kinds of substitutions are recommended when certain radicals appear. (i) If sx 2 1 a 2, sx 2 2 a 2, or sa 2 2 x 2 occurs, we use a trigonometric substitution according to the table in Section 7.3. (ii) If s n ax 1 b occurs, we use the rationalizing substitution u −s n ax 1 b . More generally, this sometimes works for s n tsxd .

4. Try Again If the first three steps have not produced the answer, remember that there are basically only two methods of integration: substitution and parts. (a) Try substitution. Even if no substitution is obvious (Step 2), some inspiration or ingenuity (or even desperation) may suggest an appropriate substitution. (b) Try parts. Although integration by parts is used most of the time on products of the form described in Step 3(c), it is sometimes effective on single functions. Looking at Section 7.1, we see that it works on tan21x, sin21x, and ln x, and these are all inverse functions. (c) Manipulate the integrand. Algebraic manipulations (perhaps rationalizing the denominator or using trigonometric identities) may be useful in transforming the integral into an easier form. These manipulations may be more substantial than in Step 1 and may involve some ingenuity. Here is an example:

y | 1 2 cos x −y | dx | 1 2 cos x 1 1 cos x | 1 1 1 cos x dx −y 1 1 cos x 1 2 cos2x dx

−y 1 1 cos x sin2x dx −y Scsc2x 1 cos x sin2xD dx (d) Relate the problem to previous problems. When you have built up some expe­rience in integration, you may be able to use a method on a given integral that is similar to a method you have already used on a previous integral. Or you may even be able to express the given integral in terms of a previous one. For instance, y tan2x sec x dx is a challenging integral, but if we make use of the identity tan2x −sec2x 2 1, we can write

y tan2x sec x dx −y sec3x dx 2 y sec x dx

 and if y sec3x dx has previously been evaluated (see Example 7.2.8), then that calculation can be used in the present problem. (e) Use several methods. Sometimes two or three methods are required to evaluate an integral. The evaluation could involve several successive substitutions of different types, or it might combine integration by parts with one or more substitutions.

In the following examples we indicate a method of attack but do not fully work out the integral.

EXAMPLE 1 y tan3x cos3x dx In Step 1 we rewrite the integral:

y tan3x cos3x dx −y tan3x sec3x dx The integral is now of the form y tanmx secnx dx with m odd, so we can use the advice in Section 7.2. Alternatively, if in Step 1 we had written

y tan3x cos3x dx −y sin3x cos3x 1 cos3x dx −y sin3x cos6x dx

then we could have continued as follows with the substitution u −cos x: y sin3x cos6x dx −y 1 2 cos2x cos6x sin x dx −y 1 2 u 2 u 6 s2dud

−y u 2 2 1 u 6 du −y su 24 2 u 26d du  ■

EXAMPLE 2 y sin sx dx According to (ii) in Step 3(d), we substitute u −sx . Then x −u 2, so dx −2u du and y sin sx dx −2 y u sin u du The integrand is now a product of u and the trigonometric function sin u so it can be integrated by parts. ■

EXAMPLE 3 y x 5 1 1 x 3 2 3x 2 2 10x dx No algebraic simplification or substitution is obvious, so Steps 1 and 2 don’t apply here. The integrand is a rational function so we apply the procedure of Section 7.4, remembering that the first step is to divide. ■

EXAMPLE 4 y dx xs ln x Here Step 2 is all that is needed. We substitute u −ln x because its differential is du −dxyx, which occurs in the integral. ■ EXAMPLE 5 y Î 1 2 x 1 1 x dx

Although the rationalizing substitution u −Î 1 2 x 1 1 x

works here [(ii) in Step 3(d)], it leads to a very complicated rational function. An easier method is to do some algebraic manipulation [either as Step 1 or as Step 4(c)]. Multiplying numerator and denominator by s1 2 x , we have yÎ 1 2 x 1 1 x dx −y 1 2 x s1 2 x 2 dx

−y | s1 2 x 2 dx 2 y | 1 | x s1 2 x 2 dx −sin21x 1 s1 2 x 2 1 C ■

■ Can We Integrate All Continuous Functions? The question arises: will our strategy for integration enable us to find the integral of every continuous function? For example, can we use it to evaluate y ex 2 dx? The answer is no, at least not in terms of the functions that we are familiar with.

The functions that we have been dealing with in this book are called elementary functions. These are the polynomials, rational functions, power functions sx nd, exponen­ tial func­tions sb xd, logarithmic functions, trigonometric and inverse trigonometric func­ tions, hyperbolic and inverse hyperbolic functions, and all functions that can be obtained from these by the five operations of addition, subtraction, multiplication, division, and composition. For instance, the function fsxd −Î x 2 2 1 x 3 1 2x 2 1 1 lnscosh xd 2 xe sin 2x

is an elementary function. If f is an elementary function, then f9 is an elementary function but y fsxd dx need not be an elementary function. Consider fsxd −ex 2. Since f is continuous, its integral exists, and if we define the function F by

Fsxd −y x 0 et 2 dt

then we know from Part 1 of the Fundamental Theorem of Calculus that F9sxd −ex 2 Thus fsxd −ex 2 has an antiderivative F, but it has been proved that F is not an elemen­ tary function. This means that no matter how hard we try, we will never succeed in evalu­ ating y ex 2 dx in terms of the functions we know. (In Chapter 11, however, we will see how to express y ex 2 dx as an infinite series.) The same can be said of the following integrals: y e x x dx y sinsx 2d dx y cosse xd dx y sx 3 1 1 dx y 1 ln x dx y sin x x dx

In fact, the majority of elementary functions don’t have elementary antiderivatives. You may be assured, though, that the integrals in the following exercises are all elementary functions.

7.5 Exercises

1–8 Three integrals are given that, although they look similar, may require different techniques of integration. Evaluate the integrals. 1. (a) y x 1 1 x 2 dx (b) y 1 1 1 x 2 dx (c) y 1 1 2 x 2 dx 2. (a) y x sx 2 2 1 dx | (b) y | 1 x sx 2 2 1 dx

(c) y sx 2 2 1 x dx 3. (a) y ln x x dx (b) y lns2xd dx (c) y x ln x dx 4. (a) y sin2x dx (b) y sin3x dx (c) y sin 2x dx 5. (a) y 1 x 2 2 4x 1 3 dx (b) y 1 x 2 2 4x 1 4 dx (c) y 1 x 2 2 4x 1 5 dx

6. (a) y x cos x 2 dx (b) y x cos2x dx (c) y x 2 cos x dx 7. (a) y x 2 e x 3 dx (b) y x 2 e x dx (c) y x 3 e x 2 dx 8. (a) y e xse x 2 1 dx (b) y e x s1 2 e2x dx

(c) y 1 se x 2 1 dx

9–93 Evaluate the integral. 9. y cos x 1 2 sin x dx 10. y 0 s3x 1 1ds2 | 1 | dx

11. y 4 1 sy ln y dy 12. y earcsin x s1 2 x2 dx

13. y lnsln yd y dy 14. y 1 0 x s2x 1 1d3 dx

15. y x x 4 1 9 dx 16. y t sin t cos t dt

17. y 4 2 x 1 2 x 2 1 3x 2 4 dx 18. y coss1yxd x3 dx

19. y 1 x 3sx 2 2 1 dx 20. y 2x 2 3 x3 1 3x dx

21. y cos3x csc x dx 22. y lns1 1 x 2d dx

23. y x sec x tan x dx 24. y s2y2 0 x 2 s1 2 x 2 dx

25. y 0 t cos2t dt 26. y 4 1 est st dt 27. ye x1exdx | 28. y | e x 1 1 e2a dx

29. y arctan sx dx | 30. y | ln x xs1 1 sln xd2 dx 31. y 1 0 (1 1 sx )8 dx 32. y s1 1 tan xd2 sec x dx

33. y 1 0 1 1 12t 1 1 3t dt 34. y 1 0 3x 2 1 1 x 3 1 x 2 1 x 1 1 dx 35. y dx 1 1 e x 36. y sin sat dt 37. y ln(x 1 sx 2 2 1) dx 38. y 2 21 | e x 2 1| dx 39. y Î 1 1 x 1 2 x dx 40. y 3

1 e3yx x 2 dx

41. y s3 2 2x 2 x 2 dx 42. y y2 y4 1 1 4 cot x 4 2 cot x dx

43. y y2 2y2 x 1 1 cos2x dx 44. y 1 1 sin x 1 1 cos x dx

45. y y4 0 tan3 sec 2 d 46. y y3 y6 sin cot sec d

47. y sec tan sec2 2 sec d 48. y 0 sin 6x cos 3x dx

49. y tan2 d | 50. y | 1 xsx 2 1 dx

51. y sx 1 1 x 3 dx 52. y s1 1 e x dx 53. y x 1 1 sx dx 54. y sx 2 1de x x 2 dx

55. y x 3sx 2 1d24 dx 56. y 1 0 xs2 2 s1 2 x 2 dx

57. y 1 xs4x 1 1 dx 58. y 1 x 2s4x 1 1 dx

59. y 1 xs4x 2 1 1 dx 60. y dx xsx 4 1 1d

61. y x 2 sinh mx dx 62. y sx 1 sin xd2 dx 63. y dx x 1 xsx 64. y dx sx 1 xsx 65. y xs 3 x 1 c dx 66. y x ln x sx 2 2 1 dx

67. y dx x4 2 16 68. y dx x 2s4x 2 2 1 69. y d 1 1 cos 70. y d 1 1 cos2

71. y sx esx dx | 72. y | 1 ssx 1 1 dx
