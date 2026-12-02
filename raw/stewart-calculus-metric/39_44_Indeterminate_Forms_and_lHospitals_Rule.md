# 4.4 Indeterminate Forms and l'Hospital's Rule

99. The three cases in the First Derivative Test cover the situations commonly encountered but do not exhaust all possibilities. Consider the functions f, t, and h whose values at 0 are all 0 and, for x ± 0, fsxd −x 4 sin 1 x tsxd −x 4S2 1 sin 1 xD hsxd −x 4S22 1 sin 1 xD (a) Show that 0 is a critical number of all three functions but their derivatives change sign infinitely often on both sides of 0. (b) Show that f has neither a local maximum nor a local min­imum at 0, t has a local minimum, and h has a local maximum. 95. Show that the function tsxd −x| x| has an inflection point at s0, 0d but t0s0d does not exist.

96. Suppose that f 09 is continuous and f 9scd −f 0scd −0, but f -scd . 0. Does f have a local maximum or minimum at c ? Does f have a point of inflection at c?

97. Suppose f is differentiable on an interval I and f 9sxd . 0 for all numbers x in I except for a single number c. Prove that f is increasing on the entire interval I.

98. For what values of c is the function

f sxd −cx 1 1 x 2 1 3

increasing on s2`, `d?

Indeterminate Forms and l’Hospital’s Rule

Suppose we are trying to analyze the behavior of the function

Fsxd − ln x x 2 1

Although F is not defined when x −1, we need to know how F behaves near 1. In partic­ular, we would like to know the value of the limit

1 lim x l1 ln x x 2 1

In computing this limit we can’t apply Law 5 of limits (the limit of a quotient is the quo­ tient of the limits, see Section 2.3) because the limit of the denominator is 0. In fact, although the limit in (1) exists, its value is not obvious because both numerator and denominator approach 0 and 0 0 is not defined.

■ Indeterminate Forms (Types 0 0, ` `) In general, if we have a limit of the form

lim x l a fsxd tsxd where both fsxd l 0 and tsxd l 0 as x l a, then this limit may or may not exist and is called an indeterminate form of type 0 0. We met some limits of this type in Chapter 2. For rational functions, we can cancel common factors:

lim x l1 x 2 2 x x 2 2 1 −lim x l1 xsx 2 1d sx 1 1dsx 2 1d −lim x l1 x x 1 1 −1 2

In Section 3.3 we used a geometric argument to show that

lim x l 0 sin x x −1

But these methods do not work for limits such as (1). 4.4

Another situation in which a limit is not obvious occurs when we look for a horizontal asymptote of F and need to evaluate the limit

2 lim x l ` ln x x 2 1

It isn’t obvious how to evaluate this limit because both numerator and denominator become large as x l `. There is a struggle between numerator and denominator. If the numerator wins, the limit will be ` (the numerator was increasing significantly faster than the denominator); if the denominator wins, the answer will be 0. Or there may be some compromise, in which case the answer will be some finite positive number. In general, if we have a limit of the form

lim x l a fsxd tsxd where both fsxd l ` (or 2`) and tsxd l ` (or 2`), then the limit may or may not exist and is called an indeterminate form of type ` `. We saw in Section 2.6 that this type of limit can be evaluated for certain functions, including rational functions, by dividing numerator and denominator by the highest power of x that occurs in the denominator. For instance,

lim x l ` x 2 2 1 2x 2 1 1 −lim x l ` 1 2 1 x 2 2 1 1 x 2 −1 2 0 2 1 0 −1 2

But this method does not work for limits such as (2).

■L’Hospital’s Rule We now introduce a systematic method, known as l’Hospital’s Rule, for the evaluation of indeterminate forms of type 0 0 or type ``.

L’Hospital’s Rule Suppose f and t are differentiable and t9sxd ± 0 on an open interval I that contains a (except possibly at a). Suppose that

lim x l a fsxd −0 and lim x l a tsxd −0

or that lim x l a fsxd −6` and lim x l a tsxd −6` (In other words, we have an indeterminate form of type 0 0 or ``.) Then

lim x l a fsxd tsxd −lim x l a f9sxd t9sxd if the limit on the right side exists (or is ` or 2`).

NOTE 1 L’Hospital’s Rule says that the limit of a quotient of functions is equal to the limit of the quotient of their derivatives, provided that the given conditions are satisfied. It is especially important to verify the conditions regarding the limits of f and t before using l’Hospital’s Rule. Figure 1 suggests visually why l’Hospital’s Rule might be true. The first graph shows two differentiable functions f and t, each of which approaches 0 as x l a. If we were to zoom in toward the point sa, 0d, the graphs would start to look almost linear. But if the functions actually were linear, as in the second graph, then their ratio would be m1sx 2 ad m2sx 2 ad −m1 m2 which is the ratio of their derivatives. This suggests that

lim x l a fsxd tsxd −lim x l a f9sxd t9sxd FIGURE 1 0 y

x a y=m¡(x-a)

y=m™(x-a) 0 y

x a f g

NOTE 2 L’Hospital’s Rule is also valid for one-sided limits and for limits at infinity or negative infinity; that is, “x l a” can be replaced by any of the symbols x l a1, x l a2, x l `, or x l 2`. NOTE 3 For the special case in which fsad −tsad −0, f9 and t9 are continuous, and t9sad ± 0, it is easy to see why l’Hospital’s Rule is true. In fact, using the alternative form of the definition of a derivative (2.7.5), we have

lim x l a f9sxd t9sxd − f9sad t9sad − lim x l a fsxd 2 fsad x 2 a

lim x l a tsxd 2 tsad x 2 a

−lim x l a fsxd 2 fsad x 2 a tsxd 2 tsad x 2 a

−lim x l a fsxd 2 fsad tsxd 2 tsad −lim x l a fsxd tsxd fbecause f sad −tsad −0g

It is more difficult to prove the general version of l’Hospital’s Rule. See Appendix F.

EXAMPLE 1 Find lim x l 1 ln x x 2 1.

SOLUTION Since

lim x l1 ln x −ln 1 −0 and lim x l1 sx 2 1d −0 the limit is an indeterminate form of type 0 0 , so we can apply l’Hospital’s Rule:

lim x l 1 ln x x 2 1 −lim x l 1 d dx sln xd d dx sx 2 1d −lim x l 1 1yx 1

−lim x l 1 1 x −1 |  | n

EXAMPLE 2 Calculate lim x l ` e x x 2 . SOLUTION We have lim x l ` e x −` and lim x l ` x 2 −`, so the limit is an indeterminate form of type `` , and l’Hospital’s Rule gives

lim x l ` e x x 2 −lim x l ` d dx se xd d dx sx 2d −lim x l ` e x 2x

Since e x l ` and 2x l ` as x l `, the limit on the right side is also indeterminate. A second application of l’Hospital’s Rule gives

lim x l ` e x x 2 −lim x l ` e x 2x −lim x l ` e x 2 −` n L’Hospital L’Hospital’s Rule is named after a French nobleman, the Marquis de l’Hospital (1661–­1704), but was discovered by a Swiss mathe­matician, John Bernoulli (1667–1748). You might sometimes see l’Hospital spelled as l’Hôp­ital, but he spelled his own name l’Hospi­tal, as was common in the 17th century. See Exercise 85 for the example that the Marquis used to illustrate his rule. See the project following this section for further historical details.

Notice that when using l’Hospital’s Rule we differentiate the numerator and denominator separately. We do not use the Quotient Rule.

The graph of the function of Example 2 is shown in Figure 2. We have noticed previously that exponential functions grow far more rapidly than power functions, so the result of Example 2 is not unexpected. See also Exercise 75.

y=´ ≈ 10 20

0 FIGURE 2

EXAMPLE 3 Calculate lim x l ` ln x sx . SOLUTION Since ln x l ` and sx l ` as x l `, l’Hospital’s Rule applies:

lim x l ` ln x sx −lim x l ` 1yx 1 2x21y2 −lim xl ` 1yx 1y(2sx ) Notice that the limit on the right side is now indeterminate of type 0 0. But instead of applying l’Hospital’s Rule a second time as we did in Example 2, we simplify the expression and see that a second application is unnecessary:

lim x l ` ln x sx −lim x l ` 1yx 1y(2sx ) −lim x l ` 2 sx −0 n

In both Examples 2 and 3 we evaluated limits of type ``, but we got two different results. In Example 2, the infinite limit tells us that the numerator e x increases significantly faster than the denominator x 2, resulting in larger and larger ratios. In fact, y −e x grows more quickly than all the power functions y −x n (see Exercise 75). In Example 3 we have the opposite situation; the limit of 0 means that the denominator outpaces the numerator, and the ratio eventually approaches 0.

EXAMPLE 4 Find lim x l 0 tan x 2 x x 3 . (See Exercise 2.2.48.)

SOLUTION Noting that both tan x 2 x l 0 and x 3 l 0 as x l 0, we use l’Hospital’s Rule:

lim x l 0 tan x 2 x x 3 −lim x l 0 sec2x 2 1 3x 2

Since the limit on the right side is still indeterminate of type 0 0, we apply l’Hospital’s Rule again:

lim x l 0 sec2x 2 1 3x 2 −lim x l 0 2 sec2x tan x 6x

Because limx l 0 sec2x −1, we simplify the calculation by writing

lim x l 0 2 sec2x tan x 6x −1 3 lim x l 0 sec2x lim x l 0 tan x x −1 3 lim xl 0 tan x x

We can evaluate this last limit either by using l’Hospital’s Rule a third time or by writing tan x as ssin xdyscos xd and making use of our knowledge of trigonometric limits. Putting together all the steps, we get

lim x l 0 tan x 2 x x3 −lim x l 0 sec2x 2 1 3x2 −lim x l 0 2 sec2x tan x 6x

−1 3 lim x l 0 tan x x −1 3 lim x l 0 sec2x 1 −1 3 n 0

_1 2

10,000 y= ln x œ„x

FIGURE 3 The graph of the function of Example 3 is shown in Figure 3. We have discussed previously the slow growth of logarithms, so it isn’t surprising that this ratio approaches 0 as x l `. See also Exercise 76.

The graph in Figure 4 gives visual confirmation of the result of Example 4. If we were to zoom in too far, however, we would get an inaccurate graph because tan x is close to x when x is small. See Exercise 2.2.48(d).

FIGURE 4 y=tan x-x ˛ 0 _1 1 1

EXAMPLE 5 Find lim x l 2 sin x 1 2 cos x.

SOLUTION If we blindly attempted to use l’Hospital’s Rule, we might think that an equivalent limit is

lim x l2 cos x sin x −2` This is wrong! Although the numerator sin x l 0 as x l 2, notice that the denominator s1 2 cos xd does not approach 0, so l’Hospital’s Rule can’t be applied here. The required limit can, in fact, be found by direct substitution because the function is continuous at and the denominator is nonzero there:

lim x l 2 sin x 1 2 cos x − sin 1 2 cos − 0 1 2 s21d −0 n

Example 5 shows what can go wrong if you use l’Hospital’s Rule without thinking. Some limits can be found using l’Hospital’s Rule but are more easily found by other methods. (See Examples 2.3.3, 2.3.5, and 2.6.3, and the discussion at the beginning of this section.) When evaluating any limit, you should consider other meth­ods before using l’Hospital’s Rule.

■ Indeterminate Products (Type 0 ?`) If lim x l a fsxd −0 and lim x l a tsxd −` (or 2`), then it isn’t clear what the value of lim x l a f fsxd tsxdg, if any, will be. There is a struggle between f and t. If f wins, the answer will be 0; if t wins, the answer will be ` (or 2`). Or there may be a compromise where the answer is a finite nonzero number. For instance,

lim x l 01 x 2 −0, lim x l 01 1 x −` and lim x l 01 x 2 ? 1 x −lim x l 01 x −0

lim | x l 01 x −0, | lim x l 01 1 x 2 −` and lim x l 01 x ? 1 x 2 −lim x l 01 1 x −`

lim | x l 01 x −0, | lim x l 01 1 x −` and lim x l 01 x ? 1 x −lim x l 011 −1

This kind of limit is called an indeterminate form of type 0 `. We can deal with it by writing the product ft as a quotient:

ft − f 1yt or ft − t 1yf This converts the given limit into an indeterminate form of type 0 0 or `` so that we can use l’Hospital’s Rule.

EXAMPLE 6 Evaluate lim x l 01 x ln x. SOLUTION The given limit is indeterminate because, as x l 01, the first factor sxd approaches 0 while the second factor sln xd approaches 2`. Writing x −1ys1yxd, we have 1yx l ` as x l 01, so l’Hospital’s Rule gives

lim x l 01 x ln x −lim x l 01 ln x 1yx −lim x l 01 1yx 21yx 2 −lim | x l 01 s2xd −0 | n Figure 5 shows the graph of the function in Example 6. Notice that the function is undefined at x −0 ; the graph approaches the origin but never quite reaches it.

0 y

x 1 y=x ln x

FIGURE 5 

NOTE In solving Example 6 another possible option would have been to write

lim x l 01 x ln x −lim x l 01 x 1yln x This gives an indeterminate form of the type 0 0, but if we apply l’Hospital’s Rule we get a more complicated expression than the one we started with. In general, when we rewrite an indeterminate product, we try to choose the option that leads to the simpler limit.

■Indeterminate Differences (Type `2`) If lim x l a fsxd −` and lim x l a tsxd −`, then the limit lim x l a f fsxd 2 tsxdg

is called an indeterminate form of type `2`. Again there is a contest between f and t. Will the answer be ` ( f wins) or will it be 2` ( t wins) or will they compromise on a finite number? To find out, we try to convert the difference into a quotient (for instance, by using a common denominator, or rationalization, or factoring out a common factor) so that we have an indeterminate form of type 0 0 or ``.

EXAMPLE 7 Compute lim x l11S 1 ln x 2 1 x 2 1D. SOLUTION First notice that 1ysln xd l ` and 1ysx 2 1d l ` as x l 11, so the limit is indeterminate of type `2`. Here we can start with a common denominator:

lim x l11S 1 ln x 2 1 x 2 1D −lim x l11 x 2 1 2 ln x sx 2 1d ln x

Both numerator and denominator have a limit of 0, so l’Hospital’s Rule applies, giving

lim x l11 x 2 1 2 ln x sx 2 1d ln x −lim x l11 1 2 1 x sx 2 1d 1 x 1 ln x −lim x l11 x 2 1 x 2 1 1 x ln x

Again we have an indeterminate limit of type 0 0, so we apply l’Hospital’s Rule a second time:

lim x l11 x 2 1 x 2 1 1 x ln x −lim x l11 1 1 1 x 1 x 1 ln x

−lim x l11 1 2 1 ln x −1 2 n

EXAMPLE 8 Calculate lim xl` sex 2 xd. SOLUTION This is an indeterminate difference because both ex and x approach infinity. We would expect the limit to be infinity because ex l ` much faster than x. But we can verify this by factoring out x: ex 2 x −xS ex x 2 1D

The term exyx l ` as x l ` by l’Hospital’s Rule and so we now have a product in which both factors grow large:

lim xl` sex 2 xd −lim xl` FxS ex x 2 1DG −` n

■ Indeterminate Powers (Types 00, `0, 1`) Several indeterminate forms arise from the limit

lim x la f fsxdg tsxd 1. lim | x l a fsxd −0 | and | x l a tsxd −0 | lim | type 00

2. lim | x l a fsxd −` | and | x l a tsxd −0 | lim | type ` 0

3. lim | x l a fsxd −1 | and | x l a tsxd −6` | lim | type 1`

Each of these three cases can be treated either by taking the natural logarithm: let y −f fsxdg tsxd, then ln y −tsxd ln fsxd or by using Formula 1.5.10 to write the function as an exponential: f fsxdg tsxd −e tsxd ln f sxd

(Recall that both of these methods were used in differentiating such functions.) In either method we are led to the indeterminate product tsxd ln fsxd, which is of type 0 `.

EXAMPLE 9 Calculate lim x l 01 s1 1 sin 4xdcot x. SOLUTION First notice that as x l 01, we have 1 1 sin 4x l 1 and cot x l `, so the given limit is indeterminate (type 1` ). Let

y −s1 1 sin 4xdcot x

Then ln y −ln fs1 1 sin 4xdcot xg −cot x ln s1 1 sin 4xd −ln s1 1 sin 4xd tan x

so l’Hospital’s Rule gives

lim x l 01 ln y −lim xl 01 ln s1 1 sin 4xd tan x −lim x l 01 4 cos 4x 1 1 sin 4x sec2x −4

So far we have computed the limit of ln y, but what we want is the limit of y. To find this we use the fact that y −e ln y:

lim x l 01 s1 1 sin 4xdcot x −lim x l 01 y −lim x l 01 e ln y −e 4 n

EXAMPLE 10 Find lim x l 01 x x. SOLUTION Notice that this limit is indeterminate since 0 x −0 for any x . 0 but x 0 −1 for any x ± 0. (Recall that 00 is undefined.) We could proceed as in Example 9 or by writing the function as an exponential: x x −se ln xdx −e x ln x Although forms of the type 00, `0, and 1` are indeterminate, the form 0` is not indeterminate. (See Exercise 88.)

The graph of the function y −x x, x . 0, is shown in Figure 6. Notice that although 00 is not defined, the values of the function approach 1 as x l 01. This confirms the result of Example 10.

FIGURE 6 2

0 2 _1

In Example 6 we used l’Hospital’s Rule to show that

lim x l 01 x ln x −0

Therefore lim x l 01 x x −lim x l 01 e x ln x −e 0 −1 n

4.4 Exercises

1–4 Given that

lim x l a f sxd −0 lim x l a tsxd −0 lim x l a hsxd −1 x l a psxd −` lim | lim | x l a qsxd −`

which of the following limits are indeterminate forms? For any limit that is not an indeterminate form, evaluate it where possible.

1. (a) lim x l a f sxd tsxd (b) lim x l a f sxd psxd

(c) lim x l a hsxd psxd (d) lim x l a psxd f sxd

(e) lim x l a psxd qsxd 2. (a) lim | x l a f f sxdpsxdg | (b) lim | x l a fhsxdpsxdg

(c) lim x l a f psxdqsxdg 3. (a) lim | x l a f f sxd 2 psxdg | (b) lim | x l a f psxd 2 qsxdg

(c) lim x l a f psxd 1 qsxdg 4. (a) lim | xl a f f sxdg tsxd | (b) lim | x l a f f sxdg psxd

(c) lim | x l a fhsxdg psxd | (d) lim | x l a f psxdg f sxd

(e) lim | x l a f psxdgqsxd | (f ) lim | x l a | qsxdspsxd

5–6 Use the graphs of f and t and their tangent lines at s2, 0d to find lim x l 2 f sxd tsxd . 5. y y=1.8(x-2)

x 0 y= (x-2) 4 5 2 f

g 6. y y=1.5(x-2)

x 0 2

y=2-x f

g 7. The graph of a function f and its tangent line at 0 are shown.

What is the value of lim x l 0 f sxd e x 2 1?

0 y

x y=ƒ y=x

8–70 Find the limit. Use l’Hospital’s Rule where appropriate. If there is a more elementary method, consider using it. If l’Hospital’s Rule doesn’t apply, explain why.

8. lim x l 3 x 2 3 x 2 2 9

9. lim x l 4 x 2 2 2x 2 8 x 2 4 10. lim x l 22 x 3 1 8 x 1 2

11. lim x l 1 x 7 2 1 x 3 2 1 12. lim x l 4 sx 2 2 x 2 4

13. lim x l y4 sin x 2 cos x tan x 2 1 14. lim x l 0 tan 3x sin 2x

15. lim t l 0 e 2t 2 1 sin t 16. lim x l 0 x 2 1 2 cos x

17. lim x l 1 sin sx 2 1d x 3 1 x 2 2 18. lim l 1 1 cos 1 2 cos

19. lim x l ` sx 1 1 e x 20. lim x l ` x 1 x 2 1 2 2x 2

21. lim x l 01 ln x x 22. lim x l ` lnsx x 2

23. lim x l 3 ln sxy3d 3 2 x 24. lim t l 0 8t 2 5t t

25. lim x l 0 s1 1 2x 2 s1 2 4x x 26. lim ul ` e uy10 u3

27. lim x l 0 e x 1 e2x 2 2 e x 2 x 2 1 28. lim x l 0 sinh x 2 x x 3

73–74 Illustrate l’Hospital’s Rule by graphing both f sxdytsxd and f 9sxdyt9sxd near x −0 to see that these ratios have the same limit as x l 0. Also, calculate the exact value of the limit. 73. f sxd −e x 2 1, tsxd −x 3 1 4x 74. f sxd −2x sin x, tsxd −sec x 2 1

75. Prove that lim x l ` e x x n −`

for any positive integer n. This shows that the exponential function approaches infinity faster than any power of x. 76. Prove that lim x l ` ln x x p −0

for any number p . 0. This shows that the logarithmic function approaches infinity more slowly than any power of x. 77–78 What happens if you try to use l’Hospital’s Rule to find the limit? Evaluate the limit using another method.

77. lim xl ` x sx 2 1 1 78. lim x l sy2d2 sec x tan x

79. Investigate the family of curves f sxd −e x 2 cx. In particular, find the limits as x l 6` and determine the values of c for which f has an absolute minimum. What happens to the minimum points as c increases? 80. If an object with mass m is dropped from rest, one model for its speed v after t seconds, taking air resistance into account, is v −mt c s1 2 e 2ctymd where t is the acceleration due to gravity and c is a positive constant. (In Chapter 9 we will be able to deduce this equation from the assumption that the air resistance is propor­ tional to the speed of the object; c is the proportionality constant.) (a) Calculate limt l ` v. What is the meaning of this limit? (b) For fixed t, use l’Hospital’s Rule to calculate lim cl 01 v. What can you conclude about the velocity of a falling object in a vacuum? 81. If an initial amount A0 of money is invested at an interest rate r compounded n times a year, the value of the invest­ ment after t years is | A −A0S1 1 r | nD nt

If we let n l `, we refer to the continuous compounding of interest. Use l’Hospital’s Rule to show that if interest is compounded continuously, then the amount after t years is

A −A0ert ;

; 29. lim x l 0 tanh x tan x 30. lim x l 0 x 2 sin x x 2 tan x

31. lim x l 0 sin21x x 32. lim x l ` sln xd2 x

33. lim x l 0 x3 x 3x 2 1 34. lim x l 0 e x 1 e2x 2 2 cos x x sin x

35. lim x l 0 lns1 1 xd cos x 1 ex 2 1 36. lim x l 1 x sinsx 2 1d 2x 2 2 x 2 1

37. lim x l 01 arctan 2x ln x 38. lim x l 0 x 2 sin x sin x 2 x

39. lim x l 1 x a 2 1 x b 2 1 , b ± 0 | 40. lim | x l ` e2x sy2d 2 tan21x

41. lim x l 0 cos x 2 1 1 1 2x 2 x 4 42. lim x l 0 x 2 sin x x sinsx 2d 43. lim | x l ` x sinsyxd | 44. lim | x l ` sx e2xy2

45. lim | x l 0 sin 5x csc 3x | 46. | lim x l 2` x lnS1 2 1 xD 47. lim | x l ` x 3e 2x 2 | 48. lim | x l ` x 3y2 sins1yxd

49. lim x l 11 ln x tansxy2d | 50. | lim x l sy2d2cos x sec 5x

51. lim x l 1 S x x 2 1 2 1 ln xD 52. lim x l 0 scsc x 2 cot xd

53. lim x l 01S 1 x 2 1 e x 2 1D 54. lim x l 01 S 1 x 2 1 tan21xD 55. lim x l 01 1 x 2 1 tan x | 56. lim | x l ` sx 2 ln xd 57. lim x l 01 xsx | 58. lim | x l 01 stan 2xdx

59. lim | x l 0 s1 2 2xd1yx | 60. lim x l ` S1 1 a xD bx

61. lim x l 11 x 1ys12xd | 62. lim | x l ` se x 1 10xd1yx 63. lim | x l ` x 1yx | 64. lim | x l ` x e2x

65. lim x l 01 s4x 1 1dcot x 66. lim x l 01 s1 2 cos xd sin x 67. lim | x l 01 s1 1 sin 3xd1yx | 68. lim | x l 0 scos xd1yx2

69. lim x l 01 x x 2 1 ln x 1 x 2 1 70. lim x l ` S 2x 2 3 2x 1 5D 2x11

71–72 Use a graph to estimate the value of the limit. Then use l’Hospital’s Rule to find the exact value.

71. lim x l ` S1 1 2 xD x 72. lim x l 0 5x 2 4x 3x 2 2x ;

82. Light enters the eye through the pupil and strikes the retina, where photoreceptor cells sense light and color. W. Stanley Stiles and B. H. Crawford studied the phenomenon in which measured brightness decreases as light enters farther from the center of the pupil (see the figure).

B

A

A light beam A that enters through the center of the pupil measures brighter than a beam B entering near the edge of the pupil.

They detailed their findings of this phenomenon, known as the Stiles– Crawford effect of the first kind, in an important paper published in 1933. In particular, they observed that the amount of luminance sensed was not proportional to the area of the pupil as they expected. The percentage P of the total luminance entering a pupil of radius r mm that is sensed at the retina can be described by

P −1 2 102r 2 r 2 ln 10

where  is an experimentally determined constant, typically about 0.05. (a) What is the percentage of luminance sensed by a pupil of radius 3 mm? Use  −0.05. (b) Compute the percentage of luminance sensed by a pupil of radius 2 mm. Does it make sense that it is larger than the answer to part (a)? (c) Compute lim r l 01 P. Is the result what you would expect? Is this result physically possible? Source: Adapted from W. Stiles and B. Crawford, “The Luminous Efficiency of Rays Entering the Eye Pupil at Different Points.” Proceedings of the Royal Society of London, Series B: Biological Sciences 112 (1933): 428–50.

83. Logistic Equations Some populations initally grow exponentially but eventually level off. Equations of the form

Pstd − M 1 1 Ae2kt

where M, A, and k are positive constants, are called logistic equations and are often used to model such populations. (We will investigate these in detail in Chapter 9.) Here M is called the carrying capacity and represents the maximum population size that can be supported, and A −M 2 P0 P0 where P0 is the initial population. (a) Compute lim tl ` Pstd. Explain why your answer is to be expected. (b) Compute lim Ml ` Pstd. (Note that A is defined in terms of M.) What kind of function is your result? 84. A metal cable has radius r and is covered by insulation so that the distance from the center of the cable to the exterior of the insulation is R. The velocity v of an electrical impulse in the cable is v −2cS r RD 2 lnS r RD where c is a positive constant. Find the following limits and interpret your answers. (a) lim R l r1 v (b) lim r l 01 v 85. The first appearance in print of l’Hospital’s Rule was in the book Analyse des infiniment petits published by the Marquis de l’Hospital in 1696. This was the first calculus textbook ever published. The example that the Marquis used in that book to illustrate his rule was to find the limit of the function y −s2a 3x 2 x 4 | 2 a s | 3 aax a 2 s 4 ax 3 as x approaches a, where a . 0. (At that time it was common to write aa instead of a 2.) Solve this problem. 86. The figure shows a sector of a circle with central angle . Let As d be the area of the segment between the chord PR and the arc PR. Let Bs d be the area of the triangle PQR. Find lim l 01 As dyBs d. P

Q R A(¨)

B(¨)

O ¨

87. Evaluate lim x l ` Fx 2 x 2 lnS 1 1 x x DG 88. Suppose f is a positive function. If lim xl a f sxd −0 and lim xl a tsxd −`, show that lim x l a f f sxdg tsxd −0 This shows that 0` is not an indeterminate form.

WRITING PROJECT The Origins of l’Hospital’s Rule

(b) Show that f has derivatives of all orders that are defined on R. [Hint: First show by induction that there is a poly­nomial pnsxd and a nonnegative integer kn such that f sndsxd −pnsxdf sxdyx kn for x ± 0.] 92. Let f sxd −H| x| x

1 if x ± 0 if x −0 (a) Show that f is continuous at 0. (b) Investigate graphically whether f is differentiable at 0 by zooming in several times toward the point s0, 1d on the graph of f. (c) Show that f is not differentiable at 0. How can you reconcile this fact with the appearance of the graphs in part (b)? ; 89. Find functions f and t where lim x l 0 f sxd −lim x l 0 tsxd −` and

(a) lim x l 0 f sxd tsxd −7 | (b) lim | x l 0 f f sxd 2 tsxdg −7 90. For what values of a and b is the following equation true?

lim x l 0 S sin 2x x 3 1 a 1 b x 2D −0 91. Let f sxd −H e21yx 2 0 if x ± 0 if x −0

(a) Use the definition of derivative to compute f 9s0d.

ital’s Rule was first published in 1696 in the Marquis de l’Hospital’s calculus textnalyse des infiniment petits, but the rule was discovered in 1694 by the Swiss mathian John (Johann) Bernoulli. The explanation is that these two mathematicians had into a curious business arrangement whereby the Marquis de l’Hospital bought hts to Bernoulli’s mathematical discoveries. The details, including a translation of ital’s letter to Bernoulli pro­posing the arrangement, can be found in the book by 1]. te an essay on the historical and mathematical origins of l’Hospital’s Rule. Start by ng brief biographical details of both men (the dictionary edited by Gillispie [2] is a ource) and outline the business deal between them. Then give l’Hospital’s state­ment of , which is found in Struik’s source book [4] and more briefly in the book of Katz [3]. that l’Hospital and Bernoulli formulated the rule geometrically and gave the answer in f differentials. Compare their statement with the version of l’Hospital’s Rule given in 4.4 and show that the two statements are essentially the same.

ward W. Eves, Mathematical Circles: Volume 1 (Washington, D.C.: Mathematical sociation of America, 2003). First published 1969 as In Mathematical Circles (Vole 2: Quadrants III and IV) by Prindle Weber and Schmidt.

C. Gillispie, ed., Dictionary of Scientific Biography, 8 vols. (New York: Scribner, 1981). See the article on Johann Bernoulli by E. A. Fellmann and J. O. Fleckstein in Volume II and the article on the Marquis de l’Hospital by Abraham Robinson in Volume III.

3. Victor J. Katz, A History of Mathematics: An Introduction. 3rd ed. (New York: Pearson, 2018).

4. Dirk Jan Stuik, ed. A Source Book in Mathematics, 1200 –1800 (1969; repr., Princeton, NJ: Princeton University Press, 2016). The Internet is another source of information for this project. Click on History of Mathematics for a list of reliable websites. Thomas Fisher Rare Book Library WRITING PROJECT THE ORIGINS OF L’HOSPITAL’S RULE
