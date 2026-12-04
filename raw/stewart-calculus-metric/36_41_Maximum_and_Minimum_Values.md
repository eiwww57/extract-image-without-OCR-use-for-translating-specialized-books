# 4.1 Maximum and Minimum Values

Maximum and Minimum Values

Some of the most important applications of differential calculus are optimization problems, in which we are required to find the optimal (best) way of doing something. Here are examples of such problems that we will solve in this chapter:

● What is the shape of a can that minimizes manufacturing costs? ● What is the maximum acceleration of a spacecraft? (This is an important question for the astronauts who have to withstand the effects of acceleration.) ● What is the radius of a contracted windpipe that expels air most rapidly during a cough? ● At what angle should blood vessels branch so as to minimize the energy expended by the heart in pumping blood?

These problems can be reduced to finding the maximum or minimum values of a function. Let’s first explain exactly what we mean by maximum and minimum values.

■ Absolute and Local Extreme Values We see that the highest point on the graph of the function f shown in Figure 1 is the point s3, 5d. In other words, the largest value of f is fs3d −5. Likewise, the smallest value is fs6d −2. We say that fs3d −5 is the absolute maximum of f and fs6d −2 is the absolute minimum. In general, we use the following definition.

1

An absolute maximum or minimum is sometimes called a global maximum or minimum. The maximum and minimum values of f are called extreme values of f. Figure 2 shows the graph of a function f with absolute maximum at d and absolute minimum at a. Note that sd, fsddd is the highest point on the graph and sa, fsadd is the lowest point. In Figure 2, if we consider only values of x near b [for instance, if we restrict our attention to the interval sa, cd], then fsbd is the largest of those values of fsxd and is called a local maximum value of f. Likewise, fscd is called a local minimum value of f because fscd < fsxd for x near c [in the interval sb, dd, for instance]. The function f also has a local minimum at e. In general, we have the following definition.

2

In Definition 2 (and elsewhere), if we say that something is true near c, we mean that it is true on some open interval containing c. (Thus a local maximum or minimum can’t occur at an endpoint.) For instance, in Figure 3 we see that fs4d −5 is a local minimum because it’s the smallest value of f on the interval I. It’s not the absolute minimum because fsxd takes on smaller values when x is near 12 (in the interval K, for instance). In fact fs12d −3 is both a local minimum and the absolute minimum. Similarly, fs8d −7 is a local maximum, but not the absolute maximum because f takes on larger values near 1. 4.1

FIGURE 1 y

0 x 2 4

2 | 4 | 6

f(a) f(d)

b x y

a | 0 | c | d | e

FIGURE 2 Abs min f sad, abs max f sdd, loc min f scd, f sed, loc max f sbd, f sdd

FIGURE 3 loc min loc max loc and abs min

I | J | K y

x 0 2 4 6

4 | 8 | 12 Definition Let c be a number in the domain D of a function f. Then fscd is the ●absolute maximum value of f on D if fscd > fsxd for all x in D. ●absolute minimum value of f on D if fscd < fsxd for all x in D.

Definition The number fscd is a ●local maximum value of f if fscd > fsxd when x is near c. ●local minimum value of f if fscd < fsxd when x is near c.

EXAMPLE 1 The graph of the function fsxd −3x 4 2 16x 3 1 18x 2 21 < x < 4

is shown in Figure 4. You can see that fs1d −5 is a local maximum, whereas the absolute maximum is fs21d −37. (This absolute maximum is not a local maximum because it occurs at an endpoint.) Also, fs0d −0 is a local minimum and fs3d −227 is both a local and an absolute minimum. Note that f has neither a local nor an absolute maximum at x −4. n

EXAMPLE 2 The function fsxd −cos x takes on its (local and absolute) maximum value of 1 infinitely many times, because cos 2n −1 for any integer n and 21 < cos x < 1 for all x. (See Figure 5.) Likewise, coss2n 1 1d −21 is its minimum value, where n is any integer.

0 y

x Local and absolute maximum

Local and absolute minimum π | 2π | 3π

 n

EXAMPLE 3 If fsxd −x 2, then fsxd > fs0d because x 2 > 0 for all x. Therefore fs0d −0 is the absolute (and local) minimum value of f. This corresponds to the fact that the origin is the lowest point on the parabola y −x 2. (See Figure 6.) However, there is no highest point on the parabola and so this function has no maximum value. n

EXAMPLE 4 From the graph of the function fsxd −x 3, shown in Figure 7, we see that this function has neither an absolute maximum value nor an absolute minimum value. In fact, it has no local extreme values either. n

We have seen that some functions have extreme values, whereas others do not. The following theorem gives conditions under which a function is guaranteed to possess extreme values.

3 The Extreme Value Theorem If f is continuous on a closed interval fa, bg, then f attains an absolute maximum value fscd and an absolute minimum value fsdd at some numbers c and d in fa, bg.

The Extreme Value Theorem is illustrated in Figure 8. Note that an extreme value can be taken on more than once. Although the Extreme Value Theorem is intuitively very plausible, it is difficult to prove and so we omit the proof.

x y

0 | a | c | d | b | x y

x | 0 | a | c¡ | d | c™ | b y

0 | a | c | d=b FIGURE 5 y −cos x

x y

0 y=≈

FIGURE 6 Mimimum value 0, no maximum

FIGURE 7 No mimimum, no maximum x y

0 y=˛

FIGURE 8 Functions continuous on a closed interval always attain extreme values. (_1, 37)

_1 | 1 | 2 | 3 | 4 | 5

(3, _27) (1, 5) y

x y=3x$-16˛+18≈

FIGURE 4

Figures 9 and 10 show that a function need not possess extreme values if either hypothe­sis (continuity or closed interval) is omitted from the Extreme Value Theorem.

1

x y

0

FIGURE 10 This continuous function g has no maximum or minimum. 2 1

x y

0

FIGURE 9 This function has minimum value f(2)=0, but no maximum value. 2 3

f g

The function f whose graph is shown in Figure 9 is defined on the closed interval [0, 2] but has no maximum value. (Notice that the range of f is [0, 3d. The function takes on val­ues arbitrarily close to 3, but never actually attains the value 3.) This does not contradict the Extreme Value Theorem because f is not continuous. [Nonetheless, a discontinuous function could have maximum and minimum values. See Exercise 13(b).] The function t shown in Figure 10 is continuous on the open interval s0, 2d but has neither a maximum nor a minimum value. [The range of t is s1, `d. The function takes on arbitrarily large values.] This does not contradict the Extreme Value Theorem because the interval s0, 2d is not closed.

■ Critical Numbers and the Closed Interval Method The Extreme Value Theorem says that a continuous function on a closed interval has a maximum value and a minimum value, but it does not tell us how to find these extreme values. Notice in Figure 8 that the absolute maximum and minimum values that are between a and b occur at local maximum or minimum values, so we start by looking for local extreme values. Figure 11 shows the graph of a function f with a local maximum at c and a local minimum at d. It appears that at the maximum and minimum points the tangent lines are hor­izontal and therefore each has slope 0. We know that the derivative is the slope of the tan­gent line, so it appears that f9scd −0 and f9sdd −0. The following theorem says that this is always true for differentiable functions.

4 Fermat’s Theorem If f has a local maximum or minimum at c, and if f9scd exists, then f9scd −0.

PROOF Suppose, for the sake of definiteness, that f has a local maximum at c. Then, according to Definition 2, fscd > fsxd if x is sufficiently close to c. This implies that if h is sufficiently close to 0, with h being positive or negative, then f scd > f sc 1 hd and therefore 5 f sc 1 hd 2 f scd < 0 0 | c | d | x y {c, f(c)}

{d, f(d)}

FIGURE 11

We can divide both sides of an inequality by a positive number. Thus, if h . 0 and h is sufficiently small, we have

f sc 1 hd 2 f scd h < 0

Taking the right-hand limit of both sides of this inequality (using Theorem 2.3.2), we get

lim hl 01 fsc 1 hd 2 fscd h < lim h l 01 0 −0

But since f9scd exists, we have

f9scd −lim h l 0 fsc 1 hd 2 fscd h −lim h l 01 fsc 1 hd 2 fscd h

and so we have shown that f9scd < 0. If h , 0, then the direction of the inequality (5) is reversed when we divide by h:

fsc 1 hd 2 fscd h > 0

So, taking the left-hand limit, we have

f9scd −lim h l 0 fsc 1 hd 2 fscd h −lim h l 02 fsc 1 hd 2 fscd h > 0

We have shown that f9scd > 0 and also that f9scd < 0. Since both of these inequalities must be true, the only possibility is that f9scd −0. We have proved Fermat’s Theorem for the case of a local maximum. The case of a local minimum can be proved in a similar manner, or see Exercise 81 for an alternate method. ■

The following examples caution us against reading too much into Fermat’s Theorem: we can’t expect to locate extreme values simply by setting f9sxd −0 and solving for x.

EXAMPLE 5 If fsxd −x 3, then f 9sxd −3x 2, so f9s0d −0. But f has no maximum or minimum at 0, as you can see from its graph in Figure 12. (Or observe that x 3 . 0 for x . 0 but x 3 , 0 for x , 0.) The fact that f9s0d −0 simply means that the curve y −x 3 has a horizontal tangent at s0, 0d. Instead of having a maximum or minimum at s0, 0d, the curve crosses its horizontal tangent there. n

EXAMPLE 6 The function fsxd −|x| has its (local and absolute) minimum value at 0, but that value can’t be found by setting f9sxd −0 because, as was shown in Example 2.8.5, f9s0d does not exist. (See Figure 13.) n

WARNING Examples 5 and 6 show that we must be careful when using Fermat’s Theorem. Example 5 demonstrates that even when f9scd −0 there need not be a maximum or minimum at c. (In other words, the converse of Fermat’s Theorem is false in general.) Fur­thermore, there may be an extreme value even when f9scd does not exist (as in Example 6). Fermat’s Theorem does suggest that we should at least start looking for extreme values of f at the numbers c where f9scd −0 or where f9scd does not exist. Such numbers are given a special name. FIGURE 12 If f sxd −x 3, then f 9s0d −0, but f has no maximum or minimum. y=˛

x y

0

FIGURE 13 If f sxd −| x|, then f s0d −0 is a minimum value, but f 9s0d does not exist. x 0 y=|x| y Fermat Fermat’s Theorem is named after Pierre Fermat (1601–1665), a French lawyer who took up mathematics as a hobby. Despite his amateur status, Fermat was one of the two inventors of analytic geometry (Descartes was the other). His methods for finding tangents to curves and maximum and minimum values (before the invention of limits and derivatives) made him a forerunner of Newton in the creation of differ­ential calculus.

6

EXAMPLE 7 Find the critical numbers of (a) fsxd −x 3 2 3x 2 1 1 and (b) fsxd −x 3y5s4 2 xd. SOLUTION (a) The derivative of f is f9sxd −3x 2 2 6x −3xsx 2 2d. Since f9sxd exists for all x, the only critical numbers of f occur when f9sxd −0, that is, when x −0 or x −2. (b) First note that the domain of f is R. The Product Rule gives

f9sxd −x 3y5s21d 1 s4 2 xd(3 5 x22y5) −2x 3y5 1 3s4 2 xd 5x 2 y5 −25x 1 3s4 2 xd 5x 2y5 −12 2 8x 5x 2y5 [The same result could be obtained by first writing fsxd −4x 3y5 2 x 8y5.] Therefore f9sxd −0 if 12 2 8x −0, that is, x −3 2, and f9sxd does not exist when x −0. Thus the critical numbers are 3 2 and 0. n

In terms of critical numbers, Fermat’s Theorem can be rephrased as follows (compare Definition 6 with Theorem 4):

7 If f has a local maximum or minimum at c, then c is a critical number of f.

To find an absolute maximum or minimum of a continuous function on a closed interval, we note that either it is local [in which case it occurs at a critical number by (7)] or it occurs at an endpoint of the interval, as we see from the examples in Figure 8. Thus the following three-step procedure always works.

The Closed Interval Method To find the absolute maximum and minimum values of a continuous function f on a closed interval fa, bg: 1. Find the values of f at the critical numbers of f in sa, bd. 2. Find the values of f at the endpoints of the interval. 3. The largest of the values from Steps 1 and 2 is the absolute maximum value; the smallest of these values is the absolute minimum value.

EXAMPLE 8 Find the absolute maximum and minimum values of the function fsxd −x 3 2 3x 2 1 1 21 2 < x < 4 SOLUTION Since f is continuous on f21 2, 4g, we can use the Closed Interval Method. In Example 7(a) we found the critical numbers x −0 and x −2. Notice that each of these critical numbers lies in the interval (21 2, 4). The values of f at these critical numbers are fs0d −1 fs2d −23 The values of f at the endpoints of the interval are f (21 | 2) −1 | 8 fs4d −17 Figure 14 shows a graph of the function f in Example 7(b). It supports our answer because there is a horizontal tangent when x −1.5 fwhere f 9sxd −0g and a vertical tangent when x −0 fwhere f 9sxd is undefinedg.

3.5

_2 _0.5 5

FIGURE 14 Definition A critical number of a function f is a number c in the domain of f such that either f9scd −0 or f9scd does not exist.

Comparing these four numbers, we see that the absolute maximum value is fs4d −17 and the absolute minimum value is fs2d −23. In this example the absolute maximum occurs at an endpoint, whereas the absolute minimum occurs at a critical number. The graph of f is sketched in Figure 15. n

With graphing software or a graphing calculator it is possible to estimate maximum and minimum values very easily. But, as the next example shows, calculus is needed to find the exact values.

EXAMPLE 9 (a) Use a calculator or computer to estimate the absolute minimum and maximum values of the function fsxd −x 2 2 sin x, 0 < x < 2. (b) Use calculus to find the exact minimum and maximum values.

SOLUTION (a) Figure 16 shows a graph of f in the viewing rectangle f0, 2g by f21, 8g. The absolute maximum value is about 6.97 and it occurs when x < 5.24. Similarly, the absolute minimum value is about 20.68 and it occurs when x < 1.05. It is possible to get more accurate numerical estimates, but for exact values we must use calculus. (b) The function fsxd −x 2 2 sin x is continuous on f0, 2g. Since f9sxd −1 2 2 cos x, we have f9sxd −0 when cos x −1 2 and this occurs when x −y3 or 5y3. The values of f at these critical numbers are

fsy3d − | 3 2 2 sin | 3 − 3 2 s3 < 20.684853

and fs5y3d −5 | 3 2 2 sin 5 | 3 −5 3 1 s3 < 6.968039

The values of f at the endpoints are fs0d −0 fs2d −2 < 6.28 Comparing these four numbers and using the Closed Interval Method, we see that the absolute minimum value is fsy3d −y3 2 s3 and the absolute maximum value is fs5y3d −5y3 1 s3 . The values from part (a) serve as a check on our work. n

EXAMPLE 10 The Hubble Space Telescope was deployed on April 24, 1990, by the space shuttle Discovery. A model for the velocity of the shuttle during this mission, from liftoff at t −0 until the solid rocket boosters were jettisoned at t −126 seconds, is given by vstd −0.000397t 3 2 0.02752t 2 1 7.196t 2 0.9397 (in meters per second). Using this model, estimate the absolute maximum and minimum values of the acceleration of the shuttle between liftoff and the jettisoning of the boosters.

SOLUTION We are asked for the extreme values not of the given velocity function, but rather of the acceleration function. So we first need to differentiate to find the acceleration: astd −v9std −d dt s0.000397t 3 2 0.02752t 2 1 7.196t 2 0.9397d −0.001191t 2 2 0.05504t 1 7.196 5 10 20

_5 15

1 2 3 4 (4, 17)

(2, _3) _1 y=˛-3≈+1

x y

0

FIGURE 15

0 8

_1 2π

FIGURE 16

NASA

We now apply the Closed Interval Method to the continuous function a on the interval 0 < t < 126. Its derivative is

a9std −0.0023808t 2 0.05504

The only critical number occurs when a9std −0:

t1 − 0.05504 0.0023808 < 23.12

Evaluating astd at the critical number and at the endpoints, we have

as0d −7.196 ast1d 5 as23.12d 5 6.56 as126d < 19.16

So the maximum acceleration is about 19.16 mys2 and the minimum acceleration is about 6.56 mys2. n

4.1 Exercises

1. Explain the difference between an absolute minimum and a local minimum.

2. Suppose f is a continuous function defined on a closed interval fa, bg. (a) What theorem guarantees the existence of an absolute max­imum value and an absolute minimum value for f ? (b) What steps would you take to find those maximum and minimum values?

3–4 For each of the numbers a, b, c, d, r, and s, state whether the function whose graph is shown has an absolute maximum or minimum, a local maximum or minimum, or neither a maximum nor a minimum. 3.

x y

0 | a | b | c | d | r | s

4.

x y

0 | a | b | c | d | r | s 5–6 Use the graph to state the absolute and local maximum and minimum values of the function. 5. y

0 x y=ƒ 1 1 6. y

0 x y=©

1 1

7–10 Sketch the graph of a function f that is continuous on [1, 5] and has the given properties. 7. Absolute maximum at 5, absolute minimum at 2, local maximum at 3, local minima at 2 and 4 8. Absolute maximum at 4, absolute minimum at 5, local maximum at 2, local minimum at 3 9. Absolute minimum at 3, absolute maximum at 4, local maximum at 2 10. Absolute maximum at 2, absolute minimum at 5, 4 is a critical number but there is no local maximum or minimum there.

11. (a) Sketch the graph of a function that has a local maximum at 2 and is differentiable at 2. (b) Sketch the graph of a function that has a local maximum at 2 and is continuous but not differentiable at 2. (c) Sketch the graph of a function that has a local maximum at 2 and is not continuous at 2.

45. f s d −2 cos 1 sin2 46. pstd −te 4t 47. tsxd −x 2 ln x 48. Bsud −4 tan21u 2 u

49–50 A formula for the derivative of a function f is given. How many critical numbers does f have?

49. f 9sxd −5e20.1 | x| sinx 2 1 50. f 9sxd −100 cos2x 10 1 x 2 2 1

51–66 Find the absolute maximum and absolute minimum values of f on the given interval. 51. f sxd −12 1 4x 2 x 2, f0, 5g 52. f sxd −5 1 54x 2 2x 3, f0, 4g 53. f sxd −2x 3 2 3x 2 2 12x 1 1, f22, 3g 54. f sxd −x 3 2 6x 2 1 5, f23, 5g 55. f sxd −3x 4 2 4x 3 2 12x 2 1 1, f22, 3g 56. f std −st 2 2 4d3, f22, 3g 57. f sxd −x 1 1 x , f0.2, 4g

58. f sxd − x x 2 2 x 1 1, f0, 3g 59. f std −t 2 s 3 t , f21, 4g

60. f sxd − e x 1 1 x 2 , [0, 3] 61. f std −2cos t 1 sin 2t, f0, y2g 62. f s d −1 1 cos2 , [y4, ] 63. f sxd −x22 ln x, f 1 2, 4g 64. f sxd −xe xy2, f23, 1g 65. f sxd −lnsx 2 1 x 1 1d, f21, 1g 66. f sxd −x 2 2 tan21x, f0, 4g

67. If a and b are positive numbers, find the maximum value of f sxd −x as1 2 xdb, 0 < x < 1. 68. Use a graph to estimate the critical numbers of f sxd −|1 1 5x 2 x 3| correct to one decimal place. 69–72 (a) Use a graph to estimate the absolute maximum and minimum values of the function to two decimal places. (b) Use calculus to find the exact maximum and minimum values. 69. f sxd −x 5 2 x 3 1 2, 21 < x < 1 70. f sxd −e x 1 e22x, 0 < x < 1 71. f sxd −xsx 2 x 2 72. f sxd −x 2 2 cos x, 22 < x < 0 ;

;

; 12. (a) Sketch the graph of a function on [21, 2] that has an absolute maximum but no local maximum. (b) Sketch the graph of a function on [21, 2] that has a local maximum but no absolute maximum.

13. (a) Sketch the graph of a function on [21, 2] that has an absolute maximum but no absolute minimum. (b) Sketch the graph of a function on [21, 2] that is discontinuous but has both an absolute maximum and an absolute minimum.

14. (a) Sketch the graph of a function that has two local maxima, one local minimum, and no absolute minimum. (b) Sketch the graph of a function that has three local minima, two local maxima, and seven critical numbers. 15–28 Sketch the graph of f by hand and use your sketch to find the absolute and local maximum and minimum values of f. (Use the graphs and transformations of Sections 1.2 and 1.3.) 15. f sxd −3 2 2x, x > 21 16. f sxd −x 2, 21 < x , 2 17. f sxd −1yx, x > 1 18. f sxd −1yx, 1 , x , 3 19. f sxd −sin x, 0 < x , y2 20. f sxd −sin x, 0 , x < y2 21. f sxd −sin x, 2y2 < x < y2 22. f std −cos t, 23y2 < t < 3y2 23. f sxd −ln x, 0 , x < 2 24. f sxd −| x| 25. f sxd −1 2 sx 26. f sxd −e x 27. f sxd −H x 2 2 2 3x if 21 < x < 0 if 0 , x < 1 28. f sxd −H 2x 1 1 4 2 2x if 0 < x , 1 if 1 < x < 3

29–48 Find the critical numbers of the function. 29. f sxd −3x 2 1 x 2 2 30. tsvd −v 3 2 12v 1 4 31. f sxd −3x 4 1 8x 3 2 48x 2 32. f sxd −2x 3 1 x 2 1 8x 33. tstd −t 5 1 5t 3 1 50t 34. Asxd −| 3 2 2x| 35. tsyd − y 2 1 y 2 2 y 1 1 36. hspd −p 2 1 p2 1 4 37. psxd −x 2 1 2 2x 2 1 38. qstd −t 2 1 9 t 2 2 9 39. hstd −t 3y4 2 2t 1y4 40. tsxd −s 3 4 2 x 2 41. Fsxd −x 4y5sx 2 4d2 42. hsxd −x21y3sx 2 2d 43. f sxd −x 1y3s4 2 xd2y3 44. f s d − 1 s2 cos

73. After an alcoholic beverage is consumed, the concentration of alcohol in the bloodstream (blood alcohol concentration, or BAC) surges as the alcohol is absorbed, followed by a gradual decline as the alcohol is metabolized. The function Cstd −0.135te22.802t models the average BAC, measured in gydL, of a group of eight male subjects t hours after rapid consumption of 15 mL of ethanol (corresponding to one alcoholic drink). What is the maximum average BAC during the first 3 hours? When does it occur? Source: Adapted from P. Wilkinson et al., “Pharmacokinetics of Ethanol after Oral Administration in the Fasting State,” Journal of Pharmacokinetics and Biopharmaceutics 5 (1977): 207–24. 74. After an antibiotic tablet is taken, the concentration of the antibiotic in the bloodstream is modeled by the function Cstd −8se20.4t 2 e20.6td where the time t is measured in hours and C is measured in mgymL. What is the maximum concentration of the antibiotic during the first 12 hours? 75. Between 0°C and 30°C, the volume V (in cubic centimeters) of 1 kg of water at a temperature T is given approximately by the formula V −999.87 2 0.06426T 1 0.0085043T 2 2 0.0000679T 3 Find the temperature at which water has its maximum density. 76. An object with weight W is dragged along a horizontal plane by a force acting along a rope attached to the object. If the rope makes an angle with the plane, then the magnitude of the force is

F − W sin 1 cos

where is a positive constant called the coefficient of friction and where 0 < < y2. Show that F is minimized when tan − . 77. The water level, measured in meters above mean sea level, of Lake Lanier in Georgia, USA, during 2012 can be modeled by the function Lstd −0.00439t 3 2 0.1273t 2 1 0.8239t 1 323.1 where t is measured in months since January 1, 2012. Estimate when the water level was highest during 2012. 78. In 1992 the space shuttle Endeavour was launched on mission STS-49 in order to install a new perigee kick motor in an Intelsat communications satellite. The table gives the velocity data for the shuttle between liftoff and the jettisoning of the solid rocket boosters. (a) Use a graphing calculator or computer to find the cubic polynomial that best models the velocity of the shuttle for the time interval t [ f0, 125g. Then graph this polynomial. (b) Find a model for the acceleration of the shuttle and use it to estimate the maximum and minimum values of the acceleration during the first 125 seconds.

Event | Time (s) | Velocity (mys)

Launch | 0 | 0 Begin roll maneuver | 10 | 56.4 End roll maneuver | 15 | 97.2 Throttle to 89% | 20 | 136.2 Throttle to 67% | 32 | 226.2 Throttle to 104% | 59 | 403.9 Maximum dynamic pressure | 62 | 440.4 Solid rocket booster separation 125 1265.2

79. When a foreign object lodged in the trachea forces a person to cough, the diaphragm thrusts upward, causing an increase in pressure in the lungs. This is accompanied by a contraction of the trachea, making a narrower channel for the expelled air to flow through. For a given amount of air to escape in a fixed time, it must move faster through the narrower channel than the wider one. The greater the velocity of the airstream, the greater the force on the foreign object. X-rays show that the radius of the circular tracheal tube contracts to about twothirds of its normal radius during a cough. According to a mathematical model of coughing, the velocity v of the airstream is related to the radius r of the trachea by the equation vsrd −ksr0 2 rdr 2 1 2r0 < r < r0 where k is a constant and r0 is the normal radius of the trachea. The restriction on r is due to the fact that the tracheal wall stiffens under pressure and a contraction greater than 1 2r0 is prevented (otherwise the person would suffocate). (a) Determine the value of r in the interval f 1 2r0 , r0g at which v has an absolute maximum. How does this compare with experimental evidence? (b) What is the absolute maximum value of v on the interval? (c) Sketch the graph of v on the interval f0, r0g. 80. Prove that the function f sxd −x 101 1 x 51 1 x 1 1 has neither a local maximum nor a local minimum. 81. (a) If f has a local minimum value at c, show that the function tsxd −2f sxd has a local maximum value at c. (b) Use part (a) to prove Fermat’s Theorem for the case in which f has a local minimum at c. 82. A cubic function is a polynomial of degree 3; that is, it has the form f sxd −ax 3 1 bx 2 1 cx 1 d, where a ± 0. (a) Show that a cubic function can have two, one, or no critical number(s). Give examples and sketches to illustrate the three possibilities. (b) How many local extreme values can a cubic function have?

APPLIED PROJECT The Calculus of Rainbows

APPLIED PROJECT THE CALCULUS OF RAINBOWS

Rainbows are created when raindrops scatter sunlight. They have fascinated mankind since ancient times and have inspired attempts at scientific explanation since the time of Aristotle. In this project we use the ideas of Descartes and Newton to explain the shape, location, and colors of rainbows.

1. The figure shows a ray of sunlight entering a spherical raindrop at A. Some of the light is reflected, but the line AB shows the path of the part that enters the drop. Notice that the light is refracted toward the normal line AO and in fact Snell’s Law says that sin −k sin , where is the angle of incidence,  is the angle of refraction, and k < 4 3 is the index of refraction for water. At B some of the light passes through the drop and is refracted into the air, but the line BC shows the part that is reflected. (The angle of incidence equals the angle of reflection.) When the ray reaches C, part of it is reflected, but for the time being we are more interested in the part that leaves the raindrop at C. (Notice that it is refracted away from the normal line.) The angle of deviation Ds d is the amount of clockwise rotation that the ray has undergone during this three-stage process. Thus Ds d −s 2 d 1 s 2 2d 1 s 2 d − 1 2 2 4 Show that the minimum value of the deviation is Ds d < 1388 and occurs when < 59.48. The significance of the minimum deviation is that when < 59.48 we have D9s d < 0, so DDyD < 0. This means that many rays with < 59.48 become deviated by approximately the same amount. It is the concentration of rays coming from near the direction of minimum deviation that creates the brightness of the primary rainbow. The figure at the left shows that the angle of elevation from the observer up to the highest point on the rainbow is 1808 2 1388 −428. (This angle is called the rainbow angle.)

2. Problem 1 explains the location of the primary rainbow, but how do we explain the colors? Sunlight comprises a range of wavelengths, from the red range through orange, yellow, green, blue, indigo, and violet. As Newton discovered in his prism experiments of 1666, the index of refraction is different for each color. (The effect is called dispersion.) For red light the refractive index is k < 1.3318, whereas for violet light it is k < 1.3435. By repeating the calculation of Problem 1 for these values of k, show that the rainbow angle is about 42.38 for the red bow and 40.68 for the violet bow. So the rainbow really consists of seven individual bows corresponding to the seven colors.

3. Perhaps you have seen a fainter secondary rainbow above the primary bow. That results from the part of a ray that enters a raindrop and is refracted at A, reflected twice (at B and C), and refracted as it leaves the drop at D (see the figure at the left). This time the deviation angle Ds d is the total amount of counterclockwise rotation that the ray undergoes in this four-stage process. Show that

Ds d −2 2 6 1 2

and Dsad has a minimum value when cos −Î k 2 2 1 8 å

å D(å) ∫ A from sun

Formation of the primary rainbow to observer C B O ∫ ∫

∫

rays from sun rays from sun

42° 138°

observer

Formation of the secondary rainbow D C

B A å

å ∫ ∫ ∫ ∫∫

∫ to observer

from sun

(continued )
