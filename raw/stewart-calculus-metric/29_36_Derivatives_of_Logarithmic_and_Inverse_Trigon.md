# 3.6 Derivatives of Logarithmic and Inverse Trigonometric Functions

Derivatives of Logarithmic and Inverse Trigonometric Functions

In this section we use implicit differentiation to find derivatives of logarithmic functions and of inverse trigonometric functions.

■ Derivatives of Logarithmic Functions In Appendix F we prove that if f is a one-to-one differentiable function, then its inverse function f 21 is also differentiable, except where its tangents are vertical. This is plau­ sible because, geometrically, we can think of a differentiable function as one whose graph has no corner or cusp. We obtain the graph of f 21 by reflecting the graph of f about the line y −x, so the graph of f 21 has no corner or cusp either. (Note that if f has a horizontal tangent at a point, then f 21 has a vertical tangent at the corresponding reflected point and so f 21 is not differentiable there.) Because the logarithmic function y −log b x is the inverse of the exponential function y −b x, which we know is differentiable from Section 3.1, it follows that the logarithmic function is also differentiable. We now state and prove the formula for the derivative of a logarithmic function.

1 d dx slog b xd − 1 x ln b 3.6 In this project you will explore the changing shapes of implicitly defined curves as you vary the constants in a family, and determine which features are common to all members of the family.

1. Consider the family of curves

y 2 2 2x 2sx 1 8d −cfsy 1 1d2sy 1 9d 2 x 2g

(a) By graphing the curves with c −0 and c −2, determine how many points of intersection there are. (You might have to zoom in to find all of them.) (b) Now add the curves with c −5 and c −10 to your graphs in part (a). What do you notice? What about other values of c ?

2. (a) Graph several members of the family of curves

x 2 1 y 2 1 cx 2y 2 −1

Describe how the graph changes as you change the value of c. (b) What happens to the curve when c −21? Describe what appears on the screen. Can you prove it algebraically? (c) Find y9 by implicit differentiation. For the case c −21, is your expression for y9 consistent with what you discovered in part (b)? DISCOVERY PROJECT ; FAMILIES OF IMPLICIT CURVES

PROOF Let y −log b x. Then b y −x

Differentiating this equation implicitly with respect to x , and using Formula 3.4.5, we get

sb y ln bd dy dx −1

and so dy dx − 1 b y ln b − 1 x ln b ■

If we put b −e in Formula 1, then the factor ln b on the right side becomes ln e −1 and we get the formula for the derivative of the natural logarithmic function loge x −ln x :

2 d dx sln xd −1 x

By comparing Formulas 1 and 2, we see one of the main reasons that natural logarithms (logarithms with base e) are used in calculus: the differentiation formula is simplest when b −e because ln e −1.

EXAMPLE 1 Differentiate y −lnsx 3 1 1d. SOLUTION To use the Chain Rule, we let u −x 3 1 1. Then y −ln u, so

dy | dx −dy | du du | dx −1 | u du dx − 1 x 3 1 1 s3x 2d − 3x 2 x 3 1 1 ■

In general, if we combine Formula 2 with the Chain Rule as in Example 1, we get

3 dx sln ud −1 | d | u du dx or d dx fln tsxdg −t9sxd tsxd

EXAMPLE 2 Find d dx lnssin xd.

SOLUTION Using (3), we have

d dx lnssin xd − 1 sin x d dx ssin xd − 1 sin x cos x −cot x ■

EXAMPLE 3 Differentiate fsxd −sln x . SOLUTION This time the logarithm is the inner function, so the Chain Rule gives

f9sxd −1 2sln xd21y2 d dx sln xd − 1 2sln x 1 x − 1 2xsln x  ■ Formula 3.4.5 says that

d dx sb xd −b x ln b

EXAMPLE 4 Differentiate fsxd −log10s2 1 sin xd. SOLUTION Using Formula 1 with b −10, we have f9sxd −d dx log10s2 1 sin xd

− 1 s2 1 sin xd ln 10 d dx s2 1 sin xd

− cos x s2 1 sin xd ln 10  ■

EXAMPLE 5 Find d dx ln x 1 1 sx 2 2 . SOLUTION 1

d dx ln x 1 1 sx 2 2 − 1 x 1 1 sx 2 2 d dx x 1 1 sx 2 2

−sx 2 2 x 1 1 sx 2 2 ∙ 1 2 sx 1 1d(1 2)sx 2 2d21y2 x 2 2 −x 2 2 2 1 2sx 1 1d sx 1 1dsx 2 2d

− x 2 5 2sx 1 1dsx 2 2d SOLUTION 2 If we first expand the given function using the laws of logarithms, then the differentiation becomes easier:

d | dx ln x 1 1 | sx 2 2 −d dx flnsx 1 1d 2 1 2 lnsx 2 2dg

− 1 x 1 1 2 1 2S 1 x 2 2D (This answer can be left as written, but if we used a common denominator we would see that it gives the same answer as in Solution 1.) ■

EXAMPLE 6 Find f9sxd if fsxd −ln |x|. SOLUTION Since fsxd −H ln x lns2xd if x . 0 if x , 0

it follows that

f9sxd − 1 x if x . 0

1 2x s21d −1 x if x , 0 Thus f9sxd −1yx for all x ± 0. ■ Figure 1 shows the graph of the func­ tion f of Example 5 together with the graph of its derivative. It gives a visual check on our calculation. Notice that f 9sxd is large negative when f is decreasing rapidly.

x 0 y

1 f

fª

FIGURE 1

3

_3 _3 3 f fª Figure 2 shows the graph of the func­ tion f sxd −ln | x| in Example 6 and its derivative f 9sxd −1yx. Notice that when x is small, the graph of y −ln | x| is steep and so f 9sxd is large (positive or negative).

FIGURE 2

The result of Example 6 is worth remembering:

4 d dx ln |x| −1 x

■ Logarithmic Differentiation The calculation of derivatives of complicated functions involving products, quotients, or powers can often be simplified by taking logarithms. The method used in the following example is called logarithmic differentiation. EXAMPLE 7 Differentiate y −x 3y4sx 2 1 1 s3x 1 2d5 .

SOLUTION We take logarithms of both sides of the equation and use the Laws of Logarithms to simplify: ln y −3 4 ln x 1 1 2 lnsx 2 1 1d 2 5 lns3x 1 2d Differentiating implicitly with respect to x gives 1 | y dy | dx −3 | 4 1 | x 1 1 2 2x x 2 1 1 2 5 3 3x 1 2 Solving for dyydx, we get dy dx −yS 3 4x 1 x x 2 1 1 2 15 3x 1 2D Because we have an explicit expression for y, we can substitute and write

dy dx −x 3y4sx 2 1 1 s3x 1 2d5 S 3 4x 1 x x 2 1 1 2 15 3x 1 2D ■

Steps in Logarithmic Differentiation 1. Take natural logarithms of both sides of an equation y −fsxd and use the Laws of Logarithms to expand the expression. 2. Differentiate implicitly with respect to x. 3. Solve the resulting equation for y9 and replace y by fsxd.

If fsxd , 0 for some values of x, then ln fsxd is not defined, but we can still use logarithmic differentiation by first writing | y| −| fsxd| and then using Equation 4. We illustrate this procedure by proving the general version of the Power Rule, as promised in Section 3.1. Recall that the general version of the Power Rule states that if n is any real number and fsxd −x n, then f9sxd −nx n21. PROOF OF THE POWER RULE (GENERAL VERSION) Let y −x n and use logarithmic differentiation: ln | y| −ln |x| n −n ln |x| x ± 0 Therefore y9 y −n x

Hence y9 −n y x −n x n x −nx n21 ■ If we hadn’t used logarithmic differen­ tiation in Example 7, we would have had to use both the Quotient Rule and the Product Rule. The resulting calculation would have been horrendous.

If x −0, we can show that f 9s0d −0 for n . 1 directly from the definition of a derivative.

You should distinguish carefully between the Power Rule fsx nd9 −nx n21g, where the base is variable and the exponent is constant, and the rule for differentiating exponential functions fsb xd9 −b x ln bg, where the base is constant and the exponent is variable. In general there are four cases for exponents and bases:

1. d dx sb nd −0 (b and n are constants)

2. d dx f fsxdgn −nf fsxdgn21f9sxd

3. d dx fb tsxdg −b tsxdsln bdt9sxd

4. To find sdydxdf fsxdg tsxd, logarithmic differentiation can be used, as in the next example.

EXAMPLE 8 Differentiate y −x sx . SOLUTION 1 Since both the base and the exponent are variable, we use logarithmic differentiation: ln y −ln x sx −sx ln x

y9 y −sx 1 x 1 sln xd 1 2 sx y9 −yS 1 sx 1 ln x 2 sx D −x sx S 2 1 ln x 2 sx D SOLUTION 2 Another method is to use Equation 1.5.10 to write xsx −esx ln x :

d dx (xsx ) −d dx (esx ln x) −esx ln x d dx (sx ln x) −xsx S 2 1 ln x 2 sx D (as in Solution 1) ■

■ The Number e as a Limit We have shown that if fsxd −ln x, then f9sxd −1yx. Thus f9s1d −1. We now use this fact to express the number e as a limit. From the definition of a derivative as a limit, we have

f9s1d −lim h l 0 fs1 1 hd 2 fs1d h −lim x l 0 fs1 1 xd 2 fs1d x

−lim x l 0 lns1 1 xd 2 ln 1 x −lim x l 0 1 x lns1 1 xd

−lim x l 0 lns1 1 xd1yx Constant base, constant exponent

Variable base, constant exponent

Constant base, variable exponent

Variable base, variable exponent

1

1 f

fª

x 0 y

FIGURE 3 Figure 3 illustrates Example 8 by showing the graphs of f sxd −x sx and its derivative.

Because f9s1d −1, we have lim x l 0 lns1 1 xd1yx −1

Then, by Theorem 2.5.8 and the continuity of the exponential function, we have e −e1 −elimx l0 lns11xd1yx −lim x l 0 elns11xd1yx −lim x l 0 s1 1 xd1yx

5 e −lim x l 0 s1 1 xd1yx

Formula 5 is illustrated by the graph of the function y −s1 1 xd1yx in Figure 4 and a table of values for small values of x. This illustrates the fact that, correct to seven decimal places, e < 2.7182818 If we put n −1yx in Formula 5, then n l ` as x l 01 and so an alternative expression for e is

6 e −lim n l ` S1 1 1 nD n

■ Derivatives of Inverse Trigonometric Functions The inverse trigonometric functions were reviewed in Section 1.5. We discussed their continuity in Section 2.5 and their asymptotes in Section 2.6. Here we use implicit differentia­tion to find their derivatives. At the beginning of this section we observed that if f is a one-to-one differentiable function, then its inverse function f 21 is also differentiable (except where its tangents are vertical). Because the trigonometric functions—with the restricted domains that we used to define their inverses—are oneto-one and differentiable, it follows that the inverse trigonometric functions are also differentiable. Recall the definition of the arcsine function: y −sin21x means sin y −x and 2 2 < y < 2

Differentiating sin y −x implicitly with respect to x, we obtain cos y dy dx −1 or dy dx − 1 cos y Now cos y > 0 because 2y2 < y < y2, so cos y −s1 2 sin 2y −s1 2 x 2 scos2y 1 sin2y −1d

Therefore dy dx − 1 cos y − 1 s1 2 x 2

d dx ssin21xd − 1 s1 2 x 2 x s1 1 xd1yx

0.1 2.59374246 0.01 2.70481383 0.001 2.71692393 0.0001 2.71814593 0.00001 2.71826824 0.000001 2.71828047 0.0000001 2.71828169 0.00000001 2.71828181 2 3 y=(1+x)!?®

1

0 y

x

FIGURE 4

The formula for the derivative of the arctangent function is derived in a similar way. If y −tan21x, then tan y −x. Differentiating tan y −x implicitly with respect to x, we have sec2y dy dx −1 dy dx − 1 sec2y − 1 1 1 tan2y − 1 1 1 x 2

d dx stan21xd − 1 1 1 x 2

The inverse trigonometric functions sin21x and tan21x occur most frequently. The derivatives of the remaining four are given in the following table. The proofs of the formulas are left as exercises.

Derivatives of Inverse Trigonometric Functions 

d dx ssin21xd − 1 s1 2 x 2 d dx scsc21xd −2 1 xsx 2 2 1 d dx scos21xd −2 1 s1 2 x 2 d dx ssec21xd − 1 xsx 2 2 1 d dx stan21xd − 1 1 1 x 2 d dx scot21xd −2 1 1 1 x 2 The formulas for the derivatives of csc21x and sec21x depend on the defi­ nitions that are used for these func­ tions. See Exercise 82.

EXAMPLE 9 Differentiate (a) y − 1 sin21x and (b) fsxd −x arctansx .

SOLUTION

(a) dy dx −d dx ssin21xd21 −2ssin21xd22 d dx ssin21xd

−2 1 ssin21xd2s1 2 x 2

(b) f9sxd −x 1 1 1 (sx ) 2 (1 2 x21y2) 1 arctansx

− sx 2s1 1 xd 1 arctansx  ■

EXAMPLE 10 Differentiate tsxd −sec21sx 2d. SOLUTION

t9sxd − 1 x 2 ssx 2d2 2 1 s2xd − 2 x sx 4 2 1  ■ Figure 5 shows the graph of f sxd −tan21x and its derivative f 9sxd −1ys1 1 x 2d. Notice that f is increasing and f 9sxd is always posi­ tive. The fact that tan21x l 6y2 as x l 6` is reflected in the fact that f 9sxd l 0 as x l 6`.

1.5

_1.5 _6 6 y=tan–!x y= 1 1+≈

FIGURE 5

Recall that arctan x is an alternative notation for tan21x.

3.6 Exercises

1. Explain why the natural logarithmic function y −ln x is used much more frequently in calculus than the other logarithmic functions y −logb x. 2–26 Differentiate the function. 2. tstd −lns3 1 t 2d 3. f sxd −lnsx 2 1 3x 1 5d 4. f sxd −x ln x 2 x 5. f sxd −sinsln xd 6. f sxd −lnssin2xd 7. f sxd −ln 1 x 8. y − 1 ln x 9. tsxd −lnsxe22xd 10. tstd −s1 1 ln t 11. Fstd −sln td2 sin t 12. pstd −ln st 2 1 1 13. y −log8sx 2 1 3xd 14. y −log10 sec x

15. Fssd −ln ln s 16. Psvd − ln v 1 2 v

17. Tszd −2z log2 z 18. tstd −ln tst 2 1 1d4 s 3 2t 2 1 19. y −ln | 3 2 2x 5| 20. y −lnscsc x 2 cot xd 21. y −lnse2x 1 xe2xd 22. tsxd −e x2 ln x

23. hsxd −e x21ln x 24. y −lnÎ 1 1 2x 1 2 2x 25. y −ln x a b x 26. y −log2 sx log5 xd

27. Show that d dx ln(x 1 sx 2 1 1 ) − 1 sx 2 1 1 .

28. Show that d dx ln Î 1 2 cos x 1 1 cos x −csc x .

29–32 Find y9 and y99.

29. y −sx ln x 30. y − ln x 1 1 ln x 31. y −ln| sec x| 32. y −lns1 1 ln xd

33–36 Differentiate f and find the domain of f.

33. f sxd − x 1 2 lnsx 2 1d 34. f sxd −s2 1 ln x

35. f sxd −lnsx 2 2 2xd 36. f sxd −ln ln ln x

37. If f sxd −lnsx 1 ln xd, find f 9s1d. 38. If f sxd −cossln x 2d, find f 9s1d. 39–40 Find an equation of the tangent line to the curve at the given point. 39. y −lnsx 2 2 3x 1 1d, s3, 0d 40. y −x 2 ln x, s1, 0d

41. If f sxd −sin x 1 ln x, find f 9sxd. Check that your answer is reasonable by comparing the graphs of f and f 9. 42. Find equations of the tangent lines to the curve y −sln xdyx at the points s1, 0d and se, 1yed. Illustrate by graphing the curve and its tangent lines. 43. Let f sxd −cx 1 lnscos xd. For what value of c is f 9sy4d −6 ? 44. Let f sxd −logbs3x 2 2 2d. For what value of b is f 9s1d −3? 45–56 Use logarithmic differentiation to find the derivative of the function.

45. y −sx 2 1 2d2sx 4 1 4d4 46. y − e2x cos2x x 2 1 x 1 1 47. y −Î x 2 1 x 4 1 1 48. y −sx ex22xsx 1 1d2y3

49. y −x x 50. y −x 1yx 51. y −x sin x 52. y −(sx ) x

53. y −scos xdx 54. y −ssin xdln x 55. y −x ln x 56. y −sln xdcos x

57. Find y9 if y −lnsx 2 1 y 2d. 58. Find y9 if x y −y x. 59. Find a formula for f sndsxd if f sxd −lnsx 2 1d. 60. Find d 9 dx 9 sx 8 ln xd. 61. Use the definition of a derivative to prove that

lim x l 0 lns1 1 xd x −1

62. Show that lim n l ` S1 1 x nD n −e x for any x . 0.

63–78 Find the derivative of the function. Simplify where possible. 63. f sxd −sin21s5xd 64. tsxd −sec21se xd 65. y −tan21sx 2 1 66. y −tan21sx 2d 67. y −stan21xd2 68. tsxd −arccossx 69. hsxd −sarcsin xd ln x 70. tstd −lnsarctanst 4dd 71. f szd −e arcsinsz2d 72. y −tan21sx 2 s1 1 x 2 d ;

;
