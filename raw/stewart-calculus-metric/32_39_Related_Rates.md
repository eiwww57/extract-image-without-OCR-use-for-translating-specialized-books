# 3.9 Related Rates

Related Rates

If we are pumping air into a balloon, both the volume and the radius of the balloon are increasing and their rates of increase are related to each other. But it is much easier to measure directly the rate of increase of the volume than the rate of increase of the radius. In a related rates problem the idea is to compute the rate of change of one quantity in terms of the rate of change of another quantity (which may be more easily measured). The procedure is to find an equation that relates the two quantities and then use the Chain Rule to differentiate both sides with respect to time.

EXAMPLE 1 Air is being pumped into a spherical balloon so that its volume increases at a rate of 100 cm3ys. How fast is the radius of the balloon increasing when the diameter is 50 cm?

SOLUTION We start by identifying two things:

the given information: the rate of increase of the volume of air is 100 cm3ys and the unknown:

the rate of increase of the radius when the diameter is 50 cm

In order to express these quantities mathematically, we introduce some suggestive notation:

Let V be the volume of the balloon and let r be its radius. 3.9

PS According to the Principles of Problem Solving discussed following Chapter 1, the first step is to understand the problem. This includes reading the problem carefully, identifying the given and the unknown, and introducing suitable notation. A typical volume of blood in the human body is about 5 L . A certain percentage of that volume (called the hematocrit) consists of red blood cells (RBCs); typically the hematocrit is about 45% in males. Suppose that a surgery takes four hours and a male patient bleeds 2.5 L of blood. During surgery the patient’s blood volume is maintained at 5 L by injection of saline solution, which mixes quickly with the blood but dilutes it so that the hematocrit decreases as time passes. 1. Assuming that the rate of RBC loss is proportional to the volume of RBCs, determine the patient’s volume of RBCs by the end of the operation. 2. A procedure called acute normovolemic hemodilution (ANH) has been developed to minimize RBC loss during surgery. In this procedure blood is extracted from the patient before the operation and replaced with saline solution. This dilutes the patient’s blood, resulting in fewer RBCs being lost by bleeding during surgery. The extracted blood is then returned to the patient after surgery. Only a certain amount of blood can be extracted, however, because the RBC concentration can never be allowed to drop below 25% during surgery. What is the maximum amount of blood that can be extracted in the ANH procedure for the surgery described in this project? 3. What is the RBC loss without the ANH procedure? What is the loss if the procedure is carried out with the volume calculated in Problem 2? APPLIED PROJECT CONTROLLING RED BLOOD CELL LOSS DURING SURGERY

Kent Weakley / Shutterstock.com

The key thing to remember is that rates of change are derivatives. In this problem, the volume and the radius are both functions of the time t. The rate of increase of the volume with respect to time is the derivative dVydt, and the rate of increase of the radius is drydt. We can therefore restate the given and the unknown as follows:

Given: dV dt −100 cm3ys

Unknown: dr dt when r −25 cm

In order to connect dVydt and drydt, we first relate V and r by a formula—in this case, the formula for the volume of a sphere: V −4 3r 3 In order to use the given information, we differentiate each side of this equation with respect to t. To differentiate the right side, we need to use the Chain Rule: dV | dt −dV | dr dr | dt −4r 2 dr dt Now we solve for the unknown quantity: dr dt − 1 4r 2 dV dt If we put r −25 and dVydt −100 in this equation, we obtain dr dt − 1 4s25d2 100 − 1 25 The radius of the balloon is increasing at the rate of 1ys25d < 0.0127 cmys when the diameter is 50 cm. ■

EXAMPLE 2 A ladder 5 m long rests against a vertical wall. If the bottom of the ladder slides away from the wall at a rate of 1 mys, how fast is the top of the ladder sliding down the wall when the bottom of the ladder is 3 m from the wall?

SOLUTION We first draw a diagram and label it as in Figure 1. Let x meters be the distance from the bottom of the ladder to the wall and y meters the distance from the top of the ladder to the ground. Note that x and y are both functions of t (time, measured in seconds). We are given that dxydt −1 mys and we are asked to find dyydt when x −3 m (see Figure 2). In this problem, the relationship between x and y is given by the Pythagorean Theorem: x 2 1 y 2 −25 Differentiating each side with respect to t using the Chain Rule, we have 2x dx dt 1 2y dy dt −0 Solving this equation for the desired rate, we obtain dy | dt −2 x | y dx dt When x −3, the Pythagorean Theorem gives y −4 and so, substituting these values and dxydt −1, we have dy dt −23 4 s1d −20.75 mys PS The second stage of problem solving is to think of a plan for connecting the given and the unknown.

Notice that, although dVydt is con­ stant, drydt is not constant.

ground wall

5 y

x

y

x dy dt =?

dx dt =1 FIGURE 1

FIGURE 2

The fact that dyydt is negative means that the distance from the top of the ladder to the ground is decreasing at a rate of 0.75 mys. In other words, the top of the ladder is sliding down the wall at a rate of 0.75 mys. ■

Problem Solving Strategy It is useful to recall some of the problem-solving principles and adapt them to related rates in light of our experience in Examples 1 and 2: 1. Read the problem carefully. 2. Draw a diagram if possible. 3. Introduce notation. Assign symbols to all quantities that are functions of time. 4. Express the given information and the required rate in terms of derivatives. 5. Write an equation that relates the various quantities of the problem. If necessary, use the geometry of the situation to eliminate one of the variables by substitution (see Example 3 below). 6. Use the Chain Rule to differentiate both sides of the equation with respect to t. 7. Substitute the given information into the resulting equation and solve for the unknown rate. See also Principles of Problem Solving following Chapter 1. PS Look back: What have we learned from Examples 1 and 2 that will help us solve future problems?

WARNING A common error is to substitute the given numerical information (for quantities that vary with time) too early. This should be done only after the differentiation. (Step 7 follows Step 6.) For instance, in Example 1 we dealt with general values of r until we finally substituted r −25 at the last step. (If we had put r −25 earlier, we would have gotten dVydt −0, which is clearly wrong.)

The following examples further illustrate this strategy.

EXAMPLE 3 A water tank has the shape of an inverted circular cone with base radius 2 m and height 4 m. If water is being pumped into the tank at a rate of 2 m3ymin, find the rate at which the water level is rising when the water is 3 m deep.

SOLUTION We first sketch the cone and label it as in Figure 3. Let V, r, and h be the volume of the water, the radius of the surface, and the height of the water at time t, where t is measured in minutes. We are given that dVydt −2 m3ymin and we are asked to find dhydt when h is 3 m. The quantities V and h are related by the equation

V −1 3r 2h

but it is very useful to express V as a function of h alone. In order to eliminate r, we use the similar triangles in Figure 3 to write

h −2 | r | 4 r −h 2

and the expression for V becomes

V −1 3 S h 2D 2 h − 12 h 3

Now we can differentiate each side with respect to t :

dV | dt − | 4 h 2 dh dt

so dh dt − 4 h 2 dV dt 2

r

h 4

FIGURE 3

Substituting h −3 m and dVydt −2 m3ymin, we have dh dt − 4 s3d2 2 −8 9 The water level is rising at a rate of 8ys9d < 0.28 mymin. ■

EXAMPLE 4 Car A is traveling west at 80 kmyh and car B is traveling north at 100 kmyh. Both are headed for the intersection of the two roads. At what rate are the cars approaching each other when car A is 0.3 km and car B is 0.4 km from the intersection?

SOLUTION We draw Figure 4, where C is the intersection of the roads. At a given time t, let x be the distance from car A to C, let y be the distance from car B to C, and let z be the distance between the cars, where x, y, and z are measured in miles. We are given that dxydt −280 kmyh and dyydt −2700 kmyh. (The derivatives are negative because x and y are decreasing.) We are asked to find dzydt. The equation that relates x, y, and z is given by the Pythagorean Theorem: z2 −x 2 1 y 2 Differentiating each side with respect to t, we have 2z dz | dt −2x dx | dt 1 2y dy dt

dz dt −1 z Sx dx dt 1 y dy dtD When x −0.3 km and y −0.4 km, the Pythagorean Theorem gives z −0.5 km, so dz dt − 1 0.5 f0.3s280d 1 0.4s2100dg −2128 kmyh The cars are approaching each other at a rate of 128 kmyh. ■

EXAMPLE 5 A man walks along a straight path at a speed of 1 mys. A spotlight is located on the ground 6 m from the path and is kept focused on the man. At what rate is the spotlight rotating when the man is 4.5 m from the point on the path closest to the light?

SOLUTION We draw Figure 5 and let x be the distance from the man to the point on the path closest to the spotlight. We let be the angle between the beam of the light and the perpendicular to the path. We are given that dxydt −1 mys and are asked to find d ydt when x −4.5. The equation that relates x and can be written from Figure 5: x 6 −tan x −6 tan Differentiating each side with respect to t, we get dx dt −6 sec2 d dt

so d | dt −1 | 6 cos2 dx dt −1 6 cos2 s1d −1 6 cos2 C

z y x

B A

FIGURE 4

x

¨

FIGURE 5

When x −4.5, the length of the beam is 7.5, so cos −20 25 −4 5 and

d dt −1 6 S 4 5D 2 −16 150 − 0.107

The spotlight is rotating at a rate of 0.107 radys. ■ 0.107 rad s 3 1 rotation 2 rad 3 60 s 1 min < 1.02 rotations per min

3.9 Exercises

1. (a) If V is the volume of a cube with edge length x and the cube expands as time passes, find dVydt in terms of dxydt. (b) If the length of the edge of a cube is increasing at a rate of 4 cmys, how fast is the volume of the cube increasing when the edge length is 15 cm?

2. (a) If A is the area of a circle with radius r and the circle expands as time passes, find dAydt in terms of drydt. (b) Suppose oil spills from a ruptured tanker and spreads in a circular pattern. If the radius of the oil spill increases at a constant rate of 2 mys, how fast is the area of the spill increasing when the radius is 30 m? 3. Each side of a square is increasing at a rate of 6 cmys. At what rate is the area of the square increasing when the area of the square is 16 cm2 ? 4. The radius of a sphere is increasing at a rate of 4 mmys. How fast is the volume increasing when the diameter is 80 mm?

5. The radius of a spherical ball is increasing at a rate of 2 cmymin. At what rate is the surface area of the ball increasing when the radius is 8 cm? 6. The length of a rectangle is increasing at a rate of 8 cmys and its width is increasing at a rate of 3 cmys. When the length is 20 cm and the width is 10 cm, how fast is the area of the rectangle increasing?

7. A cylindrical tank with radius 5 m is being filled with water at a rate of 3 m3ymin. How fast is the height of the water increasing?

8. The area of a triangle with sides of lengths a and b and contained angle is A −1 2ab sin . (See Formula 6 in Appendix D.) (a) If a −2 cm, b −3 cm, and increases at a rate of 0.2 radymin, how fast is the area increasing when −y3? (b) If a −2 cm, b increases at a rate of 1.5 cmymin, and increases at a rate of 0.2 radymin, how fast is the area increasing when b −3 cm and −y3? (c) If a increases at a rate of 2.5 cmymin, b increases at a rate of 1.5 cmymin, and increases at a rate of 0.2 radymin, how fast is the area increasing when a −2 cm, b −3 cm, and −y3? 9. Suppose 4x 2 1 9y 2 −25, where x and y are functions of t. (a) If dyydt −1 3, find dxydt when x −2 and y −1. (b) If dxydt −3, find dyydt when x −22 and y −1. 10. If x 2 1 y 2 1 z 2 −9, dxydt −5, and dyydt −4, find dzydt when sx, y, zd −s2, 2, 1d. 11. The weight w of an astronaut (in newtons) is related to her height h above the surface of the earth (in kilometers) by w −w0S 6370 6370 1 hD 2

where w0 is the weight of the astronaut on the surface of the earth. If the astronaut weighs 580 newtons on earth and is in a rocket, being propelled upward at a speed of 19 kmys, find the rate at which her weight is changing (in Nys) when she is 60 kilometers above the earth’s surface. 12. A particle is moving along a hyperbola xy −8. As it reaches the point s4, 2d, the y-coordinate is decreasing at a rate of 3 cmys. How fast is the x-coordinate of the point changing at that instant? 13–16 (a) What quantities are given in the problem? (b) What is the unknown? (c) Draw a picture of the situation for any time t. (d) Write an equation that relates the quantities. (e) Finish solving the problem. 13. A plane flying horizontally at an altitude of 2 km and a speed of 800 kmyh passes directly over a radar station. Find the rate at which the distance from the plane to the station is increasing when the plane is 3 km away from the station. 14. If a snowball melts so that its surface area decreases at a rate of 1 cm2ymin, find the rate at which the diameter decreases when the diameter is 10 cm. 15. A street light is mounted at the top of a 6-meter-tall pole. A man 2 m tall walks away from the pole with a speed of 1.5 mys along a straight path. How fast is the tip of his shadow moving when he is 10 m from the pole? 16. At noon, ship A is 150 km west of ship B. Ship A is sailing east at 35 kmyh and ship B is sailing north at 25 kmyh. How fast is the distance between the ships changing at 4:00 pm?

17. Two cars start moving from the same point. One travels south at 30 kmyh and the other travels west at 72 kmyh. At what rate is the distance between the cars increasing two hours later? 18. A spotlight on the ground shines on a wall 12 m away. If a man 2 m tall walks from the spotlight toward the building at a speed of 1.6 mys, how fast is the length of his shadow on the building decreasing when he is 4 m from the building? 19. A man starts walking north at 1.2 mys from a point P. Five minutes later a woman starts walking south at 1.6 mys from a point 200 m due east of P. At what rate are the people moving apart 15 min after the woman starts walking? 20. A baseball diamond is a square with side 18 m. A batter hits the ball and runs toward first base with a speed of 7.5 mys. (a) At what rate is his distance from second base decreasing when he is halfway to first base? (b) At what rate is his distance from third base increasing at the same moment?

18 m

21. The altitude of a triangle is increasing at a rate of 1 cmymin while the area of the triangle is increasing at a rate of 2 cm2ymin. At what rate is the base of the triangle changing when the altitude is 10 cm and the area is 100 cm2 ? 22. A boat is pulled into a dock by a rope attached to the bow of the boat and passing through a pulley on the dock that is 1 m higher than the bow of the boat. If the rope is pulled in at a rate of 1 mys, how fast is the boat approaching the dock when it is 8 m from the dock?

23–24 Use the fact that the distance (in meters) a dropped stone falls after t seconds is d −4.9t 2. 23. A woman stands near the edge of a cliff and drops a stone over the edge. Exactly one second later she drops another stone. One second after that, how fast is the distance between the two stones changing? 24. Two men stand 10 m apart on level ground near the edge of a cliff. One man drops a stone and one second later the other man drops a stone. One second after that, how fast is the distance between the two stones changing? 25. Water is leaking out of an inverted conical tank at a rate of 10,000 cm3ymin at the same time that water is being pumped into the tank at a constant rate. The tank has height 6 m and the diameter at the top is 4 m. If the water level is rising at a rate of 20 cmymin when the height of the water is 2 m, find the rate at which water is being pumped into the tank. 26. A particle moves along the curve y −2 sinsxy2d. As the particle passes through the point (1 3, 1), its x-coordinate increases at a rate of s10 cmys. How fast is the distance from the particle to the origin changing at this instant? 27. A water trough is 10 m long and a cross-section has the shape of an isosceles trapezoid that is 30 cm wide at the bottom, 80 cm wide at the top, and has height 50 cm. If the trough is being filled with water at the rate of 0.2 m3ymin, how fast is the water level rising when the water is 30 cm deep? 28. A trough is 6 m long and its ends have the shape of isosceles triangles that are 1 m across at the top and have a height of 50 cm. If the trough is being filled with water at a rate of 1.2 m 3ymin, how fast is the water level rising when the water is 30 centimeters deep? 29. Gravel is being dumped from a conveyor belt at a rate of 3 m 3ymin, and its coarseness is such that it forms a pile in the shape of a cone whose base diameter and height are always equal. How fast is the height of the pile increasing when the pile is 3 m high?

30. A swimming pool is 5 m wide, 10 m long, 1 m deep at the shallow end, and 3 m deep at its deepest point. A cross-section is shown in the figure. If the pool is being filled at a rate of 0.1 m 3ymin, how fast is the water level rising when the depth at the deepest point is 1 m?

1.5 | 3 | 4 | 1.5 1

2

31. The sides of an equilateral triangle are increasing at a rate of 10 cmymin. At what rate is the area of the triangle increasing when the sides are 30 cm long?

41. Two straight roads diverge from an intersection at an angle of 60°. Two cars leave the intersection at the same time, the first traveling down one road at 60 kmyh and the second traveling down the other road at 100 kmyh. How fast is the distance between the cars changing after half an hour? [Hint: Use the Law of Cosines (Formula 21 in Appendix D).] 42. Brain weight B as a function of body weight W in fish has been modeled by the power function B −0.007W 2y3, where B and W are measured in grams. A model for body weight as a function of body length L (measured in centimeters) is W −0.12L2.53. If, over 10 million years, the average length of a certain species of fish evolved from 15 cm to 20 cm at a constant rate, how fast was this species’ brain growing when its average length was 18 cm? 43. Two sides of a triangle have lengths 12 m and 15 m. The angle between them is increasing at a rate of 2 8ymin. How fast is the length of the third side increasing when the angle between the sides of fixed length is 60°? [Hint: Use the Law of Cosines (Formula 21 in Appendix D).] 44. Two carts, A and B, are connected by a rope 12 m long that passes over a pulley P. (See the figure.) The point Q is on the floor 4 m directly beneath P and between the carts. Cart A is being pulled away from Q at a speed of 0.5 mys. How fast is cart B moving toward Q at the instant when cart A is 3 m from Q ?

A B Q P

4 m

45. A television camera is positioned 1200 m from the base of a rocket launching pad. The angle of elevation of the camera has to change at the correct rate in order to keep the rocket in sight. Also, the mechanism for focusing the camera has to take into account the increasing distance from the camera to the rising rocket. Let’s assume the rocket rises vertically and its speed is 200 mys when it has risen 900 m. (a) How fast is the distance from the television camera to the rocket changing at that moment? (b) If the television camera is always kept aimed at the rocket, how fast is the camera’s angle of elevation changing at that same moment? 46. A lighthouse is located on a small island 3 km away from the nearest point P on a straight shoreline and its light makes four revolutions per minute. How fast is the beam of light moving along the shoreline when it is 1 km from P ? 47. A plane flies horizontally at an altitude of 5 km and passes directly over a tracking telescope on the ground. When the 32. A kite 50 m above the ground moves horizontally at a speed of 2 mys. At what rate is the angle between the string and the horizontal decreasing when 100 m of string has been let out? 33. A car is traveling north on a straight road at 20 mys and a drone is flying east at 6 mys at an elevation of 25 m. At one instant the drone passes directly over the car. How fast is the distance between the drone and the car changing 5 seconds later?

34. If the minute hand of a clock has length r (in centimeters), find the rate at which it sweeps out area as a function of r.

35. How fast is the angle between the ladder and the ground changing in Example 2 when the bottom of the ladder is 3 m from the wall?

36. According to the model we used to solve Example 2, what happens as the top of the ladder approaches the ground? Is the model appropriate for small values of y?

37. Boyle’s Law states that when a sample of gas is compressed at a constant temperature, the pressure P and volume V satisfy the equation PV −C , where C is a constant. Suppose that at a certain instant the volume is 600 cm3, the pressure is 150 kPa, and the pressure is increasing at a rate of 20 kPaymin. At what rate is the volume decreasing at this instant?

38. A faucet is filling a hemispherical basin of diameter 60 cm with water at a rate of 2 Lymin. Find the rate at which the water is rising in the basin when it is half full. [Use the following facts: 1 L is 1000 cm3. The volume of the portion of a sphere with radius r from the bottom to a height h is V −(rh 2 2 1 3h 3), as we will show in Chapter 6.] 39. If two resistors with resistances R1 and R2 are connected in parallel, as shown in the figure, then the total resistance R, measured in ohms (V), is given by

1 R −1 R1 1 1 R2

If R1 and R2 are increasing at rates of 0.3 Vys and 0.2 Vys, respectively, how fast is R changing when R1 −80 V and R2 −100 V?

R¡ R™

40. When air expands adiabatically (without gaining or losing heat), its pressure P and volume V are related by the equation PV 1.4 −C , where C is a constant. Suppose that at a certain instant the volume is 400 cm3 and the pressure is 80 kPa and is decreasing at a rate of 10 kPaymin. At what rate is the volume increasing at this instant? ;
