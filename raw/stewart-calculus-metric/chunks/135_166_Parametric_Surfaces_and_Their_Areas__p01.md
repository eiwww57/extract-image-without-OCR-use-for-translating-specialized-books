# 16.6 Parametric Surfaces and Their Areas

39. This exercise demonstrates a connection between the curl vector and rotations. Let B be a rigid body rotating about the z-axis. The rotation can be described by the vector w −k, where  is the angular speed of B, that is, the tangential speed of any point P in B divided by the distance d from the axis of rotation. Let r −kx, y, zl be the position vector of P. (a) By considering the angle in the figure, show that the velocity field of B is given by v −w 3 r. (b) Show that v −2y i 1  x j. (c) Show that curl v −2w.

0 ¨ P d B w

v z

y

x 40. Maxwell’s equations relating the electric field E and magnetic field H as they vary with time in a region containing no charge and no current can be stated as follows:

div E −0 div H −0

curl E −2 1 | c −H | −t curl H −1 | c −E −t

where c is the speed of light. Use these equations to prove the following: (a) = 3 s= 3 Ed −2 1 c 2 −2E −t 2 (b) = 3 s= 3 Hd −2 1 c 2 −2H −t 2 (c) = 2E −1 c 2 −2E −t 2 [Hint: Use Exercise 31.] (d) = 2H −1 c 2 −2H −t 2 41. We have seen that all vector fields of the form F −=t satisfy the equation curl F −0 and that all vector fields of the form F −curl G satisfy the equation div F −0 (assuming continuity of the appropriate partial derivatives). This suggests the question: are there any equations that all functions of the form f −div G must satisfy? Show that the answer to this question is “no” by proving that every continuous function f on R 3 is the divergence of some vector field.  [Hint: Let Gsx, y, zd −ktsx, y, zd, 0, 0l, where tsx, y, zd −y | 0 fst, y, zd dt.] | x

Parametric Surfaces and Their Areas

So far we have considered special types of surfaces: cylinders, quadric surfaces, graphs of functions of two variables, and level surfaces of functions of three variables. Here we use vector functions to describe more general surfaces, called parametric surfaces, and compute their areas. Then we take the general surface area formula and see how it applies to special surfaces.

■ Parametric Surfaces In much the same way that we describe a space curve by a vector function rstd of a single parameter t, we can describe a surface by a vector function rsu, vd of two param­eters u and v. We suppose that 1 rsu, vd −xsu, vd i 1 ysu, vd j 1 zsu, vd k is a vector-valued function defined on a region D in the uv-plane. So x, y, and z, the component functions of r, are functions of the two variables u and v with domain D. The set of all points sx, y, zd in R 3 such that 2 x −xsu, vd y −ysu, vd z −zsu, vd and su, vd varies throughout D, is called a parametric surface S and Equations 2 are called parametric equations of S. Each choice of u and v gives a point on S; by making 16.6

all choices, we get all of S. In other words, the surface S is traced out by the tip of the position vector rsu, vd as su, vd moves throughout the region D. (See Figure 1.)

0 z

x y S

r(u, √) 0 √

u D (u, √) r

EXAMPLE 1 Identify and sketch the surface with vector equation rsu, vd −2 cos u i 1 v j 1 2 sin u k

SOLUTION The parametric equations for this surface are

x −2 cos u y −v z −2 sin u So for any point sx, y, zd on the surface, we have x 2 1 z2 −4 cos2u 1 4 sin2u −4

This means that vertical cross-sections parallel to the xz-plane (that is, with y constant) are all circles with radius 2. Since y −v and no restriction is placed on v, the surface is a circular cylinder with radius 2 whose axis is the y-axis (see Figure 2). ■

In Example 1 we placed no restrictions on the parameters u and v and so we obtained the entire cylinder. If, for instance, we restrict u and v by writing the parameter domain as 0 < u < y2 0 < v < 3

then x > 0, z > 0, 0 < y < 3, and we get the quarter-cylinder with length 3 illustrated in Figure 3. If a parametric surface S is given by a vector function rsu, vd, then there are two useful families of curves that lie on S, one family with u constant and the other with v constant. These families correspond to vertical and horizontal lines in the uv-plane. If we keep u constant by putting u −u0, then rsu0, vd becomes a vector function of the single parameter v and defines a curve C1 lying on S. (See Figure 4.)

0 z

y x C¡ C™ r

0 D √=√¸ (u ¸, √¸)

u=u¸

u √ FIGURE 1 A parametric surface

0 (0, 0, 2)

(2, 0, 0) x z

y

FIGURE 2

0 (0, 3, 2)

x y z

FIGURE 3

FIGURE 4

Similarly, if we keep v constant by putting v −v0, we get a curve C2 given by rsu, v0d that lies on S. We call these curves grid curves. (In Example 1, for instance, the grid curves obtained by letting u be constant are horizontal lines, whereas the grid curves with v constant are circles.) In fact, when a computer graphs a parametric surface, it sometimes depicts the surface by plotting these grid curves, as we will see in the following example.

EXAMPLE 2 Use a computer to graph the surface rsu, vd −ks2 1 sin vd cos u, s2 1 sin vd sin u, u 1 cos vl

Which grid curves have u constant? Which have v constant?

SOLUTION We graph the portion of the surface with parameter domain 0 < u < 4, 0 < v < 2 in Figure 5. It has the appearance of a spiral tube. To identify the grid curves, we write the corresponding parametric equations:

x −s2 1 sin vd cos u y −s2 1 sin vd sin u z −u 1 cos v

If v is constant, then sin v and cos v are constant, so the parametric equations resemble those of the helix in Example 13.1.4. Thus the grid curves with v constant are the spiral curves in Figure 5. We deduce that the grid curves with u constant must be the curves that look like circles in the figure. Further evidence for this assertion is that if u is kept constant, u −u0, then the equation z −u0 1 cos v shows that the z-values vary from u0 2 1 to u0 1 1. ■

In Examples 1 and 2 we were given a vector equation and asked to graph the corresponding parametric surface. In the following examples, however, we are given the more challenging problem of finding a vector function to represent a given surface. In the rest of this chapter we will often need to do exactly that.

EXAMPLE 3 Find a vector function that represents the plane that passes through the point P0 with position vector r0 and that contains two nonparallel vectors a and b.

SOLUTION If P is any point in the plane, we can get from P0 to P by moving a certain distance in the direction of a and another distance in the direction of b. So there are scalars u and v such that P0 P A −ua 1 vb. (Figure 6 illustrates how this works, by means of the Parallelogram Law, for the case where u and v are positive. See also Exercise 12.2.46.) If r is the position vector of P, then

r −OP0 A 1 P0 P A −r0 1 ua 1 vb

So the vector equation of the plane can be written as

rsu, vd −r0 1 ua 1 vb

where u and v are real numbers. If we write r −kx, y, zl, r0 −kx0, y0, z0l, a −ka1, a2, a3l, and b −kb1, b2, b3l, then we can write the parametric equations of the plane through the point sx0, y0, z0d as follows:

x −x0 1 ua1 1 vb1 y −y0 1 ua2 1 vb2 z −z0 1 ua3 1 vb3 ■

EXAMPLE 4 Find a parametric representation of the sphere x 2 1 y 2 1 z2 −a 2 z

√ constant

u constant

y x FIGURE 5

P

ua P¸ √b

a b

FIGURE 6

SOLUTION The sphere has a simple representation −a in spherical coordinates, so let’s choose the angles  and in spherical coordinates as the parameters (see Section 15.8). Then, putting −a in the equations for conversion from spherical to rectangular coordinates (Equations 15.8.1), we obtain

x −a sin  cos y −a sin  sin z −a cos  as the parametric equations of the sphere. The corresponding vector equation is rs, d −a sin  cos i 1 a sin  sin j 1 a cos  k We have 0 <  < and 0 < < 2, so the parameter domain is the rectangle D −f0, g 3 f0, 2g. The grid curves with  constant are the circles of constant latitude (including the equator). The grid curves with constant are the meridians (semi­circles), which connect the north and south poles (see Figure 7).

0 2π ¨

˙ k

c π D ˙=c

¨=k ˙=c

¨=k 0 z

x y r

 ■

NOTE We saw in Example 4 that the grid curves for a sphere are curves of constant latitude or constant longitude. For a general parametric surface we are really making a map and the grid curves are similar to lines of latitude and longitude. Describing a point on a parametric surface (like the one in Figure 5) by giving specific values of u and v is like giving the latitude and longitude of a point.

FIGURE 8 FIGURE 9

EXAMPLE 5 Find a parametric representation for the cylinder x 2 1 y 2 −4 0 < z < 1 SOLUTION The cylinder has a simple representation r −2 in cylindrical coordinates, so we choose as parameters and z in cylindrical coordinates. Then the parametric equations of the cylinder are

x −2 cos y −2 sin z −z where 0 < < 2 and 0 < z < 1. In vector notation, rs , zd −2 cos i 1 2 sin j 1 z k FIGURE 7

One of the uses of parametric surfaces is in com­ puter graphics. Figure 8 shows the result of trying to graph the sphere x 2 1 y 2 1 z2 −1 by solving the equation for z and graphing the top and bottom hemispheres separately. Part of the sphere appears to be missing because of the rectangular grid sys­ tem used by the software. The much better picture in Figure 9 was produced by a computer using the parametric equations found in Example 4.

and the vector function r maps the parameter domain D −hs , zd | 0 < < 2, 0 < z < 1j to a cylinder, as shown in Figure 10.

r z

y

x 1

z=k

¨=c 0 ¨ z

k

c 2π 1

D

 ■

EXAMPLE 6 Find a vector function that represents the elliptic paraboloid z −x 2 1 2y 2. SOLUTION If we regard x and y as parameters, then the parametric equations are simply x −x y −y z −x 2 1 2y 2

and the vector equation is

rsx, yd −x i 1 y j 1 sx 2 1 2y 2d k ■

In general, a surface given as the graph of a function of x and y, that is, with an equation of the form z −fsx, yd, can always be regarded as a parametric surface by taking x and y as parameters and writing the parametric equations as

x −x y −y z −fsx, yd

Parametric representations (also called parametrizations) of surfaces are not unique. The next example shows two ways to parametrize a cone.

EXAMPLE 7 Find a parametric representation for the surface z −2sx 2 1 y 2 , that is, the top half of the cone z2 −4x 2 1 4y 2. SOLUTION 1 One possible representation is obtained by choosing x and y as parameters: x −x y −y z −2sx 2 1 y 2

So the vector equation is

rsx, yd −x i 1 y j 1 2sx 2 1 y 2 k

SOLUTION 2 Another representation results from choosing as parameters the polar coordinates r and . A point sx, y, zd on the cone satisfies x −r cos , y −r sin , and z −2sx 2 1 y 2 −2r. So a vector equation for the cone is rsr, d −r cos i 1 r sin j 1 2r k

where r > 0 and 0 < < 2. ■ FIGURE 10

For some purposes the parametric representations in Solutions 1 and 2 of Example 7 are equally good, but Solution 2 might be preferable in certain situations. If we are interested only in the part of the cone that lies below the plane z −1, for instance, all we have to do in Solution 2 is change the parameter domain to

D −hsr, d | 0 < r < 1 2 , 0 < < 2j

Then the vector function r maps the region D to the half-cone shown in Figure 11.

r

0 ¨ r

k

c 2π 1 2

D z

y

x r=k ¨=c 1

■ Surfaces of Revolution Surfaces of revolution can be represented parametrically. For instance, let’s consider the surface S obtained by rotating the curve y −fsxd, a < x < b, about the x-axis, where fsxd > 0. Let be the angle of rotation as shown in Figure 12. If sx, y, zd is a point on S, then

3 x −x y −fsxd cos z −fsxd sin

Therefore we take x and as parameters and regard Equations 3 as parametric equations of S. The parameter domain is given by a < x < b, 0 < < 2.

EXAMPLE 8 Find parametric equations for the surface generated by rotating the curve y −sin x, 0 < x < 2, about the x-axis. Use these equations to graph the surface of revolution.

SOLUTION From Equations 3, the parametric equations are

x −x y −sin x cos z −sin x sin

and the parameter domain is 0 < x < 2, 0 < < 2. Using a computer to plot these equations, we obtain the graph in Figure 13. ■

We can adapt Equations 3 to represent a surface obtained through revolution about the y- or z-axis (see Exercise 30).

■ Tangent Planes We now find the tangent plane to a parametric surface S traced out by a vector function

rsu, vd −xsu, vd i 1 ysu, vd j 1 zsu, vd k

at a point P0 with position vector rsu0, v0d. If we keep u constant by putting u −u0, then rsu0, vd becomes a vector function of the single parameter v and defines a grid curve C1 FIGURE 11

0 z

y

x ¨ z x (x, y, z) y=ƒ

ƒ ƒ

FIGURE 12

z y

x

FIGURE 13

lying on S. (See Figure 14.) The tangent vector to C1 at P0 is obtained by taking the partial derivative of r with respect to v:

4 rv −−x | −v su0, v0d i 1 −y | −v su0, v0d j 1 −z −v su0, v0d k

0 z

y x C¡

C™ ru r√ P¸

0 u D √=√¸ (u¸, √¸)

u=u¸ √

r

Similarly, if we keep v constant by putting v −v0, we get a grid curve C2 given by rsu, v0d that lies on S, and its tangent vector at P0 is

5 ru −−x | −u su0, v0d i 1 −y | −u su0, v0d j 1 −z −u su0, v0d k If ru 3 rv is never 0, then the surface S is called smooth (it has no “corners”). For a smooth surface, the tangent plane is the plane that contains the tangent vectors ru and rv, and the vector ru 3 rv is a normal vector to the tangent plane.

EXAMPLE 9 Find the tangent plane to the surface with parametric equations x −u 2, y −v2, z −u 1 2v at the point s1, 1, 3d. SOLUTION We first compute the tangent vectors:

ru −−x | −u i 1 −y | −u j 1 −z −u k −2u i 1 k

rv −−x | −v i 1 −y | −v j 1 −z −v k −2v j 1 2 k

Thus a normal vector to the tangent plane is ru 3 rv −Z i 2u 0 j 0 2v k 1 2 Z −22v i 2 4u j 1 4uv k Notice that the point s1, 1, 3d corresponds to the parameter values u −1 and v −1, so the normal vector there is 22 i 2 4 j 1 4 k

Therefore an equation of the tangent plane at s1, 1, 3d is

22sx 2 1d 2 4sy 2 1d 1 4sz 2 3d −0 or | x 1 2y 2 2z 1 3 −0 | ■ FIGURE 14

Figure 15 shows the self-intersecting surface in Example 9 and its tangent plane at s1, 1, 3d.

z

x y (1, 1, 3)

FIGURE 15

■ Surface Area Now we define the surface area of a general parametric surface given by Equation 1. For simplicity we start by considering a surface S whose parameter domain D is a rectangle, and we divide it into subrectangles Rij . Let’s choose sui*, vj*d to be the lower left corner of Rij . (See Figure 16.)

0 y z

x Pij Sij r

(u*i, √*j) u 0 √

Îu Rij

Î√ D

S

The part Sij of the surface S that corresponds to Rij is called a patch and has the point Pij with position vector rsui*, vj*d as one of its corners. Let ru* −rusui*, vj*d and rv* −rvsui*, vj*d be the tangent vectors at Pij as given by Equations 5 and 4. Figure 17(a) shows how the two edges of the patch that meet at Pij can be approximated by vectors. These vectors, in turn, can be approximated by the vectors Du ru* and Dv rv* because partial derivatives can be approximated by difference quotients. So we approxi­mate Sij by the parallelogram determined by the vectors Du ru* and Dv rv*. This parallelogram is shown in Figure 17(b) and lies in the tangent plane to S at Pij. The area of this parallelogram is |sDu ru*d 3 sDv rv*d| −|ru* 3 rv*| Du Dv and so an approximation to the area of S is

o m

i−1 o n

j−1 |ru* 3 rv*| Du Dv

Our intuition tells us that this approximation gets better as we increase the number of subrectangles, and we recognize the double sum as a Riemann sum for the double integral yyD |ru 3 rv| du dv. This motivates the following definition.

6

and S is covered just once as su, vd ranges throughout the parameter domain D, then the surface area of S is

AsSd −y Dy |ru 3 rv| dA

where ru −−x | −u i 1 −y | −u j 1 −z | −u k rv −−x | −v i 1 −y | −v j 1 −z −v k FIGURE 16 The image of the subrectangle Rij is the patch Sij.

(b) (a) Pij Sij

Î√ r*√ Îu r*u

FIGURE 17 Approximating a patch by a parallelogram Definition If a smooth parametric surface S is given by the equation rsu, vd −xsu, vd i 1 ysu, vd j 1 zsu, vd k su, vd [ D

EXAMPLE 10 Find the surface area of a sphere of radius a. SOLUTION In Example 4 we found the parametric representation

x −a sin  cos y −a sin  sin z −a cos  where the parameter domain is D −hs, d | 0 <  < , 0 < < 2j We first compute the cross product of the tangent vectors: r 3 r −Z i | j | k −x − −y − −z − −x − −y − −z − Z −Z i a cos  cos 2a sin  sin j a cos  sin a sin  cos k 2a sin  0 Z

−a 2 sin2 cos i 1 a 2 sin2 sin j 1 a 2 sin  cos  k Thus |r 3 r | −sa 4 sin 4 cos 2 1 a 4 sin 4 sin 2 1 a 4 sin 2 cos 2 −sa 4 sin 4 1 a 4 sin 2 cos 2 −a 2ssin 2 −a 2 sin  since sin  > 0 for 0 <  < . Therefore, by Definition 6, the area of the sphere is A −y | Dy |r 3 r |dA −y | 0 y | 2 0 a 2 sin  d d

−a 2 y | 0 d y | 2 0 sin  d −a 2s2d2 −4a 2 ■

■ Surface Area of the Graph of a Function For the special case of a surface S with equation z −fsx, yd, where sx, yd lies in D and f has continuous partial derivatives, we take x and y as parameters. The parametric equations are x −x y −y z −fsx, yd

so rx −i 1S −f −xD k ry −j 1S −f −yD k and

7 rx 3 ry −Z i | j | k

1 0 −f −x

0 1 −f −y Z −2 −f −x i 2 −f −y j 1 k

Thus we have

8 |rx 3 ry| −ÎS −f −xD 2 1S −f −yD 2 1 1 −Î1 1S −z −xD 2 1S −z −yD 2

and the surface area formula in Definition 6 becomes

9 AsSd −y Dy Î1 1S −z −xD 2 1S −z −yD 2 dA

EXAMPLE 11 Find the area of the part of the paraboloid z −x 2 1 y 2 that lies under the plane z −9. SOLUTION The plane intersects the paraboloid in the circle x 2 1 y 2 −9, z −9. Therefore the given surface lies above the disk D with center the origin and radius 3. (See Figure 18.) Using Formula 9, we have

A −y Dy Î1 1S −z −xD 2 1S −z −yD 2 dA

−y Dy s1 1 s2xd 2 1 s2yd 2 dA −y Dy s1 1 4sx 2 1 y 2d dA Converting to polar coordinates, we obtain

A −y | 0 y | 2 | 0 s1 1 4r 2 r dr d −y | 3 | 0 d y | 2 | 3 0 rs1 1 4r 2 dr

−2(1 | 8)2 | 3s1 1 4r 2d3y2g0 | 3 − | 6 (37s37 2 1) |  ■

The question remains whether our definition of surface area (6) is consistent with the surface area formula from single-variable calculus (8.2.4). We consider the surface S obtained by rotating the curve y −fsxd, a < x < b, about the x-axis, where fsxd > 0 and f9 is continuous. From Equations 3 we know that parametric equations of S are x −x y −fsxd cos z −fsxd sin a < x < b 0 < < 2 To compute the surface area of S we need the tangent vectors

rx −i 1 f9sxd cos j 1 f9sxd sin k

r −2fsxd sin j 1 fsxd cos k

Thus rx 3 r −Z i | j | k 1 | f9sxd cos | f9sxd sin 0 2fsxd sin fsxd cos Z −fsxd f9sxd i 2 fsxd cos j 2 fsxd sin k and so |rx 3 r | −sf fsxdg2f f9sxdg2 1 f fsxdg2 cos2 1 f fsxdg2 sin2 −sf fsxdg2f1 1 f f9sxdg2g −fsxds1 1 f f9sxdg2 Notice the similarity between the surface area formula in Equation 9 and the arc length formula L −y b

a Î1 1S dy dxD 2 dx

from Section 8.1.

9

x z

y 3 D

FIGURE 18

because fsxd > 0. Therefore the area of S is A −y Dy |rx 3 r | dA −y | 0 y | 2 | b a fsxds1 1 f f9sxdg2 dx d −2 y b a fsxds1 1 f f9sxdg2 dx

This is precisely the formula that was used to define the area of a surface of revolution in single-variable calculus (8.2.4).

16.6 Exercises

1–2 Determine whether the points P and Q lie on the given surface. 1. rsu, vd −ku 1 v, u 2 2v, 3 1 u 2 vl Ps4, 25, 1d, Qs0, 4, 6d 2. rsu, vd −k1 1 u 2 v, u 1 v 2, u 2 2 v 2l Ps1, 2, 1d, Qs2, 3, 3d

3–6 Identify the surface with the given vector equation. 3. rsu, vd −su 1 vd i 1 s3 2 vd j 1 s1 1 4u 1 5vd k 4. rsu, vd −u 2 i 1 u cos v j 1 u sin v k 5. rss, td −ks cos t, s sin t, sl 6. rss, td −k3 cos t, s, sin tl, 21 < s < 1

7–12 Use a computer to graph the parametric surface. Indicate on the graph which grid curves have u constant and which have v constant. 7. rsu, vd −ku 2, v 2, u 1 vl, 21 < u < 1, 21 < v < 1 8. rsu, vd −ku, v 3, 2vl, 22 < u < 2, 22 < v < 2 9. rsu, vd −ku 3, u sin v, u cos vl, 21 < u < 1, 0 < v < 2 10. rsu, vd −ku, sinsu 1 vd, sin vl, 2 < u < , 2 < v < 11. x −sin v, y −cos u sin 4v, z −sin 2u sin 4v, 0 < u < 2, 2y2 < v < y2 12. x − cos u, y −sin u sin v, z −cos v, 0 < u < 2, 0 < v < 2

13–18 Match the equations with the graphs labeled I–VI and give reasons for your answers. Determine which families of grid curves have u constant and which have v constant. 13. rsu, vd −u cos v i 1 u sin v j 1 v k ; 14. rsu, vd −uv 2 i 1 u 2v j 1 su 2 2 v 2d k 15. rsu, vd −su 3 2 ud i 1 v 2 j 1 u 2 k 16. x −s1 2 uds3 1 cos vd cos 4u, y −s1 2 uds3 1 cos vd sin 4u, z −3u 1 s1 2 ud sin v 17. x −cos3u cos3v, y −sin3u cos3v, z −sin3v 18. x −sin u, y −cos u sin v, z −sin v

x y z z

x y III

V

x y z IV I II

VI z

x y

z

x

y z

x y

33–36 Find an equation of the tangent plane to the given parametric surface at the specified point. 33. x −u 1 v, y −3u2, z −u 2 v; s2, 3, 0d 34. x −u2 1 1, y −v 3 1 1, z −u 1 v; s5, 2, 3d

35. rsu, vd −u cos v i 1 u sin v j 1 v k; u −1, v −y3

36. rsu, vd −sin u i 1 cos u sin v j 1 sin v k; u −y6, v −y6

37–38 Find an equation of the tangent plane to the given parametric surface at the specified point. Graph the surface and the tangent plane. 37. rsu, vd −u2 i 1 2u sin v j 1 u cos v k; u −1, v −0 38. rsu, vd −s1 2 u2 2 v2d i 2 v j 2 u k; s21, 21, 21d

39–50 Find the area of the surface. 39. The part of the plane 3x 1 2y 1 z −6 that lies in the first octant

40. The part of the plane with vector equation rsu, vd −ku 1 v, 2 2 3u, 1 1 u 2 vl that is given by 0 < u < 2, 21 < v < 1

41. The part of the plane x 1 2y 1 3z −1 that lies inside the cylinder x 2 1 y2 −3 42. The part of the cone z −sx 2 1 y2 that lies between the plane y −x and the cylinder y −x 2 43. The surface z −2 3sx 3y2 1 y 3y2d, 0 < x < 1, 0 < y < 1 44. The part of the surface z −4 2 2x 2 1 y that lies above the triangle with vertices s0, 0d, s1, 0d, and s1, 1d

45. The part of the surface z −xy that lies within the cylinder x 2 1 y 2 −1 46. The part of the surface x −z 2 1 y that lies between the planes y −0, y −2, z −0, and z −2 47. The part of the paraboloid y −x 2 1 z 2 that lies within the cylinder x 2 1 z 2 −16

48. The helicoid (or spiral ramp) with vector equation rsu, vd −u cos v i 1 u sin v j 1 v k, 0 < u < 1, 0 < v <

49. The surface with parametric equations x −u2, y −uv, z −1 2v 2, 0 < u < 1, 0 < v < 2 50. The part of the sphere x 2 1 y2 1 z 2 −b2 that lies inside the cylinder x 2 1 y 2 −a 2, where 0 , a , b

51. If the equation of a surface S is z −f sx, yd, where x 2 1 y 2 < R 2, and you know that | fx | < 1 and | fy| < 1, what can you say about AsSd? ; 19–26 Find a parametric representation for the surface. 19. The plane through the origin that contains the vectors i 2 j and j 2 k 20. The plane that passes through the point s0, 21, 5d and contains the vectors k2, 1, 4l and k23, 2, 5 l 21. The part of the hyperboloid 4x 2 2 4y2 2 z2 −4 that lies in front of the yz-plane 22. The part of the ellipsoid x 2 1 2y 2 1 3z2 −1 that lies to the left of the xz-plane 23. The part of the sphere x 2 1 y 2 1 z2 −4 that lies above the cone z −sx 2 1 y 2 24. The part of the cylinder x 2 1 z 2 −9 that lies above the xy-plane and between the planes y −24 and y −4 25. The part of the sphere x 2 1 y 2 1 z 2 −36 that lies between the planes z −0 and z −3s3 26. The part of the plane z −x 1 3 that lies inside the cylinder x 2 1 y 2 −1

27–28 Use a computer to produce a graph that looks like the given one. 27. 28. 3

0

_3 _3 0 0 5 z

y x 0

_1 _1 1 0 1 0 _1 z

y x

29. Find parametric equations for the surface obtained by rotating the curve y −1ys1 1 x 2d, 22 < x < 2, about the x-axis and use them to graph the surface. 30. Find parametric equations for the surface obtained by rotating the curve x −1yy, y > 1, about the y-axis and use them to graph the surface. 31. (a) What happens to the spiral tube in Example 2 (see Fig­ ure 5) if we replace cos u by sin u and sin u by cos u ? (b) What happens if we replace cos u by cos 2u and sin u by sin 2u ? 32. The surface with parametric equations x −2 cos 1 r coss y2d y −2 sin 1 r coss y2d z −r sins y2d where 21 2 < r < 1 2 and 0 < < 2, is called a Möbius strip. Graph this surface with several viewpoints. What is unusual about it? ;

;

;

;

;
