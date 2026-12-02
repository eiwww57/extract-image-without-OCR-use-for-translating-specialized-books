# 9.2 Direction Fields and Euler's Method

25. Match the differential equations with the solution graphs labeled I–IV. Give reasons for your choices. (a) y9 −1 1 x 2 1 y 2 (b) y9 −xe2x22y2

(c) y9 − 1 1 1 e x21y2 (d) y9 −sinsxyd cossxyd

y

x

x y

x y

x y I II

III IV 0 0

0 0

26. Suppose you have just poured a cup of freshly brewed coffee with temperature 95°C in a room where the tempera­ture is 20°C. (a) When do you think the coffee cools most quickly? What happens to the rate of cooling as time goes by? Explain. (b) Newton’s Law of Cooling states that the rate of cooling of an object is proportional to the temperature difference between the object and its surroundings, provided that this difference is not too large. Write a differential equation that expresses Newton’s Law of Cooling for this particular situation. What is the initial condition? In view of your answer to part (a), do you think this differential equation is an appropriate model for cooling? (c) Make a rough sketch of the graph of the solution of the initial-value problem in part (b). 27. Psychologists interested in learning theory study learning curves. A learning curve is the graph of a function Pstd, the performance of someone learning a skill as a function of the training time t. The derivative dPydt represents the rate at which performance improves. (a) When do you think P increases most rapidly? What happens to dPydt as t increases? Explain. (b) If M is the maximum level of performance of which the learner is capable, explain why the differential equation

dP dt −ksM 2 Pd k a positive constant

is a reasonable model for learning. (c) Make a rough sketch of a possible solution of this differential equation.

28. Von Bertalanffy’s equation states that the rate of growth in length of an individual fish is proportional to the difference between the current length L and the asymptotic length L ` (in centimeters). (a) Write a differential equation that expresses this idea. (b) Make a rough sketch of the graph of a solution of a typical initial-value problem for this differential equation.

29. Differential equations have been used extensively in the study of drug dissolution for patients given oral medications. One such equation is the Weibull equation for the concentration cstd of the drug:

dc dt −k t b scs 2 cd

where k and cs are positive constants and 0 , b , 1. Verify that

cstd −cs(1 2 e2 t 12b)

is a solution of the Weibull equation for t . 0, where −kys1 2 bd. What does the differential equation say about how drug dissolution occurs?

Direction Fields and Euler’s Method

Unfortunately, it’s impossible to solve most differential equations in the sense of obtaining an explicit formula for the solution. In this section we show that, despite the absence of an explicit solution, we can still learn a lot about the solution through a graphical approach (direction fields) or a numerical approach (Euler’s method). 9.2

■ Direction Fields Suppose we are asked to sketch the graph of the solution of the initial-value problem

y9 −x 1 y ys0d −1

We don’t know a formula for the solution, so how can we possibly sketch its graph? Let’s think about what the differential equation means. The equation y9 −x 1 y tells us that the slope at any point sx, yd on the graph (called the solution curve) is equal to the sum of the x- and y-coordinates of the point (see Figure 1). In particular, because the curve passes through the point s0, 1d, its slope there must be 0 1 1 −1. So a small portion of the solution curve near the point s0, 1d looks like a short line segment through s0, 1d with slope 1. (See Figure 2.) As a guide to sketching the rest of the curve, let’s draw short line segments at a number of points sx, yd with slope x 1 y. The result is called a direction field and is shown in Figure 3. For instance, the line segment at the point s1, 2d has slope 1 1 2 −3. The direction field allows us to visualize the general shape of the solution curves by indicating the direction in which the curves proceed at each point.

0 | 1 | 2 | x y

(0, 1)

0 | 1 | 2 | x y

FIGURE 3 Direction field for y9 −x 1 y FIGURE 4 The solution curve through (0, 1)

Now we can sketch the solution curve through the point s0, 1d by following the direc­ tion field as in Figure 4. Notice that we have drawn the curve so that it is parallel to near­by line segments. In general, suppose we have a first-order differential equation of the form

y9 −Fsx, yd

where Fsx, yd is some expression in x and y. The differential equation says that the slope of a solution curve at a point sx, yd on the curve is Fsx, yd. If we draw short line segments with slope Fsx, yd at several points sx, yd, the result is called a direction field (or slope field). These line segments indicate the direction in which a solution curve is heading, so the direction field helps us visualize the general shape of these curves.

EXAMPLE 1 (a) Sketch the direction field for the differential equation y9 −x 2 1 y 2 2 1. (b) Use part (a) to sketch the solution curve that passes through the origin. FIGURE 1 A solution of y9 −x 1 y Slope at (¤, ﬁ) is ¤+ﬁ. Slope at (⁄, ›) is ⁄+›.

0 x y

FIGURE 2 Beginning of the solution curve through (0, 1) 0 x y

(0, 1) Slope at (0, 1) is 0+1=1.

SOLUTION (a) We start by computing the slope at several points in the following table:

x | 22 | 21 | 0 | 1 | 2 | 22 | 21 | 0 | 1 | 2 | . . .

y | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | . . .

y9 −x 2 1 y 2 2 1 | 3 | 0 | 21 | 0 | 3 | 4 | 1 | 0 | 1 | 4 | . . .

Now we draw short line segments with these slopes at these points. The result is the direction field shown in Figure 5.

0 x y

_2 | _1 | 1 | 2 1 2

-1

_2

FIGURE 6 0 x y

_2 | _1 | 1 1 2

-1

_2 2

FIGURE 5

(b) We start at the origin and move to the right in the direction of the line segment (which has slope 21). We continue to draw the solution curve so that it moves parallel to the nearby line segments. The resulting solution curve is shown in Figure 6. Returning to the origin, we draw the solution curve to the left as well. ■

The more line segments we draw in a direction field, the clearer the picture becomes. Of course, it’s tedious to compute slopes and draw line segments by hand for a huge number of points, but computers are well suited for this task. Figure 7 shows a more detailed, computer-drawn direction field for the differential equation in Example 1. It enables us to draw, with reasonable accuracy, the solution curves with y-intercepts 22, 21, 0, 1, and 2. Now let’s see how direction fields give insight into physical situations. The simple electric circuit shown in Figure 8 contains an electromotive force (usually a battery or generator) that produces a voltage of Estd volts (V) and a current of Istd amperes (A) at time t. The circuit also contains a resistor with a resistance of R ohms (V) and an inductor with an inductance of L henries (H). Ohm’s Law gives the drop in voltage due to the resistor as RI. The voltage drop due to the inductor is LsdIydtd. One of Kirchhoff’s laws says that the sum of the voltage drops is equal to the supplied voltage Estd. Thus we have

1 L dI dt 1 RI −Estd

which is a first-order differential equation that models the current I at time t. 3

_3 _3 3

FIGURE 7

EXAMPLE 2 Suppose that in the simple circuit of Figure 8 the resistance is 12 V, the inductance is 4 H, and a battery gives a constant voltage of 60 V. (a) Draw a direction field for Equation 1 with these values. (b) What can you say about the limiting value of the current? (c) Identify any equilibrium solutions. (d) If the switch is closed when t −0 so the current starts with Is0d −0, use the direction field to sketch the solution curve.

SOLUTION (a) If we put L −4, R −12, and Estd −60 in Equation 1, we get 4 dI dt 1 12I −60 or dI dt −15 2 3I The direction field for this differential equation is shown in Figure 9.

0 | 1 | t I

2 3 2 4 6

(b) It appears from the direction field that all solutions approach the value 5 A, that is,

lim t l ` Istd −5 (c) From the direction field we see that the constant function Istd −5 is an equilibrium solution. Indeed, we can verify this directly from the differential equation dIydt −15 2 3I. If Istd −5, then the left side is dIydt −0 and the right side is 15 2 3s5d −0. (d) We use the direction field to sketch the solution curve that passes through s0, 0d, as shown in red in Figure 10.

0 | 1 | t I

2 3 2 4 6

 ■ R

E

switch L

FIGURE 8

FIGURE 9

Recall that an equilibrium solution is a constant solution (its graph is a horizontal line).

FIGURE 10

Notice from Figure 9 that the line segments along any horizontal line are parallel. That is because the independent variable t does not occur on the right side of the equation I9 −15 2 3I. In general, a differential equation of the form y9 −fsyd in which the independent variable is missing from the right side, is called autonomous. For such an equation, the slopes corresponding to two different points with the same y-coordinate must be equal. This means that if we know one solution to an autonomous differential equation, then we can obtain infinitely many others just by shifting the graph of the known solution to the right or left. In Figure 10 we have shown the solutions that result from shifting the solution curve of Example 2 one and two time units (namely, seconds) to the right. They correspond to closing the switch when t −1 or t −2.

■ Euler’s Method The basic idea behind direction fields can be used to find numerical approximations to solutions of differential equations. We illustrate the method on the initial-value problem that we used to introduce direction fields: y9 −x 1 y ys0d −1 The differential equation tells us that y9s0d −0 1 1 −1, so the solution curve has slope 1 at the point s0, 1d. As a first approximation to the solution we could use the linear approximation Lsxd −x 1 1. In other words, we could use the tangent line at s0, 1d as a rough approximation to the solution curve (see Figure 11).

y

x 0 1 1 y=L(x) solution curve

FIGURE 11 First Euler approximation y

x 0 1 1

0.5 1.5

FIGURE 12 Euler approximation with step size 0.5 y

x 0 1 1

0.25

FIGURE 13 Euler approximation with step size 0.25

Euler’s idea was to improve on this approximation by proceeding only a short distance along this tangent line and then making a midcourse correction by changing direction as indicated by the direction field. Figure 12 shows what happens if we start out along the tangent line but stop when x −0.5. (This horizontal distance traveled is called the step size.) Since Ls0.5d −1.5, we have ys0.5d < 1.5 and we take s0.5, 1.5d as the starting point for a new line segment. The differential equation tells us that y9s0.5d −0.5 1 1.5 −2, so we use the linear function y −1.5 1 2sx 2 0.5d −2x 1 0.5 as an approximation to the solution for x . 0.5 (the purple segment in Figure 12). If we decrease the step size from 0.5 to 0.25, we get the better Euler approximation shown in Figure 13. In general, Euler’s method says to start at the point given by the initial value and proceed in the direction indicated by the direction field. Stop after a short distance, look at

the slope at the new location, and proceed in that direction. Keep stopping and changing direction according to the direction field. Euler’s method does not produce the exact solution to an initial-value problem—it gives approximations. But by decreasing the step size (and therefore increasing the number of midcourse corrections), we obtain successively better approximations to the exact solution. (Compare Figures 11, 12, and 13.) For the general first-order initial-value problem y9 −Fsx, yd, ysx0d −y0, our aim is to find approximate values for the solution at equally spaced numbers x0, x1 −x0 1 h, x2 −x1 1 h, . . . , where h is the step size. The differential equation tells us that the slope at sx0, y0d is y9 −Fsx0, y0d, so Figure 14 shows that the approximate value of the solution when x −x1 is y1 −y0 1 hFsx0, y0d

Similarly, y2 −y1 1 hFsx1, y1d

In general, yn −yn21 1 hFsxn21, yn21d

Euler’s Method Approximate values for the solution of the initial-value problem y9 −Fsx, yd, ysx0d −y0, with step size h, at xn −xn21 1 h, are yn −yn21 1 hFsxn21, yn21d n −1, 2, 3, . . .

EXAMPLE 3 Use Euler’s method with step size 0.1 to construct a table of approximate values for the solution of the initial-value problem

y9 −x 1 y ys0d −1

SOLUTION We are given that h −0.1, x0 −0, y0 −1, and Fsx, yd −x 1 y. So we have

y1 −y0 1 hFsx0, y0d −1 1 0.1s0 1 1d −1.1

y2 −y1 1 hFsx1, y1d −1.1 1 0.1s0.1 1 1.1d −1.22

y3 −y2 1 hFsx2, y2d −1.22 1 0.1s0.2 1 1.22d −1.362

This means that if ysxd is the exact solution, then ys0.3d < 1.362. Proceeding with similar calculations, we get the values in the table:

n | xn | yn | n | xn | yn

1 | 0.1 | 1.100000 | 6 | 0.6 | 1.943122 2 | 0.2 | 1.220000 | 7 | 0.7 | 2.197434 3 | 0.3 | 1.362000 | 8 | 0.8 | 2.487178 4 | 0.4 | 1.528200 | 9 | 0.9 | 2.815895 5 | 0.5 | 1.721020 | 10 | 1.0 | 3.187485 ■

For a more accurate table of values in Example 3 we could decrease the step size. But for a large number of small steps the amount of computation is considerable and so we need to program a calculator or computer to carry out these calculations. The following table shows the results of applying Euler’s method with decreasing step size to the initialvalue problem of Example 3. Computer software that produces numerical approximations to solutions of differential equations uses methods that are refinements of Euler’s method. Although Euler’s method is simple and not as accurate, it is the basic idea on which the more accurate methods are based. y

0 | x¸ | ⁄ | x y¸ h h F(x¸, y¸) (⁄, ›) slope=F(x¸, y¸)

FIGURE 14

Notice that the Euler estimates in the table below seem to be approaching limits, namely, the true values of ys0.5d and ys1d. Figure 15 shows graphs of the Euler approximations with step sizes 0.5, 0.25, 0.1, 0.05, 0.02, 0.01, and 0.005. They are approaching the exact solution curve as the step size h approaches 0.

FIGURE 15 Euler approximation approaching the exact solution 0 x y

0.5 1 1

EXAMPLE 4 In Example 2 we discussed a simple electric circuit with resistance 12 V, inductance 4 H, and a battery with voltage 60 V. If the switch is closed when t −0, we modeled the current I at time t by the initial-value problem

dI dt −15 2 3I Is0d −0

Estimate the current in the circuit half a second after the switch is closed. SOLUTION We use Euler’s method with Fst, Id −15 2 3I, t0 −0, I0 −0, and step size h −0.1 second:

I1 −0 1 0.1s15 2 3 0d −1.5

I2 −1.5 1 0.1s15 2 3 1.5d −2.55

I3 −2.55 1 0.1s15 2 3 2.55d −3.285

I4 −3.285 1 0.1s15 2 3 3.285d −3.7995

I5 −3.7995 1 0.1s15 2 3 3.7995d −4.15965

So the current after 0.5 s is

Is0.5d < 4.16 A ■ Step size Euler estimate of ys0.5d Euler estimate of ys1d

0.500 | 1.500000 | 2.500000 0.250 | 1.625000 | 2.882813 0.100 | 1.721020 | 3.187485 0.050 | 1.757789 | 3.306595 0.020 | 1.781212 | 3.383176 0.010 | 1.789264 | 3.409628 0.005 | 1.793337 | 3.423034 0.001 | 1.796619 | 3.433848

Euler Leonhard Euler (1707–1783) was the leading mathematician of the mid- 18th century and the most prolific mathematician of all time. He was born in Switzerland but spent most of his career at the academies of science supported by Catherine the Great in St. Petersburg and Frederick the Great in Berlin. The collected works of Euler (pronounced Oiler) fill about 100 la ge volumes. As the French physicist Arago said, “Euler calculated without apparent effort, as men breathe or as eagles sustain themselves in the air.” Euler’s calculations and writings were not diminished by raising 13 children or being totally blind for the last 17 years of his life. In fact, when blind, he dictated his discoveries to his helpers from his prodigious memory and imagination. His treatises on calculus and most other mathematical subjects became the standard for mathematics instruction and the equation e i 1 1 −0 that he discovered brings together the fi e most famous numbers in all of mathematics.

9.2 Exercises

1. A direction field for the differential equation y9 −x cos y is shown. (a) Sketch the graphs of the solutions that satisfy the given initial conditions. (i) ys0d −0 (ii) ys0d −0.5 (iii) ys0d −1 (iv) ys0d −1.6 (b) Find all the equilibrium solutions.

x y

0.5 1.0 1.5 2.0

_2 | _1 | 0 | 1 | 2

2. A direction field for the differential equation y9 −tan( 1 2 y) is shown. (a) Sketch the graphs of the solutions that satisfy the given initial conditions. (i) ys0d −1 (ii) ys0d −0.2 (iii) ys0d −2 (iv) ys1d −3 (b) Find all the equilibrium solutions.

x y

1 2 3 4

_2 | _1 | 0 | 1 | 2

3–6 Match the differential equation with its direction field (labeled I–IV). Give reasons for your answer. 3. y9 −2 2 y 4. y9 −xs2 2 yd 5. y9 −x 1 y 2 1 6. y9 −sin x sin y y

0 x 4

2 _2 2 y

0 x 2 _2 2

_2 I II

y

0 x 4

2 _2 2 y

0 x 2 _2 2

_2 III IV

7. Use the direction field labeled I (above) to sketch the graphs of the solutions that satisfy the given initial conditions. (a) ys0d −1 | (b) ys0d −2.5 | (c) ys0d −3.5 8. Use the direction field labeled III (above) to sketch the graphs of the solutions that satisfy the given initial conditions. (a) ys0d −1 | (b) ys0d −2.5 | (c) ys0d −3.5

9–10 Sketch a direction field for the differential equation. Then use it to sketch three solution curves. 9. y9 −1 | 2y | 10. y9 −x 2 y 1 1

11–14 Sketch the direction field of the differential equa­tion. Then use it to sketch a solution curve that passes through the given point. 11. y9 −y 2 2x, s1, 0d 12. y9 −xy 2 x 2, s0, 1d 13. y9 −y 1 xy, s0, 1d 14. y9 −x 1 y 2, s0, 0d

15–16 Use a computer to draw a direction field for the given differential equation. Get a printout and sketch on it the solution curve that passes through s0, 1d. Compare your sketch to a computer-drawn solution curve. 15. y9 −x 2 y 2 1 | 2y2 | 16. y9 −cossx 1 yd ;

17. Use a computer to draw a direction field for the differential equation y9 −y 3 2 4y. Get a printout and sketch on it solutions that satisfy the initial condition ys0d −c for various values of c. For what values of c does limt l ` ystd exist? What are the possible values for this limit? 18. Make a rough sketch of a direction field for the autonomous differential equation y9 −f syd, where the graph of f is as shown. How does the limiting behavior of solutions depend on the value of ys0d?

_2 | _1 | 0 | 1 | 2 | y f(y)

19. (a) Use Euler’s method with each of the following step sizes to estimate the value of ys0.4d, where y is the solution of the initial-value problem y9 −y, ys0d −1. (i) h −0.4 | (ii) h −0.2 | (iii) h −0.1 (b) We know that the exact solution of the initial-value problem in part (a) is y −e x. Draw, as accurately as you can, the graph of y −e x, 0 < x < 0.4, together with the Euler approximations using the step sizes in part (a). (Your sketches should resemble Figures 11, 12, and 13.) Use your sketches to decide whether your estimates in part (a) are underestimates or overestimates. (c) The error in Euler’s method is the difference between the exact value and the approximate value. Find the errors made in part (a) in using Euler’s method to estimate the true value of ys0.4d, namely, e 0.4. What happens to the error each time the step size is halved? 20. A direction field for a differential equation is shown. Draw, with a ruler, the graphs of the Euler approximations to the solution curve that passes through the origin. Use step sizes h −1 and h −0.5. Will the Euler estimates be under­ estimates or overestimates? Explain.

y 2

1

0 | 1 | 2 | x 21. Use Euler’s method with step size 0.5 to compute the approximate y-values y1, y2, y3, and y4 of the solution of the initial-value problem y9 −y 2 2x, ys1d −0. 22. Use Euler’s method with step size 0.2 to estimate ys1d, where ysxd is the solution of the initial-value problem y9 −x 2 y 2 1 2y2, ys0d −1. 23. Use Euler’s method with step size 0.1 to estimate ys0.5d, where ysxd is the solution of the initial-value problem y9 −y 1 xy, ys0d −1. 24. (a) Use Euler’s method with step size 0.2 to estimate ys0.6d, where ysxd is the solution of the initial-value problem y9 −cossx 1 yd, ys0d −0. (b) Repeat part (a) with step size 0.1. 25. (a) Program a calculator or computer to use Euler’s method to compute ys1d, where ysxd is the solution of the initial-value problem

dy dx 1 3x 2y −6x 2 ys0d −3

(i) h −1 (ii) h −0.1 (iii) h −0.01 (iv) h −0.001 (b) Verify that y −2 1 e2x 3 is the exact solution of the differential equation. (c) Find the errors in using Euler’s method to compute ys1d with the step sizes in part (a). What happens to the error when the step size is divided by 10? 26. (a) Use Euler’s method with step size 0.01 to calculate ys2d, where y is the solution of the initial-value problem y9 −x 3 2 y 3 ys0d −1 (b) Compare your answer to part (a) to the value of ys2d that appears on a computer-drawn solution curve. 27. The figure shows a circuit containing an electromotive force, a capacitor with a capacitance of C farads (F), and a resistor with a resistance of R ohms (V). The voltage drop across the capacitor is QyC, where Q is the charge (in cou­ lombs, C), so in this case Kirchhoff’s Law gives

RI 1 Q C −Estd

But I −dQydt, so we have

R dQ dt 1 1 C Q −Estd

Suppose the resistance is 5 V, the capacitance is 0.05 F, and a battery gives a constant voltage of 60 V. (a) Draw a direction field for this differential equation. (b) What is the limiting value of the charge? (c) Is there an equilibrium solution? (d) If the initial charge is Qs0d −0 C, use the direction field to sketch the solution curve. (e) If the initial charge is Qs0d −0 C, use Euler’s method
