# 3.10 Linear Approximations and Differentials

angle of elevation is y3, this angle is decreasing at a rate of y6 radymin. How fast is the plane traveling at that time? 48. A Ferris wheel with a radius of 10 m is rotating at a rate of one revolution every 2 minutes. How fast is a rider rising when his seat is 16 m above ground level? 49. A plane flying with a constant speed of 300 kmyh passes over a ground radar station at an altitude of 1 km and climbs at an angle of 308. At what rate is the distance from the plane to the radar station increasing a minute later? 50. Two people start from the same point. One walks east at 4 kmyh and the other walks northeast at 2 kmyh. How fast is the distance between the people changing after 15 minutes? 51. A runner sprints around a circular track of radius 100 m at a constant speed of 7 mys. The runner’s friend is standing at a distance 200 m from the center of the track. How fast is the distance between the friends changing when the distance between them is 200 m?

52. The minute hand on a watch is 8 mm long and the hour hand is 4 mm long. How fast is the distance between the tips of the hands changing at one o’clock?

53. Suppose that the volume V of a rolling snowball increases so that dVydt is proportional to the surface area of the snowball at time t. Show that the radius r increases at a constant rate, that is, drydt is constant.

Linear Approximations and Differentials

We have seen that a curve lies very close to its tangent line near the point of tangency. In fact, by zooming in toward a point on the graph of a differentiable function, we noticed that the graph looks more and more like its tangent line. (See Figure 2.7.2.) This observation is the basis for a method of finding approximate values of functions.

■ Linearization and Approximation It might be easy to calculate a value fsad of a function, but difficult (or even impossible) to compute nearby values of f. So we settle for the easily computed values of the linear function L whose graph is the tangent line of f at sa, fsadd. (See Figure 1.) In other words, we use the tangent line at sa, fsadd as an approximation to the curve y −fsxd when x is near a. An equation of this tangent line is y −fsad 1 f9sadsx 2 ad The linear function whose graph is this tangent line, that is,

1 Lsxd −fsad 1 f9sadsx 2 ad

is called the linearization of f at a. The approximation fsxd < Lsxd or

2 fsxd < fsad 1 f9sadsx 2 ad

is called the linear approximation or tangent line approximation of f at a.

EXAMPLE 1 Find the linearization of the function fsxd −sx 1 3 at a −1 and use it to approximate the numbers s3.98 and s4.05 . Are these approximations overestimates or underestimates? SOLUTION The derivative of fsxd −sx 1 3d1y2 is

f9sxd −1 2sx 1 3d21y2 − 1 2sx 1 3 and so we have fs1d −2 and f9s1d −1 4. Putting these values into Equation 1, we see 3.10

x 0 y

{a, f(a)} y=ƒ

y=L(x)

FIGURE 1

that the linearization is Lsxd −fs1d 1 f9s1dsx 2 1d −2 1 1 4sx 2 1d −7 4 1 x 4

The corresponding linear approximation (2) is

sx 1 3 < 7 4 1 x 4 (when x is near 1) In particular, we have

s3.98 < 7 4 1 0.98 4 −1.995 and s4.05 < 7 4 1 1.05 4 −2.0125

The linear approximation is illustrated in Figure 2. We see that, indeed, the tangent line approximation is a good approximation to the given function when x is near l. We also see that our approximations are overestimates because the tangent line lies above the curve. Of course, a calculator could give us approximations for s3.98 and s4.05 , but the linear approximation gives an approximation over an entire interval. ■

In the following table we compare the estimates from the linear approximation in Example 1 with the true values. Notice from this table, and also from Figure 2, that the tangent line approximation gives good estimates when x is close to 1 but the accuracy of the approximation deteriorates when x is farther away from 1.

x | From Lsxd | Actual value

s3.9 | 0.9 | 1.975 | 1.97484176. . . s3.98 | 0.98 | 1.995 | 1.99499373. . . s4 | 1 | 2 | 2.00000000. . . s4.05 | 1.05 | 2.0125 | 2.01246117. . . s4.1 | 1.1 | 2.025 | 2.02484567. . . s5 | 2 | 2.25 | 2.23606797. . . s6 | 3 | 2.5 | 2.44948974. . .

How good is the approximation that we obtained in Example 1? The next example shows that by using a graphing calculator or computer we can determine an interval throughout which a linear approximation provides a specified accuracy.

EXAMPLE 2 For what values of x is the linear approximation sx 1 3 < 7 4 1 x 4

accurate to within 0.5? What about accuracy to within 0.1?

SOLUTION Accuracy to within 0.5 means that the functions should differ by less than 0.5: Z sx 1 3 2S 7 4 1 x 4D Z , 0.5 Equivalently, we could write

sx 1 3 2 0.5 , 7 4 1 x 4 , sx 1 3 1 0.5 _3 | 0 | x y

1 (1, 2) y= + x 4 7 4 y= x+3 œ„„„„

FIGURE 2

This says that the linear approximation should lie between the curves obtained by shifting the curve y −sx 1 3 upward and downward by an amount 0.5. Figure 3 shows the tangent line y −s7 1 xdy4 intersecting the upper curve y −sx 1 3 1 0.5 at P and Q. We estimate that the x-coordinate of P is about 22.66 and the x-coordinate of Q is about 8.66. Thus we see from the graph that the approximation

sx 1 3 < 7 4 1 x 4

is accurate to within 0.5 when 22.6 , x , 8.6. (We have rounded the smaller value up and the larger value down.) Similarly, from Figure 4 we see that the approximation is accurate to within 0.1 when 21.1 , x , 3.9. ■

■ Applications to Physics Linear approximations are often used in physics. In analyzing the consequences of an equation, a physicist sometimes needs to simplify a function by replacing it with its linear approximation. For instance, in deriving a formula for the period of a pendulum, physics textbooks obtain an expression involving sin and then replace sin by with the remark that sin is very close to if is not too large. You can verify that the linearization of the function fsxd −sin x at a −0 is Lsxd −x and so the lin­ear approximation at 0 is sin x < x

(see Exercise 50). So, in effect, the derivation of the formula for the period of a pendulum uses the tangent line approximation for the sine function. Another example occurs in the theory of optics, where light rays that arrive at shallow angles relative to the optical axis are called paraxial rays. In paraxial (or Gaussian) optics, both sin and cos are replaced by their linearizations. In other words, the linear approximations sin < and cos < 1

are used because is close to 0. The results of calculations made with these approximations became the basic theoretical tool used to design lenses. (See Optics, 5th ed., by Eugene Hecht [Boston, 2017], p. 164.) In Section 11.11 we will present several other applications of the idea of linear approximations to physics and engineering.

■ Differentials The ideas behind linear approximations are sometimes formulated in the terminology and notation of differentials. If y −fsxd, where f is a differentiable function, then the differential dx is an independent variable; that is, dx can be given the value of any real number. The differential dy is then defined in terms of dx by the equation

3 dy −f9sxd dx

So dy is a dependent variable; it depends on the values of x and dx. If dx is given a specific value and x is taken to be some specific number in the domain of f, then the numerical value of dy is determined. 4.3

_1 _4 10 y= x+3-0.5 œ„„„„ P L(x) y= x+3+0.5 œ„„„„ Q

FIGURE 3

3

1 _2 y= x+3-0.1 œ„„„„ Q

P

5 y= x+3+0.1 œ„„„„

FIGURE 4

If dx ± 0, we can divide both sides of Equation 3 by dx to obtain dy dx −f 9sxd We have seen similar equations before, but now the left side can gen­ uinely be interpreted as a ratio of differentials.

The geometric meaning of differentials is shown in Figure 5. Let Psx, fsxdd and Qsx 1 Dx, fsx 1 Dxdd be points on the graph of f and let dx −Dx. The corresponding change in y is Dy −fsx 1 Dxd 2 fsxd The slope of the tangent line PR is the derivative f9sxd. Thus the directed distance from S to R is f9sxd dx −dy. Therefore dy represents the amount that the tangent line rises or falls (the change in the linearization), whereas Dy represents the amount that the curve y −fsxd rises or falls when x changes by an amount dx.

R

0 x Îy

x P Q

dx=Îx

x+Îx

y=ƒ S y

dy

EXAMPLE 3 Compare the values of Dy and dy if y −fsxd −x 3 1 x 2 2 2x 1 1 and x changes (a) from 2 to 2.05 and (b) from 2 to 2.01.

SOLUTION (a) We have fs2d −23 1 22 2 2s2d 1 1 −9 fs2.05d −s2.05d3 1 s2.05d2 2 2s2.05d 1 1 −9.717625 Dy −fs2.05d 2 fs2d −0.717625

In general, dy −f9sxd dx −s3x 2 1 2x 2 2d dx When x −2 and dx −Dx −0.05, this becomes dy −f3s2d2 1 2s2d 2 2g0.05 −0.7

(b) fs2.01d −s2.01d3 1 s2.01d2 2 2s2.01d 1 1 −9.140701 Dy −fs2.01d 2 fs2d −0.140701 When dx −Dx −0.01, dy −f3s2d2 1 2s2d 2 2g0.01 −0.14 ■

Notice that the approximation Dy < dy becomes better as Dx becomes smaller in Example 3. Notice also that dy was easier to compute than Dy. In the notation of differentials, the linear approximation fsxd < fsad 1 f9sadsx 2 ad can be written as fsa 1 dxd < fsad 1 dy FIGURE 5

Figure 6 shows the function in Example 3 and a comparison of dy and Dy when a −2. The viewing rectangle is f1.8, 2.5g by f6, 18g.

y=˛+≈-2x+1

(2, 9) dy Îy

FIGURE 6

by taking dx −x 2 a, so x −a 1 dx. For instance, for the function fsxd −sx 1 3 in Example 1, we have

dy −f9sxd dx − dx 2 sx 1 3 If a −1 and dx −Dx −0.05, then

dy − 0.05 2 s1 1 3 −0.0125 and s4.05 −fs1.05d −fs1 1 0.05d < fs1d 1 dy −2.0125 just as we found in Example 1. Our final example illustrates the use of differentials in estimating the errors that occur because of approximate measurements.

EXAMPLE 4 The radius of a sphere was measured and found to be 21 cm with a pos­sible error in measurement of at most 0.05 cm. What is the maximum error in using this value of the radius to compute the volume of the sphere? SOLUTION If the radius of the sphere is r, then its volume is V −4 3r 3. If the error in the measured value of r is denoted by dr −Dr, then the corresponding error in the calculated value of V is DV, which can be approximated by the differential dV −4r 2 dr When r −21 and dr −0.05, this becomes dV −4s21d2 0.05 < 277 The maximum error in the calculated volume is about 277 cm3. ■

NOTE Although the possible error in Example 4 may appear to be rather large, a better picture of the error is given by the relative error, which is computed by dividing the error by the total volume:

DV | V < dV | V −4r 2 dr 4 3r 3 −3 dr r

Thus the relative error in the volume is about three times the relative error in the radius. In Example 4 the relative error in the radius is approximately dryr −0.05y21 < 0.0024 and it produces a relative error of about 0.007 in the volume. The errors could also be expressed as percentage errors of 0.24% in the radius and 0.7% in the volume.

3.10 Exercises

1–4 Find the linearization Lsxd of the function at a. 1. f sxd −x 3 2 x 2 1 3, a −22

2. f sxd −e 3x, a −0 3. f sxd −s 3 x , a −8

4. f sxd −cos 2x, a −y6 5. Find the linear approximation of the function f sxd −s1 2 x at a −0 and use it to approximate the numbers s0.9 and s0.99 . Illustrate by graphing f and the tangent line.

6. Find the linear approximation of the function tsxd −s 3 1 1 x at a −0 and use it to approximate the numbers s 3 0.95 and s 3 1.1 . Illustrate by graphing t and the tangent line. ;

;

37–39 Explain, in terms of linear approximations or differentials, why the approximation is reasonable. 37. ln 1.04 < 0.04 38. s4.02 < 2.005

39. 1 9.98 < 0.1002

40. Let f sxd −sx 2 1d2 tsxd −e22x and hsxd −1 1 lns1 2 2xd (a) Find the linearizations of f, t, and h at a −0. What do you notice? How do you explain what happened? (b) Graph f, t, and h and their linear approximations. For which function is the linear approximation best? For which is it worst? Explain.

41. The edge of a cube was found to be 30 cm with a possible error in measurement of 0.1 cm. Use differentials to estimate the maximum possible error, relative error, and percentage error in computing (a) the volume of the cube and (b) the sur­face area of the cube.

42. The radius of a circular disk is given as 24 cm with a maxi­ mum error in measurement of 0.2 cm. (a) Use differentials to estimate the maximum error in the calculated area of the disk. (b) What is the relative error and the percentage error?

43. The circumference of a sphere was measured to be 84 cm with a possible error of 0.5 cm. (a) Use differentials to estimate the maximum error in the calculated surface area. What is the relative error? (b) Use differentials to estimate the maximum error in the calculated volume. What is the relative error?

44. Use differentials to estimate the amount of paint needed to apply a coat of paint 0.05 cm thick to a hemispherical dome with diameter 50 m.

45. (a) Use differentials to find a formula for the approximate volume of a thin cylindrical shell with height h, inner radius r, and thickness Dr. (b) What is the error involved in using the formula from part (a)?

46. One side of a right triangle is known to be 20 cm long and the opposite angle is measured as 30°, with a possible error of 61°. (a) Use differentials to estimate the error in computing the length of the hypotenuse. (b) What is the percentage error?

47. If a current I passes through a resistor with resistance R, Ohm’s Law states that the voltage drop is V −RI. If V is constant and R is measured with a certain error, use differentials to show that the relative error in calculating I is approximately the same (in magnitude) as the relative error in R. ; 7–10 Verify the given linear approximation at a −0. Then determine the values of x for which the linear approximation is accurate to within 0.1. 7. tan21x < x 8. s1 1 xd23 < 1 2 3x

9. s | 4 1 1 2x < 1 1 1 | 2x | 10. 2 1 1 e x < 1 2 1 2x

11–18 Find the differential of the function. 11. y −e 5x 12. y −s1 2 t 4 13. y −1 1 2u 1 1 3u 14. y − 2 sin 2

15. y − 1 x 2 2 3x 16. y −s1 1 cos

17. y −lnssin d 18. y − e x 1 2 e x

19–22 (a) Find the differential dy and (b) evaluate dy for the given values of x and dx. 19. y −e x y10, x −0, dx −0.1 20. y −cos x, x −1 3, dx −20.02 21. y −s3 1 x 2 , x −1, dx −20.1 22. y −x 1 1 x 2 1, x −2, dx −0.05

23–26 Compute Dy and dy for the given values of x and dx −Dx. Then sketch a diagram like Figure 5 showing the line segments with lengths dx, dy, and Dy. 23. y −x 2 2 4x, x −3, Dx −0.5 24. y −x 2 x 3, x −0, Dx −20.3 25. y −sx 2 2 , x −3, Dx −0.8 26. y −e x, x −0, Dx −0.5

27–30 Compare the values of Dy and dy if x changes from 1 to 1.05. What if x changes from 1 to 1.01? Does the approximation Dy < dy become better as Dx gets smaller? 27. f sxd −x 4 2 x 1 1 28. f sxd −e 2x22

29. f sxd −s5 2 x 30. f sxd − 1 x 2 1 1

31–36 Use a linear approximation (or differentials) to estimate the given number. 31. s1.999d4 | 32. 1y4.002 | 33. s 3 1001 34. s100.5 | 35. e 0.1 | 36. cos 29° ;

48. When blood flows along a blood vessel, the flux F (the volume of blood per unit time that flows past a given point) is proportional to the fourth power of the radius R of the blood vessel: F −kR 4 (This is known as Poiseuille’s Law; we will show why it is true in Section 8.4.) A partially clogged artery can be expanded by an operation called angioplasty, in which a balloon-tipped catheter is inflated inside the artery in order to widen it and restore normal blood flow. Show that the relative change in F is about four times the relative change in R. How will a 5% increase in the radius affect the flow of blood? 49. Establish the following rules for working with differentials (where c denotes a constant and u and v are functions of x). (a) dc −0 (b) dscud −c du (c) dsu 1 vd −du 1 dv (d) dsuvd −u dv 1 v du (e) dS u vD −v du 2 u dv v2 (f ) dsx nd −nx n21 dx

50. In physics textbooks, the period T of a pendulum of length L is often given as T < 2sLyt , provided that the pendulum swings through a relatively small arc. In the course of deriving this formula, the equation aT −2t sin for the tangential acceleration of the bob of the pendulum is obtained, and then sin is replaced by with the remark that for small angles, (in radians) is very close to sin . (a) Verify the linear approximation at 0 for the sine function: sin < (b) If −y18 (equivalent to 10°) and we approximate sin by , what is the percentage error? (c) Use a graph to determine the values of for which sin and differ by less than 2%. What are the values in degrees? 51. Suppose that the only information we have about a function f is that f s1d −5 and the graph of its derivative is as shown. (a) Use a linear approximation to estimate f s0.9d and f s1.1d. (b) Are your estimates in part (a) too large or too small? Explain. y

0 | 1 | x y=fª(x)

1

52. Suppose that we don’t have a formula for tsxd but we know that ts2d −24 and t9sxd −sx 2 1 5 for all x. (a) Use a linear approximation to estimate ts1.95d and ts2.05d. (b) Are your estimates in part (a) too large or too small? Explain. ;

The tangent line approximation Lsxd is the best first-degree (linear) approximation to f sxd near x −a because f sxd and Lsxd have the same rate of change (derivative) at a. For a better approximation than a linear one, let’s try a second-degree (quadratic) approximation Psxd. In other words, we approximate a curve by a parabola instead of by a straight line. To make sure that the approximation is a good one, we stipulate the following: (i) Psad −f sad (P and f should have the same value at a.) (ii) P9sad −f 9sad (P and f should have the same rate of change at a.) (iii) P99sad −f 99sad (The slopes of P and f should change at the same rate at a.) 1. Find the quadratic approximation Psxd −A 1 Bx 1 Cx 2 to the function f sxd −cos x that satisfies conditions (i), (ii), and (iii) with a −0. Graph P, f, and the linear approximation Lsxd −1 on a common screen. Comment on how well the functions P and L approximate f. 2. Determine the values of x for which the quadratic approximation f sxd < Psxd in Problem 1 is accurate to within 0.1. [Hint: Graph y −Psxd, y −cos x 2 0.1, and y −cos x 1 0.1 on a common screen.]

3. To approximate a function f by a quadratic function P near a number a, it is best to write P in the form Psxd −A 1 Bsx 2 ad 1 Csx 2 ad2 DISCOVERY PROJECT ; POLYNOMIAL APPROXIMATIONS
