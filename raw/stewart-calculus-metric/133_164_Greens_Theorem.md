# 16.4 Green's Theorem

Green’s Theorem

Green’s Theorem gives the relationship between a line integral around a simple closed curve and a double integral over the plane region bounded by the curve.

■ Green’s Theorem Let C be a simple closed curve and let D be the region bounded by C, as in Figure 1. (We assume that D consists of all points inside C as well as all points on C.) In stating Green’s Theorem we use the convention that the positive orientation of a simple closed curve C refers to a single counterclockwise traversal of C. Thus if C is given by the vector function rstd, a < t < b, then the region D is always on the left as the point rstd traverses C. (See Figure 2.)

(a) Positive orientation y

x 0 D

C

(b) Negative orientation y

x 0 D C

Green’s Theorem Let C be a positively oriented, piecewise-smooth, simple closed curve in the plane and let D be the region bounded by C. If P and Q have continuous partial derivatives on an open region that contains D, then yC P dx 1 Q dy −y Dy S −Q −x 2 −P −yD dA Recall that the left side of this equation is another way of writing yC F dr, where F −P i 1 Q j.

NOTE The notation yC P dx 1 Q dy or gC P dx 1 Q dy is sometimes used to indicate that the line integral is calculated using the positive orientation of the closed curve C. Another notation for the positively oriented boundary curve of D is −D, so the equation in Green’s Theorem can be written as

1 y Dy S −Q −x 2 −P −yD dA −y−D P dx 1 Q dy Green’s Theorem should be regarded as the counterpart of the Fundamental Theorem of Calculus for double integrals. Compare Equation 1 with the statement of the Funda­ mental Theorem of Calculus, Part 2, in the following equation:

y b a F9sxd dx −Fsbd 2 Fsad

In both cases there is an integral involving derivatives (F9, −Qy−x, and −Py−y) on the left side of the equation. And in both cases the right side involves the values of the original 16.4

y

x 0 D C

FIGURE 1

FIGURE 2

functions (F, Q, and P) only on the boundary of the domain. (In the one-dimensional case, the domain is an interval fa, bg whose boundary consists of just two points, a and b.) Green’s Theorem is not easy to prove in general, but we can give a proof for the special case where the region is both type I and type II (see Section 15.2). Let’s call such regions simple regions.

PROOF OF GREEN’S THEOREM FOR THE CASE IN WHICH D IS A SIMPLE REGION Notice that Green’s Theorem will be proved if we can show that

2 yC P dx −2y Dy −P −y dA

and

3 yC Q dy −y Dy −Q −x dA

We prove Equation 2 by expressing D as a type I region: D −hsx, yd | a < x < b, t1sxd < y < t2sxdj where t1 and t2 are continuous functions. This enables us to compute the double integral on the right side of Equation 2 as follows:

4 y | Dy −P | −y dA −y a y | b | t2sxd t1sxd −P −y sx, yd dy dx −y b a fPsx, t2sxdd 2 Psx, t1sxddg dx

where the last step follows from the Fundamental Theorem of Calculus. Now we compute the left side of Equation 2 by breaking up C as the union of the four curves C1, C2, C3, and C4 shown in Figure 3. On C1 we take x as the parameter and write the parametric equations as x −x, y −t1sxd, a < x < b. Thus y | C1 Psx, yd dx −y | b a Psx, t1sxdd dx

Observe that C3 goes from right to left but 2C3 goes from left to right, so we can write the parametric equations of 2C3 as x −x, y −t2sxd, a < x < b. Therefore y | C3 Psx, yd dx −2y | 2C3 Psx, yd dx −2y | b a Psx, t2sxdd dx

On C2 or C4 (either of which might reduce to just a single point), x is constant, so dx −0 and y C2 Psx, yd dx −0 −y C4 Psx, yd dx Hence

yC Psx, yd dx −y | C1 Psx, yd dx 1 y | C2 Psx, yd dx 1 y | C3 Psx, yd dx 1 y C4 Psx, yd dx −y | a Psx, t1sxdd dx 2 y | b | b a Psx, t2sxdd dx

Comparing this expression with the one in Equation 4, we see that

yC Psx, yd dx −2y Dy −P −y dA George Green Green’s Theorem is named after the self-taught English scientist George Green (1793–1841). He worked fulltime in his father’s bakery from the age of nine and taught himself mathematics from library books. In 1828 he published privately An Essay on the Application of Mathematical Analysis to the Theories of Electricity and Magnetism, but only 100 copies were printed and most of those went to his friends. This pamphlet contained a theorem that is equivalent to what we know as Green’s Theorem, but it didn’t become widely known at that time. Finally, at age 40, Green entered Cambridge University as an undergraduate but died four years after graduation. In 1846 William Thomson (Lord Kelvin) located a copy of Green’s essay, realized its significan e, and had it reprinted. Green was the first person to try to formulate a mathematical theory of electricity and magnetism. His work was the basis for the subsequent electromagnetic theories of Thomson, Stokes, Rayleigh, and Maxwell.

y

0 | a | b | x D

C¡ y=g™(x)

y=g¡(x) C™ C£ C¢

FIGURE 3

Equation 3 can be proved in much the same way by expressing D as a type II region (see Exercise 34). Then, by adding Equations 2 and 3, we obtain Green’s Theorem. ■

EXAMPLE 1 Evaluate yC x 4 dx 1 xy dy, where C is the triangular curve consisting of the line segments from s0, 0d to s1, 0d, from s1, 0d to s0, 1d, and from s0, 1d to s0, 0d. SOLUTION Although the given line integral could be evaluated as usual by the methods of Section 16.2, that would involve setting up three separate integrals along the three sides of the triangle, so let’s use Green’s Theorem instead. Notice that the region D enclosed by C is simple and C has positive orientation (see Figure 4). If we let Psx, yd −x 4 and Qsx, yd −xy, then we have

yC x 4 dx 1 xy dy −y Dy S −Q −x 2 −P −yD dA −y 0 y | 1 | 12x 0 sy 2 0d dy dx

−y | 0 f1 | 1 | 2 y 2g y−0 | y−12x dx −1 2 y 1 0 s1 2 xd2 dx

−21 6s1 2 xd3g0 1 −1 6  ■

EXAMPLE 2 Evaluate yC s3y 2 e sin xd dx 1 (7x 1 sy 4 1 1) dy, where C is the circle x 2 1 y 2 −9. SOLUTION The region D bounded by C is the disk x 2 1 y 2 < 9, so let’s change to polar coordinates after applying Green’s Theorem:

yC s3y 2 e sin xd dx 1 (7x 1 sy 4 1 1) dy −y Dy F − −x (7x 1 sy 4 1 1) 2 − −y s3y 2 e sin xdG dA −y | 0 y | 2 | 0 s7 2 3d r dr d −4 y | 3 | 0 d y | 2 | 3 0 r dr −36 ■

In Examples 1 and 2 we found that the double integral was easier to evaluate than the line integral. (Try setting up the line integral in Example 2 and you’ll soon be convinced!) But sometimes it’s easier to evaluate the line integral, and Green’s Theorem is used in the reverse direction. For instance, if it is known that Psx, yd −Qsx, yd −0 on the curve C, then Green’s Theorem gives

y Dy S −Q −x 2 −P −yD dA −yC P dx 1 Q dy −0 no matter what values P and Q assume in the region D.

■ Finding Areas with Green's Theorem Another application of the reverse direction of Green’s Theorem is in computing areas. Since the area of D is yyD 1 dA, we wish to choose P and Q so that −Q −x 2 −P −y −1 y

x C

(1, 0) (0, 0) (0, 1) y=1-x

D

FIGURE 4

Instead of using polar coordinates, we could simply use the fact that D is a disk of radius 3 and write

y Dy 4 dA −4 s3d2 −36

There are several possibilities: Psx, yd −0 | Psx, yd −2y | Psx, yd −21 | 2 y Qsx, yd −x Qsx, yd −0 Qsx, yd −1 2 x Then Green’s Theorem gives the following formulas for the area of D:

5 A −yC x dy −2yC y dx −1 2 yC x dy 2 y dx

EXAMPLE 3 Find the area enclosed by the ellipse x 2 a 2 1 y 2 b 2 −1.

SOLUTION The ellipse has parametric equations x −a cos t and y −b sin t, where 0 < t < 2. Using the third formula in Equation 5, we have

A −1 2 yC x dy 2 y dx −1 2 y 2 0 sa cos tdsb cos td dt 2 sb sin tds2a sin td dt

−ab 2 y 2 0 dt −ab |  | ■

Formula 5 can be used to explain how planimeters work. A planimeter is an ingenious mechanical instrument invented in the 19th century for measuring the area of a region by tracing its boundary curve. For instance, a biologist could use one of these devices to measure the surface area of a leaf or bird wing. Figure 5 shows the operation of a polar planimeter: the pole is fixed and, as the tracer is moved along the boundary curve of the region, the wheel partly slides and partly rolls perpendicular to the tracer arm. The planimeter measures the distance that the wheel rolls and this is proportional to the area of the enclosed region. The explanation as a consequence of Formula 5 can be found in the following articles:

● R. W. Gatterman, “The planimeter as an example of Green’s Theorem” Amer. Math. Monthly, Vol. 88 (1981), pp. 701–4. ● Tanya Leise, “As the planimeter wheel turns” College Math. Journal, Vol. 38 (2007), pp. 24–31.

■ Extended Versions of Green’s Theorem Although we have proved Green’s Theorem only for the case where D is simple, we can now extend it to the case where D is a finite union of simple regions. For example, if D is the region shown in Figure 6, then we can write D −D1 ø D2, where D1 and D2 are both simple. The boundary of D1 is C1 ø C3 and the boundary of D2 is C2 ø s2C3d so, apply­ing Green’s Theorem to D1 and D2 separately, we get

y C1øC3 P dx 1 Q dy −y D1y S −Q −x 2 −P −yD dA yC2øs2C3d P dx 1 Q dy −y D2y S −Q −x 2 −P −yD dA 2 4 0 10 3 | 4 | 5 9 | 8 | 7 7 0 5 6 pivot wheel pole arm

tracer arm

tracer pole

FIGURE 5 A Keuffel and Esser polar planimeter

C¡

_C£ C£ D¡ | D™ | C™

FIGURE 6

If we add these two equations, the line integrals along C3 and 2C3 cancel, so we get

y C1øC2 P dx 1 Q dy −y Dy S −Q −x 2 −P −yD dA which is Green’s Theorem for D −D1 ø D2, since its boundary is C −C1 ø C2. The same sort of argument allows us to establish Green’s Theorem for any finite union of nonoverlapping simple regions (see Figure 7).

EXAMPLE 4 Evaluate yC y 2 dx 1 3xy dy, where C is the boundary of the semiannular region D in the upper half-plane between the circles x 2 1 y 2 −1 and x 2 1 y 2 −4. SOLUTION Notice that although D is not simple, the y-axis divides it into two simple regions (see Figure 8). In polar coordinates we can write D −hsr, d | 1 < r < 2, 0 < < j Therefore Green’s Theorem gives yC y 2 dx 1 3xy dy −y Dy F − −x s3xyd 2 − −y sy 2dG dA

−y | Dy y dA −y | 0 y | 2 1 sr sin d r dr d

−y | 0 sin d y | 1 r 2 dr −f2cos g0 | 2 | f1 | 3 r 3g1 | 2 −14 3  ■

Green’s Theorem can be extended to apply to regions with holes, that is, regions that are not simply-connected. Observe that the boundary C of the region D in Fig­ure 9 consists of two simple closed curves C1 and C2. We assume that these boundary curves are oriented so that the region D is always on the left as the curve C is traversed. Thus the positive direction is counterclockwise for the outer curve C1 but clockwise for the inner curve C2. If we divide D into two regions D9 and D0 by means of the lines shown in Figure 10 and then apply Green’s Theorem to each of D9 and D0, we get y Dy S −Q −x 2 −P −yD dA −y D9yS −Q −x 2 −P −yD dA 1 y D0yS −Q −x 2 −P −yD dA −y−D9 P dx 1 Q dy 1 y−D0 P dx 1 Q dy Since the line integrals along the common boundary lines are in opposite directions, they cancel and we get y Dy S −Q −x 2 −P −yD dA −y C1 P dx 1 Q dy 1 y C2 P dx 1 Q dy −yC P dx 1 Q dy

which is Green’s Theorem for the region D.

EXAMPLE 5 If Fsx, yd −s2y i 1 x jdysx 2 1 y 2d, show that yC F dr −2 for every positively oriented simple closed path that encloses the origin.

SOLUTION Since C is an arbitrary closed path that encloses the origin, it’s difficult to compute the given integral directly. So let’s consider a counterclockwise-oriented circle C9 C

FIGURE 7

0 y

x C ≈+¥=4

≈+¥=1 D

FIGURE 8

D C™

C¡

Dª

Dªª FIGURE 9

FIGURE 10

with center the origin and radius a, where a is chosen to be small enough that C9 lies inside C. (See Figure 11.) Let D be the region bounded by C and C9. Then its positively oriented boundary is C ø s2C9d and so the general version of Green’s Theorem gives

yC P dx 1 Q dy 1 y2C9 P dx 1 Q dy −y Dy S −Q −x 2 −P −yD dA −y Dy F y 2 2 x 2 sx 2 1 y 2d2 2 y 2 2 x 2 sx 2 1 y 2d2G dA −0 Therefore yC P dx 1 Q dy −yC9 P dx 1 Q dy

that is, yC F dr −yC9 F dr We now easily compute this last integral using the parametrization given by rstd −a cos t i 1 a sin t j, 0 < t < 2. Thus

yC F dr −yC9 F dr −y 2 0 Fsrstdd r9std dt

−y 2 0 s2a sin tds2a sin td 1 sa cos tdsa cos td a 2 cos2t 1 a 2 sin2t dt −y 2 0 dt −2 ■

We end this section by using Green’s Theorem to discuss a result that was stated in the preceding section.

SKETCH OF PROOF OF THEOREM 16.3.6 We’re assuming that F −P i 1 Q j is a vector field on an open simply-connected region D, that P and Q have continuous firstorder partial derivatives, and that −P −y −−Q −x throughout D If C is any simple closed path in D and R is the region that C encloses, then Green’s Theorem gives yC F dr −yC P dx 1 Q dy −yy R S −Q −x 2 −P −yD dA −yy R 0 dA −0

A curve that is not simple crosses itself at one or more points and can be broken up into a number of simple curves. We have shown that the line integrals of F around these simple curves are all 0 and, adding these integrals, we see that yC F dr −0 for any closed curve C. Therefore yC F dr is independent of path in D by Theo­rem 16.3.3. It follows that F is a conservative vector field. ■ y

x D C Cª

FIGURE 11

16.4 Exercises

1–4 Evaluate the line integral by two methods: (a) directly and (b) using Green’s Theorem. 1. yC y 2 dx 1 x 2y dy, C is the rectangle with vertices s0, 0d, s5, 0d, s5, 4d, and s0, 4d 2. yC y dx 2 x dy, C is the circle with center the origin and radius 4 3. yC xy dx 1 x 2y 3 dy, C is the triangle with vertices s0, 0d, (1, 0), and (1, 2)

4. yC x 2y 2 dx 1 xy dy, C consists of the arc of the parabola y −x 2 from s0, 0d to s1, 1d and the line segments from s1, 1d to s0, 1d and from s0, 1d to s0, 0d

5–12 Use Green’s Theorem to evaluate the line integral along the given positively oriented curve. 5. yC ye x dx 1 2e x dy, C is the rectangle with vertices s0, 0d, s3, 0d, s3, 4d, and s0, 4d 6. yC lnsxyd dx 1 syyxd dy, C is the rectangle with vertices s1, 1d, s1, 4d, s2, 4d, and s2, 1d 7. yC x 2y 2 dx 1 y tan21y dy, C is the triangle with vertices s0, 0d, s1, 0d, and s1, 3d 8. yC sx 2 1 y 2d dx 1 sx 2 2 y 2d dy, C is the triangle with vertices s0, 0d, s2, 1d, and s0, 1d 9. yC (y 1 esx) dx 1 s2x 1 cos y 2d dy, C is the boundary of the region enclosed by the parabolas y −x 2 and x −y 2 10. yC y 4 dx 1 2xy 3 dy, C is the ellipse x 2 1 2y 2 −2 11. yC y 3 dx 2 x 3 dy, C is the circle x 2 1 y 2 −4 12. yC s1 2 y 3d dx 1 sx 3 1 e y 2d dy, C is the boundary of the region between the circles x 2 1 y 2 −4 and x 2 1 y 2 −9

13–18 Use Green’s Theorem to evaluate yC F dr. (Check the orientation of the curve before applying the theorem.) 13. yC s3 1 e x 2d dx 1 stan21y 1 3x 2d dy y

x C

2 0 2

≈+¥=1 ≈+¥=4

1 1

14. yC sx 2y3 1 y 2d dx 1 sy 4y3 2 x 2d dy y

x C

(4, 0) 0 x=¥ (4, 2)

15. ­Fsx, yd −k y cos x 2 xy sin x, xy 1 x cos xl, C is the triangle from s0, 0d to s0, 4d to s2, 0d to s0, 0d 16. Fsx, yd −ke2x 1 y 2, e2y 1 x 2l, C consists of the arc of the curve y −cos x from s2y2, 0d to sy2, 0d and the line segment from sy2, 0d to s2y2, 0d

17. Fsx, yd −ky 2 cos y, x sin yl, C is the circle sx 2 3d2 1 sy 1 4d2 −4 oriented clockwise 18. Fsx, yd −ksx 2 1 1, tan21 xl, C is the triangle from s0, 0d to s1, 1d to s0, 1d to s0, 0d

19–20 Verify Green’s Theorem by using a computer algebra system to evaluate both the line integral and the double integral. 19. Psx, yd −x 3y 4, Qsx, yd −x 5y 4, C consists of the line segment from s2y2, 0d to sy2, 0d followed by the arc of the curve y −cos x from sy2, 0d to s2y2, 0d

20. Psx, yd −2x 2 x 3y 5, Qsx, yd −x 3y 8, C is the ellipse 4x 2 1 y 2 −4

21. Use Green’s Theorem to find the work done by the force Fsx, yd −xsx 1 yd i 1 xy 2 j in moving a particle from the origin along the x-axis to s1, 0d, then along the line segment to s0, 1d, and then back to the origin along the y-axis.

22. A particle starts at the origin, moves along the x-axis to s5, 0d, then along the quarter-circle x 2 1 y 2 −25, x > 0, y > 0 to the point s0, 5d, and then down the y-axis back to the origin. Use Green’s Theorem to find the work done on this particle by the force field Fsx, yd −ksin x, siny 1 xy 2 1 1 3x 3l.

23. Use one of the formulas in (5) to find the area under one arch of the cycloid x −t 2 sin t, y −1 2 cos t.

24. If a circle C with radius 1 rolls along the outside of the circle x 2 1 y 2 −16, a fixed point P on C traces out a curve called an epicycloid, with parametric equations x −5 cos t 2 cos 5t, y −5 sin t 2 sin 5t. Graph the epicycloid and use (5) to find the area it encloses.

25. (a) If C is the line segment connecting the point sx1, y1d to the point sx2, y2d, show that yC x dy 2 y dx −x1y2 2 x2 y1 (b) If the vertices of a polygon, in counterclockwise order, are sx1, y1d, sx2, y2d, . . . , sxn, ynd, show that the area of the polygon is

A −1 2fsx1y2 2 x2y1d 1 sx2y3 2 x3y2d 1 ∙∙∙ 1 sxn21yn 2 xnyn21d 1 sxny1 2 x1yndg

(c) Find the area of the pentagon with vertices s0, 0d, s2, 1d, s1, 3d, s0, 2d, and s21, 1d. ;
