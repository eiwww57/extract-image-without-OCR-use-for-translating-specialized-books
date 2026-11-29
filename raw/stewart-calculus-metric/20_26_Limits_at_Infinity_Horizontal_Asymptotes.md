# 2.6 Limits at Infinity; Horizontal Asymptotes

SECTION 2.6 Limits at Infini y; Horizontal Asymptotes Limits at Infinity; Horizontal Asymptotes In Sections 2.2 and 2.4 we investigated infinite limits and vertical asymptotes of a curve y −fsxd. There we let x approach a number and the result was that the values of y became arbitrarily large (positive or negative). In this section we let x become arbitrarily large ( positive or negative) and see what happens to y. ■ Limits at Infinity and Horizontal Asymptotes Let’s begin by investigating the behavior of the function f defined by fsxd −x 2 2 1 x 2 1 1 as x becomes large. The table at the left gives values of this function correct to six decimal places, and the graph of f has been drawn by a computer in Figure 1. y y=1 y=≈-1 ≈+1 FIGURE 1 You can see that as x grows larger and larger, the values of fsxd get closer and closer to 1. (The graph of f approaches the horizontal line y −1 as we look to the right.) In fact, it seems that we can make the values of fsxd as close as we like to 1 by taking x sufficiently large. This situation is expressed symbolically by writing x l ` x 2 2 1 x 2 1 1 −1 In general, we use the notation x l ` fsxd −L to indicate that the values of fsxd approach L as x becomes larger and larger.

x l ` fsxd −L means that the values of fsxd can be made arbitrarily close to L by requiring x to be sufficiently large. Another notation for lim x l ` fsxd −L is fsxd l L as x l ` 2.6 f sxd 0.600000 0.800000 0.882353 0.923077 0.980198 0.999200 0.999800 0.999998 Intuitive Definition of a Limit at Infinity Let f be a function defined on some interval sa, `d. Then

# CHAPTER 2    Limits and Derivatives

The symbol ` does not represent a number. Nonetheless, the expression lim x l ` fsxd −L is often read as “the limit of fsxd, as x approaches infinity, is L” or “the limit of fsxd, as x becomes infinite, is L” or “the limit of fsxd, as x increases without bound, is L” The meaning of such phrases is given by Definition 1. A more precise definition, similar to the «, definition of Section 2.4, is given at the end of this section. Geometric illustrations of Definition 1 are shown in Figure 2. Notice that there are many ways for the graph of f to approach the line y −L (which is called a horizontal asymptote) as we look to the far right of each graph. FIGURE 2 Examples illustrating lim x l ` f sxd −L y y=ƒ y=L y y=ƒ y=L y y=ƒ y=L Referring back to Figure 1, we see that for numerically large negative values of x, the values of fsxd are close to 1. By letting x decrease through negative values without bound, we can make fsxd as close to 1 as we like. This is expressed by writing x l2` x 2 2 1 x 2 1 1 −1 The general definition is as follows. Let f be a function defined on some interval s2`, ad. Then x l 2` fsxd −L means that the values of fsxd can be made arbitrarily close to L by requiring x to be sufficiently large negative. Again, the symbol 2` does not represent a number, but the expression lim x l 2` fsxd −L is often read as “the limit of fsxd, as x approaches negative infinity, is L” Definition 2 is illustrated in Figure 3. Notice that the graph approaches the line y −L as we look to the far left of each graph.

x l ` fsxd −L or lim x l 2` fsxd −L FIGURE 3 Examples illustrating lim x l 2` f sxd −L y y=ƒ y=L y y=ƒ y=L Definition Definition The line y −L is called a horizontal asymptote of the curve y −fsxd if either

SECTION 2.6 Limits at Infini y; Horizontal Asymptotes For instance, the curve illustrated in Figure 1 has the line y −1 as a horizontal asymp­ tote because x l ` x 2 2 1 x 2 1 1 −1 An example of a curve with two horizontal asymptotes is y −tan21x. (See Figure 4.) In fact, xl2` tan21x −2 2 lim x l ` tan21x − so both of the lines y −2y2 and y −y2 are horizontal asymptotes. (This follows from the fact that the lines x −6y2 are vertical asymptotes of the graph of the tangent function.) EXAMPLE 1 Find the infinite limits, limits at infinity, and asymptotes for the function f whose graph is shown in Figure 5. SOLUTION We see that the values of fsxd become large as x l 21 from both sides, so x l21 fsxd −` Notice that fsxd becomes large negative as x approaches 2 from the left, but large positive as x approaches 2 from the right. So x l 22 fsxd −2` and lim x l 21 fsxd −` Thus both of the lines x −21 and x −2 are vertical asymptotes. As x becomes large, it appears that fsxd approaches 4. But as x decreases through negative values, fsxd approaches 2. So x l ` fsxd −4 and lim x l2` fsxd −2 This means that both y −4 and y −2 are horizontal asymptotes. n EXAMPLE 2 Find lim x l ` 1 x and lim x l2` 1 x . SOLUTION Observe that when x is large, 1yx is small. For instance, 100 −0.01 10,000 −0.0001 1,000,000 −0.000001 In fact, by taking x large enough, we can make 1yx as close to 0 as we please. Therefore, according to Definition 1, we have x l ` 1 x −0 Similar reasoning shows that when x is large negative, 1yx is small negative, so we also have x l2` 1 x −0 It follows that the line y −0 (the x-axis) is a horizontal asymptote of the curve y −1yx. (This is a hyperbola; see Figure 6.) n y π _ π FIGURE 4 y −tan21x y FIGURE 5 y y=∆ FIGURE 6 x l` 1 x −0, lim x l2` 1 x −0

# CHAPTER 2    Limits and Derivatives

■ Evaluating Limits at Infinity Most of the Limit Laws that were given in Section 2.3 also hold for limits at infinity. It can be proved that the Limit Laws listed in Section 2.3 (with the exception of Laws 10 and 11) are also valid if “x l a” is replaced by “x l `” or “x l 2`.” In particular, if we combine Laws 6 and 7 with the results of Example 2, we obtain the following important rule for calculating limits. 5 Theorem If r . 0 is a rational number, then x l ` 1 x r −0 If r . 0 is a rational number such that x r is defined for all x, then x l2` 1 x r −0 EXAMPLE 3 Evaluate the following limit and indicate which properties of limits are used at each stage. x l ` 3x 2 2 x 2 2 5x 2 1 4x 1 1 SOLUTION As x becomes large, both numerator and denominator become large, so it isn’t obvious what happens to their ratio. We need to do some preliminary algebra. To evaluate the limit at infinity of any rational function, we first divide both the numerator and denominator by the highest power of x that occurs in the denominator. (We may assume that x ± 0, since we are interested only in large values of x.) In this case the highest power of x in the denominator is x 2, so we have x l ` 3x 2 2 x 2 2 5x 2 1 4x 1 1 − lim x l ` 3x2 2 x 2 2 x 2 5x2 1 4x 1 1 x 2 −lim x l `

3 2 1 x 2 2 x 2 5 1 4 x 1 1 x 2 − xl`S3 2 1 x 2 2 x 2D xl`S5 1 4 x 1 1 x 2D (by Limit Law 5) − x l ` 3 2 lim x l ` 1 x 2 2 lim x l ` 1 x 2 x l ` 5 1 4 lim x l ` 1 x 1 lim x l ` 1 x 2 (by 1, 2, and 3) −3 2 0 2 0 5 1 0 1 0 (by 8 and Theorem 5) −3 A similar calculation shows that the limit as x l 2` is also 3 5. Figure 7 illustrates the y=0.6 y FIGURE 7 y −3x 2 2 x 2 2 5x 2 1 4x 1 1

SECTION 2.6 Limits at Infini y; Horizontal Asymptotes results of these calculations by showing how the graph of the given rational function approaches the horizontal asymptote y −3 5 −0.6. n EXAMPLE 4 Find the horizontal asymptotes of the graph of the function fsxd −s2x 2 1 1 3x 2 5 SOLUTION Dividing both numerator and denominator by x (which is the highest power of x in the denominator) and using the properties of limits, we have x l ` s2x 2 1 1 3x 2 5 −lim x l ` s2x2 1 1 3x 2 5 −lim x l ` Î 2x 2 1 1 x 2 3x 2 5 (since sx 2 −x for x . 0) − x l ` Î2 1 1 x 2 x l ` S3 2 5 −Îlim x l ` 2 1 lim x l ` 1 x 2 x l ` 3 2 5 lim x l ` 1 −s2 1 0 3 2 5 ? 0 −s2 Therefore the line y −s2 y3 is a horizontal asymptote of the graph of f. In computing the limit as x l 2`, we must remember that for x , 0, we have sx 2 −|x| −2x. So when we divide the numerator by x, for x , 0 we get s2x 2 1 1 −s2x 2 1 1 2sx 2 −2Î 2x 2 1 1 x 2 −2Î2 1 1 x 2 Therefore x l2` s2x 2 1 1 3x 2 5 −lim x l2` 2Î2 1 1 x 2

3 2 5 − 2Î2 1 lim x l2` 1 x 2

3 2 5 lim x l2` −2 s2 Thus the line y −2s2 y3 is also a horizontal asymptote. See Figure 8. n EXAMPLE 5 Compute lim x l ` (sx 2 1 1 2 x). SOLUTION Because both sx 2 1 1 and x are large when x is large, it’s difficult to see what happens to their difference, so we use algebra to rewrite the function. We first multiply numerator and denominator by the conjugate radical: x l ` (sx 2 1 1 2 x) −lim x l ` (sx 2 1 1 2 x) sx 2 1 1 1 x sx 2 1 1 1 x −lim x l ` sx 2 1 1d 2 x 2 sx 2 1 1 1 x −lim x l ` sx 2 1 1 1 x Notice that the denominator of this last expression (sx 2 1 1 1 x) becomes large as x l ` (it’s bigger than x). So x l ` (sx 2 1 1 2 x) −lim x l ` sx 2 1 1 1 x −0 Figure 9 illustrates this result. n FIGURE 8 y −s2x 2 1 1 3x 2 5 y y= œ„2 y=_ œ„2 We can think of the given function as having a denominator of 1. FIGURE 9 y= ≈+1 œ„„„„„-x y

# CHAPTER 2    Limits and Derivatives

EXAMPLE 6 Evaluate lim x l 21 arctanS x 2 2D. SOLUTION If we let t −1ysx 2 2d, we know that t l ` as x l 21. Therefore, by the second equation in (4), we have

x l 21 arctanS x 2 2D −lim t l ` arctan t − 2  n The graph of the natural exponential function y −e x has the line y −0 (the x-axis) as a horizontal asymptote. (The same is true of any exponential function with base b . 1.) In fact, from the graph in Figure 10 and the corresponding table of values, we see that x l 2` e x −0 Notice that the values of e x approach 0 very rapidly. y=´ y ex 1.00000 0.36788 0.13534 0.04979 0.00674 0.00034 0.00005 EXAMPLE 7 Evaluate lim x l 02 e 1yx. SOLUTION If we let t −1yx, we know that t l 2` as x l 02. Therefore, by (6), x l 02 e 1yx −lim t l 2` e t −0 (See Exercise 81.) n EXAMPLE 8 Evaluate lim x l ` sin x. SOLUTION As x increases, the values of sin x oscillate between 1 and 21 infinitely often and so they don’t approach any definite number. Thus lim x l` sin x does not exist. n ■ Infinite Limits at Infinity The notation x l ` fsxd −` is used to indicate that the values of fsxd become large as x becomes large. Similar meanings are attached to the following symbols: x l 2` fsxd −` lim x l ` fsxd −2` lim x l 2` fsxd −2` FIGURE 10 PS The problem-solving strategy for Examples 6 and 7 is introducing something extra (see Principles of Problem Solving following Chapter 1). Here, the something extra, the auxiliary aid, is the new variable t.

SECTION 2.6 Limits at Infini y; Horizontal Asymptotes EXAMPLE 9 Find lim x l ` x 3 and lim x l2` x 3. SOLUTION When x becomes large, x 3 also becomes large. For instance, 103 −1000 1003 −1,000,000 10003 −1,000,000,000 In fact, we can make x 3 as big as we like by requiring x to be large enough. Therefore we can write x l ` x 3 −` Similarly, when x is large negative, so is x 3. Thus x l2` x 3 −2` These limit statements can also be seen from the graph of y −x 3 in Figure 11. n Looking at Figure 10 we see that x l` e x −` but, as Figure 12 demonstrates, y −e x becomes large as x l ` at a much faster rate than y −x 3. EXAMPLE 10 Find lim x l ` sx 2 2 xd. SOLUTION Limit Law 2 says that the limit of a difference is the difference of the limits, provided that these limits exist. We cannot use Law 2 here because x l ` x 2 −` and x l ` x −` In general, the Limit Laws can’t be applied to infinite limits because ` is not a number (` 2 ` can’t be defined). However, we can write x l ` sx 2 2 xd −lim x l ` xsx 2 1d −` because both x and x 2 1 become arbitrarily large and so their product does too. n EXAMPLE 11 Find lim x l ` x 2 1 x 3 2 x . SOLUTION As in Example 3, we divide the numerator and denominator by the highest power of x in the denominator, which is simply x: x l` x 2 1 x 3 2 x − lim x l` x 1 1 x 2 1 −2` because x 1 1 l ` and 3yx 2 1 l 0 2 1 −21 as x l `. n FIGURE 11 x l ` x 3 −`, lim x l2` x 3 −2` y y=˛ y y=˛ y=´ FIGURE 12 ex is much larger than x 3 when x is large.

# CHAPTER 2    Limits and Derivatives

The next example shows that by using infinite limits at infinity, together with intercepts, we can get a rough idea of the graph of a polynomial without having to plot a large number of points. EXAMPLE 12 Sketch the graph of y −sx 2 2d4sx 1 1d3sx 2 1d by finding its intercepts and its limits as x l ` and as x l 2`. SOLUTION The y-intercept is fs0d −s22d4s1d3s21d −216 and the x-intercepts are found by setting y −0: x −2, 21, 1. Notice that since sx 2 2d4 is never negative, the function doesn’t change sign at 2; thus the graph doesn’t cross the x-axis at 2. The graph crosses the axis at 21 and 1. When x is large positive, all three factors are large, so x l ` sx 2 2d4sx 1 1d3sx 2 1d −` When x is large negative, the first factor is large positive and the second and third factors are both large negative, so x l2` sx 2 2d4sx 1 1d3sx 2 1d −` Combining this information, we give a rough sketch of the graph in Figure 13. n ■ Precise Definitions Definition 1 can be stated precisely as follows.

x l ` fsxd −L means that for every « . 0 there is a corresponding number N such that if x . N then | fsxd 2 L| , « In words, this says that the values of fsxd can be made arbitrarily close to L (within a distance «, where « is any positive number) by requiring x to be sufficiently large (larger than N, where N depends on «). Graphically, it says that by keeping x large enough (larger than some number N) we can make the graph of f lie between the given horizontal lines y −L 2 « and y −L 1 « as in Figure 14. This must be true no matter how small we choose «. y N when x is in here ƒ is in here is y=L-∑ y=L+∑ ∑ ∑ y=ƒ y _1 _16 FIGURE 13 y −sx 2 2d4sx 1 1d3sx 2 1d FIGURE 14 x l ` f sxd −L Precise Definition of a Limit at Infinity Let f be a function defined onsome interval sa, `d. Then

SECTION 2.6 Limits at Infini y; Horizontal Asymptotes Figure 15 shows that if a smaller value of « is chosen, then a larger value of N may be required. N y=ƒ y=L-∑ y=L+∑ y Similarly, a precise version of Definition 2 is given by Definition 8, which is illustrated in Figure 16. Let f be a function defined on some interval s2`, ad. Then x l 2` fsxd −L means that for every « . 0 there is a corresponding number N such that if x , N then | fsxd 2 L| , « N y y=L-∑ y=L+∑ y=ƒ In Example 3 we calculated that x l ` 3x 2 2 x 2 2 5x 2 1 4x 1 1 −3 In the next example we use a calculator (or computer) to relate this statement to Definition 7 with L −3 5 −0.6 and « −0.1. EXAMPLE 13 Use a graph to find a number N such that if x . N then Z 3x 2 2 x 2 2 5x 2 1 4x 1 1 2 0.6 Z , 0.1 FIGURE 15 x l ` f sxd −L FIGURE 16 x l2` f sxd −L Definition

# CHAPTER 2    Limits and Derivatives

SOLUTION We rewrite the given inequality as 0.5 , 3x 2 2 x 2 2 5x 2 1 4x 1 1 , 0.7 We need to determine the values of x for which the given curve lies between the horizontal lines y −0.5 and y −0.7. So we graph the curve and these lines in Figure 17. Then we use the graph to estimate that the curve crosses the line y −0.5 when x < 6.7. To the right of this number it seems that the curve stays between the lines y −0.5 and y −0.7. Rounding up to be safe, we can say that if x . 7 then Z 3x 2 2 x 2 2 5x 2 1 4x 1 1 2 0.6 Z , 0.1 In other words, for « −0.1 we can choose N −7 (or any larger number) in Defini­- tion 7. n EXAMPLE 14 Use Definition 7 to prove that lim x l ` 1 x −0. SOLUTION Given « . 0, we want to find N such that if x . N then Z x 2 0 Z , « In computing the limit we may assume that x . 0. Then 1yx , « &? x . 1y«. Let’s choose N −1y«. So if x . N −1 « then Z x 2 0 Z −1 x , « Therefore, by Definition 7, x l ` 1 x −0 Figure 18 illustrates the proof by showing some values of « and the corresponding values of N. y N=5 ∑=0.2 y N=1 ∑=1 y N=10 ∑=0.1 n y=0.7 y=0.5 y= 3≈-x-2 5≈+4x+1 FIGURE 17 FIGURE 18

SECTION 2.6 Limits at Infini y; Horizontal Asymptotes Finally we note that an infinite limit at infinity can be defined as follows. The geometric illustration is given in Figure 19.

x l ` fsxd −` means that for every positive number M there is a corresponding positive number N such that if x . N then fsxd . M Similar definitions apply when the symbol ` is replaced by 2`. (See Exercise 80.) y N y=M FIGURE 19 x l ` f sxd −` 2.6 Exercises 1. Explain in your own words the meaning of each of the following.

(a) lim x l ` f sxd −5 (b) x l 2` f sxd −3 2. (a) Can the graph of y −f sxd intersect a vertical asymptote? Can it intersect a horizontal asymptote? Illustrate by sketching graphs.

(b) How many horizontal asymptotes can the graph of y −f sxd have? Sketch graphs to illustrate the possibilities. 3. For the function f whose graph is given, state the following.

(a) lim x l ` f sxd (b) lim x l 2` f sxd

(c) lim x l 1 f sxd (d) lim x l 3 f sxd

(e) The equations of the asymptotes y 4. For the function t whose graph is given, state the following.

(a) lim x l ` tsxd (b) lim x l 2` tsxd

(c) lim x l 0 tsxd (d) lim x l 22 tsxd

(e) lim x l 21 tsxd (f) The equations of the asymptotes y 5–10 Sketch the graph of an example of a function f that satisfies all of the given conditions. 5. f s2d −4, f s22d −24, lim x l 2` f sxd −0, lim x l ` f sxd −2 6. f s0d −0, lim x l 12 f sxd −`, lim x l 11 f sxd −2`,

x l 2` f sxd −22, lim x l ` f sxd −22 7. lim x l 0 f sxd −`, lim x l 32 f sxd −2`, lim x l 31 f sxd −`,

x l 2` f sxd −1, lim x l ` f sxd −21 8. lim x l 2` f sxd −2`, x l 222 f sxd −`, x l 221 f sxd −2`,

x l 2 f sxd −`, lim x l ` f sxd −` 9. f s0d −0, lim x l 1 f sxd −2`, lim x l ` f sxd −2`, f is odd 10. lim x l 2` f sxd −21, lim x l 02 f sxd −`, lim x l 01 f sxd −2`,

x l 32 f sxd −1, f s3d −4, lim x l 31 f sxd −4, lim x l ` f sxd −1 Precise Definition of an Infinite Limit at Infinity Let f be a function defined on some interval sa, `d. Then

# CHAPTER 2    Limits and Derivatives

11. Guess the value of the limit x l ` x 2 2x by evaluating the function f sxd −x 2y2x for x −0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 20, 50, and 100. Then use a graph of f to support your guess. 12. (a) Use a graph of f sxd −S1 2 2

to estimate the value of lim x l ` f sxd correct to two decimal places.

(b) Use a table of values of f sxd to estimate the limit to four decimal places. 13–14 Evaluate the limit and justify each step by indicating the appropriate properties of limits. 13. lim x l ` 2x2 2 7 5x2 1 x 2 3 14. lim x l `Î 9x 3 1 8x 2 4 3 2 5x 1 x 3 15–42 Find the limit or show that it does not exist. 15. lim x l ` 4x 1 3 5x 2 1 16. lim x l ` 3x 1 7 17. lim t l 2` 3t 2 1 t t 3 2 4t 1 1 18. t l 2` 6t 2 1 t 2 5 9 2 2t 2 19. lim r l ` r 2 r 3 2 2 r 2 1 3r 3 20. lim x l ` 3x 3 2 8x 1 2 4x 3 2 5x 2 2 2 21. lim x l ` 4 2 sx 2 1 sx

22. u l 2` su 2 1 1ds2u 2 2 1d su 2 1 2d2 23. lim x l ` sx 1 3x 2 4x 2 1 24. lim t l ` t 1 3 s2t 2 2 1 25. lim x l ` s1 1 4x 6 2 2 x 3

26. x l 2` s1 1 4x 6 2 2 x 3 27. lim x l 2` 2x 5 2 x x 4 1 3 28. lim q l ` q3 1 6q 2 4 4q2 2 3q 1 3 29. lim t l ` (s25t 2 1 2 2 5t) 30. x l2` (s4x 2 1 3x 1 2x) 31. lim x l ` (sx 2 1 ax 2 sx 2 1 bx ) 32. lim x l ` (x 2 sx ) 33. lim x l 2`sx 2 1 2x7d 34. lim x l ` se2x 1 2 cos 3xd 35. lim x l ` se22x cos xd 36. lim x l ` sin2x x 2 1 1 ; ; 37. lim x l ` 1 2 e x 1 1 2e x 38. lim x l ` e 3x 2 e23x e 3x 1 e23x 39. x lsy2d1 esec x 40. lim x l 01 tan21sln xd 41. lim x l ` flns1 1 x 2d 2 lns1 1 xdg 42. lim x l ` flns2 1 xd 2 lns1 1 xdg 43. (a) For f sxd − ln x find each of the following limits. (i) x l 01 f sxd (ii) x l 12 f sxd (iii) x l11 f sxd

(b) Use a table of values to estimate lim x l ` f sxd.

(c) Use the information from parts (a) and (b) to make a rough sketch of the graph of f. 44. (a) For f sxd −2 x 2 ln x find each of the following limits. (i) lim xl` f sxd (ii) x l 01 f sxd (iii) x l 12 f sxd (iv) x l11 f sxd

(b) Use the information from part (a) to make a rough sketch of the graph of f. 45. (a) Estimate the value of x l 2` (sx 2 1 x 1 1 1 x)

by graphing the function f sxd −sx 2 1 x 1 1 1 x.

(b) Use a table of values of f sxd to guess the value of the limit.

(c) Prove that your guess is correct. 46. (a) Use a graph of f sxd −s3x 2 1 8x 1 6 2 s3x 2 1 3x 1 1

to estimate the value of lim x l ` f sxd to one decimal place.

(b) Use a table of values of f sxd to estimate the limit to four decimal places.

(c) Find the exact value of the limit. 47–52 Find the horizontal and vertical asymptotes of each curve. You may want to use a graphing calculator (or computer) to check your work by graphing the curve and estimating the asymptotes. 47. y −5 1 4x x 1 3 48. y − 2x 2 1 1 3x 2 1 2x 2 1 49. y −2x 2 1 x 2 1 x 2 1 x 2 2 50. y −1 1 x 4 x 2 2 x 4 51. y − x 3 2 x x 2 2 6x 1 5 52. y − 2e x e x 2 5 ; ;

SECTION 2.6 Limits at Infini y; Horizontal Asymptotes 60–64 Find the limits as x l ` and as x l 2`. Use this information, together with intercepts, to give a rough sketch of the graph as in Example 12. 60. y −2x 3 2 x 4 61. y −x 4 2 x6 62. y −x 3sx 1 2d2sx 2 1d 63. y −s3 2 xds1 1 xd2s1 2 xd4 64. y −x 2sx 2 2 1d2sx 1 2d 65. (a) Use the Squeeze Theorem to evaluate lim x l ` sin x .

(b) Graph f sxd −ssin xdyx. How many times does the graph cross the asymptote? 66. End Behavior of a Function By the end behavior of a function we mean the behavior of its values as x l ` and as x l 2`.

(a) Describe and compare the end behavior of the functions Psxd −3x 5 2 5x 3 1 2x Qsxd −3x 5

by graphing both functions in the viewing rectangles f22, 2g by f22, 2g and f210, 10g by f210,000, 10,000g.

(b) Two functions are said to have the same end behavior if their ratio approaches 1 as x l `. Show that P and Q have the same end behavior. 67. Find limx l ` f sxd if, for all x . 1, 10e x 2 21 2e x , f sxd , 5sx sx 2 1 68. (a) A tank contains 5000 L of pure water. Brine that contains 30 g of salt per liter of water is pumped into the tank at a rate of 25 Lymin. Show that the concentration of salt after t minutes (in grams per liter) is Cstd − 30t 200 1 t

(b) What happens to the concentration as t l ` ? 69. In Chapter 9 we will be able to show, under certain assump­ tions, that the velocity vstd of a falling raindrop at time t is vstd −v*s1 2 e 2ttyv*d where t is the acceleration due to gravity and v* is the terminal velocity of the raindrop.

(a) Find lim t l ` vstd.

(b) Graph vstd if v* −1 mys and t −9.8 mys2. How long does it take for the velocity of the raindrop to reach 99% of its terminal velocity? 70. (a) By graphing y −e 2xy10 and y −0.1 on a common screen, discover how large you need to make x so that e 2xy10 , 0.1.

(b) Can you solve part (a) without using a graph? ; ; ; ; 53. Estimate the horizontal asymptote of the function f sxd − 3x 3 1 500x 2 x 3 1 500x 2 1 100x 1 2000 by graphing f for 210 < x < 10. Then calculate the equation of the asymptote by evaluating the limit. How do you explain the discrepancy? 54. (a) Graph the function f sxd −s2x 2 1 1 3x 2 5

How many horizontal and vertical asymptotes do you observe? Use the graph to estimate the values of the limits

x l ` s2x 2 1 1 3x 2 5 and lim x l 2` s2x 2 1 1 3x 2 5

(b) By calculating values of f sxd, give numerical estimates of the limits in part (a).

(c) Calculate the exact values of the limits in part (a). Did you get the same value or different values for these two limits? [In view of your answer to part (a), you might have to check your calculation for the second limit.] 55. Let P and Q be polynomials. Find x l ` Psxd Qsxd if the degree of P is (a) less than the degree of Q and (b) greater than the degree of Q. 56. Make a rough sketch of the curve y −x n (n an integer) for the following five cases: (i) n −0 (ii) n . 0, n odd (iii) n . 0, n even (iv) n , 0, n odd (v) n , 0, n even Then use these sketches to find the following limits.

(a) lim x l 01 x n (b) lim x l 02 x n

(c) lim x l ` x n (d) lim x l 2` x n 57. Find a formula for a function f that satisfies the following conditions: x l 6` f sxd −0, lim x l 0 f sxd −2`, f s2d −0, x l 32 f sxd −`, lim x l 31 f sxd −2` 58. Find a formula for a function that has vertical asymptotes x −1 and x −3 and horizontal asymptote y −1. 59. A function f is a ratio of quadratic functions and has a vertical asymptote x −4 and just one x-intercept, x −1. It is known that f has a removable discontinuity at x −21 and lim x l21 f sxd −2. Evaluate

(a) f s0d (b) lim x l ` f sxd ; ;
