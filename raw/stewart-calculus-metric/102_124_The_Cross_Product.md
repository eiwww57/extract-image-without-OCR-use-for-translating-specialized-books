# 12.4 The Cross Product

The Cross Product

Given two nonzero vectors, it is very useful to be able to find a nonzero vector that is perpendicular to both of them, as we will see in the next section and in Chapters 13 and 14. We now define an operation, called the cross product, that produces such a vector.

■ The Cross Product of Two Vectors Given two nonzero vectors a −k a1, a2, a3 l and b −k b1, b2, b3 l, suppose that a nonzero vector c −k c1, c2, c3 l is perpendicular to both a and b. Then a c −0 and b c −0 and so

1 a1c1 1 a2c2 1 a3c3 −0

2 b1c1 1 b2c2 1 b3c3 −0

To eliminate c3 we multiply (1) by b3 and (2) by a3 and subtract:

3 sa1b3 2 a3b1dc1 1 sa2b3 2 a3b2dc2 −0

Equation 3 has the form pc1 1 qc2 −0, for which an obvious solution is c1 −q and c2 −2p. So a solution of (3) is

c1 −a2b3 2 a3b2 c2 −a3b1 2 a1b3

Substituting these values into (1) and (2), we then get

c3 −a1b2 2 a2b1

This means that a vector perpendicular to both a and b is

kc1, c2, c3l −ka2b3 2 a3b2, a3b1 2 a1b3, a1b2 2 a2b1l

The resulting vector is called the cross product of a and b and is denoted by a 3 b.

4

a 3 b −ka2b3 2 a3b2, a3b1 2 a1b3, a1b2 2 a2b1l Hamilton The cross product was invented by the Irish mathematician Sir William Rowan Hamilton (1805–1865), who had created a precursor of vectors, called quaternions. When he was fi e years old Hamilton could read Latin, Greek, and Hebrew. At age eight he added French and Italian and at ten he could read Arabic and Sanskrit. At the age of 21, while still an undergraduate at Trinity College in Dublin, Hamilton was appointed Professor of Astronomy at the university and Royal Astronomer of Ireland! Notice that the cross product a 3 b of two vectors a and b is a vector (whereas the dot product is a scalar). For this reason it is also called the vector product. Note that a 3 b is defined only when a and b are three-dimensional vectors. In order to make Definition 4 easier to remember, we use the notation of determinants. A determinant of order 2 is defined by Z a c b d Z −ad 2 bc 12.4

Definition of the Cross Product If a −ka1, a2, a3 l and b −kb1, b2, b3 l,then the cross product of a and b is the vector

(Multiply across the diagonals and subtract.) For example, Z 2 26 1 4 Z −2s4d 2 1s26d −14 A determinant of order 3 can be defined in terms of second-order determinants:

5 Z a1 b1 c1 a2 b2 c2 a3 b3 c3 Z −a1 Z b2 c2 b3 c3 Z 2 a2 Z b1 c1 b3 c3 Z 1 a3 Z b1 c1 b2 c2 Z Observe that each term on the right side of Equation 5 involves a number ai in the first row of the determinant, and ai is multiplied by the second-order determinant obtained from the left side by deleting the row and column in which ai appears. Notice also the minus sign in the second term. For example, Z 1 3 25 2 0 4 21 1 2 Z −1 Z 0 4 1 2 Z 2 2 Z 3 25 1 2 Z 1 s21d Z 3 25 0 4 Z

−1s0 2 4d 2 2s6 1 5d 1 s21ds12 2 0d −238

If we now rewrite Definition 4 using second-order determinants and the standard basis vectors i, j, and k, we see that the cross product of the vectors a −a1 i 1 a2 j 1 a3 k and b −b1 i 1 b2 j 1 b3 k is

6 a 3 b −Z a2 b2 a3 b3 Z i 2 Z a1 b1 a3 b3 Z j 1 Z a1 b1 a2 b2 Z k In view of the similarity between Equations 5 and 6, we often write

7 a 3 b −Z i a1 b1 j a2 b2 k a3 b3 Z Although the first row of the symbolic determinant in Equation 7 consists of vectors, if we expand it as if it were an ordinary determinant using the rule in Equation 5, we obtain Equation 6. The symbolic formula in Equation 7 is probably the easiest way of remembering and computing cross products.

EXAMPLE 1 If a −k1, 3, 4l and b −k2, 7, 25l, then a 3 b −Z i 1 2 j 3 7 k 4 25 Z −Z 3 7 4 25 Z i 2 Z 1 2 4 25 Z j 1 Z 1 2 3 7 Z k −s215 2 28d i 2 s25 2 8d j 1 s7 2 6d k −243i 1 13j 1 k ■

EXAMPLE 2 Show that a 3 a −0 for any vector a in V3. SOLUTION If a −k a1, a2, a3 l, then a 3 a −Z i a1 a1 j a2 a2 k a3 a3Z −sa2a3 2 a3a2d i 2 sa1a3 2 a3a1d j 1 sa1a2 2 a2a1d k −0i 2 0j 1 0k −0 |  | ■

■ Properties of the Cross Product We constructed the cross product a 3 b so that it would be perpendicular to both a and b. This is one of the most important properties of a cross product, so let’s emphasize and verify it in the following theorem and give a formal proof.

8 Theorem The vector a 3 b is orthogonal to both a and b.

PROOF In order to show that a 3 b is orthogonal to a, we compute their dot product as follows: sa 3 bd a −Z a2 b2 a3 b3Z a1 2 Z a1 b1 a3 b3Z a2 1 Z a1 b1 a2 b2Z a3 −a1sa2b3 2 a3b2d 2 a2sa1b3 2 a3b1d 1 a3sa1b2 2 a2b1d −a1a2b3 2 a1b2a3 2 a1a2b3 1 b1a2a3 1 a1b2a3 2 b1a2a3 −0

A similar computation shows that sa 3 bd b −0. Therefore a 3 b is orthogonal to both a and b. ■

If a and b are represented by directed line segments with the same initial point (as in Figure 1), then Theorem 8 says that the cross product a 3 b points in a direction perpendicu­lar to the plane through a and b. It turns out that the direction of a 3 b is given by the right-hand rule: if the fingers of your right hand curl in the direction of a rotation (through an angle less than 180°) from a to b, then your thumb points in the direction of a 3 b. Now that we know the direction of the vector a 3 b, the remaining thing we need to complete its geometric description is its length |a 3 b|. This is given by the following theorem.

9 Theorem If is the angle between a and b (so 0 < < ), then the length of the cross product a 3 b is given by

|a 3 b| −|a||b| sin a b axb

¨

FIGURE 1 The right-hand rule gives the direction of a 3 b.

PROOF From the definitions of the cross product and length of a vector, we have |a 3 b| 2 −sa2b3 2 a3b2d2 1 sa3b1 2 a1b3d2 1 sa1b2 2 a2b1d2

−a 2 | 2 b 2 | 3 2 2a2a3b2b3 1 a 2 | 3 b 2 | 2 1 a 2 | 3 b 2 | 1 2 2a1a3b1b3 1 a 2 | 1 b 2 3

1 a 2 | 1 b 2 | 2 2 2a1a2b1b2 1 a 2 | 2 b 2 1

−sa 2 | 1 1 a 2 | 2 1 a 2 | 3dsb 2 | 1 1 b 2 | 2 1 b 2 3 d 2 sa1b1 1 a2b2 1 a3b3d2 −|a| | 2|b| | 2 2 sa bd2 −|a| | 2|b| | 2 2 |a| | 2|b| 2 cos2 (by Theorem 12.3.3) −|a| 2|b| 2 s1 2 cos2d −|a| 2|b| 2 sin2

Taking square roots and observing that ssin 2 −sin because sin > 0 when 0 < < , we have |a 3 b| −|a||b| sin  ■

10 Corollary Two nonzero vectors a and b are parallel if and only if a 3 b −0

PROOF Two nonzero vectors a and b are parallel if and only if −0 or . In either case sin −0, so |a 3 b| −0 and therefore a 3 b −0. ■

Since a vector is completely determined by its magnitude and direction, we can now say that for nonparallel vectors a and b, a 3 b is the vector that is perpendicular to both a and b, whose orientation is determined by the right-hand rule, and whose length is |a||b|sin . In fact, that is exactly how physicists define a 3 b. The geometric interpretation of Theorem 9 can be seen by looking at Figure 2. If a and b are represented by directed line segments with the same initial point, then they determine a parallelogram with base |a|, altitude |b|sin , and area A −|a| (|b| sin ) −| a 3 b| Thus we have the following way of interpreting the magnitude of a cross product.

The length of the cross product a 3 b is equal to the area of the parallelogram determined by a and b.

EXAMPLE 3 Find a vector perpendicular to the plane that passes through the points Ps1, 4, 6d, Qs22, 5, 21d, and Rs1, 21, 1d. SOLUTION The vector PQ l 3 PR l is perpendicular to both PQ l and PR l and is therefore perpendicular to the plane through P, Q, and R. We know from (12.2.1) that

PQ l −s22 2 1d i 1 s5 2 4d j 1 s21 2 6d k −23i 1 j 2 7k

PR l −s1 2 1d i 1 s21 2 4d j 1 s1 2 6dk −25j 2 5k Geometric characterization of a 3 b

a b

¨ b sin ¨

FIGURE 2

We compute the cross product of these vectors:

PQ l 3 PR l −Z i | j | k 23 | 1 | 27 0 25 25 Z −s25 2 35d i 2 s15 2 0d j 1 s15 2 0d k −240i 2 15j 1 15k So the vector k240, 215, 15 l is perpendicular to the given plane. Any nonzero scalar multiple of this vector, such as k28, 23, 3 l, is also perpendicular to the plane. ■

EXAMPLE 4 Find the area of the triangle with vertices Ps1, 4, 6d, Qs22, 5, 21d, and Rs1, 21, 1d. SOLUTION In Example 3 we computed that PQ l 3 PR l −k240, 215, 15 l. The area of the parallelogram with adjacent sides PQ and PR is the length of this cross product: | PQ l 3 PR l | −ss240d2 1 s215d2 1 15 2 −5s82 The area A of the triangle PQR is half the area of this parallelogram, that is, 5 2 s82 . ■

If we apply Theorems 8 and 9 to the standard basis vectors i , j , and k using − y2, we obtain

i 3 j −k | j 3 k −i | k 3 i −j

j 3 i −2k k 3 j −2i i 3 k −2j

Observe that i 3 j ± j 3 i

Thus the cross product is not commutative. Also

i 3 si 3 jd −i 3 k −2j whereas si 3 id 3 j −0 3 j −0

So the associative law for multiplication does not usually hold; that is, in general,

sa 3 bd 3 c ± a 3 sb 3 cd

However, some of the usual laws of algebra do hold for cross products. The following the­orem summarizes the properties of vector products.

11 Properties of the Cross Product If a, b, and c are vectors and c is a scalar, then 1. a 3 b −2b 3 a 2. scad 3 b −csa 3 bd −a 3 scbd 3. a 3 sb 1 cd −a 3 b 1 a 3 c 4. sa 1 bd 3 c −a 3 c 1 b 3 c 5. a sb 3 cd −sa 3 bd c 6. a 3 sb 3 cd −sa cdb 2 sa bdc

These properties can be proved by writing the vectors in terms of their components and using the definition of a cross product. We give the proof of Property 5 and leave the remaining proofs as exercises.

PROOF OF PROPERTY 5 If a −k a1, a2, a3 l, b −kb1, b2, b3 l, and c −k c1, c2, c3 l, then 12 a sb 3 cd −a1sb2c3 2 b3c2d 1 a2sb3c1 2 b1c3d 1 a3sb1c2 2 b2c1d −a1b2c3 2 a1b3c2 1 a2b3c1 2 a2b1c3 1 a3b1c2 2 a3b2c1 −sa2b3 2 a3b2dc1 1 sa3b1 2 a1b3dc2 1 sa1b2 2 a2b1dc3 −sa 3 bd c |  | ■

■ Triple Products The product a sb 3 cd that occurs in Property 5 is called the scalar triple product of the vectors a, b, and c. Notice from Equation 12 that we can write the scalar triple product as a determinant:

13 a sb 3 cd −Z a1 b1 c1 a2 b2 c2 a3 b3 c3 Z The geometric significance of the scalar triple product can be seen by considering the par­allelepiped determined by the vectors a, b, and c. (See Figure 3.) The area of the base parallelogram is A −|b 3 c|. If is the angle between a and b 3 c, then the height h of the parallelepiped is h −|a||cos |. (We must use |cos | instead of cos in case . y2.) Therefore the volume of the parallelepiped is V −Ah −|b 3 c||a||cos | −|a sb 3 cd| (by Theorem 12.3.3)

Thus we have proved the following formula.

14 The volume of the parallelepiped determined by the vectors a, b, and c is the magnitude of their scalar triple product: V −|a sb 3 cd|

If we use the formula in (14) and discover that the volume of the parallelepiped determined by a, b, and c is 0, then the vectors must lie in the same plane; that is, they are coplanar.

EXAMPLE 5 Use the scalar triple product to show that the vectors a −k1, 4, 27l, b −k2, 21, 4l, and c −k0, 29, 18l are coplanar. SOLUTION We use Equation 13 to compute their scalar triple product: a sb 3 cd −Z 1 2 0 4 21 29 27 4 18 Z −1 Z 21 29 4 18 Z 2 4 Z 2 0 4 18 Z 2 7 Z 2 0 21 29 Z −1s18d 2 4s36d 2 7s218d −0 a

b ¨ bxc

c h

FIGURE 3

Therefore, by (14), the volume of the parallelepiped determined by a, b, and c is 0. This means that a, b, and c are coplanar. ■

The product a 3 sb 3 cd that occurs in Property 6 is called the vector triple product of a, b, and c. Property 6 will be used to derive Kepler’s First Law of planetary motion in Chapter 13. Its proof is left as Exercise 50.

■ Application: Torque The idea of a cross product occurs often in physics. In particular, we consider a force F acting on a rigid body at a point given by a position vector r. (For instance, if we tighten a bolt by applying a force to a wrench as in Figure 4, we produce a turning effect.) The torque t (relative to the origin) is defined to be the cross product of the position and force vectors t −r 3 F

and measures the tendency of the body to rotate about the origin. The direction of the torque vector indicates the axis of rotation. According to Theorem 9, the magnitude of the torque vector is | t | −|r 3 F| −|r||F|sin where is the angle between the position and force vectors. Observe that the only component of F that can cause a rotation is the one perpendicular to r, that is, |F|sin . The magnitude of the torque is equal to the area of the parallelogram determined by r and F.

EXAMPLE 6 A bolt is tightened by applying a 40-N force to a 0.25-m wrench, as shown in Figure 5. Find the magnitude of the torque about the center of the bolt.

SOLUTION The magnitude of the torque vector is |t | −|r 3 F| −|r||F|sin 75° −s0.25ds40d sin 75° −10 sin 75° < 9.66 N∙m

If the bolt is right-threaded, then the torque vector itself is t −| t| n < 9.66 n where n is a unit vector directed down into the page (by the right-hand rule). ■ r

F ¨ t

FIGURE 4

75°

40 N 0.25 m

FIGURE 5

12.4 Exercises 1–7 Find the cross product a 3 b and verify that it is orthogonal to both a and b. 1. a −k2, 3, 0l, b −k1, 0, 5l 2. a −k4, 3, 22l, b −k2, 21, 1l 3. a −2j 2 4k, b −2i 1 3j 1 k 4. a −3i 1 3j 2 3k, b −3i 2 3j 1 3k 5. a −1 | 2 i 1 1 | 3 j 1 1 | 4 k, b −i 1 2 j 2 3 k 6. a −ti 1 cos tj 1 sin tk, b −i 2 sin tj 1 cos tk 7. a −k t 3, t 2, t l, b −kt, 2t, 3t l

8. If a −i 2 2k and b −j 1 k, find a 3 b. Sketch a, b, and a 3 b as vectors starting at the origin. 9–12 Find the vector, not with determinants, but by using properties of cross products. 9. si 3 jd 3 k 10. k 3 si 2 2jd

11. s j 2 kd 3 sk 2 id 12. si 1 jd 3 si 2 jd

13. State whether each expression is meaningful. If not, explain why. If so, state whether it is a vector or a scalar. (a) a sb 3 cd (b) a 3 sb cd (c) a 3 sb 3 cd (d) a sb cd (e) sa bd 3 sc dd (f ) sa 3 bd sc 3 dd 14–15 Find | u 3 v| and determine whether u 3 v is directed into the page or out of the page. 14. 60° |u|=10 |v|=8

15. |v|=3 150° |u|=4

16. The figure shows a vector a in the xy-plane and a vector b in the direction of k. Their lengths are | a| −3 and | b| −2. (a) Find | a 3 b|. (b) Use the right-hand rule to decide whether the com­ponents of a 3 b are positive, negative, or 0.

x z

y b

a

17. If a −k2, 21, 3 l and b −k4, 2, 1 l, find a 3 b and b 3 a.

18. If a −k1, 0, 1 l, b −k2, 1, 21 l , and c −k0, 1, 3 l, show that a 3 sb 3 cd ± sa 3 bd 3 c.

19. Find two unit vectors orthogonal to both k3, 2, 1 l and k21, 1, 0 l.

20. Find two unit vectors orthogonal to both j 2 k and i 1 j.

21. Show that 0 3 a −0 −a 3 0 for any vector a in V3.

22. Show that sa 3 bd b −0 for all vectors a and b in V3.

23–26 Prove the specified property of cross products (Theorem 11). 23. Property 1: a 3 b −2b 3 a 24. Property 2: scad 3 b −csa 3 bd −a 3 scbd

25. Property 3: a 3 sb 1 cd −a 3 b 1 a 3 c

26. Property 4: sa 1 bd 3 c −a 3 c 1 b 3 c

27. Find the area of the parallelogram with vertices As23, 0d, Bs21, 3d, Cs5, 2d, and Ds3, 21d.

28. Find the area of the parallelogram with vertices Ps1, 0, 2d, Qs3, 3, 3d, Rs7, 5, 8d, and Ss5, 2, 7d.

29–32 (a) Find a nonzero vector orthogonal to the plane through the points P, Q, and R, and (b) find the area of triangle PQR. 29. Ps3, 1, 1d, Qs5, 2, 4d, Rs8, 5, 3d

30. Ps22, 0, 4d, Qs1, 3, 22d, Rs0, 3, 5d

31. Ps7, 22, 0d, Qs3, 1, 3d, Rs4, 24, 2d

32. Ps2, 23, 4d, Qs21, 22, 2d, Rs3, 1, 23d

33–34 Find the volume of the parallelepiped determined by the vectors a, b, and c. 33. a −k1, 2, 3 l, b −k21, 1, 2 l, c −k2, 1, 4 l

34. a −i 1 j , b −j 1 k, c −i 1 j 1 k

35–36 Find the volume of the parallelepiped with adjacent edges PQ, PR, and PS. 35. Ps22, 1, 0d, Qs2, 3, 2d, Rs1, 4, 21d, Ss3, 6, 1d

36. Ps3, 0, 1d, Qs21, 2, 5d, Rs5, 1, 21d, Ss0, 4, 2d

37. Use the scalar triple product to verify that the vectors u −i 1 5 j 2 2 k, v −3i 2 j, and w −5i 1 9 j 2 4 k are coplanar.

38. Use the scalar triple product to determine whether the points As1, 3, 2d, Bs3, 21, 6d, Cs5, 2, 0d, and Ds3, 6, 24d lie in the same plane.

39. A bicycle pedal is pushed by a foot with a 60-N force as shown in the figure. The shaft of the pedal is 18 cm long. Find the magnitude of the torque about P.

10° 70° 60 N

P

46. Distance from a Point to a Plane Let P be a point not on the plane that passes through the points Q, R, and S. (a) Show that the distance d from P to the plane is

d −| a sb 3 cd| | a 3 b|

where a −QR l, b −QS | l, and c −QP | l. (b) Use the formula in part (a) to find the distance from the point Ps2, 1, 4d to the plane through the points Qs1, 0, 0d, Rs0, 2, 0d, and Ss0, 0, 3d. 47. Show that | a 3 b| | 2 −| a| | 2| b| | 2 2 sa bd2. 48. If a 1 b 1 c −0, show that

a 3 b −b 3 c −c 3 a

49. Prove that sa 2 bd 3 sa 1 bd −2sa 3 bd.

50. Prove Property 6 of cross products, that is,

a 3 sb 3 cd −sa cdb 2 sa bdc

51. Use Exercise 50 to prove that

a 3 sb 3 cd 1 b 3 sc 3 ad 1 c 3 sa 3 bd −0

52. Prove that sa 3 bd sc 3 dd −Z a c a d b c b d Z 53. Suppose that a ± 0. (a) If a b −a c, does it follow that b −c ? (b) If a 3 b −a 3 c, does it follow that b −c ? (c) If a b −a c and a 3 b −a 3 c, does it follow that b −c ?

54. If v1, v2, and v3 are noncoplanar vectors, let

k1 − v2 3 v3 v1 sv2 3 v3d k2 − v3 3 v1 v1 sv2 3 v3d

k3 − v1 3 v2 v1 sv2 3 v3d

(These vectors occur in the study of crystallography. Vectors of the form n1v1 1 n2v2 1 n3v3 , where each ni is an integer, form a lattice for a crystal. Vectors written similarly in terms of k1, k2, and k3 form the reciprocal lattice.) (a) Show that ki is perpendicular to vj if i ± j. (b) Show that ki vi −1 for i −1, 2, 3. (c) Show that k1 sk2 3 k3d − 1 v1 sv2 3 v3d . 40. (a) A horizontal force of 90 N is applied to the handle of a gearshift lever as shown in the figure. Find the magnitude of the torque about the pivot point P. (b) Find the magnitude of the torque about P if the same force is applied at the elbow Q of the lever.

20 cm

30 cm 60 cm

P Q

20 cm 90 N

41. A wrench 30 cm long lies along the positive y-axis and grips a bolt at the origin. A force is applied in the direction k0, 3, 24 l at the end of the wrench. Find the magnitude of the force needed to supply 100 N∙m of torque to the bolt.

42. Let v −5j and let u be a vector with length 3 that starts at the origin and rotates in the xy -plane. Find the maximum and minimum values of the length of the vector u 3 v. In what direction does u 3 v point?

43. If a b −s3 and a 3 b −k1, 2, 2 l, find the angle between a and b.

44. (a) Find all vectors v such that

k1, 2, 1 l 3 v −k3, 1, 25 l

(b) Explain why there is no vector v such that

k1, 2, 1 l 3 v −k3, 1, 5 l

45. Distance from a Point to a Line Let P be a point not on the line L that passes through the points Q and R. (a) Show that the distance d from the point P to the line L is

d −| a 3 b| | a|

where a −QR l and b −QP l. (b) Use the formula in part (a) to find the distance from the point Ps1, 1, 1d to the line through Qs0, 6, 8d and Rs21, 4, 7d.
