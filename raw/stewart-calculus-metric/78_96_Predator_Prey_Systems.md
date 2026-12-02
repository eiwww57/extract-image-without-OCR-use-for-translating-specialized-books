# 9.6 Predator-Prey Systems

Predator-Prey Systems

We have looked at a variety of models for the growth of a single species that lives alone in an environment. In this section we consider more realistic models that take into account the interaction of two species in the same habitat. We will see that these models take the form of a pair of linked differential equations. We first consider the situation in which one species, called the prey, has an ample food supply and the second species, called the predators, feeds on the prey. Examples of prey and predators include rabbits and wolves in an isolated forest, food-fish and sharks, aphids and ladybugs, and bacteria and amoebas. Our model will have two dependent variables and both are functions of time. We let Rstd be the number of prey (using R for rabbits) and Wstd be the number of predators (with W for wolves) at time t. In the absence of predators, the ample food supply would support exponential growth of the prey, that is, dR dt −kR where k is a positive constant In the absence of prey, we assume that the predator population would decline through mortality at a rate proportional to itself, that is,

dW dt −2rW where r is a positive constant With both species present, however, we assume that the principal cause of death among the prey is being eaten by a predator, and the birth and survival rates of the predators depend on their available food supply, namely, the prey. We also assume that the two species encounter each other at a rate that is proportional to both populations and is therefore proportional to the product RW. (The more there are of either population, the more encoun­ters there are likely to be.) A system of two differential equations that incorporates these assumptions is as follows:

1 dR dt −kR 2 aRW dW dt −2rW 1 bRW where k, r, a, and b are positive constants. Notice that the term 2aRW decreases the natural growth rate of the prey and the term bRW increases the natural growth rate of the predators. The equations in (1) are known as the predator-prey equations, or the Lotka- Volterra equations. A solution of this system of equations is a pair of functions Rstd and Wstd that describe the populations of prey and predators as functions of time. Because the system is coupled (R and W occur in both equations), we can’t solve one equation and then the other; we have to solve them simultaneously. Unfortunately, it is usually impossible to find explicit formulas for R and W as functions of t. We can, however, use graphical methods to analyze the equations. 9.6

W represents the predators. R represents the prey.

The Lotka-Volterra equations were proposed as a model to explain the variations in the shark and food-fish populations in the Adriatic Sea by the Italian mathematician Vito Volterra (1860 –1940). where x −e pt1ym. Then show that x . 1 and the function

f sxd −x 2 1 x 2 2 ln x

is increasing for x . 1. Use this result to decide whether ys2t1d is positive or negative. What can you conclude? Is ascent or descent faster?

EXAMPLE 1 Suppose that populations of rabbits and wolves are described by the Lotka-Volterra equations (1) with k −0.08, a −0.001, r −0.02, and b −0.00002. The time t is measured in months. (a) Find the constant solutions (called the equilibrium solutions) and interpret the answer. (b) Use the system of differential equations to find an expression for dWydR. (c) Draw a direction field for the resulting differential equation in the RW-plane. Then use that direction field to sketch some solution curves. (d) Suppose that, at some point in time, there are 1000 rabbits and 40 wolves. Draw the corresponding solution curve and use it to describe the changes in both population levels. (e) Use part (d) to make sketches of R and W as functions of t.

SOLUTION (a) With the given values of k, a, r, and b, the Lotka-Volterra equations become

dR dt −0.08R 2 0.001RW dW dt −20.02W 1 0.00002RW Both R and W will be constant if both derivatives are 0, that is, R9 −Rs0.08 2 0.001Wd −0

W9 −Ws20.02 1 0.00002Rd −0 One solution is given by R −0 and W −0. (This makes sense: If there are no rabbits or wolves, the populations are certainly not going to increase.) The other constant solution is

W −0.08 0.001 −80

R − 0.02 0.00002 −1000 So the equilibrium populations consist of 80 wolves and 1000 rabbits. This means that 1000 rabbits are just enough to support a constant wolf population of 80. There are neither too many wolves (which would result in fewer rabbits) nor too few wolves (which would result in more rabbits). (b) We use the Chain Rule to write

dW | dt −dW | dR dR dt Solving for dWydR gives

dW dR − dW dt dR dt −20.02W 1 0.00002RW 0.08R 2 0.001RW

(c) If we think of W as a function of R, we have the differential equation

dW dR −20.02W 1 0.00002RW 0.08R 2 0.001RW kochanowski / Shutterstock.com

We draw the direction field for this differential equation in Figure 1 and we use it to sketch several solution curves in Figure 2. If we move along a solution curve, we observe how the relationship between R and W changes as time passes. Notice that the curves appear to be closed in the sense that if we travel along a curve, we always return to the same point. Notice also that the point (1000, 80) is inside all the solution curves. That point is called an equilibrium point because it corresponds to the equilibrium solution R −1000, W −80.

0 R W

1000 150

100

50

2000 | 3000 | 0 | R W

1000 150

100

50

2000 3000

FIGURE 1 Direction field for the predator-prey system FIGURE 2 Phase portrait of the system

When we represent solutions of a system of differential equations as in Figure 2, we refer to the RW-plane as the phase plane, and we call the solution curves phase trajectories. So a phase trajectory is a path traced out by solutions sR, Wd as time goes by. A phase portrait consists of equilibrium points and typical phase trajectories, as shown in Figure 2. (d) Starting with 1000 rabbits and 40 wolves corresponds to drawing the solution curve through the point P0s1000, 40d. Figure 3 shows this phase trajectory with the direction field removed. Starting at the point P0 at time t −0 and letting t increase, do we move

FIGURE 3 Phase trajectory through (1000, 40) 0 R W

1000 140

2000 3000 120 100 80 60 40 20

500 | 1500 | 2500 P¸ (1000, 40) P¡ P™

P£

clockwise or counterclockwise around the phase trajectory? If we put R −1000 and W −40 in the first differential equation, we get dR dt −0.08s1000d 2 0.001s1000ds40d −80 2 40 −40 Since dRydt . 0, we conclude that R is increasing at P0 and so we move counterclockwise around the phase trajectory. We see that at ­P0 there aren’t enough wolves to maintain a balance between the populations, so the rabbit population increases. That results in more wolves and eventually there are so many wolves that the rabbits have a hard time avoiding them. So the number of rabbits begins to decline (at P1, where we estimate that R reaches its maximum population of about 2800). This means that at some later time the wolf population starts to decline (at P2, where R −1000 and W < 140). But this benefits the rabbits, so their population later starts to increase (at P3, where W −80 and R < 210). As a consequence, the wolf population eventually starts to increase as well. This happens when the populations return to their initial values of R −1000 and W −40, and the entire cycle begins again. (e) From the description in part (d) of how the rabbit and wolf populations rise and fall, we can sketch the graphs of Rstd and Wstd. Suppose the points P1, P2, and P3 in Figure 3 are reached at times t1, t2, and t3. Then we can sketch graphs of R and W as in Figure 4.

FIGURE 4 Graphs of the rabbit and wolf populations as functions of time 0 t R 2500

t¡ | t™ | t£ 2000

1500

1000

500

0 t W 140

t¡ t£ 120 100 80 60 40 20

t™

To make the graphs easier to compare, we draw the graphs on the same axes but with different scales for R and W, as in Figure 5. Notice that the rabbits reach their maximum populations about a quarter of a cycle before the wolves.

0 t R

t¡ t£ W

120

80

40

t™ 2000

1000 R W Number of wolves Number of rabbits 3000

FIGURE 5 Comparison of the rabbit and wolf populations ■

An important part of the modeling process, as we discussed in Section 1.2, is to interpret our mathematical conclusions as real-world predictions and to test the predictions against real data. The Hudson’s Bay Company, which started trading in animal furs in Canada in 1670, has kept records that date back to the 1840s. Figure 6 shows graphs of the number of pelts of the snowshoe hare and its predator, the Canada lynx, traded by the company over a 90-year period. You can see that the coupled oscillations in the hare and lynx populations predicted by the Lotka-Volterra model do actually occur and the period of these cycles is roughly 10 years.

0 1850 9

6

3 160

120

80

40 hare

lynx Thousands of lynx Thousands of hares

1875 | 1900 | 1925

Although the relatively simple Lotka-Volterra model has had some success in explain­ ing and predicting coupled populations, more sophisticated models have also been pro­ posed. One way to modify the Lotka-Volterra equations is to assume that, in the absence of predators, the prey grow according to a logistic model with carrying capacity M. Then the Lotka-Volterra equations (1) are replaced by the system of differential equations

dR dt −kRS1 2 R MD 2 aRW dW dt −2rW 1 bRW

This model is investigated in Exercises 11 and 12. Models have also been proposed to describe and predict population levels of two or more species that compete for the same resources or cooperate for mutual benefit. Such models are explored in Exercises 2– 4. FIGURE 6 Relative abundance of hare and lynx from Hudson’s Bay Company records

9.6 Exercises

1. For each predator-prey system, determine which of the vari­ ables, x or y, represents the prey population and which represents the predator population. Is the growth of the prey restricted just by the predators or by other factors as well? Do the predators feed only on the prey or do they have additional food sources? Explain. (a) dx dt −20.05x 1 0.0001xy

dy dt −0.1y 2 0.005xy (b) dx dt −0.2x 2 0.0002x 2 2 0.006xy

dy dt −20.015y 1 0.00008xy

2. Each system of differential equations is a model for two species that either compete for the same resources or cooperate for mutual benefit (flowering plants and insect pollinators, for instance). Decide whether each system describes competition or cooperation and explain why it is a reasonable Thomas Kitchin & Victoria Hurst / All Canada Photos

model. (Ask yourself what effect an increase in one species has on the growth rate of the other.) (a) dx dt −0.12x 2 0.0006x 2 1 0.00001xy

dy dt −0.08x 1 0.00004xy

(b) dx dt −0.15x 2 0.0002x 2 2 0.0006xy

dy dt −0.2y 2 0.00008y 2 2 0.0002xy

3. The system of differential equations

dx dt −0.5x 2 0.004x 2 2 0.001xy

dy dt −0.4y 2 0.001y 2 2 0.002xy

is a model for the populations of two species. (a) Does the model describe cooperation, or competition, or a predator-prey relationship? (b) Find the equilibrium solutions and explain their significance. 4. Lynx eat snowshoe hares and snowshoe hares eat woody plants like willows. Suppose that, in the absence of hares, the willow population will grow exponentially and the lynx population will decay exponentially. In the absence of lynx and willow, the hare population will decay exponentially. If Lstd, Hstd, and Wstd represent the populations of these three species at time t, write a system of differential equations as a model for their dynamics. If the constants in your equation are all positive, explain why you have used plus or minus signs. 5–6 A phase trajectory is shown for populations of rabbits sRd and foxes sFd. (a) Describe how each population changes as time goes by. (b) Use your description to make a rough sketch of the graphs of R and F as functions of time. 5.

t=0

0 R F

400 300

200

100

800 | 1200 | 1600 | 2000 6. t=0

0 R F

400 160

120

80

800 | 1200 | 1600 40

7–8 Graphs of populations of two species are shown. Use them to sketch the corresponding phase trajectory.

7. species 1

species 2

0 t y 200

150

1 100

50

8.

0 t y

800

5 400 species 1

species 2

10 15 1200

600

200 1000

9. In Example 1(b) we showed that the rabbit and wolf popula­ tions satisfy the differential equation

dW dR −20.02W 1 0.00002RW 0.08R 2 0.001RW

(a) According to these equations, what happens to the rabbit population in the absence of wolves? (b) Find all the equilibrium solutions and explain their significance. (c) The figure shows the phase trajectory that starts at the point s1000, 40d. Describe what eventually happens to the rabbit and wolf populations.

R W

800 70

60

50

1000 | 1200 | 1400 40

1600

(d) Sketch graphs of the rabbit and wolf populations as functions of time.

12. In Exercise 10 we modeled populations of aphids and ladybugs with a Lotka-Volterra system. Suppose we modify those equations as follows:

dA dt −2As1 2 0.0001Ad 2 0.01AL

dL dt −20.5L 1 0.0001AL

(a) In the absence of ladybugs, what does the model predict about the aphids? (b) Find the equilibrium solutions. (c) Find an expression for dLydA. (d) Use a computer to draw a direction field for the differential equation in part (c). Then use the direction field to sketch a phase portrait. What do the phase trajectories have in common? (e) Suppose that at time t −0 there are 1000 aphids and 200 ladybugs. Draw the corresponding phase trajectory and use it to describe how both populations change. (f) Use part (e) to make rough sketches of the aphid and ladybug populations as functions of t. How are the graphs related to each other? (a) By solving this separable differential equation, show that R0.02W 0.08 e 0.00002Re 0.001W −C

where C is a constant. (b) It is impossible to solve this equation for W as an explicit function of R (or vice versa). Use a computer to graph the implicitly defined solution curve that passes through the point s1000, 40d and compare with Figure 3. 10. Populations of aphids and ladybugs are modeled by the equations dA dt −2A 2 0.01AL

dL dt −20.5L 1 0.0001AL

(a) Find the equilibrium solutions and explain their significance. (b) Find an expression for dLydA. (c) The direction field for the differential equation in part (b) is shown. Use it to sketch a phase portrait. What do the phase trajectories have in common?

0 A L

200

5000 | 10000 | 15000 400

100 300

(d) Suppose that at time t −0 there are 1000 aphids and 200 ladybugs. Draw the corresponding phase trajectory and use it to describe how both populations change. (e) Use part (d) to make rough sketches of the aphid and lady­bug populations as functions of t. How are the graphs related to each other? 11. In Example 1 we used Lotka-Volterra equations to model popu­lations of rabbits and wolves. Let’s modify those equations as follows:

dR dt −0.08Rs1 2 0.0002Rd 2 0.001RW

dW dt −20.02W 1 0.00002RW ;

9 REVIEW

CONCEPT CHECK

1. (a) What is a differential equation? (b) What is the order of a differential equation? (c) What is an initial condition? 2. What can you say about the solutions of the equation y9 −x 2 1 y 2 just by looking at the differential equation? 3. What is a direction field for the differential equation y9 −Fsx, yd? 4. Explain how Euler’s method works. 5. What is a separable differential equation? How do you solve it? 6. What is a first-order linear differential equation? How do you solve it? 7. (a) Write a differential equation that expresses the law of natural growth. What does it say in terms of relative growth rate? (b) Under what circumstances is this an appropriate model for population growth? (c) What are the solutions of this equation?

8. (a) Write the logistic differential equation. (b) Under what circumstances is this an appropriate model for population growth?

9. (a) Write Lotka-Volterra equations to model populations of food-fish sFd and sharks sSd. (b) What do these equations say about each population in the absence of the other? Answers to the Concept Check are available at StewartCalculus.com.

Determine whether the statement is true or false. If it is true, explain why. If it is false, explain why or give an example that disproves the statement. 1. All solutions of the differential equation y9 −21 2 y 4 are decreasing functions. 2. The function f sxd −sln xdyx is a solution of the differential equation x 2y9 1 xy −1. 3. The function y −3e 2x 2 1 is a solution of the initial-value problem y9 2 2y −1, ys0d −2. 4. The equation y9 −x 1 y is separable. 5. The equation y9 −3y 2 2x 1 6xy 2 1 is separable. 6. The equation e xy9 −y is linear. 7. The equation y9 1 xy −e y is linear. 8. The solution curve of the differential equation s2x 2 yd y9 −x 1 2y that passes through the point s3, 1d has slope 1 at that point. 9. If y is the solution of the initial-value problem

dy dt −2yS1 2 y 5D ys0d −1 then lim t l ` y −5. TRUE-FALSE QUIZ

1. (a) A direction field for the differential equation y9 −ysy 2 2dsy 2 4d is shown. Sketch the graphs of the solutions that satisfy the given initial conditions. (i) ys0d −20.3 (ii) ys0d −1 (iii) ys0d −3 (iv) ys0d −4.3 (b) If the initial condition is ys0d −c, for what values of c is limt l ` ystd finite? What are the equilibrium solutions?

0 x y

1 2 2 4 6 EXERCISES

9–11 Solve the initial-value problem. 9. dr dt 1 2tr −r, rs0d −5 10. s1 1 cos xdy9 −s1 1 e2ydsin x, ys0d −0 11. xy9 2 y −x ln x, ys1d −2

12. Solve the initial-value problem y9 −3x 2e y, ys0d −1, and graph the solution.

13–14 Find the orthogonal trajectories of the family of curves. 13. y −ke x 14. y −e kx

15. (a) Write the solution of the initial-value problem

dP dt −0.1PS1 2 P 2000D Ps0d −100 and use it to find the population P when t −20. (b) When does the population reach 1200? 16. (a) The population of the world was 6.08 billion in 2000 and 7.35 billion in 2015. Find an exponential model for these data and use the model to predict the world population in the year 2030. (b) According to the model in part (a), in what year will the world population exceed 10 billion? (c) Use the data in part (a) to find a logistic model for the population. Assume a carrying capacity of 20 billion. Then use the logistic model to predict the population in 2030. Compare with your prediction from the exponential model. (d) According to the logistic model, in what year will the world population exceed 10 billion? Compare with your prediction in part (b). 17. The von Bertalanffy growth model is used to predict the length Lstd of a fish over a period of time. If L` is the largest length for a species, then the hypothesis is that the rate of growth in length is proportional to L` 2 L , the length yet to be achieved. (a) Formulate and solve a differential equation to find an expression for Lstd. (b) For the North Sea haddock it has been determined that L` −53 cm, Ls0d −10 cm, and the constant of proportionality is 0.2. What does the expression for Lstd become with these data? 18. A tank contains 100 L of pure water. Brine that contains 0.1 kg of salt per liter enters the tank at a rate of 10 Lymin. The solution is kept thoroughly mixed and drains from the tank at the same rate. How much salt is in the tank after 6 minutes? 19. One model for the spread of an epidemic is that the rate of spread is jointly proportional to the number of infected people ; 2. (a) Sketch a direction field for the differential equation y9 −xyy. Then use it to sketch the four solutions that satisfy the initial conditions ys0d −1, ys0d −21, ys2d −1, and ys22d −1. (b) Check your work in part (a) by solving the differential equation explicitly. What type of curve is each solution curve?

3. (a) A direction field for the differential equation y9 −x 2 2 y 2 is shown. Sketch the solution of the initial-value problem y9 −x 2 2 y 2 ys0d −1 Use your graph to estimate the value of ys0.3d.

0 x y

_2 | _1 | 1 | 2 1 2

_1

_2 3 _3 3

_3

(b) Use Euler’s method with step size 0.1 to estimate ys0.3d, where ysxd is the solution of the initial-value problem in part (a). Compare with your estimate from part (a). (c) On what lines are the centers of the horizontal line segments of the direction field in part (a) located? What happens when a solution curve crosses these lines?

4. (a) Use Euler’s method with step size 0.2 to estimate ys0.4d, where ysxd is the solution of the initial-value problem y9 −2xy 2 ys0d −1 (b) Repeat part (a) with step size 0.1. (c) Find the exact solution of the differential equation and compare the value at 0.4 with the approximations in parts (a) and (b).

5–8 Solve the differential equation.

5. y9 −xe2sin x 2 y cos x 6. dx dt −1 2 t 1 x 2 tx

7. 2ye y 2y9 −2x 1 3sx 8. x 2y9 2 y −2x 3e21yx

and the number of uninfected people. In an isolated town of 5000 inhabitants, 160 people have a disease at the beginning of the week and 1200 have it at the end of the week. How many days does it take for 80% of the population to become infected? 20. The Brentano-Stevens Law in psychology models the way that a subject reacts to a stimulus. It states that if R represents the reaction to an amount S of stimulus, then the relative rates of increase are proportional:

dRydt R −k dSydt S

where k is a positive constant. Find R as a function of S. 21. The transport of a substance across a capillary wall in lung physiology has been modeled by the differential equation

dh dt −2 R V S h k 1 hD where h is the hormone concentration in the bloodstream, t is time, R is the maximum transport rate, V is the volume of the capillary, and k is a positive constant that measures the affinity between the hormones and the enzymes that assist the process. Solve this differential equation to find a rela­tionship between h and t. 22. Populations of birds and insects are modeled by the equations

dx dt −0.4x 2 0.002xy

dy dt −20.2y 1 0.000008xy

(a) Which of the variables, x or y, represents the bird population and which represents the insect population? Explain. (b) Find the equilibrium solutions and explain their significance. (c) Find an expression for dyydx. (d) The direction field for the differential equation in part (c) is shown. Use it to sketch the phase trajectory corresponding to initial populations of 100 birds and 40,000 insects. Then use the phase trajectory to describe how both populations change. (e) Use part (d) to make rough sketches of the bird and insect populations as functions of time. How are these graphs related to each other?

23. Suppose the model of Exercise 22 is replaced by the equations

dx dt −0.4xs1 2 0.000005xd 2 0.002xy

dy dt −20.2y 1 0.000008xy

(a) According to these equations, what happens to the insect population in the absence of birds? (b) Find the equilibrium solutions and explain their significance. (c) The figure shows the phase trajectory that starts with 100 birds and 40,000 insects. Describe what eventually happens to the bird and insect populations.

x y

15000 100 120 140 160 180 200 220 240 260

25000 | 35000 | 45000

(d) Sketch graphs of the bird and insect populations as functions of time. 24. Brett weighs 85 kg and is on a diet of 2200 calories per day, of which 1200 are used automatically by basal metabolism. He spends about 15 calykgyday times his weight doing exercise. If 1 kg of fat contains 10,000 cal and we assume that the storage of calories in the form of fat is 100% efficient, formulate a differential equation and solve it to find his weight as a function of time. Does his weight ultimately approach an equilibrium weight?

0 x y

20000 40000 100 200 300

60000 400

1. Find all functions f such that f 9 is continuous and

[ f sxd]2 −100 1 y x 0 h[ f std]2 1 [ f 9std]2j dt for all real x

2. A student forgot the Product Rule for differentiation and made the mistake of thinking that s ftd9 −f 9t9. However, he was lucky and got the correct answer. The function f that he used was f sxd −e x 2 and the domain of his problem was the interval ( 1 2, `). What was the function t ? 3. Let f be a function with the property that f s0d −1, f 9s0d −1, and f sa 1 bd −f sad f sbd for all real numbers a and b. Show that f 9sxd −f sxd for all x and deduce that f sxd −e x. 4. Find all functions f that satisfy the equation Sy f sxd dxDSy 1 f sxd dxD −21 5. Find the curve y −f sxd such that f sxd > 0, f s0d −0, f s1d −1, and the area under the graph of f from 0 to x is proportional to the sn 1 1dst power of f sxd. 6. A subtangent is a portion of the x-axis that lies directly beneath the segment of a tangent line from the point of contact to the x-axis. Find the curves that pass through the point sc, 1d and whose subtangents all have length c. 7. A peach pie is taken out of the oven at 5:00 pm. At that time it is piping hot, 100°C. At 5:10 pm its temperature is 80°C; at 5:20 pm it is 65°C. What is the temperature of the room? 8. Snow began to fall during the morning of February 2 and continued steadily into the afternoon. At noon a snowplow began removing snow from a road at a constant rate. The plow traveled 6 km from noon to 1 pm but only 3 km from 1 pm to 2 pm. When did the snow begin to fall? [Hints: To get started, let t be the time measured in hours after noon; let xstd be the distance traveled by the plow at time t; then the speed of the plow is dxydt. Let b be the number of hours before noon that it began to snow. Find an expression for the height of the snow at time t. Then use the given information that the rate of removal R (in m3yh) is constant.] 9. A dog sees a rabbit running in a straight line across an open field and gives chase. In a rectangular coordinate system (as shown in the figure), assume: (i) The rabbit is at the origin and the dog is at the point sL, 0d at the instant the dog first sees the rabbit. (ii) The rabbit runs up the y-axis and the dog always runs straight for the rabbit. (iii) The dog runs at the same speed as the rabbit. (a) Show that the dog’s path is the graph of the function y −f sxd, where y satisfies the differential equation

x d 2y dx 2 −Î1 1S dy dxD 2

(b) Determine the solution of the equation in part (a) that satisfies the initial conditions y −y9 −0 when x −L. [Hint: Let z −dyydx in the differential equation and solve the resulting first-order equation to find z; then integrate z to find y.] (c) Does the dog ever catch the rabbit? (L, 0) (x, y)

x 0 y

FIGURE FOR PROBLEM 9 Problems Plus

10. (a) Suppose that the dog in Problem 9 runs twice as fast as the rabbit. Find a differential equation for the path of the dog. Then solve it to find the point where the dog catches the rabbit. (b) Suppose the dog runs half as fast as the rabbit. How close does the dog get to the rabbit? What are their positions when they are closest? 11. A planning engineer for a new alum plant must present some estimates to his company regarding the capacity of a silo designed to store bauxite ore until it is processed into alum. The ore resembles pink talcum powder and is poured from a conveyor at the top of the silo. The silo is a cylinder 30 m high with a radius of 60 m. The conveyor carries ore at a rate of 1500 m3yh and the ore maintains a conical shape whose radius is 1.5 times its height. (a) If, at a certain time t, the pile is 20 m high, how long will it take for the pile to reach the top of the silo? (b) How much room will be left in the floor area of the silo when the pile is 20 m high? How fast is the floor area of the pile growing at that height? (c) Suppose a loader starts removing the ore at the rate of 500 m3yh when the height of the pile reaches 27 m. Suppose, also, that the pile continues to maintain its shape. How long will it take for the pile to reach the top of the silo under these conditions? 12. Find the curve that passes through the point s3, 2d and has the property that if the tangent line is drawn at any point P on the curve, then the part of the tangent line that lies in the first quadrant is bisected at P. 13. Recall that the normal line to a curve at a point P on the curve is the line that passes through P and is perpendicular to the tangent line at P. Find the curve that passes through the point s3, 2d and has the property that if the normal line is drawn at any point on the curve, then the y-intercept of the normal line is always 6. 14. Find all curves with the property that if the normal line is drawn at any point P on the curve, then the part of the normal line between P and the x-axis is bisected by the y-axis. 15. Find all curves with the property that if a line is drawn from the origin to any point sx, yd on the curve, and then a tangent is drawn to the curve at that point and extended to meet the x-axis, the result is an isosceles triangle with equal sides meeting at sx, yd.
