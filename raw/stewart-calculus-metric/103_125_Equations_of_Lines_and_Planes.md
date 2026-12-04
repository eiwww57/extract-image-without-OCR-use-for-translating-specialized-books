# 12.5 Equations of Lines and Planes

Equations of Lines and Planes ■ Lines A line in the xy-plane is determined when a point on the line and the direction of the line (its slope or angle of inclination) are given. The equation of the line can then be written using the point-slope form. Likewise, a line L in three-dimensional space is determined when we know a point P0sx0, y0, z0d on L and a direction for L, which is conveniently described by a vector v parallel to the line. Let Psx, y, zd be an arbi­trary point on L and let r0 and r be the position vectors of P0 and P (that is, they have representations OP¸ A and OP l). If a is the vector with representation P¸P A, as in Figure 1, then the Triangle Law for vector addition gives r −r0 1 a.

x O z

y a

v r r¸ L P(x, y, z) P¸(x¸, y¸, z¸) 12.5

FIGURE 1 A tetrahedron is a solid with four vertices, P, Q, R, and S, and four triangular faces, as shown in the figure.

1. Let v1, v2, v3, and v4 be vectors with lengths equal to the areas of the faces opposite the vertices P, Q, R, and S, respectively, and directions perpendicular to the respective faces and pointing outward. Show that

v1 1 v2 1 v3 1 v4 −0

2. The volume V of a tetrahedron is one-third the distance from a vertex to the opposite face, times the area of that face. (a) Find a formula for the volume of a tetrahedron in terms of the coordinates of its vertices P, Q, R, and S. (b) ­Find the volume of the tetrahedron whose vertices are Ps1, 1, 1d, Qs1, 2, 3d, Rs1, 1, 2d, and Ss3, 21, 2d.

3. Suppose the tetrahedron in the figure has a trirectangular vertex S. (This means that the three angles at S are all right angles.) Let A, B, and C be the areas of the three faces that meet at S, and let D be the area of the opposite face PQR. Using the result of Problem 1, or otherwise, show that

D 2 −A2 1 B 2 1 C 2

(This is a three-dimensional version of the Pythagorean Theorem.) P

R Q S DISCOVERY PROJECT THE GEOMETRY OF A TETRAHEDRON

Since a and v are parallel vectors, there is a scalar t such that a −tv. Thus

1 r −r0 1 tv

which is a vector equation of L. Each value of the parameter t gives the position vector r of a point on L. In other words, as t varies, the line is traced out by the tip of the vector r. As Figure 2 indicates, positive values of t correspond to points on L that lie on one side of P0, whereas negative values of t correspond to points that lie on the other side of P0. If the vector v that gives the direction of the line L is written in component form as v −ka, b, c l, then we have tv −kta, tb, tcl . We can also write r −k x, y, z l and r0 −k x0, y0, z0 l , so the vector equation (1) becomes k x, y, z l −k x0 1 ta, y0 1 tb, z0 1 tc l Two vectors are equal if and only if corresponding components are equal. Therefore we have the three scalar equations:

x −x0 1 at y −y0 1 bt z −z0 1 ct where t [ R. These equations are called parametric equations of the line L through the point P0sx0, y0, z0d and parallel to the vector v −ka, b, cl. Each value of the parameter t gives a point sx, y, zd on L.

2 Parametric equations for a line through the point sx0, y0, z0d and parallel to the direction vector ka, b, cl are x −x0 1 at y −y0 1 bt z −z0 1 ct

EXAMPLE 1 (a) Find a vector equation and parametric equations for the line that passes through the point s5, 1, 3d and is parallel to the vector i 1 4j 2 2k. (b) Find two other points on the line.

SOLUTION (a) Here r0 −k5, 1, 3 l −5i 1 j 1 3k and v −i 1 4j 2 2k, so the vector equa- ­tion (1) becomes r −s5i 1 j 1 3kd 1 tsi 1 4j 2 2kd or r −s5 1 td i 1 s1 1 4td j 1 s3 2 2td k Parametric equations are

x −5 1 t y −1 1 4t z −3 2 2t (b) Choosing the parameter value t −1 gives x −6, y −5, and z −1, so s6, 5, 1d is a point on the line. Similarly, t −21 gives the point s4, 23, 5d. ■

The vector equation and parametric equations of a line are not unique. If we change the point or the parameter or choose a different parallel vector, then the equations change. For instance, if, instead of s5, 1, 3d, we choose the point s6, 5, 1d in Example 1, then the parametric equations of the line become

x −6 1 t y −5 1 4t z −1 2 2t x z

y r¸ L t=0 t>0 t<0 P¸

FIGURE 2

Figure 3 shows the line L in Exam­ple 1 and its relation to the given point and to the vector that gives its direction.

(5, 1, 3) r¸

v=i+4j-2k x z

y L

FIGURE 3

Or, if we stay with the point s5, 1, 3d but choose the parallel vector 2i 1 8j 2 4k, we arrive at the equations

x −5 1 2t y −1 1 8t z −3 2 4t

In general, if a vector v −ka, b, c l is used to describe the direction of a line L , then the numbers a, b, and c are called direction numbers of L. Since any vector parallel to v could also be used, we see that any three numbers proportional to a, b, and c could also be used as a set of direction numbers for L. Another way of describing a line L is to eliminate the parameter t from Equations 2. If none of a, b, or c is 0, we can solve each of these equations for t:

t −x 2 x0 | a t −y 2 y0 | b t −z 2 z0 c

Equating the results, we obtain

3 x 2 x0 a −y 2 y0 b −z 2 z0 c

These equations are called symmetric equations of L. Notice that the numbers a, b, and c that appear in the denominators of Equations 3 are direction numbers of L, that is, com­ ponents of a vector parallel to L. If one of a, b, or c is 0, we can still eliminate t. For instance, if a −0, we could write the equations of L as

x −x0 y 2 y0 b −z 2 z0 c

This means that L lies in the vertical plane x −x0.

EXAMPLE 2 (a) Find parametric equations and symmetric equations of the line that passes through the points As2, 4, 23d and Bs3, 21, 1d. (b) At what point does this line intersect the xy-plane?

SOLUTION (a) We are not explicitly given a vector parallel to the line, but we observe that the vector v with representation AB l is parallel to the line and

v −k3 2 2, 21 2 4, 1 2 s23d l −k1, 25, 4 l

Thus direction numbers are a −1, b −25, and c −4. Taking the point s2, 4, 23d as P0, we see that parametric equations (2) are

x −2 1 t y −4 2 5t z −23 1 4t

and symmetric equations (3) are

x 2 2 1 −y 2 4 25 −z 1 3 4

(b) The line intersects the xy-plane when z −0. From the parametric equations we have z −23 1 4t −0, which gives t −3 4. Using this value of t, we get x −2 1 3 4 −11 4 and y −4 2 5( 3 4) −1 4. Thus the line intersects the xy-plane at the point ( 11 4 , 1 4, 0) . Figure 4 shows the line L in Example 2 and the point P where it intersects the xy-plane.

x z

y L

A P B 2 4 1 1 _1

FIGURE 4

Alternatively, we can put z −0 in the symmetric equations and obtain x 2 2 1 −y 2 4 25 −3 4 which again gives x −11 | 4 and y −1 | 4 . ■

In general, the procedure of Example 2 shows that direction numbers of the line L through the points P0sx0, y0, z0d and P1sx1, y1, z1d are x1 2 x0, y1 2 y0, and z1 2 z0 and so symmet­ric equations of L are

x 2 x0 x1 2 x0 −y 2 y0 y1 2 y0 −z 2 z0 z1 2 z0 Often, we need a description, not of an entire line, but of just a line segment. How, for instance, could we describe the line segment AB in Example 2? If we put t −0 in the parametric equations in Example 2(a), we get the point s2, 4, 23d and if we put t −1 we get s3, 21, 1d. So the line segment AB is described by the parametric equations x −2 1 t y −4 2 5t z −23 1 4t 0 < t < 1 or by the corresponding vector equation rstd −k2 1 t, 4 2 5t, 23 1 4tl 0 < t < 1 In general, we know from Equation 1 that the vector equation of a line through the (tip of the) vector r0 in the direction of a vector v is r −r0 1 tv. If the line also passes through (the tip of) r1, then we can take v −r1 2 r0 and so its vector equation is r −r0 1 tsr1 2 r0d −s1 2 tdr0 1 tr1 The line segment from r0 to r1 is given by the parameter interval 0 < t < 1.

4 The line segment from r0 to r1 is given by the vector equation rstd −s1 2 tdr0 1 t r1 0 < t < 1

EXAMPLE 3 Show that the lines L1 and L 2 with parametric equations L1: x −1 1 t | y −22 1 3t | z −4 2 t L2: x −2s | y −3 1 s | z −23 1 4s are skew lines; that is, they do not intersect and are not parallel (and therefore do not lie in the same plane).

SOLUTION The lines are not parallel because the corresponding direction vectors k1, 3, 21 l and k2, 1, 4 l are not parallel. (Their components are not proportional.) If L1 and L 2 had a point of intersection, there would be values of t and s such that

1 1 t −2s 22 1 3t −3 1 s 4 2 t −23 1 4s But if we solve the first two equations, we get t −11 5 and s −8 5, and these values don’t satisfy the third equation. Therefore there are no values of t and s that satisfy the three equations, so L1 and L 2 do not intersect. Thus L1 and L 2 are skew lines. ■ The lines L1 and L 2 in Example 3, shown in Figure 5, are skew lines.

x z

y L¡ L™ 5

_5 5 10 5

FIGURE 5

■ Planes Although a line in space is determined by a point and a direction, a plane in space is more difficult to describe. A single vector parallel to a plane is not enough to convey the “direction” of the plane, but a vector perpendicular to the plane does completely specify its direction. Thus a plane in space is determined by a point P0sx0, y0, z0d in the plane and a vector n that is orthogonal to the plane. This orthogonal vector n is called a normal vector. Let Psx, y, zd be an arbitrary point in the plane, and let r0 and r be the position vectors of P0 and P. Then the vector r 2 r0 is represented by P¸P A. (See Figure 6.) The normal vector n is orthogonal to every vector in the given plane. In particular, n is orthogonal to r 2 r0 and so we have

5 n sr 2 r0d −0

which can be rewritten as

6 n r −n r0

Either Equation 5 or Equation 6 is called a vector equation of the plane. To obtain a scalar equation for the plane, we write n −ka, b, c l, r −k x, y, z l, and r0 −kx0, y0, z0 l . Then the vector equation (5) becomes ka, b, c l kx 2 x0, y 2 y0, z 2 z0 l −0 Expanding the left side of this equation gives the following.

7 A scalar equation of the plane through point P0sx0, y0, z0d with normal vector n −ka, b, c l is asx 2 x0d 1 bsy 2 y0d 1 csz 2 z0d −0

EXAMPLE 4 Find an equation of the plane through the point s2, 4, 21d with normal vector n −k2, 3, 4 l . Find the intercepts and sketch the plane. SOLUTION Putting a −2, b −3, c −4, x0 −2, y0 −4, and z0 −21 in Equation 7, we see that an equation of the plane is 2sx 2 2d 1 3sy 2 4d 1 4sz 1 1d −0 or 2x 1 3y 1 4z −12 To find the x-intercept we set y −z −0 in this equation and obtain x −6. Similarly, the y-intercept is 4 and the z-intercept is 3. This enables us to sketch the portion of the plane that lies in the first octant (see Figure 7). ■

By collecting terms in Equation 7 as we did in Example 4, we can rewrite the equation of a plane as

8 ax 1 by 1 cz 1 d −0

where d −2sax0 1 by0 1 cz0d. Equation 8 is called a linear equation in x, y, and z. Conversely, it can be shown that if a, b, and c are not all 0, then the linear equation (8) represents a plane with normal vector ka, b, c l . (See Exercise 83.) 0 n

r r¸ r-r¸

P¸(x¸, y¸, z¸) P(x, y, z)

y z

x

FIGURE 6

x z

y (0, 0, 3)

(0, 4, 0) (6, 0, 0)

FIGURE 7

EXAMPLE 5 Find an equation of the plane that passes through the points Ps1, 3, 2d, Qs3, 21, 6d, and Rs5, 2, 0d. SOLUTION The vectors a and b corresponding to PQ l and PR l are a −k 2, 24, 4 l b −k4, 21, 22 l Since both a and b lie in the plane, their cross product a 3 b is orthogonal to the plane and can be taken as the normal vector. Thus n −a 3 b −Z i 2 4 j 24 21 k 4 22 Z −12i 1 20j 1 14 k With the point Ps1, 3, 2d and the normal vector n, an equation of the plane is 12sx 2 1d 1 20sy 2 3d 1 14sz 2 2d −0

or | 6x 1 10y 1 7z −50 | ■

EXAMPLE 6 Find the point at which the line with parametric equations x −2 1 3t, y −24t, z −5 1 t intersects the plane 4x 1 5y 2 2z −18. SOLUTION We substitute the expressions for x, y, and z from the parametric equations into the equation of the plane: 4s2 1 3td 1 5s24td 2 2s5 1 td −18 This simplifies to 210t −20, so t −22. Therefore the point of intersection occurs when the parameter value is t −22. Then x −2 1 3s22d −24, y −24s22d −8, z −5 2 2 −3 and so the point of intersection is s24, 8, 3d. ■

Two planes are parallel if their normal vectors are parallel. For instance, the planes x 1 2y 2 3z −4 and 2x 1 4y 2 6z −3 are parallel because their normal vectors are n1 −k1, 2, 23 l and n2 −k2, 4, 26 l and n2 −2n1. If two planes are not parallel, then they intersect in a straight line and the angle between the two planes is defined as the acute angle between their normal vectors (see angle in Figure 9).

EXAMPLE 7 (a) Find the angle between the planes x 1 y 1 z −1 and x 2 2y 1 3z −1. (b) Find symmetric equations for the line of intersection L of these two planes.

SOLUTION (a) The normal vectors of these planes are n1 −k1, 1, 1 l n2 −k1, 22, 3 l and so, if is the angle between the planes, Corollary 12.3.6 gives

cos − n1 n2 | n1|| n2 | − 1s1d 1 1s22d 1 1s3d s1 1 1 1 1 s1 1 4 1 9 − 2 s42 −cos21S 2 s42 D < 72° (b) We first need to find a point on L. For instance, we can find the point where the line intersects the xy-plane by setting z −0 in the equations of both planes. This gives the Figure 8 shows the portion of the plane in Example 5 that is enclosed by triangle PQR.

x z

y

R(5, 2, 0) P(1, 3, 2) Q(3, _1, 6)

FIGURE 8

¨ n¡ n™

¨

FIGURE 9

Figure 10 shows the planes in Example 7 and their line of intersection L. x-2y+3z=1 x+y+z=1

L

z

y x 6 4 2 0 _2 _4

0 2 _2 0 2 _2

FIGURE 10

equations x 1 y −1 and x 2 2y −1, whose solution is x −1, y −0. So the point s1, 0, 0d lies on L. Now we observe that, since L lies in both planes, it is perpendicular to both of the normal vectors. Thus a vector v parallel to L is given by the cross product v −n1 3 n2 −Z i 1 1 j 1 22 k 1 3 Z −5i 2 2j 2 3k and so the symmetric equations of L can be written as

x 2 1 5 − y 22 − z 23 ■

NOTE Since a linear equation in x, y, and z represents a plane and two nonparallel planes intersect in a line, it follows that two linear equations can represent a line. The points sx, y, zd that satisfy both a1x 1 b1y 1 c1z 1 d1 −0 and a2x 1 b2y 1 c2z 1 d2 −0 lie on both of these planes, and so the pair of linear equations represents the line of intersection of the planes (if they are not parallel). For instance, in Example 7 the line L was given as the line of intersection of the planes x 1 y 1 z −1 and x 2 2y 1 3z −1. The symmetric equations that we found for L could be written as

x 2 1 5 − y 22 and y 22 − z 23

which is again a pair of linear equations. They exhibit L as the line of intersection of the planes sx 2 1dy5 −yys22d and yys22d −zys23d. (See Figure 11.) In general, when we write the equations of a line in the symmetric form

x 2 x0 a −y 2 y0 b −z 2 z0 c

we can regard the line as the line of intersection of the two planes

x 2 x0 a −y 2 y0 b and y 2 y0 b −z 2 z0 c ■ Distances In order to find a formula for the distance D from a point P1sx1, y1, z1d to the plane ax 1 by 1 cz 1 d −0, we let P0sx0, y0, z0d be any point in the given plane and b be the vector corresponding to P¸P¡ A. Then b −k x1 2 x0, y1 2 y0, z1 2 z0l From Figure 12 you can see that the distance D from P1 to the plane is equal to the absolute value of the scalar projection of b onto the normal vector n −ka, b, c l . (See Section 12.3.) Thus D −|compn b| −|n b| |n| −|asx1 2 x0d 1 bsy1 2 y0d 1 csz1 2 z0d| sa2 1 b 2 1 c 2 −|sax1 1 by1 1 cz1d 2 sax0 1 by0 1 cz0d| sa 2 1 b 2 1 c 2 Another way to find the line of intersection is to solve the equations of the planes for two of the variables in terms of the third, which can be taken as the parameter.

y 2 z 3 = x-1 5 y _2 =

z

0 y x 2

0

0 1

_2 _1

_1 1 | 2 | 1 _1 _2 L

FIGURE 11

Figure 11 shows how the line L in Example 7 can also be regarded as the line of intersection of planes derived from its symmetric equations.

D n ¨

b

P¸ P¡

FIGURE 12

Since P0 lies in the plane, its coordinates satisfy the equation of the plane and so we have ax0 1 by0 1 cz0 1 d −0. Thus we have the following formula.

9 The distance D from the point P1sx1, y1, z1d to the plane ax 1 by 1 cz 1 d −0 is D −|ax1 1 by1 1 cz1 1 d| sa 2 1 b 2 1 c 2

EXAMPLE 8 Find the distance between the parallel planes 10x 1 2y 2 2z −5 and 5x 1 y 2 z −1. SOLUTION First we note that the planes are parallel because their normal vectors k10, 2, 22 l and k5, 1, 21 l are parallel. To find the distance D between the planes, we choose any point on one plane and calculate its distance to the other plane. In par­ ticular, if we put y −z −0 in the equation of the first plane, we get 10x −5 and so ( 1 2, 0, 0) is a point in this plane. By Formula 9, the distance between ( 1 2, 0, 0) and the plane 5x 1 y 2 z 2 1 −0 is D −|5( 1 2) 1 1s0d 2 1s0d 2 1| s52 1 12 1 s21d2 − 3 2 3s3 −s3 6

So the distance between the planes is s3 y6. ■

EXAMPLE 9 In Example 3 we showed that the lines

L1: | x −1 1 t | y −22 1 3t | z −4 2 t

L2: | x −2s | y −3 1 s | z −23 1 4s

are skew. Find the distance between them.

SOLUTION Since the two lines L1 and L2 are skew, they can be viewed as lying on two parallel planes P1 and P2. The distance between L1 and L2 is the same as the distance between P1 and P2, which can be computed as in Example 8. The common normal vector to both planes must be orthogonal to both v1 −k1, 3, 21 l (the direction of L1) and v2 −k2, 1, 4 l (the direction of L2). So a normal vector is n −v1 3 v2 −Z i 1 2 j 3 1 k 21 4 Z −13i 2 6j 2 5k If we put s −0 in the equations of L2, we get the point s0, 3, 23d on L2 and so an equation for P2 is

13sx 2 0d 2 6sy 2 3d 2 5sz 1 3d −0 or 13x 2 6y 2 5z 1 3 −0 If we now set t −0 in the equations for L1, we get the point s1, 22, 4d on P1. So the distance between L1 and L2 is the same as the distance from s1, 22, 4d to 13x 2 6y 2 5z 1 3 −0. By Formula 9, this distance is D −|13s1d 2 6s22d 2 5s4d 1 3| s132 1 s26d2 1 s25d2 − 8 s230 < 0.53 ■ FIGURE 13 Skew lines, like those in Example 9, always lie on (nonidentical) parallel planes.

12.5 Exercises

1. Determine whether each statement is true or false in R3. (a) Two lines parallel to a third line are parallel. (b) Two lines perpendicular to a third line are parallel. (c) Two planes parallel to a third plane are parallel. (d) Two planes perpendicular to a third plane are parallel. (e) Two lines parallel to a plane are parallel. (f ) Two lines perpendicular to a plane are parallel. (g) Two planes parallel to a line are parallel. (h) Two planes perpendicular to a line are parallel. ( i ) Two planes either intersect or are parallel. ( j ) Two lines either intersect or are parallel. (k) A plane and a line either intersect or are parallel. 2–5 Find a vector equation and parametric equations for the line. 2. The line through the point s4, 2, 23d and parallel to the vector 2 i 2 j 1 6 k 3. The line through the point s21, 8, 7d and parallel to the vector k 1 | 2, 1 | 3, 1 | 4 l 4. The line through the point s6, 0, 22d and parallel to the line x −4 2 3t y −21 1 4t z −6 1 5t 5. The line through the point s5, 7, 1d and perpendicular to the plane 3x 2 2y 1 2z −8

6–12 Find parametric equations and symmetric equations for the line. 6. The line through the points s25, 2, 5d and s1, 6, 22d 7. The line through the origin and the point s8, 21, 3d 8. The line through the points s0.4, 20.2, 1.1d and s1.3, 0.8, 22.3d 9. The line through the points s12, 9, 213d and s27, 9, 11d 10. The line through s2, 1, 0d and perpendicular to both i 1 j and j 1 k 11. The line through s26, 2, 3d and parallel to the line 1 | 2x −1 | 3y −z 1 1

12. The line of intersection of the planes x 1 2y 1 3z −1 and x 2 y 1 z −1

13. Is the line through s24, 26, 1d and s22, 0, 23d parallel to the line through s10, 18, 4d and s5, 3, 14d? 14. Is the line through s22, 4, 0d and s1, 1, 1d perpendicular to the line through s2, 3, 4d and s3, 21, 28d? 15. (a) Find symmetric equations for the line that passes through the point s1, 25, 6d and is parallel to the vector k21, 2, 23 l. (b) Find the points in which the required line in part (a) intersects the coordinate planes. 16. (a) Find parametric equations for the line through s2, 4, 6d that is perpendicular to the plane x 2 y 1 3z −7. (b) In what points does this line intersect the coordinate planes? 17. Find a vector equation for the line segment from s6, 21, 9d to s7, 6, 0d. 18. Find parametric equations for the line segment from s22, 18, 31d to s11, 24, 48d. 19–22 Determine whether the lines L1 and L2 are parallel, skew, or intersecting. If they intersect, find the point of intersection. 19. L1: x −3 1 2t, y −4 2 t, z −1 1 3t L2: x −1 1 4s, y −3 2 2s, z −4 1 5s 20. L1: x −5 2 12t, y −3 1 9t, z −1 2 3t L2: x −3 1 8s, y −26s, z −7 1 2s 21. L1: x 2 2 1 −y 2 3 22 −z 2 1 23 L2: x 2 3 1 −y 1 4 3 −z 2 2 27 22. L1: x 1 −y 2 1 21 −z 2 2 3 L2: x 2 2 2 −y 2 3 22 −z 7

23–40 Find an equation of the plane. 23. The plane through the point s3, 2, 1d and with normal vector 5 i 1 4 j 1 6 k 24. The plane through the point s23, 4, 2d and with normal vector k 6, 1, 21 l 25. The plane through the point s5, 22, 4d and perpendicular to the vector 2 i 1 2 j 1 3 k 26. The plane through the origin and perpendicular to the line

x −1 2 8t y −21 2 7t z −4 1 2t 27. The plane through the point s1, 3, 21d and perpendicular to the line x 1 3 4 −2y −z 2 1 5

28. The plane through the point s9, 24, 25d and parallel to the plane z −2x 2 3y 29. The plane through the point s2.1, 1.7, 20.9d and parallel to the plane 2x 2 y 1 3z −1 30. The plane that contains the line x −1 1 t, y −2 2 t, z −4 2 3t and is parallel to the plane 5x 1 2y 1 z −1

54. x 2 y 1 3z −1, 3x 1 y 2 z −2 55. 2x 2 3y −z, 4x −3 1 6y 1 2z 56. 5x 1 2y 1 3z −2, y −4x 2 6z

57–58 (a) Find parametric equations for the line of intersection of the planes. (b) Find the angle, in degrees rounded to one decimal place, between the planes. 57. x 1 y 1 z −1, x 1 2y 1 2z −1 58. 3x 2 2y 1 z −1, 2x 1 y 2 3z −3

59–60 Find symmetric equations for the line of intersection of the planes. 59. 5x 2 2y 2 2z −1, 4x 1 y 1 z −6 60. z −2x 2 y 2 5, z −4x 1 3y 2 5

61. Find an equation for the plane consisting of all points that are equidistant from the points s1, 0, 22d and s3, 4, 0d. 62. Find an equation for the plane consisting of all points that are equidistant from the points s2, 5, 5d and s26, 3, 1d. 63. Find an equation of the plane with x-intercept a, y-intercept b, and z-intercept c. 64. (a) Find the point at which the given lines intersect: r −k1, 1, 0 l 1 tk1, 21, 2 l r −k2, 0, 2 l 1 sk21, 1, 0 l (b) Find an equation of the plane that contains these lines. 65. Find parametric equations for the line through the point s0, 1, 2d that is parallel to the plane x 1 y 1 z −2 and perpendicular to the line x −1 1 t, y −1 2 t, z −2t. 66. Find parametric equations for the line through the point s0, 1, 2d that is perpendicular to the line x −1 1 t, y −1 2 t, z −2t and intersects this line. 67. Which of the following four planes are parallel? Are any of them identical?

P1: 3x 1 6y 2 3z −6 P2: 4x 2 12y 1 8z −5 P3: 9y −1 1 3x 1 6z P4: z −x 1 2y 2 2 68. Which of the following four lines are parallel? Are any of them identical?

L1: x −1 1 6t, y −1 2 3t, z −12t 1 5 L2: x −1 1 2t, y −t, z −1 1 4t L3: 2x 2 2 −4 2 4y −z 1 1 L4: r −k3, 1, 5 l 1 tk4, 2, 8 l 31. The plane through the points s0, 1, 1d, s1, 0, 1d, and s1, 1, 0d 32. The plane through the origin and the points s3, 22, 1d and s1, 1, 1d 33. The plane through the points s2, 1, 2d, s3, 28, 6d, and s22, 23, 1d 34. The plane through the points s3, 0, 21d, s22, 22, 3d, and s7, 1, 24d 35. The plane that passes through the point s3, 5, 21d and contains the line x −4 2 t, y −2t 2 1, z −23t 36. The plane that passes through the point s6, 21, 3d and contains the line with symmetric equations xy3 −y 1 4 −zy2 37. The plane that passes through the point s3, 1, 4d and contains the line of intersection of the planes x 1 2y 1 3z −1 and 2x 2 y 1 z −23 38. The plane that passes through the points s0, 22, 5d and s21, 3, 1d and is perpendicular to the plane 2z −5x 1 4y 39. The plane that passes through the point s1, 5, 1d and is perpendicular to the planes 2x 1 y 2 2z −2 and x 1 3z −4 40. The plane that passes through the line of intersection of the planes x 2 z −1 and y 1 2z −3 and is perpendicular to the plane x 1 y 2 2z −1

41–44 Use intercepts to help sketch the plane. 41. 2x 1 5y 1 z −10 42. 3x 1 y 1 2z −6 43. 6x 2 3y 1 4z −6 44. 6x 1 5y 2 3z −15

45–47 Find the point at which the line intersects the given plane. 45. x −2 2 2t, y −3t, z −1 1 t; x 1 2y 2 z −7 46. x −t 2 1, y −1 1 2t, z −3 2 t; 3x 2 y 1 2z −5 47. 5x −yy2 −z 1 2; 10x 2 7y 1 3z 1 24 −0

48. Where does the line through s23, 1, 0d and s21, 5, 6d intersect the plane 2x 1 y 2 z −22? 49. Find direction numbers for the line of intersection of the planes x 1 y 1 z −1 and x 1 z −0. 50. Find the cosine of the angle between the planes x 1 y 1 z −0 and x 1 2y 1 3z −1. 51–56 Determine whether the planes are parallel, perpendicular, or neither. If neither, find the angle between them. (Use degrees and round to one decimal place.) 51. x 1 4y 2 3z −1, 23x 1 6y 1 7z −0 52. 9x 2 3y 1 6z −2, 2y −6x 1 4z 53. x 1 2y 2 z −2, 2x 2 2y 1 z −1

69–70 Use the formula in Exercise 12.4.45 to find the distance from the point to the given line. 69. s4, 1, 22d; x −1 1 t, y −3 2 2t, z −4 2 3t 70. s0, 1, 3d; x −2t, y −6 2 2t, z −3 1 t

71–72 Find the distance from the point to the given plane. 71. s1, 22, 4d, 3x 1 2y 1 6z −5 72. s26, 3, 5d, x 2 2y 2 4z −8

73–74 Find the distance between the given parallel planes. 73. 2x 2 3y 1 z −4, 4x 2 6y 1 2z −3 74. 6z −4y 2 2x, 9z −1 2 3x 1 6y

75. Distance between Parallel Planes Show that the distance between the parallel planes ax 1 by 1 cz 1 d1 −0 and ax 1 by 1 cz 1 d2 −0 is

D − | d1 2 d2| sa 2 1 b 2 1 c 2 76. Find equations of the planes that are parallel to the plane x 1 2y 2 2z −1 and two units away from it. 77. Show that the lines with symmetric equations x −y −z and x 1 1 −yy2 −zy3 are skew, and find the distance between these lines. 78. Find the distance between the skew lines with parametric equations x −1 1 t, y −1 1 6t, z −2t, and x −1 1 2s, y −5 1 15s, z −22 1 6s. 79. Let L1 be the line through the origin and the point s2, 0, 21d. Let L2 be the line through the points s1, 21, 1d and s4, 1, 3d. Find the distance between L1 and L2. 80. Let L1 be the line through the points s1, 2, 6d and s2, 4, 8d. Let L2 be the line of intersection of the planes P1 and P2, where P1 is the plane x 2 y 1 2z 1 1 −0 and P2 is the plane through the points s3, 2, 21d, s0, 0, 1d, and s1, 2, 1d. Calculate the distance between L1 and L2. 81. Two tanks are participating in a battle simulation. Tank A is at point s325, 810, 561d and tank B is positioned at point s765, 675, 599d. (a) Find parametric equations for the line of sight between the tanks. (b) If we divide the line of sight into 5 equal segments, the elevations of the terrain at the four intermediate points from tank A to tank B are 549, 566, 586, and 589. Can the tanks see each other?

82. Give a geometric description of each family of planes. (a) x 1 y 1 z −c (b) x 1 y 1 cz −1 (c) y cos 1 z sin −1 83. If a, b, and c are not all 0, show that the equation ax 1 by 1 cz 1 d −0 represents a plane and ka, b, c l is a normal vector to the plane. Hint: Suppose a ± 0 and rewrite the equation in the form aSx 1 d aD 1 bsy 2 0d 1 csz 2 0d −0

Computer graphics programmers face the same challenge as the great painters of the past: how to represent a three-dimensional scene as a flat image on a two-dimensional plane (a screen or a canvas). To create the illusion of perspective, in which closer objects appear larger than those farther away, three-dimensional objects in the computer’s memory are projected onto a rectangular screen window from a viewpoint where the eye, or camera, is located. The viewing volume––the portion of space that will be visible––is the region contained by the four planes that pass through the viewpoint and an edge of the screen window. If objects in the scene extend beyond these four planes, they must be truncated before pixel data are sent to the screen. These planes are therefore called clipping planes. 1. Suppose the screen is represented by a rectangle in the yz-plane with vertices s0, 6400, 0d and s0, 6400, 600d, and the camera is placed at s1000, 0, 0d. A line L in the scene passes through the points s230, 2285, 102d and s860, 105, 264d. At what points should L be clipped by the clipping planes? DISCOVERY PROJECT PUTTING 3D IN PERSPECTIVE
