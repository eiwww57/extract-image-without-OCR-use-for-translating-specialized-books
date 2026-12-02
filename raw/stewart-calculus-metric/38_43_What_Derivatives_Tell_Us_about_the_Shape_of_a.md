# 4.3 What Derivatives Tell Us about the Shape of a Graph

15–18 Verify that the function satisfies the hypotheses of the Mean Value Theorem on the given interval. Then find all num­bers c that satisfy the conclusion of the Mean Value Theorem. 15. f sxd −2x 2 2 3x 1 1, f0, 2g 16. f sxd −x 3 2 3x 1 2, f22, 2g 17. f sxd −ln x, f1, 4g 18. f sxd −1yx, f1, 3g

19–20 Find the number c that satisfies the conclusion of the Mean Value Theorem on the given interval. Graph the function, the secant line through the endpoints, and the tangent line at sc, f scdd. Are the secant line and the tangent line parallel? 19. f sxd −sx , f0, 4g 20. f sxd −e2x, f0, 2g

21. Let f sxd −sx 2 3d22. Show that there is no value of c in s1, 4d such that f s4d 2 f s1d −f 9scds4 2 1d. Why does this not contradict the Mean Value Theorem? 22. Let f sxd −2 2 | 2x 2 1|. Show that there is no value of c such that f s3d 2 f s0d −f 9scds3 2 0d. Why does this not contradict the Mean Value Theorem?

23–24 Show that the equation has exactly one real solution. 23. 2x 1 cos x −0 24. x 3 1 e x −0

25. Show that the equation x 3 2 15x 1 c −0 has at most one solution in the interval f22, 2g. 26. Show that the equation x 4 1 4x 1 c −0 has at most two real solutions. 27. (a) Show that a polynomial of degree 3 has at most three real zeros. (b) Show that a polynomial of degree n has at most n real zeros. 28. (a) Suppose that f is differentiable on R and has two zeros. Show that f 9 has at least one zero. (b) Suppose f is twice differentiable on R and has three zeros. Show that f 0 has at least one real zero. (c) Can you generalize parts (a) and (b)? 29. If f s1d −10 and f 9sxd > 2 for 1 < x < 4, how small can f s4d possibly be? ; 30. Suppose that 3 < f 9sxd < 5 for all values of x. Show that 18 < f s8d 2 f s2d < 30. 31. Does there exist a function f such that f s0d −21, f s2d −4, and f 9sxd < 2 for all x ? 32. Suppose that f and t are continuous on fa, bg and differenti­able on sa, bd. Suppose also that f sad −tsad and f 9sxd , t9sxd for a , x , b. Prove that f sbd , tsbd. [Hint: Apply the Mean Value Theorem to the function h −f 2 t.] 33. Show that sin x , x if 0 , x , 2. 34. Suppose f is an odd function and is differentiable everywhere. Prove that for every positive number b, there exists a number c in s2b, bd such that f 9scd −f sbdyb. 35. Use the Mean Value Theorem to prove the inequality | sin a 2 sin b| < | a 2 b| for all a and b 36. If f 9sxd −c (c a constant) for all x, use Corollary 7 to show that f sxd −cx 1 d for some constant d. 37. Let f sxd −1yx and

tsxd − 1 x if x . 0 1 1 1 x if x , 0

Show that f 9sxd −t9sxd for all x in their domains. Can we conclude from Corollary 7 that f 2 t is constant? 38–39 Use the method of Example 6 to prove the identity. 38. arctan x 1 arctanS 1 xD − 2 , x . 0 39. 2 sin21x −cos21s1 2 2x 2d, x > 0

40. At 2:00 pm a car’s speedometer reads 50 kmyh. At 2:10 pm it reads 65 kmyh. Show that at some time between 2:00 and 2:10 the acceleration is exactly 90 kmyh2. 41. Two runners start a race at the same time and finish in a tie. Prove that at some time during the race they have the same speed. [Hint: Consider f std −tstd 2 hstd, where t and h are the position functions of the two runners.] 42. Fixed Points A number a is called a fixed point of a function f if f sad −a. Prove that if f 9sxd ± 1 for all real numbers x, then f has at most one fixed point.

What Derivatives Tell Us about the Shape of a Graph

Many of the applications of calculus depend on our ability to deduce facts about a function f from information concerning its derivatives. Because f9sxd represents the slope of the curve y −fsxd at the point sx, fsxdd, it tells us the direction in which the curve 4.3

proceeds at each point. So it is reasonable to expect that information about f9sxd will provide us with information about fsxd.

■ What Does f9 Say about f ? To see how the derivative of f can tell us where a function is increasing or decreasing, look at Figure 1. (Increasing functions and decreasing functions were defined in Section 1.1.) Between A and ­B and between C and D, the tangent lines have positive slope and so f9sxd . 0. Between B and C, the tangent lines have negative slope and so f9sxd , 0. Thus it appears that f increases when f9sxd is positive and decreases when f9sxd is negative. To prove that this is always the case, we use the Mean Value Theorem.

Increasing/Decreasing Test (a) If f9sxd . 0 on an interval, then f is increasing on that interval. (b) If f9sxd , 0 on an interval, then f is decreasing on that interval. Notation Let’s abbreviate the name of this test to the I/D Test.

PROOF (a) Let x1 and x2 be any two numbers in the interval with x1 , x2. According to the definition of an increasing function (Section 1.1), we have to show that fsx1d , fsx2d. Because we are given that f9sxd . 0, we know that f is differentiable on fx1, x2g. So, by the Mean Value Theorem, there is a number c between x1 and x2 such that

1 fsx2d 2 fsx1d −f9scdsx2 2 x1d

Now f9scd . 0 by assumption and x2 2 x1 . 0 because x1 , x2. Thus the right side of Equation 1 is positive, and so

fsx2d 2 fsx1d . 0 or fsx1d , fsx2d

This shows that f is increasing. Part (b) is proved similarly. ■

EXAMPLE 1 Find where the function fsxd −3x 4 2 4x 3 2 12x 2 1 5 is increasing and where it is decreasing.

SOLUTION We start by differentiating f:

f9sxd −12x 3 2 12x 2 2 24x −12xsx 2 2dsx 1 1d

To use the IyD Test we have to know where f9sxd . 0 and where f9sxd , 0. To solve these inequalities we first find where f 9sxd −0, namely at x −0, 2, and 21. These are the critical numbers of f , and they divide the domain into four intervals (see the number line in Figure 2). Within each interval, f9sxd must be always positive or always negative. (See Examples 3 and 4 in Appendix A.) We can determine which is the case for each interval from the signs of the three factors of f9sxd, namely, 12x, x 2 2, and x 1 1, as shown in the following chart. A plus sign indicates that the given expression is positive, and a minus sign indicates that it is negative. The last column of the chart gives the conclusion based on the IyD Test. For instance, D

A B

C y

0 x

FIGURE 1

_1 | 0 | 2 | x

FIGURE 2

f9sxd , 0 for 0 , x , 2, so f is decreasing on (0, 2). (It would also be true to say that f is decreasing on the closed interval f0, 2g.)

Interval | 12x | x 2 2 | x 1 1 | f 9sxd | f

x , 21 | 2 | 2 | 2 | 2 | decreasing on s2`, 21d 21 , x , 0 | 2 | 2 | 1 | 1 | increasing on s21, 0d 0 , x , 2 | 1 | 2 | 1 | 2 | decreasing on s0, 2d x . 2 | 1 | 1 | 1 | 1 | increasing on s2, `d

The graph of f shown in Figure 3 confirms the information in the chart. n

■The First Derivative Test Recall from Section 4.1 that if f has a local maximum or minimum at c, then c must be a critical number of f (by Fermat’s Theorem), but not every critical number gives rise to a maximum or a minimum. We therefore need a test that will tell us whether or not f has a local maximum or minimum at a critical number. You can see from Figure 3 that for the function f in Example 1, fs0d −5 is a local maximum value of f because f increases on s21, 0d and decreases on s0, 2d. Or, in terms of derivatives, f9sxd . 0 for 21 , x , 0 and f9sxd , 0 for 0 , x , 2. In other words, the sign of f9sxd changes from positive to negative at 0. This observation is the basis of the following test.

The First Derivative Test Suppose that c is a critical number of a continuous function f. (a) If f9 changes from positive to negative at c, then f has a local maximum at c. (b) If f9 changes from negative to positive at c, then f has a local minimum at c. (c) If f9 is positive to the left and right of c, or negative to the left and right of c, then f has no local maximum or minimum at c.

The First Derivative Test is a consequence of the IyD Test. In part (a), for instance, because the sign of f9sxd changes from positive to negative at c, f is increasing to the left of c and decreasing to the right of c. It follows that f has a local maximum at c. It is easy to remember the First Derivative Test by visualizing diagrams such as those in Figure 4.

(d) No maximum or minimum at c 0 | c | x y fª(x)<0 fª(x)<0

(c) No maximum or minimum at c 0 | c | x y

fª(x)>0 fª(x)>0

(b) Local minimum at c 0 | c | x y

fª(x)<0 fª(x)>0

(a) Local maximum at c 0 x y

c fª(x)>0 fª(x)<0

FIGURE 4 EXAMPLE 2 Find the local minimum and maximum values of the function f in Example 1. 20

_30 _2 3

FIGURE 3

SOLUTION From the chart in the solution to Example 1 we see that f9sxd changes from negative to positive at 21, so fs21d −0 is a local minimum value by the First Derivative Test. Similarly, f9 changes from negative to positive at 2, so fs2d −227 is also a local minimum value. As noted previously, fs0d −5 is a local maximum value because f9sxd changes from positive to negative at 0. n

EXAMPLE 3 Find the local maximum and minimum values of the function tsxd −x 1 2 sin x 0 < x < 2 SOLUTION As in Example 1, we start by finding the critical numbers. The derivative is: t9sxd −1 1 2 cos x so t9sxd −0 when cos x −21 2. The solutions of this equation are 2y3 and 4y3. Because t is differentiable everywhere, the only critical numbers are 2y3 and 4y3. We split the domain into intervals according to the critical numbers. Within each interval, t9sxd is either always positive or always negative and so we analyze t in the following chart.

Interval | t9sxd −1 1 2 cos x | t

0 , x , 2y3 | 1 | increasing on s0, 2y3d 2y3 , x , 4y3 2 decreasing on s2y3, 4y3d 4y3 , x , 2 | 1 | increasing on s4y3, 2d

Because t9sxd changes from positive to negative at 2y3, the First Derivative Test tells us that there is a local maximum at 2y3 and the local maximum value is ts2y3d −2 | 3 1 2 sin 2 | 3 −2 3 1 2S s3 2 D −2 3 1 s3 < 3.83

Likewise, t9sxd changes from negative to positive at 4y3 and so ts4y3d −4 | 3 1 2 sin 4 | 3 −4 3 1 2S2 s3 2 D −4 3 2 s3 < 2.46

is a local minimum value. The graph of t in Figure 5 supports our conclusion. n

■ What Does f99 Say about f ? Figure 6 shows the graphs of two increasing functions on sa, bd. Both graphs join point A to point B but they look different because they bend in different directions. How can we dis­tinguish between these two types of behavior?

a f

A B

x y

0 a g

A B

x y

0 (a) (b) b b The 1 signs in the chart come from the fact that t9sxd . 0 when cos x . 21 2 . From the graph of y −cos x, this is true in the indicated intervals. Alternatively, we can choose a test value within each interval and check the sign of t9sxd using that value.

6

0 2π 2π 3 4π 3 FIGURE 5  tsxd −x 1 2 sin x

FIGURE 6 

In Figure 7 tangents to these curves have been drawn at several points. In part (a) the curve lies above the tangents and f is called concave upward on sa, bd. In part (b) the curve lies below the tangents and t is called concave downward on sa, bd.

f

A B

x y

0

(a) Concave upward a b g

A B

x y

0

(b) Concave downward a b

Notation We use the abbreviation CU for concave upward and CD for concave downward.

Figure 8 shows the graph of a function that is concave upward (CU) on the intervals sb, cd, sd, ed, and se, pd and concave downward (CD) on the intervals sa, bd, sc, dd, and sp, qd.

a | b | c | d | e | p | q B C D P

x y

0 CD | CU | CD | CU | CU | CD

Let’s see how the second derivative helps determine the intervals of concavity. Look­ ing at Figure 7(a), you can see that, going from left to right, the slope of the tangent increas­es. This means that the derivative f9 is an increasing function and therefore its derivative f 0 is positive. Likewise, in Figure 7(b) the slope of the tangent decreases from left to right, so f9 decreases and therefore f 0 is negative. This reasoning can be reversed and suggests that the following theorem is true. A proof is given in Appendix F with the help of the Mean Value Theorem.

Concavity Test (a) If f 0sxd . 0 on an interval I, then the graph of f is concave upward on I. (b) If f 0sxd , 0 on an interval I, then the graph of f is concave downward on I. FIGURE 7

FIGURE 8 Definition If the graph of f lies above all of its tangents on an interval I, then f is called concave upward on I. If the graph of f lies below all of its tangents on I, then f is called concave downward on I.

EXAMPLE 4 Figure 9 shows a population graph for honeybees raised in an apiary. How does the rate of population growth change over time? When is this rate highest? Over what intervals is P concave upward or concave downward?

t P

3 20

0 Time (in weeks) 6 | 9 | 12 | 15 40 60 80

Number of bees (in thousands)

18

SOLUTION By looking at the slope of the curve as t increases, we see that the rate of growth of the population is initially very small, then gets larger until it reaches a maximum at about t −12 weeks, and decreases as the population begins to level off. As the population approaches its maximum value of about 75,000 (called the carrying capacity), the rate of growth, P9std, approaches 0. The curve appears to be concave upward on (0, 12) and concave downward on (12, 18). n

In Example 4, the population curve changed from concave upward to concave downward at approximately the point (12, 38,000). This point is called an inflection point of the curve. The significance of this point is that the rate of population increase has its maximum value there. In general, an inflection point is a point where a curve changes its direction of concavity.

For instance, in Figure 8, B, C, D, and P are the points of inflection. Notice that if a curve has a tangent at a point of inflection, then the curve crosses its tangent there. In view of the Concavity Test, there is a point of inflection at any point where the function is continuous and the second derivative changes sign.

EXAMPLE 5 Sketch a possible graph of a function f that satisfies the following conditions: sid f9sxd . 0 on s2`, 1d, f9sxd , 0 on s1, `d siid f 0sxd . 0 on s2`, 22d and s2, `d, f 0sxd , 0 on s22, 2d siiid lim x l 2` fsxd −22, lim x l ` fsxd −0 SOLUTION Condition (i) tells us that f is increasing on s2`, 1d and decreasing on s1, `d. Condition (ii) says that f is concave upward on s2`, 22d and s2, `d, and concave downward on s22, 2d. From condition (iii) we know that the graph of f has two horizontal asymptotes: y −22 (to the left) and y −0 (to the right). FIGURE 9

Definition A point P on a curve y −fsxd is called an inflection point if f is continuous there and the curve changes from concave upward to concave downwardor from concave downward to concave upward at P.

We first draw the horizontal asymptote y −22 as a dashed line (see Figure 10). We then draw the graph of f approaching this asymptote at the far left, increasing to its maximum point at x −1, and decreasing toward the x-axis at the far right. We also make sure that the graph has inflection points when x −22 and 2. Notice that we made the curve bend upward for x , 22 and x . 2, and bend downward when x is between 22 and 2. n

■ The Second Derivative Test Another application of the second derivative is the following test for identifying local maximum and minimum values. It is a consequence of the Concavity Test, and it serves as an alternative to the First Derivative Test.

The Second Derivative Test Suppose f 0 is continuous near c. (a) If f9scd −0 and f 0scd . 0, then f has a local minimum at c. (b) If f9scd −0 and f 0scd , 0, then f has a local maximum at c.

For instance, part (a) is true because f 0sxd . 0 near c and so f is concave upward near c. This means that the graph of f lies above its horizontal tangent at c and so f has a local minimum at c. (See Figure 11.)

NOTE The Second Derivative Test is inconclusive when f 0scd −0. In other words, at such a point there might be a maximum, there might be a minimum, or there might be neither. This test also fails when f 0scd does not exist. In such cases the First Derivative Test must be used. In fact, even when both tests apply, the First Derivative Test is often the easier one to use.

EXAMPLE 6 Discuss the curve y −x 4 2 4x 3 with respect to concavity, points of inflection, and local maxima and minima. SOLUTION If fsxd −x 4 2 4x 3, then

f9sxd −4x 3 2 12x 2 −4x 2sx 2 3d f 0sxd −12x 2 2 24x −12xsx 2 2d

To find the critical numbers we set f9sxd −0 and obtain x −0 and x −3. (Note that f9 is a polynomial and hence defined everywhere.) To use the Second Derivative Test we evaluate f 0 at these critical numbers:

f 0s0d −0 f 0s3d −36 . 0

Since f9s3d −0 and f 0s3d . 0, the Second Derivative Test tells us that fs3d −227 is a local minimum. Because f 0s0d −0, the Second Derivative Test gives no information about the critical number 0. But since f9sxd , 0 for x , 0 and also for 0 , x , 3, the First Derivative Test tells us that f does not have a local maximum or minimum at 0. x

y=_2 _2 | 0 | 1 | 2 y

FIGURE 10 

fª(c)=0

c P

x y

0 f

FIGURE 11 f 99scd . 0, f is concave upward

Since f 0sxd −0 when x −0 or 2, we divide the real line into intervals with these numbers as endpoints and complete the following chart.

Interval | f 99sxd −12xsx 2 2d | Concavity

s2`, 0d | 1 | upward s0, 2d | 2 | downward s2, `d | 1 | upward

The point s0, 0d is an inflection point because the curve changes from concave upward to concave downward there. Also s2, 216d is an inflection point because the curve changes from concave downward to concave upward there. The graph of y −x 4 2 4x 3 in Figure 12 supports our conclusions. n

■ Curve Sketching We now use the information we obtain from the first and second derivatives to sketch the graph of a function.

EXAMPLE 7 Sketch the graph of the function fsxd −x 2y3s6 2 xd1y3. SOLUTION First note that the domain of f is R. Calculation of the first two derivatives gives

f9sxd − 4 2 x x 1y3s6 2 xd2y3 f 0sxd − 28 x 4y3s6 2 xd5y3

Since f9sxd −0 when x −4 and f9sxd does not exist when x −0 or x −6, the critical numbers are 0, 4, and 6.

Interval | 4 2 x | x1y3 | s6 2 xd2y3 | f 9sxd | f

x , 0 | 1 | 2 | 1 | 2 | decreasing on s2`, 0d 0 , x , 4 | 1 | 1 | 1 | 1 | increasing on s0, 4d 4 , x , 6 | 2 | 1 | 1 | 2 | decreasing on s4, 6d x . 6 | 2 | 1 | 1 | 2 | decreasing on s6, `d

To find the local extreme values we use the First Derivative Test. Since f9 changes from negative to positive at 0, fs0d −0 is a local minimum. Since f9 changes from posi­- tive to negative at 4, fs4d −25y3 is a local maximum. The sign of f9 does not change at 6, so there is no minimum or maximum there. (The Second Derivative Test could be used at 4 but not at 0 or 6 because f 0 does not exist at either of these numbers.) Looking at the expression for f 0sxd and noting that x 4y3 > 0 for all x, we have f 0sxd , 0 for x , 0 and for 0 , x , 6 and f 0sxd . 0 for x . 6. So f is concave downward on s2`, 0d and s0, 6d and concave upward on s6, `d, and the only inflection point is s6, 0d. Using all of the information we gathered about f from its first and 15

_30 _2 5

FIGURE 12 y −x 4 2 4x 3

Use the differentiation rules to check these calculations.

second derivatives, we sketch the graph in Figure 13. Note that the curve has vertical tangents at s0, 0d and s6, 0d because | f9sxd| l ` as x l 0 and as x l 6.

5 0 2 3 4

1 | 2 | 3 | 4 | 7 (4, 2%?#)

y=x@?#(6-x)!?# y

x

n

EXAMPLE 8 Use the first and second derivatives of fsxd −e 1yx, together with asymptotes, to sketch its graph. SOLUTION Notice that the domain of f is hx | x ± 0j, so we check for vertical asymptotes by computing the left and right limits as x l 0. As x l 01, we know that t −1yx l `, so

lim x l 01e 1yx −lim t l ` e t −`

and this shows that x −0 is a vertical asymptote. As x l 02, we have t −1yx l 2`, so

lim x l 02e 1yx −lim t l2`e t −0

As x l 6`, we have 1yx l 0 and so

lim x l 6`e 1yx −e 0 −1

This shows that y −1 is a horizontal asymptote (to both the left and right). Now let’s compute the derivative. The Chain Rule gives

f9sxd −2 e 1yx x 2 Since e 1yx . 0 and x 2 . 0 for all x ± 0, we have f9sxd , 0 for all x ± 0. Thus f is decreasing on s2`, 0d and on s0, `d. There is no critical number, so the function has no local maximum or minimum. The second derivative is

f 0sxd −2 x 2e 1yxs21yx 2d 2 e 1yxs2xd x 4 −e 1yxs2x 1 1d x 4 Since e 1yx . 0 and x 4 . 0, we have f 0sxd . 0 when x . 21 2 sx ± 0d and f 0sxd , 0 when x , 21 2. So the curve is concave downward on (2`, 21 2) and concave upward on (21 2, 0) and on s0, `d. There is one inflection point: (21 2, e22). To sketch the graph of f we first draw the horizontal asymptote y −1 (as a dashed line), together with the parts of the curve near the asymptotes in a preliminary sketch [Figure 14(a)]. These parts reflect the information concerning limits and the fact that f is decreasing on both s2`, 0d and s0, `d. Notice that we have indicated that fsxd l 0 as x l 02 even though fs0d does not exist. In Figure 14(b) we finish the Try reproducing the graph in Fig­ure 13 with a graphing calculator or computer. Some machines produce the complete graph, some produce only the portion to the right of the y-axis, and some produce only the portion between x −0 and x −6. For an explanation, see Example 7 in Graphing Calculators and Computers at www.StewartCalculus.com.

FIGURE 13

4.3 Exercises

1–2 Use the given graph of f to find the following. (a) The open intervals on which f is increasing. (b) The open intervals on which f is decreasing. (c) The open intervals on which f is concave upward. (d) The open intervals on which f is concave downward. (e) The coordinates of the points of inflection. 1. y

0 x 1 1 2. y

0 x 1 1

3. Suppose you are given a formula for a function f. (a) How do you determine where f is increasing or decreasing? (b) How do you determine where the graph of f is concave upward or concave downward? (c) How do you locate inflection points? 4. (a) State the First Derivative Test. (b) State the Second Derivative Test. Under what circum­ stances is it inconclusive? What do you do if it fails? 5–6 The graph of the derivative f 9 of a function f is shown. (a) On what intervals is f increasing? Decreasing? (b) At what values of x does f have a local maximum? Local minimum? 5.

2 | 4 | 6 x y

0 y=fª(x) 6.

2 | 4 | 6 x y

0 y=fª(x)

7. In each part state the x-coordinates of the inflection points of f. Give reasons for your answers. (a) The curve is the graph of f. (b) The curve is the graph of f 9. (c) The curve is the graph of f 0.

2 y

0 | 4 | 6 | 8 | x

8. The graph of the first derivative f 9 of a function f is shown. (a) On what intervals is f increasing? Explain. (b) At what values of x does f have a local maximum or minimum? Explain. (c) On what intervals is f concave upward or concave down­ward? Explain. (d) What are the x-coordinates of the inflection points of f ? Why?

0 y

2 | 4 | 6 | 8 | x y=fª(x) sketch by incorporating the information concerning concavity and the inflection point. In Figure 14(c) we check our work with a computer.

(a) Preliminary sketch | (b) Finished sketch | (c) Computer conﬁrmation 4

_1 _3 3 x 0 y

y=1 y=‰

inﬂection point

x 0 y

y=1

FIGURE 14  n

9–16 Find the intervals on which f is increasing or decreasing, and find the local maximum and minimum values of f. 9. f sxd −2x 3 2 15x 2 1 24x 2 5 10. f sxd −x 3 2 6x 2 2 135x 11. f sxd −6x 4 2 16x 3 1 1 12. f sxd −x 2y3sx 2 3d 13. f sxd −x 2 2 24 x 2 5 14. f sxd −x 1 4 x 2 15. f sxd −sin x 1 cos x, 0 < x < 2 16. f sxd −x 4e2x

17–22 Find the intervals on which f is concave upward or concave downward, and find the inflection points of f. 17. f sxd −x 3 2 3x 2 2 9x 1 4 18. f sxd −2x 3 2 9x 2 1 12x 2 3 19. f sxd −sin2x 2 cos 2x, 0 < x < 20. f sxd −lns2 1 sin xd, 0 < x < 2 21. f sxd −lnsx 2 1 5d 22. f sxd − e x e x 1 2

23–28 (a) Find the intervals on which f is increasing or decreasing. (b) Find the local maximum and minimum values of f. (c) Find the intervals of concavity and the inflection points.

23. f sxd −x4 2 2x2 1 3 24. f sxd − x x 2 1 1 25. f sxd −x 2 2 x 2 ln x 26. f sxd −x 2 ln x 27. f sxd −xe 2x 28. f sxd −cos2x 2 2 sin x, 0 < x < 2

29–30 Find the local maximum and minimum values of f using both the First and Second Derivative Tests. Which method do you prefer? 29. f sxd −1 1 3x 2 2 2x 3 30. f sxd − x 2 x 2 1

31. Suppose the derivative of a function f is f 9sxd −sx 2 4d2sx 1 3d7sx 2 5d8 On what interval(s) is f increasing? 32. (a) Find the critical numbers of f sxd −x 4sx 2 1d3. (b) What does the Second Derivative Test tell you about the behavior of f at these critical numbers? (c) What does the First Derivative Test tell you? 33. Suppose f 0 is continuous on s2`, `d. (a) If f 9s2d −0 and f 0s2d −25, what can you say about f ? (b) If f 9s6d −0 and f 0s6d −0, what can you say about f ? 34–41 Sketch the graph of a function that satisfies all of the given conditions. 34. (a) f9sxd , 0 and f 0sxd , 0 for all x (b) f9sxd . 0 and f 0sxd . 0 for all x 35. (a) f9sxd . 0 and f 0sxd , 0 for all x (b) f9sxd , 0 and f 0sxd . 0 for all x 36. Vertical asymptote x −0, f 9sxd . 0 if x , 22, f 9sxd , 0 if x . 22 sx ± 0d, f 0sxd , 0 if x , 0, f 0sxd . 0 if x . 0 37. f 9s0d −f 9s2d −f 9s4d −0, f 9sxd . 0 if x , 0 or 2 , x , 4, f 9sxd , 0 if 0 , x , 2 or x . 4, f 0sxd . 0 if 1 , x , 3, f 0sxd , 0 if x , 1 or x . 3 38. f 9sxd . 0 for all x ± 1, vertical asymptote x −1, f 99sxd . 0 if x , 1 or x . 3, f 99sxd , 0 if 1 , x , 3 39. f 9s5d −0, f 9sxd , 0 when x , 5, f 9sxd . 0 when x . 5, f 99s2d −0, f 99s8d −0, f 99sxd , 0 when x , 2 or x . 8, f 99sxd . 0 for 2 , x , 8, lim xl` fsxd −3, lim xl 2` f sxd −3 40. f 9s0d −f 9s4d −0, f 9sxd −1 if x , 21, f 9sxd . 0 if 0 , x , 2, f 9sxd , 0 if 21 , x , 0 or 2 , x , 4 or x . 4, x l22 f9sxd −`, lim | lim | x l21 f9sxd −2`, f 99sxd . 0 if 21 , x , 2 or 2 , x , 4, f 0sxd , 0 if x . 4 41. f 9sxd . 0 if x ± 2, f 99sxd . 0 if x , 2, f 99sxd , 0 if x . 2, f has inflection point s2, 5d, xl` f sxd −8, lim | lim | xl 2` f sxd −0

42. The graph of a function y −f sxd is shown. At which point(s) are the following true? (a) dy dx and d 2y dx 2 are both positive. (b) dy dx and d 2y dx 2 are both negative. (c) dy dx is negative but d 2y dx 2 is positive.

0 y

x A B C D E

61. f sxd −e22yx 62. f sxd − e x 1 2 e x

63. f sxd −e2x 2 | 64. f sxd −x 2 1 | 6x 2 2 2 | 3 ln x

65. f sxd −lns1 2 ln xd 66. f sxd −earctan x

67–68 Use the methods of this section to sketch several members of the given family of curves. What do the members have in common? How do they differ from each other? 67. f sxd −x 4 2 cx, c . 0 68. f sxd −x 3 2 3c 2x 1 2c 3, c . 0

69–70 (a) Use a graph of f to estimate the maximum and minimum values. Then find the exact values. (b) Estimate the value of x at which f increases most rapidly. Then find the exact value.

69. f sxd − x 1 1 sx 2 1 1 70. f sxd −x 2e2x

71–72 (a) Use a graph of f to give a rough estimate of the intervals of concavity and the coordinates of the points of inflection. (b) Use a graph of f 0 to give better estimates. 71. f sxd −sin 2x 1 sin 4x, 0 < x < 72. f sxd −sx 2 1d2sx 1 1d3

73–74 Estimate the intervals of concavity to one decimal place by using a computer algebra system to compute and graph f 0. 73. f sxd −x 4 1 x 3 1 1 sx 2 1 x 1 1 74. f sxd −x 2 tan21x 1 1 x 3

75. A graph of a population of yeast cells in a new laboratory culture as a function of time is shown.

2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 0 Time (in hours) Number of yeast cells

100 200 300 400 500 600 700

(a) Describe how the rate of population increase varies. (b) When is this rate highest? (c) On what intervals is the population function concave upward or downward? (d) Estimate the coordinates of the inflection point. ;

; 43–44 The graph of the derivative f 9 of a continuous function f is shown. (a) On what intervals is f increasing? Decreasing? (b) At what values of x does f have a local maximum? Local minimum? (c) On what intervals is f concave upward? Concave downward? (d) State the x-coordinate(s) of the point(s) of inflection. (e) Assuming that f s0d −0, sketch a graph of f. 43.

2 | 4 | 6 | 8 y

x 0 _2 2 y=fª(x)

44.

2 | 4 | 6 | 8 2

0 _2 y=fª(x) y

x

45–58 (a) Find the intervals of increase or decrease. (b) Find the local maximum and minimum values. (c) Find the intervals of concavity and the inflection points. (d) Use the information from parts (a) – (c) to sketch the graph. You may want to check your work with a graphing calculator or computer. 45. f sxd −x 3 2 3x 2 1 4 46. f sxd −36x 1 3x 2 2 2x 3 47. f sxd −1 2 x 4 2 4x 2 1 3 48. tsxd −200 1 8x 3 1 x 4 49. tstd −3t 4 2 8t 3 1 12 50. hsxd −5x 3 2 3x 5 51. f szd −z7 2 112z 2 52. f sxd −sx 2 2 4d3 53. Fsxd −xs6 2 x 54. ­Gsxd −5x 2y3 2 2x 5y3

55. Csxd −x1y3sx 1 4d 56. f sxd −lnsx 2 1 9d

57. f s d −2 cos 1 cos2 , 0 < < 2

58. Ssxd −x 2 sin x, 0 < x < 4

59–66 (a) Find the vertical and horizontal asymptotes. (b) Find the intervals of increase or decrease. (c) Find the local maximum and minimum values. (d) Find the intervals of concavity and the inflection points. (e) Use the information from parts (a) – (d) to sketch the graph of f. 59. f sxd −1 1 1 x 2 1 x 2 60. f sxd −x 2 2 4 x 2 1 4

76. In an episode of The Simpsons television show, Homer reads from a newspaper and announces “Here’s good news! According to this eye-catching article, SAT scores are declining at a slower rate.” Interpret Homer’s statement in terms of a function and its first and second derivatives. 77. The president announces that the national deficit is increasing, but at a decreasing rate. Interpret this statement in terms of a function and its first and second derivatives. 78. Let f std be the temperature at time t where you live and suppose that at time t −3 you feel uncomfortably hot. How do you feel about the given data in each case? (a) f 9s3d −2, f 0s3d −4 (b) f 9s3d −2, f 0s3d −24 (c) f 9s3d −22, f 0s3d −4 (d) f 9s3d −22, f 0s3d −24 79. Let Kstd be a measure of the knowledge you gain by studying for a test for t hours. Which do you think is larger, Ks8d 2 Ks7d or Ks3d 2 Ks2d? Is the graph of K concave upward or concave downward? Why? 80. Coffee is being poured into the mug shown in the figure at a constant rate (measured in volume per unit time). Sketch a rough graph of the depth of the coffee in the mug as a function of time. Account for the shape of the graph in terms of concavity. What is the significance of the inflection point?

81. A drug response curve describes the level of medication in the bloodstream after a drug is administered. A surge function Sstd −At pe2kt is often used to model the response curve, reflecting an initial surge in the drug level and then a more gradual decline. If, for a particular drug, A −0.01, p −4, k −0.07, and t is measured in minutes, estimate the times corresponding to the inflection points and explain their significance. Then graph the drug response curve. 82. Normal Density Functions The family of bell-shaped curves

y − 1 s2 e2sx2 d2ys2 2d occurs in probability and statistics, where it is called the normal density function. The constant is called the mean and the positive constant  is called the standard deviation. For simplicity, let’s scale the function so as to remove the factor 1y(s2 ) and let’s analyze the special case where −0. So we study the function f sxd −e2x 2ys2 2d (a) Find the asymptote, maximum value, and inflection points of f. ; (b) What role does  play in the shape of the curve? (c) Illustrate by graphing four members of this family on the same screen. 83. Find a cubic function f sxd −ax 3 1 bx 2 1 cx 1 d that has a local maximum value of 3 at x −22 and a local minimum value of 0 at x −1.

84. For what values of the numbers a and b does the function f sxd −axe bx2 have the maximum value f s2d −1? 85. Show that the curve y −s1 1 xdys1 1 x 2d has three points of inflection and they all lie on one straight line.

86. Show that the curves y −e2x and y −2e2x touch the curve y −e2x sin x at its inflection points.

87. Show that the inflection points of the curve y −x sin x lie on the curve y 2sx 2 1 4d −4x 2.

88–90 Assume that all of the functions are twice differentiable and the second derivatives are never 0. 88. (a) If f and t are concave upward on an interval I, show that f 1 t is concave upward on I. (b) If f is positive and concave upward on I, show that the function tsxd −f f sxdg 2 is concave upward on I. 89. (a) If f and t are positive, increasing, concave upward functions on an interval I, show that the product function ft is concave upward on I. (b) Show that part (a) remains true if f and t are both decreasing. (c) Suppose f is increasing and t is decreasing. Show, by giving three examples, that ft may be concave upward, concave downward, or linear. Why doesn’t the argument in parts (a) and (b) work in this case? 90. Suppose f and t are both concave upward on s2`, `d. Under what condition on f will the composite function hsxd −f stsxdd be concave upward?

91. Show that a cubic function (a third-degree polynomial) always has exactly one point of inflection. If its graph has three x-intercepts x1, x2 , and x3 , show that the x-coordinate of the inflection point is sx1 1 x2 1 x3dy3.

92. For what values of c does the polynomial Psxd −x 4 1 cx 3 1 x 2 have two inflection points? One inflection point? None? Illustrate by graphing P for several values of c. How does the graph change as c decreases? 93. Prove that if sc, f scdd is a point of inflection of the graph of f and f 0 exists in an open interval that contains c, then f 0scd −0. [Hint: Apply the First Derivative Test and Fermat’s Theorem to the function t −f 9.] 94. Show that if f sxd −x 4, then f 0s0d −0, but s0, 0d is not an inflection point of the graph of f. ;

;
