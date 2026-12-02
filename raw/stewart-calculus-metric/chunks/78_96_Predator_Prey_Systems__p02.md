# 9.6 Predator-Prey Systems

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
