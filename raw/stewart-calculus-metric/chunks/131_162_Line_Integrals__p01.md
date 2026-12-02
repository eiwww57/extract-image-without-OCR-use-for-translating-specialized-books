# 16.2 Line Integrals

37. A particle moves in a velocity field Vsx, yd −kx 2, x 1 y 2l. If it is at position s2, 1d at time t −3, estimate its location at time t −3.01. 38. At time t −1, a particle is located at position s1, 3d. If it moves in a velocity field Fsx, yd −kxy 2 2, y 2 2 10l

find its approximate location at time t −1.05. 39– 40 Flow Lines The flow lines (or streamlines) of a vector field are the paths followed by a particle whose velocity field is the given vector field. Thus the vectors in a vector field are tangent to the flow lines. 39. (a) Use a sketch of the vector field Fsx, yd −x i 2 y j to draw some flow lines. From your sketches, can you guess the equations of the flow lines? (b) If parametric equations of a flow line are x −xstd, y −ystd, explain why these functions satisfy the differential equa­tions dxydt −x and dyydt −2y. Then solve the differential equations to find an equation of the flow line that passes through the point (1, 1). 40. (a) Sketch the vector field Fsx, yd −i 1 x j and then sketch some flow lines. What shape do these flow lines appear to have? (b) If parametric equations of the flow lines are x −xstd, y −ystd, what differential equations do these functions satisfy? Deduce that dyydx −x. (c) If a particle starts at the origin in the velocity field given by F, find an equation of the path it follows. 33. f sx, yd −sx 1 yd2 34. f sx, yd −sinsx 2 1 y 2 4

_4 _4 4 4

_4 _4 4

4

_4 _4 4 I II

III | 4 | IV

_4 _4 4

35–36 Plot the gradient vector field of f together with a contour map of f. Explain how they are related to each other. 35. f sx, yd −lns1 1 x 2 1 2y 2d

36. f sx, yd −cos x 2 2 sin y ;

Line Integrals

In this section we define an integral that is similar to a single integral except that instead of integrating over an interval fa, bg, we integrate over a curve C. Such integrals are called line integrals, although “curve integrals” would be better terminology. They were invented in the early 19th century to solve problems involving fluid flow, forces, electricity, and magnetism.

■ Line Integrals in the Plane We start with a plane curve C given by the parametric equations

1 x −xstd y −ystd a < t < b

or, equivalently, by the vector equation rstd −xstd i 1 ystd j, and we assume that C is a smooth curve. [This means that r9 is continuous and r9std ± 0. See Section 13.3.] If we divide the parameter interval fa, bg into n subintervals fti21, tig of equal width and we let xi −xstid and yi −ystid, then the corresponding points Pisxi, yid divide C into n subarcs with lengths Ds1, Ds2, . . . , Dsn. (See Figure 1.) We choose any point Pi*sxi*, yi*d in the ith subarc. (This corresponds to a point ti* in fti21, tig.) Now if f is any function of two 16.2

ti-1 P¸ P¡ P™ C

a b x 0 y

t ti t*i Pi-1 Pi

Pn P*i (x*i, y*i )

FIGURE 1

variables whose domain includes the curve C, we evaluate f at the point sxi*, yi*d, multiply by the length Dsi of the subarc, and form the sum

o n

i−1 fsxi*, yi*d Dsi

which is similar to a Riemann sum. Then we take the limit of these sums and make the following definition by analogy with a single integral.

2

yC fsx, yd ds −lim | n l ` o | n i−1 fsxi*, yi*d Dsi

if this limit exists.

In Section 10.2 we found that the length of C is

L −y b

a ÎS dx dtD 2 1S dy dtD 2 dt

A similar type of argument can be used to show that if f is a continuous function, then the limit in Definition 2 always exists and the following formula can be used to evaluate the line integral:

3 yC | fsx, yd ds −y | b a fsxstd, ystddÎS dx dtD 2 1S dy dtD 2 dt

The value of the line integral does not depend on the parametrization of the curve, provided that the curve is traversed exactly once as t increases from a to b. If sstd is the length of C between rsad and rstd, then

ds dt −|r9std| −ÎS dx dtD 2 1S dy dtD 2

(See Equation 13.3.7.) So the way to remember Formula 3 is to express everything in terms of the parameter t: use the parametric equations to express x and y in terms of t and write ds as ds −ÎS dx dtD 2 1S dy dtD 2 dt

NOTE In the special case where C is the line segment that joins sa, 0d to sb, 0d, using x as the parameter, we can write the parametric equations of C as follows: x −x, y −0, a < x < b. Formula 3 then becomes yC fsx, yd ds −y b a fsx, 0d dx

and so the line integral reduces to an ordinary single integral in this case. The arc length function s is discussed in Section 13.3. Definition If f is defined on a smooth curve C given by Equations 1, then the line integral of f along C is

Just as for an ordinary single integral, we can interpret the line integral of a positive function as an area. In fact, if fsx, yd > 0, yC fsx, yd ds represents the area of one side of the “fence” or “curtain” in Figure 2, whose base is C and whose height above the point sx, yd is fsx, yd.

EXAMPLE 1 Evaluate yC s2 1 x 2yd ds, where C is the upper half of the unit circle x 2 1 y 2 −1. SOLUTION In order to use Formula 3, we first need parametric equations to represent C. Recall that the unit circle can be parametrized by means of the equations

x −cos t y −sin t

and the upper half of the circle is described by the parameter interval 0 < t < . (See Figure 3.) Therefore Formula 3 gives

yC s2 1 x 2yd ds −y 0 s2 1 cos2t sin tdÎS dx dtD 2 1S dy dtD 2 dt

−y 0 s2 1 cos2t sin tdssin2t 1 cos2t dt

−y 0 s2 1 cos2t sin td dt −F2t 2 cos3t 3 G 0 −2 1 2 3  ■

Suppose now that C is a piecewise-smooth curve; that is, C is a union of a finite number of smooth curves C1, C2, . . . , Cn, where, as illustrated in Figure 4, the initial point of Ci11 is the terminal point of Ci. Then we define the integral of f along C as the sum of the integrals of f along each of the smooth pieces of C: yC fsx, yd ds −yC1 fsx, yd ds 1 yC2 fsx, yd ds 1 ∙∙∙1 yCn fsx, yd ds

EXAMPLE 2 Evaluate yC 2x ds, where C consists of the arc C1 of the parabola y −x 2 from s0, 0d to s1, 1d followed by the vertical line segment C2 from s1, 1d to s1, 2d. SOLUTION The curve C is shown in Figure 5. C1 is the graph of a function of x, so we can choose x as the parameter and the equations for C1 become

x −x y −x 2 0 < x < 1

Therefore

yC1 2x ds −y 1 0 2xÎS dx dxD 2 1S dy dxD 2 dx

−y 1 0 2xs1 1 4x 2 dx

−1 4 2 3s1 1 4x 2d3y2g0 1 −5s5 2 1 6 f(x, y) (x, y) C y z

x 0

FIGURE 2

0 ≈+¥=1 (y˘0)

x y

1 _1

FIGURE 3

0 C£ C™

C¡ C¢ C∞

x y

FIGURE 4 A piecewise-smooth curve

(0, 0) (1, 1) (1, 2)

C¡ C™

x y

FIGURE 5 C −C1 ø C2

On C2 we choose y as the parameter, so the equations of C2 are

x −1 y −y 1 < y < 2

and yC2 2x ds −y 2 1 2s1dÎS dx dyD 2 1S dy dyD 2 dy −y 2 1 2 dy −2

Thus yC 2x ds −yC1 2x ds 1 yC2 2x ds −5s5 2 1 6 1 2 ■

Any physical interpretation of a line integral yC fsx, yd ds depends on the physical interpretation of the function f. Suppose that sx, yd represents the linear density at a point sx, yd of a thin wire shaped like a curve C (see Example 3.7.2). Then the mass of the part of the wire from Pi21 to Pi in Figure 1 is approximately sxi*, yi*d Dsi and so the total mass of the wire is approximately sxi*, yi*d Dsi. By taking more and more points on the curve, we obtain the mass m of the wire as the limiting value of these approximations:

m −lim n l ` o n

i−1 sxi*, yi*d Dsi −yC sx, yd ds [For example, if fsx, yd −2 1 x 2y represents the density of a semicircular wire, then the integral in Example 1 would represent the mass of the wire.] The center of mass of the wire with density function is located at the point sx, yd, where

4 x −1 m yC x sx, yd ds y −1 m yC y sx, yd ds

Other physical interpretations of line integrals will be discussed later in this chapter.

EXAMPLE 3 A wire takes the shape of the semicircle x 2 1 y 2 −1, y > 0, and is thicker near its base than near the top. Find the center of mass of the wire if the linear density at any point is proportional to its distance from the line y −1. SOLUTION As in Example 1 we use the parametrization x −cos t, y −sin t, 0 < t < , and find that ds −dt. The linear density is

sx, yd −ks1 2 yd

where k is a constant, and so the mass of the wire is

m −yC ks1 2 yd ds −y 0 ks1 2 sin td dt −kft 1 cos tg 0 −ks 2 2d

From Equations 4 we have

y −1 | m yC y sx, yd ds − | 1 ks 2 2d yC y ks1 2 yd ds

− 1 2 2 y 0 ssin t 2 sin2td dt − 1 2 2 f2cos t 2 1 2t 1 1 4 sin 2tg0

− 4 2 2s 2 2d

By symmetry we see that x −0, so the center of mass is S0, 4 2 2s 2 2dD < s0, 0.38d See Figure 6. ■

■ Line Integrals with Respect to x or y Two other types of line integrals are obtained by replacing Dsi by either Dxi −xi 2 xi21 or Dyi −yi 2 yi21 in Definition 2. They are called the line integrals of f along C with respect to x and y:

5 yC fsx, yd dx −lim | n l ` o | n i−1 fsxi*, yi*d Dxi

6 yC fsx, yd dy −lim | n l ` o | n i−1 fsxi*, yi*d Dyi

When we want to distinguish the original line integral yC fsx, yd ds from those in Equa­ tions 5 and 6, we call it the line integral with respect to arc length. The following formulas say that line integrals with respect to x and y can also be evaluated by expressing everything in terms of t: x −xstd, y −ystd, dx −x9std dt, dy −y9std dt.

7 yC fsx, yd dx −y b a fsxstd, ystdd x9std dt

yC fsx, yd dy −y b a fsxstd, ystdd y9std dt

We will see throughout this chapter that line integrals with respect to x and y frequently occur together (see, for instance, Equation 14). When this happens, it’s customary to abbreviate by writing yC Psx, yd dx 1 yC Qsx, yd dy −yC Psx, yd dx 1 Qsx, yd dy When we are setting up a line integral, sometimes the most difficult thing is to think of a parametric representation for a curve whose geometric description is given. In particular, we often need to parametrize a line segment, so it’s useful to remember that a vector representation of the line segment that starts at r0 and ends at r1 is given by

8 rstd −s1 2 tdr0 1 tr1 0 < t < 1

(See Equation 12.5.4.)

EXAMPLE 4 Evaluate yC y 2 dx 1 x dy for two different paths C. (a) C −C1 is the line segment from s25, 23d to s0, 2d. (b) C −C2 is the arc of the parabola x −4 2 y 2 from s25, 23d to s0, 2d. (See Figure 7.)

SOLUTION (a) A parametric representation for the line segment is

x −5t 2 5 y −5t 2 3 0 < t < 1 0 1 _1 1 center of mass

x y

FIGURE 6

0 4

(_5, _3) (0, 2) C¡ C™

x=4-¥ x y

FIGURE 7

(Use Equation 8 with r0 −k25, 23l and r1 −k0, 2l.) Then dx −5 dt, dy −5 dt, and Formulas 7 give yC1 y 2 dx 1 x dy −y 1 0 s5t 2 3d2s5 dtd 1 s5t 2 5ds5 dtd

−5 y | 0 s25t 2 2 25t 1 4d dt | 1 −5F 25t 3 3 2 25t 2 2 1 4tG 0 1 −2 5 6

(b) Since the parabola is given as a function of y, let’s take y as the parameter and write C2 as x −4 2 y 2 y −y 23 < y < 2 Then dx −22y dy and by Formulas 7 we have y | C2 y 2 dx 1 x dy −y | 2 23 y 2s22yd dy 1 s4 2 y 2d dy −y | 23 s22y 3 2 y 2 1 4d dy | 2 −F2 y 4 2 2 y 3 3 1 4yG 23 2 −40 5 6  ■

Notice that we got different answers in parts (a) and (b) of Example 4 even though the two curves had the same endpoints. Thus, in general, the value of a line integral depends not just on the endpoints of the curve but also on the path. (But see Section 16.3 for con­ ditions under which the integral is independent of the path.) Notice also that the answers in Example 4 depend on the direction, or orientation, of the curve. If 2C1 denotes the line segment from s0, 2d to s25, 23d, you can verify, using the parametrization x −25t y −2 2 5t 0 < t < 1

that y 2C1 y 2 dx 1 x dy −5 6

In general, a given parametrization x −xstd, y −ystd, a < t < b, determines an orien­tation of a curve C, with the positive direction corresponding to increasing values of the parameter t. (See Figure 8, where the initial point A corresponds to the parameter value a and the terminal point B corresponds to t −b.) If 2C denotes the curve consisting of the same points as C but with the opposite orientation (from initial point B to terminal point A in Figure 8), then we have y2C fsx, yd dx −2yC fsx, yd dx y2C fsx, yd dy −2yC fsx, yd dy But if we integrate with respect to arc length, the value of the line integral does not change when we reverse the orientation of the curve:

y2C fsx, yd ds −yC fsx, yd ds This is because Dsi is always positive, whereas Dxi and Dyi change sign when we reverse the orientation of C. B

A

a | b | t C

_C A B

FIGURE 8

■ Line Integrals in Space We now suppose that C is a smooth space curve given by the parametric equations

x −xstd y −ystd z −zstd a < t < b or by a vector equation rstd −xstd i 1 ystd j 1 zstd k. If f is a function of three variables that is continuous on some region containing C, then we define the line integral of f along C (with respect to arc length) in a manner similar to that for plane curves:

yC fsx, y, zd ds −lim | n l ` o | n i−1 fsxi*, yi*, zi*d Dsi

We evaluate it using a formula similar to Formula 3:

9 yC fsx, y, zd ds −y b a fsxstd, ystd, zstddÎS dx dtD 2 1S dy dtD 2 1S dz dtD 2 dt

Observe that the integrals in both Formulas 3 and 9 can be written in the more compact vector notation y | a fsrstdd|r9std|dt | b For the special case fsx, y, zd −1, we get

yC ds −y | a |r9std|dt −L | b where L is the length of the curve C (see Formula 13.3.3). Line integrals along C with respect to x, y, and z can also be defined. For example,

yC fsx, y, zd dz −lim | n l ` o | n i−1 fsxi*, yi*, zi*d Dzi

−y b a fsxstd, ystd, zstdd z9std dt

Therefore, as with line integrals in the plane, we evaluate integrals of the form

10 yC Psx, y, zd dx 1 Qsx, y, zd dy 1 Rsx, y, zd dz by expressing everything sx, y, z, dx, dy, dzd in terms of the parameter t.

EXAMPLE 5 Evaluate yC y sin z ds, where C is the circular helix given by the equa­ tions x −cos t, y −sin t, z −t, 0 < t < 2. (See Figure 9.) SOLUTION Formula 9 gives

yC y sin z ds −y 2 0 ssin td sin tÎS dx dtD 2 1S dy dtD 2 1S dz dtD 2 dt

−y 2 0 sin2tssin 2t 1 cos 2t 1 1 dt −s2 y 0 1 | 2 | 2s1 2 cos 2td dt

−s2 | 2 ft 2 1 | 2 sin 2tg0 | 2 −s2  ■ 1 x z

y C

1 0 _1 0 _1 0 2 4 6

1 x z

y C

1 0 _1 0 _1 0 2 4 6

FIGURE 9

EXAMPLE 6 Evaluate yC y dx 1 z dy 1 x dz, where C consists of the line segment C1 from s2, 0, 0d to s3, 4, 5d, followed by the vertical line segment C2 from s3, 4, 5d to s3, 4, 0d. SOLUTION The curve C is shown in Figure 10. Using Equation 8, we write C1 as rstd −s1 2 td k2, 0, 0 l 1 tk3, 4, 5 l −k2 1 t, 4t, 5t l or, in parametric form, as

x −2 1 t y −4t z −5t 0 < t < 1 Thus yC1 y dx 1 z dy 1 x dz −y 1 0 s4td dt 1 s5td4 dt 1 s2 1 td5 dt

−y 1 0 s10 1 29td dt −10t 1 29 t 2 2G 0 1 −24.5

Likewise, C2 can be written in the form rstd −s1 2 td k3, 4, 5 l 1 tk3, 4, 0 l −k3, 4, 5 2 5t l or x −3 y −4 z −5 2 5t 0 < t < 1 Then dx −0 −dy, so yC2 y dx 1 z dy 1 x dz −y 1 0 3s25d dt −215

Adding the values of these integrals, we obtain yC y dx 1 z dy 1 x dz −24.5 2 15 −9.5 ■

■ Line Integrals of Vector Fields; Work Recall from Section 6.4 that the work done by a variable force fsxd in moving a particle from a to b along the x-axis is W −y b a fsxd dx. Then in Section 12.3 we found that the work done by a constant force F in moving an object from a point P to another point Q in space is W −F D, where D −PQ l is the displacement vector. Now suppose that F −P i 1 Q j 1 R k is a continuous force field on R 3, such as the gravitational field of Example 16.1.4 or the electric force field of Example 16.1.5. (A force field on R 2 could be regarded as a special case where R −0 and P and Q depend only on x and y.) We wish to compute the work done by this force in moving a particle along a smooth curve C. See Figure 11.

0 F

C

y z

x

FIGURE 11 FIGURE 12 0 F(x*i, y*i, z*i ) T(t*i ) Pi

P¸ Pi-1

P*i (x*i, y*i, z*i ) y z

x Pn y z

x 0 (3, 4, 5)

(3, 4, 0) (2, 0, 0) C¡ C™

FIGURE 10

To find the work done by F in moving a particle along C , we divide C into subarcs Pi21Pi with lengths Dsi by dividing the parameter interval fa, bg into subintervals of equal width. (See Figure 1 for the two-dimensional case or Figure 12 for the threedimensional case.) Choose a point Pi*sxi*, yi*, zi*d on the ith subarc corresponding to the parameter value ti*. If Dsi is small, then as the particle moves from Pi21 to Pi along the curve, it proceeds approximately in the direction of Tsti*d, the unit tangent vector at Pi*. Thus the work done by the force F in moving the particle from Pi21 to Pi is approximately

Fsxi*, yi*, zi*d fDsi Tsti*dg −fFsxi*, yi*, zi*d Tsti*dg Dsi

and the total work done in moving the particle along C is approximately

11 o n

i−1 fFsxi*, yi*, zi*d Tsxi*, yi*, zi*dg Dsi

where Tsx, y, zd is the unit tangent vector at the point sx, y, zd on C. Intuitively, we see that these approximations ought to become better as n becomes larger. Therefore we define the work W done by the force field F as the limit of the Riemann sums in (11), namely,

12 W −yC Fsx, y, zd Tsx, y, zd ds −yC F T ds

Equation 12 says that work is the line integral with respect to arc length of the tangen­tial component of the force. If the curve C is given by the vector equation rstd −xstd i 1 ystd j 1 zstd k, then Tstd −r9stdy|r9std|, so using Equation 9 we can rewrite Equation 12 in the form

W −y b

a FFsrstdd r9std |r9std|G|r9std| dt −y b a Fsrstdd r9std dt

This integral is often abbreviated as yC F dr and occurs in other areas of physics as well. Therefore we make the following definition for the line integral of any continuous vector field.

13 given by a vector function rstd, a < t < b. Then the line integral of F along C is

yC F dr −y b a Fsrstdd r9std dt −yC F T ds

When using Definition 13, bear in mind that Fsrstdd is just an abbreviation for the vector field Fsxstd, ystd, zstdd, so we evaluate Fsrstdd simply by putting x −xstd, y −ystd, and z −zstd in the expression for Fsx, y, zd. Notice also that we can formally write dr −r9std dt. Definition Let F be a continuous vector field defined on a smooth curve C

EXAMPLE 7 Find the work done by the force field Fsx, yd −x 2 i 2 xy j in moving a particle along the quarter-circle rstd −cos t i 1 sin t j, 0 < t < y2. SOLUTION Since x −cos t and y −sin t, we have

Fsrstdd −cos2t i 2 cos t sin t j

and r9std −2sin t i 1 cos t j

Therefore the work done is

yC F dr −y y2 0 Fsrstdd r9std dt −y y2 0 s2cos2 t sin t 2 cos2t sin td dt

−y y2 0 s22 cos2 t sin td dt −2 cos3t 3 G 0 y2 −22 3  ■

NOTE Even though yC F dr −yC F T ds and integrals with respect to arc length are unchanged when orientation is reversed, it is still true that

y2C F dr −2yC F dr because the unit tangent vector T is replaced by its negative when C is replaced by 2C.

EXAMPLE 8 Evaluate yC F dr, where Fsx, y, zd −xy i 1 yz j 1 zx k and C is the twisted cubic given by x −t y −t 2 z −t 3 0 < t < 1 SOLUTION We have rstd −t i 1 t 2 j 1 t 3 k

r9std −i 1 2t j 1 3t 2 k

Fsrstdd −t 3 i 1 t 5 j 1 t 4 k

Thus yC F dr −y 1 0 Fsrstdd r9std dt

−y | 0 st 3 1 5t 6d dt −t 4 | 1 | 4 1 5t 7 7 G 0 1 −27 28 ■

Finally, we note the connection between line integrals of vector fields and line integrals of scalar fields. Suppose the vector field F on R 3 is given in component form by the equation F −P i 1 Q j 1 R k. We use Definition 13 to compute its line integral along C:

yC F dr −y b a Fsrstdd r9std dt

−y b a sP i 1 Q j 1 R kd sx9std i 1 y9std j 1 z9std kd dt

−y b a fPsxstd, ystd, zstdd x9std 1 Qsxstd, ystd, zstdd y9std 1 Rsxstd, ystd, zstdd z9stdg dt Figure 13 shows the force field and the curve in Example 7. The work done is negative because the field impedes movement along the curve.

0 1 1 y

x

FIGURE 13

Figure 14 shows the twisted cubic C in Example 8 and some typical vectors acting at three points on C.

y z

x 0 1 2

2 1 0 2 | 1 | 0 F{r(1)}

F{r(3/4)} F{r(1/2)} (1, 1, 1) C

FIGURE 14

But this last integral is precisely the line integral in (10). Therefore we have

yC F dr −yC P dx 1 Q dy 1 R dz where F −P i 1 Q j 1 R k

For example, the integral yC y dx 1 z dy 1 x dz in Example 6 could be expressed as yC F dr, where Fsx, y, zd −y i 1 z j 1 x k

A similar result holds for vector fields F on R2:

14 yC F dr −yC P dx 1 Q dy where F −P i 1 Q j.

16.2 Exercises
