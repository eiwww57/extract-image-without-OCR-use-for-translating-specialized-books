# 5.5 The Substitution Rule

1. (a) Write an expression for a Riemann sum of a function f. Explain the meaning of the notation that you use. (b) If f sxd > 0, what is the geometric interpretation of a Riemann sum? Illustrate with a diagram. (c) If f sxd takes on both positive and negative values, what is the geometric interpretation of a Riemann sum? Illustrate with a diagram.

2. (a) Write the definition of the definite integral of a continuous function from a to b. (b) What is the geometric interpretation of y b a f sxd dx if f sxd > 0? (c) What is the geometric interpretation of y b a f sxd dx if f sxd takes on both positive and negative values? Illustrate with a diagram.

3. State the Midpoint Rule.

4. State both parts of the Fundamental Theorem of Calculus. 5. (a) State the Net Change Theorem. (b) If rstd is the rate at which water flows into a reservoir, what does y | t1 rstd dt represent? | t2 6. Suppose a particle moves back and forth along a straight line with velocity vstd, measured in meters per second, and accelera­tion astd. (a) What is the meaning of y 120 60 vstd dt ? (b) What is the meaning of y 120 60 | vstd| dt ? (c) What is the meaning of y 120 60 astd dt ? 7. (a) Explain the meaning of the indefinite integral y f sxd dx. (b) What is the connection between the definite integral y b a f sxd dx and the indefinite integral y f sxd dx ? 8. Explain exactly what is meant by the statement that “differen­ tiation and integration are inverse processes.” 9. State the Substitution Rule. In practice, how do you use it? Answers to the Concept Check are available at StewartCalculus.com.

1. Use the given graph of f to find the Riemann sum with six subintervals. Take the sample points to be (a) left endpoints and (b) midpoints. In each case draw a diagram and explain what the Riemann sum represents.

2 x y

2

0 6 y=ƒ

2. (a) Evaluate the Riemann sum for f sxd −x 2 2 x 0 < x < 2 with four subintervals, taking the sample points to be right endpoints. Explain, with the aid of a diagram, what the Riemann sum represents. (b) Use the definition of a definite integral (with right end­points) to calculate the value of the integral

y | 0 sx 2 2 xd dx | 2 (c) Use the Fundamental Theorem to check your answer to part (b). (d) Draw a diagram to explain the geometric meaning of the integral in part (b).

3. Evaluate y | 0 (x 1 s1 2 x 2 ) dx | 1 by interpreting it in terms of areas.

4. Express

lim n l ` o n

i−1 sin xi Dx

as a definite integral on the interval f0, g and then evaluate the integral.

5. If y | 0 f sxd dx −10 and y | 6 | 0 f sxd dx −7, find y | 4 | 4 f sxd dx. | 6 6. (a) Write y 5 1 sx 1 2x 5d dx as a limit of Riemann sums, taking the sample points to be right endpoints. Use a computer algebra system to evaluate the sum and to compute the limit. (b) Use the Fundamental Theorem to check your answer to part (a). 7. The figure shows the graphs of f, f 9, and y x 0 f std dt. Identify each graph, and explain your choices.

y

x a b c

8. Evaluate: (a) y 1 0 d dx searctan xd dx (b) d dx y 1 0 earctan x dx

(c) d dx y x 0 earctan t dt

9. The graph of f consists of the three line segments shown. If tsxd −y x 0 f std dt, find ts4d and t9s4d. y

0 | 2 | t 1 f

10. If f is the function in Exercise 9, find t0s4d. 11–42 Evaluate the integral, if it exists. 11. y 0 21 sx 2 1 5xd dx 12. y T 0 sx 4 2 8x 1 7d dx

13. y 1 0 s1 2 x 9d dx 14. y 1 0 s1 2 xd9 dx

15. y 9 1 su 2 2u2 u du 16. y 0 (s | 1 | 4 u 1 1) | 2 du

17. y 1 0 ysy2 1 1d5 dy 18. y 2 0 y 2s1 1 y 3 dy

19. y 5 1 dt st 2 4d2 20. y 1 0 sins3td dt

21. y 1 0 v2 cossv3d dv 22. y 1 21 sin x 1 1 x 2 dx 23. y y4 2y4 t 4 tan t 2 1 cos t dt 24. y 21 22 z 2 1 1 z dz

25. y x x 2 1 1 dx 26. y dx x 2 1 1 EXERCISES

27. y x 1 2 sx 2 1 4x dx 28. y csc2 x 1 1 cot x dx 29. y sin t cos t dt 30. y sin x cosscos xd dx 31. y esx sx dx 32. y sinsln xd x dx

33. y tan x lnscos xd dx 34. y x s1 2 x 4 dx 35. y x 3 1 1 x 4 dx 36. y sinhs1 1 4xd dx 37. y sec tan 1 1 sec d 38. y y4 0 s1 1 tan td3 sec2t dt

39. y xs1 2 xd2y3 dx | 40. y | x x 2 3 dx 41. y 3 0 | x 2 2 4| dx 42. y 4 0 | sx 2 1 | dx

43–44 Evaluate the indefinite integral. Illustrate and check that your answer is reasonable by graphing both the function and its antiderivative (take C −0). 43. y cos x s1 1 sin x dx 44. y x 3 sx 2 1 1 dx

45. Use a graph to give a rough estimate of the area of the region that lies under the curve y −xsx , 0 < x < 4. Then find the exact area. 46. Graph the function f sxd −cos2x sin x and use the graph to guess the value of the integral y 2 0 f sxd dx. Then evaluate the integral to confirm your guess. 47. Find the area under the graph of y −x 2 1 5 and above the x-axis, between x −0 and x −4. 48. Find the area under the graph of y − sin x and above the x-axis, between x −0 and x −y2. 49–50 The regions A, B, and C bounded by the graph of f and the x-axis have areas 3, 2, and 1, respectively. Evaluate the integral. y

x A f

B C

0 1

49. (a) y 5 1 f sxd dx (b)- y 5 1 | f sxd| dx 50. (a) y 4 1 f sxd dx 1 y 5 3 f sxd dx (b)- ;

;

;

y | 1 2f sxd dx 1 y | 3 | 5 3 6f sxd dx 51–56 Find the derivative of the function.

51. Fsxd −y x 0 t 2 1 1 t 3 dt 52. Fsxd −y 1 x st 1 sin t dt

53. tsxd −y x 4 0 cosst 2d dt 54. tsxd −y sin x 1 1 2 t 2 1 1 t 4 dt

55. y −y | sx e t | x t dt 56. y −y 3x11 2x sinst 4d dt

57–58 Use Property 8 of integrals to estimate the value of the integral. 57. y 3 1 sx 2 1 3 dx 58. y 4 2 1 x 3 1 2 dx

59–62 Use the properties of integrals to verify the inequality. 59. y 1 0 x 2 cos x dx < 1 3 60. y y2 y4 sin x x dx < s2 2

61. y 1 0 e x cos x dx < e 2 1 62. y 1 0 x sin21x dx < y4

63. Use the Midpoint Rule with n −6 to approximate y 3 0 sinsx 3d dx. Round to four decimal places.

64. A particle moves along a line with velocity function vstd −t 2 2 t, where v is measured in meters per second. Find (a) the displacement and (b) the distance traveled by the particle during the time interval f0, 5g.

65. Let rstd be the rate at which the world’s oil is consumed, where t is measured in years starting at t −0 on January 1, 2000, and rstd is measured in barrels per year. What does y | 15 rstd dt represent? | 20

66. A radar gun was used to record the speed of a runner at the times given in the table. Use the Midpoint Rule to estimate the distance the runner covered during those 5 seconds.

t (s) | v smysd | t (s) | v smysd

0 | 0 | 3.0 | 10.51 0.5 | 4.67 | 3.5 | 10.67 1.0 | 7.34 | 4.0 | 10.76 1.5 | 8.86 | 4.5 | 10.81 2.0 | 9.73 | 5.0 | 10.81 2.5 10.22

67. A population of honeybees increased at a rate of rstd bees per week, where the graph of r is as shown. Use the

71. Estimate the value of the number c such that the area under the curve y −sinh cx between x −0 and x −1 is equal to 1. 72. Suppose that the temperature in a long, thin rod placed along the x-axis is initially Cys2ad if | x| < a and 0 if | x| . a. It can be shown that if the heat diffusivity of the rod is k, then the temperature of the rod at the point x at time t is

Tsx, td − C as4kt y | 0 e 2sx2ud2ys4ktd du | a To find the temperature distribution that results from an initial hot spot concentrated at the origin, we need to compute lim a l 0 Tsx, td. Use l’Hospital’s Rule to find this limit. 73. If f is a continuous function such that

y x 1 f std dt −sx 2 1de 2x 1 y x 1 e 2t f std dt

for all x, find an explicit formula for f sxd. 74. Suppose h is a function such that hs1d −22, h9s1d −2, h0s1d −3, hs2d −6, h9s2d −5, h0s2d −13, and h0 is continuous everywhere. Evaluate y 2 1 h0sud du. 75. If f 9 is continuous on fa, bg, show that

2 y b a f sxd f 9sxd dx −f f sbdg 2 2 f f sadg 2

76. Find

lim h l 0 1 h y 21h 2 s1 1 t 3 dt

77. If f is continuous on f0, 1g, prove that

y | 0 f sxd dx −y | 1 | 1 0 f s1 2 xd dx

78. Evaluate

lim n l ` 1 n FS 1 nD 9 1S 2 nD 9 1S 3 nD 9 1 ∙∙∙1S n nD 9G ; Midpoint Rule with six subintervals to estimate the increase in the bee population during the first 24 weeks.

r

0 4 | 8 | 12 | 16 | 20 | 24 | t (weeks) 4000 8000 12000

68. Let f sxd −H 2x 2 1 2s1 2 x 2 if 23 < x < 0 if 0 < x < 1

Evaluate y 1 23 f sxd dx by interpreting the integral as a difference of areas. 69. If f is continuous and y 2 0 f sxd dx −6, evaluate y y2 0 f s2 sin d cos d

70. The Fresnel function Ssxd −y 0 sin(1 | x | 2t 2) dt was introduced

in Section 5.3. Fresnel also used the function

Csxd −y | 0 cos(1 | x | 2t 2) dt in his theory of the diffraction of light waves. (a) On what intervals is C increasing? (b) On what intervals is C concave upward? (c) Use a graph to solve the following equation correct to two decimal places:

y | 0 cos(1 | x | 2t 2) dt −0.7 (d) Plot the graphs of C and S on the same screen. How are these graphs related? ;

;

Before you look at the solution of the following example, cover it up and first try to solve the problem yourself.

EXAMPLE Evaluate lim x l3 S x x 2 3 y | 3 sin t | x t dtD. SOLUTION Let’s start by having a preliminary look at the ingredients of the function. What happens to the first factor, xysx 2 3d, when x approaches 3? The numerator approaches 3 and the denominator approaches 0, so we have x x 2 3 l ` as x l 31 and x x 2 3 l 2` as x l 32 The second factor approaches y 3 3 ssin tdyt dt, which is 0. It’s not clear what happens to the function as a whole. (One factor is becoming large while the other is becoming small.) So how do we proceed? One of the principles of problem solving is recognizing something familiar. Is there a part of the function that reminds us of something we’ve seen before? Well, the integral

y | 3 sin t | x t dt

has x as its upper limit of integration and that type of integral occurs in Part 1 of the Fundamental Theorem of Calculus: d dx y x a fstd dt −fsxd

This suggests that differentiation might be involved. Once we start thinking about differentiation, the denominator sx 2 3d reminds us of something else that should be familiar: one of the forms of the definition of the derivative in Chapter 2 is

F9sad −lim x l a Fsxd 2 Fsad x 2 a and with a −3 this becomes

F9s3d −lim x l 3 Fsxd 2 Fs3d x 2 3 So what is the function F in our situation? Notice that if we define

Fsxd −y | 3 sin t | x t dt

then Fs3d −0. What about the factor x in the numerator? That’s just a red herring, so let’s factor it out and put together the calculation:

lim x l3 S x x 2 3 y | 3 sin t | x t dtD −lim x l3 x lim x l3 y | 3 sin t | x t dt

x 2 3 −3 lim x l3 Fsxd 2 Fs3d x 2 3 −3F9s3d −3 sin 3 3 −sin 3 | (FTC1) | n PS Review the Principles of Problem Solving following Chapter 1.

Another approach is to use l’Hospital’s Rule. Problems Plus

1. If x sin x −y x2 0 f std dt, where f is a continuous function, find f s4d. 2. Suppose f is continuous, f s0d −0, f s1d −1, f 9sxd . 0, and y 0 f sxd dx −1 | 1 | 3. Find the value of the integral y | 0 f 21syd dy. | 1 3. If y 4 0 esx22d4 dx −k, find the value of y 4 0 xesx22d4 dx. 4. (a) Graph several members of the family of functions f sxd −s2cx 2 x 2dyc 3 for c . 0 and look at the regions enclosed by these curves and the x-axis. Make a conjecture about how the areas of these regions are related. (b) Prove your conjecture in part (a). (c) Take another look at the graphs in part (a) and use them to sketch the curve traced out by the vertices (highest points) of the family of functions. Can you guess what kind of curve this is? (d) Find an equation of the curve you sketched in part (c).

5. If f sxd −y tsxd 0 1 s1 1 t 3 dt, where tsxd −y cos x 0 f1 1 sinst 2dg dt, find f 9sy2d.

6. If f sxd −y x 0 x 2 sinst 2d dt, find f 9sxd. 7. Evaluate lim x l 0 s1yxd y x 0 s1 2 tan 2td1yt dt. [Assume that the integrand is defined and continuous at t −0; see Exercise 5.3.82.] 8. The figure shows two regions in the first quadrant: Astd is the area under the curve y −sinsx 2d from 0 to t, and Bstd is the area of the triangle with vertices O, P, and st, 0d. Find lim t l 01 fAstdyBstdg.

O y

x t y=sin{≈}

A(t) P{t, sin(t@)}

O y

x t B(t) P{t, sin(t@)}

9. Find the interval fa, bg for which the value of the integral y b a s2 1 x 2 x 2d dx is a maximum.

10. Use an integral to estimate the sum o 10,000

i−1 si .

11. (a) Evaluate y n 0 v xb dx, where n is a positive integer. (b) Evaluate y b a v xb dx, where a and b are real numbers with 0 < a , b. 12. Find d 2 | dx 2 y | x 0 Sy sin t 1 s1 1 u4 duDdt. 13. Suppose the coefficients of the cubic polynomial Psxd −a 1 bx 1 cx 2 1 dx 3 satisfy the equation a 1 b | 2 1 c | 3 1 d 4 −0 Show that the equation Psxd −0 has a solution between 0 and 1. Can you generalize this result for an nth-degree polynomial? 14. A circular disk of radius r is used in an evaporator and is rotated in a vertical plane. If it is to be partially submerged in the liquid so as to maximize the exposed wetted area of the disk, show that the center of the disk should be positioned at a height rys1 1 2 above the surface of the liquid. Problems

;

15. Prove that if f is continuous, then y 0 f sudsx 2 ud du −y | x | x 0 Sy u 0 f std dtD du. 16. The figure shows a parabolic segment, that is, a portion of a parabola cut off by a chord AB. It also shows a point C on the parabola with the property that the tangent line at C is parallel to the chord AB. Archimedes proved that the area of the parabolic segment is 4 3 times the area of the inscribed triangle ABC. Verify Archimedes’ result for the parabola y −4 2 x 2 and the line y −x 1 2.

A C

B

17. Given the point sa,bd in the first quadrant, find the downward-opening parabola that passes through the point sa,bd and the origin such that the area under the parabola is a minimum. 18. The figure shows a region consisting of all points inside a square that are closer to the center than to the sides of the square. Find the area of the region.

2 2 2

2

19. Evaluate

lim n l ` S 1 sn sn 1 1 1 1 sn sn 1 2 1 ∙∙∙1 1 sn sn 1 n D 20. For any number c, we let fcsxd be the smaller of the two numbers sx 2 cd2 and sx 2 c 2 2d2. Then we define tscd −y 1 0 fcsxd dx. Find the maximum and minimum values of tscd if 22 < c < 2.
