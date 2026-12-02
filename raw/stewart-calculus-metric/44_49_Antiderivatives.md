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

71. A stone is dropped from the upper observation deck (the Space Deck) of the CN Tower, 450 m above the ground. (a) Find the distance of the stone above ground level at time t. (b) How long does it take the stone to reach the ground? (c) With what velocity does it strike the ground? (d) If the stone is thrown downward with a speed of 5 mys, how long does it take to reach the ground? 72. Show that for motion in a straight line with constant acceleration a, initial velocity v0, and initial displacement s0, the dis­placement after time t is s −1 2at 2 1 v0t 1 s0. 73. An object is projected upward with initial velocity v0 meters per second from a point s0 meters above the ground. Show that fvstdg2 −v0 2 2 19.6fsstd 2 s0g 74. Two balls are thrown upward from the edge of the cliff in Example 7. The first is thrown with a speed of 15 mys and ;

;

84. A model rocket is fired vertically upward from rest. Its acceler­ation for the first three seconds is astd −18t, at which time the fuel is exhausted and it becomes a freely “falling” body. Fourteen seconds later, the rocket’s parachute opens, and the (downward) velocity slows linearly to 25.5 mys in 5 seconds. The rocket then “floats” to the ground at that rate. (a) Determine the position function s and the velocity function v (for all times t). Sketch the graphs of s and v. (b) At what time does the rocket reach its maximum height, and what is that height? (c) At what time does the rocket land? 85. A particular bullet train accelerates and decelerates at the rate of 1.2 mys2. Its maximum cruising speed is 145 kmyh. (a) What is the maximum distance the train can travel if it accelerates from rest until it reaches its cruising speed and then runs at that speed for 20 minutes? (b) Suppose that the train starts from rest and must come to a complete stop in 20 minutes. What is the maximum distance it can travel under these conditions? (c) Find the minimum time that the train takes to travel between two consecutive stations that are 72 km apart. (d) The trip from one station to the next takes 37.5 minutes. How far apart are the stations?

4 REVIEW

CONCEPT CHECK

1. Explain the difference between an absolute maximum and a local maximum. Illustrate with a sketch.

2. (a) What does the Extreme Value Theorem say? (b) Explain how the Closed Interval Method works.

3. (a) State Fermat’s Theorem. (b) Define a critical number of f.

4. (a) State Rolle’s Theorem. (b) State the Mean Value Theorem and give a geometric interpretation.

5. (a) State the Increasing/Decreasing Test. (b) What does it mean to say that f is concave upward on an interval I? (c) State the Concavity Test. (d) What are inflection points? How do you find them?

6. (a) State the First Derivative Test. (b) State the Second Derivative Test. (c) What are the relative advantages and disadvantages of these tests?

7. (a) What does l’Hospital’s Rule say? (b) How can you use l’Hospital’s Rule if you have a product f sxd tsxd where f sxd l 0 and tsxd l ` as x l a ? (c) How can you use l’Hospital’s Rule if you have a difference f sxd 2 tsxd where f sxd l ` and tsxd l ` as x l a ? (d) How can you use l’Hospital’s Rule if you have a power f f sxdgtsxd where f sxd l 0 and tsxd l 0 as x l a ? 8. State whether each of the following limit forms is indeterminate. Where possible, state the limit. (a) 0 0 (b) ` ` (c) 0 ` (d) ` 0 (e) ` 1 ` | (f ) ` 2 ` | (g) ` ` | (h) ` 0

( i ) 00 | ( j) 0` | (k) `0 | (l) 1` 9. If you have a graphing calculator or computer, why do you need calculus to graph a function? 10. (a) Given an initial approximation x1 to a solution of the equation f sxd −0, explain geometrically, with a diagram, how the second approximation x2 in Newton’s method is obtained. (b) Write an expression for x2 in terms of x1, f sx1d, and f 9sx1d. (c) Write an expression for xn11 in terms of xn, f sxnd, and f 9sxnd. (d) Under what circumstances is Newton’s method likely to fail or to work very slowly? 11. (a) What is an antiderivative of a function f ? (b) Suppose F1 and F2 are both antiderivatives of f on an interval I. How are F1 and F2 related? Answers to the Concept Check are available at StewartCalculus.com.

Determine whether the statement is true or false. If it is true, explain why. If it is false, explain why or give an example that disproves the statement. 1. If f 9scd −0, then f has a local maximum or minimum at c. 2. If f has an absolute minimum value at c, then f 9scd −0. 3. If f is continuous on sa, bd, then f attains an absolute maximum value f scd and an absolute minimum value f sdd at some numbers c and d in sa, bd.

4. If f is differentiable and f s21d −f s1d, then there is a number c such that | c| , 1 and f 9scd −0. TRUE-FALSE QUIZ

14. If f and t are positive increasing functions on an interval I, then ft is increasing on I. 15. If f is increasing and f sxd . 0 on I, then tsxd −1yf sxd is decreasing on I.

16. If f is even, then f 9 is even.

17. If f is periodic, then f 9 is periodic.

18. The most general antiderivative of f sxd −x 22 is

Fsxd −2 1 x 1 C

19. If f 9sxd exists and is nonzero for all x, then f s1d ± f s0d.

20. If lim | xl` f sxd −1 and lim | xl` tsxd −`, then

lim xl` f f sxdg tsxd −1

21. lim x l 0 x e x −1 5. If f 9sxd , 0 for 1 , x , 6, then f is decreasing on (1, 6). 6. If f 0s2d −0, then s2, f s2dd is an inflection point of the curve y −f sxd. 7. If f 9sxd −t9sxd for 0 , x , 1, then f sxd −tsxd for 0 , x , 1. 8. There exists a function f such that f s1d −22, f s3d −0, and f 9sxd . 1 for all x. 9. There exists a function f such that f sxd . 0, f 9sxd , 0, and f 0sxd . 0 for all x. 10. There exists a function f such that f sxd , 0, f 9sxd , 0, and f 0sxd . 0 for all x. 11. If f and t are increasing on an interval I, then f 1 t is increasing on I. 12. If f and t are increasing on an interval I, then f 2 t is increasing on I. 13. If f and t are increasing on an interval I, then ft is increasing on I.

1–6 Find the local and absolute extreme values of the function on the given interval. 1. f sxd −x 3 2 9x 2 1 24x 2 2, f0, 5g 2. f sxd −xs1 2 x , f21, 1g 3. f sxd −3x 2 4 x 2 1 1 , f22, 2g 4. f sxd −sx 2 1 x 1 1 , f22, 1g 5. f sxd −x 1 2 cos x, f2, g 6. f sxd −x2e2x, f21, 3g

7–14 Evaluate the limit.

7. lim x l 0 e x 2 1 tan x 8. lim xl 0 tan 4x x 1 sin 2x

9. lim xl 0 e2x 2 e22x lnsx 1 1d 10. lim xl ` e2x 2 e22x lnsx 1 1d 11. lim | x l 2` sx 2 2 x 3de 2x | 12. lim xl 2 sx 2 d csc x

13. lim x l 11 S x x 2 1 2 1 ln xD 14. lim x l sy2d2stan xdcos x

15–17 Sketch the graph of a function that satisfies the given conditions. 15. f s0d −0, f 9s22d −f 9s1d −f 9s9d −0, lim x l ` f sxd −0, lim x l 6 f sxd −2`, f 9sxd , 0 on s2`, 22d, s1, 6d, and s9, `d, f 9sxd . 0 on s22, 1d and s6, 9d, f 0sxd . 0 on s2`, 0d and s12, `d, f 0sxd , 0 on s0, 6d and s6, 12d

16. f s0d −0, f is continuous and even, f 9sxd −2x if 0 , x , 1, f 9sxd −21 if 1 , x , 3, f 9sxd −1 if x . 3

17. f is odd, f 9sxd , 0 for 0 , x , 2, f 9sxd . 0 for x . 2, f 0sxd . 0 for 0 , x , 3, f 0sxd , 0 for x . 3, lim x l ` f sxd −22

18. The figure shows the graph of the derivative f 9of a function f. (a) On what intervals is f increasing or decreasing? (b) For what values of x does f have a local maximum or minimum? (c) Sketch the graph of f 0. (d) Sketch a possible graph of f.

0 y

x y=fª(x)

2 EXERCISES

19–34 Use the guidelines of Section 4.5 to sketch the curve. 19. y −2 2 2x 2 x 3 20. y −22x 3 2 3x 2 1 12x 1 5

21. y −3x 4 2 4x 3 1 2 22. y − x 1 2 x 2

23. y − 1 xsx 2 3d2 24. y −1 x 2 2 1 sx 2 2d2 25. y −sx 2 1d3 x 2 26. y −s1 2 x 1 s1 1 x

27. y −xs2 1 x 28. y −x 2y3sx 2 3d2

29. y −e x sin x, 2 < x <

30. y −4x 2 tan x, 2y2 , x , y2 31. y −sin21s1yxd 32. y −e2x2x 2 33. y −sx 2 2de2x 34. y −x 1 lnsx 2 1 1d

35–38 Produce graphs of f that reveal all the important aspects of the curve. Use graphs of f 9 and f 0 to estimate the intervals of increase and decrease, extreme values, intervals of concavity, and inflection points. In Exercise 35 use calculus to find these quantities exactly. 35. f sxd −x 2 2 1 x 3 36. f sxd −x 3 1 1 x 6 1 1 37. f sxd −3x 6 2 5x 5 1 x 4 2 5x 3 2 2x 2 1 2 38. f sxd −x 2 1 6.5 sin x, 25 < x < 5

39. Graph f sxd −e 21yx 2 in a viewing rectangle that shows all the main aspects of this function. Estimate the inflection points. Then use calculus to find them exactly.

40. (a) Graph the function f sxd −1ys1 1 e 1yxd. (b) Explain the shape of the graph by computing the limits of f sxd as x approaches `, 2`, 01, and 02. (c) Use the graph of f to estimate the coordinates of the inflection points. (d) Use a computer algebra system to compute and graph f 0. (e) Use the graph in part (d) to estimate the inflection points more accurately.

41–42 Use the graphs of f, f 9, and f 0 to estimate the x-coordinates of the maximum and minimum points and inflection points of f.

41. f sxd − cos2 x sx 2 1 x 1 1 , 2 < x < 42. fsxd −e20.1x lnsx 2 2 1d ;

; 43. Investigate the family of functions f sxd −lnssin x 1 cd. What features do the members of this family have in common? How do they differ? For which values of c is f continuous on s2`, `d? For which values of c does f have no graph at all? What happens as c l `? 44. Investigate the family of functions f sxd −cxe2cx 2. What happens to the maximum and minimum points and the inflection points as c changes? Illustrate your conclusions by graphing several members of the family.

45. Show that the equation 3x 1 2 cos x 1 5 −0 has exactly one real solution. 46. Suppose that f is continuous on f0, 4g, f s0d −1, and 2 < f 9sxd < 5 for all x in s0, 4d. Show that 9 < f s4d < 21. 47. By applying the Mean Value Theorem to the function f sxd −x 1y5 on the interval f32, 33g , show that 2 , s 5 33 , 2.0125 48. For what values of the constants a and b is s1, 3d a point of inflection of the curve y −ax 3 1 bx 2 ? 49. Let tsxd −f sx 2d, where f is twice differentiable for all x, f 9sxd . 0 for all x ± 0, and f is concave downward on s2`, 0d and concave upward on s0, `d. (a) At what numbers does t have an extreme value? (b) Discuss the concavity of t. 50. Find two positive integers such that the sum of the first number and four times the second number is 1000 and the product of the numbers is as large as possible. 51. Show that the shortest distance from the point sx1, y1d to the straight line Ax 1 By 1 C −0 is | Ax1 1 By1 1 C| sA2 1 B2 52. Find the point on the hyperbola xy −8 that is closest to the point s3, 0d. 53. Find the smallest possible area of an isosceles triangle that is circumscribed about a circle of radius r.

54. Find the volume of the largest circular cone that can be inscribed in a sphere of radius r. 55. In DABC, D lies on AB, CD AB, | AD| −| BD| −4 cm, and | CD| −5 cm. Where should a point P be chosen on CD so that the sum | PA| 1 | PB| 1 | PC| is a minimum? 56. Solve Exercise 55 when | CD| −2 cm. 57. The velocity of a wave of length L in deep water is v −KÎ L C 1 C L

where K and C are known positive constants. What is the length of the wave that gives the minimum velocity? ;

;

73–74 A particle is moving along a straight line with the given data. Find the position of the particle. 73. vstd −2t 2 1ys1 1 t 2d, ss0d −1

74. astd −sin t 1 3 cos t, ss0d −0, vs0d −2

75. (a) If f sxd −0.1e x 1 sin x, 24 < x < 4, use a graph of f to sketch a rough graph of the antiderivative F of f that satisfies Fs0d −0. (b) Find an expression for Fsxd. (c) Graph F using the expression in part (b). Compare with your sketch in part (a).

76. Investigate the family of curves given by

f sxd −x 4 1 x 3 1 cx 2

In particular you should determine the transitional value of c at which the number of critical numbers changes and the transitional value at which the number of inflection points changes. Illustrate the various possible shapes with graphs.

77. A canister is dropped from a helicopter hovering 500 m above the ground. Its parachute does not open, but the canister has been designed to withstand an impact velocity of 100 mys. Will it burst?

78. In an automobile race along a straight road, car A passed car B twice. Prove that at some time during the race their accelera­tions were equal. State the assumptions that you make.

79. A rectangular beam will be cut from a cylindrical log of radius 30 centimeters. (a) Show that the beam of maximal cross-sectional area is a square. (b) Four rectangular planks will be cut from the four sections of the log that remain after cutting the square beam. Determine the dimensions of the planks that will have maximal cross-sectional area. (c) Suppose that the strength of a rectangular beam is proportional to the product of its width and the square of its depth. Find the dimensions of the strongest beam that can be cut from the cylindrical log.

depth

width 30 ;

; 58. A metal storage tank with volume V is to be constructed in the shape of a right circular cylinder surmounted by a hemisphere. What dimensions will require the least amount of metal?

59. A hockey team plays in an arena that seats 15,000 spectators. With the ticket price set at $12, average attendance at a game has been 11,000. A market survey indicates that for each dollar the ticket price is lowered, average attendance will increase by 1000. How should the owners of the team set the ticket price to maximize their revenue from ticket sales?

60. A manufacturer determines that the cost of making x units of a commodity is Csxd −1800 1 25x 2 0.2x 2 1 0.001x 3 and the demand function is psxd −48.2 2 0.03x. (a) Graph the cost and revenue functions and use the graphs to estimate the production level for maximum profit. (b) Use calculus to find the production level for maximum profit. (c) Estimate the production level that minimizes the average cost.

61. Use Newton’s method to find the solution of the equation x5 2 x4 1 3x2 2 3x 2 2 −0 in the interval f1, 2g correct to six decimal places.

62. Use Newton’s method to find all solutions of the equation sin x −x 2 2 3x 1 1 correct to six decimal places.

63. Use Newton’s method to find the absolute maximum value of the function f std −cos t 1 t 2 t 2 correct to eight decimal places.

64. Use the guidelines in Section 4.5 to sketch the curve y −x sin x, 0 < x < 2. Use Newton’s method when necessary.

65–68 Find the most general antiderivative of the function.

65. f sxd −4sx 2 6x 2 1 3 66. tsxd −1 x 1 1 x 2 1 1

67. f std −2 sin t 2 3e t 68. f sxd −x23 1 cosh x

69–72 Find f. 69. f 9std −2t 2 3 sin t, f s0d −5 70. f 9sud −u2 1 su u , f s1d −3

71. f 0sxd −1 2 6x 1 48x 2, f s0d −1, f 9s0d −2 72. f 0sxd −5x 3 1 6x 2 1 2, f s0d −3, f s1d −22 ;

80. If a projectile is fired with an initial velocity v at an angle of inclination from the horizontal, then its trajectory, neglecting air resistance, is the parabola

y −stan dx 2 t 2v2 cos2 x 2 0 , , 2

(a) Suppose the projectile is fired from the base of a plane that is inclined at an angle , . 0, from the horizontal, as shown in the figure. Show that the range of the projectile, measured up the slope, is given by

Rs d −2v 2 cos sins 2 d t cos2

(b) Determine so that R is a maximum. (c) Suppose the plane is at an angle below the horizontal. Determine the range R in this case, and determine the angle at which the projectile should be fired to maximize R.

¨ å x y

0 R

81. If an electrostatic field E acts on a liquid or a gaseous polar dielectric, the net dipole moment P per unit volume is

PsEd −e E 1 e2E e E 2 e2E 2 1 E

 | Show that lim E l | 01 PsEd −0.

82. If a metal ball with mass m is projected in water and the force of resistance is proportional to the square of the velocity, then the distance the ball travels in time t is

­sstd −m c ln coshÎ tc mt

where c is a positive constant. Find lim c l 01 sstd.

83. Show that, for x . 0,

x 1 1 x 2 , tan21x , x 84. Sketch the graph of a function f such that f 9sxd , 0 for all x, f 0sxd . 0 for | x| . 1, f 0sxd , 0 for | x| , 1, and lim x l6` f f sxd 1 xg −0.

85. The figure shows an isosceles triangle with equal sides of length a surmounted by a semicircle. What should the measure of angle be in order to maximize the total area?

¨ a a

86. Water is flowing at a constant rate into a spherical tank. Let Vstd be the volume of water in the tank and Hstd be the height of the water in the tank at time t. (a) What are the meanings of V9std and H9std? Are these derivatives positive, negative, or zero? (b) Is V 0std positive, negative, or zero? Explain. (c) Let t1, t2, and t3 be the times when the tank is one-quarter full, half full, and three-quarters full, respectively. Are each of the values H0st1d, H0st2d, and H0st3d positive, negative, or zero? Why?

87. A light is to be mounted atop a pole of height h feet to illuminate a busy traffic circle, which has a radius of 20 m. The intensity of illumination I at any point P on the circle is directly proportional to the cosine of the angle (see the figure) and inversely proportional to the square of the distance d from the source. (a) How tall should the light pole be to maximize I? (b) Suppose that the light pole is h meters tall and that a woman is walking away from the base of the pole at the rate of 1 mys. At what rate is the intensity of the light at the point on her back 1 m above the ground decreasing when she reaches the outer edge of the traffic circle?

h ¨ d 20 P

1. If a rectangle has its base on the x-axis and two vertices on the curve y −e2x 2, show that the rectangle has the largest possible area when the two vertices are at the points of inflection of the curve. 2. Show that | sin x 2 cos x| < s2 for all x. 3. Does the function f sxd −e10| x22|2x 2 have an absolute maximum? If so, find it. What about an absolute minimum? 4. Show that x 2y 2s4 2 x 2ds4 2 y 2d < 16 for all numbers x and y such that | x| < 2 and | y| < 2. 5. Show that the inflection points of the curve y −ssin xdyx lie on the curve y 2sx 4 1 4d −4. 6. Find the point on the parabola y −1 2 x 2 at which the tangent line cuts from the first quadrant the triangle with the smallest area.

7. If a, b, c, and d are constants such that lim x l 0 ax 2 1 sin bx 1 sin cx 1 sin dx 3x 2 1 5x 4 1 7x 6 −8, find the value of the sum a 1 b 1 c 1 d.

8. Evaluate lim xl` sx 1 2d1yx 2 x 1yx sx 1 3d1yx 2 x1yx . 9. Find the highest and lowest points on the curve x 2 1 xy 1 y 2 −12. 10. Show that if f is a differentiable function that satisfies

fsx 1 nd 2 fsxd n −f9sxd

for all real numbers x and all positive integers n, then f is a linear function. 11. If Psa, a 2d is any first-quadrant point on the parabola y −x 2, let Q be the point where the normal line at P intersects the parabola again (see the figure). (a) Show that the y-coordinate of Q is smallest when a −1ys2 . (b) Show that the line segment PQ has the shortest possible length when a −1ys2 . 12. For what values of c does the curve y −cx 3 1 e x have inflection points? 13. An isosceles triangle is circumscribed about the unit circle so that the equal sides meet at the point s0, ad on the y-axis (see the figure). Find the value of a that minimizes the lengths of the equal sides. (You may be surprised that the result does not give an equilateral triangle.). 14. Sketch the region in the plane consisting of all points sx, yd such that 2xy < | x 2 y| < x 2 1 y 2 15. The line y −mx 1 b intersects the parabola y −x 2 in points A and B. (See the figure.) Find the point P on the arc AOB of the parabola that maximizes the area of the triangle PAB. 16. ABCD is a square piece of paper with sides of length 1 m. A quarter-circle is drawn from B to D with center A. The piece of paper is folded along EF, with E on AB and F on AD, so that A falls on the quarter-circle. Determine the maximum and minimum areas that the triangle AEF can have. 17. For which positive numbers a does the curve y −a x intersect the line y −x ? 18. For what value of a is the following equation true?

lim x l ` S x 1 a x 2 aD x −e 0 x y

P Q

FIGURE FOR PROBLEM 11

FIGURE FOR PROBLEM 13

O y

x y=≈

y=mx+b P B A

FIGURE FOR PROBLEM 15 Problems Plus

19. Let f sxd −a1 sin x 1 a2 sin 2x 1 ∙∙∙1 an sin nx, where a1, a2 , . . . , an are real numbers and n is a positive integer. If it is given that | f sxd| < | sin x| for all x, show that | a1 1 2a2 1 ∙∙∙1 nan| < 1 20. An arc PQ of a circle subtends a central angle as in the figure. Let As d be the area between the chord PQ and the arc PQ. Let Bs d be the area between the tangent lines PR, QR, and the arc. Find

lim l 01 As d Bs d

21. The speeds of sound c1 in an upper layer and c2 in a lower layer of rock and the thick­ness h of the upper layer can be determined by seismic exploration if the speed of sound in the lower layer is greater than the speed in the upper layer. A dynamite charge is detonated at a point P and the transmitted signals are recorded at a point Q, which is a distance D from P. The first signal to arrive at Q travels along the surface and takes T1 seconds. The next signal travels from P to a point R, from R to S in the lower layer, and then to Q, taking T2 seconds. The third signal is reflected off the lower layer at the midpoint O of RS and takes T3 seconds to reach Q. (See the figure.) (a) Express T1, T2, and T3 in terms of D, h, c1, c2, and . (b) Show that T2 is a minimum when sin −c1yc2 . (c) Suppose that D −1 km, T1 −0.26 s, T2 −0.32 s, and T3 −0.34 s. Find c1, c2, and h.  Note: Geophysicists use this technique when studying the structure of the earth’s crust— searching for oil or examining fault lines, for example.

22. For what values of c is there a straight line that intersects the curve y −x 4 1 cx 3 1 12x 2 2 5x 1 2

in four distinct points?

23. One of the problems posed by the Marquis de l’Hospital in his calculus textbook Analyse des infiniment petits concerns a pulley that is attached to the ceiling of a room at a point C by a rope of length r. At another point B on the ceiling, at a distance d from C (where d . r), a rope of length , is attached and passed through the pulley at F and connected to a weight W. The weight is released and comes to rest at its equilibrium position D. (See the figure.) As l’Hospital argued, this happens when the distance | ED| is maximized. Show that when the system reaches equilibrium, the value of x is

r 4d (r 1 sr 2 1 8d 2 )

Notice that this expression is independent of both W and ,.

24. Given a sphere with radius r, find the height of a pyramid of minimum volume whose base is a square and whose base and triangular faces are all tangent to the sphere. What if the base of the pyramid is a regular n-gon? (A regular n-gon is a polygon with n equal sides and angles.) (Use the fact that the volume of a pyramid is 1 3 Ah, where A is the area of the base.) 25. Assume that a snowball melts so that its volume decreases at a rate proportional to its surface area. If it takes three hours for the snowball to decrease to half its original volume, how much longer will it take for the snowball to melt completely?

26. A hemispherical bubble is placed on a spherical bubble of radius 1. A smaller hemispherical bubble is then placed on the first one. This process is continued until n chambers, including the sphere, are formed. (The figure shows the case n −4.) Use mathematical induction to prove that the maximum height of any bubble tower with n chambers is 1 1 sn . FIGURE FOR PROBLEM 20 P

Q ¨ | A(¨) | B(¨) | R

FIGURE FOR PROBLEM 21 D

h

R ¨

speed of sound=c™ Q

O S ¨ speed of sound=c¡ P

FIGURE FOR PROBLEM 23 r C

F

D d B | E | x

FIGURE FOR PROBLEM 26

Copyright 2021 Cengage Learning. All Rights Reserved. May not be copied, scanned, or duplicated, in whole or in part. Due to electronic rights, some third party content may be suppressed from the eBook and/or eChapter(s). Editorial review has deemed that any suppressed content does not materially affect the overall learning experience. Cengage Learning reserves the right to remove additional content at any time if subsequent rights restrictions require it.
