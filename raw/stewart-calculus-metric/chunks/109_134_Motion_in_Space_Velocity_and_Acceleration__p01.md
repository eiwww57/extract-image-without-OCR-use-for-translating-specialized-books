# 13.4 Motion in Space: Velocity and Acceleration

77. The DNA molecule has the shape of a double helix (see Figure 13.1.3). The radius of each helix is about 10 angstroms (1 Å −1028 cm). Each helix rises about 34 Å during each complete turn, and there are about 2.9 3 108 complete turns. Estimate the length of each helix. 78. Let’s consider the problem of designing a railroad track to make a smooth transition between sections of straight track. Existing track along the negative x-axis is to be joined smoothly to a track along the line y −1 for x > 1. (a) Find a polynomial P −Psxd of degree 5 such that the function F defined by Fsxd −H 0 Psxd 1 if x < 0 if 0 , x , 1 if x > 1

is continuous and has continuous slope and continuous curvature. (b) Graph F. ;

Motion in Space: Velocity and Acceleration

In this section we show how the ideas of tangent and normal vectors and curvature can be used in physics to study the motion of an object—including its velocity and acceleration—along a space curve. In particular, we follow in the footsteps of Newton by using these methods to derive Kepler’s First Law of planetary motion.

■ Velocity, Speed, and Acceleration Suppose a particle moves through space so that its position vector at time t is rstd. Notice from Figure 1 that, for small values of h, the vector

1 rst 1 hd 2 rstd h approximates the direction of the particle moving along the curve rstd. Its magnitude measures the size of the displacement vector per unit time. The vector (1) gives the average velocity over a time interval of length h and its limit is the velocity vector vstd at time t:

2 vstd −lim h l 0 rst 1 hd 2 rstd h −r9std

Thus the velocity vector is also the tangent vector and points in the direction of the tangent line. The speed of the particle at time t is the magnitude of the velocity vector, that is, |vstd|. This is appropriate because, from (2) and from Equation 13.3.7, we have |vstd| −|r9std| −ds dt −rate of change of distance with respect to time As in the case of one-dimensional motion, the acceleration of the particle is defined as the derivative of the velocity: astd −v9std −r0std

EXAMPLE 1 The position vector of an object moving in a plane is given by rstd −t 3 i 1 t 2 j. Find its velocity, speed, and acceleration when t −1 and illustrate geometrically.

SOLUTION The velocity and acceleration at time t are vstd −r9std −3t 2 i 1 2t j astd −r0std −6t i 1 2 j 13.4

r(t+h)-r(t) h

0 C P Q rª(t)

r(t+h) r(t)

x z

y

FIGURE 1

Compare to Equation 10.2.8, where we defined speed for plane para­ metric curves.

and the speed is |vstd| −ss3t 2d2 1 s2td2 −s9t 4 1 4t 2 When t −1, we have vs1d −3i 1 2 j as1d −6i 1 2 j |vs1d| −s13 These velocity and acceleration vectors are shown in Figure 2. ■

EXAMPLE 2 Find the velocity, acceleration, and speed of a particle with position vector rstd −kt 2, e t, te t l. SOLUTION vstd −r9std −k2t, e t, s1 1 tde t l

astd −v9std −k2, e t, s2 1 tde t l

|vstd| −s4t 2 1 e 2t 1 s1 1 td2e 2t ■

NOTE Earlier in the chapter we saw that a curve can be parametrized in different ways but the geometric properties of a curve—arc length, curvature, and torsion—are independent of the choice of parametrization. On the other hand, velocity, speed, and acceleration do depend on the parametrizations used. You can think of the curve as a road and a parametrization as describing how you travel along that road. The length and curvature of the road do not depend on how you travel on it, but your velocity and acceleration do.

The vector integrals that were introduced in Section 13.2 can be used to find position vectors when velocity or acceleration vectors are known, as in the next example.

EXAMPLE 3 A moving particle starts at an initial position rs0d −k1, 0, 0 l with initial velocity vs0d −i 2 j 1 k. Its acceleration is astd −4t i 1 6t j 1 k. Find its velocity and position at time t. SOLUTION Since astd −v9std, we have vstd −y astd dt −y s4t i 1 6t j 1 kd dt −2t 2 i 1 3t 2 j 1 t k 1 C To determine the value of the constant vector C, we use the fact that vs0d −i 2 j 1 k. The preceding equation gives vs0d −C, so C −i 2 j 1 k and vstd −2t 2 i 1 3t 2 j 1 t k 1 i 2 j 1 k −s2t 2 1 1d i 1 s3t 2 2 1d j 1 st 1 1d k Since vstd −r9std, we have rstd −y vstd dt −y fs2t 2 1 1d i 1 s3t 2 2 1d j 1 st 1 1d kg dt −( 2 3t 3 1 t) i 1 st 3 2 td j 1 ( 1 2t 2 1 t) k 1 D Putting t −0, we find that D −rs0d −i, so the position at time t is given by rstd −( 2 3t 3 1 t 1 1) i 1 st 3 2 td j 1 ( 1 2t 2 1 t) k ■ 0 y

x (1, 1) a(1) v(1)

FIGURE 2

z

y x 1 a(1)

v(1)

FIGURE 3 Figure 3 shows the path of the par­ ticle in Example 2 with the velocity and acceleration vectors when t −1.

The expression for rstd that we obtained in Example 3 was used to plot the path of the particle in Figure 4 for 0 < t < 3.

(1, 0, 0) 0

20 x 0 20 y 0 4 z 6

2

5 | 10 | 15

FIGURE 4

In general, vector integrals allow us to recover velocity when acceleration is known and position when velocity is known: vstd −vst0d 1 y t t0 asud du rstd −rst0d 1 y t t0 vsud du

If the force that acts on a particle is known, then the acceleration can be found from Newton’s Second Law of Motion. The vector version of this law states that if, at any time t, a force Fstd acts on an object of mass m producing an acceleration astd, then Fstd −mastd

EXAMPLE 4 An object with mass m that moves in a circular path with constant angular speed has position vector rstd −a cos t i 1 a sin t j. Find the force acting on the object and show that it is directed toward the origin.

SOLUTION To find the force, we first need to know the acceleration:

vstd −r9std −2a sin t i 1 a cos t j

astd −v9std −2a 2 cos t i 2 a 2 sin t j

Therefore Newton’s Second Law gives the force as

Fstd −mastd −2m 2sa cos t i 1 a sin t jd

Notice that Fstd −2m 2rstd. This shows that the force acts in the direction opposite to the radius vector rstd and therefore points toward the origin (see Figure 5). Such a force is called a centripetal (center-seeking) force. ■

■ Projectile Motion EXAMPLE 5 A projectile is fired with angle of elevation  and initial velocity v0 . (See Figure 6.) Assuming that air resistance is negligible and the only external force is due to gravity, find the position function rstd of the projectile. What value of  maximizes the range (the horizontal distance traveled)?

SOLUTION We set up the axes so that the projectile starts at the origin. Since the force due to gravity acts downward, we have F −ma −2mt j where t −|a| < 9.8 mys 2. Thus a −2t j Since v9std −a, we have vstd −2tt j 1 C where C −vs0d −v0. Therefore r9std −vstd −2tt j 1 v0 Integrating again, we obtain rstd −21 2tt 2 j 1 tv0 1 D But D −rs0d −0, so the position vector of the projectile is given by

3 | rstd −21 | 2tt 2 j 1 tv0 The object moving with position P has angular speed −d ydt, where is the angle shown in Figure 5.

P

¨ 0 y

x

FIGURE 5

0 y

x a

d v¸

FIGURE 6

If we write |v0| −v0 (the initial speed of the projectile), then v0 −v0 cos  i 1 v0 sin  j and Equation 3 becomes rstd −sv0 cos dt i 1 fsv0 sin dt 2 1 2tt 2g j The parametric equations of the trajectory are therefore

4 x −sv0 cos dt y −sv0 sin dt 2 1 2tt 2

The horizontal distance d is the value of x when y −0. Setting y −0, we obtain t −0 or t −s2v0 sin dyt. This second value of t then gives d −x −sv0 cos d 2v0 sin  t −v 2 0s2 sin  cos d t −v 2 0 sin 2 t Clearly, d has its maximum value when sin 2 −1, that is,  −45°. ■

EXAMPLE 6 A projectile is fired with initial speed 150 mys and angle of elevation 30° from a position 10 m above ground level. Where does the projectile hit the ground, and with what speed?

SOLUTION If we place the origin at ground level, then the initial position of the projectile is (0, 10) and so we need to adjust Equations 4 by adding 10 to the expression for y. With v0 −150 mys,  −30°, and t −9.8 mys2, we have x −150 coss30°dt −75s3 t y −10 1 150 sins30°dt 2 1 2s9.8dt 2 −10 1 75t 2 4.9t 2 Impact occurs when y −0, that is, 4.9t 2 2 75t 2 10 −0. Using the quadratic formula to solve this equation (and taking only the positive value of t), we get t −75 1 s5625 1 196 9.8 < 15.44

Then x < 75s3s15.44d < 2006, so the projectile hits the ground about 2006 m away. The velocity of the projectile is

vstd −r9std −75s3 i 1 s75 2 9.8td j So its speed at impact is |vs15.44d| −s (75 s3 )2 1 s75 2 9.8 15.44d2 < 151 mys ■

■ Tangential and Normal Components of Acceleration When we study the motion of a particle, it is often useful to resolve the acceleration into two components, one in the direction of the tangent and the other in the direction of the normal. If we write v −|v| for the speed of the particle, then Tstd − r9std |r9std| − vstd |vstd| −v v

and so v −vT If you eliminate t from Equations 4, you will see that y is a quadratic function of x. So the path of the projectile is part of a parabola.

If we differentiate both sides of this equation with respect to t, we get

5 a −v9 −v9T 1 vT9

If we use the expression for the curvature given by Equation 13.3.9, then we have

6  −|T9| |r9| −|T9| v so |T9| −v The unit normal vector was defined in Section 13.3 as N −T9y|T9|, so (6) gives T9 −|T9|N −vN and Equation 5 becomes

7 a −v9T 1 v2N

Writing aT and aN for the tangential and normal components of acceleration, we have

a −aTT 1 aN N where

8 aT −v9 and aN −v2

This resolution is illustrated in Figure 7. Let’s look at what Formula 7 says. The first thing to notice is that the binormal vector B is absent. No matter how an object moves through space, its acceleration always lies in the plane of T and N (the osculating plane). (Recall that T gives the direction of motion and N points in the direction the curve is turning.) Next we notice that the tangential component of acceleration is v9, the rate of change of speed, and the normal component of acceleration is v2, the curvature times the square of the speed. This makes sense if we think of a passenger in a car—a sharp turn in a road means a large value of the curvature , so the component of the acceleration perpendicular to the motion is large and the passenger is thrown against the car door. High speed around the turn has the same effect; in fact, if you double your speed, aN is increased by a factor of 4. Although we have expressions for the tangential and normal components of acceleration in Equations 8, it’s desirable to have expressions that depend only on r, r9, and r0. To this end we take the dot product of v −vT with a as given by Equation 7:

v a −vT sv9T 1 v2Nd −vv9T T 1 v3 T N

−vv9 (since T T −1 and T N −0) Therefore

9 aT −v9 −v a v −r9std r0std |r9std| Using the formula for curvature given by Theorem 13.3.10, we have

10 aN −v2 −|r9std 3 r99std| |r9std| 3 |r9std| 2 −|r9std 3 r99std| |r9std| aT

aN N a T

FIGURE 7

EXAMPLE 7 A particle moves with position function rstd −kt 2, t 2, t 3 l . Find the tangential and normal components of acceleration.

SOLUTION rstd −t 2 i 1 t 2 j 1 t 3 k

r9std −2t i 1 2t j 1 3t 2 k

r0std −2i 1 2j 1 6t k |r9std| −s8t 2 1 9t 4 Therefore Equation 9 gives the tangential component as

aT −r9std r0std |r9std| − 8t 1 18t 3 s8t 2 1 9t 4

Since r9std 3 r0std −Z i 2t 2 j 2t 2 k 3t2 6t Z −6t2 i 2 6t2 j Equation 10 gives the normal component as aN −|r9std 3 r0std| |r9std| − 6s2 t 2 s8t 2 1 9t 4 ■

■ Kepler’s Laws of Planetary Motion We now describe one of the great accomplishments of calculus by showing how the material of this chapter can be used to prove Kepler’s laws of planetary motion. After 20 years of studying the astronomical observations of the Danish astronomer Tycho Brahe, the German mathematician and astronomer Johannes Kepler (1571–1630) formulated the following three laws.

Kepler’s Laws 1. A planet revolves around the sun in an elliptical orbit with the sun at one focus. 2. The line joining the sun to a planet sweeps out equal areas in equal times. 3. The square of the period of revolution of a planet is proportional to the cube of the length of the major axis of its orbit.

In his book Principia Mathematica of 1687, Sir Isaac Newton was able to show that these three laws are consequences of two of his own laws, the Second Law of Motion and the Law of Universal Gravitation. In what follows we prove Kepler’s First Law. The remaining laws are left as exercises (with hints). Since the gravitational force of the sun on a planet is so much larger than the forces exerted by other celestial bodies, we can safely ignore all bodies in the universe except the sun and one planet revolving about it. We use a coordinate system with the sun at the ori­gin and we let r −rstd be the position vector of the planet. (Equally well, r could be the position vector of the moon or a satellite moving around the earth or a comet moving

around a star.) The velocity vector is v −r9 and the acceleration vector is a −r0. We use the following laws of Newton:

Second Law of Motion: F −ma

Law of Gravitation: F −2 GMm r 3 r −2 GMm r 2 u

where F is the gravitational force on the planet, m and M are the masses of the planet and the sun, G is the gravitational constant, r −|r|, and u −s1yrdr is the unit vector in the direction of r. We first show that the planet moves in one plane. By equating the expressions for F in Newton’s two laws, we find that a −2 GM r 3 r

and so a is parallel to r. It follows that r 3 a −0. We use Formula 5 in Theorem 13.2.3 to write d dt sr 3 vd −r9 3 v 1 r 3 v9 −v 3 v 1 r 3 a −0 1 0 −0

Therefore r 3 v −h

where h is a constant vector. (We may assume that h ± 0; that is, r and v are not parallel.) This means that the vector r −rstd is perpendicular to h for all values of t, so the planet always lies in the plane through the origin perpendicular to h. Thus the orbit of the planet is a plane curve. To prove Kepler’s First Law we rewrite the vector h as follows:

h −r 3 v −r 3 r9 −r u 3 sr ud9 −r u 3 sr u9 1 r9ud −r 2su 3 u9d 1 rr9su 3 ud −r 2su 3 u9d Then a 3 h −2GM r 2 u 3 sr 2u 3 u9d −2GM u 3 su 3 u9d

−2GMfsu u9du 2 su udu9g (by Theorem 12.4.11, Property 6) But u u −|u| 2 −1 and, since |ustd| −1, it follows from Theorem 13.2.4 that u u9 −0

Therefore a 3 h −GM u9

and so sv 3 hd9 −v9 3 h 1 v 3 h9 −v9 3 h −a 3 h −GM u9

Integrating both sides of this equation, we get

11 v 3 h −GM u 1 c

where c is a constant vector. At this point it is convenient to choose the coordinate axes so that the standard basis vector k points in the direction of the vector h. Then the planet moves in the

xy-plane. Since both v 3 h and u are perpendicular to h, Equation 11 shows that c lies in the xy-plane. This means that we can choose the x- and y-axes so that the vector i lies in the direction of c, as shown in Figure 8. If is the angle between c and r, then sr, d are polar coordinates of the planet. From Equation 11 we have r sv 3 hd −r sGM u 1 cd −GM r u 1 r c −GMr u u 1 |r||c|cos −GMr 1 rc cos where c −|c|. Then

r − r sv 3 hd GM 1 c cos − 1 GM r sv 3 hd 1 1 e cos where e −cysGMd. But r sv 3 hd −sr 3 vd h −h h −|h| 2 −h 2 where h −|h|. So

r − h 2ysGMd 1 1 e cos − eh 2yc 1 1 e cos Writing d −h 2yc, we obtain the equation

12 r − ed 1 1 e cos

Comparing with Theorem 10.6.6, we see that Equation 12 is the polar equation of a conic section with focus at the origin and eccentricity e. We know that the orbit of a planet is a closed curve and so the conic must be an ellipse. This completes the derivation of Kepler’s First Law. We will guide you through the der­ivation of the Second and Third Laws in the Applied Project following this section. The proofs of these three laws show that the methods of this chapter provide a powerful tool for describing some of the laws of nature. y z

x u v r c h

¨

FIGURE 8

13.4 Exercises

1. The table gives coordinates of a particle moving through space along a smooth curve. (a) Find the average velocities over the time intervals [0, 1], [0.5, 1], [1, 2], and [1, 1.5]. (b) Estimate the velocity and speed of the particle at t −1.

t | x | y | z

0 | 2.7 | 9.8 | 3.7 0.5 | 3.5 | 7.2 | 3.3 1.0 | 4.5 | 6.0 | 3.0 1.5 | 5.9 | 6.4 | 2.8 2.0 | 7.3 | 7.8 | 2.7

2. The figure shows the path of a particle that moves with position vector rstd at time t. (a) Draw a vector that represents the average velocity of the particle over the time interval 2 < t < 2.4. (b) Draw a vector that represents the average velocity over the time interval 1.5 < t < 2. (c) Write an expression for the velocity vector vs2d. (d) Draw an approximation to the vector vs2d and estimate the speed of the particle at t −2. y

0 | 1 | 2 | x 2

1 r(2.4) r(2)

r(1.5)

3–8 Find the velocity, acceleration, and speed of a particle with the given position function. Sketch the path of the particle and draw the velocity and acceleration vectors for the specified value of t. 3. rstd −k21 2 t 2, tl, t −2 4. rstd −kt 2, 1yt 2l, t −1 5. rstd −3 cos t i 1 2 sin t j, t − y3 6. rstd −e t i 1 e 2t j, t −0 7. rstd −t i 1 t 2 j 1 2 k, t −1 8. rstd −t i 1 2 cos t j 1 sin t k, t −0

9–14 Find the velocity, acceleration, and speed of a particle with the given position function. 9. rstd −kt 2 1 t, t 2 2 t, t 3l 10. rstd −k2 cos t, 3t, 2 sin t l 11. rstd −s2 t i 1 e t j 1 e2t k 12. rstd −t 2 i 1 2t j 1 ln t k 13. rstd −e tscos t i 1 sin t j 1 t kd 14. rstd −kt 2, sin t 2 t cos t, cos t 1 t sin tl , t > 0

15–16 Find the velocity and position vectors of a particle that has the given acceleration and the given initial velocity and position. 15. astd −2 i 1 2t k, vs0d −3 i 2 j, rs0d −j 1 k 16. astd −sin t i 1 2 cos t j 1 6t k, vs0d −2k, rs0d −j 2 4 k

17–18 (a) Find the position vector of a particle that has the given acceler­ation and the specified initial velocity and position. (b) Graph the path of the particle. 17. astd −2t i 1 sin t j 1 cos 2t k, vs0d −i, rs0d −j 18. astd −t i 1 e t j 1 e2t k, vs0d −k, rs0d −j 1 k

19. The position function of a particle is given by rstd −kt 2, 5t, t 2 2 16tl . When is the speed a minimum? 20. What force is required so that a particle of mass m has the position function rstd −t 3 i 1 t 2 j 1 t 3 k ? 21. A force with magnitude 20 N acts directly upward from the xy-plane on an object with mass 4 kg. The object starts at the origin with initial velocity vs0d −i 2 j. Find its position function and its speed at time t. 22. Show that if a particle moves with constant speed, then the velocity and acceleration vectors are orthogonal. ; 23. A projectile is fired with an initial speed of 200 mys and angle of elevation 60°. Find (a) the range of the projectile, (b) the maximum height reached, and (c) the speed at impact.

24. Rework Exercise 23 if the projectile is fired from a position 100 m above the ground.

25. A ball is thrown upward at an angle of 45° to the ground. If the ball lands 90 m away, what was the initial speed of the ball? 26. A projectile is fired from a tank with initial speed 400 mys. Find two angles of elevation that can be used to hit a target 3000 m away.

27. A rifle is fired with angle of elevation 36°. What is the initial speed if the maximum height of the bullet is 500 m?

28. A batter hits a baseball 1 m above the ground toward the center field fence, which is 4 m high and 120 m from home plate. The ball leaves the bat with speed 35 mys at an angle 50° above the horizontal. Is it a home run? (In other words, does the ball clear the fence?)

29. A medieval city has the shape of a square and is protected by walls with length 500 m and height 15 m. You are the commander of an attacking army and the closest you can get to the wall is 100 m. Your plan is to set fire to the city by cat­apulting heated rocks over the wall (with an initial speed of 80 mys). At what range of angles should you tell your men to set the catapult? (Assume the path of the rocks is perpendicular to the wall.)

30. Show that a projectile reaches three-quarters of its maximum height in half the time needed to reach its maximum height.
