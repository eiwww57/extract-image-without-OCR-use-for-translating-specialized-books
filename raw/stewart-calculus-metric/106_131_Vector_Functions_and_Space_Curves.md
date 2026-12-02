# 13.1 Vector Functions and Space Curves

Vector Functions and Space Curves ■ Vector-Valued Functions In general, a function is a rule that assigns to each element in the domain an element in the range. A vector-valued function, or vector function, is simply a function whose domain is a set of real numbers and whose range is a set of vectors. We are most interested in vector functions r whose values are three-dimensional vectors. This means that for every number t in the domain of r there is a unique vector in V3 denoted by rstd. If fstd, tstd, and hstd are the components of the vector rstd, then f, t, and h are real-valued functions called the component functions of r and we can write

rstd −k f std, tstd, hstdl −fstd i 1 tstd j 1 hstd k

We use the letter t to denote the independent variable because it represents time in most applications of vector functions.

EXAMPLE 1 If rstd −kt 3, lns3 2 td, st l then the component functions are

fstd −t 3 tstd −lns3 2 td hstd −st By our usual convention, the domain of r consists of all values of t for which the expression for rstd is defined. The expressions t 3, lns3 2 td, and st are all defined when 3 2 t . 0 and t > 0. Therefore the domain of r is the interval f0, 3d. ■

■ Limits and Continuity The limit of a vector function r is defined by taking the limits of its component functions as follows.

1 If rstd −k fstd, tstd, hstdl, then

t l a rstd −klim | lim | t l a fstd, lim | t l a tstd, lim | t l a hstdl

provided the limits of the component functions exist. If lim t la rstd −L, this definition is equivalent to saying that the length and direction of the vector rstd approach the length and direction of the vector L.

Equivalently, we could have used an «- definition (see Exercise 62). Limits of vector functions obey the same rules as limits of real-valued functions (see Exercise 61).

EXAMPLE 2 Find lim t l 0 rstd, where rstd −s1 1 t 3d i 1 te2t j 1 sin t t k.

SOLUTION According to Definition 1, the limit of r is the vector whose components are the limits of the component functions of r:

lim t l 0 rstd −flim t l 0 s1 1 t 3dg i 1 flim t l 0 te2tg j 1Flim t l 0 sin t t G k −i 1 k (by Equation 3.3.5) ■ 13.1

A vector function r is continuous at a if

lim t l a rstd −rsad In view of Definition 1, we see that r is continuous at a if and only if its component functions f, t, and h are continuous at a.

■ Space Curves There is a close connection between continuous vector functions and space curves. Suppose that f, t, and h are continuous real-valued functions on an interval I. Then the set C of all points sx, y, zd in space, where

2 x −fstd y −tstd z −hstd and t varies throughout the interval I, is called a space curve. The equations in (2) are called parametric equations of C and t is called a parameter. We can think of C as being traced out by a moving particle whose position at time t is s fstd, tstd, hstdd. If we now consider the vector function rstd −k fstd, tstd, hstdl, then rstd is the position vector of the point Ps fstd, tstd, hstdd on C. Thus any continuous vector function r defines a space curve C that is traced out by the tip of the moving vector rstd, as shown in Figure 1.

EXAMPLE 3 Describe the curve defined by the vector function rstd −k1 1 t, 2 1 5t, 21 1 6t l SOLUTION The corresponding parametric equations are

x −1 1 t y −2 1 5t z −21 1 6t

which we recognize from Equations 12.5.2 as parametric equations of a line passing through the point s1, 2, 21d and parallel to the vector k1, 5, 6l. Alternatively, we could observe that the function can be written as r −r0 1 tv, where r0 −k1, 2, 21l and v −k1, 5, 6l, and this is the vector equation of a line as given by Equation 12.5.1. ■

Plane curves can also be represented in vector notation. For instance, the curve given by the parametric equations x −t 2 2 2t and y −t 1 1 (see Example 10.1.1) could also be described by the vector equation rstd −kt 2 2 2t, t 1 1l −st 2 2 2td i 1 st 1 1d j where i −k1, 0l and j −k0, 1l.

EXAMPLE 4 Sketch the curve whose vector equation is rstd −cos t i 1 sin t j 1 t k SOLUTION The parametric equations for this curve are

x −cos t y −sin t z −t Since x 2 1 y 2 −cos2t 1 sin2t −1 for all values of t, the curve must lie on the circular cylinder x 2 1 y 2 −1. The point sx, y, zd lies directly above the point sx, y, 0d, which moves counterclockwise around the circle x 2 1 y 2 −1 in the xy-plane. (The projection of the curve onto the xy-plane has vector equation rstd −kcos t, sin t, 0l. See Example 10.1.2.) Since z −t, the curve spirals upward around the cylinder as t increases. The curve, shown in Figure 2, is called a helix. ■ C

0 z

x y P{f(t), g(t), h(t)}

r(t)=kf(t), g(t), h(t)l

FIGURE 1 C is traced out by the tip of a moving position vector rstd.

”0, 1, ’ π 2

(1, 0, 0) z

x y

FIGURE 2

The corkscrew shape of the helix in Example 4 is familiar from its occurrence in coiled springs. It also occurs in the model of DNA (deoxyribonucleic acid, the genetic material of living cells). In 1953 James Watson and Francis Crick showed that the structure of the DNA molecule is that of two linked, parallel helixes that are intertwined as in Figure 3.

In Examples 3 and 4 we were given vector equations of curves and asked for a geometric description or sketch. In the next three examples we are given a geometric description of a curve and are asked to find parametric equations for the curve.

EXAMPLE 5 Find a vector equation and parametric equations for the line segment that joins the point Ps1, 3, 22d to the point Qs2, 21, 3d. SOLUTION In Section 12.5 we found a vector equation for the line segment that joins the tip of the vector r 0 to the tip of the vector r1:

rstd −s1 2 tdr 0 1 tr1 0 < t < 1

(See Equation 12.5.4.) Here we take r 0 −k1, 3, 22l and r1 −k2, 21, 3l to obtain a vector equation of the line segment from P to Q:

rstd −s1 2 td k1, 3, 22l 1 tk2, 21, 3l 0 < t < 1

or rstd −k1 1 t, 3 2 4t, 22 1 5tl 0 < t < 1

The corresponding parametric equations are

x −1 1 t y −3 2 4t z −22 1 5t 0 < t < 1 ■

EXAMPLE 6 Find a vector function that represents the curve of intersection of the cylinder x 2 1 y 2 −1 and the plane y 1 z −2. SOLUTION Figure 5 shows how the plane and the cylinder intersect, and Figure 6 shows the curve of intersection C, which is an ellipse.

C (0, _1, 3)

(1, 0, 2) (_1, 0, 2)

(0, 1, 1) y+z=2

≈+¥=1 z

y 0

x | y | x z

FIGURE 5 FIGURE 6 FIGURE 3 A double helix

FIGURE 4 Q(2, _1, 3)

P(1, 3, _2) z

x y Figure 4 shows the line segment PQ in Example 5.

The projection of C onto the xy-plane is the circle x 2 1 y 2 −1, z −0. So we know from Example 10.1.2 that we can write

x −cos t y −sin t 0 < t < 2 From the equation of the plane, we have

z −2 2 y −2 2 sin t So we can write parametric equations for C as

x −cos t y −sin t z −2 2 sin t 0 < t < 2 The corresponding vector equation is rstd −cos t i 1 sin t j 1 s2 2 sin td k 0 < t < 2 This equation is called a parametrization of the curve C. The arrows in Figure 6 indicate the direction in which C is traced as the parameter t increases. ■

EXAMPLE 7 Find parametric equations for the curve of intersection of the paraboloid 4y −x 2 1 z 2 and the plane y −x . SOLUTION Because any point on the curve C of intersection satisfies the equations of both surfaces, we can substitute y −x into the equation of the paraboloid, giving 4x −x 2 1 z 2. Completing the square in x gives sx 2 2d2 1 z 2 −4, so C must be contained in the circular cylinder sx 2 2d2 1 z 2 −4, and the projection of C onto the xz-plane is the circle sx 2 2d2 1 z 2 −4, y −0 [with center s2, 0, 0d and radius 2]. From Example 10.1.4, we can write x −2 1 2 cos t, z −2 sin t, 0 < t < 2 , and because y −x , parametric equations for C are x −2 1 2 cos t y −2 1 2 cos t z −2 sin t 0 < t < 2 ■

■ Using Technology to Draw Space Curves Space curves are inherently more difficult to draw by hand than plane curves; for an accurate representation we need to use technology. For instance, Figure 8 shows a computer-generated graph of the curve with parametric equations x −s4 1 sin 20td cos t y −s4 1 sin 20td sin t z −cos 20t It’s called a toroidal spiral because it lies on a torus. Another interesting curve, the trefoil knot, with equations x −s2 1 cos 1.5td cos t y −s2 1 cos 1.5td sin t z −sin 1.5t is graphed in Figure 9. It wouldn’t be easy to plot either of these curves by hand.

FIGURE 9 A trefoil knot z

x y z

x y

FIGURE 8 A toroidal spiral y=x 4y=≈+z@ z

y

x

FIGURE 7 Figure 7 shows the surfaces of Example 7 and their curve of intersection.

Even when a computer is used to draw a space curve, optical illusions make it difficult to get a good impression of what the curve really looks like. (This is especially true in Figure 9. See Exercise 60.) The next example shows how to cope with this problem.

EXAMPLE 8 Use a calculator or computer to draw the curve with vector equation rstd −kt, t 2, t 3l. This curve is called a twisted cubic. SOLUTION We start by plotting the curve with parametric equations x −t, y −t 2, z −t 3 for 22 < t < 2. The result is shown in Figure 10(a), but it’s hard to see the true nature of the curve from that graph alone. Some three-dimensional graphing software allows the user to enclose a curve or surface in a box instead of displaying the coordinate axes. When we look at the same curve in a box in Figure 10(b), we have a much clearer picture of the curve. We can see that it climbs from a lower corner of the box to the upper corner nearest us, and it twists as it climbs.

x z

y 2 _2

2 4 6

_6

4 2 0

2 0 _6 _2 6 0

y z

x _6 6

0 z

4 2 0 2 0 _2 y x

2 _2

0 x _1

1

0 | 1 | 2 | 3 | 4 y _8 8

0 z 4

_4

2 | 1 | 0 | _1 | _2 x _8 8

0 z 4

_4

0 | 1 | 2 | 3 | 4 y (a) | (b) | (c)

(d) | (e) | (f)

FIGURE 10 Views of the twisted cubic

We get an even better idea of the curve when we view it from different vantage points. Part (c) shows the result of rotating the box to give another viewpoint. Parts (d), (e), and (f ) show the views we get when we look directly at a face of the box. In par­- ticular, part (d) shows the view from directly above the box. It is the projection of the curve onto the xy-plane, namely, the parabola y −x 2. Part (e) shows the projection onto the xz-plane, the cubic curve z −x 3. It’s now obvious why the given curve is called a twisted cubic. ■

Another method of visualizing a space curve is to draw it on a surface. For instance, the twisted cubic in Example 8 lies on the parabolic cylinder y −x 2. (Eliminate the parameter from the first two parametric equations, x −t and y −t 2.) Figure 11 shows both the cylin­der and the twisted cubic, and we see that the curve moves upward through the origin along the surface of the cylinder. We also used this method in Example 4 to visualize the helix lying on the circular cylinder (see Figure 2). z

x y

FIGURE 11

A third method for visualizing the twisted cubic is to realize that it also lies on the cylin­der z −x 3. So it can be viewed as the curve of intersection of the cylinders y −x 2 and z −x 3. (See Figure 12.)

z

x y

We have seen that an interesting space curve, the helix, occurs in the model of DNA. Another notable example of a space curve in science is the trajectory of a positively charged particle in orthogonally oriented electric and magnetic fields E and B. Depending on the initial velocity given the particle at the origin, the path of the particle is either a space curve whose projection onto the horizontal plane is the cycloid we studied in Section 10.1 [Figure 13(a)] or a curve whose projection is the trochoid investigated in Exercise 10.1.49 [Figure 13(b)].

(a) r(t) = kt-sin t, 1-cos t, tl B

E

t (b) r(t) = kt- sin t, 1- cos t, tl 3 2 3 2 B

E

t FIGURE 14

For further details concerning the physics involved and animations of the trajectories of the particles, see the following websites: ● www.physics.ucla.edu/plasma-exp/Beam/ ● www.phy.ntnu.edu.tw/ntnujava/index.php?topic=36 FIGURE 12 Some graphing software provides us with a clearer picture of a space curve by enclosing it in a tube. Such a plot enables us to see whether one part of a curve passes in front of or behind another part of the curve. For example, Figure 14 shows the curve of Fig­ ure 13(b) as rendered by the tubeplot command in Maple.

FIGURE 13 Motion of a charged particle in orthogonally oriented electric and magnetic fields

13.1 Exercises

1–2 Find the domain of the vector function. 1. rstd −Klnst 1 1d, t s9 2 t2, 2 tL 2. rstd −cos t i 1 ln t j 1 1 t 2 2 k 3–6 Find the limit.

3. lim t l 0 Se23t i 1 t 2 sin2t j 1 cos 2t kD

4. lim t l 1 S t 2 2 t t 2 1 i 1 st 1 8 j 1 sin t ln t kD

5. lim tl ` K 1 1 t 2 1 2 t 2, tan21t, 1 2 e22t t L 6. lim tl ` Kte2t, t 3 1 t 2t 3 2 1, t sin 1 tL

7–16 Sketch the curve with the given vector equation. Indicate with an arrow the direction in which t increases. 7. rstd −k2cos t, tl 8. rstd −kt 2 2 1, tl

9. rstd −k3 sin t, 2 cos tl 10. rstd −e t i 1 e2t j

11. rstd −kt, 2 2 t, 2tl

12. rstd −ksin t, t, cos tl

13. rstd −k3, t, 2 2 t 2l

14. rstd −2 cos t i 1 2 sin t j 1 k

15. rstd −t 2 i 1 t 4 j 1 t 6 k

16. rstd −cos t i 2 cos t j 1 sin t k

17–18 Draw the projection of the curve onto the given plane. 17. rstd −kt 2, t 3, t 23l, yz-plane 18. rstd −kt 1 1, 3t 1 1, cossty2dl, xy-plane

19–20 Draw the projections of the curve onto the three coordinate planes. Use these projections to help sketch the curve. 19. rstd −kt, sin t, 2 cos tl 20. rstd −kt, t, t 2l

21–24 Find a vector equation and parametric equations for the line segment that joins P to Q. 21. Ps22, 1, 0d, Qs5, 2, 23d

22. Ps0, 0, 0d, Qs27, 4, 6d

23. Ps3.5, 21.4, 2.1d, Qs1.8, 0.3, 2.1d

24. Psa, b, cd, Qsu, v, wd

25–30 Match the parametric equations with the graphs (labeled I–VI). Give reasons for your choices. 25. x −t cos t, y −t, z −t sin t, t > 0

26. x −cos t, y −sin t, z −1ys1 1 t 2d

27. x −t, y −1ys1 1 t 2d, z −t 2

28. x −cos t, y −sin t, z −cos 2t

29. x −cos 8t, y −sin 8t, z −e 0.8t, t > 0 30. x −cos2 t, y −sin2 t, z −t

III IV II

V | z | VI

x y y z

x z

x y

y x z

x y z I

x y z

31–34 Find an equation of the plane that contains the curve with the given vector equation. 31. rstd −kt, 4, t 2l 32. rstd −kt, t 2, tl

33. rstd −ksin t, cos t, 2cos tl

34. rstd −k2t, sin t, t 1 1l

35. Show that the curve with parametric equations x −t cos t, y −t sin t, z −t lies on the cone z2 −x 2 1 y 2, and use this fact to help sketch the curve. 36. Show that the curve with parametric equations x −sin t, y −cos t, z −sin2t is the curve of intersection of the surfaces z −x 2 and x 2 1 y 2 −1. Use this fact to help sketch the curve. 37. Find three different surfaces that contain the curve rstd −2t i 1 e t j 1 e 2t k 38. Find three different surfaces that contain the curve rstd −t 2 i 1 ln t j1 s1ytd k 39. At what points does the curve rstd −t i 1 s2t 2 t 2d k intersect the paraboloid z −x 2 1 y 2 ? 40. At what points does the helix rstd −ksin t, cos t, tl intersect the sphere x 2 1 y 2 1 z2 −5?

56. Try to sketch by hand the curve of intersection of the parabolic cylinder y −x 2 and the top half of the ellipsoid x 2 1 4y 2 1 4z2 −16. Then find parametric equations for this curve and use these equations and a computer to graph the curve. 57–58 Intersection and Collision If two objects travel through space along two different curves, it’s often important to know whether they will collide. (Will a missile hit its moving target? Will two aircraft collide?) Their paths might intersect, but we need to know whether the objects are in the same position at the same time. (See Exercises 10.1.55–57.) 57. The trajectories of two particles are given by the vector functions

r1std −kt 2, 7t 2 12, t 2l r2std −k4t 2 3, t 2, 5t 2 6l

for t > 0. Do the particles collide? 58. Two particles travel along the space curves

r1std −kt, t 2, t 3l r2std −k1 1 2t, 1 1 6t, 1 1 14tl

Do the particles collide? Do their paths intersect?

59. (a) Graph the curve with parametric equations

x −27 | 26 sin 8t 2 8 | 39 sin 18t y −227 | 26 cos 8t 1 8 | 39 cos 18t z −144 65 sin 5t

(b) Show that the curve lies on the hyperboloid of one sheet 144x 2 1 144y 2 2 25z 2 −100. 60. Trefoil Knot The view of the trefoil knot shown in Figure 9 is accurate, but it doesn’t reveal the whole story. Use the parametric equations

x −s2 1 cos 1.5td cos t y −s2 1 cos 1.5td sin t z −sin 1.5t

to sketch the curve by hand as viewed from above, with gaps indicating where the curve passes over itself. Start by showing that the projection of the curve onto the xy-plane has polar coordinates r −2 1 cos 1.5t and −t, so r varies between 1 and 3. Then show that z has maximum and minimum values when the projection is halfway between r −1 and r −3.  When you have finished your sketch, use a computer to draw the curve with viewpoint directly above and compare with your sketch. Then plot the curve from several other viewpoints. You can get a better impression of the curve if you plot a tube with radius 0.2 around the curve. (Use the tubeplot command in Maple or the tubecurve or Tube command in Mathematica.) ;

;

; 41–45 Graph the curve with the given vector equation. Make sure you choose a parameter domain and viewpoints that reveal the true nature of the curve. 41. rstd −kcos t sin 2t, sin t sin 2t, cos 2tl 42. rstd −kte t, e2t, tl 43. rstd −ksin 3t cos t, 1 4t, sin 3t sin tl 44. rstd −kcoss8 cos td sin t, sins8 cos td sin t, cos tl 45. rstd −kcos 2t, cos 3t, cos 4tl

46. Graph the curve with parametric equations

x −sin t y −sin 2t z −cos 4t Explain its shape by graphing its projections onto the three coordinate planes. 47. Graph the curve with parametric equations x −s1 1 cos 16td cos t y −s1 1 cos 16td sin t z −1 1 cos 16t Explain the appearance of the graph by showing that it lies on a cone. 48. Graph the curve with parametric equations x −s1 2 0.25 cos 2 10t cos t y −s1 2 0.25 cos 2 10t sin t z −0.5 cos 10t Explain the appearance of the graph by showing that it lies on a sphere. 49. Show that the curve with parametric equations x −t 2, y −1 2 3t, z −1 1 t 3 passes through the points s1, 4, 0d and s9, 28, 28d but not through the point s4, 7, 26d.

50–54 Find a vector function that represents the curve of intersection of the two surfaces. 50. The cylinder x 2 1 y 2 −4 and the surface z −xy 51. The cone z −sx 2 1 y 2 and the plane z −1 1 y 52. The paraboloid z −4x 2 1 y 2 and the parabolic cylinder y −x 2 53. The hyperbolic paraboloid z −x 2 2 y 2 and the cylinder x 2 1 y 2 −1 54. The semiellipsoid x 2 1 y 2 1 4z 2 −4, y > 0, and the cylinder x 2 1 z 2 −1

55. Try to sketch by hand the curve of intersection of the circular cylinder x 2 1 y 2 −4 and the parabolic cylinder z −x 2. Then find parametric equations for this curve and use these equations and a computer to graph the curve. ;

;

;

;

;
