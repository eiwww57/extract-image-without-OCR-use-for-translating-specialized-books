# 4.8 Newton's Method

Newton’s Method

Suppose that a car dealer offers to sell you a car for $18,000 or for payments of $375 per month for five years. You would like to know what monthly interest rate the dealer is, in effect, charging you. To find the answer, you have to solve the equation

1 48xs1 1 xd60 2 s1 1 xd60 1 1 −0

(The details are explained in Exercise 41.) How would you solve such an equation? For a quadratic equation ax 2 1 bx 1 c −0 there is a well-known formula for the solutions. For third- and fourth-degree equations there are also formulas for the solutions, but they are extremely complicated. If f is a polynomial of degree 5 or higher, there is no such formula. Likewise, there is no formula that will enable us to find the exact solutions of a transcendental equation such as cos x −x. We can find an approximate solution to Equation 1 by plotting the left side of the equation and finding the x-intercepts. Using a graphing calculator (or computer), and after experimenting with viewing rectangles, we pro­duce the graph in Figure 1. We see that in addition to the solution x −0, which doesn’t interest us, there is a solution between 0.007 and 0.008. Zooming in shows that the x-intercept is approximately 0.0076. If we need more accuracy than graphing provides, we can use a calculator or computer algebra system to solve the equation numerically. If we do so, we find that the solution, correct to nine decimal places, is 0.007628603. How do these devices solve equations? They use a variety of methods, but most of them make some use of Newton’s method, also called the Newton-Raphson method. We will explain how this method works, partly to show what happens inside a calculator or computer, and partly as an application of the idea of linear approximation. 4.8

0.15

_0.05 0 0.012

FIGURE 1

Try to solve Equation 1 numerically using a calculator or computer. Some machines are not able to solve it. Others are successful but require you to specify a starting point for the search. 3. How much faster is the speed for minimum energy than the speed for minimum power? 4. In applying the equation of Problem 1 to bird flight we split the term Av3 into two parts: Abv3 for the bird’s body and Awv3 for its wings. Let x be the fraction of flying time spent in flapping mode. If m is the bird’s mass and all the lift occurs during flapping, then the lift is mtyx and so the power needed during flapping is

Pflap −sAb 1 Awdv 3 1 Bsmtyxd2 v

The power while wings are folded is Pfold −Abv3. Show that the average power over an entire flight cycle is

P −xPflap 1 s1 2 xdPfold −Ab v3 1 xAw v3 1 Bm2t2 xv

5. For what value of x is the average power a minimum? What can you conclude if the bird flies slowly? What can you conclude if the bird flies faster and faster? 6. The average energy over a cycle is E −Pyv. What value of x minimizes E?

The geometry behind Newton’s method is shown in Figure 2. We wish to solve an equation of the form fsxd −0, so the solutions of the equation correspond to the x-intercepts of the graph of f. The solution that we are trying to find is labeled r in the figure. We start with a first approximation x1, which is obtained by guess­ing, or from a rough sketch of the graph of f, or from a computer-generated graph of f. Consider the tangent line L to the curve y −fsxd at the point sx1, fsx1dd and look at the x-intercept of L, labeled x2. The idea behind Newton’s method is that the tangent line is close to the curve and so its x-intercept, x2, is close to the x-intercept of the curve (namely, the solution r that we are seeking). Because the tangent is a line, we can easily find its x-intercept. To find a formula for x2 in terms of x1 we use the fact that the slope of L is f9sx1d, so its equation is y 2 fsx1d −f9sx1dsx 2 x1d Since the x-intercept of L is x2, we know that the point sx2, 0d is on the line, and so 0 2 fsx1d −f9sx1dsx2 2 x1d If f9sx1d ± 0, we can solve this equation for x2: x2 −x1 2 fsx1d f9sx1d We use x2 as a second approximation to r. Next we repeat this procedure with x1 replaced by the second approximation x2, using the tangent line at sx2, fsx2dd. This gives a third approximation: x3 −x2 2 fsx2d f9sx2d If we keep repeating this process, we obtain a sequence of approximations x1, x2, x3, x4, . . . as shown in Figure 3. In general, if the nth approximation is xn and f9sxnd ± 0, then the next approximation is given by

2 xn11 −xn 2 fsxnd f9sxnd

If the numbers xn become closer and closer to r as n becomes large, then we say that the sequence converges to r and we write

lim n l ` xn −r Although the sequence of successive approximations converges to the desired solution for fun­ctions of the type illustrated in Figure 3, in certain circumstances the sequence may not converge. For example, consider the situation shown in Figure 4. You can see that x2 is a worse approximation than x1. This is likely to be the case when f9sx1d is close to 0. It might even happen that an approximation (such as x3 in Figure 4) falls outside the domain of f. Then Newton’s method fails and a better initial approximation x1 should be chosen. See Exercises 31–34 for specific examples in which Newton’s method works very slowly or does not work at all.

EXAMPLE 1 Starting with x1 −2, find the third approximation x3 to the solution of the equation x 3 2 2x 2 5 −0. SOLUTION We apply Newton’s method with fsxd −x 3 2 2x 2 5 and f9sxd −3x 2 2 2 y

0 x {x¡, f(x¡)}

x™ x¡ L r y=ƒ

FIGURE 2

y

0 | x£ | x™ | x¡ | x x¢ r {x™, f(x™)} {x¡, f(x¡)}

FIGURE 3

Sequences are discussed in more detail in Section 11.1.

x y

0 r x™ x£ x¡

FIGURE 4

Newton himself used this equation to illustrate his method and he chose x1 −2 after some experimentation because fs1d −26, fs2d −21, and fs3d −16. Equation 2 becomes xn11 −xn 2 fsxnd | f9sxnd −xn 2 xn | 3 2 2xn 2 5 3xn 2 2 2

With n −1 we have x2 −x1 2 fsx1d | f9sx1d −x1 2 x1 | 3 2 2x1 2 5 3x1 2 2 2 −2 2 23 2 2s2d 2 5 3s2d2 2 2 −2.1

Then with n −2 we obtain

x3 −x2 2 x2 3 2 2x2 2 5 3x2 2 2 2 −2.1 2 s2.1d3 2 2s2.1d 2 5 3s2.1d2 2 2 < 2.0946

It turns out that this third approximation x3 < 2.0946 is accurate to four decimal places. n

Suppose that we want to achieve a given accuracy, say to eight decimal places, using Newton’s method. How do we know when to stop? The rule of thumb that is generally used is: stop when successive approximations xn and xn11 agree to eight decimal places. (A precise statement concerning accuracy in Newton’s method will be given in Exercise 11.11.39.) Notice that the procedure in going from n to n 1 1 is the same for all values of n. (It is called an iterative process.) This means that Newton’s method is particularly convenient for use with a programmable calculator or a computer.

EXAMPLE 2 Use Newton’s method to find s 6 2 correct to eight decimal places. SOLUTION First we observe that finding s 6 2 is equivalent to finding the positive solution of the equation x 6 2 2 −0 so we take fsxd −x 6 2 2. Then f9sxd −6x 5 and Formula 2 (Newton’s method) becomes xn11 −xn 2 fsxnd | f9sxnd −xn 2 xn | 6 2 2 6xn 5

If we choose x1 −1 as the initial approximation, then we obtain x2 < 1.16666667 x3 < 1.12644368 x4 < 1.12249707 x5 < 1.12246205 x6 < 1.12246205

Since x5 and x6 agree to eight decimal places, we conclude that s | 6 2 | < 1.12246205 to eight decimal places. n Figure 5 shows the geometry behind the first step in Newton’s method in Example 1. Since f 9s2d −10, the tangent line to y −x3 2 2x 2 5 at s2, 21d has equation y −10x 2 21 so its x-intercept is x 2 −2.1.

1

1.8 2.2

_2 y=10x-21 x™ y=˛-2x-5

FIGURE 5

EXAMPLE 3 Find, correct to six decimal places, the solution of the equation cos x −x. SOLUTION We first rewrite the equation in standard form: cos x 2 x −0. Therefore we let fsxd −cos x 2 x. Then f9sxd −2sin x 2 1, so Formula 2 becomes

xn11 −xn 2 cos xn 2 xn 2sin xn 2 1 −xn 1 cos xn 2 xn sin xn 1 1

In order to guess a suitable value for x1 we sketch the graphs of y −cos x and y −x in Figure 6. It appears that they intersect at a point whose x-coordinate is somewhat less than 1, so let’s take x1 −1 as a convenient first approximation. Then, remembering to put our calculator in radian mode, we get x2 < 0.75036387 x3 < 0.73911289 x4 < 0.73908513 x5 < 0.73908513 Since x4 and x5 agree to six decimal places (eight, in fact), we conclude that the solution of the equation, correct to six decimal places, is 0.739085. n

Instead of using the rough sketch in Figure 6 to get a starting approximation for Newton’s method in Example 3, we could have used the more accurate graph that a calculator or computer provides. Figure 7 suggests that we use x1 −0.75 as the initial approximation. Then Newton’s method gives x2 < 0.73911114 x3 < 0.73908513 x4 < 0.73908513 and so we obtain the same answer as before, but with one fewer step. 1 y

x π y=cos x y=x

π 2

FIGURE 6

1

0 1 y=x y=cos x

FIGURE 7

4.8 Exercises

1. The figure shows the graph of a function f. Suppose that Newton’s method is used to approximate the solution s of the equation f sxd −0 with initial approximation x1 −6. (a) Draw the tangent lines that are used to find x2 and x3, and esti­mate the numerical values of x2 and x3. (b) Would x1 −8 be a better first approximation? Explain.

x y

0 1

1 r s

2. Follow the instructions for Exercise 1(a) but use x1 −1 as the starting approximation for finding the solution r. 3. Suppose the tangent line to the curve y −f sxd at the point s2, 5d has the equation y −9 2 2x. If Newton’s method is used to locate a solution of the equation f sxd −0 and the initial approximation is x1 −2, find the second approximation x2. 4. For each initial approximation, determine graphically what happens if Newton’s method is used for the function whose graph is shown. (a) x1 −0 | (b) x1 −1 | (c) x1 −3 (d) x1 −4 (e) x1 −5

3 y

0 5 1 x

23–28 Use Newton’s method to find all the solutions of the equation correct to eight decimal places. Start by looking at a graph to find initial approximations. 23. 22x7 2 5x4 1 9x 3 1 5 −0 24. x 5 2 3x 4 1 x 3 2 x 2 2 x 1 6 −0

25. x x 2 1 1 −s1 2 x 26. cossx 2 2 xd −x 4

27. s4 2 x 3 −e x2

28. lnsx 2 1 2d − 3x sx 2 1 1

29. (a) Apply Newton’s method to the equation x 2 2 a −0 to derive the following square-root algorithm (used by the ancient Babylonians to compute sa ): xn11 −1 2Sxn 1 a xnD (b) Use part (a) to compute s1000 correct to six decimal places. 30. (a) Apply Newton’s method to the equation 1yx 2 a −0 to derive the following reciprocal algorithm:

xn11 −2xn 2 axn 2

(This algorithm enables a computer to find reciprocals without actually dividing.) (b) Use part (a) to compute 1y1.6984 correct to six decimal places. 31. Explain why Newton’s method doesn’t work for finding the solution of the equation x 3 2 3x 1 6 −0 if the initial approximation is chosen to be x1 −1. 32. (a) Use Newton’s method with x1 −1 to find the solution of the equation x 3 2 x −1 correct to six decimal places. (b) Solve the equation in part (a) using x1 −0.6 as the initial approximation. (c) Solve the equation in part (a) using x1 −0.57. (You definitely need a programmable calculator for this part.) (d) Graph f sxd −x 3 2 x 2 1 and its tangent lines at x1 −1, 0.6, and 0.57 to explain why Newton’s method is so sensitive to the value of the initial approximation. 33. Explain why Newton’s method fails when applied to the equation s 3 x −0 with any initial approximation x1 ± 0. Illustrate your explanation with a sketch. 34. If f sxd −H sx 2s2x if x > 0 if x , 0

then the solution of the equation f sxd −0 is x −0. Explain ;

; 5. For which of the initial approximations x1 −a, b, c, and d do you think Newton’s method will work and lead to the solution of the equation f sxd −0?

y

0 a | b | c | d x f

6–8 Use Newton’s method with the specified initial approximation x1 to find x3, the third approximation to the solution of the given equation. (Give your answer to four decimal places.) 6. 2x 3 2 3x 2 1 2 −0, x1 −21 7. 2 x 2 x 2 1 1 −0, x1 −2 8. x 5 −x 2 1 1, x1 −1

9. Use Newton’s method with initial approximation x1 −21 to find x2, the second approximation to the solution of the equation x 3 1 x 1 3 −0. Explain how the method works by first graphing the function and its tangent line at s21, 1d. 10. Use Newton’s method with initial approximation x1 −1 to find x2, the second approximation to the solution of the equation x4 2 x 2 1 −0. Explain how the method works by first graphing the function and its tangent line at s1, 21d. 11–12 Use Newton’s method to approximate the given number correct to eight decimal places. 11. s | 4 75 | 12. s | 8 500

13–14 (a) Explain how we know that the given equation must have a solution in the given interval. (b) Use Newton’s method to approximate the solution correct to six decimal places. 13. 3x4 2 8x 3 1 2 −0, f2, 3g 14. 22x 5 1 9x4 2 7x3 2 11x −0, f3, 4g

15–16 Use Newton’s method to approximate the indicated solution of the equation correct to six decimal places. 15. The negative solution of cos x −x 2 2 4 16. The positive solution of e 2x −x 1 3

17–22 Use Newton’s method to find all solutions of the equation correct to six decimal places. 17. sin x −x 2 1 18. cos 2x −x 3

19. 2x −2 2 x2 20. ln x − 1 x 2 3 21. arctan x −x 2 2 3 22. x 3 −5x 2 3 ;

;
