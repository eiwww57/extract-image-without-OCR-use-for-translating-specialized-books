# 7.2 Trigonometric Integrals

SECTION 7.2 Trigo­no­metric Integrals Trigo­no­metric Integrals In this section we use trigonometric identities to integrate certain combinations of trigo­ no­metric functions. ■ Integrals of Powers of Sine and Cosine We begin by considering integrals in which the integrand is a power of sine, a power of cosine, or a product of these. EXAMPLE 1 Evaluate y cos3x dx. SOLUTION Simply substituting u −cos x isn’t helpful, since then du −2sin x dx. In order to integrate powers of cosine, we would need an extra sin x factor. Similarly, a power of sine would require an extra cos x factor. Thus here we can separate one cosine factor and convert the remaining cos2x factor to an expression involving sine using the identity sin2x 1 cos2x −1: cos3x −cos2x cos x −s1 2 sin2xd cos x We can then evaluate the integral by substituting u −sin x, so du −cos x dx and y cos3x dx −y cos2x cos x dx −y s1 2 sin2xd cos x dx −y s1 2 u 2d du −u 2 1 3u 3 1 C

−sin x 2 1 3 sin3x 1 C  n In general, we try to write an integrand involving powers of sine and cosine in a form where we have only one sine factor (and the remainder of the expression in terms of cosine) or only one cosine factor (and the remainder of the expression in terms of sine). The iden­tity sin2x 1 cos2x −1 enables us to convert back and forth between even pow­ ers of sine and cosine. EXAMPLE 2 Find y sin5x cos2x dx. SOLUTION We could convert cos2x to 1 2 sin2x, but we would be left with an expression in terms of sin x with no extra cos x factor. Instead, we separate a single sine factor and rewrite the remaining sin4x factor in terms of cos x : sin5x cos2x −ssin2xd2 cos2x sin x −s1 2 cos2xd2 cos2x sin x Substituting u −cos x, we have du −2sin x dx and so y sin5x cos2x dx −y ssin2xd2 cos2x sin x dx −y s1 2 cos2xd2 cos2x sin x dx −y s1 2 u 2d2u 2s2dud −2y su 2 2 2u 4 1 u 6d du −2S u 3 3 2 2 u 5 5 1 u 7 7D 1 C

−21 3 cos3x 1 2 5 cos5x 2 1 7 cos7x 1 C  n 7.2 Figure 1 shows the graphs of the integrand sin5x cos2x in Example 2 and its indefinite integral (with C −0). Which is which? FIGURE 1 _π _0.2 0.2 π

# CHAPTER 7    Techniques of Integration

In the preceding examples, an odd power of sine or cosine enabled us to separate a single factor and convert the remaining even power. If the integrand contains even pow­ ers of both sine and cosine, this strategy fails. In this case, we can take advantage of the following half-angle identities (see Equations 18b and 18a in Appendix D): sin2x −1 2s1 2 cos 2xd and cos2x −1 2s1 1 cos 2xd EXAMPLE 3 Evaluate y

0 sin2x dx. SOLUTION If we write sin2x −1 2 cos2x, the integral is no simpler to evaluate. Using the half-angle formula for sin2x, however, we have y

0 sin2x dx −1 2 y

0 s1 2 cos 2xd dx −f 1 2(x 2 1 2 sin 2x)g 0

−1 2( 2 1 2 sin 2) 2 1 2(0 2 1 2 sin 0) −1 Notice that we mentally made the substitution u −2x when integrating cos 2x. Another method for evaluating this integral was given in Exercise 7.1.53. n EXAMPLE 4 Find y sin4x dx. SOLUTION We could evaluate this integral using the reduction formula for y sinnx dx (Equation 7.1.7) together with Example 3 (as in Exercise 7.1.53), but a better method is to write sin4x −ssin2xd2 and use a half-angle formula: y sin4x dx −y ssin2xd2 dx −y f 1 2s1 2 cos 2xdg 2 dx −1 4 y f1 2 2 cos 2x 1 cos2s2xdg dx Since cos2s2xd occurs, we use the half-angle formula for cosine to write cos2s2xd −1 2 f1 1 coss2 2xdg −1 2s1 1 cos 4xd This gives y sin4x dx −1 4 y f1 2 2 cos 2x 1 1 2s1 1 cos 4xdg dx −1 4 y (3 2 2 2 cos 2x 1 1 2 cos 4x) dx

−1 4(3 2 x 2 sin 2x 1 1 8 sin 4x) 1 C  n To summarize, we list guidelines to follow when evaluating integrals of the form y sinmx cosnx dx, where m > 0 and n > 0 are integers. Example 3 shows that the area of the region shown in Figure 2 is y2. FIGURE 2 _0.5 1.5 π y=sin@x

SECTION 7.2 Trigo­no­metric Integrals Strategy for Evaluating y sinmx cos nx dx (a) If the power of cosine is odd sn −2k 1 1d, save one cosine factor and use cos2x −1 2 sin2x to express the remaining factors in terms of sine: y sinmx cos2k11x dx −y sinmx scos2xdk cos x dx −y sinmx s1 2 sin2xdk cos x dx

Then substitute u −sin x. See Example 1. (b) If the power of sine is odd sm −2k 1 1d, save one sine factor and use sin2x −1 2 cos2x to express the remaining factors in terms of cosine: y sin2k11x cosnx dx −y ssin2xdk cosnx sin x dx −y s1 2 cos2xdk cosnx sin x dx

Then substitute u −cos x. See Example 2. [Note that if the powers of both sine and cosine are odd, either (a) or (b) can be used.] (c) If the powers of both sine and cosine are even, use the half-angle identities sin2x −1 2s1 2 cos 2xd cos2x −1 2s1 1 cos 2xd

See Examples 3 and 4. It is sometimes helpful to use the identity sin x cos x −1 2 sin 2x ■ Integrals of Powers of Secant and Tangent We use similar reasoning to evaluate integrals of the form y tanmx secnx dx. Because sdydxd tan x −sec2x, we can separate a sec2x factor and convert the remaining (even) power of secant to an expression involving tangent using the identity sec2x −1 1 tan2x. Or, since sdydxd sec x −sec x tan x, we can separate a sec x tan x factor and convert the remaining (even) power of tangent to secant. EXAMPLE 5 Evaluate y tan6x sec4x dx. SOLUTION If we separate one sec2x factor, we can express the remaining sec2x factor in terms of tangent using the identity sec2x −1 1 tan2x. We can then evaluate the integral by substituting u −tan x so that du −sec2x dx: y tan6x sec4x dx −y tan6x sec2x sec2x dx −y tan6x s1 1 tan2xd sec2x dx −y u 6s1 1 u 2d du −y su 6 1 u 8d du

−u 7 7 1 u 9 9 1 C −1 7 tan7x 1 1 9 tan9x 1 C n

# CHAPTER 7    Techniques of Integration

EXAMPLE 6 Find y tan5 sec7 . SOLUTION If we separate a sec2 factor, as in the preceding example, we are left with a sec5 factor, which isn’t easily converted to tangent. However, if we separate a sec tan factor, we can convert the remaining power of tangent to an expression involving only secant using the identity tan2 −sec2 2 1. We can then evaluate the integral by substituting u −sec , so du −sec tan : y tan5 sec7 −y tan4 sec6 sec tan

−y ssec2 2 1d2 sec6 sec tan

−y su 2 2 1d2u 6 du −y su 10 2 2u 8 1 u 6d du −u 11 11 2 2 u 9 9 1 u 7 7 1 C

−1 11 sec11 2 2 9 sec9 1 1 7 sec7 1 C  n The preceding examples demonstrate strategies for evaluating integrals of the form y tanmx secnx dx for two cases, which we summarize here. Strategy for Evaluating y tanmx secnx dx (a) If the power of secant is even sn −2k, k > 2d, save a factor of sec2x and use sec2x −1 1 tan2x to express the remaining factors in terms of tan x : y tanmx sec2kx dx −y tanmx ssec2xdk21 sec2x dx −y tanmx s1 1 tan2xdk21 sec2x dx

Then substitute u −tan x. See Example 5. (b) If the power of tangent is odd sm −2k 1 1d, save a factor of sec x tan x and use tan2x −sec2x 2 1 to express the remaining factors in terms of sec x : y tan2k11x secnx dx −y stan2xdk secn21x sec x tan x dx −y ssec2x 2 1dk secn21x sec x tan x dx

Then substitute u −sec x. See Example 6. For other cases, the guidelines are not as clear-cut. We may need to use identities, integration by parts, and occasionally a little ingenuity. We will sometimes need to be able to integrate tan x by using the formula established in (5.5.5):

y tan x dx −ln |sec x| 1 C

SECTION 7.2 Trigo­no­metric Integrals We will also need the indefinite integral of secant: y sec x dx −ln |sec x 1 tan x| 1 C We could verify Formula 1 by differentiating the right side, or as follows. First we multi­ ply numerator and denominator by sec x 1 tan x: y sec x dx −y sec x sec x 1 tan x sec x 1 tan x dx −y sec2x 1 sec x tan x sec x 1 tan x If we substitute u −sec x 1 tan x, then du −ssec x tan x 1 sec2xd dx, so the integral becomes y s1yud du −ln |u| 1 C. Thus we have y sec x dx −ln |sec x 1 tan x| 1 C EXAMPLE 7 Find y tan3x dx. SOLUTION Here only tan x occurs, so we use tan2x −sec2x 2 1 to rewrite a tan2x factor in terms of sec2x: y tan3x dx −y tan x tan2x dx −y tan x ssec2x 2 1d dx −y tan x sec2x dx 2 y tan x dx −1 2 tan2x 2 ln |sec x| 1 C In the first integral we mentally substituted u −tan x so that du −sec2x dx. n If an even power of tangent appears with an odd power of secant, it is helpful to express the integrand completely in terms of sec x. Powers of sec x may require integra­ tion by parts, as shown in the following example. EXAMPLE 8 Find y sec3x dx. SOLUTION Here we integrate by parts with u −sec x

dv −sec2x dx du −sec x tan x dx v −tan x Then y sec3x dx −sec x tan x 2 y sec x tan2x dx −sec x tan x 2 y sec x ssec2x 2 1d dx −sec x tan x 2 y sec3x dx 1 y sec x dx Formula 1 was discovered by James Gregory in 1668. (See his biography in Section 3.4.) Gregory used this formula to solve a problem in constructing nautical tables.

# CHAPTER 7    Techniques of Integration

Using Formula 1 and solving for the required integral, we get

y sec3x dx −1 2(sec x tan x 1 ln |sec x 1 tan x|) 1 C n Integrals such as the one in the preceding example may seem very special but they occur frequently in applications of integration, as we will see in Chapter 8. Finally, integrals of the form y cot mx cscnx dx can be found in a similar way by using the identity 1 1 cot2x −csc2x. ■ Using Product Identities The following product identities are useful in evaluating certain trigonometric integrals. 2 To evaluate the integrals (a) y sin mx cos nx dx, (b) y sin mx sin nx dx, or (c) y cos mx cos nx dx, use the corresponding identity: (a) sin A cos B −1 2fsinsA 2 Bd 1 sinsA 1 Bdg (b) sin A sin B −1 2fcossA 2 Bd 2 cossA 1 Bdg (c)	cos A cos B −1 2fcossA 2 Bd 1 cossA 1 Bdg These product identities are discussed in Appendix D. EXAMPLE 9 Evaluate y sin 4x cos 5x dx. SOLUTION This integral could be evaluated using integration by parts, but it’s easier to use the identity in Equation 2(a) as follows: y sin 4x cos 5x dx −y 1 2fsins2xd 1 sin 9xg dx −1 2 y s2sin x 1 sin 9xd dx

−1 2(cos x 2 1 9 cos 9x) 1 C  n 7.2 Exercises 1–56 Evaluate the integral. 1. y sin3x cos2x dx 2. y cos6y sin3y dy 3. y y2 cos9x sin5x dx 4. y y4 sin5x dx 5. y sin5s2td cos2s2td dt 6. y cos3sty2d sin2sty2d dt 7. y y2 cos2

8. y y4 sin2s2 d d

9. y

0 cos4s2td dt 10. y

0 sin2 t cos4 t dt 11. y y2 sin2x cos2x dx 12. y y2 s2 2 sin d2 d

13. y scos sin3

14. y (1 1 s 3 sin t ) cos3t dt 15. y sin x sec5x dx 16. y csc5 cos3

17. y cot x cos2x dx 18. y tan2x cos3x dx 19. y sin2x sin 2x dx 20. y sin x cos( 1 2x) dx

SECTION 7.2 Trigo­no­metric Integrals 61. If y y4 0 tan6x sec x dx −I, express the value of y y4 0 tan8x sec x dx in terms of I. 62. (a) Prove the reduction formula y tan2nx dx −tan2n21x 2n 2 1 2 y tan2n22x dx

(b) Use this formula to find y tan8x dx. 63. Find the average value of the function f sxd −sin2x cos3x on the interval f2, g. 64. Evaluate y sin x cos x dx by four methods:

(a) the substitution u −cos x

(b) the substitution u −sin x

(c) the identity sin 2x −2 sin x cos x

(d) integration by parts Explain the different appearances of the answers. 65–66 Find the area of the region bounded by the given curves. 65. y −sin2 x, y −sin3 x, 0 < x < 66. y −tan x, y −tan2 x, 0 < x < y4 67–68 Use a graph of the integrand to guess the value of the integral. Then use the methods of this section to prove that your guess is correct. 67. y 0 cos3x dx 68. y 0 sin 2x cos 5x dx 69–72 Find the volume obtained by rotating the region bounded by the curves about the given axis. 69. y −sin x, y −0, y2 < x < ; about the x-axis 70. y −sin2 x, y −0, 0 < x < ; about the x-axis 71. y −sin x, y −cos x, 0 < x < y4; about y −1 72. y −sec x, y −cos x, 0 < x < y3; about y −21 73. A particle moves on a straight line with velocity function vstd −sin t cos2 t. Find its position function s −f std if f s0d −0. 74. Household electricity is supplied in the form of alternating current that varies from 155 V to 2155 V with a frequency of 60 cycles per second (Hz). The voltage is thus given by the equation Estd −155 sins120td where t is the time in seconds. Voltmeters read the RMS (root-mean-square) voltage, which is the square root of the average value of fEstdg2 over one cycle.

(a) Calculate the RMS voltage of household current.

(b) Many electric stoves require an RMS voltage of 220 V. Find the corresponding amplitude A needed for the voltage Estd −A sins120td. ; 21. y tan x sec3x dx 22. y tan2 sec4

23. y tan2x dx 24. y stan2 x 1 tan4 xd dx 25. y tan4x sec6x dx 26. y y4 sec6 tan6

27. y tan3x sec x dx 28. y tan5x sec3x dx 29. y tan3 x sec6x dx 30. y y4 tan4t dt 31. y tan5x dx 32. y tan2x sec x dx 33. y 1 2 tan2x sec2x 34. y tan x sec2x cos x 35. y y4 sin3x cos x dx 36. y sin 1 tan

cos3

37. y y2 y6 cot2x dx 38. y y2 y4 cot3x dx 39. y y2 y4 cot5 csc3 d 40. y y2 y4 csc4 cot4

41. y csc x dx 42. y y3 y6 csc3x dx 43. y sin 8x cos 5x dx 44. y sin 2 sin 6

45. y y2 cos 5t cos 10t dt 46. y t cos5st 2d dt 47. y sin2s1ytd t 2 dt 48. y sec2y cos3stan yd dy 49. y y6 s1 1 cos 2x dx 50. y y4 s1 2 cos 4

51. y t sin2t dt 52. y x sec x tan x dx 53. y x tan2x dx 54. y x sin3x dx 55. y cos x 2 1 56. y sec 1 1 d

57–60 Evaluate the indefinite integral. Illustrate, and check that your answer is reasonable, by graphing both the integrand and its antiderivative (taking C −0d. 57. y x sin2sx 2d dx 58. y sin5x cos3x dx 59. y sin 3x sin 6x dx 60. y sec4(1 2 x) dx ;
