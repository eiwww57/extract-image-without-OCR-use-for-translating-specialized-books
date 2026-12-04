# 3.1 Derivatives of Polynomials and Exponential Functions

Derivatives of Polynomials and Exponential Functions

In this section we learn how to differentiate constant functions, power functions, polynomials, and exponential functions.

■ Constant Functions Let’s start with the simplest of all functions, the constant function fsxd −c. The graph of this function is the horizontal line y −c, which has slope 0, so we must have f9sxd −0. (See Figure 1.) A formal proof, from the definition of a derivative, is also easy:

f9sxd −lim h l 0 fsx 1 hd 2 fsxd h −lim h l 0 c 2 c h −lim h l 0 0 −0

In Leibniz notation, we write this rule as follows.

Derivative of a Constant Function

d dx scd −0

■ Power Functions We next look at the functions fsxd −x n, where n is a positive integer. If n −1, the graph of fsxd −x is the line y −x, which has slope 1. (See Figure 2.) So

1 d dx sxd −1

(You can also verify Equation 1 from the definition of a derivative.) We have already investigated the cases n −2 and n −3. In fact, in Section 2.8 (Exercises 19 and 20) we found that

2 d dx sx 2d −2x d dx sx 3d −3x 2

For n −4 we find the derivative of fsxd −x 4 as follows:

f9sxd −lim h l 0 fsx 1 hd 2 fsxd h −lim h l 0 sx 1 hd4 2 x 4 h

−lim h l 0 x 4 1 4x 3h 1 6x 2h 2 1 4xh 3 1 h 4 2 x 4 h

−lim h l 0 4x 3h 1 6x 2h 2 1 4xh 3 1 h 4 h

−lim h l 0 s4x 3 1 6x 2h 1 4xh 2 1 h 3d −4x 3

Thus

3 d dx sx 4d −4x 3 3.1

y

c

0 x y=c slope=0

FIGURE 1 The graph of f sxd −c is the line y −c, so f 9sxd −0.

y

0 x y=x slope=1

FIGURE 2 The graph of f sxd −x is the line y −x, so f 9sxd −1.

Comparing the equations in (1), (2), and (3), we see a pattern emerging. It seems to be a rea­sonable guess that, when n is a positive integer, sdydxdsx nd −nx n21. This turns out to be true. We prove it in two ways; the second proof uses the Binomial Theorem.

The Power Rule If n is a positive integer, then

d dx sx nd −nx n21

FIRST PROOF The formula x n 2 a n −sx 2 adsx n21 1 x n22a 1 ∙∙∙1 xa n22 1 a n21d

can be verified simply by multiplying out the right-hand side (or by summing the second factor as a geometric series). If fsxd −x n, we can use Equation 2.7.5 for f9sad and the equation above to write

f9sad −lim x l a fsxd 2 fsad x 2 a −lim x l a x n 2 a n x 2 a

−lim x l a sx n21 1 x n22a 1 ∙∙∙1 xa n22 1 a n21d −a n21 1 a n22a 1 ∙∙∙1 aa n22 1 a n21

−na n21

SECOND PROOF

f9sxd − lim h l 0 fsx 1 hd 2 fsxd h − lim h l 0 sx 1 hdn 2 x n h

In finding the derivative of x 4 we had to expand sx 1 hd4. Here we need to expand sx 1 hdn and we use the Binomial Theorem to do so:

f9sxd −lim h l 0 Fx n 1 nx n21h 1 nsn 2 1d 2 x n22h 2 1 ∙∙∙1 nxh n21 1 h nG 2 x n h

−lim h l 0 nx n21h 1 nsn 2 1d 2 x n22h 2 1 ∙∙∙1 nxh n21 1 h n

h

−lim h l 0 Fnx n21 1 nsn 2 1d 2 x n22h 1 ∙∙∙1 nxh n22 1 h n21G −nx n21

because every term except the first has h as a factor and therefore approaches 0. ■

We illustrate the Power Rule using various notations in Example 1. The Binomial Theorem is given on Reference Page 1.

EXAMPLE 1 (a) If fsxd −x 6, then f9sxd −6x 5. (b) If y −x 1000, then y9 −1000x 999. (c) If y −t 4, then dy dt −4t 3. (d) d dr sr 3d −3r 2 ■

What about power functions with negative integer exponents? In Exercise 69 we ask you to verify from the definition of a derivative that

d dx S 1 xD −2 1 x 2

We can rewrite this equation as d dx sx 21d −s21dx 22

and so the Power Rule is true when n −21. In fact, we will show in the next section [Exercise 3.2.66(c)] that it holds for all negative integers. What if the exponent is a fraction? In Example 2.8.3 we found that

d dx sx − 1 2sx

which can be written as d dx sx1y2d −1 2 x21y2

This shows that the Power Rule is true even when the exponent is 1 2. In fact, we will show in Section 3.6 that it is true for all real exponents n.

The Power Rule (General Version) If n is any real number, then

d dx sx nd −nx n21

EXAMPLE 2 Differentiate: (a) fsxd −1 x 2 (b) y −s 3 x 2

SOLUTION In each case we rewrite the function as a power of x. (a) Since f sxd −x22, we use the Power Rule with n −22:

f9sxd −d dx sx 22d −22x 2221 −22x 23 −2 2 x 3

(b) dy dx −d dx (s 3 x 2 ) −d dx sx 2y3d −2 | 3 x s2y3d21 −2 | 3 x21y3 ■

Figure 3 shows the function y in Example 2(b) and its derivative y9. Notice that y is not differentiable at 0 (y9 is not defined there). Also observe that the function y is increasing when y9 is positive and is decreasing when y9 is negative. In Chapter 4 we will prove that, in general, a function increases when its derivative is positive and decreases when its derivative is negative. 2

_2 _3 3 y yª

FIGURE 3 y −s 3 x 2

The Power Rule enables us to find tangent lines without having to resort to the definition of a derivative. It also enables us to find normal lines. The normal line to a curve C at a point P is the line through P that is perpendicular to the tangent line at P. (In the study of optics, the Law of Reflection involves the angle between a light ray and the normal line to a lens.)

EXAMPLE 3 Find equations of the tangent line and normal line to the curve y −xsx at the point s1, 1d. Illustrate by graphing the curve and these lines. SOLUTION The derivative of fsxd −xsx −xx 1y2 −x 3y2 is f9sxd −3 | 2 x s3y2d21 −3 | 2 x 1y2 −3 | 2 sx So the slope of the tangent line at (1, 1) is f9s1d −3 2. Therefore an equation of the tangent line is y 2 1 −3 2sx 2 1d or y −3 2 x 2 1 2 The normal line is perpendicular to the tangent line, so its slope is the negative reciprocal of 3 2, that is, 22 3. Thus an equation of the normal line is y 2 1 −2 2 3sx 2 1d or y −2 2 3x 1 5 3 We graph the curve and its tangent line and normal line in Figure 4. ■

■ New Derivatives from Old When new functions are formed from old functions by addition, subtraction, or multiplica­tion by a constant, their derivatives can be calculated in terms of derivatives of the old func­tions. In particular, the following formula says that the derivative of a constant times a function is the constant times the derivative of the function.

The Constant Multiple Rule If c is a constant and f is a differentiable function, then d dx fcfsxdg −c d dx fsxd

PROOF Let tsxd −cfsxd. Then

t9sxd −lim h l 0 tsx 1 hd 2 tsxd h − lim h l 0 cfsx 1 hd 2 cfsxd h

−lim h l 0 cF fsx 1 hd 2 fsxd h G −c lim h l 0 fsx 1 hd 2 fsxd h (by Limit Law 3)

−cf9sxd |  | ■

EXAMPLE 4 (a) d dx s3x 4d −3 d dx sx 4d −3s4x 3d −12x 3 (b) d | dx s2xd −d | dx fs21dxg −s21d d dx sxd −21s1d −21 ■ 3

_1 _1 3 tangent

normal

FIGURE 4 y −xsx

Geometric Interpretation of the Constant Multiple Rule

x y

0 y=2ƒ

y=ƒ

Multiplying by c −2 stretches the graph vertically by a factor of 2. All the rises have been doubled but the runs stay the same. So the slopes are also doubled.

The next rule tells us that the derivative of a sum (or difference) of functions is the sum (or difference) of the derivatives.

The Sum and Difference Rules If f and t are both differentiable, then dx f fsxd 1 tsxdg −d | d | dx fsxd 1 d dx tsxd

dx f fsxd 2 tsxdg −d | d | dx fsxd 2 d dx tsxd

PROOF To prove the Sum Rule, we let Fsxd −fsxd 1 tsxd. Then

F9sxd −lim h l 0 Fsx 1 hd 2 Fsxd h

−lim h l 0 f fsx 1 hd 1 tsx 1 hdg 2 f fsxd 1 tsxdg h

−lim h l 0 F fsx 1 hd 2 fsxd h 1 tsx 1 hd 2 tsxd h G −lim h l 0 fsx 1 hd 2 fsxd h 1 lim hl 0 tsx 1 hd 2 tsxd h (by Limit Law 1)

−f9sxd 1 t9sxd

To prove the Difference Rule, we write f 2 t as f 1 s21dt and apply the Sum Rule and the Constant Multiple Rule. ■

The Sum Rule can be extended to the sum of any number of functions. For instance, using this theorem twice, we get

s f 1 t 1 hd9 −fs f 1 td 1 hg9 −s f 1 td9 1 h9 −f9 1 t9 1 h9

The Constant Multiple Rule, the Sum Rule, and the Difference Rule can be combined with the Power Rule to differentiate any polynomial, as the following three examples demonstrate.

EXAMPLE 5 d dx sx 8 1 12x 5 2 4x 4 1 10x 3 2 6x 1 5d

− d | dx sx 8d 1 12 d | dx sx 5d 2 4 d | dx sx 4d 1 10 d | dx sx 3d 2 6 d | dx sxd 1 d dx s5d − 8x 7 1 12s5x 4d 2 4s4x 3d 1 10s3x 2d 2 6s1d 1 0 − 8x 7 1 60x 4 2 16x 3 1 30x 2 2 6  ■ Using prime notation, we can write the Sum and Difference Rules as s f 1 td9 −f 9 1 t9 s f 2 td9 −f 9 2 t9

EXAMPLE 6 Find the points on the curve y −x 4 2 6x 2 1 4 where the tangent line is horizontal.

SOLUTION Horizontal tangents occur where the derivative is zero. We have

dy | dx −d | dx sx 4d 2 6 d | dx sx 2d 1 d dx s4d −4x 3 2 12x 1 0 −4xsx 2 2 3d Thus dyydx −0 if x −0 or x 2 2 3 −0, that is, x −6s3 . So the given curve has horizontal tangents when x −0, s3 , and 2s3 . The corresponding points are s0, 4d, (s3 , 25), and (2s3 , 25). (See Figure 5.) ■

EXAMPLE 7 The equation of motion of a particle is s −2t 3 2 5t 2 1 3t 1 4, where s is measured in centimeters and ­t in seconds. Find the acceleration as a function of time. What is the acceleration after 2 seconds?

SOLUTION The velocity and acceleration are

vstd −ds dt −6t 2 2 10t 1 3 astd −dv dt −12t 2 10

The acceleration after 2 seconds is as2d −14 cmys2. ■

■ Exponential Functions Let’s try to compute the derivative of the exponential function fsxd −b x using the definition of a derivative:

f9sxd −lim h l 0 fsx 1 hd 2 fsxd h −lim h l 0 b x1h 2 b x h

−lim h l 0 b xb h 2 b x h −lim h l 0 b xsb h 2 1d h

The factor b x doesn’t depend on h, so we can take it in front of the limit:

f9sxd −b x lim h l 0 b h 2 1 h

Notice that the limit is the value of the derivative of f at 0, that is,

lim hl0 bh 2 1 h −f9s0d

Therefore we have shown that if the exponential function fsxd −b x is differentiable at 0, then it is differentiable everywhere and

4 f9sxd −f9s0d b x

This equation says that the rate of change of any exponential function is proportional to the function itself. (The slope is proportional to the height.) 0 x y (0, 4)

{œ„3, _5} {_œ„3, _5}

FIGURE 5 The curve y −x 4 2 6x 2 1 4 and its horizontal tangents

Numerical evidence for the existence of f9s0d is given in the table at the left for the cases b −2 and b −3. (Values are stated correct to four decimal places.) It can be proved that the limits exist and

for b −2, f9s0d −lim h l 0 2h 2 1 h < 0.693

for b −3, f9s0d −lim h l 0 3h 2 1 h < 1.099

Thus, from Equation 4 we have

5 d dx s2xd < s0.693d2x d dx s3xd < s1.099d3x

Of all possible choices for the base b in Equation 4, the simplest differentiation formula occurs when f9s0d −1. In view of the estimates of f9s0d for b −2 and b −3, it seems rea­sonable that there is a number b between 2 and 3 for which f9s0d −1. It is traditional to denote this value by the letter e. (In fact, that is how we introduced e in Section 1.4.) Thus we have the following definition.

lim h l 0 e h 2 1 h −1 In Exercise 1 we will see that e lies between 2.7 and 2.8. Later we will be able to show that, correct to five deci­ mal places, e < 2.71828 Geometrically, this means that of all possible exponential functions y −b x, the function fsxd −e x is the one whose tangent line at (0, 1d has a slope f9s0d that is exactly 1. (See Figures 6 and 7.)

0 y

1

x slope=1 slope=e®

y=e® {x, e®}

0 y

1

x y=2®

y=e® y=3®

FIGURE 6 FIGURE 7

If we put b −e and, therefore, f9s0d −1 in Equation 4, it becomes the following impor­tant differentiation formula.

Derivative of the Natural Exponential Function

d dx se xd −e x h 2 h 2 1 h 3h 2 1 h 0.1 | 0.71773 | 1.16123 0.01 | 0.69556 | 1.10467 0.001 | 0.69339 | 1.09922 0.0001 | 0.69317 | 1.09867 0.00001 | 0.69315 | 1.09862

Definition of the Number e

e is the number such that

Thus the exponential function fsxd −e x has the property that it is its own derivative. The geometrical significance of this fact is that the slope of a tangent line to the curve y −e x at a point sx, e xd is equal to the y-coordinate of the point (see Figure 7).

EXAMPLE 8 If fsxd −e x 2 x, find f9 and f99. Compare the graphs of f and f9. SOLUTION Using the Difference Rule, we have

f9sxd −d | dx se x 2 xd −d | dx se xd 2 d dx sxd −e x 2 1

In Section 2.8 we defined the second derivative as the derivative of f9, so

f99sxd −d | dx se x 2 1d −d | dx se xd 2 d dx s1d −e x

The function f and its derivative f9 are graphed in Figure 8. Notice that f has a horizontal tangent when x −0; this corresponds to the fact that f9s0d −0. Notice also that, for x . 0, f9sxd is positive and f is increasing. When x , 0, f9sxd is negative and f is decreasing. ■

EXAMPLE 9 At what point on the curve y −e x is the tangent line parallel to the line y −2x ? SOLUTION Since y −e x, we have y9 −e x. Let the x-coordinate of the point in question be a. Then the slope of the tangent line at that point is e a. This tangent line will be parallel to the line y −2x if it has the same slope, that is, 2. Equating slopes, we get e a −2 a −ln 2

Therefore the required point is sa, e ad −sln 2, 2d. (See Figure 9.) ■ 3

_1 1.5 _1.5 f

fª

FIGURE 8

1 1

0 x 2 3 y

y=´ y=2x (ln 2, 2)

FIGURE 9

3–34 Differentiate the function. 3. tsxd −4x 1 7 4. tstd −5t 1 4t 2 5. f sxd −x 75 2 x 1 3 | 6. tsxd −7 | 4x 2 2 3x 1 12

7. f std −22e t 8. Fstd −t 3 1 e 3

9. Wsvd −1.8v23 10. rszd −z25 2 z1y2

11. f sxd −x 3y2 1 x 23 12. Vstd −t 23y5 1 t 4

13. sstd −1 t 1 1 t 2 14. rstd −a t 2 1 b t 4

15. y −2x 1 sx 16. hswd −s2 w 2 s2 1. (a) How is the number e defined? (b) Use a calculator to estimate the values of the limits

lim h l 0 2.7h 2 1 h and lim h l 0 2.8h 2 1 h correct to two decimal places. What can you conclude about the value of e ? 2. (a) Sketch, by hand, the graph of the function f sxd −e x, paying particular attention to how the graph crosses the y-axis. What is the slope of the tangent line at that point? (b) What types of functions are f sxd −e x and tsxd −x e ? Compare the differentiation formulas for f and t. (c) Which of the two functions in part (b) grows more rapidly when x is large? 3.1 Exercises

17. tsxd − 1 sx 1 s | 4 x | 18. Wstd −st 2 2e t

19. f sxd −x 3sx 1 3d 20. Fstd −s2t 2 3d2

21. y −3e x 1 4 s 3 x 22. SsRd −4R 2

23. f sxd −3x 2 1 x 3 x 24. y −sx 1 x x 2 25. Gsrd −3r 3y2 1 r 5y2 r 26. Gstd −s5t 1 s7 t 27. jsxd −x 2.4 1 e 2.4 28. ksrd −e r 1 r e

29. Fszd −A 1 Bz 1 Cz 2 z 2 30. Gsqd −s1 1 q21d2

31. Dstd −1 1 16t 2 s4td3 32. f svd −s 3 v 2 2ve v v 33. Pswd −2w 2 2 w 1 4 sw 34. y −e x11 1 1

35–36 Find dyydx and dyydt.

35. y −tx 2 1 t 3x 36. y −t x 2 1 x t

37–40 Find an equation of the tangent line to the curve at the given point. 37. y −2x 3 2 x 2 1 2, s1, 3d 38. y −2e x 1 x, s0, 2d

39. y −x 1 2 x , s2, 3d | 40. y −s | 4 x 2 x, s1, 0d

41–42 Find equations of the tangent line and normal line to the curve at the given point. 41. y −x4 1 2e x, s0, 2d 42. y −x 3y2, s1, 1d

43–44 Find an equation of the tangent line to the curve at the given point. Illustrate by graphing the curve and the tangent line on the same screen. 43. y −3x2 2 x3, s1, 2d 44. y −x 2 sx , s1, 0d

45–46 Find f 9sxd. Compare the graphs of f and f 9 and use them to explain why your answer is reasonable. 45. f sxd −x 4 2 2x 3 1 x 2 46. f sxd −x 5 2 2x 3 1 x 2 1 ;

; 47. (a) Graph the function f sxd −x 4 2 3x 3 2 6x 2 1 7x 1 30 in the viewing rectangle f23, 5g by f210, 50g. (b) Using the graph in part (a) to estimate slopes, make a rough sketch, by hand, of the graph of f 9. (See Example 2.8.1.) (c) Calculate f 9sxd and use this expression to graph f 9. Compare with your sketch in part (b). 48. (a) Graph the function tsxd −e x 2 3x 2 in the viewing rectangle f21, 4g by f28, 8g. (b) Using the graph in part (a) to estimate slopes, make a rough sketch, by hand, of the graph of t9. (See Example 2.8.1.) (c) Calculate t9sxd and use this expression to graph t9. Compare with your sketch in part (b).

49–50 Find the first and second derivatives of the function. 49. f sxd −0.001x 5 2 0.02x 3 50. Gsrd −sr 1 s 3 r

51–52 Find the first and second derivatives of the function. Check to see that your answers are reasonable by comparing the graphs of f, f 9, and f 99. 51. f sxd −2x 2 5x 3y4 52. f sxd −e x 2 x 3

53. The equation of motion of a particle is s −t 3 2 3t, where s is in meters and t is in seconds. Find (a) the velocity and acceleration as functions of t, (b) the acceleration after 2 s, and (c) the acceleration when the velocity is 0. 54. The equation of motion of a particle is s −t 4 2 2t 3 1 t 2 2 t, where s is in meters and t is in seconds. (a) Find the velocity and acceleration as functions of t. (b) Find the acceleration after 1 s. (c) Graph the position, velocity, and acceleration functions on the same screen.

55. Biologists have proposed a cubic polynomial to model the length L of Alaskan rockfish at age A: L −0.0390A3 2 0.945A2 1 10.03A 1 3.07 where L is measured in centimeters and A in years. Calculate

dL dA Z A−12 and interpret your answer.

56. The number of tree species S in a given area A in a forest reserve has been modeled by the power function SsAd −0.882A0.842 where A is measured in square meters. Find S9s100d and interpret your answer. ;

;

;

;

70. Find the nth derivative of each function by calculating the first few derivatives and observing the pattern that occurs. (a) f sxd −x n (b) f sxd −1yx 71. Find a second-degree polynomial P such that Ps2d −5, P9s2d −3, and P99s2d −2. 72. The equation y99 1 y9 2 2y −x 2 is called a differential equation because it involves an unknown function y and its derivatives y9 and y99. Find constants A, B, and C such that the function y −Ax 2 1 Bx 1 C satisfies this equation. (Differential equations will be studied in detail in Chapter 9.) 73. Find a cubic function y −ax 3 1 bx 2 1 cx 1 d whose graph has horizontal tangents at the points s22, 6d and s2, 0d. 74. Find a parabola with equation y −ax 2 1 bx 1 c that has slope 4 at x −1, slope 28 at x −21, and passes through the point s2, 15d. 75. Let fsxd −H x 2 1 1 x 1 1 if x , 1 if x > 1

Is f differentiable at 1? Sketch the graphs of f and f 9. 76. At what numbers is the following function t differentiable? tsxd −H 2x 2x 2 x 2 2 2 x if x < 0 if 0 , x , 2 if x > 2

Give a formula for t9 and sketch the graphs of t and t9. 77. (a) For what values of x is the function f sxd −| x 2 2 9| differentiable? Find a formula for f 9. (b) Sketch the graphs of f and f 9. 78. Where is the function hsxd −| x 2 1| 1 | x 1 2| differenti­ able? Give a formula for h9 and sketch the graphs of h and h9. 79. Find the parabola with equation y −ax 2 1 bx whose tangent line at (1, 1) has equation y −3x 2 2. 80. Suppose the curve y −x 4 1 ax 3 1 bx 2 1 cx 1 d has a tangent line when x −0 with equation y −2x 1 1 and a tangent line when x −1 with equation y −2 2 3x. Find the values of a, b, c, and d. 81. For what values of a and b is the line 2x 1 y −b tangent to the parabola y −ax 2 when x −2? 82. Find the value of c such that the line y −3 2x 1 6 is tangent to the curve y −csx . 83. What is the value of c such that the line y −2x 1 3 is tangent to the parabola y −cx 2 ? 84. The graph of any quadratic function f sxd −ax 2 1 bx 1 c is a parabola. Prove that the average of the slopes of the tangent lines to the parabola at the endpoints of any interval f p, qg equals the slope of the tangent line at the midpoint of the interval. 57. Boyle’s Law states that when a sample of gas is compressed at a constant temperature, the pressure P of the gas is inversely proportional to the volume V of the gas. (a) Suppose that the pressure of a sample of air that occupies 0.106 m3 at 25°C is 50 kPa. Write V as a function of P. (b) Calculate dVydP when P −50 kPa. What is the meaning of the derivative? What are its units? 58. Car tires need to be inflated properly because overinflation or underinflation can cause premature tread wear. The data in the table show tire life L (in thousands of kilometers) for a certain type of tire at various pressures P (in kPa).

P | 179 | 193 | 214 | 242 | 262 | 290 | 311

L | 80 | 106 | 126 | 130 | 119 | 113 | 95

(a) Use a calculator or computer to model tire life with a quadratic function of the pressure. (b) Use the model to estimate dLydP when P −200 and when P −300. What is the meaning of the derivative? What are the units? What is the significance of the signs of the derivatives? 59. Find the points on the curve y −x 3 1 3x 2 2 9x 1 10 where the tangent is horizontal. 60. For what value of x does the graph of f sxd −e x 2 2x have a horizontal tangent? 61. Show that the curve y −2e x 1 3x 1 5x 3 has no tangent line with slope 2. 62. Find an equation of the line that is both tangent to the curve y −x 4 1 1 and parallel to the line 32x 2 y −15. 63. Find equations for two lines that are both tangent to the curve y −x 3 2 3x 2 1 3x 2 3 and parallel to the line 3x 2 y −15. 64. At what point on the curve y −1 1 2e x 2 3x is the tangent line parallel to the line 3x 2 y −5? Illustrate by graphing the curve and both lines. 65. Find an equation of the normal line to the curve y −sx that is parallel to the line 2x 1 y −1. 66. Where does the normal line to the parabola y −x 2 2 1 at the point s21, 0d intersect the parabola a second time? Illustrate with a sketch. 67. Draw a diagram to show that there are two tangent lines to the parabola y −x 2 that pass through the point s0, 24d. Find the coordinates of the points where these tangent lines intersect the parabola. 68. (a) Find equations of both lines through the point s2, 23d that are tangent to the parabola y −x 2 1 x. (b) Show that there is no line through the point s2, 7d that is tangent to the parabola. Then draw a diagram to see why. 69. Use the definition of a derivative to show that if f sxd −1yx, then f 9sxd −21yx 2. (This proves the Power Rule for the case n −21.) ;

85. Let fsxd −H x 2 mx 1 b if x < 2 if x . 2

Find the values of m and b that make f differentiable everywhere.

86. Find numbers a and b such that the given function t is differentiable at 1. tsxd −H ax 3 2 3x bx 2 1 2 if x < 1 if x . 1

87. Evaluate lim x l 1 x 1000 2 1 x 2 1 .

88. A tangent line is drawn to the hyperbola xy −c at a point P as shown in the figure. (a) Show that the midpoint of the line segment cut from this tangent line by the coordinate axes is P. (b) Show that the triangle formed by the tangent line and the coordinate axes always has the same area, no matter where P is located on the hyperbola.

x y

0 P xy=c

89. Draw a diagram showing two perpendicular lines that intersect on the y-axis and are both tangent to the parabola y −x 2. Where do these lines intersect? 90. Sketch the parabolas y −x 2 and y −x 2 2 2x 1 2. Do you think there is a line that is tangent to both curves? If so, find its equation. If not, why not? 91. If c . 1 2, how many lines through the point s0, cd are normal lines to the parabola y −x 2 ? What if c < 1 2 ?

Suppose you are asked to design the first ascent and drop for a new roller coaster. By studying photographs of your favorite coasters, you decide to make the slope of the ascent 0.8 and the slope of the drop 21.6. You decide to connect these two straight stretches y −L1sxd and y −L 2sxd with part of a parabola y −f sxd −ax 2 1 bx 1 c, where x and f sxd are measured in meters. For the track to be smooth there can’t be abrupt changes in direction, so you want the linear segments L1 and L 2 to be tangent to the parabola at the transition points P and Q. (See the figure.) To simplify the equations, you decide to place the origin at P.

1. (a) Suppose the horizontal distance between P and Q is 30 m. Write equations in a, b, and c that will ensure that the track is smooth at the transition points. (b) Solve the equations in part (a) for a, b, and c to find a formula for f sxd. (c) Plot L1, f, and L 2 to verify graphically that the transitions are smooth. (d) Find the difference in elevation between P and Q.

2. The solution in Problem 1 might look smooth, but it might not feel smooth because the piecewise defined function [consisting of L1sxd for x , 0, f sxd for 0 < x < 30, and L 2sxd for x . 30] doesn’t have a continuous second derivative. So you decide to improve the design by using a quadratic function qsxd −ax 2 1 bx 1 c only on the interval 3 < x < 27 and connecting it to the linear functions by means of two cubic functions: tsxd −kx3 1 lx2 1 mx 1 n 0 < x , 3 hsxd −px 3 1 qx 2 1 rx 1 s 27 , x < 30

(a) Write a system of equations in 11 unknowns that ensures that the functions and their first two derivatives agree at the transition points. (b) Solve the system of equations in part (a) to find formulas for qsxd, tsxd, and hsxd. (c) Plot L1, t, q, h, and L 2, and compare with the plot in Problem 1(c). L™ L¡ P f

Q

;

Susana Ortega / Shutterstock.com APPLIED PROJECT BUILDING A BETTER ROLLER COASTER
