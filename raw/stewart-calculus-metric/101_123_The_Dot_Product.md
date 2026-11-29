# 12.3 The Dot Product

SECTION 12.3 The Dot Product The Dot Product So far we have seen how to add two vectors and how to multiply a vector by a scalar. The question arises: is it possible to multiply two vectors so that their product is a useful quantity? One such product is the dot product, which we now define. Another is the cross product, which is discussed in the next section. ■ The Dot Product of Two Vectors To find the dot product of vectors a and b we multiply corresponding components and add.

The dot product of two vectors is a real number, not a vector. For this reason, the dot product is sometimes called the scalar product (or inner product). Although Definition 1 is given for three-dimensional vectors, the dot product of two-dimensional vectors is defined in a similar fashion: ka1, a2l kb1, b2l −a1b1 1 a2b2 EXAMPLE 1 k2, 4l k3, 21l −2s3d 1 4s21d −2 k21, 7, 4l k6, 2, 21 2l −s21ds6d 1 7s2d 1 4(21 2) −6

si 1 2j 2 3kd s2j 2 kd −1s0d 1 2s2d 1 s23ds21d −7 ■ 12.3

2. By interpreting dyydx as the slope of a tangent at sx, yd, show that dy dx −ssxd a where a −| T0|yst d, a constant. 3. Differentiate both sides of the differential equation in Problem 2 and use Equation 8.1.6 to obtain the second-order differential equation d 2y dx 2 −1 aÎ1 1S dy

with initial conditions ys0d −0 (the curve passes through the origin) and y9s0d −0 (the tangent at the origin is horizontal). Solve this equation by first substituting z −dyydx and then solving the resulting first-order differential equation. Conclude that the equation of the curve is y −a cosh x a 2 a 4. Graph y −a coshsxyad 2 a for a −1 2, a −1, and a −3. How does the value of a affect the shape of the curve? ; Definition of the Dot Product If a −ka1, a2, a3l and b −kb1, b2, b3l, thenthe dot product of a and b is the number a b given by a b −a1b1 1 a2b2 1 a3b3

# CHAPTER 12    Vectors and the Geometry of Space

The dot product obeys many of the laws that hold for ordinary products of real numbers. These are stated in the following theorem. 2 Properties of the Dot Product If a, b, and c are vectors in V3 and c is a scalar, then 1. a a −|a| 2. a b −b a 3. a sb 1 cd −a b 1 a c 4. scad b −csa bd −a scbd 5. 0 a −0 PROOF These properties are easily proved using Definition 1. For instance, here are the proofs of Properties 1 and 3: 1. a a −a 2 1 1 a 2 2 1 a 2 3 −|a| 3. a sb 1 cd −ka1, a2, a3l kb1 1 c1, b2 1 c2, b3 1 c3l

−a1sb1 1 c1d 1 a2sb2 1 c2d 1 a3sb3 1 c3d

−a1b1 1 a1c1 1 a2b2 1 a2c2 1 a3b3 1 a3c3

−sa1b1 1 a2b2 1 a3b3d 1 sa1c1 1 a2c2 1 a3c3d

−a b 1 a c The proofs of the remaining properties are left as exercises. ■ The dot product a b can be given a geometric interpretation in terms of the angle between a and b, which is defined to be the angle between the representations of a and b that start at the origin, where 0 < < . In other words, is the angle between the line segments OA l and OB l in Figure 1. Note that if a and b are parallel vectors, then −0 or − . The formula in the following theorem is used by physicists as the definition of the dot product. 3 Theorem If is the angle between the vectors a and b, then a b −|a||b| cos PROOF If we apply the Law of Cosines to triangle OAB in Figure 1, we get |AB| 2 −|OA| 2 1 |OB| 2 2 2|OA||OB| cos (Observe that the Law of Cosines still applies in the limiting cases when −0 or , or a −0 or b −0.) But |OA| −|a|, |OB| −|b|, and |AB| −|a 2 b|, so Equation 4 becomes |a 2 b| 2 −|a| 2 1 |b| 2 2 2|a||b| cos Using Properties 1, 2, and 3 of the dot product, we can rewrite the left side of this equation as follows: |a 2 b| 2 −sa 2 bd sa 2 bd −a a 2 a b 2 b a 1 b b −|a| 2 2 2a b 1 |b| z y a ¨ b a-b B O A FIGURE 1 The Law of Cosines is reviewed in Appendix D.

SECTION 12.3 The Dot Product Therefore Equation 5 gives |a| 2 2 2a b 1 |b| 2 −|a| 2 1 |b| 2 2 2|a||b| cos Thus 22a b −22|a||b| cos or a b −|a||b| cos  ■ EXAMPLE 2 If the vectors a and b have lengths 4 and 6, and the angle between them is y3, find a b. SOLUTION Using Theorem 3, we have

a b −|a||b| coss y3d −4 6 1 2 −12 ■ The formula in Theorem 3 also enables us to find the angle between two vectors. 6 Corollary If is the angle between the nonzero vectors a and b, then cos − a b |a||b| EXAMPLE 3 Find the angle between the vectors a −k2, 2, 21l and b −k5, 23, 2l. SOLUTION Since |a| −s2 2 1 2 2 1 s21d2 −3 and |b| −s5 2 1 s23d2 1 2 2 −s38 and since a b −2s5d 1 2s23d 1 s21ds2d −2 we have, from Corollary 6, cos − a b |a||b| − 3s38

So the angle between a and b is

−cos21S 3s38 D < 1.46 sor 84°d ■ Two nonzero vectors a and b are called perpendicular or orthogonal if the angle between them is − y2. Then Theorem 3 gives a b −|a||b| coss y2d −0 and conversely if a b −0, then cos −0, so − y2. The zero vector 0 is considered to be perpendicular to all vectors. Therefore we have the following method for determining whether two vectors are orthogonal. Two vectors a and b are orthogonal if and only if a b −0.

# CHAPTER 12    Vectors and the Geometry of Space

EXAMPLE 4 Show that 2i 1 2j 2 k is perpendicular to 5i 2 4j 1 2k. SOLUTION Since s2i 1 2j 2 kd s5i 2 4j 1 2kd −2s5d 1 2s24d 1 s21ds2d −0 these vectors are perpendicular by (7). ■ Because cos . 0 if 0 < , y2 and cos , 0 if y2 , < , we see that a b is positive for , y2 and negative for . y2. We can think of a b as mea­ suring the extent to which a and b point in the same direction. The dot product a b is positive if a and b point in the same general direction, 0 if they are perpendicular, and negative if they point in generally opposite directions (see Figure 2). In the extreme case where a and b point in exactly the same direction, we have −0, so cos −1 and a b −|a||b| If a and b point in exactly opposite directions, then we have − and so cos −21 and a b −2|a||b|. ■ Direction Angles and Direction Cosines The direction angles of a nonzero vector a are the angles , , and  (in the interval f0, gd that a makes with the positive x-, y-, and z-axes, respectively (see Figure 3). The cosines of these direction angles, cos , cos , and cos , are called the direction cosines of the vector a. Using Corollary 6 with b replaced by i, we obtain cos − a i |a||i| −a1 |a| (This can also be seen directly from Figure 3.) Similarly, we also have cos  −a2 |a| cos  −a3 |a| By squaring the expressions in Equations 8 and 9 and adding, we see that cos2 1 cos2 1 cos2 −1 We can also use Equations 8 and 9 to write a −k a1, a2, a3 l −k|a| cos , |a| cos , |a| cos l −|a|kcos , cos , cos l Therefore | a | a −k cos , cos , cos  l which says that the direction cosines of a are the components of the unit vector in the direction of a. EXAMPLE 5 Find the direction angles of the vector a −k 1, 2, 3 l. SOLUTION Since |a| −s1 2 1 2 2 1 3 2 −s14 , Equations 8 and 9 give cos − s14 cos  − s14 cos  − s14 a b a · b>0 ¨ a b a · b=0 a b a · b<0 ¨ ¨ acute ¨ obtuse ¨=π/2 FIGURE 2 y z a¡ a å ∫ ç FIGURE 3

SECTION 12.3 The Dot Product and so

−cos21S s14 D < 74°  −cos21S s14 D < 58°  −cos21S s14 D < 37°

■ ■ Projections Figure 4 shows representations PQ l and PR l of two vectors a and b with the same initial point P. If S is the foot of the perpendicular from R to the line containing PQ l, then the vector with representation PS l is called the vector projection of b onto a and is denoted by proja b. (You can think of it as a shadow of b.) The scalar projection of b onto a (also called the component of b along a) is defined to be the signed magnitude of the vector projection, which is the number |b| cos , where is the angle between a and b. (See Figure 5.) This is denoted by compa b. Observe that it is negative if y2 , < . The equation a b −| a || b | cos −| a |(| b | cos ) shows that the dot product of a and b can be interpreted as the length of a times the scalar projection of b onto a. Since |b| cos −a b |a| − a |a| b the component of b along a can be computed by taking the dot product of b with the unit vector in the direction of a. We summarize these ideas as follows. Scalar projection of b onto a: compa b −a b |a| Vector projection of b onto a: proja b −S a b |a| D a |a| −a b |a| 2 a Notice that the vector projection is the scalar projection times the unit vector in the direction of a. EXAMPLE 6 Find the scalar projection and vector projection of b −k 1, 1, 2 l onto a −k 22, 3, 1 l. SOLUTION Since |a| −ss22d2 1 3 2 1 12 −s14 , the scalar projection of b onto a is compa b −a b |a| −s22ds1d 1 3s1d 1 1s2d s14 − s14 The vector projection is this scalar projection times the unit vector in the direction of a:

proja b − s14 a |a| −3 14 a −K2 3 7 , 9 14 , 3 14L ■ Q R P S b a proja b R S P Q a proja b b FIGURE 4 Vector projections b cos ¨= b a R S Q ¨ P compa b FIGURE 5 Scalar projection

# CHAPTER 12    Vectors and the Geometry of Space

■ Application: Work One use of projections occurs in physics in calculating work. In Section 6.4 we defined the work done by a constant force F in moving an object through a distance d as W −Fd, but this applies only when the force is directed along the line of motion of the object. Suppose, however, that the constant force is a vector F −PR l pointing in some other direction, as illustrated in Figure 6. If the force moves the object from P to Q, then the displacement vector is D −PQ l. The work done by this force is defined to be the product of the component of the force along D and the distance moved: W −(|F| cos )|D| But then, from Theorem 3, we have W −|F||D| cos −F D Thus the work done by a constant force F is the dot product F D, where D is the dis­ placement vector. EXAMPLE 7 A wagon is pulled a distance of 100 m along a horizontal path by a constant force of 70 N. The handle of the wagon is held at an angle 35° above the horizontal. Find the work done by the force. SOLUTION If F and D are the force and displacement vectors, as pictured in Figure 7, then the work done is W −F D −|F||D| cos 35°

−s70ds100d cos 35° < 5734 N∙m −5734 J ■ EXAMPLE 8 A force is given by a vector F −3i 1 4j 1 5k and moves a particle from the point Ps2, 1, 0d to the point Qs4, 6, 2d. Find the work done. SOLUTION The displacement vector is D −PQ l −k 2, 5, 2 l, so by Equation 12, the work done is W −F D −k 3, 4, 5 l k 2, 5, 2 l −6 1 20 1 10 −36 If the unit of length is meters and the magnitude of the force is measured in newtons, then the work done is 36 J. ■ Q F R S P ¨ FIGURE 6 F 35° 35° FIGURE 7 12.3 Exercises 1. Which of the following expressions are meaningful? Which are meaningless? Explain.

(a) sa bd c (b) sa bdc

(c) | a| sb cd (d) a sb 1 cd

(e) a b 1 c (f ) | a| sb 1 cd 2–10 Find a b. 2. a −k5, 22l, b −k3, 4l 3. a −k1.5, 0.4l, b −k24, 6l 4. a −k 6, 22, 3 l, b −k 2, 5, 21 l 5. a −k4, 1, 1 4l, b −k 6, 23, 28 l 6. a −k p, 2p, 2p l, b −k 2q, q, 2q l 7. a −2i 1 j, b −i 2 j 1 k

SECTION 12.3 The Dot Product 24. (a) u −k25, 4, 22l, v −k3, 4, 21l

(b) u −9i 2 6j 1 3k, v −26i 1 4j 2 2k

(c) u −kc, c, cl, v −kc, 0, 2cl 25. Use vectors to determine whether the triangle with vertices Ps1, 23, 22d, Qs2, 0, 24d, and Rs6, 22, 25d is right-angled. 26. Find the values of x such that the angle between the vectors k 2, 1, 21 l, and k 1, x, 0 l is 45°. 27. Find a unit vector that is orthogonal to both i 1 j and i 1 k. 28. Find two unit vectors that make an angle of 60° with v −k 3, 4 l. 29–30 Find the acute angle between the lines. Use degrees rounded to one decimal place. 29. y −4 2 3x, y −3x 1 2 30. 5x 2 y −8, x 1 3y −15 31–32 Find the acute angles between the curves at their points of intersection. Use degrees rounded to one decimal place. (The angle between two curves is the angle between their tangent lines at the point of intersection.) 31. y −x 2, y −x 3 32. y −sin x, y −cos x, 0 < x < y2 33–37 Find the direction cosines and direction angles of the vector. (Give the direction angles correct to the nearest tenth of a degree.) 33. k 4, 1, 8 l 34. k 26, 2, 9 l 35. 3i 2 j 2 2k 36. 20.7i 1 1.2j 2 0.8k 37. k c, c, c l, where c . 0 38. If a vector has direction angles − y4 and  − y3, find the third direction angle . 39–44 Find the scalar and vector projections of b onto a. 39. a −k 25, 12 l, b −k 4, 6 l 40. a −k 1, 4 l, b −k 2, 3 l 41. a −k4, 7, 24l, b −k3, 21, 1l 42. a −k21, 4, 8l, b −k12, 1, 2l 43. a −3i 2 3j 1 k, b −2i 1 4j 2 k 44. a −i 1 2j 1 3k, b −5i 2 k 8. a −3i 1 2j 2 k, b −4i 1 5k 9. | a| −7, | b| −4, the angle between a and b is 30° 10. | a| −80, | b| −50, the angle between a and b is 3 y4 11–12 If u is a unit vector, find u v and u w. 11. w u

12. w u 13. (a) Show that i j −j k −k i −0.

(b) Show that i i −j j −k k −1. 14. A street vendor sells a hamburgers, b hot dogs, and c bottles of water on a given day. He charges $4 for a hamburger, $2.50 for a hot dog, and $1 for a bottle of water. If A −k a, b, c l and P −k 4, 2.5, 1 l, what is the meaning of the dot product A P ? 15–20 Find the angle between the vectors. (First find an exact expression and then approximate to the nearest degree.) 15. u −k 5, 1 l, v −k 3, 2 l 16. a − i 2 3 j, b −23 i 1 4 j 17. a −k1, 24, 1l, b −k0, 2, 22l 18. a −k21, 3, 4l, b −k5, 2, 1l 19. u −i 2 4j 1 k, v −23i 1 j 1 5k 20. a −8i 2 j 1 4k, b −4j 1 2k 21–22 Find, correct to the nearest degree, the three angles of the triangle with the given vertices. 21. Ps2, 0d, Qs0, 3d, Rs3, 4d 22. As1, 0, 21d, Bs3, 22, 0d, Cs1, 3, 3d 23–24 Determine whether the given vectors are orthogonal, parallel, or neither. 23. (a) a −k9, 3l, b −k22, 6l

(b) a −k4, 5, 22l, b −k3, 21, 5l

(c) a −28i 1 12j 1 4k, b −6i 2 9j 2 3k

(d) a −3i 2 j 1 3k, b −5i 1 9j 2 2k

# CHAPTER 12    Vectors and the Geometry of Space

45. Show that the vector ortha b −b 2 proja b is orthogonal to a. (It is called an orthogonal projection of b.) 46. For the vectors in Exercise 40, find ortha b and illustrate by drawing the vectors a, b, proja b, and ortha b. 47. If a −k 3, 0, 21l, find a vector b such that compa b −2. 48. Suppose that a and b are nonzero vectors.

(a) Under what circumstances is compa b −compb a?

(b) Under what circumstances is proja b −projb a? 49. Find the work done by a force F −8 i 2 6 j 1 9k that moves an object from the point s0, 10, 8d along a straight line to the point s6, 12, 20d. The distance is measured in meters and the force in newtons. 50. A tow truck drags a stalled car along a road. The chain makes an angle of 30° with the road and the tension in the chain is 1500 N. How much work is done by the truck in pulling the car 1 km? 51. A sled is pulled along a level path through snow by a rope. A 30 N force acting at an angle of 40° above the horizontal moves the sled 80 m. Find the work done by the force. 52. A boat sails south with the help of a wind blowing in the direction S 36° E with magnitude 2000 N. Find the work done by the wind as the boat moves 40 m. 53. Distance from a Point to a Line Use a scalar projection to show that the distance from a point P1sx1, y1d to the line ax 1 by 1 c −0 is | ax1 1 by1 1 c| sa2 1 b 2 Use this formula to find the distance from the point s22, 3d to the line 3x 2 4y 1 5 −0. 54. If r −kx, y, zl, a −ka1, a2, a3l, and b −kb1, b2, b3l, show that the vector equation sr 2 ad sr 2 bd −0 represents a sphere, and find its center and radius. 55. Find the angle, in degrees rounded to one decimal place, between a diagonal of a cube and one of its edges. 56. Find the angle, in degrees rounded to one decimal place, between a diagonal of a cube and a diagonal of one of its faces. 57. A molecule of methane, CH4, is structured with the four hydrogen atoms at the vertices of a regular tetrahedron and the carbon atom at the centroid. The bond angle is the angle formed by the H—C—H combination; it is the angle between the lines that join the carbon atom to two of the hydrogen atoms. Show that the bond angle is about 109.5°. fHint: Take the vertices of the tetrahedron to be the points s1, 0, 0d, s0, 1, 0d, s0, 0, 1d, and s1, 1, 1d, as shown in the figure. Then the centroid is ( 1 2, 1 2, 1 2).g H H H H y z 58. If c −| a| b 1 | b| a, where a, b, and c are all nonzero vectors, show that c bisects the angle between a and b. 59. Prove Properties 2, 4, and 5 of the dot product (Theorem 2). 60. Suppose that all sides of a quadrilateral are equal in length and opposite sides are parallel. Use vector methods to show that the diagonals are perpendicular. 61. Cauchy-Schwartz Inequality Use Theorem 3 to prove the Cauchy-Schwarz Inequality: | a b| < | a|| b| 62. Triangle Inequality The Triangle Inequality for vectors is | a 1 b| < | a| 1 | b|

(a) Give a geometric interpretation of the Triangle Inequality.

(b) Use the Cauchy-Schwarz Inequality from Exercise 61 to prove the Triangle Inequality. [Hint: Use the fact that | a 1 b| 2 −sa 1 bd ∙ sa 1 bd and use Property 3 of the dot product.] 63. Parallelogram Identity The Parallelogram Identity states that | a 1 b| 2 1 | a 2 b| 2 −2| a| 2 1 2| b|

(a) Give a geometric interpretation of the Parallelogram Identity.

(b) Prove the Parallelogram Identity. (See the hint in Exercise 62.) 64. Show that if u 1 v and u 2 v are orthogonal, then the vectors u and v must have the same length. 65. If is the angle between vectors a and b, show that proja b projb a −sa bd cos2 66. (a) Show that if u and v are nonzero orthogonal vectors, then | u 1 v| 2 −| u| 2 1 | v| 2.

(b) Show that the converse of part (a) is also true: if | u 1 v| 2 −| u| 2 1 | v| 2, then u and v are orthogonal.
