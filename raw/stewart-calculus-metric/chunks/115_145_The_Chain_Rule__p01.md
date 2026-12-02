# 14.5 The Chain Rule

The Chain Rule

Recall that the Chain Rule for functions of a single variable gives the rule for differenti­ ating a composite function: if y −fsxd and x −tstd, where f and t are differentiable functions, then y is indirectly a differentiable function of t and

dy | dt −dy | dx dx dt

In this section we extend the Chain Rule to functions of more than one variable.

■ The Chain Rule: Case 1 For functions of more than one variable, the Chain Rule has several versions, each of them giving a rule for differentiating a composite function. The first version (Theorem 1) deals with the case where z −fsx, yd and each of the variables x and y is, in turn, a function of a variable t. This means that z is indirectly a function of t, z −fststd, hstdd, and the Chain Rule gives a formula for differentiating z as a function of t. We assume that f is differentiable (Definition 14.4.7). Recall that this is the case when fx and fy are continuous (Theorem 14.4.8).

1 The Chain Rule (Case 1) Suppose that z −fsx, yd is a differentiable function of x and y, where x −tstd and y −hstd are both differentiable functions of t. Then z is a differentiable function of t and

dz | dt −−f | −x dx | dt 1 −f | −y dy dt

PROOF A change of Dt in t produces changes of Dx in x and Dy in y. These, in turn, produce a change of Dz in z, and from Definition 14.4.7 we have

Dz −−f −x Dx 1 −f −y Dy 1 «1 Dx 1 «2 Dy where «1 l 0 and «2 l 0 as sDx, Dyd l s0, 0d. [If the functions «1 and «2 are not defined at s0, 0d, we can define them to be 0 there.] Dividing both sides of this equation by Dt, we have

Dz | Dt −−f | −x Dx | Dt 1 −f | −y Dy | Dt 1 «1 Dx | Dt 1 «2 Dy Dt 14.5 2. Suppose that the possible changes in power x and drag y are small. Find the linear approximation to the function f sx, yd. What does this approximation tell you about the effect of a small increase in power versus a small decrease in drag? 3. Calculate fxxsx, yd and fyysx, yd. Based on the signs of these derivatives, does the linear approximation in Problem 2 result in an overestimate or an underestimate for an increase in power? What about for a decrease in drag? Use your answer to explain why, for changes in power or drag that are not very small, a decrease in drag is more effective. 4. Graph the level curves of f sx, yd. Explain how the shapes of these curves relate to your answers to Problems 2 and 3.

If we now let Dt l 0, then Dx −tst 1 Dtd 2 tstd l 0 because t is differentiable and therefore continuous. Similarly, Dy l 0. This, in turn, means that «1 l 0 and «2 l 0, so

dz dt −lim Dt l 0 Dz Dt −−f −x lim Dt l 0 Dx Dt 1 −f −y lim Dt l 0 Dy Dt 1 a lim Dt l 0«1b lim Dt l 0 Dx Dt 1 a lim Dt l 0 «2b lim Dt l 0 Dy Dt −−f | −x dx | dt 1 −f | −y dy | dt 1 0 dx | dt 1 0 dy dt −−f | −x dx | dt 1 −f | −y dy dt  ■

Since we often write −zy−x in place of −fy−x, we can rewrite the Chain Rule in the form dz | dt −−z | −x dx | dt 1 −z | −y dy dt

EXAMPLE 1 If z −x 2y 1 3xy4, where x −sin 2t and y −cos t, find dzydt when t −0. SOLUTION The Chain Rule gives

dz | dt −−z | −x dx | dt 1 −z | −y dy dt −s2xy 1 3y 4ds2 cos 2td 1 sx 2 1 12xy 3ds2sin td

It’s not necessary to substitute the expressions for x and y in terms of t. We simply observe that when t −0, we have x −sin 0 −0 and y −cos 0 −1. Therefore

dz dt Z t−0 −s0 1 3ds2 cos 0d 1 s0 1 0ds2sin 0d −6 ■

The derivative in Example 1 can be interpreted as the rate of change of z with respect to t as the point sx, yd moves along the curve C with parametric equations x −sin 2t, y −cos t. (See Figure 1.) In particular, when t −0, the point sx, yd is s0, 1d and dzydt −6 is the rate of increase as we move along the curve C through s0, 1d. If, for instance, z −Tsx, yd −x 2y 1 3xy 4 represents the temperature at the point sx, yd, then the composite function z −Tssin 2t, cos td represents the temperature at points on C and the derivative dzydt represents the rate at which the temper­ature changes along C.

EXAMPLE 2 The pressure P (in kilopascals), volume V (in liters), and temperature T (in kelvins) of a mole of an ideal gas are related by the equation PV −8.31T. Find the rate at which the pressure is changing when the temperature is 300 K and increas­ing at a rate of 0.1 Kys and the volume is 100 L and increasing at a rate of 0.2 Lys. SOLUTION If t represents the time elapsed in seconds, then at the given instant we have T −300, dTydt −0.1, V −100, dVydt −0.2. Since P −8.31 T V Notice the similarity to the definition of the differential: dz −−z −x dx 1 −z −y dy

x (0, 1) y

C

FIGURE 1 The curve x −sin 2t, y −cos t

the Chain Rule gives

dP | dt −−P | −T dT | dt 1 −P | −V dV | dt −8.31 | V dT | dt 2 8.31T | V 2 dV dt −8.31 100 s0.1d 2 8.31s300d 1002 s0.2d −20.04155

The pressure is decreasing at a rate of about 0.042 kPays. ■

■ The Chain Rule: Case 2 We now consider the situation where z −fsx, yd but each of x and y is a function of two variables s and t: x −tss, td, y −hss, td. Then z is indirectly a function of s and t and we wish to find −zy−s and −zy−t. Recall that in computing −zy−t we hold s fixed and compute the ordinary derivative of z with respect to t. Therefore we can apply Theorem 1 to obtain

−z | −t −−z | −x −x | −t 1 −z | −y −y −t

A similar argument holds for −zy−s and so we have proved the following version of the Chain Rule.

2 The Chain Rule (Case 2) Suppose that z −fsx, yd is a differentiable function of x and y, where x −tss, td and y −hss, td are differentiable functions of s and t. Then −z | −s −−z | −x −x | −s 1 −z | −y −y | −s −z | −t −−z | −x −x | −t 1 −z | −y −y −t

EXAMPLE 3 If z −e x sin y, where x −st 2 and y −s 2t, find −zy−s and −zy−t. SOLUTION Applying Case 2 of the Chain Rule, we get

−z | −s −−z | −x −x | −s 1 −z | −y −y −s −se x sin ydst 2d 1 se x cos yds2std −z | −t −−z | −x −x | −t 1 −z | −y −y −t −se x sin yds2std 1 se x cos ydss 2d

If we wish, we can now express −zy−s and −zy−t solely in terms of s and t by substituting x −st 2, y −s 2t, to get −z −s −t 2e st 2 sin ss 2td 1 2ste st 2 cosss 2td −z −t −2ste st 2 sin ss 2td 1 s 2e st 2 cosss 2td ■

Case 2 of the Chain Rule contains three types of variables: s and t are independent variables, x and y are called intermediate variables, and z is the dependent variable. Notice that Theorem 2 has one term for each intermediate variable and each of these terms resembles the one-dimensional Chain Rule (see Equation 3.4.2). To remember the Chain Rule, it’s helpful to draw the tree diagram in Figure 2. We draw branches from the dependent variable z to the intermediate variables x and y to z

y x

s | t | s | t x s x t y t y s z x z y

FIGURE 2

indicate that z is a function of x and y. Then we draw branches from x and y to the independent variables s and t. On each branch we write the corresponding partial derivative. To find −zy−s, we find the product of the partial derivatives along each path from z to s and then add these products: −z | −s −−z | −x −x | −s 1 −z | −y −y −s

Similarly, we find −zy−t by using the paths from z to t.

■ The Chain Rule: General Version Now we consider the general situation in which a dependent variable u is a function of n intermediate variables x1, . . . , xn, each of which is, in turn, a function of m indepen­ dent variables t1, . . . , tm. Notice that there are n terms, one for each intermediate variable. The proof is similar to that of Case 1.

3 The Chain Rule (General Version) Suppose that u is a differentiable function of the n variables x1, x2, . . . , xn and each xj is a differentiable function of the m variables t1, t2, . . . , tm. Then u is a function of t1, t2, . . . , tm and

−u −ti −−u −x1 −x1 −ti 1 −u −x2 −x2 −ti 1 ∙∙∙1 −u −xn −xn −ti

for each i −1, 2, . . . , m.

EXAMPLE 4 Write out the Chain Rule for the case where w −fsx, y, z, td and x −xsu, vd, y −ysu, vd, z −zsu, vd, and t −tsu, vd. SOLUTION We apply Theorem 3 with n −4 and m −2. Figure 3 shows the tree diagram. Although we haven’t written the derivatives on the branches, it’s understood that if a branch leads from y to u, then the partial derivative for that branch is −yy−u. With the aid of the tree diagram, we can now write the required expressions:

−w | −u −−w | −x −x | −u 1 −w | −y −y | −u 1 −w | −z −z | −u 1 −w | −t −t −u

−w | −v −−w | −x −x | −v 1 −w | −y −y | −v 1 −w | −z −z | −v 1 −w | −t −t −v  ■

EXAMPLE 5 If u −x 4y 1 y 2z3, where x −rse t, y −rs 2e 2t, and z −r 2s sin t, find the value of −uy−s when r −2, s −1, t −0. SOLUTION With the help of the tree diagram in Figure 4, we have

−u | −s −−u | −x −x | −s 1 −u | −y −y | −s 1 −u | −z −z −s −s4x 3ydsre td 1 sx 4 1 2yz3ds2rse2td 1 s3y 2z2dsr 2 sin td

When r −2, s −1, and t −0, we have x −2, y −2, and z −0, so

−u −s −s64ds2d 1 s16ds4d 1 s0ds0d −192 ■ w

x | y | t

u | v | u | v | u | v z

u v

FIGURE 3

u

x | y | z

r | s | t | r | s | t | r | s | t FIGURE 4

EXAMPLE 6 If tss, td −fss 2 2 t 2, t 2 2 s 2d and f is differentiable, show that t satisfies the equation t −t −s 1 s −t −t −0 SOLUTION Let x −s 2 2 t 2 and y −t 2 2 s 2. Then tss, td −fsx, yd and the Chain Rule gives −t | −s −−f | −x −x | −s 1 −f | −y −y | −s −−f | −x s2sd 1 −f −y s22sd

−t | −t −−f | −x −x | −t 1 −f | −y −y | −t −−f | −x s22td 1 −f −y s2td

Therefore

t −t −s 1 s −t −t −S2st −f −x 2 2st −f −yD 1S22st −f −x 1 2st −f −yD −0 ■

EXAMPLE 7 If z −fsx, yd has continuous second-order partial derivatives and x −r 2 1 s 2 and y −2rs, find expressions for (a) −zy−r and (b) −2zy−r 2. SOLUTION (a) The Chain Rule gives

−z | −r −−z | −x −x | −r 1 −z | −y −y | −r −−z | −x s2rd 1 −z −y s2sd

(b) Applying the Product Rule to the expression in part (a), we get

4 −2z −r 2 −− −r S2r −z −x 1 2s −z −yD −2 −z −x 1 2r − −r S −z −xD 1 2s − −r S −z −yD But, using the Chain Rule again (see Figure 5), we have

− −r S −z −xD −− −x S −z −xD −x −r 1 − −y S −z −xD −y −r −−2z −x 2 s2rd 1 −2z −y −x s2sd

− −r S −z −yD −− −x S −z −yD −x −r 1 − −y S −z −yD −y −r − −2z −x −y s2rd 1 −2z −y 2 s2sd

Putting these expressions into Equation 4 and using the equality of the mixed secondorder derivatives, we obtain

−2z −r 2 −2 −z −x 1 2rS2r −2z −x 2 1 2s −2z −y −xD 1 2sS2r −2z −x −y 1 2s −2z −y 2D −2 −z | −x 1 4r 2 −2z | −x 2 1 8rs −2z | −x −y 1 4s 2 −2z −y 2  ■ z x

y x

r | s r | s FIGURE 5

■ Implicit Differentiation The Chain Rule can be used to give a more complete description of the process of implicit differentiation that was introduced in Sections 3.5 and 14.3. We suppose that an equation of the form Fsx, yd −0 defines y implicitly as a differentiable function of x, that is, y −fsxd, where Fsx, fsxdd −0 for all x in the domain of f. If F is differentiable, we can apply Case 1 of the Chain Rule to differentiate both sides of the equation Fsx, yd −0 with respect to x. Since both x and y are functions of x, we obtain

−F | −x dx | dx 1 −F | −y dy dx −0

But dxydx −1, so if −Fy−y ± 0 we solve for dyydx and obtain

5 dy dx −2 −F −x −F −y −2 Fx Fy

To derive this equation we assumed that Fsx, yd −0 defines y implicitly as a function of x. The Implicit Function Theorem, proved in advanced calculus, gives conditions under which this assumption is valid: it states that if F is defined on a disk containing sa, bd, where Fsa, bd −0, Fysa, bd ± 0, and Fx and Fy are continuous on the disk, then the equation Fsx, yd −0 defines y as a function of x near the point sa, bd and the derivative of this function is given by Equation 5.

EXAMPLE 8 Find y9 if x 3 1 y 3 −6xy. SOLUTION The given equation can be written as

Fsx, yd −x 3 1 y 3 2 6xy −0

so Equation 5 gives

dy dx −2 Fx Fy −2 3x 2 2 6y 3y 2 2 6x −2 x 2 2 2y y 2 2 2x  ■

Now we suppose that z is given implicitly as a function z −fsx, yd by an equation of the form Fsx, y, zd −0. This means that Fsx, y, fsx, ydd −0 for all sx, yd in the domain of f. If F and f are differentiable, then we can use the Chain Rule to differentiate the equation Fsx, y, zd −0 as follows:

−F | −x −x | −x 1 −F | −y −y | −x 1 −F | −z −z −x −0

But − −x sxd −1 and − −x syd −0

so this equation becomes

−F | −x 1 −F | −z −z −x −0 The solution to Example 8 should be compared to the one in Example 3.5.2.

14.5 Exercises 1–2 Find dzydt in two ways: by using the Chain Rule, and by first substituting the expressions for x and y to write z as a function of t. Do your answers agree? 1. z −x 2y 1 xy 2, x −3t, y −t 2

2. z −xye y, x −t 2, y −5t

3–8 Use the Chain Rule to find dzydt or dwydt. 3. z −xy 3 2 x 2y, x −t 2 1 1, y −t 2 2 1

4. z −x 2 y x 1 2y, x −et, y −e2t

5. z −sin x cos y, x −st , y −1yt 6. z −s1 1 xy , x −tan t, y −arctan t 7. w −xe yyz, x −t 2, y −1 2 t, z −1 1 2t

8. w −lnsx 2 1 y 2 1 z2 , x −sin t, y −cos t, z −tan t 9–10 Find −zy−s and −zy−t in two ways: by using the Chain Rule, and by first substituting the expressions for x and y to write z as a function of s and t. Do your answers agree? 9. z −x 2 1 y 2, x −2s 1 3t, y −s 1 t 10. z −x 2 sin y, x −s2t, y −st

11–16 Use the Chain Rule to find −zy−s and −zy−t. 11. z −sx 2 yd5, x −s 2t, y −st 2 12. z −tan21sx 2 1 y 2d, x −s ln t, y −tes 13. z −lns3x 1 2yd, x −s sin t, y −t cos s 14. z −sx e xy, x −1 1 st, y −s 2 2 t 2 15. z −ssin dyr, r −st, −s 2 1 t 2 16. z −tansuyvd, u −2s 1 3t, v −3s 2 2t

17. Suppose f is a differentiable function of x and y, and pstd −ststd, h stdd, ts2d −4, t9s2d −23, hs2d −5, h9s2d −6, fxs4, 5d −2, fys4, 5d −8. Find p9s2d. If −Fy−z ± 0, we solve for −zy−x and obtain the first formula in Equations 6. The formula for −zy−y is obtained in a similar manner.

6 −z −x −2 −F −x −F −z −2 Fx Fz −z −y −2 −F −y −F −z −2 Fy Fz

Again, a version of the Implicit Function Theorem stipulates conditions under which our assumption is valid: if F is defined within a sphere containing sa, b, cd, where Fsa, b, cd −0, Fzsa, b, cd ± 0, and Fx, Fy, and Fz are continuous inside the sphere, then the equation Fsx, y, zd −0 defines z as a function of x and y near the point sa, b, cd and this function is differentiable, with partial derivatives given by (6).

EXAMPLE 9 Find −z −x and −z −y if x 3 1 y 3 1 z3 1 6xyz 1 4 −0. SOLUTION Let Fsx, y, zd −x 3 1 y 3 1 z3 1 6xyz 1 4. Then, from Equations 6, we have

−z −x −2 Fx Fz −2 3x 2 1 6yz 3z2 1 6xy −2 x 2 1 2yz z2 1 2xy

−z −y −2 Fy Fz −2 3y 2 1 6xz 3z2 1 6xy −2 y 2 1 2xz z2 1 2xy  ■ The solution to Example 9 should be compared to the one in Example 14.3.5.

18. Let Rss, td −Gsuss, td, vss, tdd, where G, u, and v are differentiable, us1, 2d −5, uss1, 2d −4, uts1, 2d −23, vs1, 2d −7, vss1, 2d −2, vts1, 2d −6, Gus5, 7d −9, Gvs5, 7d −22. Find Rss1, 2d and Rts1, 2d.

19. Suppose f is a differentiable function of x and y, and tsu, vd −f se u 1 sin v, e u 1 cos vd. Use the table of values to calculate tus0, 0d and tvs0, 0d.

f | t | fx | fy s0, 0d | 3 | 6 | 4 | 8 s1, 2d | 6 | 3 | 2 | 5

20. Suppose f is a differentiable function of x and y, and tsr, sd −f s2r 2 s, s 2 2 4rd. Use the table of values in Exercise 19 to calculate trs1, 2d and tss1, 2d.

21–24 Use a tree diagram to write out the Chain Rule for the given case. Assume all functions are differentiable. 21. u −f sx, yd, where x −xsr, s, td, y −ysr, s, td

22. w −f sx, y, zd, where x −xsu, vd, y −ysu, vd, z −zsu, vd

23. T −Fs p, q, rd, where p −psx, y, zd, q −qsx, y, zd, r −rsx, y, zd

24. R −Fst, ud where t −tsw, x, y, zd, u −usw, x, y, zd

25–30 Use the Chain Rule to find the indicated partial derivatives. 25. z −x 4 1 x 2y, x −s 1 2t 2 u, y −stu2; −z | −s , −z | −t , −z −u when s −4, t −2, u −1

26. T − v 2u 1 v , u −pqsr , v −psq r; −T | −p , −T | −q , −T −r when p −2, q −1, r −4

27. w −xy 1 yz 1 zx, x −r cos , y −r sin , z −r ; −w −r , −w − when r −2, −y2

28. P −su 2 1 v2 1 w 2 , u −xe y, v −ye x, w −e xy; −P −x , −P −y when x −0, y −2

29. N −p 1 q p 1 r , p −u 1 vw, q −v 1 uw, r −w 1 uv; −N | −u , −N | −v , −N −w when u −2, v −3, w −4 30. u −xe t y, x − 2, y − 2, t − 2 ; −u | − , −u | − , −u − when −21,  −2,  −1

31–34 Use Equation 5 to find dyydx. 31. y cos x −x 2 1 y 2 32. cossxyd −1 1 sin y 33. tan21sx 2yd −x 1 xy 2 34. e y sin x −x 1 xy

35–38 Use Equations 6 to find −zy−x and −zy−y. 35. x 2 1 2y 2 1 3z2 −1 36. x 2 2 y 2 1 z2 2 2z −4 37. e z −xyz 38. yz 1 x ln y −z2

39. The temperature at a point sx, yd is Tsx, yd, measured in degrees Celsius. A bug crawls so that its position after t seconds is given by x −s1 1 t , y −2 1 1 3t, where x and y are measured in centimeters. The temperature func­tion satisfies Txs2, 3d −4 and Tys2, 3d −3. How fast is the temperature rising on the bug’s path after 3 seconds? 40. Wheat production W in a given year depends on the average temperature T and the annual rainfall R. Scientists estimate that the average temperature is rising at a rate of 0.15°Cyyear and rainfall is decreasing at a rate of 0.1 cmyyear. They also estimate that at current production levels, −Wy−T −22 and −Wy−R −8. (a) What is the significance of the signs of these partial derivatives? (b) Estimate the current rate of change of wheat production, dWydt. 41. The speed of sound traveling through ocean water with salinity 35 parts per thousand has been modeled by the equation C −1449.2 1 4.6T 2 0.055T 2 1 0.00029T 3 1 0.016D where C is the speed of sound (in meters per second), T is the temperature (in degrees Celsius), and D is the depth below the ocean surface (in meters). A scuba diver began a leisurely dive into the ocean water; the diver’s depth and the surrounding water temperature over time are recorded in the following graphs. Estimate the rate of change (with respect to time) of the speed of sound through the ocean water experienced by the diver 20 minutes into the dive. What are the units?

t (min) D

5 10

10 | 20 | 30 | 40 15 20

t (min) T

10 12

10 | 20 | 30 | 40 14 16

8

Depth Water temperature

A train is approaching you from the opposite direction on the other track at 40 mys, accelerating at 1.4 mys2, and sounds its whistle, which has a frequency of 460 Hz. At that instant, what is the perceived frequency that you hear and how fast is it changing?

49–50 Assume that all the given functions are differentiable. 49. If z −f sx, yd, where x −r cos and y −r sin , (a) find −zy−r and −zy− and (b) show that S −z −xD 2 1S −z −yD 2 −S −z −rD 2 1 1 r 2 S −z − D 2

50. If u −f sx, yd, where x −e s cos t and y −e s sin t, show that S −u −xD 2 1S −u −yD 2 −e22sFS −u −sD 2 1S −u −tD 2G 51–55 Assume that all the given functions have continuous second-order partial derivatives. 51. Show that any function of the form z −f sx 1 atd 1 tsx 2 atd is a solution of the wave equation

−2z −t 2 −a 2 −2z −x 2

[Hint: Let u −x 1 at, v −x 2 at.] 52. If u −f sx, yd, where x −e s cos t and y −e s sin t, show that

−2u −x 2 1 −2u −y 2 −e22sF −2u −s 2 1 −2u −t 2G 53. If z −f sx, yd, where x −r 2 1 s 2 and y −2rs, find −2zy−r −s. (Compare with Example 7.)

54. If z −f sx, yd, where x −r cos and y −r sin , find (a) −zy−r, (b) −zy− , and (c) −2zy−r − .

55. If z −f sx, yd, where x −r cos and y −r sin , show that

−x 2 1 −2z | −2z | −y 2 −−2z | −r 2 1 1 | r 2 −2z | − 2 1 1 | r −z −r

56–58 Homogeneous Functions A function f is called homogeneous of degree n if it satisfies the equation f stx, tyd −t nf sx, yd for all t, where n is a positive integer and f has continuous second-order partial derivatives.

56. Verify that f sx, yd −x 2y 1 2xy 2 1 5y 3 is homogeneous of degree 3. 42. The radius of a right circular cone is increasing at a rate of 4.6 cmys while its height is decreasing at a rate of 6.5 cmys. At what rate is the volume of the cone changing when the radius is 300 cm and the height is 350 cm?

43. The length ,, width w, and height h of a box change with time. At a certain instant the dimensions are , −1 m and w −h −2 m, and , and w are increasing at a rate of 2 mys while h is decreasing at a rate of 3 mys. At that instant find the rates at which the following quantities are changing. (a) The volume (b) The surface area (c) The length of a diagonal

44. The voltage V in a simple electrical circuit is slowly decreasing as the battery wears out. The resistance R is slowly increasing as the resistor heats up. Use Ohm’s Law, V −IR, to find how the current I is changing at the moment when R −400 V, I −0.08 A, dVydt −20.01 Vys, and dRydt −0.03 Vys.

45. The pressure of 1 mole of an ideal gas is increasing at a rate of 0.05 kPays and the temperature is increasing at a rate of 0.15 Kys. Use the equation PV −8.31T in Example 2 to find the rate of change of the volume when the pressure is 20 kPa and the temperature is 320 K.

46.  A manufacturer has modeled its yearly production function P (the value of its entire production, in millions of dollars) as a Cobb-Douglas function

PsL, Kd −1.47L0.65K 0.35

where L is the number of labor hours (in thousands) and K is the invested capital (in millions of dollars). Suppose that when L −30 and K −8, the labor force is decreasing at a rate of 2000 labor hours per year and capital is increasing at a rate of $500,000 per year. Find the rate of change of production.

47. One side of a triangle is increasing at a rate of 3 cmys and a second side is decreasing at a rate of 2 cmys. If the area of the triangle remains constant, at what rate does the angle between the sides change when the first side is 20 cm long, the second side is 30 cm, and the angle is y6?

48. Doppler Effect A sound with frequency fs is produced by a source traveling along a line with speed vs. If an observer is traveling with speed vo along the same line from the opposite direction toward the source, then the frequency of the sound heard by the observer is fo −S c 1 vo c 2 vsD fs where c is the speed of sound, about 332 mys. (This is the Doppler effect.) Suppose that, at a particular moment, you are in a train traveling at 34 mys and accelerating at 1.2 mys2.
