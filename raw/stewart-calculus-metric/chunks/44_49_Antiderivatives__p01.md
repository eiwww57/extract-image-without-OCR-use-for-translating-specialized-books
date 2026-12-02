# 4.9 Antiderivatives

why Newton’s method fails to find the solution no matter which initial approximation x1 ± 0 is used. Illustrate your explanation with a sketch. 35. (a) Use Newton’s method to find the critical numbers of the function f sxd −x 6 2 x 4 1 3x 3 2 2x correct to six decimal places. (b) Find the absolute minimum value of f correct to four decimal places. 36. Use Newton’s method to find the absolute maximum value of the function f sxd −x cos x, 0 < x < , correct to six decimal places. 37. Use Newton’s method to find the coordinates of the inflection point of the curve y −x 2 sin x, 0 < x < p, correct to six decimal places. 38. Of the infinitely many lines that are tangent to the curve y −2sin x and pass through the origin, there is one that has the largest slope. Use Newton’s method to find the slope of that line correct to six decimal places. 39. Use Newton’s method to find the coordinates, correct to six decimal places, of the point on the parabola y −sx 2 1d2 that is closest to the origin. 40. In the figure, the length of the chord AB is 4 cm and the length of the arc AB is 5 cm. Find the central angle , in radians, correct to four decimal places. Then give the answer to the nearest degree.

5 cm 4 cm

¨ B A

41. A car dealer sells a new car for $18,000. He also offers to sell the same car for payments of $375 per month for five years. What monthly interest rate is this dealer charging? To solve this problem you will need to use the formula for the present value A of an annuity consisting of n equal payments of size R with interest rate i per time period:

A −R i f1 2 s1 1 id2ng

Replacing i by x, show that 48xs1 1 xd60 2 s1 1 xd60 1 1 −0

Use Newton’s method to solve this equation. 42. The figure shows the sun located at the origin and the earth at the point s1, 0d. (The unit here is the distance between the centers of the earth and the sun, called an astronomical unit: 1 AU < 1.496 3 108 km.) There are five locations L1, L 2, L 3, L 4, and L 5 in this plane of rotation of the earth about the sun where a satellite remains motionless with respect to the earth because the forces acting on the satellite (including the gravitational attractions of the earth and the sun) balance each other. These locations are called libration points. (A solar research satellite has been placed at one of these libration points.) If m1 is the mass of the sun, m2 is the mass of the earth, and r −m2ysm1 1 m2d, it turns out that the x-coordinate of L 1 is the unique solution of the fifth-degree equation psxd −x 5 2 s2 1 rdx 4 1 s1 1 2rdx 3 2 s1 2 rdx 2 1 2s1 2 rdx 1 r 2 1 −0

and the x-coordinate of L 2 is the solution of the equation psxd 2 2rx 2 −0

Using the value r < 3.04042 3 1026, find the locations of the libration points (a) L 1 and (b) L 2.

L∞ | L¡ | L™ L¢

L£ sun earth x y

Antiderivatives

A physicist who knows the velocity of a particle might wish to know its position at a given time. An engineer who can measure the variable rate at which water is leaking from a tank wants to know the amount leaked over a certain time period. A biologist who knows the rate at which a bacteria population is increasing might want to deduce what the size of the population will be at some future time. In each case, the problem is to find a function whose derivative is a known function. 4.9

■The Antiderivative of a Function If we have a function F whose derivative is the function f, then F is called an antiderivative of f.

For instance, let fsxd −x 2. It isn’t difficult to discover an antiderivative of f if we keep the Power Rule in mind. In fact, if Fsxd −1 3 x 3, then F9sxd −x 2 −fsxd. But the function Gsxd −1 3 x 3 1 100 also satisfies G9sxd −x 2. Therefore both F and G are antiderivatives of f. Indeed, any function of the form Hsxd −1 3 x 3 1 C, where C is a constant, is an antiderivative of f. The question arises: are there any others? To answer this question, recall that in Section 4.2 we used the Mean Value Theorem to prove that if two functions have identical derivatives on an interval, then they must differ by a constant (Corollary 4.2.7). Thus if F and G are any two antiderivatives of f , then F9sxd −fsxd −G9sxd

so Gsxd 2 Fsxd −C, where C is a constant. We can write this as Gsxd −Fsxd 1 C, so we have the following result.

1 Theorem If F is an antiderivative of f on an interval I, then the most general antiderivative of f on I is Fsxd 1 C

where C is an arbitrary constant.

Going back to the function fsxd −x 2, we see that the general antiderivative of f is 1 3x 3 1 C. By assigning specific values to the constant C, we obtain a family of functions whose graphs are vertical translates of one another (see Figure 1). This makes sense because each curve must have the same slope at any given value of x.

EXAMPLE 1 Find the most general antiderivative of each of the following functions. (a) fsxd −sin x | (b) fsxd −1yx | (c) fsxd −x n, n ± 21 SOLUTION (a) If Fsxd −2cos x, then F9sxd −sin x, so an antiderivative of sin x is 2cos x. By Theorem 1, the most general antiderivative is Gsxd −2cos x 1 C. (b) Recall from Section 3.6 that d dx sln xd −1 x

So on the interval s0, `d the general antiderivative of 1yx is ln x 1 C. We also learned that d dx (ln |x|) −1 x FIGURE 1 Members of the family of antiderivatives of f sxd −x 2 x y

0 y= ˛+3 1 3 y= ˛+2 1 3 y= ˛+1 1 3 y= ˛ 1 3 y= ˛-1 1 3 y= ˛-2 1 3 Definition A function F is called an antiderivative of f on an interval I if F9sxd −fsxd for all x in I.

for all x ± 0. Theorem 1 then tells us that the general antiderivative of fsxd −1yx is ln |x| 1 C on any interval that doesn’t contain 0. In particular, this is true on each of the intervals s2`, 0d and s0, `d. So the general antiderivative of f is Fsxd −H ln x 1 C1 lns2xd 1 C2 if x . 0 if x , 0

(c) We use the Power Rule to discover an antiderivative of x n. In fact, if n ± 21, then

d dx S x n11 n 1 1D −sn 1 1dx n n 1 1 −x n

Therefore the general antiderivative of fsxd −x n is

Fsxd − x n11 n 1 1 1 C

This is valid for n > 0 since then fsxd −x n is defined on an interval. If n is negative (but n ± 21), it is valid on any interval that doesn’t contain 0. n

■ Antidifferentiation Formulas As in Example 1, every differentiation formula, when read from right to left, gives rise to an antidifferentiation formula. In Table 2 we list some particular antiderivatives. Each for­ mula in the table is true because the derivative of the function in the right column appears in the left column. In particular, the first formula says that the antiderivative of a constant times a function is the constant times the antiderivative of the function. The second formula says that the antiderivative of a sum is the sum of the antiderivatives. (We use the notation F9−f, G9 −t.)

2 Table of Antidifferentiation Formulas

Function Particular antiderivative Function Particular antiderivative

cf sxd | cFsxd | sin x | 2cos x f sxd 1 tsxd | Fsxd 1 Gsxd | sec2x | tan x

x n sn ± 21d x n11 n 1 1 sec x tan x sec x

1 x ln | x| 1 s1 2 x 2 sin21x

e x e x 1 1 1 x 2 tan21x

b x b x ln b cosh x sinh x

cos x | sin x | sinh x | cosh x To obtain the most general anti­ derivative from the particular ones in Table 2, we have to add a constant (or constants), as in Example 1.

EXAMPLE 2 Find all functions t such that t9sxd −4 sin x 1 2x 5 2 sx x

SOLUTION We first rewrite the given function as follows: t9sxd −4 sin x 1 2x 5 x 2 sx x −4 sin x 1 2x 4 2 1 sx Thus we want to find an antiderivative of t9sxd −4 sin x 1 2x 4 2 x21y2 Using the formulas in Table 2 together with Theorem 1, we obtain tsxd −4s2cos xd 1 2 x 5 5 2 x1y2 1 2 1 C

−24 cos x 1 2 5 x 5 2 2sx 1 C n

In applications of calculus it is very common to have a situation as in Example 2, where it is required to find a function, given knowledge about its derivatives. An equation that involves the derivatives of a function is called a differential equation. These will be studied in some detail in Chapter 9, but for the present we can solve some elementary differential equations. The general solution of a differential equation involves an arbitrary con­stant (or constants) as in Example 2. However, there may be some extra conditions given that will determine the constants and therefore uniquely specify the solution.

EXAMPLE 3 Find f if f9sxd −e x 1 20s1 1 x 2d21 and fs0d −22. SOLUTION The general antiderivative of f9sxd −e x 1 20 1 1 x 2

is fsxd −e x 1 20 tan21x 1 C To determine C we use the fact that fs0d −22: fs0d −e 0 1 20 tan21 0 1 C −22 Thus we have C −22 2 1 −23, so the particular solution is fsxd −e x 1 20 tan21x 2 3 n

EXAMPLE 4 Find f if f 0sxd −12x 2 1 6x 2 4, fs0d −4, and fs1d −1. SOLUTION The general antiderivative of f 0sxd −12x 2 1 6x 2 4 is f9sxd −12 x 3 3 1 6 x 2 2 2 4x 1 C −4x 3 1 3x 2 2 4x 1 C

Using the antidifferentiation rules once more, we find that fsxd −4 x 4 | 4 1 3 x 3 | 3 2 4 x 2 2 1 Cx 1 D −x 4 1 x 3 2 2x 2 1 Cx 1 D To determine C and D we use the given conditions that fs0d −4 and fs1d −1. Since fs0d −0 1 D −4, we have D −4. Since fs1d −1 1 1 2 2 1 C 1 4 −1 we have C −23. Therefore the required function is fsxd −x 4 1 x 3 2 2x 2 2 3x 1 4 n We often use a capital letter F to represent an antiderivative of a function f. If we begin with derivative notation, f 9, an antiderivative is f, of course.

FIGURE 2 40

_2 3 f fª

_25 Figure 2 shows the graphs of the function f 9 in Example 3 and its antiderivative f. Notice that f 9sxd . 0, so f is always increasing. Also notice that when f 9 has a maximum or minimum, f appears to have an inflection point. So the graph serves as a check on our calculation.

■ Graphing Antiderivatives If we are given the graph of a function f, it seems reasonable that we should be able to sketch the graph of an antiderivative F. Suppose, for instance, that we are given that Fs0d −1. Then we have a place to start, the point s0,1d, and the direction in which we move our pencil is given at each stage by the derivative F9sxd −fsxd. In the next example we use the principles of this chapter to show how to graph F even when we don’t have a formula for f. This would be the case, for instance, when fsxd is determined by experimental data.

EXAMPLE 5 The graph of a function f is given in Figure 3. Make a rough sketch of an antiderivative F, given that Fs0d −2. SOLUTION We are guided by the fact that the slope of y −Fsxd is fsxd. We start at the point s0, 2d and draw F as an initially decreasing function since fsxd is negative when 0 , x , 1. Notice that fs1d −fs3d −0, so F has horizontal tangents when x −1 and x −3. For 1 , x , 3, fsxd is positive and so F is increasing. We see that F has a local minimum when x −1 and a local maximum when x −3. For x . 3, fsxd is negative and so F is decreasing on s3, `d. Since fsxd l 0 as x l `, the graph of F becomes flatter as x l `. Also notice that F0sxd −f9sxd changes from positive to negative at x −2 and from negative to positive at x −4, so F has inflection points when x −2 and x −4. We use this information to sketch the graph of the antiderivative in Figure 4. n

■ Linear Motion Antidifferentiation is particularly useful in analyzing the motion of an object moving in a straight line. Recall that if the object has position function s −fstd, then the velocity function is vstd −s9std. This means that the position function is an antiderivative of the velocity function. Likewise, the acceleration function is astd −v9std, so the velocity function is an antiderivative of the acceleration. If the acceleration and the initial values ss0d and vs0d are known, then the position function can be found by antidifferentiating twice.

EXAMPLE 6 A particle moves in a straight line and has acceleration given by astd −6t 1 4. Its initial velocity is vs0d −26 cmys and its initial displacement is ss0d −9 cm. Find its position function sstd. SOLUTION Since v9std −astd −6t 1 4, antidifferentiation gives

vstd −6 t 2 2 1 4t 1 C −3t 2 1 4t 1 C

Note that vs0d −C. But we are given that vs0d −26, so C −26 and vstd −3t 2 1 4t 2 6 Since vstd −s9std, s is the antiderivative of v :

sstd −3 t 3 3 1 4 t 2 2 2 6t 1 D −t 3 1 2t 2 2 6t 1 D

This gives ss0d −D. We are given that ss0d −9, so D −9 and the required position function is sstd −t 3 1 2t 2 2 6t 1 9 n 1 | 2 | 3 0 4 x y y=ƒ

FIGURE 3

x y

1 2

0 y=F(x)

1

FIGURE 4

An object near the surface of the earth is subject to a gravitational force that produces a downward acceleration denoted by t. For motion close to the ground we may assume that t is constant, its value being about 9.8 mys2 (or 32 ftys2 ). It is remarkable that from the single fact that the acceleration due to gravity is constant, we can use calculus to deduce the position and velocity of any object moving under the force of gravity, as illustrated in the next example.

EXAMPLE 7 A ball is thrown upward with a speed of 15 mys from the edge of a cliff, 130 m above the ground. Find its height above the ground t seconds later. When does it reach its maximum height? When does it hit the ground?

SOLUTION The motion is vertical and we choose the positive direction to be upward. At time t the distance above the ground is sstd and the velocity vstd is decreasing. Therefore the acceleration must be negative and we have

astd −dv dt −29.8 Taking antiderivatives, we have vstd −29.8t 1 C To determine C we use the given information that vs0d −15. This gives 15 −0 1 C, so vstd −29.8t 1 15 The maximum height is reached when vstd −0, that is, after 1.5 seconds. Since s9std −vstd, we antidifferentiate again and obtain sstd −24.9t 2 1 15t 1 D Using the fact that ss0d −130, we have 130 −0 1 D and so sstd −24.9t 2 1 15t 1 130 The expression for sstd is valid until the ball hits the ground. This happens when sstd −0, that is, when 24.9t 2 1 15t 1 130 −0 or, equivalently, 4.9t 2 2 15t 2 130 −0 Using the quadratic formula to solve this equation, we get t −15 6 s2773 9.8

We reject the solution with the minus sign because it gives a negative value for t. Therefore the ball hits the ground after 15 1 s2773y9.8 < 6.9 seconds. n Figure 5 shows the position function of the ball in Example 7. The graph corroborates the con­clusions we reached: the ball reaches its maximum height after 1.5 seconds and hits the ground after about 6.9 seconds.

150

0 8

FIGURE 5

4.9 Exercises

1–4 Find an antiderivative of the function. 1. (a) f sxd −6 (b) tstd −3t2 2. (a) f sxd −2x (b) tsxd −21yx 2 3. (a) hsqd −cos q (b) f sxd −e x 4. (a) tstd −1yt (b) rs d −sec2 5–26 Find the most general antiderivative of the function. (Check your answer by differentiation.) 5. f sxd −4x 1 7 6. f sxd −x 2 2 3x 1 2

7. f sxd −2x 3 2 2 3x 2 1 5x 8. f sxd −6x5 2 8x4 2 9x 2

9. f sxd −xs12x 1 8d 10. f sxd −sx 2 5d2

11. tsxd −4x22y3 2 2x 5y3 12. hszd −3z 0.8 1 z22.5 13. f sxd −3sx 2 2 s 3 x 14. tsxd −sx s2 2 x 1 6x 2d 15. f std −2t 2 4 1 3st st 16. f sxd −s | 4 5 1 s | 4 x

17. f sxd −2 5x 2 3 x 2 18. f sxd −5x 2 2 6x 1 4 x 2 , x . 0

19. tstd −7e t 2 e 3 20. f sxd −10 x 6 2 2e x 1 3

21. f s d −2 sin 2 3 sec tan

22. hsxd −sec2x 1 cos x

23. f srd − 4 1 1 r 2 2 s 5 r 4

24. tsvd −2 cos v 2 3 s1 2 v2

25. f sxd −2 x 1 4 sinh x 26. f sxd −2x 2 1 5 x 2 1 1

27–28 Find the antiderivative F of f that satisfies the given condition. Check your answer by comparing the graphs of f and F. 27. f sxd −2e x 2 6x, Fs0d −1

28. f sxd −4 2 3s1 1 x 2d21, Fs1d −0

29–54 Find f. 29. f 0sxd −24x 30. f 0std −t 2 2 4 31. f 0sxd −4x 3 1 24x 2 1 32. f 0sxd −6x 2 x 4 1 3x 5

33. f 0sxd −2x 1 3e x 34. f 0sxd −1yx 2, x . 0

35. f -std −12 1 sin t 36. f -std −st 2 2 cos t 37. f 9sxd −8x 3 1 1 x , x . 0, fs1d −23 38. f 9sxd −sx 2 2, fs9d −4 39. f 9std −4ys1 1 t 2d, f s1d −0

40. f 9std −t 1 1yt 3, t . 0, f s1d −6

41. f 9sxd −5x 2y3, f s8d −21 42. f 9sxd −sx 1 1dysx , f s1d −5 ; 43. f 9std −sec t ssec t 1 tan td, 2y2 , t , y2, f sy4d −21 44. f 9std −3t 2 3yt, f s1d −2, f s21d −1 45. f 0sxd −22 1 12x 2 12x 2, f s0d −4, f9s0d −12 46. f 0sxd −8x 3 1 5, f s1d −0, f 9s1d −8 47. f 0s d −sin 1 cos , f s0d −3, f 9s0d −4 48. f 0std −t 2 1 1yt 2, t . 0, f s2d −3, f 9s1d −2 49. f 0sxd −4 1 6x 1 24x 2, f s0d −3, f s1d −10 50. f 0sxd −x 3 1 sinh x, f s0d −1, f s2d −2.6 51. f 0sxd −e x 2 2 sin x, f s0d −3, f sy2d −0 52. f 0std −s 3 t 2 cos t, f s0d −2, f s1d −2 53. f 0sxd −x 22, x . 0, f s1d −0, f s2d −0 54. f -sxd −cos x, fs0d −1, f9s0d −2, f 0s0d −3

55. Given that the graph of f passes through the point (2, 5) and that the slope of its tangent line at sx, f sxdd is 3 2 4x, find f s1d. 56. Find a function f such that f 9sxd −x 3 and the line x 1 y −0 is tangent to the graph of f.

57–58 The graph of a function f is shown. Which graph is an antiderivative of f and why? 57. y

x f b

c a 58.

x y f

b c a

59. The graph of a function is shown in the figure. Make a rough sketch of an antiderivative F, given that Fs0d −1.

y y=ƒ

0 | 1 | x

60. The graph of the velocity function of a particle is shown in the figure. Sketch the graph of a position function.

√

0 t

the other is thrown a second later with a speed of 8 mys. Do the balls ever pass each other? 75. A stone was dropped off a cliff and hit the ground with a speed of 40 mys. What is the height of the cliff ? 76. If a diver of mass m stands at the end of a diving board with length L and linear density , then the board takes on the shape of a curve y −f sxd, where EIy0 −mtsL 2 xd 1 1 2 tsL 2 xd2 E and I are positive constants that depend on the material of the board and t s, 0d is the acceleration due to gravity. (a) Find an expression for the shape of the curve. (b) Use f sLd to estimate the distance below the horizontal at the end of the board. y

x 0

77. A company estimates that the marginal cost (in dollars per item) of producing x items is 1.92 2 0.002x. If the cost of producing one item is $562, find the cost of producing 100 items. 78. The linear density of a rod of length 1 m is given by sxd −1ysx , in grams per centimeter, where x is measured in centimeters from one end of the rod. Find the mass of the rod. 79. Since raindrops grow as they fall, their surface area increases and therefore the resistance to their falling increases. A raindrop has an initial downward velocity of 10 mys and its downward acceleration is a −H 9 2 0.9t 0 if 0 < t < 10 if t . 10

If the raindrop forms 500 m above the ground, how long does it take to fall? 80. A car is traveling at 80 kmyh when the brakes are fully applied, producing a constant deceleration of 7 mys2. What is the distance traveled before the car comes to a stop? 81. What constant acceleration is required to increase the speed of a car from 50 kmyh to 80 kmyh in 5 seconds? 82. A car braked with a constant deceleration of 5 mys2, pro­ ducing skid marks measuring 60 m before coming to a stop. How fast was the car traveling when the brakes were first applied? 83. A car is traveling at 100 kmyh when the driver sees an accident 80 m ahead and slams on the brakes. What constant deceleration is required to stop the car in time to avoid a multicar pileup? 61. The graph of f 9 is shown in the figure. Sketch the graph of f if f is continuous on f0, 3g and f s0d −21.

_1 x y

0 | 1 | 2 1 2 y=fª(x)

62. (a) Graph f sxd −2x 2 3sx . (b) Starting with the graph in part (a), sketch a rough graph of the antiderivative F that satisfies Fs0d −1. (c) Use the rules of this section to find an expression for Fsxd. (d) Graph F using the expression in part (c). Compare with your sketch in part (b). 63–64 Draw a graph of f and use it to make a rough sketch of the antiderivative that passes through the origin.

63. f sxd − sin x 1 1 x 2 , 22 < x < 2 64. f sxd −sx 4 2 2x 2 1 2 2 2, 23 < x < 3

65–70 A particle is moving with the given data. Find the position of the particle. 65. vstd −2 cos t 1 4 sin t, ss0d −3 66. vstd −t 2 2 3st , ss4d −8 67. astd −2t 1 1, ss0d −3, vs0d −22 68. astd −3 cos t 2 2 sin t, ss0d −0, vs0d −4 69. astd −sin t 2 cos t, ss0d −0, ssd −6 70. astd −t 2 2 4t 1 6, ss0d −0, ss1d −20
