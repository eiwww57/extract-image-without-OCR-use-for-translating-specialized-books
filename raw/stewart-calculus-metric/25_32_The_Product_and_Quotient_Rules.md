# 3.2 The Product and Quotient Rules

The Product and Quotient Rules

The formulas of this section enable us to differentiate new functions that are formed from old functions by using multiplication or division.

■ The Product Rule By analogy with the Sum and Difference Rules, we might be tempted to guess, as Leibniz did three centuries ago, that the derivative of a product is the product of the derivatives. We can see, however, that this guess is wrong by looking at a particular example. Let fsxd −x and tsxd −x 2. Then the Power Rule gives f9sxd −1 and t9sxd −2x. But s ftdsxd −x 3, so s ftd9sxd −3x 2. Thus s ftd9 ± f9t9. The correct formula was discovered by Leibniz (soon after his false start) and is called the Product Rule. Before stating the Product Rule, let’s see how we might discover it. We start by assuming that u −fsxd and v −tsxd are both positive differentiable functions. Then we can interpret the product uv as an area of a rectangle (see Figure 1). If x changes by an amount Dx, then the corresponding changes in u and v are Du −fsx 1 Dxd 2 fsxd Dv −tsx 1 Dxd 2 tsxd and the new value of the product, su 1 Dudsv 1 Dvd, can be interpreted as the area of the large rectangle in Figure 1 (provided that Du and Dv happen to be positive). The change in the area of the rectangle is 1 Dsuvd −su 1 Dudsv 1 Dvd 2 uv −u Dv 1 v Du 1 Du Dv −the sum of the three shaded areas If we divide by Dx, we get Dsuvd Dx −u Dv | Dx 1 v Du | Dx 1 Du Dv Dx If we now let Dx l 0, we get the derivative of uv :

d dx suvd − lim Dx l 0 Dsuvd Dx −lim Dx l 0 Su Dv Dx 1 v Du Dx 1 Du Dv DxD −u lim Dx l 0 Dv Dx 1 v lim Dx l 0 Du Dx 1S lim Dx l 0 DuDS lim Dx l 0 Dv DxD −u dv | dx 1 v du | dx 1 0 dv dx

2 d | dx suvd −u dv | dx 1 v du dx (Notice that Du l 0 as Dx l 0 since f is differentiable and therefore continuous.) Although we started by assuming (for the geometric interpretation) that all the quantities are positive, we notice that Equation 1 is always true. (The algebra is valid whether u, v, Du, and Dv are positive or negative.) So we have proved Equation 2, known as the Product Rule, for all differentiable functions u and v.

The Product Rule If f and t are both differentiable, then dx f fsxdtsxdg −fsxd d | d | dx ftsxdg 1 tsxd d dx f fsxdg In prime notation the Product Rule is written as s ftd9 −ft9 1 tf 9 3.2

u Î√ Î√

u√

u Îu Î√

√ Îu

Îu √

FIGURE 1 The geometry of the Product Rule

Recall that in Leibniz notation the definition of a derivative can be written as dy dx −lim Dx l 0 Dy Dx

In words, the Product Rule says that the derivative of a product of two functions is the first function times the derivative of the second function plus the second function times the derivative of the first function.

EXAMPLE 1 (a) If fsxd −xe x, find f 9sxd. (b) Find the nth derivative, f sndsxd. SOLUTION (a) By the Product Rule, we have

f9sxd −d dx sxe xd −x d dx se xd 1 e x d dx sxd −xe x 1 e x ∙ 1 −sx 1 1de x

(b) Using the Product Rule a second time, we get

f99sxd −d dx fsx 1 1de xg −sx 1 1d d dx se xd 1 e x d dx sx 1 1d −sx 1 1de x 1 e x 1 −sx 1 2de x Further applications of the Product Rule give

f999sxd −sx 1 3de x f s4dsxd −sx 1 4de x In fact, each successive differentiation adds another term e x, so

f sndsxd −sx 1 nde x ■

EXAMPLE 2 Differentiate the function fstd −st sa 1 btd. SOLUTION 1 Using the Product Rule, we have

f9std −st d dt sa 1 btd 1 sa 1 btd d dt (st ) −st b 1 sa 1 btd 1 2t 21y2 −bst 1 a 1 bt 2st −a 1 3bt 2st SOLUTION 2 If we first use the laws of exponents to rewrite fstd, then we can proceed directly without using the Product Rule.

fstd −ast 1 btst −at 1y2 1 bt 3y2

f9std −1 | 2at21y2 1 3 | 2bt 1y2

which is equivalent to the answer given in Solution 1. ■ 3

_1 _3 1.5 f fª Figure 2 shows the graphs of the function f of Example 1 and its deriva­ tive f 9. Notice that f 9sxd is positive when f is increasing and negative when f is decreasing.

FIGURE 2

In Example 2, a and b are constants. It is customary in mathematics to use letters near the beginning of the alphabet to represent constants and letters near the end of the alphabet to represent variables.

Example 2 shows that it is sometimes easier to simplify a product of functions before differentiating than to use the Product Rule. In Example 1, however, the Product Rule is the only possible method.

EXAMPLE 3 If fsxd −sx tsxd, where ts4d −2 and t9s4d −3, find f9s4d. SOLUTION Applying the Product Rule, we get

f9sxd −d | dx fsx tsxdg −sx d | dx ftsxdg 1 tsxd d | dx fsx g

−sx t9sxd 1 tsxd ∙ 1 2 x 21y2 −sx t9sxd 1 tsxd 2sx

So f9s4d −s4 t9s4d 1 ts4d 2s4 −2 ∙ 3 1 2 2 ∙ 2 −6.5 ■

■ The Quotient Rule We find a rule for differentiating the quotient of two differentiable functions u −fsxd and v −tsxd in much the same way that we found the Product Rule. If x, u, and v change by amounts Dx, Du, and Dv, then the corresponding change in the quotient uyv is DS u vD −u 1 Du v 1 Dv 2 u v −su 1 Dudv 2 usv 1 Dvd vsv 1 Dvd −vDu 2 u Dv vsv 1 Dvd

so d dxS u vD −lim D x l 0 Dsuyvd Dx −lim D x l 0 v Du Dx 2 u Dv Dx vsv 1 Dvd

As Dx l 0, Dv l 0 also, because v −tsxd is differentiable and therefore continuous. Thus, using the Limit Laws, we get

d dxS u vD − v lim D x l 0 Du Dx 2 u lim D x l 0 Dv Dx v lim D x l 0sv 1 Dvd − v du dx 2 u dv dx v2

The Quotient Rule If f and t are differentiable, then

d dx F fsxd tsxdG − | tsxd d | dx f fsxdg 2 fsxd d dx ftsxdg ftsxdg 2 In prime notation the Quotient Rule is written as S f tD 9 −tf 9 2 ft9 t2

In words, the Quotient Rule says that the derivative of a quotient is the denominator times the derivative of the numerator minus the numerator times the derivative of the denominator, all divided by the square of the denominator.

The Quotient Rule and the other differentiation formulas enable us to compute the derivative of any rational function, as the next example illustrates.

EXAMPLE 4 Let y −x 2 1 x 2 2 x 3 1 6 . Then

y9 − sx 3 1 6d d dx sx 2 1 x 2 2d 2 sx 2 1 x 2 2d d dx sx 3 1 6d sx 3 1 6d2 −sx 3 1 6ds2x 1 1d 2 sx 2 1 x 2 2ds3x 2d sx 3 1 6d2 −s2x 4 1 x 3 1 12x 1 6d 2 s3x 4 1 3x 3 2 6x 2d sx 3 1 6d2 −2x 4 2 2x 3 1 6x 2 1 12x 1 6 sx 3 1 6d2  ■

EXAMPLE 5 Find an equation of the tangent line to the curve y −e xys1 1 x 2d at the point (1, 1 2e). SOLUTION According to the Quotient Rule, we have

dy dx − s1 1 x 2d d dx se xd 2 e x d dx s1 1 x 2d s1 1 x 2d2 −s1 1 x2dex 2 exs2xd s1 1 x2d2 −exs1 2 2x 1 x2d s1 1 x2d2 −e xs1 2 xd2 s1 1 x 2d2 So the slope of the tangent line at (1, 1 2e) is

dy dx Z x−1 −0

This means that the tangent line at (1, 1 2e) is horizontal and its equation is y −1 2 e. (See Figure 4.) ■

NOTE Don’t use the Quotient Rule every time you see a quotient. Sometimes it’s easier to rewrite a quotient first to put it in a form that is simpler for the purpose of differentiation. For instance, although it is possible to differentiate the function Fsxd −3x 2 1 2sx x

using the Quotient Rule, it is much easier to perform the division first and write the function as Fsxd −3x 1 2x 21y2 before differentiating. Figure 3 shows the graphs of the function of Example 4 and its deriva­ tive. Notice that when y grows rapidly (near 2s 3 6 < 21.8), y9 is large. And when y grows slowly, y9 is near 0.

1.5

_1.5 _4 4 yª

y

FIGURE 3

2.5

0 _2 3.5 y= ´ 1+≈

y= e 1 2

FIGURE 4

3.2 Exercises We summarize the differentiation formulas we have learned so far as follows.

Table of Differentiation Formulas

d dx scd −0 d dx sx nd −nx n21 d dx se xd −e x

scf d9 −cf 9 | s f 1 td9 −f9 1 t9 | s f 2 td9 −f9 2 t9

s ftd9 −ft9 1 tf9 S f tD 9 −tf9 2 ft9 t2

1. Find the derivative of f sxd −s1 1 2x 2dsx 2 x 2d in two ways: by using the Product Rule and by performing the multiplication first. Do your answers agree? 2. Find the derivative of the function Fsxd −x 4 2 5x 3 1 sx x 2

in two ways: by using the Quotient Rule and by simplifying first. Show that your answers are equivalent. Which method do you prefer?

3–30 Differentiate. 3. y −s4x 2 1 3ds2x 1 5d 4. y −s10x 2 1 7x 2 2ds2 2 x 2d

5. y −x 3 e x 6. y −se x 1 2ds2e x 2 1d 7. f sxd −s3x 2 2 5xde x 8. tsxd −(x 1 2sx ) ex 9. y −x e x 10. y − e x 1 2 e x

11. tstd −3 2 2t 5t 1 1 12. Gsud −6u 4 2 5u u 1 1

13. f std − 5t t 3 2 t 2 1 14. Fsxd − 1 2x 3 2 6x 2 1 5

15. y −s 2 ss s 2 16. y − sx sx 1 1 17. Jsud −S 1 u 1 1 u2DSu 1 1 uD 18. hswd −sw 2 1 3wdsw21 2 w24d 19. Hsud −(u 2 su )(u 1 su ) 20. f szd −s1 2 e zdsz 1 e zd

21. Vstd −st 1 2e td st 22. Wstd −e ts1 1 te td

23. y −e p(p 1 psp ) 24. hsrd − ae r b 1 e r

25. f std − s 3 t t 2 3 26. y −sz 2 1 e zdsz

27. f sxd − x 2e x x 2 1 e x 28. Fstd − At Bt 2 1 Ct 3

29. f sxd − x x 1 c x 30. f sxd −ax 1 b cx 1 d

31–34 Find f 9sxd and f99sxd. 31. f sxd −x 2e x 32. f sxd −sx e x

33. f sxd − x x 2 2 1 34. fsxd − x 1 1 sx

35–36 Find an equation of the tangent line to the given curve at the specified point.

35. y − x 2 1 1 x, (1, 1 2) 36. y −1 1 x 1 1 e x, (0, 1 2)

37–38 Find equations of the tangent line and normal line to the given curve at the specified point.

37. y − 3x 1 1 5x 2, (1, 1 2) 38. y −x 1 xe x, s0, 0d

39. (a) The curve y −1ys1 1 x2d is called a witch of Maria Agnesi. Find an equation of the tangent line to this curve at the point (21, 1 2). (b) Illustrate part (a) by graphing the curve and the tangent line on the same screen. 40. (a) The curve y −xys1 1 x 2d is called a serpentine. Find an equation of the tangent line to this curve at the point s3, 0.3d. (b) Illustrate part (a) by graphing the curve and the tangent line on the same screen. 41. (a) If f sxd −sx 3 2 xde x, find f 9sxd. (b) Check to see that your answer to part (a) is reasonable by comparing the graphs of f and f 9. 42. (a) If f sxd −sx 2 2 1dysx 2 1 1d, find f 9sxd and f 99sxd. (b) Check to see that your answers to part (a) are reasonable by comparing the graphs of f, f 9, and f99. 43. If f sxd −x 2ys1 1 xd, find f 99s1d. 44. If tsxd −xye x, find t sndsxd. 45. Suppose that f s5d −1, f 9s5d −6, ts5d −23, and t9s5d −2. Find the following values. (a) s ftd9s5d | (b) s fytd9s5d | (c) styf d9s5d 46. Suppose that f s4d −2, ts4d −5, f 9s4d −6, and t9s4d −23. Find h9s4d. (a) hsxd −3f sxd 1 8tsxd (b) hsxd −f sxdtsxd (c) hsxd −f sxd tsxd (d) hsxd − tsxd f sxd 1 tsxd 47. If f sxd −e xtsxd, where ts0d −2 and t9s0d −5, find f 9s0d. 48. If hs2d −4 and h9s2d −23, find

d dx S hsxd x DZ x−2

49. If tsxd −xfsxd, where f s3d −4 and f 9s3d −22, find an equation of the tangent line to the graph of t at the point where x −3. 50. If f s2d −10 and f 9sxd −x 2fsxd for all x, find f 99s2d. 51. If f and t are the functions whose graphs are shown, let usxd −f sxdtsxd and vsxd −f sxdytsxd. (a) Find u9s1d. (b) Find v9s4d.

f

g

x y

0 1 1 ;

;

;

; 52. Let Psxd −FsxdGsxd and Qsxd −FsxdyGsxd, where F and G are the functions whose graphs are shown. (a) Find P9s2d. (b) Find Q9s7d.

F

G

x y

0 1 1

53. If t is a differentiable function, find an expression for the derivative of each of the following functions. (a) y −x tsxd (b) y − x tsxd (c) y −tsxd x 54. If f is a differentiable function, find an expression for the derivative of each of the following functions.

(a) y −x 2f sxd (b) y − f sxd x 2

(c) y − x 2 f sxd (d) y −1 1 x f sxd sx 55. How many tangent lines to the curve y −xysx 1 1) pass through the point s1, 2d? At which points do these tangent lines touch the curve? 56. Find equations of the tangent lines to the curve y −x 2 1 x 1 1

that are parallel to the line x 2 2y −2. 57. Find R9s0d, where

Rsxd − x 2 3x 3 1 5x 5 1 1 3x 3 1 6x 6 1 9x 9 Hint: Instead of finding R9sxd first, let f sxd be the numerator and tsxd be the denominator of Rsxd, and compute R9s0d from f s0d, f 9s0d, ts0d, and t9s0d. 58. Use the method of Exercise 57 to compute Q9s0d, where Qsxd −1 1 x 1 x 2 1 xe x 1 2 x 1 x 2 2 xe x

59. In this exercise we estimate the rate at which the total personal income is rising in Boulder, Colorado. In 2015, the population of this city was 107,350 and the population was increasing by roughly 1960 people per year. The average annual income was $60,220 per capita, and this average
