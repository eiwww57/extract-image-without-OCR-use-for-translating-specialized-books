# 13.3 Arc Length and Curvature

56. Find an expression for d dt fustd svstd 3 wstddg.

57. If rstd ± 0, show that d dt | rstd| − 1 | rstd| rstd r9std.

fHint: | rstd| 2 −rstd rstdg

58. Prove the converse of Theorem 4: if a curve has the property that the position vector rstd is always orthogonal to the tangent vector r9std, then | rstd| is constant and thus the curve lies on a sphere with center the origin. 59. If ustd −rstd fr9std 3 r0stdg, show that u9std −rstd fr9std 3 r-stdg 60. Show that the tangent vector to a curve defined by a vector function rstd points in the direction of increasing t. [Hint: Refer to Figure 1 and consider the cases h . 0 and h , 0 separately.]

Arc Length and Curvature ■ Arc Length In Section 10.2 we defined the length of a plane curve with parametric equations x −fstd, y −tstd, a < t < b, as the limit of lengths of approximating polygonal paths and, for the case where f9 and t9 are continuous, we arrived at the formula

1 L −y b a sf f9stdg2 1 ft9stdg2 dt −y b

a ÎS dx dtD 2 1S dy dtD 2 dt

The length of a space curve is defined in exactly the same way (see Figure 1). Suppose that the curve has the vector equation rstd −k fstd, tstd, hstdl, a < t < b, or, equivalently, the parametric equations x −fstd, y −tstd, z −hstd, where f9, t9, and h9 are continuous. If the curve is traversed exactly once as t increases from a to b, then it can be shown that its length is

2 L −y b a sf f9stdg2 1 ft9stdg2 1 fh9stdg2 dt

−y b

a ÎS dx dtD 2 1S dy dtD 2 1S dz dtD 2 dt

Notice that both of the arc length formulas (1) and (2) can be put into the more compact form

3 L −y | a |r9std|dt | b

because, for plane curves rstd −fstd i 1 tstd j, |r9std| −| f9std i 1 t9std j| −sf f9stdg2 1 ft9stdg2 and for space curves rstd −fstd i 1 tstd j 1 hstd k, |r9std| −| f9std i 1 t9std j 1 h9std k| −sf f9stdg2 1 ft9stdg2 1 fh9stdg2 13.3

0 z

x y

FIGURE 1 The length of a space curve is the limit of lengths of approximating polygonal paths.

In Section 13.4 we will see that if rstd is the position vector of a moving object at time t, then r9std is the velocity vector and | r9std| is the speed. Thus Equation 3 says that to compute distance traveled, we integrate speed.

EXAMPLE 1 Find the length of the arc of the circular helix with vector equation rstd −cos t i 1 sin t j 1 t k from the point s1, 0, 0d to the point s1, 0, 2 d. SOLUTION Since r9std −2sin t i 1 cos t j 1 k, we have |r9std| −ss2sin td2 1 cos2t 1 1 −s2 The arc from s1, 0, 0d to s1, 0, 2 d is described by the parameter interval 0 < t < 2 and so, from Formula 3, we have

L −y | 0 |r9std|dt −y | 2 | 2 0 s2 dt −2s2 ■

A single curve C can be represented by more than one vector function. For instance, the twisted cubic 4 r1std −kt, t 2, t 3l 1 < t < 2

could also be represented by the function

5 r2sud −ke u, e 2u, e 3ul 0 < u < ln 2

where the connection between the parameters t and u is given by t −e u. We say that Equations 4 and 5 are parametrizations of the curve C. If we were to use Equation 3 to com­pute the length of C using Equations 4 and 5, we would get the same answer. This is because arc length is a geometric property of the curve and hence is independent of the parametrization that is used.

■ The Arc Length Function Now we suppose that C is a curve given by a vector function

rstd −fstdi 1 tstdj 1 hstdk a < t < b

where r9 is continuous and C is traversed exactly once as t increases from a to b. We define its arc length function s by

6 sstd −y t a |r9sud| du −y t

a ÎS dx duD 2 1S dy duD 2 1S dz duD 2 du

(Compare to Equation 10.2.7.) Thus sstd is the length of the part of C between rsad and rstd. (See Figure 3.) If we differentiate both sides of Equation 6 using Part 1 of the Fundamental Theorem of Cal­cu­lus, we obtain

7 ds dt −|r9std|

It is often useful to parametrize a curve with respect to arc length because arc length arises naturally from the shape of the curve and does not depend on a particular coordinate system or a particular parametrization. If a curve rstd is already given in terms of a parameter t and sstd is the arc length function given by Equation 6, then we may be able to solve for t as a function of s: t −tssd. Then the curve can be reparametrized in terms of s by substituting for t: r −rstssdd. Thus, if s −3 for instance, rsts3dd is the position vector of the point 3 units of length along the curve from its starting point. (1, 0, 2π) z

x y (1, 0, 0) Figure 2 shows the arc of the helix whose length is computed in Example 1.

FIGURE 2

z

0 x y C r(t) r(a) s(t)

FIGURE 3

EXAMPLE 2 Reparametrize the helix rstd −cos t i 1 sin t j 1 t k with respect to arc length measured from s1, 0, 0d in the direction of increasing t. SOLUTION The initial point s1, 0, 0d corresponds to the parameter value t −0. From Example 1 we have

ds dt −|r9std| −s2

and so s −sstd −y | 0 |r9sud|du −y | t | t 0 s2 du −s2 t

Therefore t −sys2 and the required reparametrization is obtained by substituting for t: rstssdd −cos(sys2 ) i 1 sin(sys2 ) j 1 (sys2 ) k ■

■ Curvature A parametrization rstd is called smooth on an interval I if r9 is continuous and r9std ± 0 on I. A curve is called smooth if it has a smooth parametrization. A smooth curve has no sharp corner or cusp; when the tangent vector turns, it does so continuously. If C is a smooth curve defined by the vector function r, recall that the unit tangent vec­tor Tstd is given by

Tstd − r9std |r9std| and indicates the direction of the curve. From Figure 4 you can see that Tstd changes direction very slowly when C is fairly straight, but it changes direction more quickly when C bends or twists more sharply. The curvature of C at a given point is a measure of how quickly the curve changes direction at that point. Specifically, we define it to be the magnitude of the rate of change of the unit tangent vector with respect to arc length. (We use arc length so that the definition of curvature will be independent of the parametrization.) Because the unit tangent vector has constant length, only changes in direction contribute to the rate of change of T.

8 The curvature of a curve is  −Z dT ds Z where T is the unit tangent vector.

The curvature is easier to compute if it is expressed in terms of the parameter t instead of s, so we use the Chain Rule (Theorem 13.2.3, Formula 6) to write

dT | dt −dT | ds ds dt ›?  −Z dT ds Z −Z dTydt dsydt Z z

0 x y C

FIGURE 4 Unit tangent vectors at equally spaced points on C

Definition

But dsydt −|r9std| from Equation 7, so

9 std −|T9std| |r9std|

EXAMPLE 3 Show that the curvature of a circle of radius a is 1ya. SOLUTION We can take the circle to have center the origin, and then a parametrization is rstd −a cos t i 1 a sin t j

Therefore r9std −2a sin t i 1 a cos t j and |r9std| −a

so Tstd − r9std |r9std| −2sin t i 1 cos t j

and T9std −2cos t i 2 sin t j This gives |T9std| −1, so using Formula 9, we have std −|T9std| |r9std| −1 a ■

The result of Example 3 shows that small circles have large curvature and large circles have small curvature, in accordance with our intuition. We can see directly from the defi­ nition of curvature that the curvature of a straight line is always 0 because the tangent vec­tor is constant. Although Formula 9 can be used in all cases to compute the curvature, the formula given by the following theorem is often more convenient to apply.

10 Theorem The curvature of the curve given by the vector function r is std −|r9std 3 r0std| |r9std| 3

PROOF Since T −r9y|r9| and |r9| −dsydt, we have r9 −|r9|T −ds dt T

so the Product Rule (Theorem 13.2.3, Formula 3) gives

r0 −d 2s dt 2 T 1 ds dt T9

Using the fact that T 3 T −0 (see Example 12.4.2), we have r9 3 r0 −S ds dtD 2 sT 3 T9d

Now |Tstd| −1 for all t, so T and T9 are orthogonal by Theorem 13.2.4. Therefore, by Theorem 12.4.9, |r9 3 r0| −S ds dtD 2 |T 3 T9| −S ds dtD 2 |T||T9| −S ds dtD 2 |T9|

Thus |T9| −|r9 3 r0| sdsydtd2 −|r9 3 r0| |r9| 2

and  −|T9| |r9| −|r9 3 r0| |r9| 3 ■

EXAMPLE 4 Find the curvature of the twisted cubic rstd −kt, t 2, t 3l at a general point and at s0, 0, 0d. SOLUTION We first compute the required ingredients:

r9std −k1, 2t, 3t 2l r0std −k0, 2, 6tl |r9std| −s1 1 4t 2 1 9t 4 r9std 3 r0std −Z i 1 0 j 2t 2 k 3t 2 6t Z −6t 2 i 2 6t j 1 2 k |r9std 3 r0std| −s36t 4 1 36t 2 1 4 −2s9t 4 1 9t 2 1 1 Theorem 10 then gives std −|r9std 3 r0std| |r9std| 3 −2s1 1 9t 2 1 9t 4 s1 1 4t 2 1 9t 4d3y2 At the origin, where t −0, the curvature is s0d −2. ■

For the special case of a plane curve with equation y −fsxd, we choose x as the parameter and write rsxd −x i 1 fsxd j. Then r9sxd −i 1 f9sxd j and r0sxd −f 0sxd j. Since i 3 j −k and j 3 j −0, it follows that r9sxd 3 r0sxd −f 0sxd k. We also have |r9sxd| −s1 1 f f9sxdg2 and so, by Theorem 10,

11 sxd − | f 0sxd| f1 1 s f9sxdd2g3y2

EXAMPLE 5 Find the curvature of the parabola y −x 2 at the points s0, 0d, s1, 1d, and s2, 4d. SOLUTION Since y9 −2x and y0 −2, Formula 11 gives

sxd − |y0| f1 1 sy9d2g3y2 − 2 s1 1 4x 2d3y2 The curvature at s0, 0d is s0d −2. At s1, 1d it is s1d −2y53y2 < 0.18. At s2, 4d it is s2d −2y173y2 < 0.03. Observe from the expression for sxd or the graph of  in Figure 5 that sxd l 0 as x l 6`. This corresponds to the fact that the parabola appears to become nearly straight as x l 6`. ■ 2

1 x 0 y y=≈

y=k(x)

FIGURE 5 The parabola y −x 2 and its curvature function

■ The Normal and Binormal Vectors At a given point on a smooth space curve rstd, there are many vectors that are orthogonal to the unit tangent vector Tstd. We single out one by observing that, because |Tstd| −1 for all t, we have Tstd T9std −0 by Theorem 13.2.4, so T9std is orthogonal to Tstd. Note that, typically, T9std is itself not a unit vector. But at any point where  ± 0 we can define the principal unit normal vector Nstd (or simply unit normal) as

Nstd − T9std |T9std| We can think of the unit normal vector as indicating the direction in which the curve is turning at each point. The vector Bstd −Tstd 3 Nstd is called the binormal vector. It is perpendicular to both T and N and is also a unit vector. (See Figure 6.)

EXAMPLE 6 Find the unit normal and binormal vectors for the circular helix rstd −cos t i 1 sin t j 1 t k SOLUTION We first compute the ingredients needed for the unit normal vector: r9std −2sin t i 1 cos t j 1 k |r9std| −s2

Tstd − r9std |r9std| − 1 s2 s2sin t i 1 cos t j 1 kd

T9std − 1 s2 s2cos t i 2 sin t jd |T9std| − 1 s2

Nstd − T9std |T9std| −2cos t i 2 sin t j −k2cos t, 2sin t, 0l

This shows that the unit normal vector at any point on the helix is horizontal and points toward the z-axis. The binormal vector is

Bstd −Tstd 3 Nstd − 1 s2 F i 2sin t 2cos t j cos t 2sin t k 1 0G − 1 s2 ksin t, 2cos t, 1l ■

EXAMPLE 7 Find the unit tangent, unit normal, and binormal vectors and the curva­ ture for the curve r std −kt, s2 ln t, 1ytl at the point s1, 0, 1d. SOLUTION We start by finding T and T9 as functions of t. r9std −k1, s2 yt, 21yt 2l |r9std| −Î1 1 2 t 2 1 1 t 4 −1 t 2 st 4 1 2t 2 1 1 −1 t 2 sst 2 1 1d 2 −1 t 2 st 2 1 1d sbecause t 2 1 1 . 0d

Tstd − r9std |r9std| − t 2 st 2 1 1d K1, s2 t , 2 1 t 2L − 1 st 2 1 1d kt 2, s2 t, 21l T N B

y

x z

FIGURE 6

Figure 7 illustrates Example 6 by showing the vectors T, N, and B at two locations on the helix. In general, the vectors T, N, and B, start­ing at the various points on a curve, form a set of orthogonal vectors, called the TNB frame, that moves along the curve as t varies. This TNB frame plays an important role in the branch of mathematics known as differential geometry and in its applications to the motion of spacecraft.

N N B T

T B

x y z

FIGURE 7

We use Formula 3 of Theorem 13.2.3 to differentiate T:

T9std − 22t st 2 1 1d2 kt 2, s2 t, 21l 1 1 st 2 1 1d k2t, s2 , 0l

The point s1, 0, 1d corresponds to t −1, so we have

Ts1d −1 2 k1, s2 , 21l

T9s1d −21 | 2 k1, s2 , 21l 1 1 | 2 k2, s2 , 0l −1 | 2 k1, 0, 1l

Ns1d − T9s1d |T9s1d| − 1 2 k1, 0, 1l 1 2 s1 1 0 1 1 − 1 s2 k1, 0, 1l

Bs1d −Ts1d 3 Ns1d − 1 2s2 ks2 , 22, 2s2 l −1 2 k1, 2s2 , 21l

and, by Formula 9, the curvature is

s1d −|T9s1d| |r9s1d| −s2 y2 2 −s2 4

We could also use Theorem 10 to compute s1d; you can check that we get the same answer. ■

The plane determined by the normal and binormal vectors N and B at a point P on a curve C is called the normal plane of C at P. It consists of all lines that are orthogonal to the tangent vector T. The plane determined by the vectors T and N is called the osculating plane of C at P. (See Figure 8.) The name comes from the Latin osculum, meaning “kiss.” It is the plane that comes closest to containing the part of the curve near P. (For a plane curve, the oscu­lating plane is simply the plane that contains the curve.) The circle of curvature, or the osculating circle, of C at P is the circle in the osculating plane that passes through P with radius 1y and center a distance 1y from P along the vector N. The center of the circle is called the center of curvature of C at P. We can think of the circle of curvature as the circle that best describes how C behaves near P— it shares the same tangent, normal, and curvature at P. Figure 9 illustrates two circles of curvature for a plane curve.

y

x 0 N

N P

P C

EXAMPLE 8 Find equations of the normal plane and osculating plane of the helix in Example 6 at the point Ps0, 1, y2d. y

x z

T N B osculating plane normal plane

P

FIGURE 8

FIGURE 9

SOLUTION The point P corresponds to t − y2 and the normal plane there has normal vector r9s y2d −k21, 0, 1l, so an equa­tion of the normal plane is 21sx 2 0d 1 0sy 2 1d 1 1Sz 2 2D −0 or z −x 1 2 The osculating plane at P contains the vectors T and N, so a vector normal to the oscu­ lating plane is T 3 N −B. From Example 6 we have

Bstd − 1 s2 ksin t, 2cos t, 1 l BS 2D −K 1 s2 , 0, 1 s2 L The vector k1, 0, 1 l is parallel to Bs y2d (so also normal to the oscu­lating plane). Thus an equation of the oscu­lating plane is 1sx 2 0d 1 0sy 2 1d 1 1Sz 2 2D −0 or z −2x 1 2 ■

EXAMPLE 9 Find and graph the osculating circle of the parabola y −x 2 at the origin. SOLUTION From Example 5, the curvature of the parabola at the origin is s0d −2 so the radius of the osculating circle there is 1y −1 2. Moving this distance in the direction of N −k0, 1l (the tangent vector is horizontal at the origin so the normal vector is vertical) leads us to the center of curvature at (0, 1 2), so an equation of the circle of curvature is x 2 1 (y 2 1 | 2) | 2 −1 4 This circle is graphed in Figure 11. ■

We summarize here the formulas for unit tangent, unit normal and binormal vectors, and curvature.

Tstd − r9std |r9std| Nstd − T9std |T9std| Bstd −Tstd 3 Nstd

 −Z dT ds Z −|T9std| |r9std| −|r9std 3 r0std| |r9std| 3

■ Torsion Curvature  −|d Tyds| at a point P on a curve C indicates how tightly the curve “bends.” Since T is a normal vector for the normal plane, d Tyds tells us how the normal plane changes as P moves along C. [Note that the vector d Tyds is parallel to N (Exercise 63), so as P moves along C, the tangent vector at P rotates in the direction of N. A space curve can also lift or “twist” out of the osculating plane at P.] Since B is normal to the osculating plane, d Byds gives us information about how the osculating plane changes as P moves along C. (See Figure 12.) In Exercise 65 you are asked to show that d Byds is parallel to N. Thus there is a scalar  such that

12 d B ds −2N Figure 10 shows the helix and the osculating plane in Example 8.

y P

x z=_x+π 2 z

FIGURE 10

y

x 0 1 2

1 y=≈ osculating circle

FIGURE 11 Notice that the circle and the parabola appear to bend similarly at the origin.

y

x z

T N B dB ds

dT ds

P

FIGURE 12

(It is customary to include the negative sign in Equation 12.) The number  is called the torsion of C at P. If we take the dot product with N of each side of Equation 12 and note that N N −1, we get the following definition.

13 The torsion of a curve is  −2d B ds N

Torsion is easier to compute if it is expressed in terms of the parameter t instead of s, so we use the Chain Rule to write

d B | dt −d B | ds ds dt so d B | ds −d Bydt | dsydt −B9std |r9std| Now from Definition 13 we have

14 std −2B9std Nstd |r9std|

EXAMPLE 10 Find the torsion of the helix rstd −kcos t, sin t, tl. SOLUTION In Example 6 we computed dsydt −|r9std| −s2 , Nstd −k2cos t, 2sin t, 0l, and Bstd −(1ys2 ) ksin t, 2cos t, 1l. Then B9std −(1ys2 ) kcos t, sin t, 0l and Formula 14 gives std −2B9std Nstd |r9std| −21 2 kcos t, sin t, 0l k2cos t, 2sin t, 0l −1 2 ■

Figure 13 shows the unit circle rstd −kcos t, sin t, 0l in the xy-plane and Figure 14 shows the helix of Example 10. Both curves have constant curvature, but the circle has constant torsion 0 whereas the helix has constant torsion 1 2 . We can think of the circle as bending at each point but never twisting, while the helix both bends and twists (upward) at each point.

FIGURE 13  −1,  −0 | FIGURE 14  −1 | 2,  −1 2 x y z

0

x y z

0

1 1 1 1 2π

The following theorem gives a formula that is often more convenient for computing torsion; a proof is outlined in Exercise 72. Intuitively, the torsion  at a point P on a curve is a measure of how much the curve “twists” at P. If  is positive, the curve twists out of the osculating plane at P in the direction of the binormal vector B; if  is negative, the curve twists in the opposite direction.

It can be shown that under certain conditions, the shape of a space curve is completely determined by the values of curvature and torsion at each point on the curve. Definition

15 Theorem The torsion of the curve given by the vector function r is

std −f r9std 3 r0stdg r09std |r9std 3 r0std| 2

In Exercises 68–70 you are asked to use Theorem 15 to compute the torsion of a curve.

13.3 Exercises

1–2 (a) Use Equation 2 to compute the length of the given line segment. (b) Compute the length using the distance formula and compare to your answer from part (a). 1. rstd −k3 2 t, 2t, 4t 1 1l, 1 < t < 3

2. rstd −st 1 2d i 2 t j 1 s3t 2 5d k, 21 < t < 2

3–8 Find the length of the curve. 3. rstd −kt, 3 cos t, 3 sin t l, 25 < t < 5 4. rstd −k2t, t 2, 1 3t 3l, 0 < t < 1 5. rstd −s2 t i 1 e t j 1 e2t k, 0 < t < 1 6. rstd −cos t i 1 sin t j 1 ln cos t k, 0 < t < y4

7. rstd − i 1 t 2 j 1 t 3 k, 0 < t < 1

8. rstd −t 2 i 1 9t j 1 4t 3y2 k, 1 < t < 4

9–11 Find the length of the curve correct to four decimal places. (Use a calculator or computer to approximate the integral.) 9. rstd −k t 2, t 3, t 4 l, 0 < t < 2

10. rstd −kt, e2t, te2t l, 1 < t < 3

11. rstd −kcos t, 2t, sin 2 tl, from s1, 0, 0d to s1, 4, 0d

12. Graph the curve with parametric equations x −sin t, y −sin 2t, z −sin 3t. Find the total length of this curve, correct to four decimal places.

13. Let C be the curve of intersection of the parabolic cylinder x 2 −2y and the surface 3z −xy. Find the exact length of C from the origin to the point s6, 18, 36d.

14. Find, correct to four decimal places, the length of the curve of intersection of the cylinder 4x 2 1 y 2 −4 and the plane x 1 y 1 z −2. 15–16 (a) Find the arc length function for the curve measured from the point P in the direction of increasing t and then reparam­e­ trize the curve with respect to arc length starting from P. (b) Find the point 4 units along the curve (in the direction of increasing t) from P. 15. rstd −s5 2 td i 1 s4t 2 3d j 1 3t k, Ps4, 1, 3d 16. rstd −e t sin t i 1 e t cos t j 1 s2 e t k, P(0, 1, s2 )

17. Suppose you start at the point s0, 0, 3d and move 5 units along the curve x −3 sin t, y −4t, z −3 cos t in the positive direction. Where are you now?

18. Reparametrize the curve rstd −S 2 t 2 1 1 2 1D i 1 2t t 2 1 1 j

with respect to arc length measured from the point (1, 0) in the direction of increasing t. Express the reparametrization in its simplest form. What can you conclude about the curve?

19–24 (a) Find the unit tangent and unit normal vectors Tstd and Nstd. (b) Use Formula 9 to find the curvature. 19. rstd −kt 2, sin t 2 t cos t, cos t 1 t sin tl, t . 0 20. rstd −k5 sin t, t, 5 cos tl 21. rstd −k t, t 2, 4 l 22. rstd −kt, t, 1 2t 2l 23. rstd −kt, 1 2t 2, t 2l 24. rstd −k s2 t, e t, e2t l

25–27 Use Theorem 10 to find the curvature. 25. rstd −t 3 j 1 t 2 k 26. rstd −t i 1 t 2 j 1 e t k 27. rstd −s6 t 2 i 1 2t j 1 2t 3 k

28. Find the curvature of rstd −kt 2, ln t, t ln t l at the point s1, 0, 0d.

29. Find the curvature of rstd −k t, t 2, t 3 l at the point (1, 1, 1).

30. Graph the curve with parametric equations x −cos t, y −sin t, z −sin 5t and find the curvature at the point s1, 0, 0d.

31–33 Use Formula 11 to find the curvature. 31. y −x 4 32. y −tan x

33. y −xe x

34–35 At what point does the curve have maximum curvature? What happens to the curvature as x l ` ?

34. y −ln x 35. y −e x

36. Find an equation of a parabola that has curvature 4 at the origin.

37. (a) Is the curvature of the curve C shown in the figure greater at P or at Q? Explain. (b) Estimate the curvature at P and at Q by sketching the osculating circles at those points.

1

0 | 1 | x y P

Q C

38–39 Use a graphing calculator or computer to graph both the curve and its curvature function sxd on the same screen. Is the graph of  what you would expect? 38. y −x 4 2 2x 2 39. y −x22

40–41 Use a computer algebra system to compute the curvature function std. Then graph the space curve and its curvature function. Comment on how the curvature reflects the shape of the curve. 40. rstd −kt 2 sin t, 1 2 cos t, 4 cossty2dl, 0 < t < 8 41. rstd −ktet, e2t, s2 tl, 25 < t < 5 ;

; 42–43 Two graphs, a and b, are shown. One is a curve y −f sxd and the other is the graph of its curvature function y −sxd. Identify each curve and explain your choices. 42. 43.

y

x a b y

x a b

44. (a) Graph the curve rstd −ksin 3t, sin 2t, sin 3t l. At how many points on the curve does it appear that the curvature has a local or absolute maximum? (b) Use a computer algebra system to find and graph the curvature function. Does this graph confirm your conclusion from part (a)? 45. The graph of rstd −kt 2 3 2 sin t, 1 2 3 2 cos t, tl is shown in Figure 13.1.13(b). Where do you think the curvature is largest? Use a computer algebra system to find and graph the curvature function. For which values of t is the curvature largest?

46–49 Curvature of Plane Parametric Curves The curvature of a plane parametric curve x −f std, y −tstd is given by  −| x?y?? 2 y?x??| fx? 2 1 y? 2 g3y2

where the dots indicate derivatives with respect to t. 46. Use Theorem 10 to prove the given formula for curvature. 47. Find the curvature of the curve x −t 2, y −t 3. 48. Find the curvature of the curve x −a cos t, y −b sin t. 49. Find the curvature of the curve x −e t cos t, y −e t sin t.

50. Consider the curvature at x −0 for each member of the family of functions f sxd −e cx. For which members is s0d largest?

51–52 Find the vectors T, N, and B at the given point. 51. rstd −k t 2, 2 | 3t 3, tl, (1, 2 | 3, 1) 52. rstd −kcos t, sin t, ln cos tl, s1, 0, 0d

53–54 Find equations of the normal plane and osculating plane of the curve at the given point. 53. x −sin 2t, y −2cos 2t, z −4t; s0, 1, 2 d 54. x −ln t, y −2t, z −t 2; s0, 2, 1d

68–70 Use Theorem 15 to find the torsion of the given curve at a general point and at the point corresponding to t −0. 68. rstd − kt, 1 | 2t 2, 1 | 3t 3l 69. rstd − ke t, e2t, tl 70. rstd −kcos t, sin t, sin tl

71–72 Frenet-Serret Formulas The following formulas, called the Frenet-Serret formulas, are of fundamental importance in differential geometry: 1. dTyds −N 2. dNyds −2T 1 B 3. dByds −2N (Formula 1 comes from Exercise 63 and Formula 3 is Equation 12.) 71. Use the fact that N −B 3 T to deduce For­mula 2 from Formulas 1 and 3. 72. Use the Frenet-Serret formulas to prove each of the following. (Primes denote derivatives with respect to t. Start as in the proof of Theorem 10.) (a) r0 −s0T 1 ss9d2 N (b) r9 3 r0 −ss9d3 B (c) r- −f s- 2 2ss9d3 g T 1 f 3s9s0 1 9ss9d2 g N 1 ss9d3 B (d)  −s r9 3 r0 d r- | r9 3 r0 | 2

73. Show that the circular helix rstd −ka cos t, a sin t, bt l, where a and b are positive constants, has constant curvature and constant torsion. (Use Theorem 15.) 74. Find the curvature and torsion of the curve x −sinh t, y −cosh t, z −t at the point s0, 1, 0d. 75. Evolute of a Curve The evolute of a smooth curve C is the curve generated by the centers of curvature of C. (a) Explain why the evolute of a curve given by r is

restd −rstd 1 1 std Nstd std ± 0

(b) Find the evolute of the helix in Example 6. (c) Find the evolute of the parabola in Example 5. 76. Planar Curves A space curve C given by rstd −kxstd, ystd, zstdl is called planar if it lies in a plane. (a) Show that C is planar if and only if there exist scalars a, b, c, and d, not all zero, such that axstd 1 bystd 1 czstd −d for all t . (b) Show that if C is planar, then the binormal vector B is normal to the plane containing C. (c) Show that if C is a planar curve then the torsion of C is zero for all t . (d) Show that the curve rstd −kt, 2t, t 2l is planar and find an equation of the plane that contains the curve. Use this equation to find the binormal vector B. 55. Find equations of the osculating circles of the ellipse 9x 2 1 4y 2 −36 at the points s2, 0d and s0, 3d. Use a graphing calculator or computer to graph the ellipse and both osculating circles on the same screen. 56. Find equations of the osculating circles of the parabola y −1 2 x 2 at the points s0, 0d and (1, 1 2). Graph both oscu­ lating circles and the parabola on the same screen. 57. At what point on the curve x −t 3, y −3t, z −t 4 is the normal plane parallel to the plane 6x 1 6y 2 8z −1? 58. Is there a point on the curve in Exercise 57 where the oscu­lating plane is parallel to the plane x 1 y 1 z −1? [Note: You will need a computer algebra system for differentiating, for simplifying, and for computing a cross product.] 59. Find equations of the normal and osculating planes of the curve of intersection of the parabolic cylinders x −y 2 and z −x 2 at the point s1, 1, 1d. 60. Show that the osculating plane at every point on the curve rstd −kt 1 2, 1 2 t, 1 2t 2l is the same plane. What can you conclude about the curve?

61. Show that at every point on the curve rstd −ke t cos t, e t sin t, e tl the angle between the unit tangent vector and the z-axis is the same. Then show that the same result holds true for the unit normal and binormal vectors.

62. The Rectifying Plane The rectifying plane of a curve at a point is the plane that contains the vectors T and B at that point. Find the rectifying plane of the curve rstd −sin t i 1 cos t j 1 tan t k at the point (s2 y2, s2 y2, 1). 63. Show that the curvature  is related to the tangent and normal vectors by the equation

dT ds −N 64. Show that the curvature of a plane curve is  −| dyds|, where  is the angle between T and i; that is,  is the angle of inclination of the tangent line. (This shows that the definition of curvature is consistent with the definition for plane curves given in Exercises 10.2.79 – 83.) 65. (a) Show that dByds is perpendicular to B. (b) Show that dByds is perpendicular to T. (c) Deduce from parts (a) and (b) that dByds is parallel to N. 66–67 Use Formula 14 to find the torsion at the given value of t. 66. rstd −ksin t, 3t, cos tl, t − y2 67. rstd − k1 2t 2, 2t, tl, t −1 ;

;
