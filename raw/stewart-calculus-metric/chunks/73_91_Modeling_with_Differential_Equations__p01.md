# 9.1 Modeling with Differential Equations

Modeling with Differential Equations

In describing the process of modeling in Chapter 1, we talked about formulating a mathematical model of a real-world problem either through intuitive reasoning about the phenomenon or from a physical law based on evidence from experiments. The mathematical model often takes the form of a differential equation, that is, an equation that contains an unknown function and some of its derivatives. This is not surprising because in a real-world situation we often notice that changes occur and we want to predict future behavior on the basis of how current values change. We begin by examining several examples of how differential equations arise when we model physical phenomena.

■ Models for Population Growth One model for the growth of a population is based on the assumption that the population grows at a rate proportional to the size of the population. That is a reasonable assumption for a population of bacteria or animals under ideal conditions (unlimited environment, ade­quate nutrition, absence of predators, immunity from disease). Let’s identify and name the variables in this model:

t −time sthe independent variabled

P −the number of individuals in the population sthe dependent variabled

The rate of growth of the population is the derivative dPydt. So our assumption that the rate of growth of the population is proportional to the population size is written as the equation

1 dP dt −kP

where k is the proportionality constant. Equation 1 is our first model for population growth; it is a differential equation because it contains an unknown function P and its derivative dPydt. Having formulated a model, let’s look at its consequences. If we rule out a population of 0, then Pstd . 0 for all t. So, if k . 0, then Equation 1 shows that P9std . 0 for all t. This means that the population is always increasing. In fact, as Pstd increases, Equation 1 shows that dPydt becomes larger. In other words, the growth rate increases as the population increases. Let’s try to think of a solution of Equation 1. This equation asks us to find a function whose derivative is a constant multiple of itself. We know from Chapter 3 that exponential functions have that property. In fact, if we let Pstd −Ce kt, then

P9std −Cske ktd −ksCe ktd −kPstd

Thus any exponential function of the form Pstd −Ce kt is a solution of Equation 1. In Section 9.4, we will see that there is no other solution. Allowing C to vary through all the real numbers, we get the family of solutions Pstd −Ce kt whose graphs are shown in Figure 1. But populations have only positive values and so we are interested only in the solutions with C . 0. If we are concerned 9.1

Now is a good time to read (or reread) the discussion of mathematical modeling in Section 1.2.

FIGURE 1 The family of solutions of dPydt −kP t P

only with values of t greater than the initial time t −0, then Figure 2 shows the physically meaningful solutions. Putting t −0, we get Ps0d −Ce ks0d −C, so the constant C turns out to be the initial population, Ps0d. Equation 1 is appropriate for modeling population growth under ideal conditions, but we have to recognize that a more realistic model must reflect the fact that a given environment has limited resources. Many populations start by increasing in an exponential manner, but the population levels off when it approaches its carrying capacity M (or decreases toward M if it ever exceeds M). For a model to take into account both trends, it should satisfy both of the following assumptions: ● dP dt < kP if P is small (Initially, the growth rate is proportional to P.) ● dP dt , 0 if P . M (P decreases if it ever exceeds M.) One way to incorporate both assumptions is to assume that the rate of population growth is proportional to both the population and the difference between the carrying capacity and the population. The corresponding differential equation is dPydt −cPsM 2 Pd, where c is the proportionality constant, or equivalently,

2 dP dt −kPS1 2 P MD where k −cM Notice that if P is small compared with M, then PyM is close to 0 and so dPydt < kP. If P . M, then 1 2 PyM is negative and so dPydt , 0. Equation 2 is called the logistic differential equation and was proposed by the Dutch mathematical biologist Pierre-François Verhulst in the 1840s as a model for world popula­tion growth. We will develop techniques that enable us to find explicit solutions of the logistic equation in Section 9.4, but for now we can deduce qualitative characteristics of the solutions directly from Equation 2. We first observe that the constant functions Pstd −0 and Pstd −M are solutions because, in either case, one of the factors on the right side of Equation 2 is zero. (This certainly makes physical sense: if the population is ever either 0 or at the carrying capacity, it stays that way.) In general, constant solutions of a differential equation, like these two solutions, are called equilibrium solutions. If the initial population Ps0d lies between 0 and M, then the right side of Equation 2 is positive, so dPydt . 0 and the population increases. But if the population exceeds the carrying capacity sP . Md, then 1 2 PyM is negative, so dPydt , 0 and the population decreases. Notice that in either case, if the population approaches the carrying capacity sP l Md, then dPydt l 0, which means the population levels off. So we expect that the solutions of the logistic differential equation have graphs that look something like the ones in Figure 3. Notice that the graphs move away from the equilibrium solution P −0 and move toward the equilibrium solution P −M.

■ A Model for the Motion of a Spring Let’s now look at an example of a model from the physical sciences. We consider the motion of an object with mass m at the end of a vertical spring (as in Figure 4). In Sec­ tion 6.4 we discussed Hooke’s Law, which says that if the spring is stretched (or compressed) x units from its natural length, then it exerts a force that is proportional to x :

restoring force −2kx

where k is a positive constant (called the spring constant). If we ignore any external 0 t P

FIGURE 2 The family of solutions Pstd −Cekt with C . 0 and t > 0

FIGURE 3 Solutions of the logistic equation t P

0 P=M

P =0 equilibrium solutions

m

x 0

x m equilibrium position

FIGURE 4

resisting forces (due to air resistance or friction) then, by Newton’s Second Law (force equals mass times acceleration), we have

3 m d 2x dt 2 −2kx

This is an example of what is called a second-order differential equation because it involves second derivatives. Let’s see what we can guess about the form of the solution directly from the equation. We can rewrite Equation 3 in the form

d 2x dt 2 −2 k m x

This says that the second derivative of x is proportional to x but has the opposite sign. We know two functions with this property, the sine and cosine functions. In fact, it turns out that all solutions of Equation 3 can be written as combinations of certain sine and cosine functions (see Exercise 16). This is not surprising; we expect the spring to oscillate about its equilibrium position and so it is natural to think that trigonometric functions are involved.

■ General Differential Equations In general, a differential equation is an equation that contains an unknown function and one or more of its derivatives. The order of a differential equation is the order of the highest derivative that occurs in the equation. Thus Equations 1 and 2 are first-order equations and Equation 3 is a second-order equation. In all three of those equations the independent variable is called t and represents time, but in general the independent variable doesn’t have to represent time. For example, when we consider the differential equation

4 y9 −xy

it is understood that y is an unknown function of x. A function f is called a solution of a differential equation if the equation is satisfied when y −fsxd and its derivatives are substituted into the equation. Thus f is a solution of Equation 4 if f9sxd −xfsxd for all values of x in some interval. When we are asked to solve a differential equation we are expected to find all possible solutions of the equation. We have already solved some particularly simple differential equations, namely, those of the form y9 −fsxd For instance, we know that the general solution of the differential equation y9 −x 3 is given by y −x 4 4 1 C

where C is an arbitrary constant. But, in general, solving a differential equation is not an easy matter. There is no systematic technique that enables us to solve all differential equations. In Section 9.2, however, we will see how to draw rough graphs of solutions even when we have no explicit formula. We will also learn how to find numerical approximations to solutions.

EXAMPLE 1 Determine whether the function y −x 1 1yx is a solution of the given differential equation. (a) xy9 1 y −2x (b) xy0 1 2y9 −0 SOLUTION The first and second derivatives of y −x 1 1yx (with respect to x) are y9 −1 2 1yx 2 and y0 −2yx 3. (a) Substituting the expressions for y and y9 into the left side of the differential equation, we get xy9 1 y −xS1 2 1 | x 2D 1Sx 1 1 | xD −x 2 1 x 1 x 1 1 x −2x Because 2x is equal to the right side of the differential equation, y −x 1 1yx is a solution. (b) Substituting for y9 and y0, the left side becomes xy0 1 2y9 −xS 2 x 3D 1 2S1 2 1 x 2D −2 x 2 1 2 2 2 x 2 −2

which is not equal to the right side of the differential equation. Thus y −x 1 1yx is not a solution. ■

EXAMPLE 2 Show that every member of the family of functions y −1 1 ce t 1 2 ce t is a solution of the differential equation y9 −1 2sy 2 2 1d. SOLUTION We use the Quotient Rule to differentiate the expression for y :

y9 −s1 2 ce tdsce td 2 s1 1 ce tds2ce td s1 2 ce td2 −ce t 2 c 2e 2t 1 ce t 1 c 2e 2t s1 2 ce td2 − 2ce t s1 2 ce td2

The right side of the differential equation becomes

1 2sy 2 2 1d −1 2 FS 1 1 ce t 1 2 ce tD 2 2 1G −1 2 F s1 1 ce td2 2 s1 2 ce td2 s1 2 ce td2 G −1 2 4cet s1 2 cetd2 − 2cet s1 2 cetd2

This shows that the left and right sides of the differential equation are equal. Therefore, for every value of c, the given function is a solution of the differential equation. ■ Figure 5 shows graphs of seven members of the family in Example 2. The differential equation shows that if y < 61, then y9 < 0. That is borne out by the flatness of the graphs near y −1 and y −21. 5

_5 _5 5

FIGURE 5

When applying differential equations, we are usually not as interested in finding a family of solutions (the general solution) as we are in finding a solution that satisfies some additional requirement. In many physical problems we need to find the particular solution that satisfies a condition of the form yst0d −y0 . This is called an initial condition, and the problem of finding a solution of the differential equation that satisfies the initial condition is called an initial-value problem. Geometrically, when we impose an initial condition, we look at the family of solution curves and pick the one that passes through the point st0, y0d. Physically, this corresponds to measuring the state of a system at time t0 and using the solution of the initial-value problem to predict the future behavior of the system.

EXAMPLE 3 Find a solution of the differential equation y9 −1 2sy 2 2 1d that satisfies the initial condition ys0d −2. SOLUTION From Example 2 we know that for any value of c, the function

y −1 1 ce t 1 2 ce t

is a solution of this differential equation. Substituting the values t −0 and y −2, we get

2 −1 1 ce 0 1 2 ce 0 −1 1 c 1 2 c

Solving this equation for c, we get 2 2 2c −1 1 c, which gives c −1 3. So the solution of the initial-value problem is

y − 1 1 1 3e t 1 2 1 3e t −3 1 e t 3 2 e t

The graph of the solution is shown in Figure 6. The curve is the one member of the family of solution curves from Figure 5 that passes through the point s0, 2d. ■ FIGURE 6 5

_5 _5 5 (0, 2)

9.1 Exercises

1–5 Write a differential equation that models the given situation. In each case the stated rate of change is with respect to time t. 1. The rate of change of the radius r of a tree trunk is inversely proportional to the radius. 2. The rate of change of the velocity v of a falling body is constant. 3. For a car with maximum velocity M, the rate of change of the velocity v of the car is proportional to the difference between M and v. 4. When an infectious disease is introduced into a city of fixed population N, the rate of change of the number y of infected individuals is proportional to the product of the number of infected individuals and the number of noninfected individuals. 5. When an advertising campaign for a new product is introduced into a city of fixed population N, the rate of change of the number y of individuals who have heard about the product at time t is proportional to the number of individuals in the population who have not yet heard about the product.

6–12 Determine whether the given function is a solution of the differential equation. 6. y −sin x 2 cos x ; y9 1 y −2 sin x 7. y −2 | 3e x 1 e22x ; | y9 1 2y −2e x 8. y −tan x ; y9 2 y 2 −1 9. y −sx ; xy9 2 y −0 10. y −s1 2 x 2 ; yy9 2 x −0

(d) Find a solution of the initial-value problem

y9 −xy 3 ys0d −2

21. A population is modeled by the differential equation

dP dt −1.2PS1 2 P 4200D (a) For what values of P is the population increasing? (b) For what values of P is the population decreasing? (c) What are the equilibrium solutions? 22. The Fitzhugh-Nagumo model for the electrical impulse in a neuron states that, in the absence of relaxation effects, the electrical potential in a neuron vstd obeys the differential equation

dv dt −2v fv2 2 s1 1 adv 1 ag

where a is a positive constant such that 0 , a , 1. (a) For what values of v is v unchanging (that is, dvydt −0) ? (b) For what values of v is v increasing? (c) For what values of v is v decreasing? 23. Explain why the functions with the given graphs can’t be solutions of the differential equation

dy dt −e tsy 2 1d2

y

t 1 1 y

t 1 1 (a) (b)

24. The function with the given graph is a solution of one of the following differential equations. Decide which is the correct equation and justify your answer.

0 x y

A. y9 −1 1 xy | B. y9 −22xy | C. y9 −1 2 2xy 11. y −x 3; x 2y0 2 6y −0 12. y −ln x; xy0 2 y9 −0

13–14 Show that the given function is a solution of the initial-value problem. 13. y −2t cos t 2 t ; t dy dt −y 1 t 2sin t, ysd −0

14. y −5e2x 1 x ; dy dx 2 2y −1 2 2x, ys0d −5

15. (a) For what values of r does the function y −e rx satisfy the differential equation 2y0 1 y9 2 y −0 ? (b) If r1 and r2 are the values of r that you found in part (a), show that every member of the family of functions y −ae r1x 1 be r2x is also a solution. 16. (a) For what values of k does the function y −cos kt satisfy the differential equation 4y0 −225y ? (b) For those values of k, verify that every member of the family of functions y −A sin kt 1 B cos kt is also a solution.

17. Which of the following functions are solutions of the differential equation y0 1 y −sin x ? (a) y −sin x (b) y −cos x (c) y −1 | 2 x sin x | (d) y −21 | 2 x cos x

18. (a) Show that every member of the family of functions y −sln x 1 Cdyx is a solution of the differential equation x 2y9 1 xy −1. (b) Illustrate part (a) by graphing several members of the family of solutions on a common screen. (c) Find a solution of the differential equation that satisfies the initial condition ys1d −2. (d) Find a solution of the differential equation that satisfies the initial condition ys2d −1. 19. (a) What can you say about a solution of the equation y9 −2y 2 just by looking at the differential equation? (b) Verify that all members of the family y −1ysx 1 Cd are solutions of the equation in part (a). (c) Can you think of a solution of the differential equation y9 −2y 2 that is not a member of the family in part (b)? (d) Find a solution of the initial-value problem y9 −2y 2 ys0d −0.5

20. (a) What can you say about the graph of a solution of the equation y9 −xy 3 when x is close to 0? What if x is large? (b) Verify that all members of the family y −sc 2 x 2d21y2 are solutions of the differential equation y9 −xy 3. (c) Graph several members of the family of solutions on a common screen. Do the graphs confirm what you predicted in part (a)? ;

;
