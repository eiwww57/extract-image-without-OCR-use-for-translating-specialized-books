# 14.4 Tangent Planes and Linear Approximations

Tangent Planes and Linear Approximations

One of the most important ideas in single-variable calculus is that as we zoom in toward a point on the graph of a differentiable function, the graph becomes indistinguishable from its tangent line and we can approximate the function by a linear function. (See Sect­ion 3.10.) Here we develop similar ideas in three dimensions. As we zoom in toward a point on a surface that is the graph of a differentiable func­tion of two variables, the surface looks more and more like a plane (its tangent plane) and we can approximate the function by a linear function of two variables. We also extend the idea of a differential to functions of two or more variables.

■ Tangent Planes Suppose a surface S has equation z −fsx, yd, where f has continuous first partial derivatives, and let Psx0, y0, z0d be a point on S. As in Section 14.3, let C1 and C2 be the curves obtained by intersecting the vertical planes y −y0 and x −x0 with the surface S. Then the point P lies on both C1 and C2. Let T1 and T2 be the tangent lines to the curves C1 and C2 at the point P. Then the tangent plane to the surface S at the point P is defined to be the plane that contains both tangent lines T1 and T2. (See Figure 1.) We will see in Section 14.6 that if C is any other curve that lies on the surface S and passes through P, then its tangent line at P also lies in the tangent plane. Therefore you can think of the tangent plane to S at P as consisting of all possible tangent lines at P to curves that lie on S and pass through P. The tangent plane at P is the plane that most closely approx­imates the surface S near the point P. We know from Equation 12.5.7 that any plane passing through the point Psx0, y0, z0d has an equation of the form Asx 2 x0d 1 Bsy 2 y0d 1 Csz 2 z0d −0 14.4

FIGURE 1 The tangent plane contains the tangent lines T1 and T2. y

x z

T¡

T™ C¡

C™ P

0 2. Similarly, show that assumption (iii) implies that if L is held constant sL −L 0d, then PsL0, Kd −C2sL0dK . 3. Comparing the results of Problems 1 and 2, conclude that PsL, Kd −bL K  where b is a constant that is independent of both L and K. Cobb and Douglas assumed that 1  −1, so that PsL, Kd −bL K 12 In this case, if labor and capital are both increased by a factor m, then by what factor is production increased? 4. Show that PsL, Kd −bL K 12 satisfies the partial differential equation

L −P −L 1 K −P −K −P

5. Cobb and Douglas used the function PsL, Kd −1.01L0.75K 0.25 to model the American economy from 1899 to 1922. Find the marginal productivity of labor and the marginal productivity of capital in the year 1920, when L −194 and K −407, and interpret the results. In that year, which would have benefited production more, an increase in capital investment or an increase in spending on labor?

By dividing this equation by C and letting a −2AyC and b −2ByC, we can write it in the form 1 z 2 z0 −asx 2 x0d 1 bsy 2 y0d If Equation 1 represents the tangent plane at P, then its intersection with the plane y −y0 must be the tangent line T1. Setting y −y0 in Equation 1 gives z 2 z0 −asx 2 x0d where y −y0 and we recognize this as the equation (in point-slope form) of a line with slope a. But from Section 14.3 we know that the slope of the tangent T1 is fxsx0, y0d. Therefore a −fxsx0, y0d. Similarly, putting x −x0 in Equation 1, we get z 2 z0 −bsy 2 y0d, which must represent the tangent line T2, so b −fysx0, y0d.

2 Equation of a Tangent Plane Suppose f has continuous partial derivatives. An equation of the tangent plane to the surface z −fsx, yd at the point Psx0, y0, z0d is z 2 z0 −fxsx0, y0dsx 2 x0d 1 fysx0, y0dsy 2 y0d

EXAMPLE 1 Find the tangent plane to the elliptic paraboloid z −2x 2 1 y 2 at the point s1, 1, 3d. SOLUTION Let fsx, yd −2x 2 1 y 2. Then fxsx, yd −4x fysx, yd −2y fxs1, 1d −4 fys1, 1d −2 Then (2) gives the equation of the tangent plane at s1, 1, 3d as z 2 3 −4sx 2 1d 1 2sy 2 1d or | z −4x 1 2y 2 3 |  | ■

Figure 2(a) shows the elliptic paraboloid and its tangent plane at (1, 1, 3) that we found in Example 1. In parts (b) and (c) we zoom in toward the point (1, 1, 3). Notice that the more we zoom in, the flatter the graph appears and the more it resembles its tangent plane.

(c) 2 1 0

2 1 0 40

20

0

_20

y z

x (b) 2 0 _2

2 0 _2 40

20

0

_20

y z

x

(a) 40 20 0 _20

y z

4 2 0 _2 _4

x 4 2 0 _2 _4

FIGURE 2 The elliptic paraboloid z −2x 2 1 y 2 appears to coincide with its tangent plane as we zoom in toward s1, 1, 3d. Note the similarity between the equation of a tangent plane and the equation of a tangent line: y 2 y0 −f9sx0dsx 2 x0d

In Figure 3 we corroborate this impression by zooming in toward the point (1, 1) on a contour map of the function fsx, yd −2x 2 1 y 2. Notice that the more we zoom in, the more the level curves look like equally spaced parallel lines, which is characteristic of a plane.

0.95 1.05 1.05

0.8 1.2 1.2

0.5 1.5 1.5

■ Linear Approximations In Example 1 we found that an equation of the tangent plane to the graph of the function fsx, yd −2x 2 1 y 2 at the point s1, 1, 3d is z −4x 1 2y 2 3. Therefore, in view of the visual evidence in Figures 2 and 3, the linear function of two variables

Lsx, yd −4x 1 2y 2 3

is a good approximation to fsx, yd when sx, yd is near s1, 1d. The function L is called the linearization of f at s1, 1d and the approximation

fsx, yd < 4x 1 2y 2 3

is called the linear approximation or tangent plane approximation of f at s1, 1d. For instance, at the point s1.1, 0.95d the linear approximation gives

fs1.1, 0.95d < 4s1.1d 1 2s0.95d 2 3 −3.3 which is quite close to the true value of fs1.1, 0.95d −2s1.1d2 1 s0.95d2 −3.3225. But if we take a point farther away from s1, 1d, such as s2, 3d, we no longer get a good approxi­mation. In fact, Ls2, 3d −11 whereas fs2, 3d −17. In general, we know from (2) that an equation of the tangent plane to the graph of a function f of two variables at the point sa, b, fsa, bdd is

z −fsa, bd 1 fxsa, bdsx 2 ad 1 fysa, bdsy 2 bd

The linear function whose graph is this tangent plane, namely

3 Lsx, yd −fsa, bd 1 fxsa, bdsx 2 ad 1 fysa, bdsy 2 bd

is called the linearization of f at sa, bd and the approximation

4 fsx, yd < fsa, bd 1 fxsa, bdsx 2 ad 1 fysa, bdsy 2 bd

is called the linear approximation or the tangent plane approximation of f at sa, bd. FIGURE 3 Zooming in toward (1, 1) on a contour map of fsx, yd −2x 2 1 y 2

We have defined tangent planes for surfaces z −fsx, yd, where f has continuous first partial derivatives. What happens if fx and fy are not continuous? Figure 4 pictures such a function; its equation is fsx, yd −H 0 xy x 2 1 y 2 if

if sx, yd ± s0, 0d

sx, yd −s0, 0d

You can verify (see Exercise 54) that its partial derivatives exist at the origin and, in fact, fxs0, 0d −0 and fys0, 0d −0, but fx and fy are not continuous. The linear approximation would be fsx, yd < 0, but fsx, yd −1 2 at all points on the line y −x. So a function of two variables can behave badly even though both of its partial derivatives exist. To rule out such behavior, we formulate the idea of a differentiable function of two variables. Recall that for a function of one variable, y −fsxd, if x changes from a to a 1 Dx, we defined the increment of y as

Dy −fsa 1 Dxd 2 fsad

In Chapter 3 we showed that if f is differentiable at a, then

5 Dy −f9sad Dx 1 « Dx where « l 0 as Dx l 0

Now consider a function of two variables, z −fsx, yd, and suppose x changes from a to a 1 Dx and y changes from b to b 1 Dy. Then the corresponding increment of z is

6 Dz −fsa 1 Dx, b 1 Dyd 2 fsa, bd

Thus the increment Dz represents the change in the value of f when sx, yd changes from sa, bd to sa 1 Dx, b 1 Dyd. By analogy with (5) we define the differentiability of a function of two variables as follows.

7

Dz −fxsa, bd Dx 1 fysa, bd Dy 1 «1 Dx 1 «2 Dy

where «1 and «2 are functions of Dx and Dy such that «1 and «2 l 0 as sDx, Dyd l s0, 0d.

Definition 7 says that a differentiable function is one for which the linear approximation (4) is a good approximation when sx, yd is near sa, bd. In other words, the tangent plane approximates the graph of f well near the point of tangency. It’s sometimes hard to use Definition 7 directly to check the differentiability of a function, but the next theorem provides a convenient sufficient condition for differentiability.

8 Theorem If the partial derivatives fx and fy exist near sa, bd and are continuous at sa, bd, then f is differentiable at sa, bd. Theorem 8 is proved in Appendix F. z y

x

FIGURE 4 f sx, yd − xy x 2 1 y 2 if sx, yd ± s0, 0d, f s0, 0d −0

This is Equation 3.4.7.

Definition If z −fsx, yd, then f is differentiable at sa, bd if Dz can be expressed in the form

EXAMPLE 2 Show that fsx, yd −xe xy is differentiable at (1, 0) and find its linearization there. Then use it to approximate fs1.1, 20.1d. SOLUTION The partial derivatives are fxsx, yd −e xy 1 xye xy fysx, yd −x 2e xy fxs1, 0d −1 fys1, 0d −1 Both fx and fy are continuous functions, so f is differentiable by Theorem 8. The lin­earization is Lsx, yd −fs1, 0d 1 fxs1, 0dsx 2 1d 1 fys1, 0dsy 2 0d −1 1 1sx 2 1d 1 1 y −x 1 y The corresponding linear approximation is xe xy < x 1 y so fs1.1, 20.1d < 1.1 2 0.1 −1 Compare this with the actual value of fs1.1, 20.1d −1.1e 20.11 < 0.98542. ■

EXAMPLE 3 At the beginning of Section 14.3 we discussed the heat index (perceived temperature) I as a function of the actual temperature T and the relative humidity H and gave the following table of values from the National Weather Service.

T H Relative humidity (%)

Actual temperature (°C) 26 28 30 32 34 36 40 | 45 | 50 | 55 | 60 | 65 | 70 | 75 | 80 28 31 34 37 41 43 28 32 35 38 42 45 29 33 36 39 43 47 31 34 37 41 45 48 31 35 38 42 47 50 32 36 40 43 48 51 33 37 41 45 49 53 34 38 42 46 51 54 35 39 43 47 52 56

Find a linear approximation for the heat index I −fsT, Hd when T is near 30°C and H is near 60%. Use it to estimate the heat index when the actual temperature is 31°C and the relative humidity is 62%. SOLUTION We read from the table that fs30, 60d −38. At the beginning of Section 14.3 we used the tabular values to estimate that fTs30, 60d < 1.75 and fHs30, 60d < 0.3. So the linear approximation is fsT, Hd < fs30, 60d 1 fTs30, 60dsT 2 30d 1 fHs30, 60dsH 2 60d < 38 1 1.75sT 2 30d 1 0.3sH 2 60d In particular, fs31, 62d < 38 1 1.75s1d 1 0.3s2d −40.35 Therefore, when T −31°C and H −62%, the heat index is I < 40.4°C ■ 1 0 _1 6 4 2 0

y x z

1 0 Figure 5 shows the graphs of the function f and its linearization L in Example 2.

FIGURE 5

■ Differentials For a differentiable function of one variable, y −fsxd, we define the differential dx to be an independent variable; that is, dx can be given the value of any real number. The differential of y is then defined as

9 dy −f9sxd dx (See Section 3.10.) Figure 6 shows the relationship between the increment Dy and the differential dy : Dy represents the change in height of the curve y −fsxd and dy represents the change in height of the tangent line when x changes by an amount dx −Dx. For a differentiable function of two variables, z −fsx, yd, we define the differentials dx and dy to be independent variables; that is, they can be given any values. Then the differential dz, also called the total differential, is defined by

10 dz −fxsx, yd dx 1 fysx, yd dy −−z −x dx 1 −z −y dy

(Compare with Equation 9.) Sometimes the notation df is used in place of dz. If we take dx −Dx −x 2 a and dy −Dy −y 2 b in Equation 10, then the differential of z is dz −fxsa, bdsx 2 ad 1 fysa, bdsy 2 bd So, in the notation of differentials, the linear approximation (4) can be written as fsx, yd < fsa, bd 1 dz Figure 7 is the three-dimensional counterpart of Figure 6 and shows the geometric inter­ pretation of the differential dz and the increment Dz: dz represents the change in height of the tangent plane, whereas Dz represents the change in height of the surface z −fsx, yd when sx, yd changes from sa, bd to sa 1 Dx, b 1 Dyd.

y

x z

Îx=dx 0 {a, b, f(a, b)}

(a, b, 0) (a+Îx, b+Îy, 0) {a+Îx, b+Îy, f(a+Îx, b+Îy)}

f(a, b) f(a, b)

Îy=dy tangent plane z-f(a, b)=fx(a, b)(x-a)+fy(a, b)(y-b) surface z=f(x, y)

dz Îz

EXAMPLE 4 (a) If z −f sx, yd −x 2 1 3xy 2 y 2, find the differential dz. (b) If x changes from 2 to 2.05 and y changes from 3 to 2.96, compare the values of Dz and dz. a | a+Îx | x y

0 dx=Îx y=ƒ

dy Îy

y=f(a)+fª(a)(x-a) tangent line

FIGURE 6

FIGURE 7

SOLUTION (a) Definition 10 gives

dz −−z −x dx 1 −z −y dy −s2x 1 3yd dx 1 s3x 2 2yd dy

(b) Putting x −2, dx −Dx −0.05, y −3, and dy −Dy −20.04, we get dz −f2s2d 1 3s3dg0.05 1 f3s2d 2 2s3dgs20.04d −0.65 The increment of z is Dz −fs2.05, 2.96d 2 fs2, 3d −fs2.05d2 1 3s2.05ds2.96d 2 s2.96d2g 2 f22 1 3s2ds3d 2 32g −0.6449 Notice that Dz < dz but dz is easier to compute. ■

EXAMPLE 5 The base radius and height of a right circular cone are measured as 10 cm and 25 cm, respectively, with a possible error in measurement of as much as « cm in each. (a) Use differentials to estimate the maximum error in the calculated volume of the cone. (b) What is the estimated maximum error in volume if the radius and height are measured with errors up to 0.1 cm?

SOLUTION (a) The volume V of a cone with base radius r and height h is V −r 2hy3. So the differential of V is

dV −−V | −r dr 1 −V | −h dh −2rh 3 dr 1 r 2 3 dh Since each error is at most « cm, we have |Dr| < «, |Dh| < «. To estimate the largest error in the volume, we take the largest error in the measurement of r and of h. Therefore we take dr −« and dh −« along with r −10, h −25. This gives

DV < dV −500 3 « 1 100 3 « −200«

Thus the maximum error in the calculated volume is about 200« cm3. (b) If the largest error in each measurement is « −0.1 cm, then dV −200s0.1d < 63, so the estimated maximum error in volume is about 63 cm3. (Note that since the measured volume of the cone is V −s10d2s25dy3 < 2618, this is a relative error of 63y2618 < 0.024 or 2.4%.) ■

■ Functions of Three or More Variables Linear approximations, differentiability, and differentials can be defined in a similar manner for functions of more than two variables. A differentiable function is defined by an expression similar to the one in Definition 7. For such functions the linear approximation is fsx, y, zd < fsa, b, cd 1 fxsa, b, cdsx 2 ad 1 fysa, b, cdsy 2 bd 1 fzsa, b, cdsz 2 cd and the linearization Lsx, y, zd is the right side of this expression. In Example 4, dz is close to Dz because the tangent plane is a good approximation to the surface z −x 2 1 3xy 2 y 2 near s2, 3, 13d. (See Figure 8.)

60

0

5 | 3 | 1 2 x y z 20

4 40

2 4 _20 0 0

FIGURE 8

If w −fsx, y, zd, then the increment of w is Dw −fsx 1 Dx, y 1 Dy, z 1 Dzd 2 fsx, y, zd

The differential dw is defined in terms of the differentials dx, dy, and dz of the independ­ ent variables by dw −−w | −x dx 1 −w | −y dy 1 −w −z dz EXAMPLE 6 The dimensions of a rectangular box are measured to be 75 cm, 60 cm, and 40 cm, and each measurement is correct to within « cm. (a) Use differentials to estimate the largest possible error when the volume of the box is calculated from these measurements. (b) What is the estimated maximum error in the calculated volume if the measured dimensions are correct to within 0.2 cm?

SOLUTION (a) If the dimensions of the box are x, y, and z, then its volume is V −xyz and so

dV −−V | −x dx 1 −V | −y dy 1 −V −z dz −yz dx 1 xz dy 1 xy dz We are given that |Dx| < «, |Dy| < «, and |Dz| < «. To estimate the largest error in the volume, we therefore use dx −«, dy −«, and dz −« together with x −75, y −60, and z −40: DV < dV −s60ds40d« 1 s75ds40d« 1 s75ds60d« −9900« Thus the maximum error in the calculated volume is about 9900 times larger than the error in each measurement taken. (b) If the largest error in each measurement is « −0.2 cm, then dV −9900s0.2d −1980, so an error of only 0.2 cm in measuring each dimension could lead to an error of approximately 1980 cm3 in the calculated volume. (This may seem like a large error, but you can verify that it’s only about 1% of the volume of the box.) ■

14.4 Exercises

1–2 The graph of a function f is shown. Find an equation of the tangent plane to the surface z −f sx, yd at the specified point. 1. f sx, yd −16 2 x 2 2 y 2 2. f sx, yd −y 2 sin x

z=16-≈-¥ (2, 2, 8)

y

x z

z=¥VLQx (π/2, _2, 4) z

y 3–10 Find an equation of the tangent plane to the given surface at the specified point. 3. z −2x 2 1 y 2 2 5y, s1, 2, 24d 4. z −sx 1 2d2 2 2sy 2 1d2 2 5, s2, 3, 3d

5. z −e x2y, s2, 2, 1d

6. z −y 2e x, s0, 3, 9d

7. z −2sy yx, s21, 1, 22d 8. z −xyy 2, s24, 2, 21d

9. z −x sinsx 1 yd, s21, 1, 0d

10. z −lnsx 2 2yd, s3, 1, 0d

11–12 Graph the surface and the tangent plane at the given point. (Choose the domain and viewpoint so that you get a good view of both the surface and the tangent plane.) Then zoom in until the surface and the tangent plane become indistinguishable. 11. z −x 2 1 xy 1 3y 2, s1, 1, 5d 12. z −s9 1 x 2 y 2 , s2, 2, 5d

13–14 Draw the graph of f and its tangent plane at the given point. (Use a computer to compute the partial derivatives.) Then zoom in until the surface and the tangent plane become indistinguishable. 13. f sx, yd −1 1 cos2sx 2 yd 1 1 cos2sx 1 yd , S 3 , 6 , 7 4D 14. f sx, yd −e2xyy10(sx 1 sy 1 sxy ), s1, 1, 3e20.1d

15–22 Explain why the function is differentiable at the given point. Then find the linearization Lsx, yd of the function at that point. 15. f sx, yd −x 3y 2, s22, 1d 16. f sx, yd −y tan x, sy4, 2d 17. f sx, yd −1 1 x lnsxy 2 5d, s2, 3d 18. f sx, yd −sxy , s1, 4d 19. f sx, yd −x 2e y, s1, 0d 20. f sx, yd −1 1 y 1 1 x, s1, 3d

21. f sx, yd −4 arctansxyd, s1, 1d 22. f sx, yd −y 1 sinsxyyd, s0, 3d

23–24 Verify the linear approximation at s0, 0d.

23. e x cossxyd < x 1 1 24. y 2 1 x 1 1 < x 1 y 2 1

25. Given that f is a differentiable function with f s2, 5d −6, fxs2, 5d −1, and fys2, 5d −21, use a linear approximation to estimate f s2.2, 4.9d.

26. Find the linear approximation of the function f sx, yd −1 2 xy cos y at s1, 1d and use it to approximate f s1.02, 0.97d. Illustrate by graphing f and the tangent plane.

27. Find the linear approximation of the function f sx, y, zd −sx 2 1 y 2 1 z 2 at s3, 2, 6d and use it to approximate the number ss3.02d 2 1 s1.97d 2 1 s5.99d 2 . 28. The wave heights h in the open sea depend on the speed v of the wind and the length of time t that the wind has been blowing at that speed. Values of the function h −f sv, td are ;

; recorded in meters in the following table. Use the table to find a linear approximation to the wave height function when v is near 40 km/h and t is near 20 hours. Then estimate the wave heights when the wind has been blowing for 24 hours at 43 km/h.

1.5 2.8 4.3 5.8 7.4 2.2 4.0 6.4 8.9 11.3 2.4 4.9 7.7 11.0 14.4 2.5 5.2 8.6 12.2 16.6 2.7 5.5 9.5 13.8 19.0 2.8 5.8 10.1 14.7 20.5 2.8 5.9 10.2 15.3 21.1 v t | 5 | 10 | 15 | 20 | 30 | 40 | 50

40 60 80 100 120 Duration (hours)

Wind speed (km/h)

29. Use the table in Example 3 to find a linear approximation to the heat index function when the actual temperature is near 32°C and the relative humidity is near 65%. Then estimate the heat index when the actual temperature is 33°C and the relative humidity is 63%. 30. The wind-chill index W is the perceived temperature when the actual temperature is T and the wind speed is v, so we can write W −f sT, vd. The following table of values is an excerpt from Table 1 in Section 14.1. Use the table to find a linear approximation to the wind-chill index function when T is near 215°C and v is near 50 kmyh. Then estimate the wind-chill index when the temperature is 217°C and the wind speed is 55 kmyh.

18 24 30 37 20 26 33 39 21 27 34 41 22 29 35 42 23 30 36 43 T v | 20 | 30 | 40 | 50 | 60

10 15 20 25 Actual temperature (°C) 70 23 30 37 44 Wind speed (km/h)

31–38 Find the differential of the function. 31. m −p5q3 32. z −x lnsy 2 1 1d 33. z −e22x cos 2t 34. u −sx 2 1 3y 2 35. H −x 2y 4 1 y 3z 5 36. w −xze2y22z2 37. R −  2 cos  38. T − v 1 1 uvw

39. If z −5x 2 1 y 2 and sx, yd changes from s1, 2d to s1.05, 2.1d, compare the values of Dz and dz. 40. If z −x 2 2 xy 1 3y 2 and sx, yd changes from s3, 21d to s2.96, 20.95d, compare the values of Dz and dz.

48. The pressure, volume, and temperature of a mole of an ideal gas are related by the equation PV −8.31T, where P is measured in kilopascals, V in liters, and T in kelvins. Use differentials to find the approximate change in the pressure if the volume increases from 12 L to 12.3 L and the temperature decreases from 310 K to 305 K. 49. If R is the total resistance of three resistors, connected in paral­lel, with resistances R1, R2, R3, then

1 R −1 R1 1 1 R2 1 1 R3

If the resistances are measured in ohms as R1 −25 V, R2 −40 V, and R3 −50 V, with a possible error of 0.5% in each case, estimate the maximum error in the calculated value of R. 50. A model for the surface area of a human body is given by S −0.0072w 0.425h 0.725, where w is the weight (in kilograms), h is the height (in centimeters), and S is measured in square meters. If the errors in measurement of w and h are at most 2%, use differentials to estimate the maximum percentage error in the calculated surface area. 51. In Exercise 14.1.39 and Example 14.3.4, the body mass index of a person was defined as Bsm, hd −myh2, where m is the mass in kilograms and h is the height in meters. (a) What is the linear approximation of Bsm, hd for a child with mass 23 kg and height 1.10 m? (b) If the child’s mass increases by 1 kg and height by 3 cm, use the linear approximation to estimate the new BMI. Compare with the actual new BMI. 52. Suppose you need to know an equation of the tangent plane to a surface S at the point Ps2, 1, 3d. You don’t have an equation for S but you know that the curves r1std −k2 1 3t, 1 2 t 2, 3 2 4t 1 t 2 l r2sud −k1 1 u2, 2u3 2 1, 2u 1 1 l both lie on S. Find an equation of the tangent plane at P. 53. Prove that if f is a function of two variables that is differentiable at sa, bd, then f is continuous at sa, bd. Hint: Show that

lim sDx, Dyd l s0, 0d f sa 1 Dx, b 1 Dyd −f sa, bd

54. (a) The function f sx, yd −H 0 xy x 2 1 y 2 if

if sx, yd ± s0, 0d

sx, yd −s0, 0d was graphed in Figure 4. Show that fxs0, 0d and fys0, 0d both exist but f is not differentiable at s0, 0d. [Hint: Use the result of Exercise 53.] (b) Explain why fx and fy are not continuous at s0, 0d. 41. The length and width of a rectangle are measured as 30 cm and 24 cm, respectively, with an error in measurement of at most 0.1 cm in each. Use differentials to estimate the maximum error in the calculated area of the rectangle.

42. Use differentials to estimate the amount of metal in a closed cylindrical can that is 10 cm high and 4 cm in diameter if the metal in the top and bottom is 0.1 cm thick and the metal in the sides is 0.05 cm thick.

43. Use differentials to estimate the amount of tin in a closed tin can with diameter 8 cm and height 12 cm if the tin is 0.04 cm thick.

44. The base and height of a triangle are measured as 70 cm and 40 cm, respectively. Suppose that each measurement has a possible error of at most « inches. (a) Use differentials to estimate the maximum error in the calculated area of the triangle. (b) What is the estimated maximum error in the area of the triangle if the base and height are measured with errors at most 0.64 cm?

45. The radius of a right circular cylinder is measured as 1 m, and the height is measured as 4 m. Suppose that each measurement has a possible error of at most « feet. (a) Use differentials to estimate the maximum error in the calculated volume of the cylinder. (b) If the computed volume must be accurate to within one cubic foot, determine the largest allowable value of «.

46. The wind-chill index is modeled by the function

W −13.12 1 0.6215T 2 11.37v 0.16 1 0.3965Tv 0.16

where T is the actual temperature sin °Cd and v is the wind speed sin kmyhd. The wind speed is measured as 26 kmyh, with a possible error of 62 kmyh, and the actual temperature is measured as 211°C, with a possible error of 61°C. Use differentials to estimate the maximum error in the calculated value of W due to the measurement errors in T and v.

47. The tension T in the string of the yo-yo in the figure is

T − mtR 2r 2 1 R 2 where m is the mass of the yo-yo and t is acceleration due to gravity. Use differentials to estimate the change in the tension if R is increased from 3 cm to 3.1 cm and r is increased from 0.7 cm to 0.8 cm. Does the tension increase or decrease?

R T

r

Many technological advances have occurred in sports that have contributed to increased athletic performance. One of the best known is the introduction, in 2008, of the Speedo LZR racer. It was claimed that this full-body swimsuit reduced a swimmer’s drag in the water. Figure 1 shows the number of world records broken in men’s and women’s long-course freestyle swimming events from 1990 to 2011.1 The dramatic increase in 2008 when the suit was introduced led people to claim that such suits were a form of technological doping. As a result, all full-body suits were banned from competition starting in 2010.

y

1990 | 1992 | 1994 | 1996 | 1998 | 2000 | 2002 | 2004 | 2006 | 2008 | 2010 2 6 10 14 18 Total number of records broken Women Men

FIGURE 1 Number of world records set in long-course men’s and women’s freestyle swimming event 1990 – 2011

It might be surprising that a simple reduction in drag could have such a big effect on performance. We can gain some insight into this using a simple mathematical model.2 The speed v of an object being propelled through water is given by vsP, Cd −S 2P kCD 1y3

where P is the power being used to propel the object, C is the drag coefficient, and k is a positive constant. Athletes can therefore increase their swimming speeds by increasing their power or reducing their drag coefficients. But how effective is each of these? To compare the effect of increasing power versus reducing drag, we need to somehow compare the two in common units. A frequently used approach is to determine the percentage change in speed that results from a given percentage change in power and in drag. If we work with percentages as fractions, then when power is changed by a fraction x swith x corresponding to 100x percent), P changes from P to P 1 xP. Likewise, if the drag coefficient is changed by a fraction y, this means that it has changed from C to C 1 yC. Finally, the fractional change in speed resulting from both effects is

1 vsP 1 xP, C 1 yCd 2 vsP, Cd vsP, Cd

1. Expression 1 gives the fractional change in speed that results from a change x in power and a change y in drag. Show that this reduces to the function f sx, yd −S 1 1 x 1 1 yD 1y3 2 1

Given the context, what is the domain of f? APPLIED PROJECT THE SPEEDO LZR RACER

1. L. Foster et al., “Influence of Full Body Swimsuits on Competitive Performance,” Procedia Engineering 34 (2012): 712–17. 2. Adapted from http://plus.maths.org/content/swimming.
