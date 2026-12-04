# 12.2 Vectors

46. The solid upper hemisphere of the sphere of radius 2 centered at the origin

47. The figure shows a line L1 in space and a second line L2, which is the projection of L1 onto the xy-plane. (In other words, the points on L2 are directly beneath, or above, the points on L1.) (a) Find the coordinates of the point P on the line L1. (b) Locate on the diagram the points A, B, and C, where the line L1 intersects the xy-plane, the yz-plane, and the xz-plane, respectively.

x 0 z

y 1 1 1 P L¡

L™ 48. Consider the points P such that the distance from P to As21, 5, 3d is twice the distance from P to Bs6, 2, 22d. Show that the set of all such points is a sphere, and find its center and radius.

49. Find an equation of the set of all points equidistant from the points As21, 5, 3d and Bs6, 2, 22d. Describe the set.

50. Find the volume of the solid that lies inside both of the spheres

x 2 1 y 2 1 z2 1 4x 2 2y 1 4z 1 5 −0

 | and | x 2 1 y 2 1 z2 −4

51. Find the distance between the spheres x 2 1 y 2 1 z 2 −4 and x 2 1 y 2 1 z 2 −4x 1 4y 1 4z 2 11.

52. Describe and sketch a solid with the following properties: When illuminated by rays parallel to the z-axis, its shadow is a circular disk. If the rays are parallel to the y-axis, its shadow is a square. If the rays are parallel to the x-axis, its shadow is an isosceles triangle.

Vectors The term vector is used in mathematics and the sciences to indicate a quantity that has both magnitude and direction. For instance, to describe the velocity of a moving object, we must specify both the speed of the object and the direction of travel. Other examples of vectors include force, displacement, and acceleration.

■ Geometric Description of Vectors A vector is often represented by an arrow or a directed line segment. The length of the arrow represents the magnitude of the vector and the arrow points in the direction of the vector. We denote a vector by printing a letter in boldface svd or by putting an arrow above the letter svld. For instance, suppose a particle moves along a line segment from point A to point B. The corresponding displacement vector v, shown in Figure 1, has initial point A (the tail) and terminal point B (the tip) and we indicate this by writing v −AB l. Notice that the vector u −CD l has the same length and the same direction as v even though it is in a different position. We say that u and v are equivalent (or equal) and we write u −v. The zero vector, denoted by 0, has length 0. It is the only vector with no specific direction. We will often find it useful to combine vectors. For example, suppose a particle moves from A to B with displacement vector AB l, and then the particle changes direction and moves from B to C, with displacement vector BC l, as shown in Figure 2. The combined effect of these displacements is that the particle has moved from A to C. The resulting displacement vector AC l is called the sum of AB l and BC l and we write

AC l −AB | l 1 BC | l 12.2

A B v

C D u

FIGURE 1 Equivalent vectors

C

B

A FIGURE 2

In general, if we start with vectors u and v, we first place v so that its tail coincides with the tip of u and define the sum of u and v as follows.

Definition of Vector Addition If u and v are vectors positioned so the initial point of v is at the terminal point of u, then the sum u 1 v is the vector from the initial point of u to the terminal point of v.

The definition of vector addition is illustrated in Figure 3. You can see why this defi­ nition is sometimes called the Triangle Law.

v u+v

u

FIGURE 3 Triangle Law v v+u

u u v u+v

FIGURE 4 Parallelogram Law

In Figure 4 we start with the same vectors u and v as in Figure 3 and draw another copy of v with the same initial point as u. Completing the parallelogram, we see that u 1 v −v 1 u. This also gives another way to construct the sum: if we place u and v so they start at the same point, then u 1 v lies along the diagonal of the parallelogram with u and v as sides. (This is called the Parallelogram Law.)

EXAMPLE 1 Draw the sum of the vectors a and b shown in Figure 5. SOLUTION First we place b with its tail at the tip of a, being careful to draw a copy of b that has the same length and direction. Then we draw the vector a 1 b [see Figure 6(a)] starting at the initial point of a and ending at the terminal point of the copy of b. Alternatively, we could place b so it starts where a starts and construct a 1 b by the Parallelogram Law as shown in Figure 6(b).

a b a+b

(a) a

a+b b

(b)  ■

We now define multiplication of a vector v by a real number c. In this context we call the real number c a scalar to distinguish it from a vector. For instance, we want the scalar multiple 2v to be the same vector as the sum v 1 v, which has the same direction as v but is twice as long. In general, we multiply a vector by a scalar as follows. a b

FIGURE 5

FIGURE 6

Definition of Scalar Multiplication If c is a scalar and v is a vector, then the scalar multiple cv is the vector whose length is |c| times the length of v and whose direction is the same as v if c . 0 and is opposite to v if c , 0. If c −0 or v −0, then cv −0.

This definition is illustrated in Figure 7. We see that real numbers work like scaling factors here; that’s why we call them scalars. Notice that two nonzero vectors are parallel if they are scalar multiples of one another. In particular, the vector 2v −s21dv has the same length as v but points in the opposite direction. We call it the negative of v.

v | 2v | 1 | v | _v | _1.5v 2

By the difference u 2 v of two vectors we mean

u 2 v −u 1 s2vd

For the vectors u and v shown in Figure 8(a), we can construct the difference u 2 v by first drawing the negative of v, 2v, and then adding it to u by the Parallelogram Law as in Figure 8(b). Alternatively, since v 1 su 2 vd −u, the vector u 2 v, when added to v, gives u. So we could construct u 2 v as in Fig­ure 8(c) by means of the Triangle Law. Notice that if u and v both start from the same initial point, then u 2 v connects the tip of v to the tip of u.

(b) u v u-v _v

(c) v u-v

u (a) v u

EXAMPLE 2 If a and b are the vectors shown in Figure 9, draw a 2 2b. SOLUTION We first draw the vector 22b pointing in the direction opposite to b and twice as long. We place it with its tail at the tip of a and then use the Triangle Law to draw a 1 s22bd as shown in Figure 10.

a b

FIGURE 9 a _2b

a-2b

FIGURE 10 |  | ■

■ Components of a Vector For some purposes it’s convenient to introduce a coordinate system that allows us to treat vectors algebraically. If we place the initial point of a vector a at the origin of a rectangular coordinate system, then the terminal point of a has coordinates of the form sa1, a2d or sa1, a2, a3d, depending on whether our coordinate system is two- or three-dimensional (see Figure 11). These coordinates are called the components of a and we write

a −ka1, a2l or a −ka1, a2, a3l FIGURE 7 Scalar multiples of v

FIGURE 8 Drawing the difference u 2 v

We use the notation ka1, a2l for the ordered pair that refers to a vector so as not to confuse it with the ordered pair sa1, a2d that refers to a point in the plane.

a=ka¡, a™l a=ka¡, a™, a£l (a¡, a™)

O y

x a z

x y a O (a¡, a™, a£)

For instance, all of the vectors shown in Figure 12 are equivalent to the vector OP l −k3, 2l whose terminal point is Ps3, 2d. What they have in common is that the terminal point is reached from the initial point by a displacement of three units to the right and two upward. We can think of all these geometric vectors as representations of the algebraic vector a −k3, 2l. The particular representation OP l from the origin to the point Ps3, 2d is called the position vector of the point P. In three dimensions, the vector a −OP l −ka1, a2, a3l is the position vector of the point Psa1, a2, a3d. (See Figure 13.) Let’s consider any other representation of a by a directed line segment AB l with initial point Asx1, y1, z1d and terminal point Bsx2, y2, z2d. Then we must have x1 1 a1 −x2, y1 1 a2 −y2, and z1 1 a3 −z2 and so a1 −x2 2 x1, a2 −y2 2 y1, and a3 −z2 2 z1. Thus we have the following result.

1 Given the points Asx1, y1, z1d and Bsx2, y2, z2d, the vector a with representation AB l is a −kx2 2 x1, y2 2 y1, z2 2 z1l

EXAMPLE 3 Find the vector represented by the directed line segment with initial point As2, 23, 4) and terminal point Bs22, 1, 1d. SOLUTION By (1), the vector corresponding to AB l is a − k22 2 2, 1 2 s23d, 1 2 4l − k24, 4, 23l ■

The magnitude or length of the vector v is the length of any of its representations and is denoted by the symbol |v| or ||v||. By using the distance formula to compute the length of a segment OP, we obtain the following formulas.

The length of the two-dimensional vector a −k a1, a2 l is |a| −sa 2 1 1 a 2 2 The length of the three-dimensional vector a −ka1, a2, a3l is |a| −sa 2 1 1 a 2 2 1 a 2 3 FIGURE 11

(1, 3) (4, 5)

x y

O P(3, 2)

FIGURE 12 Representations of a −k3, 2l

O z

y x position vector of P P(a¡, a™, a£)

A(x, y, z) B(x+a¡, y+a™, z+a£)

FIGURE 13 Representations of a −ka1, a2, a3l

How do we add vectors algebraically? Figure 14 shows that if a −ka1, a2l and b −kb1, b2l, then their sum is a 1 b −ka1 1 b1, a2 1 b2l, at least for the case where the components are positive. In other words, to add algebraic vectors we add corresponding components. Similarly, to subtract vectors we subtract corresponding components. From the similar triangles in Figure 15 we see that the components of ca are ca1 and ca2. So to multiply a vector by a scalar we multiply each component by that scalar.

If a −k a1, a2 l and b −kb1, b2l, then a 1 b −ka1 1 b1, a2 1 b2l a 2 b −ka1 2 b1, a2 2 b2l ca −k ca1, ca2 l Similarly, for three-dimensional vectors, k a1, a2, a3 l 1 k b1, b2, b3 l −k a1 1 b1, a2 1 b2, a3 1 b3 l k a1, a2, a3 l 2 k b1, b2, b3 l −k a1 2 b1, a2 2 b2, a3 2 b3 l ck a1, a2, a3 l −k ca1, ca2, ca3 l

EXAMPLE 4 If a −k 4, 0, 3 l and b −k 22, 1, 5 l, find |a| and the vectors a 1 b, a 2 b, 3b, and 2a 1 5b.

SOLUTION | a| −s4 2 1 0 2 1 3 2 −s25 −5 a 1 b −k4, 0, 3l 1 k22, 1, 5l −k4 1 s22d, 0 1 1, 3 1 5l −k2, 1, 8l

a 2 b −k4, 0, 3l 2 k22, 1, 5l −k4 2 s22d, 0 2 1, 3 2 5l −k6, 21, 22l

3b −3k22, 1, 5l −k3s22d, 3s1d, 3s5dl −k26, 3, 15l

2a 1 5b −2k4, 0, 3l 1 5k22, 1, 5l −k8, 0, 6l 1 k210, 5, 25l −k22, 5, 31l  ■

We denote by V2 the set of all two-dimensional vectors and by V3 the set of all threedimensional vectors. More generally, we will later need to consider the set Vn of all n-dimensional vectors. An n-dimensional vector is an ordered n-tuple: a −k a1, a2, . . . , an l where a1, a2, . . . , an are real numbers that are called the components of a. Addition and scalar multiplication in Vn are defined in terms of components just as for the cases n −2 and n −3.

Properties of Vectors If a, b, and c are vectors in Vn and c and d are scalars, then 1. a 1 b −b 1 a 2. a 1 sb 1 cd −sa 1 bd 1 c 3. a 1 0 −a 4. a 1 s2ad −0 5. csa 1 bd −ca 1 cb 6. sc 1 dda −ca 1 da 7. scdda −csdad 8. 1a −a 0 y

a¡ | b¡ | x b¡ b™ b a+b

a (a¡+b¡, a™+b™)

a™ a™

FIGURE 14

ca™

ca¡ ca a™

a¡ a

FIGURE 15

Vectors in n dimensions are used to list various quantities in an organized way. For instance, the components of a six-dimensional vector

p −k p1, p2, p3, p4, p5, p6 l

might represent the prices of six dif­ferent ingredients required to make a particular product. Fourdimensional vectors k x, y, z, t l are used in relativity theory, where the first three components specify a position in space and the fourth represents time.

These eight properties of vectors can be readily verified either geometrically or algebraically. For instance, Property 1 can be seen from Figure 4 (it’s equivalent to the Paral­ lelogram Law) or as follows for the case n −2:

a 1 b −ka1, a2l 1 kb1, b2l −ka1 1 b1, a2 1 b2l −kb1 1 a1, b2 1 a2l −kb1, b2l 1 ka1, a2l −b 1 a

We can see why Property 2 (the associative law) is true by looking at Figure 16 and applying the Triangle Law several times: the vector PQ l is obtained either by first constructing a 1 b and then adding c or by adding a to the vector b 1 c. Three vectors in V3 play a special role. Let

i −k1, 0, 0l j −k0, 1, 0l k −k0, 0, 1l

These vectors i, j, and k are called the standard basis vectors. They have length 1 and point in the directions of the positive x-, y-, and z-axes. Similarly, in two dimensions we define i −k1, 0l and j −k 0, 1l. (See Figure 17.)

(a) 0 y

x j (1, 0) (0, 0, 1)

i (0, 1)

(b) z

x y j i k

(1, 0, 0) (0, 1, 0)

If a −ka1, a2, a3l, then we can write

a −ka1, a2, a3 l −ka1, 0, 0 l 1 k0, a2, 0 l 1 k0, 0, a3 l −a1k1, 0, 0 l 1 a2k0, 1, 0 l 1 a3k0, 0, 1 l 2 a −a1 i 1 a2 j 1 a3 k

Thus any vector in V3 can be expressed in terms of i, j, and k. For instance,

k1, 22, 6l −i 2 2j 1 6k

Similarly, in two dimensions, we can write

3 a −ka1, a2l −a1 i 1 a2 j

See Figure 18 for the geometric interpretation of Equations 3 and 2 and compare with Figure 17.

EXAMPLE 5 If a −i 1 2j 2 3k and b −4i 1 7k, express the vector 2a 1 3b in terms of i, j, and k.

SOLUTION Using Properties 1, 2, 5, 6, and 7 of vectors, we have 2a 1 3b −2si 1 2j 2 3kd 1 3s4i 1 7kd −2i 1 4j 2 6k 1 12i 1 21k −14i 1 4j 1 15k ■ b c

a (a+b)+c

P Q

=a+(b+c) a+b b+c

FIGURE 16

FIGURE 17 Standard basis vectors in V2 and V3

(b) a=a¡i+a™j+a£k (a) a=a¡i+a™j 0 a

a¡i a™j (a¡, a™)

a™j a£k (a¡, a™, a£)

a¡i a y

x

z

x y

FIGURE 18

A unit vector is a vector whose length is 1. For instance, i, j, and k are all unit vectors. In general, if a ± 0, then the unit vector that has the same direction as a is

4 u − 1 |a| a − a |a| In order to verify this, we let c −1y|a|. Then u −ca and c is a positive scalar, so u has the same direction as a. Also |u| −|ca| −|c||a| − 1 |a| |a| −1

EXAMPLE 6 Find the unit vector in the direction of the vector 2i 2 j 2 2k. SOLUTION The given vector has length |2i 2 j 2 2k| −s2 2 1 s21d2 1 s22d2 −s9 −3 so, by Equation 4, the unit vector with the same direction is 1 | 3s2i 2 j 2 2kd −2 | 3 i 2 1 | 3 j 2 2 | 3 k ■

■ Applications Vectors are useful in many aspects of physics and engineering. In Chapter 13 we will see how they describe the velocity and acceleration of objects moving in space. Here we first look at forces. A force is represented by a vector because it has both magnitude (measured in pounds or newtons) and direction. If several forces are acting on an object, the resul­tant force experienced by the object is the vector sum of these forces.

EXAMPLE 7 A 100 kg weight hangs from two wires as shown in Figure 19. Find the tensions (forces) T1 and T2 in the wires and the magnitudes of these tensions.

100 T¡ 50° 32°

T™

SOLUTION We first express T1 and T2 in terms of their horizontal and vertical components. From Figure 20 we see that 5 T1 −2|T1| cos 50° i 1 |T1| sin 50° j 6 T2 −|T2| cos 32° i 1 |T2| sin 32° j The force of gravity acting on the load is F −2100s9.8d j −2980 j. The resultant T1 1 T2 of the tensions counterbalances F and so we must have T1 1 T2 −2F −980j Thus (2|T1| cos 50° 1 |T2| cos 32°) i 1 (|T1| sin 50° 1 |T2| sin 32°) j −980j Equating components, we get 2|T1| cos 50° 1 |T2| cos 32° −0 |T1| sin 50° 1 |T2| sin 32° −980 Gibbs Josiah Willard Gibbs (1839 –1903), a professor of mathematical physics at Yale College, published the first book on vectors, Vector Analysis, in 1881. More complicated objects, called quaternions, had earlier been invented by Sir William Rowan Hamilton as mathematical tools for describing space, but they weren’t easy for scientists to use. Quaternions have a scalar part and a vector part. Gibb’s idea was to use the vector part separately. Maxwell and Heaviside had similar ideas, but Gibb’s approach has proved to be the most convenient way to study space.

FIGURE 19

50°

w T¡ 50° 32°

32° T™

FIGURE 20

Solving the first of these equations for |T2| and substituting into the second, we get |T1| sin 50° 1 |T1| cos 50° cos 32° sin 32° −980 |T1| Ssin 50° 1 cos 50° sin 32° cos 32° D −980 So the magnitudes of the tensions are

|T1| − 980 sin 50° 1 tan 32° cos 50° < 839 N

and |T2| −|T1| cos 50° cos 32° < 636 N

Substituting these values in (5) and (6), we obtain the tension vectors T1 < 2539i 1 643j T2 < 539i 1 337j |  | ■

If an airplane is flying in wind, then the true course, or track, of the plane is the direction of the resultant of the velocity vectors of the plane and of the wind. The ground speed of the plane is the magnitude of the resultant. Similarly, a boat navigating through flowing water follows a true course in the direction of the resultant of the velocity vectors of the boat and of the water current.

EXAMPLE 8 A woman launches a boat from the south shore of a straight river that flows directly west at 4 kmyh. She wants to land at the point directly across on the opposite shore. If the speed of the boat (relative to the water) is 8 kmyh, in what direction should she steer the boat in order to arrive at the desired landing point?

SOLUTION Let’s choose coordinate axes with the origin at the initial position of the boat, as shown in Figure 21. The velocity of the river current is vc −24 i and, since the speed of the boat (in still water) is 8 kmyh, the boat’s velocity is vb −8scos i 1 sin jd, where is as shown in the figure. The resultant velocity is

v −vb 1 vc −8 cos i 1 8 sin j 2 4 i −s24 1 8 cos di 1 s8 sin d j We want the true course of the boat to be directly north, so the x-component of v must be zero: 24 1 8 cos −0 ›? cos −1 2 ›? −60° Thus the woman should steer the boat in the direction −60°, or N 30° E. ■ 0 v

vc y

x vb

¨

FIGURE 21

When describing directions for navigation, we often use a bearing, such as N 20° W, which means from the northerly direction, turn 20° toward west. (Note that a bearing always begins with either north or south.)

12.2 Exercises

1. Is each of the following quantities a vector or a scalar? Explain. (a) The cost of a theater ticket (b) The current in a river (c) The initial flight path from Houston to Dallas (d) The population of the world 2. What is the relationship between the point (4, 7) and the vector k4, 7 l? Illustrate with a sketch.

3. Name all the equal vectors in the parallelogram shown.

B

E A

D C

4. Using the vectors shown in the figure, write each sum or difference as a single vector. (a) AB l 1 BC l (b) CD l 1 DB l

(c) DB l 2 AB l (d) DC l 1 CA | l 1 AB | l

A

D C B

5. Copy the vectors in the figure and use them to draw the following vectors. (a) a 1 b (b) b 1 c (c) a 1 c (d) a 2 c (e) b 1 a 1 c (f ) a 2 b 2 c

c b a

6. Copy the vectors in the figure and use them to draw the following vectors. (a) u 1 v (b) u 2 v (c) 2u | (d) 21 | 2 v (e) 3u 1 v (f) v 2 2u

u

v

7. In the figure, the tip of c and the tail of d are both the midpoint of QR. Express c and d in terms of a and b.

b a c d P

Q R 8. If the vectors in the figure satisfy |u| −|v| −1 and u 1 v 1 w −0, what is |w|?

u

v w

9–14 Find a vector a with representation given by the directed line segment AB l. Draw AB l and the equivalent representation starting at the origin. 9. As22, 1d, Bs1, 2d 10. As25, 21d, Bs23, 3d 11. As3, 21d, Bs2, 3d 12. As3, 2d, Bs1, 0d 13. As1, 22, 4d, Bs22, 3, 0d 14. As3, 0, 22d, Bs0, 5, 0d

15–18 Find the sum of the given vectors and illustrate geometrically. 15. k21, 4l, k6, 22l 16. k3, 21l, k21, 5l 17. k3, 0, 1l, k0, 8, 0l 18. k1, 3, 22l, k0, 0, 6l

19–22 Find a 1 b, 4a 1 2b, | a|, and | a 2 b|. 19. a −k23, 4l, b −k9, 21l 20. a −5i 1 3j, b −2i 2 2j 21. a −4i 2 3j 1 2k, b −2i 2 4 k 22. a −k8, 1, 24l, b −k5, 22, 1l

23–25 Find a unit vector that has the same direction as the given vector. 23. k6, 22l 24. 25i 1 3j 2 k 25. 8i 2 j 1 4k

26. Find the vector that has the same direction as k6, 2, 23l but has length 4.

27–28 What is the angle between the given vector and the positive direction of the x-axis? 27. i 1 s3 | j | 28. 8i 1 6j

29. The initial point of a vector v in V2 is the origin and the terminal point is in quadrant II. If v makes an angle 5 y6 with the positive x-axis and | v| −4, find v in component form. 30. If a child pulls a sled through the snow on a level path with a force of 50 N exerted at an angle of 38° above the horizontal, find the horizontal and vertical components of the force.

37. Three forces act on an object. Two of the forces are at an angle of 100° to each other and have magnitudes 25 N and 12 N. The third is perpendicular to the plane of these two forces and has magnitude 4 N. Calculate the magnitude of the force that would exactly counterbalance these three forces.

38. A rower wants to row her kayak across a channel that is 400 m wide and land at a point 250 m upstream from her starting point. She can row (in still water) at 2 mys and the current in the channel flows at 0.5 mys. (a) In what direction should she steer the kayak? (b) How long will the trip take?

39. A pilot is steering a plane in the direction N 45° W at an airspeed (speed in still air) of 290 kmyh. A wind is blowing in the direction S 30° E at a speed of 55 kmyh. Find the true course and the ground speed of the plane. 40. A ship is sailing west at a speed of 32 kmyh and a dog is running due north on the deck of the ship at 4 kmyh. Find the speed and direction of the dog relative to the surface of the water.

41. Find the unit vectors that are parallel to the tangent line to the parabola y −x 2 at the point s2, 4d. 42. (a) Find the unit vectors that are parallel to the tangent line to the curve y −2 sin x at the point s y6, 1d. (b) Find the unit vectors that are perpendicular to the tangent line. (c) Sketch the curve y −2 sin x and the vectors in parts (a) and (b), all starting at s y6, 1d. 43. If A, B, and C are the vertices of a triangle, find

AB l 1 BC | l 1 CA | l 44. Let C be the point on the line segment AB that is twice as far from B as it is from A. If a −OA l, b −OB | l, and c −OC | l, show that c −2 | 3 a 1 1 | 3 b. 45. (a) Draw the vectors a −k3, 2l, b −k2, 21l, and c −k7, 1l. (b) Show, by means of a sketch, that there are scalars s and t such that c −sa 1 tb. (c) Use the sketch to estimate the values of s and t. (d) Find the exact values of s and t.

46. Suppose that a and b are nonzero vectors that are not parallel and c is any vector in the plane determined by a and b. Give a geometric argument to show that c can be written as c −sa 1 tb for suitable scalars s and t. Then give an argument using components. 47. If r −kx, y, zl and r0 −kx0, y0, z0l, describe the set of all points sx, y, zd such that | r 2 r0| −1. 48. If r −kx, yl, r1 −kx1, y1l, and r2 −kx2, y2l, describe the set of all points sx, yd such that | r 2 r1| 1 | r 2 r2| −k, where k . | r1 2 r2|. 31. A quarterback throws a football with angle of elevation 40° and speed 20 mys. Find the horizontal and vertical components of the velocity vector. 32–33 Find the magnitude of the resultant force and the angle it makes with the positive x-axis. 32. 20 N

16 N 45° 0 y

x 30° 33.

300 N 200 N

60° 0 y

x

34. A crane suspends a 500 kg steel beam horizontally by support cables (with negligible weight) attached from a hook to each end of the beam. The support cables each make an angle of 60° with the beam. Find the tension vector in each support cable and the magnitude of each tension.

60° 60°

35. A block-and-tackle pulley hoist is suspended in a warehouse by ropes of lengths 2 m and 3 m. The hoist weighs 350 N. The ropes, fastened at different heights, make angles of 50° and 38° with the horizontal. Find the tension in each rope and the magnitude of each tension.

50° 38°

2 m 3 m

36. The tension vector at each end of a chain has magnitude 25 N (see the figure). What is the weight of the chain?

37° 37°

49. Figure 16 gives a geometric demonstration of Property 2 of vectors. Use components to give an algebraic proof of this fact for the case n −2. 50. Prove Property 5 of vectors algebraically for the case n −3. Then use similar triangles to give a geometric proof. 51. Use vectors to prove that the line joining the midpoints of two sides of a triangle is parallel to the third side and half its length. 52. Corner Reflectors Suppose the three coordinate planes are all mirrored, forming a corner reflector, and a light ray given by the vector a −ka1, a2, a3l first strikes the xz-plane, as shown in the figure. Use the fact that the angle of incidence equals the angle of reflection to show that the direction of the reflected ray is given by b −ka1, 2a2, a3l. Deduce that, after being reflected by all three mutually perpendicular mirrors, the resulting ray is parallel to the initial ray. (Scientists have used this principle, together with laser beams and an array of corner reflectors on the moon, to calculate very precisely the distance from Earth to the moon.)

b a z

x y

In Section 3.11 we stated that a heavy flexible chain or cable suspended between two points at the same height takes the shape of a curve called a catenary (a term reportedly coined by Thomas Jefferson) with equation y −a coshsxyad. Here we use the interpretation of the derivative as the slope of a tangent to derive this equation. Suppose that a chain (or cable) of uniform linear mass density is hanging between two points, as shown in the figure. We place the origin at the vertex of the catenary, and let sx, yd be any point on the curve, x . 0. (By symmetry, if x , 0 we obtain a similar result.)

0 w T¸ T y

x (x, y) w T¸

T

Consider the section of the chain from the origin to sx, yd. The forces that act on the section are the downward gravitational force w and the tensions T0 and T at each end of the section— each of which is tangent to the curve. Because the section of chain is in equilibrium, we know that T0 1 T 1 w −0 1. Let y −f sxd be the equation of the curve and let ssxd be the arc length function (Equation 8.1.5) from the origin to the point sx, yd. Show that T −k|T0|, t ssxdl, where t is the acceleration due to gravity. DISCOVERY PROJECT THE SHAPE OF A HANGING CHAIN
