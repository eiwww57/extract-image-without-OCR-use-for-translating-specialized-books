# 13.4 Motion in Space: Velocity and Acceleration

31. A ball is thrown eastward into the air from the origin (in the direction of the positive x-axis). The initial velocity is 50 i 1 80 k, with speed measured in meters per second. The spin of the ball results in a southward acceleration of 4 mys2, so the acceleration vector is a −24 j 2 32 k. Where does the ball land and with what speed?

32. A ball with mass 0.8 kg is thrown southward into the air with a speed of 30 mys at an angle of 30° to the ground. A west wind applies a steady force of 4 N to the ball in an easterly direction. Where does the ball land and with what speed?

33. Water traveling along a straight portion of a river normally flows fastest in the middle, and the speed slows to almost zero at the banks. Consider a long straight stretch of river flowing north, with parallel banks 40 m apart. If the maximum water speed is 3 mys, we can use a quadratic function as a basic model for the rate of water flow x units from the west bank: f sxd − | 400 xs40 2 xd. | 3 (a) A boat proceeds at a constant speed of 5 mys from a point A on the west bank while maintaining a heading perpendicular to the bank. How far down the river on ;

APPLIED PROJECT Kepler’s Laws

43. The magnitude of the acceleration vector a is 10 cmys2. Use the figure to estimate the tangential and normal components of a. y

x 0 a

44. Angular Momentum and Torque If a particle with mass m moves with position vector rstd, then its angular momen­ tum is defined as Lstd −mrstd 3 vstd and its torque as tstd −mrstd 3 astd. Show that L9std −tstd. Deduce that if tstd −0 for all t, then Lstd is constant. (This is the law of conservation of angular momentum.) 45. The position function of a spacecraft is rstd −s3 1 td i 1 s2 1 ln td j 1S7 2 4 t 2 1 1D k

and the coordinates of a space station are s6, 4, 9d. The captain wants the craft to coast into the space station. When should the engines be turned off? 46. A rocket burning its onboard fuel while moving through space has velocity vstd and mass mstd at time t. If the exhaust gases escape with velocity ve relative to the rocket, it can be deduced from Newton’s Second Law of Motion that m dv dt −dm dt ve

(a) Show that vstd −vs0d 2 ln ms0d mstd ve. (b) For the rocket to accelerate in a straight line from rest to twice the speed of its own exhaust gases, what fraction of its initial mass would the rocket have to burn as fuel? the opposite bank will the boat touch shore? Graph the path of the boat. (b) Suppose we would like to pilot the boat to land at the point B on the east bank directly opposite A. If we maintain a constant speed of 5 mys and a constant heading, find the angle at which the boat should head. Then graph the actual path the boat follows. Does the path seem realistic?

34. Another reasonable model for the water speed of the river in Exercise 33 is a sine function: f sxd −3 sins xy40d. If a boater would like to cross the river from A to B with constant heading and a constant speed of 5 mys, determine the angle at which the boat should head.

35. A particle has position function rstd. If r9std −c 3 rstd, where c is a constant vector, describe the path of the particle.

36. (a) If a particle moves along a straight line, what can you say about its acceleration vector? (b) If a particle moves with constant speed along a curve, what can you say about its acceleration vector?

37–40 Find the tangential and normal components of the acceler­ation vector. 37. rstd −st 2 1 1d i 1 t 3 j, t > 0 38. rstd −2t 2 i 1 (2 3t 3 2 2t) j

39. rstd −cos t i 1 sin t j 1 t k

40. rstd −t i 1 2e t j 1 e 2t k

41–42 Find the tangential and normal components of the acceleration vector at the given point. 41. rstd −ln t i 1 st 2 1 3td j 1 4st k, s0, 4, 4d

42. rstd −1 | t i 1 1 | t 2 j 1 1 t 3 k, s1, 1, 1d

APPLIED PROJECT KEPLER’S LAWS

Johannes Kepler stated the following three laws of planetary motion on the basis of massive amounts of data on the positions of the planets at various times.

Kepler’s Laws 1. A planet revolves around the sun in an elliptical orbit with the sun at one focus. 2. The line joining the sun to a planet sweeps out equal areas in equal times. 3. The square of the period of revolution of a planet is proportional to the cube of the length of the major axis of its orbit.

(continued )

Kepler formulated these laws because they fitted the astronomical data. He wasn’t able to see why they were true or how they related to each other. But Sir Isaac Newton, in his Principia Mathemat­ica of 1687, showed how to deduce Kepler’s three laws from two of Newton’s own laws, the Sec­ond Law of Motion and the Law of Universal Gravitation. In Section 13.4 we proved Kepler’s First Law using the calculus of vector functions. In this project we guide you through the proofs of Kepler’s Second and Third Laws and explore some of their consequences.

1. Use the following steps to prove Kepler’s Second Law. The notation is the same as in the proof of the First Law in Section 13.4. In particular, use polar coordinates so that r −sr cos d i 1 sr sin d j.

(a) Show that h −r 2 d dt k.

(b) Deduce that r 2 d dt −h. (c) If A −Astd is the area swept out by the radius vector r −rstd in the time interval ft0, tg as in the figure, show that

dA dt −1 2r 2 d dt

(d) Deduce that

dA dt −1 2h −constant

This says that the rate at which A is swept out is constant and proves Kepler’s Second Law.

2. Let T be the period of a planet about the sun; that is, T is the time required for it to travel once around its elliptical orbit. Suppose that the lengths of the major and minor axes of the ellipse are 2a and 2b. (a) Use part (d) of Problem 1 to show that T −2 abyh.

(b) Show that h 2 GM −ed −b 2 a .

(c) Use parts (a) and (b) to show that T 2 −4 2 GM a 3.

This proves Kepler’s Third Law. [Notice that the proportionality constant 4 2ysGMd is independent of the planet.]

3. The period of the earth’s orbit is approximately 365.25 days. Use this fact and Kepler’s Third Law to find the length of the major axis of the earth’s orbit. You will need the mass of the sun, M −1.99 3 1030 kg, and the gravitational constant, G −6,67 3 10211 N∙m2ykg 2. 4. It’s possible to place a satellite into orbit about the earth so that it remains fixed above a given location on the equator. Compute the altitude that is needed for such a satellite. The earth’s mass is 5.98 3 1024 kg; its radius is 6.37 3 106 m. (This orbit is called the Clarke Geosynchronous Orbit after Arthur C. Clarke, who first proposed the idea in 1945. The first such satellite, Syncom II, was launched in July 1963.) 0 r(t) r(t¸) A(t)

x y

13 REVIEW

CONCEPT CHECK

1. What is a vector function? How do you find its derivative and its integral?

2. What is the connection between vector functions and space curves?

3. How do you find the tangent vector to a smooth curve at a point? How do you find the tangent line? The unit tangent vector?

4. If u and v are differentiable vector functions, c is a scalar, and f is a real-valued function, write the rules for differentiating the following vector functions. (a) ustd 1 vstd | (b) custd | (c) f std ustd (d) ustd vstd | (e) ustd 3 vstd | (f) us f stdd

5. How do you find the length of a space curve given by a vector function rstd? 6. (a) What is the definition of curvature? (b) Write a formula for curvature in terms of r9std and T9std. (c) Write a formula for curvature in terms of r9std and r0std. (d) Write a formula for the curvature of a plane curve with equation y −f sxd.

7. (a) Write formulas for the unit normal and binormal vectors of a smooth space curve rstd. (b) What is the normal plane of a curve at a point? What is the osculating plane? What is the osculating circle?

8. (a) How do you find the velocity, speed, and acceleration of a particle that moves along a space curve? (b) Write the acceleration in terms of its tangential and normal components.

9. State Kepler’s Laws. Answers to the Concept Check are available at StewartCalculus.com.

Determine whether the statement is true or false. If it is true, explain why. If it is false, explain why or give an example that disproves the statement. 1. The curve with vector equation rstd −t 3 i 1 2t 3 j 1 3t 3 k is a line.

2. The curve rstd −k0, t 2, 4t l is a parabola.

3. The curve rstd −k2t, 3 2 t, 0 l is a line that passes through the origin.

4. The derivative of a vector function is obtained by differenti­ating each component function.

5. If ustd and vstd are differentiable vector functions, then

d dt fustd 3 vstdg −u9std 3 v9std

6. If rstd is a differentiable vector function, then

d dt | rstd| −| r9std| 7. If Tstd is the unit tangent vector of a smooth curve, then the curvature is  −| dTydt|. 8. The binormal vector is Bstd −Nstd 3 Tstd.

9. Suppose f is twice continuously differentiable. At an inflection point of the curve y −f sxd, the curvature is 0.

10. If std −0 for all t, the curve is a straight line. 11. If | rstd| −1 for all t, then | r9std| is a constant. 12. If | rstd| −1 for all t, then r9std is orthogonal to rstd for all t. 13. The osculating circle of a curve C at a point has the same tangent vector, normal vector, and curvature as C at that point.

14. Different parametrizations of the same curve result in identical tangent vectors at a given point on the curve.

15. The projection of the curve rstd −kcos 2t, t, sin 2t l onto the xz-plane is a circle.

16. The vector equations rstd −kt, 2t, t 1 1l and rstd −kt 2 1, 2t 2 2, tl are parametrizations of the same line. TRUE-FALSE QUIZ

1. (a) Sketch the curve with vector function

rstd −t i 1 cos t j 1 sin t k t > 0 (b) Find r9std and r0std. 2. Let rstd −ks2 2 t , set 2 1dyt, lnst 1 1dl. (a) Find the domain of r. (b) Find limt l 0 rstd. (c) Find r9std. 3. Find a vector function that represents the curve of inter­ section of the cylinder x 2 1 y 2 −16 and the plane x 1 z −5. 4. Find parametric equations for the tangent line to the curve x −2 sin t, y −2 sin 2t , z −2 sin 3t at the point (1, s3 , 2). Graph the curve and the tangent line on a common screen. 5. If rstd −t 2 i 1 t cos t j 1 sin t k, evaluate y 1 0 rstd dt . 6. Let C be the curve with equations x −2 2 t 3, y −2t 2 1, z −ln t. Find (a) the point where C intersects the xz-plane, (b) parametric equations of the tangent line at s1, 1, 0d, and (c) an equation of the normal plane to C at s1, 1, 0d. 7. Use Simpson’s Rule with n −6 to estimate the length of the arc of the curve with equations x −t 2, y −t 3, z −t 4, 0 < t < 3. 8. Find the length of the curve rstd −k2t 3y2, cos 2t, sin 2t l, 0 < t < 1. 9. The helix r1std −cos t i 1 sin t j 1 t k intersects the curve r2std −s1 1 tdi 1 t 2 j 1 t 3 k at the point s1, 0, 0d. Find the angle of intersection of these curves. 10. Reparametrize the curve rstd −e t i 1 e t sin t j 1 e t cos t k with respect to arc length measured from the point s1, 0, 1d in the direction of increasing t. 11. For the curve given by rstd −ksin 3t, cos 3t, sin 2tl, 0 < t < y2, find (a) the unit tangent vector. (b) the unit normal vector. (c) the unit binormal vector. (d) the curvature. (e) the torsion. 12. Find the curvature of the ellipse x −3 cos t, y −4 sin t at the points s3, 0d and s0, 4d. 13. Find the curvature of the curve y −x 4 at the point s1, 1d. 14. Find an equation of the osculating circle of the curve y −x 4 2 x 2 at the origin. Graph both the curve and its osculating circle. 15. Find an equation of the osculating plane of the curve x −sin 2t, y −t, z −cos 2t at the point s0, , 1d. ;

; 16. The figure shows the curve C traced by a particle with position vector rstd at time t. (a) Draw a vector that represents the average velocity of the particle over the time interval 3 < t < 3.2. (b) Write an expression for the velocity vs3d. (c) Write an expression for the unit tangent vector Ts3d and draw it.

y

x 0 C

r(3.2) r(3)

1 1

17. A particle moves with position function rstd −t ln t i 1 t j 1 e2t k. Find the velocity, speed, and acceleration of the particle.

18. Find the velocity, speed, and acceleration of a particle moving with position function rstd −s2t 2 2 3d i 1 2t j. Sketch the path of the particle and draw the position, velocity, and acceleration vectors for t −1.

19. A particle starts at the origin with initial velocity i 2 j 1 3k. Its acceleration is astd −6t i 1 12t 2 j 2 6t k. Find its position function.

20. An athlete throws a shot at an angle of 45° to the horizontal at an initial speed of 13 mys. It leaves the athlete’s hand 2 m above the ground. (a) Where is the shot 2 seconds later? (b) How high does the shot go? (c) Where does the shot land?

21. A projectile is launched with an initial speed of 40 mys from the floor of a tunnel whose height is 30 m. What angle of elevation should be used to achieve the maximum possible horizontal range of the projectile? What is the maximum range?

22. Find the tangential and normal components of the acceleration vector of a particle with position function

rstd −t i 1 2t j 1 t 2 k

23. A disk of radius 1 is rotating in the counterclockwise direction at a constant angular speed . A particle starts at the center of the disk and moves toward the edge along a fixed EXERCISES

shown in the figure. It looks reasonable at first glance. Show that the function Fsxd −H 1 s1 2 x 2 s2 2 x if x < 0 if 0 , x , 1ys2 if x > 1ys2 is continuous and has continuous slope, but does not have continuous curvature. Therefore f is not an appropriate transfer curve.

y

x 0 y=F(x) 1

1 œ„2

(b) Find a fifth-degree polynomial to serve as a transfer curve between the following straight line segments: y −0 for x < 0 and y −x for x > 1. Could this be done with a fourth-degree polynomial? Use a graphing calculator or computer to sketch the graph of the “connected” function and check to see that it looks like the one in the figure.

y

x 0 y=x

y=0 transfer curve

1 ; radius so that its position at time t, t > 0, is given by rstd −tRstd, where Rstd −cos t i 1 sin t j (a) Show that the velocity v of the particle is

v −cos t i 1 sin t j 1 tvd where vd −R9std is the velocity of a point on the edge of the disk. (b) Show that the acceleration a of the particle is

a −2vd 1 t ad where ad −R0std is the acceleration of a point on the edge of the disk. The extra term 2vd is called the Coriolis acceleration; it is the result of the interaction of the rotation of the disk and the motion of the particle. One can obtain a physical demonstration of this acceleration by walking toward the edge of a moving merry-go-round. (c) Determine the Coriolis acceleration of a particle that moves on a rotating disk according to the equation rstd −e2t cos t i 1 e2t sin t j 24. In designing transfer curves to connect sections of straight railroad tracks, it’s important to realize that the acceleration of the train should be continuous so that the reactive force exerted by the train on the track is also continuous. Because of the formulas for the components of acceleration in Section 13.4, this will be the case if the curvature varies continuously. (a) A logical candidate for a transfer curve to join existing tracks given by y −1 for x < 0 and y −s2 2 x for x > 1ys2 might be the function f sxd −s1 2 x 2 , 0 , x , 1ys2 , whose graph is the arc of the circle

1. A particle P moves with constant angular speed around a circle whose center is at the origin and whose radius is R. The particle is said to be in uniform circular motion. Assume that the motion is counterclockwise and that the particle is at the point sR, 0d when t −0. The position vector at time t > 0 is rstd −R cos t i 1 R sin t j. (a) Find the velocity vector v and show that v r −0. Conclude that v is tangent to the circle and points in the direction of the motion. (b) Show that the speed | v| of the particle is the constant R. The period T of the particle is the time required for one complete revolution. Conclude that

T −2 R | v| −2

(c) Find the acceleration vector a. Show that it is proportional to r and that it points toward the origin. An acceleration with this property is called a centripetal acceleration. Show that the magnitude of the acceleration vector is | a| −R 2. (d) Suppose that the particle has mass m. Show that the magnitude of the force F that is required to produce this motion, called a centripetal force, is | F| −m| v| 2

R

2. A circular curve of radius R on a highway is banked at an angle so that a car can safely traverse the curve without skidding when there is no friction between the road and the tires. The loss of friction could occur, for example, if the road is covered with a film of water or ice. The rated speed vR of the curve is the maximum speed that a car can attain without skidding. Suppose a car of mass m is traversing the curve at the rated speed vR. Two forces are acting on the car: the vertical force, mt, due to the weight of the car, and a force F exerted by, and normal to, the road (see the figure).  The vertical component of F balances the weight of the car, so that | F| cos −mt. The horizontal component of F produces a centripetal force on the car so that, by Newton’s Second Law and part (d) of Problem 1,

| F| sin −mv 2 R R

(a) Show that v 2 R −Rt tan . (b) Find the rated speed of a circular curve with radius 120 m that is banked at an angle of 12°. (c) Suppose the design engineers want to keep the banking at 12°, but wish to increase the rated speed by 50%. What should the radius of the curve be? 3. A projectile is fired from the origin with angle of elevation  and initial speed v0. Assuming that air resistance is negligible and that the only force acting on the projectile is gravity, t, we showed in Example 13.4.5 that the position vector of the projectile is rstd −sv0 cos dt i 1 fsv0 sin dt 2 1 2tt 2g j

We also showed that the maximum horizontal distance of the projectile is achieved when  −45° and in this case the range is R −v 2 0yt. (a) At what angle should the projectile be fired to achieve maximum height and what is the maximum height? (b) Fix the initial speed v0 and consider the parabola x 2 1 2Ry 2 R2 −0, whose graph is shown in the figure at the left. Show that the projectile can hit any target inside or on the boundary of the region bounded by the parabola and the x-axis, and it can’t hit any target outside this region. r v vt y

x

FIGURE FOR PROBLEM 1

mg F

¨

FIGURE FOR PROBLEM 2

_R | 0 | R y

x

FIGURE FOR PROBLEM 3 Problems Plus

(c) Suppose that the gun is elevated to an angle of inclination  in order to aim at a target that is suspended at a height h directly over a point D units downrange (see the following figure). The target is released at the instant the gun is fired. Show that the projectile always hits the target, regardless of the value v0, provided the projectile does not hit the ground “before” D.

0 D y

x h

4. (a) A projectile is fired from the origin down an inclined plane that makes an angle with the horizontal. The angle of elevation of the gun and the initial speed of the projectile are  and v0, respectively. Find the position vector of the projectile and the parametric equations of the path of the projectile as functions of the time t. (Ignore air resistance.) (b) Show that the angle of elevation  that will maximize the downhill range is the angle halfway between the plane and the vertical. (c) Suppose the projectile is fired up an inclined plane whose angle of inclination is . Show that, in order to maximize the (uphill) range, the projectile should be fired in the direction halfway between the plane and the vertical. (d) In a paper presented in 1686, Edmond Halley summarized the laws of gravity and projectile motion and applied them to gunnery. One problem he posed involved firing a projectile to hit a target a distance R up an inclined plane. Show that the angle at which the projectile should be fired to hit the target but use the least amount of energy is the same as the angle in part (c). (Use the fact that the energy needed to fire the projectile is proportional to the square of the initial speed, so minimizing the energy is equivalent to minimizing the initial speed.)

5. A ball rolls off a table with a speed of 0.5 mys. The table is 1.2 m high. (a) Determine the point at which the ball hits the floor and find its speed at the instant of impact. (b) Find the angle between the path of the ball and the vertical line drawn through the point of impact (see the figure). (c) Suppose the ball rebounds from the floor at the same angle with which it hits the floor, but loses 20% of its speed due to energy absorbed by the ball on impact. Where does the ball strike the floor on the second bounce?

6. Find the curvature of the curve with parametric equations

x −y | 0 sin(1 | t | 2

2) d y −y | 0 cos(1 | t | 2

2) d

7. If a projectile is fired with angle of elevation  and initial speed v, then parametric equa- tions for its trajectory are

x −sv cos dt y −sv sin dt 2 1 2tt 2

(See Example 13.4.5.) We know that the range (horizontal distance traveled) is maximized when  −45°. What value of  maximizes the total distance traveled by the projectile? (State your answer correct to the nearest degree.) a ¨ v¸

x y

FIGURE FOR PROBLEM 4

1.2 m | ¨ | ¨

FIGURE FOR PROBLEM 5

8. A cable has radius r and length L and is wound around a spool with radius R without over­- lapping. What is the shortest length along the spool that is covered by the cable?

9. Show that the curve with vector equation

rstd −ka1t 2 1 b1t 1 c1, a2t 2 1 b2t 1 c2, a3t 2 1 b3t 1 c3 l

lies in a plane and find an equation of the plane.
