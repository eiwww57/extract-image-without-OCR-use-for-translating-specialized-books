# 9.5 Linear Equations

SECTION 9.5 Linear Equations where c is a constant and M is the carrying capacity.

(a) Solve this differential equation.

(b) Compute lim t l ` Pstd.

(c) Graph the Gompertz function for M −1000, P0 −100, and c −0.05, and compare it with the logistic function in Example 2. What are the similarities? What are the differences?

(d) We know from Exercise 13 that the logistic function grows fastest when P −My2. Use the Gompertz differential equation to show that the Gompertz function grows fastest when P −Mye. 23. In a seasonal-growth model, a periodic function of time is introduced to account for seasonal variations in the rate of growth. Such variations could, for example, be caused by seasonal changes in the availability of food.

(a) Find the solution of the seasonal-growth model dP dt −kP cossrt 2 d Ps0d −P0

where k, r, and  are positive constants.

(b) By graphing the solution for several values of k, r, and , explain how the values of k, r, and  affect the solution. What can you say about lim t l ` Pstd ? 24. Suppose we alter the differential equation in Exercise 23 as follows: dP dt −kP cos2srt 2 d Ps0d −P0

(a) Solve this differential equation with the help of a table of integrals or a computer.

(b) Graph the solution for several values of k, r, and . How do the values of k, r, and  affect the solution? What can you say about lim t l ` Pstd in this case? 25. Graphs of logistic functions (Figures 2 and 3) look suspiciously similar to the graph of the hyperbolic tangent function (Figure 3.11.3). Explain the similarity by showing that the logistic function given by Equation 7 can be written as Pstd −1 2M f1 1 tanh(1 2kst 2 cd)g where c −sln Adyk. Thus the logistic function is really just a shifted hyperbolic tangent. ; ; ; 20. Consider the differential equation dP dt −0.08PS1 2 P 1000D 2 c as a model for a fish population, where t is measured in weeks and c is a constant.

(a) Draw direction fields for various values of c.

(b) From your direction fields in part (a), determine the values of c for which there is at least one equilibrium sol­ution. For what values of c does the fish population always die out?

(c) Use the differential equation to prove what you discovered graphically in part (b).­

(d) What would you recommend for a limit to the weekly catch of this fish population? 21. There is considerable evidence to support the theory that for some species there is a minimum population m such that the species will become extinct if the size of the population falls below m. This condition can be incorporated into the logistic equation by introducing the factor s1 2 myPd. Thus the mod­ified logistic model is given by the differential equation dP dt −kPS1 2 P MDS1 2 m PD

(a) Use the differential equation to show that any solution is increasing if m , P , M and decreasing if 0 , P , m.

(b) For the case where k −0.08, M −1000, and m −200, draw a direction field and use it to sketch several solution curves. Describe what happens to the population for various initial populations. What are the equilibrium solutions?

(c) Solve the differential equation explicitly, either by using partial fractions or with a computer. Use the initial population P0.

(d) Use the solution in part (c) to show that if P0 , m, then the species will become extinct. [Hint: Show that the numerator in your expression for Pstd is 0 for some value of t.] 22. The Gompertz Function Another model for a growth function for a limited population is given by the Gompertz function, which is a solution of the differential equation dP dt −c lnS PDP Linear Equations In Section 9.3 we learned how to solve separable first-order differential equations. In this section we investigate a method for solving a class of differential equations that are not necessarily separable. 9.5

# CHAPTER 9    Differential Equations

■ Linear Differential Equations A first-order linear differential equation is one that can be put into the form dy dx 1 Psxdy −Qsxd where P and Q are continuous functions on a given interval. This type of equation occurs frequently in various sciences, as we will see. An example of a linear equation is xy9 1 y −2x because, for x ± 0, it can be written in the form y9 1 1 x y −2 Notice that this differential equation is not separable because it’s impossible to factor the expression for y9 as a function of x times a function of y. But we can still solve the equa­ tion xy9 1 y −2x by noticing, by the Product Rule, that xy9 1 y −sxyd9 and so we can rewrite the equation as sxyd9 −2x If we now integrate both sides of this equation, we get xy −x 2 1 C or y −x 1 C If we had been given the differential equation in the form of Equation 2, we would have had to take the preliminary step of multiplying each side of the equation by x. It turns out that every first-order linear differential equation can be solved in a similar fashion by multiplying both sides of Equation 1 by a suitable function Isxd called an integrating factor. We try to find I so that the left side of Equation 1, when multiplied by Isxd, becomes the derivative of the product Isxdy : Isxd(y9 1 Psxdy) −(Isxdy)9 If we can find such a function I, then Equation 1 becomes (Isxdy)9 −Isxd Qsxd Integrating both sides, we would have Isxdy −y Isxd Qsxd dx 1 C so the solution would be ysxd − Isxd Fy Isxd Qsxd dx 1 CG To find such an I, we expand Equation 3 and cancel terms: Isxdy9 1 Isxd Psxdy −(Isxdy)9 −I9sxdy 1 Isxdy9 Isxd Psxd −I9sxd

SECTION 9.5 Linear Equations This is a separable differential equation for I, which we solve as follows: y dI I −y Psxd dx ln |I| −y Psxd dx I −Ae y Psxd dx where A −6e C. We are looking for a particular integrating factor, not the most general one, so we take A −1 and use Isxd −e y Psxd dx Thus a formula for the general solution to Equation 1 is provided by Equation 4, where I is given by Equation 5. Instead of memorizing this formula, however, we just remember the form of the integrating factor. To solve the linear differential equation y9 1 Psxdy −Qsxd, multiply both sides by the integrating factor Isxd −e y Psxd dx and then integrate both sides. EXAMPLE 1 Solve the differential equation dy dx 1 3x 2y −6x 2. SOLUTION The given equation is linear since it has the form of Equation 1 with Psxd −3x 2 and Qsxd −6x 2. An integrating factor is Isxd −e y 3x 2 dx −e x 3 Multiplying both sides of the differential equation by e x 3, we get

e x 3 dy dx 1 3x 2e x 3y −6x 2e x 3 or dx se x 3yd −6x 2e x 3 (Product Rule) Integrating both sides, we have e x 3y −y 6x 2e x 3 dx −2e x 3 1 C

y −2 1 Ce2x 3

■ EXAMPLE 2 Find the solution of the initial-value problem x 2y9 1 xy −1 x . 0 ys1d −2 SOLUTION We must first divide both sides by the coefficient of y9 to put the differential equation into the standard form given in Equation 1: y9 1 1 x y −1 x 2 x . 0 The integrating factor is Isxd −e y s1yxd dx −e ln x −x _3 _1.5 1.8 C=2 C=1 C=_2 C=_1 C=0 Figure 1 shows the graphs of several members of the family of solutions in Example 1. Notice that they all approach 2 as x l `. FIGURE 1

# CHAPTER 9    Differential Equations

Multiplication of Equation 6 by x gives xy9 1 y −1 x or sxyd9 −1 Then xy −y 1 x dx −ln x 1 C and so y −ln x 1 C Since ys1d −2, we have 2 −ln 1 1 C −C Therefore the solution to the initial-value problem is

y −ln x 1 2

■ EXAMPLE 3 Solve y9 1 2xy −1. SOLUTION The given equation is in the standard form for a linear equation. Multiplying by the integrating factor e y 2x dx −e x 2 we get e x 2y9 1 2xe x 2y −e x 2

or (e x 2y)9 −e x 2

Therefore e x 2y −y e x 2 dx 1 C Recall from Section 7.5 that y e x 2 dx can’t be expressed in terms of elementary functions. Nonetheless, it’s a perfectly good function and we can leave the answer as y −e2x 2 y e x 2 dx 1 Ce2x 2 Another way of writing the solution, using Part 1 of the Fundamental Theorem of Calculus, is y −e2x 2 y 0 e t 2 dt 1 Ce2x 2 (Any number can be chosen for the lower limit of integration.) ■ ■ Application to Electric Circuits In Section 9.2 we considered the simple electric circuit shown in Figure 4: an electro­- motive force (usually a battery or generator) produces a voltage of Estd volts (V) and a current of Istd amperes (A) at time t. The circuit also contains a resistor with a resistance of R ohms (V) and an inductor with an inductance of L henries (H). Ohm’s Law gives the drop in voltage due to the resistor as RI. The voltage drop due to the inductor is LsdIydtd. One of Kirchhoff’s laws says that the sum of the voltage drops is equal to the supplied voltage Estd. Thus we have L dI dt 1 RI −Estd (1, 2) _5 The solution of the initial-value problem in Example 2 is shown in Figure 2. FIGURE 2 C=2 C=_2 2.5 _2.5 _2.5 2.5 Even though the solutions of the differential equation in Example 3 are expressed in terms of an integral, they can still be graphed by a computer (Figure 3). FIGURE 3 FIGURE 4 R E switch

SECTION 9.5 Linear Equations which is a first-order linear differential equation. The solution gives the current I at time t. EXAMPLE 4 Suppose that in the simple circuit of Figure 4 the resistance is 12 V and the inductance is 4 H. If a battery gives a constant voltage of 60 V and the switch is closed when t −0 so the current starts with Is0d −0, find (a) Istd, (b) the current after 1 second, and (c) the limiting value of the current. SOLUTION (a) If we put L −4, R −12, and Estd −60 in Equation 7, we obtain the initial-value problem 4 dI dt 1 12I −60 Is0d −0 or dt 1 3I −15 Is0d −0 Multiplying by the integrating factor e y 3 dt −e 3t, we get e 3t dI dt 1 3e 3tI −15e 3t dt se 3tId −15e 3t e 3tI −y 15e 3t dt −5e 3t 1 C Istd −5 1 Ce23t Since Is0d −0, we have 5 1 C −0, so C −25 and Istd −5s1 2 e23td (b) After 1 second the current is Is1d −5s1 2 e23d < 4.75 A (c) The limiting value of the current is given by

t l ` Istd −lim t l ` 5s1 2 e23td −5 2 5 lim t l ` e23t −5 2 0 −5 ■ EXAMPLE 5 Suppose that the resistance and inductance remain as in Example 4 but, instead of the battery, we use a generator that produces a variable voltage of Estd −60 sin 30t volts. Find Istd. SOLUTION This time the differential equation becomes 4 dI dt 1 12I −60 sin 30t or dI dt 1 3I −15 sin 30t The same integrating factor e 3t gives dt se 3tId −e 3t dI dt 1 3e 3tI −15e 3t sin 30t The differential equation in Exam­ple 4 is both linear and separable, so an alternative method is to solve it as a separable equation (Example 9.3.4). If we replace the battery by a generator, however, we get an equation that is lin­ear but not separable (Example 5). Figure 5 shows how the current in Example 4 approaches its limiting value. FIGURE 5 2.5 y=5 Figure 6 shows the graph of the current when the battery is replaced by a generator. FIGURE 6 _2 2.5

# CHAPTER 9    Differential Equations

Using the formula in entry 98 of the Table of Integrals (or a computer), we have e 3tI −y 15e 3t sin 30t dt −15 e 3t 909 s3 sin 30t 2 30 cos 30td 1 C I − 101 ssin 30t 2 10 cos 30td 1 Ce23t Since Is0d −0, we get 2 50 101 1 C −0 so Istd − 101ssin 30t 2 10 cos 30td 1 50 101e23t ■ 9.5 Exercises 1–4 Determine whether the differential equation is linear. If it is linear, then write it in the form of Equation 1. 1. y9 1 xsy −x 2 2. y9 2 x −y tan x 3. uet −t 1 st du dt 4. dR dt 1 t cos R −e2t 5–16 Solve the differential equation. 5. y9 1 y −1 6. y9 2 y −e x 7. y9 −x 2 y 8. 4x 3y 1 x 4y9 −sin3x 9. xy9 1 y −sx 10. 2xy9 1 y −2sx 11. xy9 2 2y −x 2, x . 0 12. y9 2 3x 2y −x 2 13. t 2 dy dt 1 3ty −s1 1 t 2 , t . 0 14. t ln t dr dt 1 r −te t 15. y9 1 y cos x −x 16. y9 1 2xy −x 3 e x 2 17–24 Solve the initial-value problem. 17. xy9 1 y −3x 2, ys1d −4 18. xy9 2 2y −2x, ys2d −0 19. x 2y9 1 2xy −ln x, ys1d −2 20. t 3 dy dt 1 3t 2y −cos t, ysd −0 21. t du dt −t 2 1 3u, t . 0, us2d −4 22. xy9 1 y −x ln x, ys1d −0 23. xy9 −y 1 x 2 sin x, ysd −0 24. sx 2 1 1d dy dx 1 3xsy 2 1d −0, ys0d −2 25–26 Solve the differential equation and graph several members of the family of solutions. How does the solution curve change as C varies? 25. xy9 1 2y −e x 26. xy9 −x 2 1 2y 27–29 Bernoulli Differential Equations A Bernoulli differential equation (named after James Bernoulli) is of the form dy dx 1 Psxdy −Qsxdy n 27. Observe that, if n −0 or 1, the Bernoulli equation is linear. For other values of n, show that the substitution u −y 12n transforms the Bernoulli equation into the linear equation du dx 1 s1 2 ndPsxdu −s1 2 ndQsxd 28. Solve the differential equation xy9 1 y −2xy 2. 29. Solve the differential equation y9 1 2 x y − y 3 x 2 . 30. Solve the second-order equation xy0 1 2y9 −12x 2 by making the substitution u −y9. 31. In the circuit shown in Figure 4, a battery supplies a constant voltage of 40 V, the inductance is 2 H, the resistance is 10 V, and Is0d −0.

(a) Find Istd.

(b) Find the current after 0.1 seconds. 32. In the circuit shown in Figure 4, a generator supplies a voltage of Estd −40 sin 60t volts, the inductance is 1 H, the resistance is 20 V, and Is0d −1 A.

(a) Find Istd.

(b) Find the current after 0.1 seconds.

(c) Graph the current function. 33. The figure shows a circuit containing an electromotive force, a capacitor with a capacitance of C farads (F ), and a resistor ; ;

SECTION 9.5 Linear Equations Solve this equation and find the concentration after 20 minutes. 38. A tank with a capacity of 400 L is full of a mixture of water and chlorine with a concentration of 0.05 g of chlorine per liter. In order to reduce the concentration of chlorine, fresh water is pumped into the tank at a rate of 4 Lys. The mixture is kept stirred and is pumped out at a rate of 10 Lys. Find the amount of chlorine in the tank as a function of time. 39. An object with mass m is dropped from rest and we assume that the air resistance is proportional to the speed of the object. If sstd is the distance dropped after t seconds, then the speed is v −s9std and the acceleration is a −v9std. If t is the acceleration due to gravity, then the downward force on the object is mt 2 cv, where c is a positive constant, and Newton’s Second Law gives m dv dt −mt 2 cv

(a) Solve this as a linear equation to show that v −mt c s1 2 e2ctymd

(b) What is the limiting velocity?

(c) Find the distance the object has fallen after t seconds. 40. If we ignore air resistance, we can conclude that heavier objects fall no faster than lighter objects. But if we take air resistance into account, our conclusion changes. Use the expression for the velocity of a falling object in Exercise 39(a) to find dvydm and show that heavier objects do fall faster than lighter ones. 41. (a) Show that the substitution z −1yP transforms the logistic differential equation P9 −kPs1 2 PyMd into the linear differential equation z9 1 kz −k

(b) Solve the linear differential equation in part (a) and thus obtain an expression for Pstd. Compare with Equation 9.4.7. 42. To account for seasonal variation in the logistic differential equation, we could allow k and M to be functions of t : dP dt −kstd PS1 2 P MstdD

(a) Verify that the substitution z −1yP transforms this equation into the linear equation dz dt 1 kstd z −kstd Mstd

(b) Write an expression for the solution of the linear equation in part (a) and use it to show that if the carrying with a resistance of R ohms (V). The voltage drop across the capacitor is QyC, where Q is the charge (in coulombs), so in this case Kirchhoff’s Law gives RI 1 Q C −Estd But I −dQydt (see Example 3.7.3), so we have R dQ dt 1 1 C Q −Estd Suppose the resistance is 5 V, the capacitance is 0.05 F, a battery gives a constant voltage of 60 V, and the initial charge is Qs0d −0 C. Find the charge and the current at time t. E R 34. In the circuit of Exercise 33, R −2 V, C −0.01 F, Qs0d −0, and Estd −10 sin 60t. Find the charge and the current at time t. 35. Let Pstd be the performance level of someone learning a skill as a function of the training time t. The graph of P is called a learning curve. In Exercise 9.1.27 we proposed the differential equation dP dt −kfM 2 Pstdg as a reasonable model for learning, where k is a positive constant. Solve it as a linear differential equation and use your solution to graph the learning curve. 36. Two new workers were hired for an assembly line. Jim processed 25 units during the first hour and 45 units during the second hour. Mark processed 35 units during the first hour and 50 units the second hour. Using the model of Exercise 35 and assuming that Ps0d −0, estimate the maximum number of units per hour that each worker is capable of processing. 37. In Section 9.3 we looked at mixing problems in which the volume of fluid remained constant and saw that such problems give rise to separable differentiable equations. (See Example 9.3.6.) If the rates of flow into and out of the system are different, then the volume is not constant and the resulting differential equation is linear but not separable. A tank contains 100 L of water. A solution with a salt concentration of 0.4 kgyL is added at a rate of 5 Lymin. The solution is kept mixed and is drained from the tank at a rate of 3 Lymin. If ystd is the amount of salt (in kilograms) after t minutes, show that y satisfies the differential equation dy dt −2 2 3y 100 1 2t

# CHAPTER 9    Differential Equations

capacity M is constant, then Pstd − 1 1 CMe 2y kstd dt

Deduce that if y` 0 kstd dt −`, then limt l ` Pstd −M. [This will be true if kstd −k0 1 a cos bt with k0 . 0, which describes a positive intrinsic growth rate with a periodic seasonal variation.]

(c) If k is constant but M varies, show that zstd −e2kt y t 0 ke ks Mssd ds 1 Ce2kt

and use l’Hospital’s Rule to deduce that if Mstd has a limit as tl`, then Pstd has the same limit. Suppose you throw a ball into the air. Do you think it takes longer to reach its maximum height or to fall back to earth from its maximum height? We will solve the problem in this project, but before getting started, think about that situation and make a guess based on your physical intuition. 1. A ball with mass m is projected vertically upward from the earth’s surface with a positive initial velocity v0. We assume the forces acting on the ball are the force of gravity and a retarding force of air resistance with direction opposite to the direction of motion and with magnitude p| vstd|, where p is a positive constant and vstd is the velocity of the ball at time t. In both the ascent and the descent, the total force acting on the ball is 2pv 2 mt. [During ascent, vstd is positive and the resistance acts downward; during descent, vstd is negative and the resistance acts upward.] So, by Newton’s Second Law, the equation of motion is mv9 −2pv 2 mt Solve this linear differential equation to show that the velocity is vstd −Sv0 1 mt p De2ptym 2 mt p (Note that this differential equation is also separable.) 2. Show that the height of the ball, until it hits the ground, is ystd −Sv0 1 mt p D m p s1 2 e2ptymd 2 mtt p 3. Let t1 be the time that the ball takes to reach its maximum height. Show that t1 −m p lnS mt 1 pv0 mt D Find this time for a ball with mass 1 kg and initial velocity 20 mys. Assume the air resistance is 1 10 of the speed. 4. Let t2 be the time at which the ball falls back to earth. For the particular ball in Prob­lem 3, estimate t2 by using a graph of the height function ystd. Which is faster, going up or coming down? 5. In general, it’s not easy to find t2 because it’s impossible to solve the equation ystd −0 explicitly. We can, however, use an indirect method to determine whether ascent or descent is faster: we determine whether ys2t1d is positive or negative. Show that ys2t1d −m 2t p2 Sx 2 1 x 2 2 ln xD In modeling force due to air resistance, various functions have been used, depending on the physical characteristics and speed of the ball. Here we use a linear model, 2pv, but a quadratic model (2pv 2 on the way up and pv2 on the way down) is another possibility for higher speeds (see Exercise 9.3.52). For a golf ball, experiments have shown that a good model is 2pv 1.3 going up and p| v| 1.3 coming down. But no matter which force func­tion 2f svd is used [where f svd . 0 for v . 0 and f svd , 0 for v , 0 ], the answer to the question remains the same. See F. Brauer, “What Goes Up Must Come Down, Eventually,” American Mathematical Monthly 108 (2001), pp. 437–40. ; APPLIED PROJECT WHICH IS FASTER, GOING UP OR COMING DOWN?
