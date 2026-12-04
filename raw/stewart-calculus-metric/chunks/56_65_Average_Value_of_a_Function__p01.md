# 6.5 Average Value of a Function

Average Value of a Function

It is easy to calculate the average value of finitely many numbers y1, y2, . . . , yn:

yavg − y1 1 y2 1 ∙∙∙1 yn n

But how do we compute the average temperature during a day if infinitely many temperature readings are possible? Figure 1 shows the graph of a temperature function Tstd, where t is measured in hours and T in °C, and a guess at the average temperature, Tavg. In general, let’s try to compute the average value of a function y −fsxd, a < x < b. We start by dividing the interval fa, bg into n equal subintervals, each with length Dx −sb 2 adyn. Then we choose points x1*, . . . , xn* in successive subintervals and calculate the average of the numbers fsx1*d, . . . , fsxn*d:

fsx1*d 1 ∙∙∙1 fsxn*d n

(For example, if f represents a temperature function and n −24, this means that we take temperature readings every hour and then average them.) Since Dx −sb 2 adyn, we can write n −sb 2 adyDx and the average value becomes fsx1*d 1 ∙∙∙1 fsxn*d b 2 a Dx − 1 b 2 a f fsx1*d 1 ∙∙∙1 fsxn*dg Dx

− 1 b 2 a f fsx1*d Dx 1 ∙∙∙1 fsxn*d Dxg

− 1 b 2 a o n

i−1 fsxi*d Dx

If we let n increase, we would be computing the average value of a large number of closely spaced values. (For example, we would be averaging temperature readings taken every minute or even every second.) The limiting value is

lim n l ` 1 b 2 a o n

i−1 fsx i*d Dx − 1 b 2 a y b a fsxd dx

by the definition of a definite integral. Therefore we define the average value of f on the interval fa, bg as

favg − 1 b 2 a y b a fsxd dx

EXAMPLE 1 Find the average value of the function fsxd −1 1 x 2 on the interval f21, 2g. SOLUTION With a −21 and b −2 we have

favg − 1 b 2 a y b a fsxd dx − 1 2 2 s21d y | 21 s1 1 x 2d dx −1 | 2 3 Fx 1 x 3 3G 2

21 −2 n

If Tstd is the temperature at time t, we might wonder if there is a specific time when the temperature is the same as the average temperature. For the temperature function 6.5

0 t T

Tavg 5 10 15

12 6 18 24

FIGURE 1

For a positive function, we can think of this definition as saying area width −average height

graphed in Figure 1, we see that there are two such times –– just before noon and just before midnight. In general, is there a number c at which the value of a function f is exactly equal to the average value of the function, that is, fscd −favg? The following theorem says that this is true for continuous functions.

The Mean Value Theorem for Integrals If f is continuous on fa, bg, then there exists a number c in fa, bg such that

fscd −favg − 1 b 2 a y b a fsxd dx

that is, y b a fsxd dx −fscdsb 2 ad

The Mean Value Theorem for Integrals is a consequence of the Mean Value Theorem for derivatives and the Fundamental Theorem of Calculus. The proof is outlined in Exercise 28. The geometric interpretation of the Mean Value Theorem for Integrals is that, for positive functions f, there is a number c such that the rectangle with base fa, bg and height fscd has the same area as the region under the graph of f from a to b. (See Figure 2 and the more picturesque interpretation in the margin note.)

EXAMPLE 2 Since fsxd −1 1 x 2 is continuous on the interval f21, 2g, the Mean Value Theorem for Integrals says there is a number c in f21, 2g such that

y 2 21 s1 1 x 2d dx −fscdf2 2 s21dg

In this particular case we can find c explicitly. From Example 1 we know that favg −2, so the value of c satisfies fscd −favg −2

Therefore 1 1 c 2 −2 so c 2 −1

So in this case there happen to be two numbers c −61 in the interval f21, 2g that work in the Mean Value Theorem for Integrals. n

Examples 1 and 2 are illustrated by Figure 3.

EXAMPLE 3 Show that the average velocity of a car over a time interval ft1, t2g is the same as the average of its velocities during the trip. SOLUTION If sstd is the displacement of the car at time t, then, by definition, the average velocity of the car over the interval is

Ds Dt −sst2d 2 sst1d t2 2 t1 You can always chop off the top of a (two-dimensional) mountain at a certain height (namely, favg ) and use it to fill in the valleys so that the mountain becomes completely flat. 0 x y

a | c | b y=ƒ

f(c)=favg

FIGURE 2

_1 | 0 | 1 | 2 (_1, 2) (2, 5) y=1+≈

favg=2

x y

FIGURE 3

On the other hand, the average value of the velocity function on the interval is

vavg − 1 t2 2 t1 y t2 t1 vstd dt − 1 t2 2 t1 y t2 t1 s9std dt

− 1 t2 2 t1 fsst2d 2 sst1dg (by the Net Change Theorem)

−sst2d 2 sst1d t2 2 t1 −average velocity n

6.5 Exercises

1–8 Find the average value of the function on the given interval. 1. f sxd −3x 2 1 8x, f21, 2g

2. f sxd −sx , f0, 4g

3. tsxd −3 cos x, f2y2, y2g 4. f szd −e1yz z 2 , f1, 4g 5. tstd − 9 1 1 t 2 , f0, 2g

6. f s xd − x 2 sx 3 1 3d2, f21, 1g 7. hsxd −cos4x sin x, f0, g 8. hsud −ln u u , f1, 5g

9–12 (a) Find the average value of f on the given interval. (b) Find c in the given interval such that favg −f scd. (c) Sketch the graph of f and a rectangle whose base is the given interval and whose area is the same as the area under the graph of f.

9. f std −1yt 2 , f1, 3g 10. tsxd −sx 1 1d3, f0, 2g 11. f sxd −2 sin x 2 sin 2x, f0, g

12. f sxd −2xe2x 2, f0, 2g

13. If f is continuous and y 3 1 f sxd dx −8, show that f takes on the value 4 at least once on the interval f1, 3g.

14. Find the numbers b such that the average value of f sxd −2 1 6x 2 3x 2 on the interval f0, bg is equal to 3. ; ; 15. Find the average value of f on f0, 8g.

x y

0 | 2 | 4 | 6 1

16. The velocity graph of an accelerating car is shown. (a) Use the Midpoint Rule to estimate the average velocity of the car during the first 12 seconds. (b) At what time was the instantaneous velocity equal to the average velocity?

4 t (seconds) 20

0 | 8 | 12 40 60 √ (km/h)

17. In a certain city the temperature (in °C) t hours after 9 am was modeled by the function

Tstd −10 1 4 sin t 12

Find the average temperature during the period from 9 am to 9 pm. 18. The figure shows graphs of the temperatures for a city on the East Coast and a city on the West Coast during a 24-hour period starting at midnight. Which city had the highest temperature that day? Find the average temperature during this time period for each city using the Midpoint Rule with

n −12. Interpret your results; which city was “warmer” overall that day?

5 10 15 20 25

4 | 8 | 12 | 16 | 20 T (°C)

t (hours) East Coast

West Coast

19. The linear density in a rod 8 m long is 12ysx 1 1 kgym, where x is measured in meters from one end of the rod. Find the average density of the rod. 20. The velocity v of blood that flows in a blood vessel with radius R and length l at a distance r from the central axis is

vsrd − P 4 l sR2 2 r 2d

where P is the pressure difference between the ends of the ves­sel and is the viscosity of the blood (see Example 3.7.7). Find the average velocity (with respect to r) over the interval 0 < r < R. Compare the average velocity with the maximum velocity. 21. In Example 3.8.1 we modeled the world population in the second half of the 20th century by the equation Pstd −2560e0.017185t. Use this equation to estimate the average world population during this time period (1950 –2000). 22. (a) A cup of coffee has temperature 95°C and takes 30 minutes to cool to 61°C in a room with temperature 20°C. Use Newton’s Law of Cooling (Section 3.8) to show that the temperature of the coffee after t minutes is Tstd −20 1 75e2kt where k < 0.02. (b) What is the average temperature of the coffee during the first half hour?

23. Use the result of Exercise 5.5.89 to compute the average volume of inhaled air in the lungs in one respiratory cycle.

24. If a freely falling body starts from rest, then its displace­- ment is given by s −1 2tt 2. Let the velocity after a time T be vT. Show that if we compute the average of the velocities with respect to t we get vavg −1 2 vT, but if we compute the average of the velocities with respect to s we get vavg −2 3 vT.

25. Use the diagram to show that if f is concave upward on fa, bg, then favg . fS a 1 b 2 D

x y

0 | a | a+b | b 2 f

26–27 Let favgfa, bg denote the average value of f on the interval fa, bg. 26. Show that if a , c , b, then favgfa, bg −S c 2 a b 2 aD favgfa, cg 1S b 2 c b 2 aD favgfc, bg 27. Show that if f is continuous, then lim t l a1 favgfa, tg −f sad.

28. Prove the Mean Value Theorem for Integrals by applying the Mean Value Theorem for derivatives (see Section 4.2) to the function Fsxd −y | a f std dt. | x

In this project we explore three of the many applications of calculus to baseball. The physical interactions of the game, especially the collision of ball and bat, are quite complex and their models are discussed in detail in a book by Robert Adair, The Physics of Baseball, 3d ed. (New York, 2002).

1. It may surprise you to learn that the collision of baseball and bat lasts only about a thousandth of a second. Here we calculate the average force on the bat during this collision by first computing the change in the ball’s momentum. APPLIED PROJECT CALCULUS AND BASEBALL

APPLIED PROJECT Calculus and Baseball

The momentum p of an object is the product of its mass m and its velocity v, that is, p −mv. Suppose an object, moving along a straight line, is acted on by a force F −Fstd that is a continuous function of time. (a) Show that the change in momentum over a time interval ft0, t1g is equal to the integral of F from t0 to t1; that is, show that

pst1d 2 pst0d −y t1 t0 Fstd dt

This integral is called the impulse of the force over the time interval. (b) A pitcher throws a 145 kmyh fastball to a batter, who hits a line drive directly back to the pitcher. The ball is in contact with the bat for 0.001 s and leaves the bat with velocity 180 kmyh. A baseball weighs .14 kg. (i) Find the change in the ball’s momentum. (ii) Find the average force on the bat.

2. In this problem we calculate the work required for a pitcher to throw a 145 kmyh fastball by first considering kinetic energy. The kinetic energy K of an object of mass m and velocity v is given by K −1 2mv2. Suppose an object of mass m, moving in a straight line, is acted on by a force F −Fssd that depends on its position s. According to Newton’s Second Law

Fssd −ma −m dv dt

where a and v denote the acceleration and velocity of the object. (a) Show that the work done in moving the object from a position s0 to a position s1 is equal to the change in the object’s kinetic energy; that is, show that

W −y s1 s0 Fssd ds −1 | 2mv1 | 22 1 | 2mv0 | 2

where v0 −vss0d and v1 −vss1d are the velocities of the object at the positions s0 and s1. Hint: By the Chain Rule,

m dv | dt −m dv | ds ds | dt −mv dv ds

(b) How many joules of work does it take to throw a baseball at a speed of 145 kmyh?

3. (a) An outfielder fields a baseball 85 m away from home plate and throws it directly to the catcher with an initial velocity of 30 mys. Assume that the velocity vstd of the ball after t seconds satisfies the differential equation dvydt −2 1 10 v because of air resistance. How long does it take for the ball to reach home plate? (Ignore any vertical motion of the ball.) (b) The manager of the team wonders whether the ball will reach home plate sooner if it is relayed by an infielder. The shortstop can position himself directly between the outfielder and home plate, catch the ball thrown by the outfielder, turn, and throw the ball to the catcher with an initial velocity of 32 mys. The manager clocks the relay time of the shortstop (catching, turning, throwing) at half a second. How far from home plate should the shortstop position himself to minimize the total time for the ball to reach home plate? Should the manager encourage a direct throw or a relayed throw? What if the shortstop can throw at 35 mys? (c) For what throwing velocity of the shortstop does a relayed throw take the same time as a direct throw? Batter’s box

An overhead view of the position of a baseball bat, shown every fiftieth of a second during a typical swing. (Adapted from The Physics of Baseball )

6 REVIEW

CONCEPT CHECK

1. (a) Draw two typical curves y −f sxd and y −tsxd, where f sxd > tsxd for a < x < b. Show how to approximate the area between these curves by a Riemann sum and sketch the corresponding approximating rectangles. Then write an expression for the exact area. (b) Explain how the situation changes if the curves have equations x −f syd and x −tsyd, where f syd > tsyd for c < y < d.

2. Suppose that Sue runs faster than Kathy throughout a 1500-meter race. What is the physical meaning of the area between their velocity curves for the first minute of the race?

3. (a) Suppose S is a solid with known cross-sectional areas. Explain how to approximate the volume of S by a Riemann sum. Then write an expression for the exact volume. (b) If S is a solid of revolution, how do you find the crosssectional areas? 4. (a) What is the volume of a cylindrical shell? (b) Explain how to use cylindrical shells to find the volume of a solid of revolution. (c) Why might you want to use the shell method instead of the disk or washer method? 5. Suppose that you push a book across a 6-meter-long table by exerting a force f sxd at each point from x −0 to x −6. What does y6 0 f sxd dx represent? If f sxd is measured in newtons, what are the units for the integral? 6. (a) What is the average value of a function f on an interval fa, bg ? (b) What does the Mean Value Theorem for Integrals say? What is its geometric interpretation? Answers to the Concept Check are available at StewartCalculus.com. A movie theater has a screen that is positioned 3 m off the floor and is 7.5 m high. The first row of seats is placed 2.7 m from the screen and the rows are set 0.9 m apart. The floor of the seating area is inclined at an angle of −20 ° above the horizontal and the distance up the incline that you sit is x. The theater has 21 rows of seats, so 0 < x < 18. Suppose you decide that the best place to sit is in the row where the angle subtended by the screen at your eyes is a maximum. Let’s also suppose that your eyes are 1.2 m above the floor, as shown in the figure. (In Exercise 4.7.84 we looked at a simpler version of this problem, where the floor is horizontal, but this project involves a more complicated situation and requires technology.)

1. Show that −arccosS a 2 1 b 2 2 56.25 2ab D where a 2 −s2.7 1 x cos d2 1 s9.3 2 x sin d2

and b 2 −s2.7 1 x cos d2 1 sx sin 2 1.8d2 2. Use a graph of as a function of x to estimate the value of x that maximizes . In which row should you sit? What is the viewing angle in this row?

3. Use a computer algebra system to differentiate and find a numerical value for the root of the equation d ydx −0. Does this value confirm your result in Problem 2? 4. Use the graph of to estimate the average value of on the interval 0 < x < 18. Then use a computer algebra system to compute the average value. Compare with the maximum and minimum values of . APPLIED PROJECT WHERE TO SIT AT THE MOVIES

7.5 m

3 m 2.7 m ¨

x

å 1.2 m

Determine whether the statement is true or false. If it is true, explain why. If it is false, explain why or give an example that disproves the statement. 1. The area between the curves y −f sxd and y −tsxd for a < x < b is A −yb a f f sxd 2 tsxdg dx. 2. A cube is a solid of revolution. 3. If the region bounded by the curves y −sx and y −x is revolved about the x-axis, then the volume of the resulting solid is V −y | 0 (sx 2 x) | 1 | 2 dx. 4–9 Let 5 be the region shown.

0 x y

a b y=ƒ

T

4. If 5 is revolved about the y-axis, then the volume of the resulting solid is V −y | a 2x f sxd dx. | b 5. If 5 is revolved about the x-axis, then the volume of the resulting solid is V −y | a f f sxdg2 dx. | b 6. If 5 is revolved about the x-axis, then vertical cross-sections perpendicular to the x-axis of the resulting solid are disks.

7. If 5 is revolved about the y-axis, then horizontal crosssections of the resulting solid are cylindrical shells.

8. The volume of the solid obtained by revolving 5 about the line x −22 is the same as the volume of the solid obtained by revolving 5 about the y-axis.

9. If 5 is the base of a solid S and cross-sections of S perpendicular to the x-axis are squares, then the volume of S is V −y | a f f sxdg2 dx. | b

10. A cable hangs vertically from a winch located at the top of a tall building. The work required for the winch to pull up the top half of the cable is half of the work required to pull up the entire cable. 11. If y 5 2 f sxd dx −12, then the average value of f on f2, 5g is 4. TRUE-FALSE QUIZ

1–6 Find the area of the region bounded by the given curves. 1. y −x 2, y −8x 2 x 2 2. y −sx , y −2s 3 x , y −x 2 2 3. y −1 2 2x 2, y −| x| 4. x 1 y −0, x −y 2 1 3y 5. y −sinsxy2d, y −x 2 2 2x 6. y −sx , y −x 2, x −2

7–11 Find the volume of the solid obtained by rotating the region bounded by the given curves about the specified axis. 7. y −2x, y −x 2; about the x-axis 8. x −1 1 y 2, y −x 2 3; about the y-axis 9. x −0, x −9 2 y 2; about x −21 10. y −x 2 1 1, y −9 2 x 2; about y −21 11. x 2 2 y 2 −a2, x −a 1 h (where a . 0, h . 0); about the y-axis

12–14 Set up, but do not evaluate, an integral for the volume of the solid obtained by rotating the region bounded by the given curves about the specified axis. 12. y −tan x, y −x, x −y3; about the y-axis 13. y −cos2 x, | x| < y2, y −1 4 ; about x −y2 14. y −ln x, y −0, x −4; about x −21

15–16 The region bounded by the given curves is rotated about the specified axis. Find the volume of the solid using (a) x as the variable of integration and (b) y as the variable of integration. 15. y −x 3, y −3x 2; about x −21 16. y −sx , y −x 2; about y −3

17. Find the volumes of the solids obtained by rotating the region bounded by the curves y −x and y −x 2 about the following lines. (a) The x-axis (b) The y-axis (c) y −2 18. Let 5 be the region in the first quadrant bounded by the curves y −x 3 and y −2x 2 x 2. Calculate the following quantities. (a) The area of 5 (b) The volume obtained by rotating 5 about the x-axis (c) The volume obtained by rotating 5 about the y-axis 19. Let 5 be the region bounded by the curves y −tansx 2d, x −1, and y −0. Use the Midpoint Rule with n −4 to estimate the following quantities. (a) The area of 5 (b) The volume obtained by rotating 5 about the x-axis EXERCISES

20. Let 5 be the region bounded by the curves y −1 2 x 2 and y −x 6 2 x 1 1. Estimate the following quantities. (a) The x-coordinates of the points of intersection of the curves (b) The area of 5 (c) The volume generated when 5 is rotated about the x-axis (d) The volume generated when 5 is rotated about the y-axis

21–24 Each integral represents the volume of a solid. Describe the solid. 21. y y2 0 2x cos x dx 22. y y2 0 2 cos2x dx 23. y 0 s2 2 sin xd2 dx 24. y 4 0 2s6 2 yds4y 2 y 2d dy
