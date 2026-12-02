# 9.3 Separable Equations

28. In Exercise 9.1.26 we considered a 95°C cup of coffee in a 20°C room. Suppose it is known that the coffee cools at a rate of 1°C per minute when its temperature is 70°C. (a) What does the differential equation become in this case? (b) Sketch a direction field and use it to sketch the solution curve for the initial-value problem. What is the limiting value of the temperature? (c) Use Euler’s method with step size h −2 minutes to estimate the temperature of the coffee after 10 minutes. with step size 0.1 to estimate the charge after half a second. C

E R

Separable Equations

We have looked at first-order differential equations from a geometric point of view (direction fields) and from a numerical point of view (Euler’s method). What about the symbolic point of view? It would be nice to have an explicit formula for a solution of a differential equation. Unfortunately, that is not always possible. But in this section we examine a certain type of differential equation that can be solved explicitly.

■ Separable Differential Equations A separable equation is a first-order differential equation in which the expression for dyydx can be factored as a function of x times a function of y. In other words, it can be written in the form dy dx −tsxd fsyd The name separable comes from the fact that the expression on the right side can be “sep­ arated” into a function of x and a function of y. Equivalently, if fsyd ± 0, we could write

1 dy dx −tsxd hsyd where hsyd −1yfsyd. To solve this equation we rewrite it in the differential form hsyd dy −tsxd dx so that all y’s are on one side of the equation and all x’s are on the other side. Then we inte­grate both sides of the equation:

2 y hsyd dy −y tsxd dx Equation 2 defines y implicitly as a function of x. In some cases we may be able to solve for y in terms of x. We use the Chain Rule to justify this procedure: If h and t satisfy (2), then d dx Sy hsyd dyD −d dx Sy tsxd dxD so d dy Sy hsyd dyD dy dx −tsxd

and hsyd dy dx −tsxd Thus Equation 1 is satisfied. 9.3

The technique for solving separable differential equations was first used by James Bernoulli (in 1690) in solving a problem about pendulums and by Leibniz (in a letter to Huygens in 1691). John Bernoulli explained the general method in a paper published in 1694.

EXAMPLE 1 (a) Solve the differential equation dy dx −x 2 y 2 . (b) Find the solution of this equation that satisfies the initial condition ys0d −2. SOLUTION (a) We write the equation in terms of differentials and integrate both sides:

y 2dy −x 2dx

y y 2dy −y x 2dx 1 | 3 y 3 −1 | 3 x 3 1 C

where C is an arbitrary constant. (We could have used a constant C1 on the left side and another constant C2 on the right side. But then we could combine these constants by writing C −C2 2 C1.) Solving for y, we get

y −s 3 x 3 1 3C

We could leave the solution like this or we could write it in the form

y −s 3 x 3 1 K

where K −3C. (Since C is an arbitrary constant, so is K.) (b) If we put x −0 in the general solution in part (a), we get ys0d −s 3 K . To satisfy the initial condition ys0d −2, we must have s 3 K −2 and so K −8. Thus the solution of the initial-value problem is

y −s 3 x 3 1 8 ■

EXAMPLE 2 Solve the differential equation dy dx − 6x 2 2y 1 cos y.

SOLUTION Writing the equation in differential form and integrating both sides, we have

s2y 1 cos yddy −6x 2 dx

y s2y 1 cos yddy −y 6x 2 dx 3 y 2 1 sin y −2x 3 1 C

where C is a constant. Equation 3 gives the general solution implicitly. In this case it’s impossible to solve the equation to express y explicitly as a function of x. ■

EXAMPLE 3 Solve the differential equation y9 −x 2y. SOLUTION First we rewrite the equation using Leibniz notation:

dy dx −x 2y Figure 1 shows graphs of several members of the family of solutions of the differential equation in Example 1. The solution of the initial-value problem in part (b) is shown in red. 3

_3 _3 3

FIGURE 1

Some computer software can plot curves defined by implicit equations. Figure 2 shows the graphs of several members of the family of solutions of the differential equation in Example 2. As we look at the curves from left to right, the values of C are 3, 2, 1, 0, 21, 22, and 23. 4

_4 _2 2

FIGURE 2

We can easily verify that the constant function y −0 is a solution of the given differential equation. If y ± 0, we can rewrite the equation in differential notation and integrate: dy y −x 2 dx y ± 0

y dy y −y x 2 dx ln |y| −x 3 3 1 C

This equation defines y implicitly as a function of x. But in this case we can solve explicitly for y as follows: |y| −e ln | y| −e sx 3y3d1C −e Ce x 3y3 so y −6e Ce x 3y3 We can write the general solution in the form y −Ae x 3y3 where A is an arbitrary constant (A −e C, or A −2e C, or A −0). ■

FIGURE 3 2

_4 0 x y

_2 | _1 | 1 | 2 4 6

_2

_6

FIGURE 4 6

_6 _2 2

EXAMPLE 4 In Section 9.2 we modeled the current Istd in the electric circuit shown in Figure 5 by the differential equation

L dI dt 1 RI −Estd

Find an expression for the current in a circuit where the resistance is 12 V, the inductance is 4 H, a battery gives a constant voltage of 60 V, and the switch is turned on when t −0. What is the limiting value of the current? SOLUTION With L −4, R −12, and Estd −60, the equation becomes 4 dI dt 1 12I −60 or dI dt −15 2 3I and the initial-value problem is

dI dt −15 2 3I Is0d −0 It follows from a uniqueness theorem for solutions of differential equations like the equation in Example 3 that if two solutions agree at one x-value, then they must agree at all x-values. (Two solution curves are either identical or never intersect.) Because y −0 is a solution of the differential equation in Example 3, we know that all other solutions must have ysxd ± 0 for all x.

Figure 3 shows a direction field for the differential equation in Example 3. Compare it with Figure 4, in which we use the equation y −Ae x 3y3 to graph solutions for several values of A. If you use the direction field to sketch solution curves with y-intercepts 5, 2, 1, 21, and 22, they will resemble the curves in Figure 4.

R

E

switch L

FIGURE 5

We recognize this equation as being separable, and we solve it as follows:

y dI 15 2 3I −y dt s15 2 3I ± 0d 2 1 3 ln |15 2 3I| −t 1 C |15 2 3I| −e23st1Cd 15 2 3I −6e23Ce23t −Ae23t

I −5 2 1 3Ae23t

Since Is0d −0, we have 5 2 1 3A −0, so A −15 and the solution is Istd −5 2 5e23t

The limiting current, in amperes, is

lim t l ` Istd −lim t l ` s5 2 5e23td −5 2 5 lim t l ` e23t −5 2 0 −5 ■

■ Orthogonal Trajectories An orthogonal trajectory of a family of curves is a curve that intersects each curve of the family orthogonally, that is, at right angles (see Figure 7). For instance, each member of the family y −mx of straight lines through the origin is an orthogonal trajectory of the family x 2 1 y 2 −r 2 of concentric circles with center the origin (see Figure 8). We say that the two families are orthogonal trajectories of each other.

EXAMPLE 5 Find the orthogonal trajectories of the family of curves x −ky 2, where k is an arbitrary constant. SOLUTION The curves x −ky 2 form a family of parabolas whose axis of symmetry is the x-axis. The first step is to find a single differential equation that is satisfied by all members of the family. If we differentiate x −ky 2, we get

1 −2ky dy dx or dy dx − 1 2ky

This differential equation depends on k, but we need an equation that is valid for all values of k simultaneously. To eliminate k we note that, from the equation of the given general parabola x −ky 2, we have k −xyy 2 and so the differential equation can be written as

dy dx − 1 2ky − 1 2 x y 2 y or dy dx − y 2x

This means that the slope of the tangent line at any point sx, yd on one of the parabolas is y9 −yys2xd. On an orthogonal trajectory the slope of the tangent line must be the negative reciprocal of this slope. Therefore the orthogonal trajectories must satisfy the differ­ential equation

dy dx −2 2x y Figure 6 shows how the solution in Example 4 (the current) approaches its limiting value. Comparison with Figure 9.2.10 shows that we were able to draw a fairly accurate solution curve from the direction field. 6

0 2.5 y=5

FIGURE 6

orthogonal trajectory FIGURE 7

x y

FIGURE 8

This differential equation is separable, and we solve it as follows:

y y dy −2y 2x dx y 2 2 −2x 2 1 C

4 x 2 1 y 2 2 −C where C is an arbitrary positive constant. Thus the orthogonal trajectories are the family of ellipses given by Equation 4 and sketched in Figure 9. ■

Orthogonal trajectories occur in various branches of physics. For example, in an electrostatic field the lines of force are orthogonal to the lines of constant potential. Also, the streamlines in aerodynamics are orthogonal trajectories of the velocity-equipotential curves.

■ Mixing Problems A typical mixing problem involves a tank of fixed capacity containing a thoroughly mixed solution of some substance, such as salt. A solution of a given concentration enters the tank at a fixed rate and the mixture, thoroughly stirred, leaves at a fixed rate, which may differ from the entering rate. If ystd denotes the amount of substance in the tank at time t, then y9std is the rate at which the substance is being added minus the rate at which it is being removed. The mathematical description of this situation often leads to a firstorder sepa­rable differential equation. We can use the same type of reasoning to model a variety of phenomena: chemical reactions, discharge of pollutants into a lake, injection of a drug into the bloodstream.

EXAMPLE 6 A tank contains 20 kg of salt dissolved in 5000 L of water. Brine that contains 0.03 kg of salt per liter of water enters the tank at a rate of 25 Lymin. The solution is kept thoroughly mixed and drains from the tank at the same rate. How much salt will there be in the tank after half an hour? SOLUTION Let ystd be the amount of salt (in kilograms) after t minutes. We are given that ys0d −20 and we want to find ys30d. We do this by finding a differential equation satisfied by ystd. Note that dyydt is the rate of change of the amount of salt, so

5 dy dt −srate ind 2 srate outd

where (rate in) is the rate at which salt enters the tank and (rate out) is the rate at which salt leaves the tank. We have rate in −S0.03 kg | LDS25 L | minD −0.75 kg min

The tank always contains 5000 L of liquid, so the concentration at time t is ystdy5000 (measured in kilograms per liter). Since the brine flows out at a rate of 25 Lymin, we have rate out −S ystd 5000 kg LDS25 L minD −ystd 200 kg min x y

FIGURE 9

Thus, from Equation 5, we get

dy | dt −0.75 2 ystd | 200 −150 2 ystd 200

Solving this separable differential equation, we obtain

y | 150 2 y −y dt | dy 200

2ln |150 2 y| − t 200 1 C Since ys0d −20, we have 2ln 130 −C, so

2ln |150 2 y| − t 200 2 ln 130

Therefore |150 2 y| −130e2ty200 Since ystd is continuous and ys0d −20 , and the right side is never 0, we deduce that 150 2 ystd is always positive. Thus |150 2 y| −150 2 y and so ystd −150 2 130e2ty200 The amount of salt after 30 min is ys30d −150 2 130e230y200 < 38.1 kg ■ Figure 10 shows the graph of the function ystd of Example 6. Notice that, as time goes by, the amount of salt approaches 150 kg.

t y

0 | 200 | 400 50 100 150

FIGURE 10

9.3 Exercises

1–12 Solve the differential equation. 1. dy dx −3x 2y 2 2. dy dx −x y 4 3. dy dx −x sy 4. xy9 −y 1 3

5. xyy9 −x 2 1 1 6. y9 1 xe y −0

7. se y 2 1dy9 −2 1 cosx 8. dy dx −2x sy 2 1 1d 9. dp dt −t 2p 2 p 1 t 2 2 1 10. dz dt 1 e t1z −0 11. d dt −t sec et 2 12. dH dR −RH 2 s1 1 R2 ln H

13–20 Find the solution of the differential equation that satisfies the given initial condition. 13. dy dx −xe y, ys0d −0 14. dP dt −sPt , Ps1d −2 15. dA dr −Ab2 cos br, As0d −b3 16. x 2y9 −k sec y, ys1d −y6 17. du dt −2t 1 sec2t 2u , us0d −25

18. x 1 3y2sx 2 1 1 dy dx −0, ys0d −1 19. x ln x −y(1 1 s3 1 y 2 ) y9, ys1d −1 20. dy dx −x sin x y , ys0d −21

21. Find an equation of the curve that passes through the point s0, 2d and whose slope at sx, yd is xyy. 22. Find the function f such that f 9sxd −x f sxd 2 x and f s0d −2. 23. Solve the differential equation y9 −x 1 y by making the change of variable u −x 1 y. 24. Solve the differential equation xy9 −y 1 xe yyx by making the change of variable v −yyx. 25. (a) Solve the differential equation y9 −2xs1 2 y 2 . (b) Solve the initial-value problem y9 −2xs1 2 y 2 , ys0d −0, and graph the solution. (c) Does the initial-value problem y9 −2xs1 2 y 2 , ys0d −2, have a solution? Explain. ;

41. In Exercise 9.1.27 we formulated a model for learning in the form of the differential equation dP dt −ksM 2 Pd where Pstd measures the performance of someone learning a skill after a training time t, M is the maximum level of per­ formance, and k is a positive constant. Solve this differential equation to find an expression for Pstd. What is the limit of this expression? 42. In an elementary chemical reaction, single molecules of two reactants A and B form a molecule of the product C: A 1 B l C. The law of mass action states that the rate of reaction is proportional to the product of the concentrations of A and B: dfCg dt −k fAgfBg

(See Example 3.7.4.) Thus, if the initial concentrations are fAg −a molesyL and fBg −b molesyL and we write x −fCg, then we have dx dt −ksa 2 xdsb 2 xd (a) Assuming that a ± b, find x as a function of t. Use the fact that the initial concentration of C is 0. (b) Find xstd assuming that a −b. How does this expres- ­sion for xstd simplify if it is known that fCg −1 2a after 20 seconds? 43. In contrast to the situation of Exercise 42, experiments show that the reaction H2 1 Br2 l 2HBr satisfies the rate law dfHBrg dt −k fH 2gfBr2g1y2

and so for this reaction the differential equation becomes

dx dt −ksa 2 xdsb 2 xd1y2

where x −fHBrg and a and b are the initial concentrations of hydrogen and bromine. (a) Find x as a function of t in the case where a −b. Use the fact that xs0d −0. (b) If a . b, find t as a function of x. fHint: In performing the integration, make the substitution u −sb 2 x.g 44. A sphere with radius 1 m has temperature 15°C. It lies inside a concentric sphere with radius 2 m and temperature 25°C. The temperature Tsrd at a distance r from the common center of the spheres satisfies the differential equation

d 2T | dr 2 1 2 | r dT dr −0

If we let S −dTydr, then S satisfies a first-order differential 26. Solve the differential equation e2y y9 1 cos x −0 and graph several members of the family of solutions. How does the solution curve change as the constant C varies?

27. Solve the initial-value problem y9 −ssin xdysin y, ys0d −y2, and graph the (implicitly defined) solution. 28. Solve the differential equation y9 −xsx 2 1 1ysye yd and graph several members of the family of (implicitly defined) solutions. How does the solution curve change as the constant C varies?

29–30 (a) Use a computer to draw a direction field for the differential equation. Get a printout and use it to sketch some solution curves without solving the differential equation. (b) Solve the differential equation. (c) Graph several members of the family of solu­tions obtained in part (b). Compare with the curves from part (a). 29. y9 −y 2 30. y9 −xy

31–34 Find the orthogonal trajectories of the family of curves. Graph several members of each family on a common screen. 31. x 2 1 2y 2 −k 2 32. y 2 −kx 3

33. y −k x 34. y − 1 x 1 k

35–37 Integral Equations An integral equation is an equation that contains an unknown function ysxd and an integral that involves ysxd. Solve the given integral equation. [Hint: Use an initial condition obtained from the integral equation.] 35. ysxd −2 1 y x 2 ft 2 tystdg dt

36. ysxd −2 1 y x 1 dt tystd , x . 0

37. ysxd −4 1 y x 0 2tsystd dt

38. Find a function f such that f s3d −2 and st 2 1 1df 9std 1 f f stdg 2 1 1 −0 t ± 1 [Hint: Use the addition formula for tansx 1 yd on Reference Page 2.]

39. Solve the initial-value problem in Exercise 9.2.27 to find an expression for the charge at time t. Find the limiting value of the charge.

40. In Exercise 9.2.28 we discussed a differential equation that models the temperature of a 95°C cup of coffee in a 20°C room. Solve the differential equation to find an expression for the temperature of the coffee at time t. ;

;

;

;

equation. Solve it to find an expression for the temperature Tsrd between the spheres.

45. A glucose solution is administered intravenously into the bloodstream at a constant rate r. As the glucose is added, it is converted into other substances and removed from the bloodstream at a rate that is proportional to the concentration at that time. Thus a model for the concentration C −Cstd of the glucose solution in the bloodstream is

dC dt −r 2 kC

where k is a positive constant. (a) Suppose that the concentration at time t −0 is C0. Determine the concentration at any time t by solving the differential equation. (b) Assuming that C0 , ryk, find lim t l ` Cstd and interpret your answer.

46. A certain small country has $10 billion in paper currency in circulation, and each day $50 million comes into the country’s banks. The government decides to introduce new currency by having the banks replace old bills with new ones whenever old currency comes into the banks. Let x −xstd denote the amount of new currency in circulation at time t, with xs0d −0. (a) Formulate a mathematical model in the form of an initial-value problem that represents the “flow” of the new currency into circulation. (b) Solve the initial-value problem found in part (a). (c) How long will it take for the new bills to account for 90% of the currency in circulation?

47. A tank contains 1000 L of brine with 15 kg of dissolved salt. Pure water enters the tank at a rate of 10 Lymin. The solution is kept thoroughly mixed and drains from the tank at the same rate. How much salt is in the tank (a) after t minutes and (b) after 20 minutes?

48. The air in a room with volume 180 m3 contains 0.15% carbon dioxide initially. Fresher air with only 0.05% carbon dioxide flows into the room at a rate of 2 m3ymin and the mixed air flows out at the same rate. Find the percentage of carbon dioxide in the room as a function of time. What happens in the long run?

49. A vat with 2000 L of beer contains 4% alcohol (by volume). Beer with 6% alcohol is pumped into the vat at a rate of 20 Lymin and the mixture is pumped out at the same rate. What is the percentage of alcohol after an hour?

50. A tank contains 1000 L of pure water. Brine that contains 0.05 kg of salt per liter of water enters the tank at a rate of 5 Lymin. Brine that contains 0.04 kg of salt per liter of water enters the tank at a rate of 10 Lymin. The solution is kept thoroughly mixed and drains from the tank at a rate of 15 Lymin. How much salt is in the tank (a) after t minutes and (b) after one hour? 51. Terminal Velocity When a raindrop falls, it increases in size and so its mass at time t is a function of t, namely, mstd. The rate of growth of the mass is kmstd for some positive constant k. When we apply New­ton’s Law of Motion to the raindrop, we get smvd9 −tm, where v is the velocity of the raindrop (directed downward) and t is the acceleration due to gravity. The terminal velocity of the raindrop is lim t l ` vstd. Find an expression for the terminal velocity in terms of t and k. 52. An object of mass m is moving horizontally through a medium which resists the motion with a force that is a function of the velocity; that is,

m d 2s dt 2 −m dv dt −f svd where v −vstd and s −sstd represent the velocity and position of the object at time t, respectively. For example, think of a boat moving through the water. (a) Suppose that the resisting force is proportional to the velocity, that is, f svd −2kv, k a positive constant. (This model is appropriate for small values of v.) Let vs0d −v0 and ss0d −s0 be the initial values of v and s. Determine v and s at any time t. What is the total distance that the object travels from time t −0 ? (b) For larger values of v a better model is obtained by supposing that the resisting force is proportional to the square of the velocity, that is, f svd −2kv2, k . 0. (This model was first proposed by Newton.) Let v0 and s0 be the initial values of v and s. Determine v and s at any time t. What is the total distance that the object travels in this case? 53. Allometric Growth In biology, allometric growth refers to relationships between sizes of parts of an organism (skull length and body length, for instance). If L1std and L2std are the sizes of two organs in an organism of age t, then L1 and L2 satisfy an allometric law if their specific growth rates are proportional: 1 L1 dL1 dt −k 1 L2 dL2 dt

where k is a constant. (a) Use the allometric law to write a differential equation relating L1 and L2 and solve it to express L1 as a function of L2. (b) In a study of several species of unicellular algae, the proportionality constant in the allometric law relating B (cell biomass) and V (cell volume) was found to be k −0.0794. Write B as a function of V. 54. A model for tumor growth is given by the Gompertz equation dV dt −asln b 2 ln VdV

where a and b are positive constants and V is the volume of the tumor measured in mm3.

(a) The loss of a small amount of heat DQ from the seawater causes a thin layer of thickness Dh of water at the ice/water interface to freeze. The mass density D (measured in kgym3) of seawater varies with temperature, but at the interface we can assume that the temperature is constant (near 0°C) and hence D is constant. Let L be the latent heat of seawater, defined as the amount of heat loss required to freeze 1 kg of the water. Show that Dh < s1yLADdDQ and hence

dh dQ − 1 LAD

(b) Use the Chain Rule to write the differential equation

dh dt − k LDh sTw 2 Tad

and explain why this equation predicts the fact that thin ice grows more rapidly than thick ice, and thus a crack in ice tends to “heal” and the thickness of an ice field tends to become uniform over time. (c) If the thickness of the ice at time t −0 is h0 , find a model for the ice thickness at any time t by solving the differential equation in part (b). Source: Adapted from M. Freiberger, “Maths and Climate Change: The Melting Arctic,” Plus (2008): http://plus.maths.org/content/maths-andclimate-change-melting-arctic. Accessed March 9, 2019.

57. Escape Velocity According to Newton’s Law of Universal Gravitation, the gravitational force on an object of mass m that has been projected vertically upward from the earth’s surface is

F − mtR 2 sx 1 Rd2

where x −xstd is the object’s distance above the surface at time t, R is the earth’s radius, and t is the acceleration due to gravity. Also, by Newton’s Second Law, F −ma −msdvydtd and so

m dv dt −2 mtR 2 sx 1 Rd2

(a) Suppose a rocket is fired vertically upward with an initial velocity v0. Let h be the maximum height above the surface reached by the object. Show that v0 −Î 2tRh R 1 h

[Hint: By the Chain Rule, m sdvydtd −mv sdvydxd.] (b) Calculate ve −lim h l ` v0. This limit is called the escape velocity for the earth. (Another method of finding escape velocity is given in Exercise 7.8.77.) (c) Use R −6370 km and t −9.8 mys2 to calculate ve in meters per second and in kilometers per second. (a) Find a family of solutions for tumor volume as a function of time. (b) Find the solution that has an initial tumor volume of Vs0d −1 mm3.

55. Let Astd be the area of a tissue culture at time t and let M be the final area of the tissue when growth is complete. Most cell divisions occur on the periphery of the tissue and the number of cells on the periphery is proportional to sAstd. So a reasonable model for the growth of tissue is obtained by assuming that the rate of growth of the area is jointly proportional to sAstd and M 2 Astd. (a) Formulate a differential equation and use it to show that the tissue grows fastest when Astd −1 3M. (b) Solve the differential equation to find an expression for Astd. Use a computer to perform the integration.

56. Sea Ice Many factors influence the formation and growth of sea ice. In this exercise we develop a simplified model that describes how the thickness of sea ice is affected over time by the temperatures of the air and ocean water. As we commented in Section 1.2, a good model simplifies reality enough to permit mathematical calculations but is accurate enough to provide valuable conclusions. Consider a column of air/ice/water as shown in the figure. Let’s assume that the temperature Ta (in °C) at the ice/air interface is constant (with Ta below the freezing point of the ocean water) and that the temperature Tw at the ice/water interface also remains constant (where Tw is greater than the water’s freezing point).

Thin layer of water freezes as heat escapes Heat escapes through the ice air

ice

water h

Energy transfers upward through the ice from the warmer seawater to the colder air in the form of heat Q, measured in joules (J). By Fourier’s law of heat conduction, the rate of heat transfer dQydt satisfies the differential equation

dQ dt −kA h sTw 2 Tad

where k is a constant called the thermal conductivity of the ice, A is the (horizontal) cross-sectional area (in m2 ) of the column, and h is the ice thickness (in m).

If water (or other liquid) drains from a tank, we expect that the flow will be greatest at first (when the water depth is greatest) and will gradually decrease as the water level decreases. But we need a more precise mathematical description of how the flow decreases in order to answer the kinds of questions that engineers ask: How long does it take for a tank to drain completely? How much water should a tank hold in order to guarantee a certain minimum water pressure for a sprinkler system? Let hstd and Vstd be the height and volume of water in a tank at time t. If water drains through a hole with area a at the bottom of the tank, then Torricelli’s Law says that

1 dV dt −2as2th where t is the acceleration due to gravity. So the rate at which water flows from the tank is proportional to the square root of the water height.

1. (a) Suppose the tank is cylindrical with height 2 m and radius 1 m and the hole is circular with radius 1 inch. If we take t −9.8 mys2, show that h satisfies the differential equation

dh dt −20.0004 s20h

(b) Solve this equation to find the height of the water at time t, assuming the tank is full at time t −0. (c) How long will it take for the water to drain completely?

2. Because of the rotation and viscosity of the liquid, the theoretical model given by Equation 1 isn’t quite accurate. Instead, the model

2 dh dt −ksh

 is often used and the constant k (which depends on the physical properties of the liquid) is determined from data concerning the draining of the tank. (a) Suppose that a hole is drilled in the side of a cylindrical bottle and the height h of the water (above the hole) decreases from 10 cm to 3 cm in 68 seconds. Use Equation 2 to find an expression for hstd. Evaluate hstd for t −10, 20, 30, 40, 50, 60. (b) Drill a 4-mm hole near the bottom of the cylindrical part of a two-liter plastic softdrink bottle. Attach a strip of masking tape marked in centimeters from 0 to 10, with 0 corresponding to the top of the hole. With one finger over the hole, fill the bottle with water to the 10-cm mark. Then take your finger off the hole and record the values of hstd for t −10, 20, 30, 40, 50, 60 seconds. (You will probably find that it takes 68 seconds for the level to decrease to h −3 cm.) Compare your data with the values of hstd from part (a). How well did the model predict the actual values?

3. In many parts of the world, the water for sprinkler systems in large hotels and hospitals is supplied by gravity from cylindrical tanks on or near the roofs of the buildings. Suppose such a tank has radius 3 m and the diameter of the outlet is 6 cm. An engineer has to guarantee that the water pressure at the tank outlet will be at least 104 kPa for a period of 10 minutes. (When a fire happens, the electrical system might fail and it could take up to 10 minutes for the emergency generator and fire pump to be activated.) How tall should the engineer specify the tank to be in order to make such a guarantee? (Use the fact that the water pressure at a depth of d meters is P −10d kilopascals. See Section 8.3.) © Richard Le Borne, Dept. Mathematics, Tennessee Technological University Problem 2(b) is best done as a classroom demonstration or as a group project with three students in each group: a timekeeper to call out seconds, a bottle keeper to estimate the height every 10 seconds, and a recordkeeper to record these values. APPLIED PROJECT HOW FAST DOES A TANK DRAIN?
