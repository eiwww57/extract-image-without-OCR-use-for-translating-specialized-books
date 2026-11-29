# 13.4 Motion in Space: Velocity and Acceleration

# CHAPTER 13    Vector Functions

77. The DNA molecule has the shape of a double helix (see Figure 13.1.3). The radius of each helix is about 10 angstroms (1 Å −1028 cm). Each helix rises about 34 Å during each complete turn, and there are about 2.9 3 108 complete turns. Estimate the length of each helix. 78. Let’s consider the problem of designing a railroad track to make a smooth transition between sections of straight track. Existing track along the negative x-axis is to be joined smoothly to a track along the line y −1 for x > 1.

(a) Find a polynomial P −Psxd of degree 5 such that the function F defined by Fsxd −H Psxd if x < 0 if 0 , x , 1 if x > 1

is continuous and has continuous slope and continuous curvature.

(b) Graph F. ; Motion in Space: Velocity and Acceleration In this section we show how the ideas of tangent and normal vectors and curvature can be used in physics to study the motion of an object—including its velocity and acceleration—along a space curve. In particular, we follow in the footsteps of Newton by using these methods to derive Kepler’s First Law of planetary motion. ■ Velocity, Speed, and Acceleration Suppose a particle moves through space so that its position vector at time t is rstd. Notice from Figure 1 that, for small values of h, the vector rst 1 hd 2 rstd h approximates the direction of the particle moving along the curve rstd. Its magnitude measures the size of the displacement vector per unit time. The vector (1) gives the average velocity over a time interval of length h and its limit is the velocity vector vstd at time t: vstd −lim h l 0 rst 1 hd 2 rstd h −r9std Thus the velocity vector is also the tangent vector and points in the direction of the tangent line. The speed of the particle at time t is the magnitude of the velocity vector, that is, |vstd|. This is appropriate because, from (2) and from Equation 13.3.7, we have |vstd| −|r9std| −ds dt −rate of change of distance with respect to time As in the case of one-dimensional motion, the acceleration of the particle is defined as the derivative of the velocity: astd −v9std −r0std EXAMPLE 1 The position vector of an object moving in a plane is given by rstd −t 3 i 1 t 2 j. Find its velocity, speed, and acceleration when t −1 and illustrate geometrically. SOLUTION The velocity and acceleration at time t are vstd −r9std −3t 2 i 1 2t j astd −r0std −6t i 1 2 j 13.4 r(t+h)-r(t) h P Q rª(t) r(t+h) r(t) z y FIGURE 1 Compare to Equation 10.2.8, where we defined speed for plane para­ metric curves.

SECTION 13.4 Motion in Space: Velocity and Acceleration and the speed is |vstd| −ss3t 2d2 1 s2td2 −s9t 4 1 4t 2 When t −1, we have vs1d −3i 1 2 j as1d −6i 1 2 j |vs1d| −s13 These velocity and acceleration vectors are shown in Figure 2. ■ EXAMPLE 2 Find the velocity, acceleration, and speed of a particle with position vector rstd −kt 2, e t, te t l. SOLUTION vstd −r9std −k2t, e t, s1 1 tde t l astd −v9std −k2, e t, s2 1 tde t l

|vstd| −s4t 2 1 e 2t 1 s1 1 td2e 2t ■ NOTE Earlier in the chapter we saw that a curve can be parametrized in different ways but the geometric properties of a curve—arc length, curvature, and torsion—are independent of the choice of parametrization. On the other hand, velocity, speed, and acceleration do depend on the parametrizations used. You can think of the curve as a road and a parametrization as describing how you travel along that road. The length and curvature of the road do not depend on how you travel on it, but your velocity and acceleration do. The vector integrals that were introduced in Section 13.2 can be used to find position vectors when velocity or acceleration vectors are known, as in the next example. EXAMPLE 3 A moving particle starts at an initial position rs0d −k1, 0, 0 l with initial velocity vs0d −i 2 j 1 k. Its acceleration is astd −4t i 1 6t j 1 k. Find its velocity and position at time t. SOLUTION Since astd −v9std, we have vstd −y astd dt −y s4t i 1 6t j 1 kd dt −2t 2 i 1 3t 2 j 1 t k 1 C To determine the value of the constant vector C, we use the fact that vs0d −i 2 j 1 k. The preceding equation gives vs0d −C, so C −i 2 j 1 k and vstd −2t 2 i 1 3t 2 j 1 t k 1 i 2 j 1 k −s2t 2 1 1d i 1 s3t 2 2 1d j 1 st 1 1d k Since vstd −r9std, we have rstd −y vstd dt −y fs2t 2 1 1d i 1 s3t 2 2 1d j 1 st 1 1d kg dt −( 2 3t 3 1 t) i 1 st 3 2 td j 1 ( 1 2t 2 1 t) k 1 D Putting t −0, we find that D −rs0d −i, so the position at time t is given by

rstd −( 2 3t 3 1 t 1 1) i 1 st 3 2 td j 1 ( 1 2t 2 1 t) k ■ y (1, 1) a(1) v(1) FIGURE 2 z y a(1) v(1) FIGURE 3 Figure 3 shows the path of the par­ ticle in Example 2 with the velocity and acceleration vectors when t −1. The expression for rstd that we obtained in Example 3 was used to plot the path of the particle in Figure 4 for 0 < t < 3. (1, 0, 0) y z FIGURE 4

# CHAPTER 13    Vector Functions

In general, vector integrals allow us to recover velocity when acceleration is known and position when velocity is known: vstd −vst0d 1 y t t0 asud du rstd −rst0d 1 y t t0 vsud du If the force that acts on a particle is known, then the acceleration can be found from Newton’s Second Law of Motion. The vector version of this law states that if, at any time t, a force Fstd acts on an object of mass m producing an acceleration astd, then Fstd −mastd EXAMPLE 4 An object with mass m that moves in a circular path with constant angular speed has position vector rstd −a cos t i 1 a sin t j. Find the force acting on the object and show that it is directed toward the origin. SOLUTION To find the force, we first need to know the acceleration: vstd −r9std −2a sin t i 1 a cos t j astd −v9std −2a 2 cos t i 2 a 2 sin t j Therefore Newton’s Second Law gives the force as Fstd −mastd −2m 2sa cos t i 1 a sin t jd Notice that Fstd −2m 2rstd. This shows that the force acts in the direction opposite to the radius vector rstd and therefore points toward the origin (see Figure 5). Such a force is called a centripetal (center-seeking) force. ■ ■ Projectile Motion EXAMPLE 5 A projectile is fired with angle of elevation  and initial velocity v0 . (See Figure 6.) Assuming that air resistance is negligible and the only external force is due to gravity, find the position function rstd of the projectile. What value of  maximizes the range (the horizontal distance traveled)? SOLUTION We set up the axes so that the projectile starts at the origin. Since the force due to gravity acts downward, we have F −ma −2mt j where t −|a| < 9.8 mys 2. Thus a −2t j Since v9std −a, we have vstd −2tt j 1 C where C −vs0d −v0. Therefore r9std −vstd −2tt j 1 v0 Integrating again, we obtain rstd −21 2tt 2 j 1 tv0 1 D But D −rs0d −0, so the position vector of the projectile is given by rstd −21 2tt 2 j 1 tv0 The object moving with position P has angular speed −d ydt, where

is the angle shown in Figure 5. P ¨ y FIGURE 5 y a v¸ FIGURE 6

SECTION 13.4 Motion in Space: Velocity and Acceleration If we write |v0| −v0 (the initial speed of the projectile), then v0 −v0 cos  i 1 v0 sin  j and Equation 3 becomes rstd −sv0 cos dt i 1 fsv0 sin dt 2 1 2tt 2g j The parametric equations of the trajectory are therefore x −sv0 cos dt y −sv0 sin dt 2 1 2tt 2 The horizontal distance d is the value of x when y −0. Setting y −0, we obtain t −0 or t −s2v0 sin dyt. This second value of t then gives d −x −sv0 cos d 2v0 sin  t −v 2 0s2 sin  cos d t −v 2 0 sin 2 t Clearly, d has its maximum value when sin 2 −1, that is,  −45°. ■ EXAMPLE 6 A projectile is fired with initial speed 150 mys and angle of elevation 30° from a position 10 m above ground level. Where does the projectile hit the ground, and with what speed? SOLUTION If we place the origin at ground level, then the initial position of the projectile is (0, 10) and so we need to adjust Equations 4 by adding 10 to the expression for y. With v0 −150 mys,  −30°, and t −9.8 mys2, we have x −150 coss30°dt −75s3 t y −10 1 150 sins30°dt 2 1 2s9.8dt 2 −10 1 75t 2 4.9t 2 Impact occurs when y −0, that is, 4.9t 2 2 75t 2 10 −0. Using the quadratic formula to solve this equation (and taking only the positive value of t), we get t −75 1 s5625 1 196 9.8 < 15.44 Then x < 75s3s15.44d < 2006, so the projectile hits the ground about 2006 m away. The velocity of the projectile is vstd −r9std −75s3 i 1 s75 2 9.8td j So its speed at impact is

|vs15.44d| −s (75 s3 )2 1 s75 2 9.8 15.44d2 < 151 mys ■ ■ Tangential and Normal Components of Acceleration When we study the motion of a particle, it is often useful to resolve the acceleration into two components, one in the direction of the tangent and the other in the direction of the normal. If we write v −|v| for the speed of the particle, then Tstd − r9std |r9std| − vstd |vstd| −v and so v −vT If you eliminate t from Equations 4, you will see that y is a quadratic function of x. So the path of the projectile is part of a parabola.

# CHAPTER 13    Vector Functions

If we differentiate both sides of this equation with respect to t, we get a −v9 −v9T 1 vT9 If we use the expression for the curvature given by Equation 13.3.9, then we have  −|T9| |r9| −|T9| so |T9| −v The unit normal vector was defined in Section 13.3 as N −T9y|T9|, so (6) gives T9 −|T9|N −vN and Equation 5 becomes a −v9T 1 v2N Writing aT and aN for the tangential and normal components of acceleration, we have a −aTT 1 aN N where aT −v9 and aN −v2 This resolution is illustrated in Figure 7. Let’s look at what Formula 7 says. The first thing to notice is that the binormal vector B is absent. No matter how an object moves through space, its acceleration always lies in the plane of T and N (the osculating plane). (Recall that T gives the direction of motion and N points in the direction the curve is turning.) Next we notice that the tangential component of acceleration is v9, the rate of change of speed, and the normal component of acceleration is v2, the curvature times the square of the speed. This makes sense if we think of a passenger in a car—a sharp turn in a road means a large value of the curvature , so the component of the acceleration perpendicular to the motion is large and the passenger is thrown against the car door. High speed around the turn has the same effect; in fact, if you double your speed, aN is increased by a factor of 4. Although we have expressions for the tangential and normal components of acceleration in Equations 8, it’s desirable to have expressions that depend only on r, r9, and r0. To this end we take the dot product of v −vT with a as given by Equation 7: v a −vT sv9T 1 v2Nd −vv9T T 1 v3 T N −vv9 (since T T −1 and T N −0) Therefore aT −v9 −v a −r9std r0std |r9std|

Using the formula for curvature given by Theorem 13.3.10, we have aN −v2 −|r9std 3 r99std| |r9std| |r9std| 2 −|r9std 3 r99std| |r9std| aT aN N a T FIGURE 7

SECTION 13.4 Motion in Space: Velocity and Acceleration EXAMPLE 7 A particle moves with position function rstd −kt 2, t 2, t 3 l . Find the tangential and normal components of acceleration. SOLUTION rstd −t 2 i 1 t 2 j 1 t 3 k r9std −2t i 1 2t j 1 3t 2 k r0std −2i 1 2j 1 6t k |r9std| −s8t 2 1 9t 4 Therefore Equation 9 gives the tangential component as aT −r9std r0std |r9std| − 8t 1 18t 3 s8t 2 1 9t 4 Since r9std 3 r0std −Z 2t j 2t k 3t2 6t Z −6t2 i 2 6t2 j Equation 10 gives the normal component as

aN −|r9std 3 r0std| |r9std| − 6s2 t 2 s8t 2 1 9t 4 ■ ■ Kepler’s Laws of Planetary Motion We now describe one of the great accomplishments of calculus by showing how the material of this chapter can be used to prove Kepler’s laws of planetary motion. After 20 years of studying the astronomical observations of the Danish astronomer Tycho Brahe, the German mathematician and astronomer Johannes Kepler (1571–1630) formulated the following three laws. Kepler’s Laws 1. A planet revolves around the sun in an elliptical orbit with the sun at one focus. 2. The line joining the sun to a planet sweeps out equal areas in equal times. 3. The square of the period of revolution of a planet is proportional to the cube of the length of the major axis of its orbit. In his book Principia Mathematica of 1687, Sir Isaac Newton was able to show that these three laws are consequences of two of his own laws, the Second Law of Motion and the Law of Universal Gravitation. In what follows we prove Kepler’s First Law. The remaining laws are left as exercises (with hints). Since the gravitational force of the sun on a planet is so much larger than the forces exerted by other celestial bodies, we can safely ignore all bodies in the universe except the sun and one planet revolving about it. We use a coordinate system with the sun at the ori­gin and we let r −rstd be the position vector of the planet. (Equally well, r could be the position vector of the moon or a satellite moving around the earth or a comet moving

# CHAPTER 13    Vector Functions

around a star.) The velocity vector is v −r9 and the acceleration vector is a −r0. We use the following laws of Newton: Second Law of Motion: F −ma Law of Gravitation: F −2 GMm r 3 r −2 GMm r 2 u where F is the gravitational force on the planet, m and M are the masses of the planet and the sun, G is the gravitational constant, r −|r|, and u −s1yrdr is the unit vector in the direction of r. We first show that the planet moves in one plane. By equating the expressions for F in Newton’s two laws, we find that a −2 GM r 3 r and so a is parallel to r. It follows that r 3 a −0. We use Formula 5 in Theorem 13.2.3 to write dt sr 3 vd −r9 3 v 1 r 3 v9 −v 3 v 1 r 3 a −0 1 0 −0 Therefore r 3 v −h where h is a constant vector. (We may assume that h ± 0; that is, r and v are not parallel.) This means that the vector r −rstd is perpendicular to h for all values of t, so the planet always lies in the plane through the origin perpendicular to h. Thus the orbit of the planet is a plane curve. To prove Kepler’s First Law we rewrite the vector h as follows: h −r 3 v −r 3 r9 −r u 3 sr ud9 −r u 3 sr u9 1 r9ud −r 2su 3 u9d 1 rr9su 3 ud −r 2su 3 u9d Then a 3 h −2GM r 2 u 3 sr 2u 3 u9d −2GM u 3 su 3 u9d −2GMfsu u9du 2 su udu9g (by Theorem 12.4.11, Property 6) But u u −|u| 2 −1 and, since |ustd| −1, it follows from Theorem 13.2.4 that u u9 −0 Therefore a 3 h −GM u9 and so sv 3 hd9 −v9 3 h 1 v 3 h9 −v9 3 h −a 3 h −GM u9 Integrating both sides of this equation, we get v 3 h −GM u 1 c where c is a constant vector. At this point it is convenient to choose the coordinate axes so that the standard basis vector k points in the direction of the vector h. Then the planet moves in the

SECTION 13.4 Motion in Space: Velocity and Acceleration xy-plane. Since both v 3 h and u are perpendicular to h, Equation 11 shows that c lies in the xy-plane. This means that we can choose the x- and y-axes so that the vector i lies in the direction of c, as shown in Figure 8. If is the angle between c and r, then sr, d are polar coordinates of the planet. From Equation 11 we have r sv 3 hd −r sGM u 1 cd −GM r u 1 r c −GMr u u 1 |r||c|cos −GMr 1 rc cos

where c −|c|. Then r − r sv 3 hd GM 1 c cos − GM r sv 3 hd 1 1 e cos

where e −cysGMd. But r sv 3 hd −sr 3 vd h −h h −|h| 2 −h 2 where h −|h|. So r − h 2ysGMd 1 1 e cos − eh 2yc 1 1 e cos

Writing d −h 2yc, we obtain the equation r − ed 1 1 e cos

Comparing with Theorem 10.6.6, we see that Equation 12 is the polar equation of a conic section with focus at the origin and eccentricity e. We know that the orbit of a planet is a closed curve and so the conic must be an ellipse. This completes the derivation of Kepler’s First Law. We will guide you through the der­ivation of the Second and Third Laws in the Applied Project following this section. The proofs of these three laws show that the methods of this chapter provide a powerful tool for describing some of the laws of nature. y z u r h ¨ FIGURE 8 13.4 Exercises 1. The table gives coordinates of a particle moving through space along a smooth curve.

(a) Find the average velocities over the time intervals [0, 1], [0.5, 1], [1, 2], and [1, 1.5].

(b) Estimate the velocity and speed of the particle at t −1. t y z 2.7 9.8 3.7 0.5 3.5 7.2 3.3 1.0 4.5 6.0 3.0 1.5 5.9 6.4 2.8 2.0 7.3 7.8 2.7 2. The figure shows the path of a particle that moves with position vector rstd at time t.

(a) Draw a vector that represents the average velocity of the particle over the time interval 2 < t < 2.4.

(b) Draw a vector that represents the average velocity over the time interval 1.5 < t < 2.

(c) Write an expression for the velocity vector vs2d.

(d) Draw an approximation to the vector vs2d and estimate the speed of the particle at t −2. y r(2.4) r(2) r(1.5)

# CHAPTER 13    Vector Functions

3–8 Find the velocity, acceleration, and speed of a particle with the given position function. Sketch the path of the particle and draw the velocity and acceleration vectors for the specified value of t. 3. rstd −k21 2 t 2, tl, t −2 4. rstd −kt 2, 1yt 2l, t −1 5. rstd −3 cos t i 1 2 sin t j, t − y3 6. rstd −e t i 1 e 2t j, t −0 7. rstd −t i 1 t 2 j 1 2 k, t −1 8. rstd −t i 1 2 cos t j 1 sin t k, t −0 9–14 Find the velocity, acceleration, and speed of a particle with the given position function. 9. rstd −kt 2 1 t, t 2 2 t, t 3l 10. rstd −k2 cos t, 3t, 2 sin t l 11. rstd −s2 t i 1 e t j 1 e2t k 12. rstd −t 2 i 1 2t j 1 ln t k 13. rstd −e tscos t i 1 sin t j 1 t kd 14. rstd −kt 2, sin t 2 t cos t, cos t 1 t sin tl , t > 0 15–16 Find the velocity and position vectors of a particle that has the given acceleration and the given initial velocity and position. 15. astd −2 i 1 2t k, vs0d −3 i 2 j, rs0d −j 1 k 16. astd −sin t i 1 2 cos t j 1 6t k, vs0d −2k, rs0d −j 2 4 k 17–18 (a) Find the position vector of a particle that has the given acceler­ation and the specified initial velocity and position. (b) Graph the path of the particle. 17. astd −2t i 1 sin t j 1 cos 2t k, vs0d −i, rs0d −j 18. astd −t i 1 e t j 1 e2t k, vs0d −k, rs0d −j 1 k 19. The position function of a particle is given by rstd −kt 2, 5t, t 2 2 16tl . When is the speed a minimum? 20. What force is required so that a particle of mass m has the position function rstd −t 3 i 1 t 2 j 1 t 3 k ? 21. A force with magnitude 20 N acts directly upward from the xy-plane on an object with mass 4 kg. The object starts at the origin with initial velocity vs0d −i 2 j. Find its position function and its speed at time t. 22. Show that if a particle moves with constant speed, then the velocity and acceleration vectors are orthogonal. ; 23. A projectile is fired with an initial speed of 200 mys and angle of elevation 60°. Find (a) the range of the projectile, (b) the maximum height reached, and (c) the speed at impact. 24. Rework Exercise 23 if the projectile is fired from a position 100 m above the ground. 25. A ball is thrown upward at an angle of 45° to the ground. If the ball lands 90 m away, what was the initial speed of the ball? 26. A projectile is fired from a tank with initial speed 400 mys. Find two angles of elevation that can be used to hit a target 3000 m away. 27. A rifle is fired with angle of elevation 36°. What is the initial speed if the maximum height of the bullet is 500 m? 28. A batter hits a baseball 1 m above the ground toward the center field fence, which is 4 m high and 120 m from home plate. The ball leaves the bat with speed 35 mys at an angle 50° above the horizontal. Is it a home run? (In other words, does the ball clear the fence?) 29. A medieval city has the shape of a square and is protected by walls with length 500 m and height 15 m. You are the commander of an attacking army and the closest you can get to the wall is 100 m. Your plan is to set fire to the city by cat­apulting heated rocks over the wall (with an initial speed of 80 mys). At what range of angles should you tell your men to set the catapult? (Assume the path of the rocks is perpendicular to the wall.) 30. Show that a projectile reaches three-quarters of its maximum height in half the time needed to reach its maximum height. 31. A ball is thrown eastward into the air from the origin (in the direction of the positive x-axis). The initial velocity is 50 i 1 80 k, with speed measured in meters per second. The spin of the ball results in a southward acceleration of 4 mys2, so the acceleration vector is a −24 j 2 32 k. Where does the ball land and with what speed? 32. A ball with mass 0.8 kg is thrown southward into the air with a speed of 30 mys at an angle of 30° to the ground. A west wind applies a steady force of 4 N to the ball in an easterly direction. Where does the ball land and with what speed? 33. Water traveling along a straight portion of a river normally flows fastest in the middle, and the speed slows to almost zero at the banks. Consider a long straight stretch of river flowing north, with parallel banks 40 m apart. If the maximum water speed is 3 mys, we can use a quadratic function as a basic model for the rate of water flow x units from the west bank: f sxd − 400 xs40 2 xd.

(a) A boat proceeds at a constant speed of 5 mys from a point A on the west bank while maintaining a heading perpendicular to the bank. How far down the river on ;

APPLIED PROJECT Kepler’s Laws 43. The magnitude of the acceleration vector a is 10 cmys2. Use the figure to estimate the tangential and normal components of a. y a 44. Angular Momentum and Torque If a particle with mass m moves with position vector rstd, then its angular momen­ tum is defined as Lstd −mrstd 3 vstd and its torque as tstd −mrstd 3 astd. Show that L9std −tstd. Deduce that if tstd −0 for all t, then Lstd is constant. (This is the law of conservation of angular momentum.) 45. The position function of a spacecraft is rstd −s3 1 td i 1 s2 1 ln td j 1S7 2 t 2 1 1D k and the coordinates of a space station are s6, 4, 9d. The captain wants the craft to coast into the space station. When should the engines be turned off? 46. A rocket burning its onboard fuel while moving through space has velocity vstd and mass mstd at time t. If the exhaust gases escape with velocity ve relative to the rocket, it can be deduced from Newton’s Second Law of Motion that m dv dt −dm dt ve

(a) Show that vstd −vs0d 2 ln ms0d mstd ve.

(b) For the rocket to accelerate in a straight line from rest to twice the speed of its own exhaust gases, what fraction of its initial mass would the rocket have to burn as fuel? the opposite bank will the boat touch shore? Graph the path of the boat.

(b) Suppose we would like to pilot the boat to land at the point B on the east bank directly opposite A. If we maintain a constant speed of 5 mys and a constant heading, find the angle at which the boat should head. Then graph the actual path the boat follows. Does the path seem realistic? 34. Another reasonable model for the water speed of the river in Exercise 33 is a sine function: f sxd −3 sins xy40d. If a boater would like to cross the river from A to B with constant heading and a constant speed of 5 mys, determine the angle at which the boat should head. 35. A particle has position function rstd. If r9std −c 3 rstd, where c is a constant vector, describe the path of the particle. 36. (a) If a particle moves along a straight line, what can you say about its acceleration vector?

(b) If a particle moves with constant speed along a curve, what can you say about its acceleration vector? 37–40 Find the tangential and normal components of the acceler­ation vector. 37. rstd −st 2 1 1d i 1 t 3 j, t > 0 38. rstd −2t 2 i 1 (2 3t 3 2 2t) j 39. rstd −cos t i 1 sin t j 1 t k 40. rstd −t i 1 2e t j 1 e 2t k 41–42 Find the tangential and normal components of the acceleration vector at the given point. 41. rstd −ln t i 1 st 2 1 3td j 1 4st k, s0, 4, 4d 42. rstd −1 t i 1 1 t 2 j 1 1 t 3 k, s1, 1, 1d APPLIED PROJECT KEPLER’S LAWS Johannes Kepler stated the following three laws of planetary motion on the basis of massive amounts of data on the positions of the planets at various times. Kepler’s Laws 1. A planet revolves around the sun in an elliptical orbit with the sun at one focus. 2. The line joining the sun to a planet sweeps out equal areas in equal times. 3. The square of the period of revolution of a planet is proportional to the cube of the length of the major axis of its orbit. (continued )

# CHAPTER 13    Vector Functions

Kepler formulated these laws because they fitted the astronomical data. He wasn’t able to see why they were true or how they related to each other. But Sir Isaac Newton, in his Principia Mathemat­ica of 1687, showed how to deduce Kepler’s three laws from two of Newton’s own laws, the Sec­ond Law of Motion and the Law of Universal Gravitation. In Section 13.4 we proved Kepler’s First Law using the calculus of vector functions. In this project we guide you through the proofs of Kepler’s Second and Third Laws and explore some of their consequences. 1. Use the following steps to prove Kepler’s Second Law. The notation is the same as in the proof of the First Law in Section 13.4. In particular, use polar coordinates so that r −sr cos d i 1 sr sin d j. (a) Show that h −r 2 d

dt k. (b) Deduce that r 2 d

dt −h. (c) If A −Astd is the area swept out by the radius vector r −rstd in the time interval ft0, tg as in the figure, show that dA dt −1 2r 2 d

dt (d) Deduce that dA dt −1 2h −constant

This says that the rate at which A is swept out is constant and proves Kepler’s Second Law. 2. Let T be the period of a planet about the sun; that is, T is the time required for it to travel once around its elliptical orbit. Suppose that the lengths of the major and minor axes of the ellipse are 2a and 2b. (a) Use part (d) of Problem 1 to show that T −2 abyh. (b) Show that h 2 GM −ed −b 2 a . (c) Use parts (a) and (b) to show that T 2 −4 GM a 3. This proves Kepler’s Third Law. [Notice that the proportionality constant 4 2ysGMd is independent of the planet.] 3. The period of the earth’s orbit is approximately 365.25 days. Use this fact and Kepler’s Third Law to find the length of the major axis of the earth’s orbit. You will need the mass of the sun, M −1.99 3 1030 kg, and the gravitational constant, G −6,67 3 10211 N∙m2ykg 2. 4. It’s possible to place a satellite into orbit about the earth so that it remains fixed above a given location on the equator. Compute the altitude that is needed for such a satellite. The earth’s mass is 5.98 3 1024 kg; its radius is 6.37 3 106 m. (This orbit is called the Clarke Geosynchronous Orbit after Arthur C. Clarke, who first proposed the idea in 1945. The first such satellite, Syncom II, was launched in July 1963.) r(t) r(t¸) A(t) y

# CHAPTER 13    Review

REVIEW CONCEPT CHECK 1. What is a vector function? How do you find its derivative and its integral? 2. What is the connection between vector functions and space curves? 3. How do you find the tangent vector to a smooth curve at a point? How do you find the tangent line? The unit tangent vector? 4. If u and v are differentiable vector functions, c is a scalar, and f is a real-valued function, write the rules for differentiating the following vector functions.

(a) ustd 1 vstd (b) custd (c) f std ustd

(d) ustd vstd (e) ustd 3 vstd (f) us f stdd 5. How do you find the length of a space curve given by a vector function rstd? 6. (a) What is the definition of curvature?

(b) Write a formula for curvature in terms of r9std and T9std.

(c) Write a formula for curvature in terms of r9std and r0std.

(d) Write a formula for the curvature of a plane curve with equation y −f sxd. 7. (a) Write formulas for the unit normal and binormal vectors of a smooth space curve rstd.

(b) What is the normal plane of a curve at a point? What is the osculating plane? What is the osculating circle? 8. (a) How do you find the velocity, speed, and acceleration of a particle that moves along a space curve?

(b) Write the acceleration in terms of its tangential and normal components. 9. State Kepler’s Laws. Answers to the Concept Check are available at StewartCalculus.com. Determine whether the statement is true or false. If it is true, explain why. If it is false, explain why or give an example that disproves the statement. 1. The curve with vector equation rstd −t 3 i 1 2t 3 j 1 3t 3 k is a line. 2. The curve rstd −k0, t 2, 4t l is a parabola. 3. The curve rstd −k2t, 3 2 t, 0 l is a line that passes through the origin. 4. The derivative of a vector function is obtained by differenti­ating each component function. 5. If ustd and vstd are differentiable vector functions, then dt fustd 3 vstdg −u9std 3 v9std 6. If rstd is a differentiable vector function, then dt | rstd| −| r9std| 7. If Tstd is the unit tangent vector of a smooth curve, then the curvature is  −| dTydt|. 8. The binormal vector is Bstd −Nstd 3 Tstd. 9. Suppose f is twice continuously differentiable. At an inflection point of the curve y −f sxd, the curvature is 0. 10. If std −0 for all t, the curve is a straight line. 11. If | rstd| −1 for all t, then | r9std| is a constant. 12. If | rstd| −1 for all t, then r9std is orthogonal to rstd for all t. 13. The osculating circle of a curve C at a point has the same tangent vector, normal vector, and curvature as C at that point. 14. Different parametrizations of the same curve result in identical tangent vectors at a given point on the curve. 15. The projection of the curve rstd −kcos 2t, t, sin 2t l onto the xz-plane is a circle. 16. The vector equations rstd −kt, 2t, t 1 1l and rstd −kt 2 1, 2t 2 2, tl are parametrizations of the same line. TRUE-FALSE QUIZ

# CHAPTER 13    Vector Functions

1. (a) Sketch the curve with vector function rstd −t i 1 cos t j 1 sin t k t > 0

(b) Find r9std and r0std. 2. Let rstd −ks2 2 t , set 2 1dyt, lnst 1 1dl.

(a) Find the domain of r.

(b) Find limt l 0 rstd.

(c) Find r9std. 3. Find a vector function that represents the curve of inter­ section of the cylinder x 2 1 y 2 −16 and the plane x 1 z −5. 4. Find parametric equations for the tangent line to the curve x −2 sin t, y −2 sin 2t , z −2 sin 3t at the point

(1, s3 , 2). Graph the curve and the tangent line on a common screen. 5. If rstd −t 2 i 1 t cos t j 1 sin t k, evaluate y 0 rstd dt . 6. Let C be the curve with equations x −2 2 t 3, y −2t 2 1, z −ln t. Find (a) the point where C intersects the xz-plane, (b) parametric equations of the tangent line at s1, 1, 0d, and (c) an equation of the normal plane to C at s1, 1, 0d. 7. Use Simpson’s Rule with n −6 to estimate the length of the arc of the curve with equations x −t 2, y −t 3, z −t 4, 0 < t < 3. 8. Find the length of the curve rstd −k2t 3y2, cos 2t, sin 2t l, 0 < t < 1. 9. The helix r1std −cos t i 1 sin t j 1 t k intersects the curve r2std −s1 1 tdi 1 t 2 j 1 t 3 k at the point s1, 0, 0d. Find the angle of intersection of these curves. 10. Reparametrize the curve rstd −e t i 1 e t sin t j 1 e t cos t k with respect to arc length measured from the point s1, 0, 1d in the direction of increasing t. 11. For the curve given by rstd −ksin 3t, cos 3t, sin 2tl, 0 < t < y2, find

(a) the unit tangent vector.

(b) the unit normal vector.

(c) the unit binormal vector.

(d) the curvature.

(e) the torsion. 12. Find the curvature of the ellipse x −3 cos t, y −4 sin t at the points s3, 0d and s0, 4d. 13. Find the curvature of the curve y −x 4 at the point s1, 1d. 14. Find an equation of the osculating circle of the curve y −x 4 2 x 2 at the origin. Graph both the curve and its osculating circle. 15. Find an equation of the osculating plane of the curve x −sin 2t, y −t, z −cos 2t at the point s0, , 1d. ; ; 16. The figure shows the curve C traced by a particle with position vector rstd at time t.

(a) Draw a vector that represents the average velocity of the particle over the time interval 3 < t < 3.2.

(b) Write an expression for the velocity vs3d.

(c) Write an expression for the unit tangent vector Ts3d and draw it. y r(3.2) r(3) 17. A particle moves with position function rstd −t ln t i 1 t j 1 e2t k. Find the velocity, speed, and acceleration of the particle. 18. Find the velocity, speed, and acceleration of a particle moving with position function rstd −s2t 2 2 3d i 1 2t j. Sketch the path of the particle and draw the position, velocity, and acceleration vectors for t −1. 19. A particle starts at the origin with initial velocity i 2 j 1 3k. Its acceleration is astd −6t i 1 12t 2 j 2 6t k. Find its position function. 20. An athlete throws a shot at an angle of 45° to the horizontal at an initial speed of 13 mys. It leaves the athlete’s hand 2 m above the ground.

(a) Where is the shot 2 seconds later?

(b) How high does the shot go?

(c) Where does the shot land? 21. A projectile is launched with an initial speed of 40 mys from the floor of a tunnel whose height is 30 m. What angle of elevation should be used to achieve the maximum possible horizontal range of the projectile? What is the maximum range? 22. Find the tangential and normal components of the acceleration vector of a particle with position function rstd −t i 1 2t j 1 t 2 k 23. A disk of radius 1 is rotating in the counterclockwise direction at a constant angular speed . A particle starts at the center of the disk and moves toward the edge along a fixed EXERCISES

# CHAPTER 13    Review

shown in the figure. It looks reasonable at first glance. Show that the function Fsxd −H s1 2 x 2 s2 2 x if x < 0 if 0 , x , 1ys2 if x > 1ys2

is continuous and has continuous slope, but does not have continuous curvature. Therefore f is not an appropriate transfer curve. y y=F(x) œ„2

(b) Find a fifth-degree polynomial to serve as a transfer curve between the following straight line segments: y −0 for x < 0 and y −x for x > 1. Could this be done with a fourth-degree polynomial? Use a graphing calculator or computer to sketch the graph of the “connected” function and check to see that it looks like the one in the figure. y y=x y=0 transfer curve ; radius so that its position at time t, t > 0, is given by rstd −tRstd, where Rstd −cos t i 1 sin t j

(a) Show that the velocity v of the particle is v −cos t i 1 sin t j 1 tvd

where vd −R9std is the velocity of a point on the edge of the disk.

(b) Show that the acceleration a of the particle is a −2vd 1 t ad

where ad −R0std is the acceleration of a point on the edge of the disk. The extra term 2vd is called the Coriolis acceleration; it is the result of the interaction of the rotation of the disk and the motion of the particle. One can obtain a physical demonstration of this acceleration by walking toward the edge of a moving merry-go-round.

(c) Determine the Coriolis acceleration of a particle that moves on a rotating disk according to the equation rstd −e2t cos t i 1 e2t sin t j 24. In designing transfer curves to connect sections of straight railroad tracks, it’s important to realize that the acceleration of the train should be continuous so that the reactive force exerted by the train on the track is also continuous. Because of the formulas for the components of acceleration in Section 13.4, this will be the case if the curvature varies continuously.

(a) A logical candidate for a transfer curve to join existing tracks given by y −1 for x < 0 and y −s2 2 x for

x > 1ys2 might be the function f sxd −s1 2 x 2 ,

0 , x , 1ys2 , whose graph is the arc of the circle

1. A particle P moves with constant angular speed around a circle whose center is at the origin and whose radius is R. The particle is said to be in uniform circular motion. Assume that the motion is counterclockwise and that the particle is at the point sR, 0d when t −0. The position vector at time t > 0 is rstd −R cos t i 1 R sin t j.

(a) Find the velocity vector v and show that v r −0. Conclude that v is tangent to the circle and points in the direction of the motion.

(b) Show that the speed | v| of the particle is the constant R. The period T of the particle is the time required for one complete revolution. Conclude that T −2 R | v| −2

(c) Find the acceleration vector a. Show that it is proportional to r and that it points toward the origin. An acceleration with this property is called a centripetal acceleration. Show that the magnitude of the acceleration vector is | a| −R 2.

(d) Suppose that the particle has mass m. Show that the magnitude of the force F that is required to produce this motion, called a centripetal force, is | F| −m| v| R 2. A circular curve of radius R on a highway is banked at an angle so that a car can safely traverse the curve without skidding when there is no friction between the road and the tires. The loss of friction could occur, for example, if the road is covered with a film of water or ice. The rated speed vR of the curve is the maximum speed that a car can attain without skidding. Suppose a car of mass m is traversing the curve at the rated speed vR. Two forces are acting on the car: the vertical force, mt, due to the weight of the car, and a force F exerted by, and normal to, the road (see the figure).

 The vertical component of F balances the weight of the car, so that | F| cos −mt. The horizontal component of F produces a centripetal force on the car so that, by Newton’s Second Law and part (d) of Problem 1, | F| sin −mv 2 R R

(a) Show that v 2 R −Rt tan .

(b) Find the rated speed of a circular curve with radius 120 m that is banked at an angle of 12°.

(c) Suppose the design engineers want to keep the banking at 12°, but wish to increase the rated speed by 50%. What should the radius of the curve be? 3. A projectile is fired from the origin with angle of elevation  and initial speed v0. Assuming that air resistance is negligible and that the only force acting on the projectile is gravity, t, we showed in Example 13.4.5 that the position vector of the projectile is rstd −sv0 cos dt i 1 fsv0 sin dt 2 1 2tt 2g j

We also showed that the maximum horizontal distance of the projectile is achieved when  −45° and in this case the range is R −v 2 0yt.

(a) At what angle should the projectile be fired to achieve maximum height and what is the maximum height?

(b) Fix the initial speed v0 and consider the parabola x 2 1 2Ry 2 R2 −0, whose graph is shown in the figure at the left. Show that the projectile can hit any target inside or on the boundary of the region bounded by the parabola and the x-axis, and it can’t hit any target outside this region. r vt y FIGURE FOR PROBLEM 1 mg F ¨ FIGURE FOR PROBLEM 2 R _R y FIGURE FOR PROBLEM 3 Problems Plus

(c) Suppose that the gun is elevated to an angle of inclination  in order to aim at a target that is suspended at a height h directly over a point D units downrange (see the following figure). The target is released at the instant the gun is fired. Show that the projectile always hits the target, regardless of the value v0, provided the projectile does not hit the ground “before” D. y h 4. (a) A projectile is fired from the origin down an inclined plane that makes an angle with the horizontal. The angle of elevation of the gun and the initial speed of the projectile are  and v0, respectively. Find the position vector of the projectile and the parametric equations of the path of the projectile as functions of the time t. (Ignore air resistance.)

(b) Show that the angle of elevation  that will maximize the downhill range is the angle halfway between the plane and the vertical.

(c) Suppose the projectile is fired up an inclined plane whose angle of inclination is . Show that, in order to maximize the (uphill) range, the projectile should be fired in the direction halfway between the plane and the vertical.

(d) In a paper presented in 1686, Edmond Halley summarized the laws of gravity and projectile motion and applied them to gunnery. One problem he posed involved firing a projectile to hit a target a distance R up an inclined plane. Show that the angle at which the projectile should be fired to hit the target but use the least amount of energy is the same as the angle in part (c). (Use the fact that the energy needed to fire the projectile is proportional to the square of the initial speed, so minimizing the energy is equivalent to minimizing the initial speed.) 5. A ball rolls off a table with a speed of 0.5 mys. The table is 1.2 m high.

(a) Determine the point at which the ball hits the floor and find its speed at the instant of impact.

(b) Find the angle between the path of the ball and the vertical line drawn through the point of impact (see the figure).

(c) Suppose the ball rebounds from the floor at the same angle with which it hits the floor, but loses 20% of its speed due to energy absorbed by the ball on impact. Where does the ball strike the floor on the second bounce? 6. Find the curvature of the curve with parametric equations x −y t 0 sin(1

2) d y −y t 0 cos(1

2) d

7. If a projectile is fired with angle of elevation  and initial speed v, then parametric equa-

tions for its trajectory are x −sv cos dt y −sv sin dt 2 1 2tt 2

(See Example 13.4.5.) We know that the range (horizontal distance traveled) is maximized when  −45°. What value of  maximizes the total distance traveled by the projectile? (State your answer correct to the nearest degree.) a ¨ v¸ y FIGURE FOR PROBLEM 4 ¨ ¨ 1.2 m FIGURE FOR PROBLEM 5

8. A cable has radius r and length L and is wound around a spool with radius R without over­- lapping. What is the shortest length along the spool that is covered by the cable? 9. Show that the curve with vector equation rstd −ka1t 2 1 b1t 1 c1, a2t 2 1 b2t 1 c2, a3t 2 1 b3t 1 c3 l

lies in a plane and find an equation of the plane.
