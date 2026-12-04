# 8.1 Arc Length

Arc Length

What do we mean by the length of a curve? We might think of fitting a piece of string to the curve in Figure 1 and then measuring the string against a ruler. But that might be dif­ ficult to do with much accuracy if we have a complicated curve. We need a precise defini­ tion for the length of an arc of a curve, in the same spirit as the definitions we developed for the con­cepts of area and volume.

■ Arc Length of a Curve If a curve is a polygon, we can easily find its length; we just add the lengths of the line segments that form the polygon. (We can use the distance formula to find the distance between the endpoints of each segment.) We are going to define the length of a general curve by first approximating it by a polygonal path (a path consisting of connected line segments) and then taking a limit as the number of segments of the path is increased. This process is familiar for the case of a circle, where the cir­cumference is the limit of lengths of inscribed polygons (see Figure 2). Now suppose that a curve C is defined by the equation y −fsxd, where f is continu­ ous and a < x < b. We obtain a polygonal approximation to C by dividing the interval fa, bg into n subintervals with endpoints x0, x1, . . . , xn and equal width Dx. If yi −fsxid, then the point Pisxi, yid lies on C and the polygonal path with vertices P0 , P1, . . . , Pn , illustrated in Fig­ure 3, is an approximation to C.

y

P¸ P¡ P™ Pi-1 Pi Pn y=ƒ

0 x i ¤ i-1 a | x¡ | x | x | b

The length L of C is approximately the length of this polygonal path and the approxi­ mation gets better as we let n increase. (See Figure 4, where the arc of the curve between Pi21 and Pi has been magnified and approximations with successively smaller values of Dx are shown.) Therefore we define the length L of the curve C with equation y −fsxd, a < x < b, as the limit of the lengths of these approximating polygonal paths (if the limit exists):

1 | L −lim | n l ` o n i−1|Pi21 Pi|

where |Pi21Pi| is the distance between the points Pi21 and Pi . Notice that the procedure for defining arc length is very similar to the procedure we used for defining area and volume: We divided the curve into a large number of small parts. We then found the approximate lengths of the small parts and added them. Finally, we took the limit as n l `. The definition of arc length given by Equation 1 is not very convenient for computa­ tional purposes, but we can derive an integral formula for L in the case where f has a continuous derivative. [Such a function f is called smooth because a small change in x produces a small change in f9sxd.] 8.1

FIGURE 1

FIGURE 2

FIGURE 3

Pi-1 Pi

Pi-1 Pi

Pi-1 Pi

Pi-1 Pi

FIGURE 4

If we let Dyi −yi 2 yi21, then

|Pi21 Pi| −ssxi 2 xi21d2 1 syi 2 yi21d2 −ssDxd2 1 sDyid2 By applying the Mean Value Theorem to f on the interval fxi21, xig, we find that there is a number x i* between xi21 and xi such that fsxid 2 fsxi21d −f9sx i*dsxi 2 xi21d that is, Dyi −f9sx i*d Dx Thus we have |Pi21 Pi| −ssDxd2 1 sDyid2 −ssDxd2 1 f f9sxi*d Dxg2 −s1 1 [ f9sxi*dg2 ssDxd2 −s1 1 f f9sxi*dg2 Dx (since Dx . 0) Therefore, by Definition 1,

L −lim nl ` o n i−1|Pi21 Pi| −lim nl ` o n

i−1 s1 1 f f9sxi*dg 2 Dx

We recognize this expression as being equal to

y b a s1 1 f f9sxdg2 dx

by the definition of a definite integral. We know that this integral exists because the func­ tion tsxd −s1 1 f f9sxdg2 is continuous. Thus we have proved the following theorem:

2 The Arc Length Formula If f9 is continuous on fa, bg, then the length of the curve y −fsxd, a < x < b, is

L −y b a s1 1 f f9sxdg2 dx

If we use Leibniz notation for derivatives, we can write the arc length formula as follows:

3 L −y b a Î1 1S dy dxD 2 dx

EXAMPLE 1 Find the length of the arc of the semicubical parabola y 2 −x 3 between the points s1, 1d and s4, 8d. (See Figure 5.) SOLUTION For the top half of the curve we have

y −x 3y2 dy dx −3 2 x 1y2

and so the arc length formula gives

L −y 4

1 Î1 1S dy dxD 2 dx −y | 1 s1 1 9 | 4 4 x dx (4, 8)

0 x y

(1, 1) ¥=˛

FIGURE 5

If we substitute u −1 1 9 4x, then du −9 | 4 dx. When x −1, u −13 | 4 ; when x −4, u −10. Therefore L −4 9 y 13y4 su du −4 | 10 | 9 2 3u 3y2g13y4 10

−8 27f103y2 2 (13 | 4 ) | 3y2g −1 | 27(80s10 2 13s13 ) n

If a curve has the equation x −tsyd, c < y < d, and t9syd is continuous, then by interchanging the roles of x and y in Formula 2 or Equation 3, we obtain the following formula for its length:

4 L −y | c s1 1 ft9sydg2 dy −y | d | d c Î1 1S dx dyD 2 dy

EXAMPLE 2 Find the length of the arc of the parabola y 2 −x from s0, 0d to s1, 1d. SOLUTION Since x −y2, we have dxydy −2y, and Formula 4 gives

L −y 1

0 Î1 1S dx dyD 2 dy −y 1 0 s1 1 4y2 dy

We make the trigonometric substitution y −1 2 tan , which gives dy −1 2 sec2 d and s1 1 4y 2 −s1 1 tan2 −sec . When y −0, tan −0, so −0; when y −1, tan −2, so −tan21 2 − , say. Thus L −y 0 sec 1 2 sec2 d −1 2 y 0 sec3 d

−1 2 1 2 fsec tan 1 ln |sec 1 tan | g0 (from Example 7.2.8)

−1 4(sec tan 1 ln |sec 1 tan |) (We could have used the formula in entry 21 of the Table of Integrals.) Since tan −2, we have sec2 −1 1 tan2 −5, so sec −s5 and

L −s5 2 1 ln (s5 1 2) 4  n

0 x y

1 1

x=¥ n Ln

1 1.414 2 1.445 4 1.464 8 1.472 16 1.476 32 1.478 64 1.479 As a check on our answer to Example 1, notice from Figure 5 that the arc length ought to be slightly larger than the distance from s1, 1d to s4, 8d, which is s58 < 7.615773 According to our calculation in Example 1, we have L −1 | 27 (80 s10 | 2 13 s13 | )

< 7.633705 Sure enough, this is a bit greater than the length of the line segment.

FIGURE 6 Figure 6 shows the arc of the parabola whose length is computed in Example 2, together with polygonal approximations having n −1 and n −2 line segments, respectively. For n −1 the approximate length is L1 −s2 , the diagonal of a square. The table shows the approximations Ln that we get by dividing f0, 1g into n equal subintervals. Notice that each time we double the number of sides of the polygonal approximation, we get closer to the exact length, which is

L − s5 2 1 ln(s5 1 2) 4 < 1.478943

Because of the presence of the square root sign in Formulas 2 and 4, the calculation of an arc length often leads to an integral that is very difficult or even impossible to evalu­ ate explicitly. Thus we sometimes have to be content with finding an approximation to the length of a curve, as in the following example.

EXAMPLE 3 (a) Set up an integral for the length of the arc of the hyperbola xy −1 from the point s1, 1d to the point (2, 1 2). (b) Use Simpson’s Rule with n −10 to estimate the arc length. SOLUTION (a) We have y −1 | x dy | dx −2 1 x 2 and so the arc length is

L −y 2

1 Î1 1S dy dxD 2 | dx −y | 2

1 Î1 1 1 x 4 dx

(b) Using Simpson’s Rule (see Section 7.7) with a −1, b −2, n −10, Dx −0.1, and fsxd −s1 1 1yx 4 , we have

L −y 2

1 Î1 1 1 x 4 dx

< Dx 3 f fs1d 1 4 fs1.1d 1 2 fs1.2d 1 4 fs1.3d 1 ∙∙∙1 2 fs1.8d 1 4 fs1.9d 1 fs2dg < 1.1321 n

■ The Arc Length Function We will find it useful to have a function that measures the arc length of a curve from a par­ ticular starting point to any other point on the curve. Thus if a smooth curve C has the equation y −fsxd, a < x < b, let ssxd be the distance along C from the initial point P0sa, fsadd to the point Qsx, fsxdd. Then s is a function, called the arc length function, and, by Formula 2, 5 ssxd −y x a s1 1 f f9stdg2 dt

(We have replaced the variable of integration by t so that x does not have two meanings.) We can use Part 1 of the Fundamental Theorem of Calculus to differentiate Equation 5 (since the integrand is continuous):

6 ds dx −s1 1 f f9sxdg2 −Î1 1S dy dxD 2

Equation 6 shows that the rate of change of s with respect to x is always at least 1 and is equal to 1 when f9sxd, the slope of the curve, is 0. The differential of arc length is

7 ds −Î1 1S dy dxD 2 dx Using a computer to evaluate the definite integral numerically, we get 1.1320904. We see that the approximation using Simpson’s Rule is accurate to four decimal places.

and this equation is sometimes written in the symmetric form

8 sdsd2 −sdxd2 1 sdyd2

The geometric interpretation of Equation 8 is shown in Figure 7. It can be used as a mnemonic device for remembering both of the Formulas 3 and 4. If we write L −y ds, then from Equation 8 either we can solve to get (7), which gives (3), or we can solve to get

9 ds −Î1 1S dx dyD 2 dy

which gives (4).

EXAMPLE 4 Find the arc length function for the curve y −x 2 2 1 8 ln x taking P0s1, 1d as the starting point. SOLUTION If fsxd −x 2 2 1 8 ln x, then

f9sxd −2x 2 1 8x 1 1 f f9sxdg2 −1 1S2x 2 1 8xD 2 −1 1 4x 2 2 1 2 1 1 64x 2

−4x 2 1 1 2 1 1 64x 2 −S2x 1 1 8xD 2

s1 1 f f9sxdg2 −2x 1 1 8x ssince x . 0d

Thus the arc length function is given by

ssxd −y x 1 s1 1 f f9stdg2 dt

−y x

1 S2t 1 1 8tD dt −t 2 1 1 8 ln tg1 x

−x 2 1 1 8 ln x 2 1

For instance, the arc length along the curve from s1, 1d to s3, fs3dd is

ss3d −32 1 1 8 ln 3 2 1 −8 1 ln 3 8 < 8.1373 n 0 x y

dx ds dy Îs Îy

FIGURE 7

P¸ y=≈- ln x 1 8 0 x y

1 x 1 s(x)

FIGURE 8

Figure 8 shows the interpretation of the arc length function in Example 4.

8.1 Exercises

1. Use the arc length formula (3) to find the length of the curve y −3 2 2x, 21 < x < 3. Check your answer by noting that the curve is a line segment and calculating its length by the distance formula.

x y=3-2x y

_1 | 0 | 3

2. Use the arc length formula to find the length of the curve y −s4 2 x 2 , 0 < x < 2. Check your answer by noting that the curve is part of a circle.

y= 4-≈

x y

0 (2, 0) (0, 2) œ„„„„„

3–8 Set up, but do not evaluate, an integral for the length of the curve. 3. y −x 3, 0 < x < 2 4. y −e x, 1 < x < 3

5. y −x 2 ln x, 1 < x < 4 6. x −y 2 1 y, 0 < y < 3

7. x − sin y, 0 < y < y2 8. y 2 −ln x, 21 < y < 1

9–24 Find the exact length of the curve. 9. y −2 3 x 3y2, 0 < x < 2 10. y −sx 1 4d3y2, 0 < x < 4 11. y −2 3s1 1 x 2d3y2, 0 < x < 1 12. 36y 2 −sx 2 2 4d3, 2 < x < 3, y > 0

13. y −x 3 3 1 1 4x, 1 < x < 2

14. x −y 4 8 1 1 4y 2, 1 < y < 2

15. y −1 2 lnssin 2xd, y8 < x < y6 16. y −lnscos xd, 0 < x < y3 17. y −lnssec xd, 0 < x < y4 18. x −e y 1 1 4 e2y, 0 < y < 1 19. x −1 3 sy sy 2 3d, 1 < y < 9 20. y −3 1 1 2 cosh 2x, 0 < x < 1 21. y −1 | 4x 2 2 1 | 2 ln x, 1 < x < 2 22. y −sx 2 x 2 1 sin21(sx ) 23. y −lns1 2 x 2d, 0 < x < 1 2 24. y −1 2 e 2x, 0 < x < 2

25–26 Find the length of the arc of the curve from point P to point Q. 25. y −1 | 2x 2, P(21, 1 | 2), Q(1, 1 | 2) 26. x 2 −sy 2 4d3, Ps1, 5d, Qs8, 8d

27–32 Graph the curve and visually estimate its length. Then compute the length, correct to four decimal places. 27. y −x 2 1 x 3, 1 < x < 2

28. y −x 1 cos x, 0 < x < y2 29. y −s 3 x , 1 < x < 4

30. y −x tan x, 0 < x < 1

31. y −xe2x, 1 < x < 2 32. y −lnsx 2 1 4d, 22 < x < 2

33–34 Use Simpson’s Rule with n −10 to estimate the arc length of the curve. Compare your answer with the value of the integral produced by a calculator or computer. 33. y −x sin x, 0 < x < 2 34. y −e2x 2, 0 < x < 2

35. (a) Graph the curve y −x s 3 4 2 x , 0 < x < 4. (b) Compute the lengths of approximating polygonal paths with n −1, 2, and 4 segments. (Divide the interval into equal subintervals.) Illustrate by sketching the curve and these paths (as in Figure 6). (c) Set up an integral for the length of the curve. (d) Compute the length of the curve to four decimal places. Compare with the approximations in part (b).

36. Repeat Exercise 35 for the curve

y −x 1 sin x 0 < x < 2 ;

;

37. Use either a computer or a table of integrals to find the exact length of the arc of the curve y −e x that lies between the points s0, 1d and s2, e2d. 38. Use either a computer or a table of integrals to find the exact length of the arc of the curve y −x 4y3 that lies between the points s0, 0d and s1, 1d. If your software has trouble evaluat­ ing the integral, make a substitution that changes the inte­ gral into one that the software can evaluate. 39. Find the length of the astroid x 2y3 1 y 2y3 −1.

x y

_1 | 0 | 1

_1 1 x2/3+y2/3=1

40. (a) Sketch the curve y 3 −x 2. (b) Use Formulas 3 and 4 to set up two integrals for the arc length from s0, 0d to s1, 1d. Observe that one of these is an improper integral and evaluate both of them. (c) Find the length of the arc of this curve from s21, 1d to s8, 4d. 41. Find the arc length function for the curve y −2x 3y2 with starting point P0s1, 2d. 42. (a) Find the arc length function for the curve y −lnssin xd, 0 , x , , with starting point s y2, 0d. (b) Graph both the curve and its arc length function on the same screen. Why is the arc length function negative when x is less than y2? 43. Find the arc length function for the curve y −sin21 x 1 s1 2 x 2 with starting point s0, 1d. 44. The arc length function for a curve y −f s xd, where f is an increasing function, is ssxd −y x 0 s3t 1 5 dt. (a) If f has y-intercept 2, find an equation for f. (b) What point on the graph of f is 3 units along the curve from the y-intercept? State your answer rounded to 3 decimal places. 45. A hawk flying at 15 mys at an altitude of 180 m acciden­ tally drops its prey. The parabolic trajectory of the falling prey is described by the equation

y −180 2 x 2 45

until it hits the ground, where y is its height above the ground and x is the horizontal distance traveled in meters. Calculate the distance traveled by the prey from the time it is dropped until the time it hits the ground. Express your answer correct to the nearest tenth of a meter. ; 46. A steady wind blows a kite due west. The kite’s height above ground from horizontal position x −0 to x −25 m is given by y −50 2 0.1sx 2 15d2. Find the distance trav­ eled by the kite. 47. A manufacturer of corrugated metal roofing wants to produce panels that are 60 cm wide and 4 cm high by processing flat sheets of metal as shown in the figure. The profile of the roof­ ing takes the shape of a sine wave. Verify that the sine curve has equation y −2sins xy15d and find the width w of a flat metal sheet that is needed to make a 60-cm panel. (Numeri­ cally evaluate the integral correct to four significant digits.)

60 cm 4 cm w

48–50 Catenary Curves A chain (or cable) of uniform density that is suspended between two points, as shown in the figure, hangs in the shape of a curve called a catenary with equation y −a coshsxyad. (See the Discovery Project following Section 12.2.)

x y

0 a

48. (a) Find the arc length of the catenary y −a coshsxyad on the interval fc, d. (b) Show that on any interval fc, d, the ratio of the area under the catenary to its arc length is a. 49. The figure shows a telephone wire hanging between two poles at x −210 and x −10. The wire hangs in the shape of a catenary described by the equation y −c 1 a cosh x a If the length of the wire between the two poles is 20.4 m and the lowest point of the wire must be 9 m above the ground, how high up on each pole should the wire be attached? y

_10 | 0 | 10 | x
