# 4.6 Graphing with Calculus and Technology

79. Discuss the asymptotic behavior of f sxd −sx 4 1 1dyx in the same manner as in Exercise 78. Then use your results to help sketch the graph of f. 80. Use the asymptotic behavior of f sxd −sin x 1 e2x to sketch its graph without going through the curve-sketching procedure of this section. 78. Let f sxd −sx 3 1 1dyx. Show that lim x l6` f fsxd 2 x 2g −0 This shows that the graph of f approaches the graph of y −x 2, and we say that the curve y −f sxd is asymptotic to the parabola y −x 2. Use this fact to help sketch the graph of f.

Graphing with Calculus and Technology

The method we used to sketch curves in the preceding section was a culmination of much of our study of differential calculus. The graph was the final object that we produced. In this section our point of view is completely different. Here we start with a graph produced by a graphing calculator or computer and then we refine it. We use calculus to make sure that we reveal all the important aspects of the curve. And with the use of graphing devices we can tackle curves that would be far too complicated to consider without technology. The theme is the interaction between calculus and technology.

EXAMPLE 1 Graph the polynomial fsxd −2x 6 1 3x 5 1 3x 3 2 2x 2. Use the graphs of f9 and f 0 to estimate all maximum and minimum points and intervals of concavity.

SOLUTION If we specify a domain but not a range, graphing software will often deduce a suitable range from the values computed. Figure 1 shows a plot that may result if we specify that 25 < x < 5. Although this viewing rectangle is useful for showing that the asymptotic behavior (or end behavior) is the same as for y −2x 6, it is obviously hiding some finer detail. So we change to the viewing rectangle f23, 2g by f250, 100g in Figure 2. Most graphing calculators and graphing software allow us to “trace” along a curve and see approximate coordinates of points. (Some also have features to identify the approximate locations of local maximum and minimum points.) Here it appears that there is an absolute minimum value of about 215.33 when x < 21.62 and f is decreasing on s2`, 21.62d and increasing on s21.62, `d. Also, there appears to be a horizontal tangent at the origin and inflection points when x −0 and when x is somewhere between 22 and 21. Now let’s try to confirm these impressions using calculus. We differentiate and get f9sxd −12x 5 1 15x 4 1 9x 2 2 4x f 0sxd −60x 4 1 60x 3 1 18x 2 4 When we graph f9 in Figure 3 we see that f9sxd changes from negative to positive when x < 21.62; this confirms (by the First Derivative Test) the minimum value that we found earlier. But, perhaps to our surprise, we also notice that f9sxd changes from positive to negative when x −0 and from negative to positive when x < 0.35. This means that f has a local maximum at 0 and a local minimum when x < 0.35, but these were hidden in Figure 2. Indeed, if we now zoom in toward the origin in Figure 4, we 1

_1 _1 1 y=ƒ

FIGURE 4 FIGURE 3 20

_5 _3 2 y=fª(x) 4.6

You may want to read Graphing Calculators and Computers at www.StewartCalculus.com if you haven’t already. In particular, it explains how to avoid some of the pitfalls of graphing devices by choosing appropriate viewing rectangles.

FIGURE 1 41,000

_1000 _5 5 y=ƒ

FIGURE 2 100

_50 _3 2 y=ƒ

see what we missed before: a local maximum value of 0 when x −0 and a local minimum value of about 20.1 when x < 0.35. What about concavity and inflection points? From Figures 2 and 4 there appear to be inflection points when x is a little to the left of 21 and when x is a little to the right of 0. But it’s difficult to determine inflection points from the graph of f , so we graph the second derivative f 0 in Figure 5. We see that f 0 changes from positive to negative when x < 21.23 and from negative to positive when x < 0.19. So, correct to two decimal places, f is concave upward on s2`, 21.23d and s0.19, `d and concave downward on s21.23, 0.19d. The inflection points are s21.23, 210.18d and s0.19, 20.05d. We have discovered that no single graph reveals all the important features of this polynomial. But Figures 2 and 4, when taken together, do provide an accurate picture. n

EXAMPLE 2 Draw the graph of the function fsxd −x 2 1 7x 1 3 x 2

in a viewing rectangle that shows all the important features of the function. Estimate the local maximum and minimum values and the intervals of concavity. Then use calculus to find these quantities exactly.

SOLUTION Figure 6 — produced by graphing software with automatic scaling—is a disaster. Some graphing calculators use f210, 10g by f210, 10g as the default viewing rectangle, so let’s try it. We get the graph shown in Figure 7; it’s a major improvement.

FIGURE 6 FIGURE 7 3  10!*

_5 5 y=ƒ 10

_10 _10 10 y=ƒ

The y-axis appears to be a vertical asymptote and indeed it is because

lim x l 0 x 2 1 7x 1 3 x 2 −`

Figure 7 also allows us to estimate the x-intercepts: about 20.5 and 26.5. The exact values are obtained by using the quadratic formula to solve the equation x 2 1 7x 1 3 −0; we get x −(27 6 s37 )y2. To get a better look at horizontal asymptotes, we change to the viewing rectangle f220, 20g by f25, 10g in Figure 8. It appears that y −1 is the horizontal asymptote and this is easily confirmed:

lim x l 6` x 2 1 7x 1 3 x 2 −lim x l 6`S1 1 7 x 1 3 x 2D −1 10

_30 _3 2

y=f·(x)

FIGURE 5

10

_5 _20 20 y=ƒ y=1

FIGURE 8

To estimate the minimum value we zoom in to the viewing rectangle f23, 0g by f24, 2g in Figure 9. We find that the absolute minimum value is about 23.1 when x < 20.9, and we see that the function decreases on s2`, 20.9d and s0, `d and increases on s20.9, 0d. The exact values are obtained by differentiating:

f9sxd −2 7 | x 2 2 6 | x 3 −2 7x 1 6 x 3

This shows that f9sxd . 0 when 26 7 , x , 0 and f9sxd , 0 when x , 26 7 and when x . 0. The exact minimum value is f (26 7) −237 12 < 23.08. Figure 9 also shows that an inflection point occurs somewhere between x −21 and x −22. We could estimate it much more accurately using the graph of the second deriv­ative, but in this case it’s just as easy to find exact values. Since

f 0sxd −14 | x 3 1 18 | x 4 −2s7x 1 9d x 4

we see that f 0sxd . 0 when x . 29 7 sx ± 0d and f 0sxd , 0 when x , 29 7. So f is concave upward on (29 7, 0) and s0, `d and concave downward on (2`, 29 7). The inflection point is (29 | 7, 271 | 27). The analysis using the first two derivatives shows that Figure 8 displays all the major aspects of the curve. n

EXAMPLE 3 Graph the function fsxd − x 2sx 1 1d3 sx 2 2d2sx 2 4d4 . SOLUTION Drawing on our experience with a rational function in Example 2, let’s start by graphing f in the viewing rectangle f210, 10g by f210, 10g. From Figure 10 we have the feeling that we are going to have to zoom in to see some finer detail and also zoom out to see the larger picture. But, as a guide to intelligent zooming, let’s first take a close look at the expression for fsxd. Because of the factors sx 2 2d2 and sx 2 4d4 in the denominator, we expect x −2 and x −4 to be the vertical asymptotes. Indeed

lim x l 2 x 2sx 1 1d3 sx 2 2d2sx 2 4d4 −` and lim x l 4 x 2sx 1 1d3 sx 2 2d2sx 2 4d4 −`

To find the horizontal asymptotes, we divide numerator and denominator by x 6:

x 2sx 1 1d3 sx 2 2d2sx 2 4d4 − x 2 x 3 sx 1 1d3 x 3 sx 2 2d2 x 2 sx 2 4d4 x 4 − 1 xS1 1 1 xD 3

S1 2 2 | xD | 2S1 2 4 | xD 4

This shows that fsxd l0 as xl6`, so the x-axis is a horizontal asymptote. It is also very useful to consider the behavior of the graph near the x-intercepts using an analysis like that in Example 2.6.12. Since x 2 is positive, fsxd does not change sign at 0 and so its graph doesn’t cross the x-axis at 0. But, because of the factor sx 1 1d3, the graph does cross the x-axis at 21 and has a horizontal tangent there. Putting all this information together, but without using derivatives, we see that the curve has to look something like the one in Figure 11. 2

_4 _3 0

y=ƒ

FIGURE 9

10

_10 _10 10 y=ƒ

FIGURE 10

x y

_1 | 1 | 2 | 3 | 4

FIGURE 11

Now that we know what to look for, we zoom in (several times) to produce the graphs in Figures 12 and 13 and zoom out (several times) to get Figure 14.

0.05

_0.05 _100 1 y=ƒ 0.0001

_0.0001 _1.5 0.5 y=ƒ 500

_10 _1 10 y=ƒ

FIGURE 12 | FIGURE 13 | FIGURE 14

We can read from these graphs that the absolute minimum is about 20.02 and occurs when x < 220. There is also a local maximum <0.00002 when x < 20.3 and a local minimum <211 when x < 2.5. These graphs also show three inflection points near 235, 25, and 21 and two between 21 and 0. To estimate the inflection points closely we would need to graph f 0, but to compute f 0 by hand is an unreasonable chore. If you have a computer algebra system, then it’s easy to do (see Exercise 15). We have seen that, for this particular function, three graphs (Figures 12, 13, and 14) are necessary to convey all the useful information. The only way to display all these features of the function on a single graph is to draw it by hand. Despite the exaggerations and distortions, Figure 11 does manage to summarize the essential nature of the function. n

EXAMPLE 4 Graph the function fsxd −sinsx 1 sin 2xd. For 0 < x < , estimate all maximum and minimum values, intervals of increase and decrease, and inflection points.

SOLUTION We first note that f is periodic with period 2. Also, f is odd and | fsxd| < 1 for all x. So the choice of a viewing rectangle is not a problem for this function: we start with f0, g by f21.1, 1.1g. (See Figure 15.) It appears that there are three local maximum values and two local minimum values in that window. To confirm these values and locate them more accurately, we calculate that

f9sxd −cossx 1 sin 2xd s1 1 2 cos 2xd

and graph both f and f9 in Figure 16. After estimating the values of the x-intercepts of f9, we use the First Derivative Test to find the following approximate values:

Intervals of increase: s0, 0.6d, s1.0, 1.6d, s2.1, 2.5d

Intervals of decrease: s0.6, 1.0d, s1.6, 2.1d, s2.5, d

Local maximum values: fs0.6d < 1, fs1.6d < 1, fs2.5d < 1

Local minimum values: fs1.0d < 0.94, fs2.1d < 0.94

The second derivative is

f 0sxd −2s1 1 2 cos 2xd2 sinsx 1 sin 2xd 2 4 sin 2x cossx 1 sin 2xd 1.1

_1.1 0 π y=ƒ

FIGURE 15

1.2

_1.2 0 π y=ƒ

y=fª(x)

FIGURE 16

Graphing both f and f 0 in Figure 17, we obtain the following approximate values:

Concave upward on: s0.8, 1.3d, s1.8, 2.3d Concave downward on: s0, 0.8d, s1.3, 1.8d, s2.3, d Inflection points: s0, 0d, s0.8, 0.97d, s1.3, 0.97d, s1.8, 0.97d, s2.3, 0.97d Having checked that Figure 15 does indeed represent f accurately for 0 < x < , we can state that the extended graph in Figure 18 represents f accurately for 22 < x < 2.

FIGURE 18 1.2

_1.2 _2π 2π f

 n

Our final example is concerned with families of functions. This means that the functions in the family are related to each other by a formula that contains one or more arbitrary constants. Each value of the constant gives rise to a member of the family and the idea is to see how the graph of the function changes as the constant changes.

EXAMPLE 5 How does the graph of fsxd −1ysx 2 1 2x 1 cd vary as c varies? SOLUTION The graphs in Figures 19 and 20 (the special cases c −2 and c −22) show two very different-looking curves.

y= 1 ≈+2x+2 2

_2 _5 4 2

_2 _5 4 y= 1 ≈+2x-2

FIGURE 19 c −2 FIGURE 20 c −22

Before drawing any more graphs, let’s see what members of this family have in common. Since lim x l 6` 1 x 2 1 2x 1 c −0 for any value of c, they all have the x-axis as a horizontal asymptote. A vertical asymptote will occur when x 2 1 2x 1 c −0. Solving this quadratic equation, we get x −21 6 s1 2 c . When c . 1, there is no vertical asymptote (as in Figure 19). When c −1, the graph has a single vertical asymptote x −21 because

lim x l21 1 x 2 1 2x 1 1 −lim x l21 1 sx 1 1d2 −` FIGURE 17 1.2

_1.2 0 π f

f ·

The family of functions

f sxd −sinsx 1 sin cxd

where c is a constant, occurs in applications to frequency modulation (FM) synthesis. A sine wave is modulated by a wave with a different frequency ssin cxd. The case where c −2 is studied in Example 4. Exercise 27 explores another special case.

When c , 1, there are two vertical asymptotes: x −21 6 s1 2 c (as in Figure 20). Now we compute the derivative:

f9sxd −2 2x 1 2 sx 2 1 2x 1 cd2 This shows that f9sxd −0 when x −21 (if c ± 1), f9sxd . 0 when x , 21, and f9sxd , 0 when x . 21. For c > 1, this means that f increases on s2`, 21d and decreases on s21, `d. For c . 1, there is an absolute maximum value fs21d −1ysc 2 1d. For c , 1, fs21d −1ysc 2 1d is a local maximum value and the intervals of increase and decrease are interrupted at the vertical asymptotes. Figure 21 is a “slide show” displaying five members of the family, all graphed in the viewing rectangle f25, 4g by f22, 2g. As predicted, a transition takes place from two vertical asymptotes to one for c −1, and then to none for c . 1. As c increases from 1, we see that the maximum point becomes lower; this is explained by the fact that 1ysc 2 1d l 0 as c l `. As c decreases from 1, the vertical asymptotes become more widely separated because the distance between them is 2s1 2 c , which becomes large as c l 2`. Again, the maximum point approaches the x-axis because 1ysc 2 1d l 0 as c l 2`.

c=_1 | c=0 | c=1 | c=2 | c=3

There is clearly no inflection point when c < 1. For c . 1 we calculate that f 0sxd −2s3x 2 1 6x 1 4 2 cd sx 2 1 2x 1 cd3 and deduce that inflection points occur when x −21 6 s3sc 2 1dy3. So the inflection points become more spread out as c increases and this seems plausible from the last two graphs of Figure 21. n FIGURE 21 The family of functions f sxd −1ysx2 1 2x 1 cd

4.6 ; Exercises 1–8 Produce graphs of f that reveal all the important aspects of the curve. In particular, you should use graphs of f 9 and f 0 to estimate the intervals of increase and decrease, extreme values, intervals of concavity, and inflection points. 1. f sxd −x 5 2 5x4 2 x 3 1 28x 2 2 2x 2. f sxd −22x6 1 5x 5 1 140x 3 2 110x 2 3. f sxd −x 6 2 5x 5 1 25x 3 2 6x 2 2 48x 4. f sxd −x4 2 x 3 2 8 x 2 2 x 2 6

5. f sxd − x x 3 1 x 2 1 1 6. f sxd −6 sin x 2 x 2, 25 < x < 3 7. f sxd −6 sin x 1 cot x, 2 < x < 8. f sxd −e x 2 0.186x 4

9–10 Produce graphs of f that reveal all the important aspects of the curve. Estimate the intervals of increase and decrease and intervals of concavity, and use calculus to find these intervals exactly. 9. f sxd −1 1 1 | x 1 8 | x 2 1 1 x 3

10. f sxd −1 x 8 2 2 3 108 x 4

(c) Estimate the maximum and minimum values and then use calculus to find the exact values. (d) Use a computer algebra system to compute f 0. Then use a graph of f 0 to estimate the x-coordinates of the inflection points. 25. f sxd −x 1yx 26. f sxd −ssin xdsin x

27. In Example 4 we considered a member of the family of functions f sxd −sinsx 1 sin cxd that occur in FM synthesis. Here we investigate the function with c −3. Start by graphing f in the viewing rectangle f0, g by f21.2, 1.2g. How many local maximum points do you see? The graph has more than are visible to the naked eye. To discover the hidden maximum and minimum points you will need to examine the graph of f 9 very carefully. In fact, it helps to look at the graph of f 0 at the same time. Find all the maximum and minimum values and inflection points. Then graph f in the viewing rectangle f22, 2g by f21.2, 1.2g and comment on symmetry.

28–35 Describe how the graph of f varies as c varies. Graph several members of the family to illustrate the trends that you discover. In particular, you should investigate how maximum and minimum points and inflection points move when c changes. You should also identify any transitional values of c at which the basic shape of the curve changes. 28. f sxd −x 3 1 cx 29. f sxd −x2 1 6x 1 cyx (trident of Newton)

30. f sxd −xsc 2 2 x 2 31. f sxd −e x 1 ce2x

32. f sxd −lnsx 2 1 cd 33. f sxd − cx 1 1 c 2x 2

34. f sxd − sin x c 1 cos x 35. f sxd −cx 1 sin x

36. The family of functions f std −Cse2at 2 e2btd, where a, b, and C are positive numbers and b . a, has been used to model the concentration of a drug injected into the bloodstream at time t −0. Graph several members of this family. What do they have in common? For fixed values of C and a, discover graphically what happens as b increases. Then use calculus to prove what you have discovered. 37. Investigate the family of curves given by f sxd −xe2cx, where c is a real number. Start by computing the limits as x l 6`. Identify any transitional values of c where the basic shape changes. What happens to the maximum or minimum points and inflection points as c changes? Illustrate by graphing several members of the family. 38. The figure shows graphs (in blue) of several members of the family of polynomials f sxd −cx 4 2 4x 2 1 1. (a) For which values of c does the curve have minimum points? 11–12 (a) Graph the function. (b) Use l’Hospital’s Rule to explain the behavior as x l 0. (c) Estimate the minimum value and intervals of concavity. Then use calculus to find the exact values. 11. f sxd −x 2 ln x 12. f sxd −xe1yx

13–14 Sketch the graph by hand using asymptotes and inter-cepts, but not derivatives. Then use your sketch as a guide to producing graphs using a calculator or computer that display the major features of the curve. Use these graphs to estimate the maximum and minimum values. 13. f sxd −sx 1 4dsx 2 3d2 x 4sx 2 1d 14. f sxd −s2x 1 3d2sx 2 2d5 x 3sx 2 5d2

15. For the function f of Example 3, use a com­puter algebra system to calculate f 9 and then graph it to confirm that all the maximum and minimum values are as given in the example. Calculate f 0 and use it to estimate the intervals of concavity and inflection points.

16. For the function f of Exercise 14, use a computer algebra system to find f 9 and f 0 and use their graphs to estimate the intervals of increase and decrease and concavity of f.

17–22 Use a computer algebra system to graph f and to find f 9 and f 0. Use graphs of these derivatives to estimate the intervals of increase and decrease, extreme values, intervals of concavity, and inflection points of f.

17. f sxd − x 3 1 5x 2 1 1 x 4 1 x 3 2 x 2 1 2

18. f sxd − x 2y3 1 1 x 1 x 4

19. f sxd −sx 1 5 sin x , x < 20 20. f sxd −x 2 tan21sx 2d 21. f sxd −1 2 e1yx 1 1 e1yx

22. f sxd − 3 3 1 2 sin x

23–24 Graph the function using as many viewing rectangles as you need to depict the true nature of the function. 23. f sxd −1 2 cossx 4d x 8 24. f sxd −e x 1 ln| x 2 4|

25–26 (a) Graph the function. (b) Explain the shape of the graph by computing the limit as x l 01 or as x l `.
