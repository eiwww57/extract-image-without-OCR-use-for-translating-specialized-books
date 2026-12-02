# 3.4 The Chain Rule

66. A semicircle with diameter PQ sits on an isosceles triangle PQR to form a region shaped like a two-dimensional icecream cone, as shown in the figure. If As d is the area of the semicircle and Bs d is the area of the triangle, find

lim l 01 As d Bs d

P

R B(¨) A(¨)

¨ 10 cm 10 cm Q

67. The figure shows a circular arc of length s and a chord of length d, both subtended by a central angle . Find

lim l 01 s d

d

¨ s

68. Let f sxd − x s1 2 cos 2x . (a) Graph f. What type of discontinuity does it appear to have at 0? (b) Calculate the left and right limits of f at 0. Do these values confirm your answer to part (a)? ; 49. lim x l 0 sin x 2 sin x cos x x 2 50. lim x l 0 1 2 sec x 2x

51. lim x l 0 tan 2x x 52. lim l0 sin tan 7

53. lim x l 0 sin 3x 5x 3 2 4x 54. lim x l 0 sin 3x sin 5x x 2

55. lim l 0 sin 1 tan | 56. lim | xl 0 csc x sinssin xd

57. lim l 0 cos 2 1 2 2 58. lim x l 0 sinsx 2d x

59. lim x l y4 1 2 tan x sin x 2 cos x 60. lim x l 1 sinsx 2 1d x 2 1 x 2 2

61–62 Find the given derivative by finding the first few derivatives and observing the pattern that occurs. 61. d 99 dx99 ssin xd 62. d 35 dx 35 sx sin xd

63. Find constants A and B such that the function y −A sin x 1 B cos x satisfies the differential equation y99 1 y9 2 2y −sin x.

64. (a) Evaluate lim x l ` x sin 1 x .

(b) Evaluate lim x l 0 x sin 1 x . (c) Illustrate parts (a) and (b) by graphing y −x sins1yxd. 65. Differentiate each trigonometric identity to obtain a new (or familiar) identity. (a) tan x −sin x cos x (b) sec x − 1 cos x (c) sin x 1 cos x −1 1 cot x csc x ;

The Chain Rule

Suppose you are asked to differentiate the function Fsxd −sx 2 1 1 The differentiation formulas you learned in the previous sections of this chapter do not enable you to calculate F9sxd. Observe that F is a composite function. In fact, if we let y −fsud −su and let u −tsxd −x 2 1 1, then we can write y −Fsxd −fstsxdd, that is, F −f 8 t. We know how to differentiate both f and t, so it would be useful to have a rule that tells us how to find the derivative of F −f 8 t in terms of the derivatives of f and t. 3.4

See Section 1.3 for a review of composite functions.

■ The Chain Rule It turns out that the derivative of the composite function f 8 t is the product of the derivatives of f and t. This fact is one of the most important of the differentiation rules and is called the Chain Rule. It seems plausible if we interpret derivatives as rates of change. Regard duydx as the rate of change of u with respect to x, dyydu as the rate of change of y with respect to u, and dyydx as the rate of change of y with respect to x. If u changes twice as fast as x and y changes three times as fast as u, then it seems reasonable that y changes six times as fast as x, and so we expect that dyydx is the product of dyydu and duydx .

The Chain Rule If t is differentiable at x and f is differentiable at tsxd, then the composite function F −f 8 t defined by Fsxd −fstsxdd is differentiable at x and F9 is given by the product

1 F9sxd −f9stsxdd ? t9sxd In Leibniz notation, if y −fsud and u −tsxd are both differentiable functions, then

2 dy | dx −dy | du du dx

Formula 2 is easy to remember because if we think of dyydu and duydx as quotients, then we could cancel du ; however, du has not been defined and duydx should not be considered as an actual quotient.

COMMENTS ON THE PROOF OF THE CHAIN RULE Let Du be the change in u corresponding to a change of Dx in x, that is, Du −tsx 1 Dxd 2 tsxd Then the corresponding change in y is Dy −fsu 1 Dud 2 fsud It is tempting to write

dy dx −lim Dxl 0 Dy Dx

3 −lim Dx l 0 Dy Du Du Dx

−lim Dx l 0 Dy Du lim Dx l 0 Du Dx

−lim Du l 0 Dy Du lim Dx l 0 Du Dx (Note that Du l 0 as Dx l 0 because t is continuous.)

−dy du du dx

The only flaw in this reasoning is that in (3) it might happen that Du −0 (even when Dx ± 0) and, of course, we can’t divide by 0. Nonetheless, this reasoning does at least suggest that the Chain Rule is true. A full proof of the Chain Rule is given at the end of this section. ■ James Gregory The first person o formulate the Chain Rule was the Scottish mathematician James Gregory (1638 –1675), who also designed the first p actical refle ting telescope. Gregory discovered the basic ideas of calculus at about the same time as Newton. He became the first rofessor of Mathe­ matics at the University of St. Andrews and later held the same position at the University of Edinburgh. But one year after accepting that position, he died at the age of 36.

EXAMPLE 1 Find F9sxd if Fsxd −sx 2 1 1. SOLUTION 1 (using Formula 1): At the beginning of this section we expressed F as Fsxd −s f 8 tdsxd −fstsxdd where fsud −su and tsxd −x 2 1 1. Since

f9sud −1 2u21y2 − 1 2 su and t9sxd −2x we have F9sxd −f9stsxdd t9sxd

− 1 2 sx 2 1 1 2x − x sx 2 1 1 SOLUTION 2 (using Formula 2): If we let u −x 2 1 1 and y −su , then F9sxd −dy du du dx − 1 2 su s2xd − 1 2 sx 2 1 1 s2xd − x sx 2 1 1  ■

When using Formula 2 we should bear in mind that dyydx refers to the derivative of y when y is considered as a function of x (the derivative of y with respect to x), whereas dyydu refers to the derivative of y when considered as a function of u (the derivative of y with respect to u). For instance, in Example 1, y can be considered as a function of x (y −sx 2 1 1) and also as a function of u (y −su ). Note that dy dx −F9sxd − x sx 2 1 1 whereas dy du −f9sud − 1 2 su

NOTE In using the Chain Rule we work from the outside to the inside. Formula 1 says that we differentiate the outer function f [at the inner function tsxd] and then we multiply by the derivative of the inner function.

d dx f | stsxdd | − | f9 | stsxdd | t9sxd outer function evaluated at inner function derivative of outer function evaluated at inner function derivative of inner function

EXAMPLE 2 Differentiate (a) y −sinsx 2d and (b) y −sin2x. SOLUTION (a) If y −sinsx 2d, then the outer function is the sine function and the inner function is the squaring function, so the Chain Rule gives dy dx −d dx sin | sx 2d | − | cos | sx 2d | 2x outer function evaluated at inner function derivative of outer function evaluated at inner function derivative of inner function −2x cossx 2d (b) Note that sin2x −ssin xd2. Here the outer function is the squaring function and the inner function is the sine function. So dy dx −d dx ssin xd2 − 2 ssin xd cos x inner function derivative of outer function evaluated at inner function derivative of inner function The answer can be left as 2 sin x cos x or written as sin 2x (by a trigonometric identity known as the double-angle formula). ■ See Reference Page 2 or Appendix D.

In Example 2(a) we combined the Chain Rule with the rule for differentiating the sine function. In general, if y −sin u, where u is a differentiable function of x, then, by the Chain Rule,

dy | dx −dy | du du | dx −cos u du dx

Thus d dx ssin ud −cos u du dx

In a similar fashion, all of the formulas for differentiating trigonometric functions can be combined with the Chain Rule. Let’s make explicit the special case of the Chain Rule where the outer function f is a power function. If y −ftsxdgn, then we can write y −fsud −u n where u −tsxd. By using the Chain Rule and then the Power Rule, we get

dy | dx −dy | du du | dx −nu n21 du dx −nftsxdgn21t9sxd

4 The Power Rule Combined with the Chain Rule If n is any real number and u −tsxd is differentiable, then d dx su nd −nu n21 du dx

Alternatively, d dx ftsxdg n −n ftsxdg n21 t9sxd

Notice that the derivative we found in Example 1 could be calculated by taking n −1 2 in Rule 4.

EXAMPLE 3 Differentiate y −sx 3 2 1d100. SOLUTION Taking u −tsxd −x 3 2 1 and n −100 in (4), we have

dy dx −d dx sx 3 2 1d100 −100sx 3 2 1d99 d dx sx 3 2 1d −100sx 3 2 1d99 3x 2 −300x 2sx 3 2 1d99  ■

EXAMPLE 4 Find f9sxd if fsxd − 1 s 3 x 2 1 x 1 1 .

SOLUTION First rewrite f: fsxd −sx 2 1 x 1 1d21y3

Thus f9sxd −21 3sx 2 1 x 1 1d24y3 d dx sx 2 1 x 1 1d

−21 3sx 2 1 x 1 1d24y3s2x 1 1d  ■

EXAMPLE 5 Find the derivative of the function tstd −S t 2 2 2t 1 1D 9

SOLUTION Combining the Power Rule, Chain Rule, and Quotient Rule, we get t9std −9S t 2 2 2t 1 1D 8 d dt S t 2 2 2t 1 1D −9S t 2 2 2t 1 1D 8 s2t 1 1d 1 2 2st 2 2d s2t 1 1d2 −45st 2 2d8 s2t 1 1d10  ■

EXAMPLE 6 Differentiate y −s2x 1 1d5sx 3 2 x 1 1d4. SOLUTION In this example we must use the Product Rule before using the Chain Rule:

dy dx −s2x 1 1d5 d dx sx 3 2 x 1 1d4 1 sx 3 2 x 1 1d4 d dx s2x 1 1d5

−s2x 1 1d5 4sx 3 2 x 1 1d3 d dx sx 3 2 x 1 1d

1 sx 3 2 x 1 1d4 5s2x 1 1d4 d dx s2x 1 1d

−4s2x 1 1d5sx 3 2 x 1 1d3s3x 2 2 1d 1 5sx 3 2 x 1 1d4s2x 1 1d4 2

Noticing that each term has the common factor 2s2x 1 1d4sx 3 2 x 1 1d3, we could factor it out and write the answer as

dy dx −2s2x 1 1d4sx 3 2 x 1 1d3s17x 3 1 6x 2 2 9x 1 3d ■

EXAMPLE 7 Differentiate y −e sin x. SOLUTION Here the inner function is tsxd −sin x and the outer function is the exponential function fsxd −e x. So, by the Chain Rule,

dx −d | dy | dx se sin xd −e sin x d dx ssin xd −e sin x cos x ■

The reason for the name “Chain Rule” becomes clear when we make a longer chain by adding another link. Suppose that y −fsud, u −tsxd, and x −hstd where f, t, and h are differentiable functions. Then, to compute the derivative of y with respect to t, we use the Chain Rule twice:

dy | dt −dy | dx dx | dt −dy | du du | dx dx dt The graphs of the functions y and y9 in Example 6 are shown in Figure 1. Notice that y9 is large when y increases rapidly and y9 −0 when y has a horizontal tangent. So our answer appears to be reasonable.

10

_10 _2 1 y yª

FIGURE 1

More generally, the Chain Rule gives d dx seud −eu du dx

EXAMPLE 8 If fsxd −sinscosstan xdd, then f9sxd −cosscosstan xdd d dx cosstan xd −cosscosstan xdd f2sinstan xdg d dx stan xd −2cosscosstan xdd sinstan xd sec2x Notice that we used the Chain Rule twice. ■

EXAMPLE 9 Differentiate y −e sec 3 . SOLUTION The outer function is the exponential function, the middle function is the secant function, and the inner function is the tripling function. So we have

dy d −e sec 3 d d ssec 3 d −e sec 3 sec 3 tan 3 d d s3 d −3e sec 3 sec 3 tan 3 |  | ■

■ Derivatives of General Exponential Functions We can use the Chain Rule to differentiate an exponential function with any base b . 0. Recall from Equation 1.5.10 that we can write b x −e sln bdx and then the Chain Rule gives

d dx sb xd −d dx se sln bdxd −e sln bdx d dx [sln bdx] −e sln bdx sln bd −b x ln b because ln b is a constant. So we have the formula

5 d dx sb xd −b x ln b

EXAMPLE 10 Find the derivative of each of the functions. (a) tsxd −2 x (b) hsxd −5x 2 SOLUTION (a) We use Formula 5 with b −2: t9sxd −d dx s2xd −2x ln 2

This is consistent with the estimate

d dx s2xd < s0.693d2x we gave in Section 3.1 because ln 2 < 0.693147. Don’t confuse Formula 5 (where x is the exponent) with the Power Rule (where x is the base): d dx sx nd −nx n21

(b) The outer function is an exponential function and the inner function is the squaring function, so we use Formula 5 and the Chain Rule to get

h9sxd −d dx (5x 2) −5x 2 ln 5 ? d dx sx2d −2x ? 5x 2 ln 5 ■

■ How to Prove the Chain Rule Recall that if y −fsxd and x changes from a to a 1 Dx, we define the increment of y as

Dy −fsa 1 Dxd 2 fsad

According to the definition of a derivative, we have

lim Dx l 0 Dy Dx −f9sad So if we denote by « the difference between DyyDx and f 9sad, we obtain

lim Dx l 0 « −lim Dx l 0S Dy Dx 2 f9sadD −f9sad 2 f9sad −0 But « −Dy Dx 2 f9sad | ? | Dy −f9sad Dx 1 « Dx

If we define « to be 0 when Dx −0, then « becomes a continuous function of Dx. Thus, for a differentiable function f, we can write

6 Dy −f9sad Dx 1 « Dx where « l 0 as Dx l 0

and « is a continuous function of Dx. This property of differentiable functions is what enables us to prove the Chain Rule.

PROOF OF THE CHAIN RULE Suppose u −tsxd is differentiable at a and y −fsud is differentiable at b −tsad. If Dx is an increment in x and Du and Dy are the corresponding increments in u and y, then we can use Equation 6 to write

7 Du −t9sad Dx 1 «1 Dx −ft9sad 1 «1g Dx where «1 l 0 as Dx l 0. Similarly

8 Dy −f9sbd Du 1 «2 Du −f f9sbd 1 «2g Du

where «2 l 0 as Du l 0. If we now substitute the expression for Du from Equation 7 into Equation 8, we get Dy −f f9sbd 1 «2gft9sad 1 «1g Dx

so Dy Dx −f f9sbd 1 «2gft9sad 1 «1g As Dx l 0, Equation 7 shows that Du l 0. Taking the limit as Dx l 0 , we get

dy dx −lim Dx l 0 Dy Dx −lim Dx l 0 f f9sbd 1 «2gft9sad 1 «1g

−f9sbd t9sad −f9stsadd t9sad This proves the Chain Rule. ■

3.4 Exercises 1–6 Write the composite function in the form f stsxdd. [Identify the inner function u −tsxd and the outer function y −f sud.] Then find the derivative dyydx. 1. y −s5 2 x 4d3 2. y −sx 3 1 2 3. y −sinscos xd 4. y − tansx 2d 5. y −esx | 6. y −s | 3 e x 1 1

7–52 Find the derivative of the function. 7. f sxd −s2x 3 2 5x 2 1 4d5 8. f sxd −sx 5 1 3x 2 2 xd50

9. f sxd −s5x 1 1 10. f sxd − 1 s 3 x 2 2 1

11. tstd − 1 s2t 1 1d2 12. Fstd −S 1 2t 1 1D 4

13. f s d −coss 2d 14. ts d −cos2 15. tsxd −e x22x 16. y −5sx 17. y −x 2e23x 18. f std −t sin t 19. f std −e at sin bt 20. Asrd −sr ? e r 211 21. Fsxd −s4x 1 5d3sx 2 2 2x 1 5d4 22. Gszd −s1 2 4zd2sz 2 1 1 23. y −Î x x 1 1 24. y −Sx 1 1 xD 5

25. y −e tan 26. f std −2 t 3 27. tsud −S u 3 2 1 u 3 1 1D 8 28. sstd −Î 1 1 sin t 1 1 cos t 29. rstd −10 2st 30. f szd −e zysz21d 31. Hsrd −sr 2 2 1d3 s2r 1 1d5 32. Js d −tan2sn d

33. Fstd −et sin 2t 34. Fstd − t 2 st 3 1 1

35. Gsxd −4 Cyx 36. Usyd −S y 4 1 1 y 2 1 1D 5

37. f sxd − sin x coss1 2 x 2d 38. tsxd −e2x cossx 2d 39. Fstd − tan s1 1 t 2 40. Gszd −s1 1 cos2zd3 41. y −sin2sx 2 1 1d 42. y −e sin 2x 1 sinse 2xd 43. tsxd − sinS e x 1 1 e xD 44. f std −e1ytst 2 2 1

45. f std −tanssecscos tdd 46. y −sx 1 sx 1 sx 47. f sxd −esin2sx 2d 48. y −234x 49. y −s3cossx 2d 2 1d4 50. y −sins 1 tans 1 cos dd 51. y −cosssinstan xd 52. y −sin3scossx 2dd

53–56 Find y9 and y99. 53. y −cosssin 3 d | 54. y −(1 1 sx ) | 3 55. y −scos x 56. y −ee x

57–60 Find an equation of the tangent line to the curve at the given point. 57. y −2 x, s0, 1d | 58. y −s1 1 x 3 | , s2, 3d 59. y −sinssin xd, s, 0d 60. y −xe2x 2, s0, 0d

61. (a) Find an equation of the tangent line to the curve y −2ys1 1 e2xd at the point s0, 1d. (b) Illustrate part (a) by graphing the curve and the tangent line on the same screen. 62. (a) The curve y −| x|ys2 2 x 2 is called a bullet-nose curve. Find an equation of the tangent line to this curve at the point s1, 1d. (b) Illustrate part (a) by graphing the curve and the tangent line on the same screen. 63. (a) If f sxd −xs2 2 x 2 , find f 9sxd. (b) Check to see that your answer to part (a) is reasonable by comparing the graphs of f and f 9. 64. The function f sxd −sinsx 1 sin 2xd, 0 < x < , arises in applications to frequency modulation (FM) synthesis. (a) Use a graph of f produced by a calculator or computer to make a rough sketch of the graph of f 9. (b) Calculate f 9sxd and use this expression, with a calculator or computer, to graph f 9. Compare with your sketch in part (a).

65. Find all points on the graph of the function f sxd −2 sin x 1 sin2x at which the tangent line is horizontal. 66. At what point on the curve y −s1 1 2x is the tangent line perpendicular to the line 6x 1 2y −1? 67. If Fsxd −f stsxdd, where f s22d −8, f 9s22d −4, f 9s5d −3, ts5d −22, and t9s5d −6, find F9s5d. 68. If hsxd −s4 1 3f sxd , where f s1d −7 and f 9s1d −4, find h9s1d. ;

;

;

;

74. Suppose f is differentiable on R and is a real number. Let Fsxd −f sx d and Gsxd −f f sxdg . Find expressions for (a) F9sxd and (b) G9sxd. 75. Suppose f is differentiable on R. Let Fsxd −f se xd and Gsxd −e f sxd. Find expressions for (a) F9sxd and (b) G9sxd. 76. Let tsxd −e cx 1 f sxd and hsxd −e kxfsxd, where fs0d −3, f9s0d −5, and f 99s0d −22. (a) Find t9s0d and t99s0d in terms of c. (b) In terms of k, find an equation of the tangent line to the graph of h at the point where x −0. 77. Let rsxd −f stshsxddd, where hs1d −2, ts2d −3, h9s1d −4, t9s2d −5, and f 9s3d −6. Find r9s1d. 78. If t is a twice differentiable function and f sxd −xtsx 2d, find f 99 in terms of t, t9, and t99. 79. If Fsxd −f s3f s4 f sxddd, where f s0d −0 and f 9s0d −2, find F9s0d. 80. If Fsxd −f sx f sx f sxddd, where f s1d −2, f s2d −3, f 9s1d −4, f 9s2d −5, and f 9s3d −6, find F9s1d. 81. Show that the function y −e 2xsA cos 3x 1 B sin 3xd satisfies the differential equation y99 2 4y9 1 13y −0. 82. For what values of r does the function y −erx satisfy the differential equation y99 2 4y9 1 y −0 ? 83. Find the 50th derivative of y −cos 2x. 84. Find the 1000th derivative of fsxd −xe2x. 85. The displacement of a particle on a vibrating string is given by the equation sstd −10 1 1 4 sins10td where s is measured in centimeters and t in seconds. Find the velocity of the particle after t seconds. 86. If the equation of motion of a particle is given by s −A cosst 1 d, the particle is said to undergo simple harmonic motion. (a) Find the velocity of the particle at time t. (b) When is the velocity 0 ? 87. A Cepheid variable star is a star whose brightness alternately increases and decreases. The most easily visible such star is Delta Cephei, for which the interval between times of maximum brightness is 5.4 days. The average brightness of this star is 4.0 and its brightness changes by 60.35. In view of these data, the brightness of Delta Cephei at time t, where t is mea	sured in days, has been modeled by the function Bstd −4.0 1 0.35 sinS 2t 5.4D (a) Find the rate of change of the brightness after t days. (b) Find, correct to two decimal places, the rate of increase after one day. 69. A table of values for f, t, f 9, and t9 is given.

x | fsxd | tsxd | f9sxd | t9sxd

1 | 3 | 2 | 4 | 6 2 | 1 | 8 | 5 | 7 3 | 7 | 2 | 7 | 9

(a) If hsxd −f stsxdd, find h9s1d. (b) If Hsxd −ts f sxdd, find H9s1d. 70. Let f and t be the functions in Exercise 69. (a) If Fsxd −f s f sxdd, find F9s2d. (b) If Gsxd −tstsxdd, find G9s3d. 71. If f and t are the functions whose graphs are shown, let usxd −f stsxdd, vsxd −ts f sxdd, and wsxd −tstsxdd. Find each derivative, if it exists. If it does not exist, explain why. (a) u9s1d (b) v9s1d (c) w9s1d

x y

0 f

g 1 1

72. If f is the function whose graph is shown, let hsxd −f s f sxdd and tsxd −f sx 2d. Use the graph of f to estimate the value of each derivative. (a) h9s2d (b) t9s2d

x y

0 1 y=ƒ

1

73. If tsxd −sfsxd , where the graph of f is shown, evaluate t9s3d.

x y

0 1 1 f

88. In Example 1.3.4 we arrived at a model for the length of daylight (in hours) in Philadelphia on the t th day of the year: Lstd −12 1 2.8 sinF 2 365 st 2 80dG Use this model to compare how the number of hours of day­light is increasing in Philadelphia on March 21 st −80d and May 21 st −141d.

89. The motion of a spring that is subject to a frictional force or a damping force (such as a shock absorber in a car) is often modeled by the product of an exponential function and a sine or cosine function. Suppose the equation of motion of a point on such a spring is sstd −2e21.5t sin 2t where s is measured in centimeters and t in seconds. Find the velocity after t seconds and graph both the position and velocity functions for 0 < t < 2.

90. Under certain circumstances a rumor spreads according to the equation

pstd − 1 1 1 ae 2k t

where pstd is the proportion of the population that has heard the rumor at time t and a and k are positive constants. [In Sec­tion 9.4 we will see that this is a reasonable equation for pstd.] (a) Find lim t l ` pstd and interpret your answer. (b) Find the rate of spread of the rumor. (c) Graph p for the case a −10, k −0.5 with t measured in hours. Use the graph to estimate how long it will take for 80% of the population to have heard the rumor.

91. The average blood alcohol concentration (BAC) of eight male subjects was measured after consumption of 15 mL of ethanol (corresponding to one alcoholic drink). The resulting data were modeled by the concentration function Cstd −0.00225te20.0467t where t is measured in minutes after consumption and C is measured in gydL. (a) How rapidly was the BAC increasing after 10 minutes? (b) How rapidly was it decreasing half an hour later? Source: Adapted from P. Wilkinson et al., “Pharmacokinetics of Ethanol after Oral Administration in the Fasting State,” Journal of Pharmacokinetics and Biopharmaceutics 5 (1977): 207–24.

92. Air is being pumped into a spherical weather balloon. At any time t, the volume of the balloon is Vstd and its radius is rstd. (a) What do the derivatives dVydr and dVydt represent? (b) Express dVydt in terms of drydt. ;

; 93. A particle moves along a straight line with displacement sstd, velocity vstd, and acceleration astd. Show that

astd −vstd dv ds

Explain the difference between the meanings of the derivatives dvydt and dvyds. 94. The table gives the US population from 1790 to 1860.

Year | Population | Year | Population

1790 | 3,929,000 | 1830 | 12,861,000 1800 | 5,308,000 | 1840 | 17,063,000 1810 | 7,240,000 | 1850 | 23,192,000 1820 | 9,639,000 | 1860 | 31,443,000

(a) Fit an exponential function to the data. Graph the data points and the exponential model. How good is the fit? (b) Estimate the rates of population growth in 1800 and 1850 by averaging slopes of secant lines. (c) Use the exponential model in part (a) to estimate the rates of growth in 1800 and 1850. Compare these estimates with the ones in part (b). (d) Use the exponential model to predict the population in 1870. Compare with the actual population of 38,558,000. Can you explain the discrepancy?

95. Use the Chain Rule to prove the following. (a) The derivative of an even function is an odd function. (b) The derivative of an odd function is an even function.

96. Use the Chain Rule and the Product Rule to give an alter­ native proof of the Quotient Rule. [Hint: Write f sxdytsxd −f sxdftsxdg21.] 97. Use the Chain Rule to show that if is measured in degrees, then d d ssin d − 180 cos

(This gives one reason for the convention that radian measure is always used when dealing with trigonometric functions in calculus: the differentiation formulas would not be as simple if we used degree measure.) 98. (a) Write | x| −sx 2 and use the Chain Rule to show that dx | x| − | d | x | x| (b) If f sxd −| sin x|, find f 9sxd and sketch the graphs of f and f 9. Where is f not differentiable? (c) If tsxd −sin | x|, find t9sxd and sketch the graphs of t and t9. Where is t not differentiable?
