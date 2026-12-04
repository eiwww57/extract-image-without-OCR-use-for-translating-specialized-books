# 4.5 Summary of Curve Sketching

Summary of Curve Sketching

So far we have been concerned with some particular aspects of curve sketching: domain, range, and symmetry in Chapter 1; limits, continuity, and asymptotes in Chapter 2; derivatives and tangents in Chapters 2 and 3; and extreme values, intervals of increase and decrease, concavity, points of inflection, and l’Hospital’s Rule in this chapter. It is now time to put all of this information together to sketch graphs that reveal the important features of functions. You might ask: Why don’t we just use a graphing calculator or computer to graph a curve? Why do we need to use calculus? It’s true that technology is capable of producing very accurate graphs. But even the best graphing devices have to be used intelligently. It is easy to arrive at a misleading graph, or to miss important details of a curve, when relying solely on technology. (See the topic Graphing Calculators and Computers at www.StewartCalculus.com, especially Examples 1, 3, 4, and 5. See also Section 4.6.) The use of calculus enables us to discover the most interesting aspects of graphs and in many cases to calculate maximum and minimum points and inflection points exactly instead of approximately. For instance, Figure 1 shows the graph of fsxd −8x 3 2 21x 2 1 18x 1 2. At first glance it seems reasonable: It has the same shape as cubic curves like y −x 3, and it appears to have no maximum or minimum point. But if you compute the derivative, you will see that there is a maximum when x −0.75 and a minimum when x −1. Indeed, if we zoom in to this portion of the graph, we see that behavior exhibited in Figure 2. Without calculus, we could easily have overlooked it. In the next section we will graph functions by using the interaction between calculus and technology. In this section we draw graphs (by hand) by first considering the following information. A graph produced by a calculator or computer can serve as a check on your work.

■Guidelines for Sketching a Curve The following checklist is intended as a guide to sketching a curve y −fsxd by hand. Not every item is relevant to every function. (For instance, a given curve might not have an asymptote or possess symmetry.) But the guidelines provide all the information you need to make a sketch that displays the most important aspects of the function. A. Domain It’s often useful to start by determining the domain D of f, that is, the set of values of x for which fsxd is defined. B. Intercepts The y-intercept is fs0d and this tells us where the curve intersects the y-axis. To find the x-intercepts, we set y −0 and solve for x. (You can omit this step if the equa­tion is difficult to solve.) C. Symmetry (i) If fs2xd −fsxd for all x in D, that is, the equation of the curve is unchanged when x is replaced by 2x, then f is an even function and the curve is symmetric about the y-axis. (See Section 1.1.) This means that our work is cut in half. If we know what the curve looks like for x > 0, then we need only reflect about the y-axis to obtain the complete curve [see Figure 3(a)]. Here are some examples: y −x 2, y −x 4, y −|x|, and y −cos x. (ii) If fs2xd −2fsxd for all x in D, then f is an odd function and the curve is sym­metric about the origin. Again we can obtain the complete curve if we know what it looks like for x > 0. [Rotate 180° about the origin; see Figure 3(b).] Some simple examples of odd functions are y −x, y −x 3, y −1yx, and y −sin x. 4.5

FIGURE 1 30

_10 _2 4 y=8˛-21≈+18x+2

y=8˛-21≈+18x+2 8

6 0 2

FIGURE 2

(a) Even function: reflectional symmetry

(b) Odd function: rotational symmetry x y

0

x y

0

FIGURE 3

(iii) If fsx 1 pd −fsxd for all x in D, where p is a positive constant, then f is a periodic function and the smallest such number p is called the period. For instance, y −sin x has period 2 and y −tan x has period . If we know what the graph looks like in an interval of length p, then we can use translation to visualize the entire graph (see Figure 4).

a-p | a | a+p | a+2p | x y

0 period p

D. Asymptotes (i) Horizontal Asymptotes. Recall from Section 2.6 that if either lim x l ` fsxd −L or lim x l2 ` fsxd −L, then the line y −L is a horizontal asymptote of the curve y −fsxd. If it turns out that lim x l ` fsxd −` (or 2`), then we do not have an asymptote to the right, but this fact is still useful information for sketching the curve. (ii) Vertical Asymptotes. Recall from Section 2.2 that the line x −a is a vertical asymptote if at least one of the following statements is true: 1 lim x l a1 fsxd −` lim x l a2 fsxd −`

lim x l a1 fsxd −2` lim x l a2 fsxd −2`

(For rational functions you can locate the vertical asymptotes by equating the denominator to 0 after canceling any common factors. But for other functions this method does not apply.) Furthermore, in sketching the curve it is useful to know exactly which of the statements in (1) is true. If fsad is not defined but a is an endpoint of the domain of f, then you should compute lim xl a2 fsxd or lim xl a1 fsxd, whether or not this limit is infinite. (iii) Slant Asymptotes. These are discussed at the end of this section. E. Intervals of Increase or Decrease Use the I/D Test. Compute f9sxd and find the intervals on which f9sxd is positive ( f is increasing) and the intervals on which f9sxd is negative ( f is decreasing). F. Local Maximum or Minimum Values Find the critical numbers of f [the numbers c where f9scd −0 or f9scd does not exist]. Then use the First Derivative Test. If f9 changes from positive to negative at a critical number c, then fscd is a local maximum. If f9 changes from negative to positive at c, then fscd is a local minimum. Although it is usually prefer­able to use the First Derivative Test, you can use the Second Derivative Test if f9scd −0 and f 0scd ± 0. Then f 0scd . 0 implies that fscd is a local minimum, whereas f 0scd , 0 implies that fscd is a local maximum. G.	Concavity and Points of Inflection Compute f 0sxd and use the Concavity Test. The curve is concave upward where f 0sxd . 0 and concave downward where f 0sxd , 0. Inflection points occur where the direction of concavity changes. H.	Sketch the Curve Using the information in items A– G, draw the graph. Sketch the asymptotes as dashed lines. Plot the intercepts, maximum and minimum points, and inflection points. Then make the curve pass through these points, rising and falling according to E, with concavity according to G, and approaching the asymptotes. FIGURE 4 Periodic function: translational symmetry

If additional accuracy is desired near any point, you can compute the value of the derivative there. The tangent indicates the direction in which the curve proceeds.

EXAMPLE 1 Use the guidelines to sketch the curve y − 2x 2 x 2 2 1. A. Domain The domain is hx | x 2 2 1 ± 0j −hx | x ± 61j −s2`, 21d ø s21, 1d ø s1, `d B. Intercepts The x- and y-intercepts are both 0. C. Symmetry Since fs2xd −fsxd, the function f is even. The curve is symmetric about the y-axis.

D. Asymptotes | x l6` | lim 2x 2 x 2 2 1 −lim x l6` 2 1 2 1yx 2 −2 Therefore the line y −2 is a horizontal asymptote (at both the left and right). Since the denominator is 0 when x −61, we compute the following limits:

lim x l 11 2x 2 x 2 2 1 −` lim x l 12 2x 2 x 2 2 1 −2`

lim x l 211 2x 2 x 2 2 1 −2` lim x l 212 2x 2 x 2 2 1 −` Therefore the lines x −1 and x −21 are vertical asymptotes. This information about limits and asymptotes enables us to draw the preliminary sketch in Figure 5, showing the parts of the curve near the asymptotes. E. Intervals of Increase or Decrease f9sxd −sx 2 2 1ds4xd 2 2x 2 2x sx 2 2 1d2 − 24x sx 2 2 1d2 Since f9sxd . 0 when x , 0 sx ± 21d and f9sxd , 0 when x . 0 sx ± 1d, f is increasing on s2`, 21d and s21, 0d and decreasing on s0, 1d and s1, `d. F. Local Maximum or Minimum Values The only critical number is x −0. Since f9 changes from positive to negative at 0, fs0d −0 is a local maximum by the First Derivative Test. G.	Concavity and Points of Inflection f 0sxd −sx 2 2 1d2s24d 1 4x 2sx 2 2 1d2x sx 2 2 1d4 −12x 2 1 4 sx 2 2 1d3 Since 12x 2 1 4 . 0 for all x, we have f 0sxd . 0 &? x 2 2 1 . 0 &? |x| . 1 and f 0sxd , 0 &? |x| , 1. Thus the curve is concave upward on the intervals s2`, 21d and s1, `d and concave downward on s21, 1d. It has no point of inflection because 1 and 21 are not in the domain of f. H. Sketch the Curve Using the information in E – G, we finish the sketch in Figure 6. n

EXAMPLE 2 Sketch the graph of fsxd − x 2 sx 1 1 .

A. Domain The domain is hx | x 1 1 . 0j −hx | x . 21j −s21, `d. x=1 x=_1 y=2

x y

0

FIGURE 5 Preliminary sketch

We have shown the curve approaching its horizontal asymptote from above in Figure 5. This is confirmed by the intervals of increase and decrease.

x=1 x=_1 y=2

x y

0

FIGURE 6 Finished sketch of y − 2x 2 x 2 2 1

B. Intercepts The x- and y-intercepts are both 0. C. Symmetry None D. Asymptotes Since

lim x l ` x 2 sx 1 1 −`

there is no horizontal asymptote. Since sx 1 1 l 0 as x l 211 and fsxd is always positive, we have

lim x l 211 x 2 sx 1 1 −`

and so the line x −21 is a vertical asymptote. E. Intervals of Increase or Decrease f9sxd −sx 1 1 s2xd 2 x 2 1y(2sx 1 1) x 1 1 −3x 2 1 4x 2sx 1 1d3y2 −xs3x 1 4d 2sx 1 1d3y2 We see that f9sxd −0 when x −0 (notice that 24 3 is not in the domain of f ), so the only critical number is 0. Since f9sxd , 0 when 21 , x , 0 and f9sxd . 0 when x . 0, f is decreasing on s21, 0d and increasing on s0, `d. F. Local Maximum or Minimum Values Since f9s0d −0 and f9 changes from negative to positive at 0, fs0d −0 is a local (and absolute) minimum by the First Derivative Test. G.	Concavity and Points of Inflection f 0sxd −2sx 1 1d3y2s6x 1 4d 2 s3x 2 1 4xd3sx 1 1d1y2 4sx 1 1d3 −3x 2 1 8x 1 8 4sx 1 1d5y2

Note that the denominator is always positive. The numerator is the quadratic 3x 2 1 8x 1 8, which is always positive because its discriminant is b 2 2 4ac −232, which is negative, and the coefficient of x 2 is positive. Thus f 0sxd . 0 for all x in the domain of f, which means that f is concave upward on s21, `d and there is no point of inflection. H.	Sketch the Curve The curve is sketched in Figure 7. n

EXAMPLE 3 Sketch the graph of fsxd −xe x. A. Domain The domain is R. B. Intercepts The x- and y-intercepts are both 0. C. Symmetry None D. Asymptotes Because both x and e x become large as x l `, we have lim x l ` xe x −`. As x l 2`, however, e x l 0 and so we have an indeterminate product that requires the use of l’Hospital’s Rule:

lim x l2` xe x −lim x l2` x e2x −lim x l2` 1 2e2x −lim x l2`s2e xd −0

Thus the x-axis is a horizontal asymptote. x=_1 x y

0 œ„„„„ y= ≈ x+1

FIGURE 7

E. Intervals of Increase or Decrease f9sxd −xe x 1 e x −sx 1 1de x Since e x is always positive, we see that f9sxd . 0 when x 1 1 . 0, and f9sxd , 0 when x 1 1 , 0. So f is increasing on s21, `d and decreasing on s2`, 21d. F. Local Maximum or Minimum Values Because f9s21d −0 and f9 changes from negative to positive at x −21, fs21d −2e21 < 20.37 is a local (and absolute) minimum. G. Concavity and Points of Inflection f0sxd −sx 1 1de x 1 e x −sx 1 2de x Since f 0sxd . 0 if x . 22 and f 0sxd , 0 if x , 22, f is concave upward on s22, `d and concave downward on s2`, 22d. The inflection point is s22, 22e22d < s22, 20.27d. H. Sketch the Curve We use this information to sketch the curve in Figure 8. n

EXAMPLE 4 Sketch the graph of fsxd − cos x 2 1 sin x . A. Domain The domain is R. B. Intercepts The y-intercept is fs0d −1 2. The x-intercepts occur when cos x −0, that is, x −sy2d 1 n, where n is an integer. C. Symmetry f is neither even nor odd, but fsx 1 2d −fsxd for all x and so f is periodic and has period 2. Thus, in what follows, we need to consider only 0 < x < 2 and then extend the curve by translation in part H. D. Asymptotes None E. Intervals of Increase or Decrease

f9sxd −s2 1 sin xds2sin xd 2 cos x scos xd s2 1 sin xd2 −2 2 sin x 1 1 s2 1 sin xd2 The denominator is always positive, so f9sxd . 0 when 2 sin x 1 1 , 0 &? sin x , 21 2 &? 7y6 , x , 11y6. So f is increasing on s7y6, 11y6d and decreasing on s0, 7y6d and s11y6, 2d. F. Local Maximum or Minimum Values From part E and the First Derivative Test, we see that the local minimum value is fs7y6d −21ys3 and the local maximum value is fs11y6d −1ys3 . G. Concavity and Points of Inflection If we use the Quotient Rule again and simplify, we get f 0sxd −2 2 cos x s1 2 sin xd s2 1 sin xd3 Because s2 1 sin xd3 . 0 and 1 2 sin x > 0 for all x, we know that f 0sxd . 0 when cos x , 0, that is, y2 , x , 3y2. So f is concave upward on sy2, 3y2d and concave downward on s0, y2d and s3y2, 2d. The inflection points are sy2, 0d and s3y2, 0d. x y

1 _1 _2 y=x´

(_1, _1/e)

FIGURE 8

H.	Sketch the Curve The graph of the function restricted to 0 < x < 2 is shown in Figure 9. Then we extend it, using periodicity, to arrive at the graph in Figure 10.

y

π | π | x 2 1 2

2π 3π 2 ” , ’ 11π 6 1 œ„3

- ” 7π 6 1 œ„3 , ’ y

_π | π | x 1 2

2π 3π

EXAMPLE 5 Sketch the graph of y −lns4 2 x 2d. A. Domain The domain is hx | 4 2 x 2 . 0j −hx | x 2 , 4j −hx | |x| , 2j −s22, 2d B. Intercepts The y-intercept is fs0d −ln 4. To find the x-intercept we set y −lns4 2 x 2d −0 We know that ln 1 −0, so we have 4 2 x 2 −1 ? x 2 −3 and therefore the x-intercepts are 6s3 . C .	Symmetry Since fs2xd −fsxd, f is even and the curve is symmetric about the y-axis. D. Asymptotes We look for vertical asymptotes at the endpoints of the domain. Since 4 2 x 2 l 01 as x l 22 and also as x l 221, we have

lim x l 22 lns4 2 x 2d −2` lim x l 221 lns4 2 x 2d −2`

Thus the lines x −2 and x −22 are vertical asymptotes. E . Intervals of Increase or Decrease

f9sxd − 22x 4 2 x 2 Since f9sxd . 0 when 22 , x , 0 and f9sxd , 0 when 0 , x , 2, f is increasing on s22, 0d and decreasing on s0, 2d. F . Local Maximum or Minimum Values The only critical number is x −0. Since f9 changes from positive to negative at 0, fs0d −ln 4 is a local maximum by the First Derivative Test. G.	Concavity and Points of Inflection f 0sxd −s4 2 x 2ds22d 1 2xs22xd s4 2 x 2d2 −28 2 2x 2 s4 2 x 2d2 Since f 0sxd , 0 for all x, the curve is concave downward on s22, 2d and has no inflection point. H.	Sketch the Curve Using this information, we sketch the curve in Figure 11. n FIGURE 9 | FIGURE 10 | n

0 y

x {œ„3, 0} {_œ„3, 0} x=2 x=_2 (0, ln 4)

FIGURE 11 y −lns4 2 x 2d

■Slant Asymptotes Some curves have asymptotes that are oblique, that is, neither horizontal nor vertical. If

lim x l ` f fsxd 2 smx 1 bdg −0

where m ± 0, then the line y −mx 1 b is called a slant asymptote because the ver­ tical distance between the curve y −fsxd and the line y −mx 1 b approaches 0, as in Fig­ure 12. (A similar situation exists if we let x l 2`.) In the case of rational functions, slant asymp­totes occur when the degree of the numerator is one more than the degree of the denominator. In such a case the equation of the slant asymptote can be found by long division as in the following example.

EXAMPLE 6 Sketch the graph of fsxd − x 3 x 2 1 1. A. Domain The domain is R. B. Intercepts The x- and y-intercepts are both 0. C. Symmetry Since fs2xd −2fsxd, f is odd and its graph is symmetric about the origin. D. Asymptotes Since x 2 1 1 is never 0, there is no vertical asymptote. Since fsxd l ` as x l ` and fsxd l 2` as x l 2`, there is no horizontal asymptote. But long division gives

fsxd − x 3 x 2 1 1 −x 2 x x 2 1 1

This equation suggests that y −x is a candidate for a slant asymptote. In fact,

fsxd 2 x −2 x x 2 1 1 −2 1 x 1 1 1 x 2 l 0 as x l 6`

So the line y −x is indeed a slant asymptote. E. Intervals of Increase or Decrease

f9sxd −sx 2 1 1ds3x2d 2 x 3 2x sx 2 1 1d2 −x 2sx 2 1 3d sx 2 1 1d2

Since f9sxd . 0 for all x (except 0), f is increasing on s2`, `d. F. Local Maximum or Minimum Values Although f9s0d −0, f9 does not change sign at 0, so there is no local maximum or minimum. G. Concavity and Points of Inflection

f 0sxd −sx 2 1 1d2s4x3 1 6xd 2 sx 4 1 3x 2d 2sx 2 1 1d2x sx 2 1 1d4 −2xs3 2 x 2d sx 2 1 1d3 y=ƒ

x y

0 y=mx+b ƒ-(mx+b)

FIGURE 12

Since f 0sxd −0 when x −0 or x −6s3 , we set up the following chart:

Interval | x | 3 2 x 2 | sx 2 1 1d3 | f 0sxd | f

x , 2s3 | 2 | 2 | 1 | 1 | CU on (2`, 2s3 | ) 2s3 | , x , 0 | 2 | 1 | 1 | 2 | CD on (2s3 | , 0) 0 , x , s3 | 1 | 1 | 1 | 1 | CU on (0, s3 | ) x . s3 | 1 | 2 | 1 | 2 | CD on (s3 | , `)

The points of inflection are (2s3 , 23 | 4 s3 | ), s0, 0d, and (s3 | , 3 | 4s3 | ). H.	Sketch the Curve The graph of f is sketched in Figure 13. n y=x ”_œ„3, _ ’ 3œ„3 4 inflection points y= ˛ ≈+1

x y

0 ”œ„3, ’ 3œ„3 4

FIGURE 13

4.5 Exercises

1–54 Use the guidelines of this section to sketch the curve. 1. y −x 3 1 3x2 2. y −2x 3 2 12x 2 1 18x 3. y −x 4 2 4x 4. y −x 4 2 8x 2 1 8 5. y −xsx 2 4d3 6. y −x 5 2 5x 7. y −1 | 5x 5 2 8 | 3x 3 1 16x | 8. y −s4 2 x 2d5

9. y −2x 1 3 x 1 2 10. y −x 2 1 5x 25 2 x2

11. y − x 2 x 2 2 2 3x 1 x 2 12. y −1 1 1 x 1 1 x 2

13. y − x x 2 2 4 14. y − 1 x 2 2 4

15. y − x 2 x 2 1 3 16. y −sx 2 1d2 x 2 1 1 17. y −x 2 1 x 2 18. y − x x 3 2 1

19. y − x3 x3 1 1 20. y − x 3 x 2 2 21. y −sx 2 3dsx | 22. y −sx 2 4ds | 3 x

23. y −sx 2 1 x 2 2 24. y −sx 2 1 x 2 x

25. y − x sx 2 1 1 26. y −xs2 2 x 2

27. y −s1 2 x 2 x 28. y − x sx 2 2 1 29. y −x 2 3x1y3 30. y −x 5y3 2 5x 2y3 31. y −s | 3 x 2 2 1 | 32. y −s | 3 x 3 1 1 33. y −sin3x 34. y −x 1 cos x 35. y −x tan x, 2y2 , x , y2 36. y −2x 2 tan x, 2y2 , x , y2 37. y −sin x 1 s3 cos x, 22 < x < 2 38. y −csc x 2 2sin x, 0 , x ,

39. y − sin x 1 1 cos x 40. y − sin x 2 1 cos x 41. y −arctanse xd 42. y −s1 2 xde x 43. y −1ys1 1 e 2xd 44. y −e2x sin x, 0 < x < 2 45. y −1 x 1 ln x 46. y −x sln xd2

47. y −s1 1 e xd22 48. y −e xyx 2 49. y −lnssin xd 50. y −lns1 1 x3d

51. y −xe21yx 52. y −ln x x 2

53. y −earctan x 54. y −tan21S x 2 1 x 1 1D 55–58 The graph of a function f is shown. (The dashed lines indicate horizontal asymptotes.) Find each of the following for the given function t. (a) The domains of t and t9 (b) The critical numbers of t (c) The approximate value of t9s6d

(d) All vertical and horizontal asymptotes of t

1 y

0 x f

1

55. tsxd −sf sxd | 56. tsxd −s | 3 f sxd 57. tsxd −| f sxd| 58. tsxd −1yf sxd

59. In the theory of relativity, the mass of a particle is

m − m0 s1 2 v 2yc 2 where m0 is the rest mass of the particle, m is the mass when the particle moves with speed v relative to the observer, and c is the speed of light. Sketch the graph of m as a function of v. 60. In the theory of relativity, the energy of a particle is E −sm0 2c 4 1 h2c 2y2

where m0 is the rest mass of the particle,  is its wave length, and h is Planck’s constant. Sketch the graph of E as a function of . What does the graph say about the energy? 61. A model for the spread of a rumor is given by the equation

pstd − 1 1 1 ae2kt where pstd is the proportion of the population that knows the rumor at time t and a and k are positive constants. (a) When will half the population have heard the rumor? (b) When is the rate of spread of the rumor greatest? (c) Sketch the graph of p. 62. A model for the concentration at time t of a drug injected into the bloodstream is Cstd −Kse2at 2 e2btd

where a, b, and K are positive constants and b . a. Sketch the graph of the concentration function. What does the graph tell us about how the concentration varies as time passes? 63. The figure shows a beam of length L embedded in concrete walls. If a constant load W is distributed evenly along its length, the beam takes the shape of the deflection curve

y −2 W | 24EI x 4 1 WL | 12EI x 3 2 WL2 24EI x 2

where E and I are positive constants. (E is Young’s modulus of elasticity and I is the moment of inertia of a crossetch the graph of the deflection

W y

0 L

64. Coulomb’s Law states that the force of attraction between two charged particles is directly proportional to the product of the charges and inversely proportional to the square of the distance between them. The figure shows particles with charge 1 located at positions 0 and 2 on a coordinate line and a particle with charge 21 at a position x between them. It follows from Coulomb’s Law that the net force acting on the middle particle is

Fsxd −2 k x 2 1 k sx 2 2d2 0 , x , 2

where k is a positive constant. Sketch the graph of the net force function. What does the graph say about the force?

x 0 | x | 2 +1 | _1 | +1

65–68 Find an equation of the slant asymptote. Do not sketch the curve. 65. y −x2 1 1 x 1 1 66. y −4x 3 2 10x 2 2 11x 1 1 x 2 2 3x 67. y −2x 3 2 5x 2 1 3x x 2 2 x 2 2 68. y −26x 4 1 2x3 1 3 2x 3 2 x

69–74 Use the guidelines of this section to sketch the curve. In guideline D, find an equation of the slant asymptote.

69. y − x 2 x 2 1 70. y −1 1 5x 2 2x 2 x 2 2 71. y −x 3 1 4 x 2 72. y − x 3 sx 1 1d2

73. y −1 1 1 | 2x 1 e2x | 74. y −1 2 x 1 e11xy3

75. Show that the curve y −x 2 tan21x has two slant asymptotes: y −x 1 y2 and y −x 2 y2. Use this fact to help sketch the curve. 76. Show that the curve y −sx2 1 4x has two slant asymptotes: y −x 1 2 and y −2x 2 2. Use this fact to help sketch the curve. 77. Show that the lines y −sbyadx and y −2sbyadx are slant asymptotes of the hyperbola sx 2ya 2d 2 sy 2yb 2d −1.
