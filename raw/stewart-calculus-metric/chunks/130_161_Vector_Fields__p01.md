# 16.1 Vector Fields

Vector Fields ■ Vector Fields in R2 and R3 The vectors in Figure 1 are air velocity vectors that indicate the wind speed and direction at points 10 m above the surface elevation in the San Francisco Bay area. We see at a glance from the largest arrows in part (a) that the greatest wind speeds at that time occurred as the winds entered the bay across the Golden Gate Bridge. Part (b) shows the very different wind pattern 12 hours earlier. Associated with every point in the air we can imagine a wind velocity vector. This is an example of a velocity vector field.

(a) 6:00 PM (b) 6:00 AM FIGURE 1 Velocity vector fields showing San Francisco Bay wind patterns on a particular spring day

Other examples of velocity vector fields are illustrated in Figure 2: ocean currents and flow past an airfoil.

Nova Scotia

(a) Ocean currents off the coast of Nova Scotia (b) Airflow past an inclined airfoil ONERA photograph, Werle, 1974

FIGURE 2 Velocity vector fields Another type of vector field, called a force field, associates a force vector with each point in a region. An example is the gravitational force field that we will look at in Example 4. 16.1

In general, a vector field is a function whose domain is a set of points in R 2 (or R 3) and whose range is a set of vectors in V2 (or V3).

1

The best way to picture a vector field is to draw the arrow representing the vector Fsx, yd starting at the point sx, yd. Of course, it’s impossible to do this for all points sx, yd, but we can form a reasonable impression of F by drawing vectors for a few representative points in D as in Figure 3. Since Fsx, yd is a two-dimensional vector, we can write it in terms of its component functions P and Q as follows:

Fsx, yd −Psx, yd i 1 Qsx, yd j −kPsx, yd, Qsx, ydl

or, for short, F −P i 1 Q j

Notice that P and Q are scalar functions of two variables and are sometimes called scalar fields to distinguish them from vector fields.

2

A vector field F on R 3 is pictured in Figure 4. We can express it in terms of its component functions P, Q, and R as

Fsx, y, zd −Psx, y, zd i 1 Qsx, y, zd j 1 Rsx, y, zd k

As with the vector functions in Section 13.1, we can define continuity of vector fields and show that F is continuous if and only if its component functions P, Q, and R are continuous. We sometimes identify a point sx, y, zd with its position vector x −kx, y, zl and write Fsxd instead of Fsx, y, zd. Then F becomes a function that assigns a vector Fsxd to a vector x.

EXAMPLE 1 A vector field on R 2 is defined by Fsx, yd −2y i 1 x j. Describe F by sketching some of the vectors Fsx, yd as in Figure 3. SOLUTION Since Fs1, 0d −j, we draw the vector j −k0, 1l starting at the point s1, 0d in Figure 5. Since Fs0, 1d −2i, we draw the vector k21, 0l with starting point s0, 1d. Continuing in this way, we calculate several other representative values of Fsx, yd in the table and draw the corresponding vectors to represent the vector field in Figure 5.

sx, yd | Fsx, yd | sx, yd | Fsx, yd

s1, 0d | k0, 1l | s21, 0d | k0, 21l s2, 2d | k22, 2l | s22, 22d | k2, 22l s3, 0d | k0, 3l | s23, 0d | k0, 23l s0, 1d | k21, 0l | s0, 21d | k1, 0l s22, 2d | k22, 22l | s2, 22d | k2, 2l s0, 3d | k23, 0l | s0, 23d | k3, 0l FIGURE 3 Vector ﬁeld on R@ 0 (x, y) F(x, y)

x y

FIGURE 4 Vector ﬁeld on R# y 0 z

x (x, y, z) F(x, y, z)

FIGURE 5 F(x, y)=_y i+x j F (1, 0) F (0, 3) F (2, 2)

0 x y

2

_2 _2 2 Definition Let D be a set in R 2 (a plane region). A vector field on R 2 is a function F that assigns to each point sx, yd in D a two-dimensional vector Fsx, yd.

Definition Let E be a subset of R 3. A vector field on R 3 is a function F that assigns to each point sx, y, zd in E a three-dimensional vector Fsx, y, zd.

It appears from Figure 5 that each arrow is tangent to a circle with center the origin. To confirm this, we take the dot product of the position vector x −x i 1 y j with the vector Fsxd −Fsx, yd:

x Fsxd −sx i 1 y jd s2y i 1 x jd −2xy 1 yx −0

This shows that Fsx, yd is perpendicular to the position vector kx, yl and is therefore tangent to a circle with center the origin and radius |x| −sx 2 1 y 2 . Notice also that |Fsx, yd| −ss2yd2 1 x 2 −sx 2 1 y 2 −|x| so the magnitude of the vector Fsx, yd is equal to the radius of the circle. ■

Some graphing software is capable of plotting vector fields in two or three dimensions. The results give a better impression of the vector field than is possible by hand because a computer can plot a large number of representative vectors. Figure 6 shows a computer plot of the vector field in Example 1; Figures 7 and 8 show two other vector fields. Notice that the software scales the lengths of the vectors so they are not too long and yet are proportional to their true lengths.

5

_5 _5 5 6

_6 _6 6 5

_5 _5 5

FIGURE 6 F(x, y)=k_y, xl FIGURE 7 F(x, y)=ky, sin xl FIGURE 8 F(x, y)=kln(1+¥), ln(1+≈)l

EXAMPLE 2 Sketch the vector field on R 3 given by Fsx, y, zd −z k. SOLUTION A sketch is shown in Figure 9. Notice that all vectors are vertical and point upward above the xy-plane or downward below it. The magnitude increases with distance from the xy-plane.

y 0 z

x

 ■

We were able to draw the vector field in Example 2 by hand because of its particularly simple formula. Most three-dimensional vector fields, however, are virtually impossible FIGURE 9 Fsx, y, zd −z k

to sketch by hand and so we need to resort to computer software. Examples are shown in Figures 10, 11, and 12. Notice that the vector fields in Figures 10 and 11 have similar formulas, but all the vectors in Figure 11 point in the general direction of the negative y-axis because their y-components are all 22. If the vector field in Figure 12 represents a velocity field, then a particle would be swept upward and would spiral around the z-axis in the clockwise direction as viewed from above.

z 1 0 _1

y 1 _1 | 0 | 1 | x 0 _1

FIGURE 10 F(x, y, z)=y i+z j+x k z 1 0

y 1 0 | 1 | 0 | x

FIGURE 11 F(x, y, z)=y i-2 j+x k z 5

3

1

y 1 0 _1 x 1 0 _1

FIGURE 12 F(x, y, z)= i- j+ k y z x z z 4 _1 _1 _1

EXAMPLE 3 Imagine a fluid flowing steadily along a pipe and let Vsx, y, zd be the velocity vector at a point sx, y, zd. Then V assigns a vector to each point sx, y, zd in a certain domain E (the interior of the pipe) and so V is a vector field on R 3 called a velocity field. A possible velocity field is illustrated in Figure 13. The speed at any given point is indicated by the length of the arrow. Velocity fields also occur in other areas of physics. For instance, the vector field in Example 1 could be used as the velocity field describing the counterclockwise rotation of a wheel. We have seen other examples of velocity fields in Figures 1 and 2. ■

EXAMPLE 4 Newton’s Law of Gravitation states that the magnitude of the gravita­ tional force between two objects with masses m and M is

|F| −mMG r 2

where r is the distance between the objects and G is the gravitational constant. (This is an example of an inverse square law; see Section 1.2.) Let’s assume that the object with mass M is located at the origin in R 3. (For instance, M could be the mass of the earth and the origin would be at its center.) Let the position vector of the object with mass m be x −kx, y, zl. Then r −|x|, so r 2 −|x| 2. The gravitational force exerted on this second object acts toward the origin, and the unit vector in this direction is 2 x |x| Therefore the gravitational force acting on the object at x −kx, y, zl is

3 Fsxd −2 mMG |x| 3 x

[Physicists often use the notation r instead of x for the position vector, so you may see Formula 3 written in the form F −2smMGyr 3dr.] The function given by Equation 3 is z

y x 0

FIGURE 13 Velocity field in fluid flow

an example of a vector field, called the gravitational field, because it associates a vector [the force Fsxd] with every point x in space. Formula 3 is a compact way of writing the gravitational field, but we can also write it in terms of its component functions by using the facts that x −x i 1 y j 1 z k and |x| −sx 2 1 y 2 1 z 2 : Fsx, y, zd − 2mMGx sx 2 1 y 2 1 z2d3y2 i 1 2mMGy sx 2 1 y 2 1 z2d3y2 j 1 2mMGz sx 2 1 y 2 1 z2d3y2 k The gravitational field F is pictured in Figure 14.

y z

x

 ■

EXAMPLE 5 Suppose an electric charge Q is located at the origin. According to Coulomb’s Law, the electric force Fsxd exerted by this charge on a charge q located at a point sx, y, zd with position vector x −kx, y, zl is

4 Fsxd −« q Q |x| 3 x

where « is a constant (that depends on the units used). For like charges, we have qQ . 0 and the force is repulsive; for unlike charges, we have qQ , 0 and the force is attractive. Notice the similarity between Formulas 3 and 4. Both vector fields are examples of force fields. Instead of considering the electric force F, physicists often consider the force per unit charge: Esxd −1 q Fsxd −«Q |x| 3 x

Then E is a vector field on R 3 called the electric field of Q. ■

■ Gradient Fields If f is a scalar function of two variables, recall from Section 14.6 that its gradient =f (or grad f) is defined by =fsx, yd −fxsx, yd i 1 fysx, yd j Therefore =f is really a vector field on R 2 and is called a gradient vector field. Likewise, if f is a scalar function of three variables, its gradient is a vector field on R 3 given by =fsx, y, zd −fxsx, y, zd i 1 fysx, y, zd j 1 fzsx, y, zd k FIGURE 14 Gravitational force field

EXAMPLE 6 Find the gradient vector field of fsx, yd −x 2y 2 y 3. Plot the gradient vector field together with a contour map of f. How are they related?

SOLUTION The gradient vector field is given by

=fsx, yd −−f −x i 1 −f −y j −2xy i 1 sx 2 2 3y 2d j

Figure 15 shows a contour map of f with the gradient vector field. Notice that the gradient vectors are perpendicular to the level curves, as we would expect from Section 14.6. Notice also that the gradient vectors are long where the level curves are close to each other and short where the curves are farther apart. That’s because the length of the gradient vector is the value of the directional derivative of f and closely spaced level curves indicate a steep graph. ■

A vector field F is called a conservative vector field if it is the gradient of some sca­ lar function, that is, if there exists a function f such that F −=f. In this situation f is called a potential function for F. Not all vector fields are conservative, but such fields do arise frequently in physics. For example, the gravitational field F in Example 4 is conservative because if we define

fsx, y, zd − mMG sx 2 1 y 2 1 z 2 then

=fsx, y, zd −−f | −x i 1 −f | −y j 1 −f −z k

− 2mMGx sx 2 1 y 2 1 z 2d3y2 i 1 2mMGy sx 2 1 y 2 1 z 2d3y2 j 1 2mMGz sx 2 1 y 2 1 z 2d3y2 k −Fsx, y, zd

In Sections 16.3 and 16.5 we will learn how to tell whether or not a given vector field is conservative. 4

_4 _4 4

FIGURE 15

16.1 Exercises 1–12 Sketch the vector field F by drawing a diagram like Fig­ure 5 or Figure 9. 1. Fsx, yd −i 1 1 2 j

2. Fsx, yd −2 i 2 j

3. Fsx, yd −i 1 1 2 y j

4. Fsx, yd −x i 1 1 2 y j

5. Fsx, yd −21 2 i 1 sy 2 xd j

6. Fsx, yd −y i 1 sx 1 yd j 7. Fsx, yd −y i 1 x j sx 2 1 y 2 8. Fsx, yd −y i 2 x j sx 2 1 y 2 9. Fsx, y, zd −i

10. Fsx, y, zd −z i

11. Fsx, y, zd −2y i

12. Fsx, y, zd −i 1 k

13–18 Match the vector fields F with the plots labeled I–VI. Give reasons for your choices. 13. Fsx, yd −kx, 2yl

14. Fsx, yd −ky, x 2 yl

15. Fsx, yd −ky, y 1 2l

16. Fsx, yd −k y, 2xl

17. Fsx, yd −ksin y, cos xl

18. Fsx, yd −kcossx 1 yd, xl

3

_3 _3 3 3

_3 _3 3

3

_3 _3 3 I II

III

3

_3 _3 3 3

_3 _3 3 V VI 3

_3 _3 3 IV

19–22 Match the vector fields F on R3 with the plots labeled I–IV. Give reasons for your choices. 19. Fsx, y, zd −i 1 2 j 1 3 k

20. Fsx, y, zd −i 1 2 j 1 z k

21. Fsx, y, zd −x i 1 y j 1 3 k 22. Fsx, y, zd −x i 1 y j 1 z k

z 1 0 _1

y 1 _1 | 0 | x 1 0 _1

z 1 0 _1

y 1 _1 | 0 | x 1 0 _1 0 y 1 _1 x 1 0 _1 z 1 0 _1

z 1 0 _1

y 1 0 _1 1 0 _1 x I II

III IV

23. Use graphing software to plot the vector field Fsx, yd −sy 2 2 2xyd i 1 s3xy 2 6x 2d j Explain the appearance by finding the set of points sx, yd such that Fsx, yd −0. 24. Let Fsxd −sr 2 2 2rdx, where x −kx, yl and r −| x|. Use graphing software to plot this vector field in various domains until you can see what is happening. Describe the appearance of the plot and explain it by finding the points where Fsxd −0.

25–28 Find the gradient vector field =f of f. 25. f sx, yd −y sinsxyd

26. f ss, td −s2s 1 3t 27. f sx, y, zd −sx 2 1 y 2 1 z 2 28. f sx, y, zd −x 2ye yyz

29–30 Find the gradient vector field =f of f and sketch it. 29. f sx, yd −1 2sx 2 yd2 30. f sx, yd −1 2sx 2 2 y 2d

31–34 Match the functions f with the plots of their gradient vector fields labeled I–IV. Give reasons for your choices. 31. f sx, yd −x 2 1 y 2 32. f sx, yd −xsx 1 yd ;

;
