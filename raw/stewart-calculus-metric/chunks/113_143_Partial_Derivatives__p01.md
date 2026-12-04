# 14.3 Partial Derivatives

54. Prove the three special limits in (2). 55. At the beginning of this section we considered the function f sx, yd −sinsx 2 1 y 2d x 2 1 y 2

and guessed on the basis of numerical evidence that f sx, yd l 1 as sx, yd l s0, 0d. Use polar coordinates to confirm the value of the limit. Then graph the function. 56. Graph and discuss the continuity of the function f sx, yd −H 1 sin xy xy if

if xy ± 0

xy −0 57. Let f sx, yd −H 0 if y < 0 or y > x 4 1 if 0 , y , x 4 (a) Show that f sx, yd l 0 as sx, yd l s0, 0d along any path through s0, 0d of the form y −mx a with 0 , a , 4. (b) Despite part (a), show that f is discontinuous at s0, 0d. (c) Show that f is discontinuous on two entire curves. 58. Show that the function f given by f sxd −| x| is continuous on R n. [Hint: Consider | x 2 a| 2 −sx 2 ad sx 2 ad.]

59. If c [ Vn, show that the function f given by f sxd −c x is continuous on R n. ;

; 45. Gsx, yd −sx 1 s1 2 x 2 2 y 2 46. Gsx, yd −lns1 1 x 2 yd 47. f sx, y, zd −arcsinsx 2 1 y 2 1 z 2d 48. f sx, y, zd −sy 2 x 2 ln z 49. f sx, yd −H 1 x 2y 3 2x 2 1 y 2 if

if sx, yd ± s0, 0d

sx, yd −s0, 0d 50. f sx, yd −H 0 xy x 2 1 xy 1 y 2 if

if sx, yd ± s0, 0d

sx, yd −s0, 0d

51–53 Use polar coordinates to find the limit. [If sr, d are polar coordinates of the point sx, yd with r > 0, note that r l 01 as sx, yd l s0, 0d.]

51. lim sx, yd l s0, 0d x3 1 y3 x2 1 y2

52. lim sx, yd l s0, 0d sx2 1 y2d lnsx2 1 y2d

53. lim sx, yd l s0, 0d e2x 22y 2 2 1 x 2 1 y 2

Partial Derivatives ■ Partial Derivatives of Functions of Two Variables On a hot day, extreme humidity makes us think the temperature is higher than it really is, whereas in very dry air we perceive the temperature to be lower than the thermometer indicates. The National Weather Service has devised the heat index (also called the temperature-humidity index, or humidex, in some countries) to describe the combined effects of temperature and humidity. The heat index I is the perceived air temperature when the actual temperature is T and the relative humidity is H. So I is a function of T and H and we can write I −fsT, Hd. The following table of values of I is an excerpt from a table compiled by the National Weather Service.

Table 1 Heat index I as a function of temperature and humidity

T H Relative humidity (%)

Actual temperature (°C) 26 28 30 32 34 36 40 | 45 | 50 | 55 | 60 | 65 | 70 | 75 | 80 28 31 34 37 41 43 28 32 35 38 42 45 29 33 36 39 43 47 31 34 37 41 45 48 31 35 38 42 47 50 32 36 40 43 48 51 33 37 41 45 49 53 34 38 42 46 51 54 35 39 43 47 52 56 14.3

If we concentrate on the highlighted column of the table, which corresponds to a relative humidity of H −60%, we are considering the heat index as a function of the single variable T for a fixed value of H. Let’s write tsTd −fsT, 60d. Then tsTd de­scribes how the heat index I increases as the actual temperature T increases when the relative humidity is 60%. The derivative of t when T −30°C is the rate of change of I with respect to T when T −30°C:

t9s30d −lim h l 0 ts30 1 hd 2 ts30d h −lim h l 0 fs30 1 h, 60d 2 fs30, 60d h

We can approximate t9s30d using the values in Table 1 by taking h −2 and 22: t9s30d < ts32d 2 ts30d 2 − fs32, 60d 2 fs30, 60d 2 −42 2 38 2 −2

t9s30d < ts28d 2 ts30d 22 − fs28, 60d 2 fs30, 60d 22 −35 2 38 22 −1.5

Averaging these values, we can say that the derivative t9s30d is approximately 1.75. This means that, when the actual temperature is 30°C and the relative humidity is 60%, the apparent temperature (heat index) rises by about 1.75°C for every degree that the actual temperature rises. Now let’s look at the highlighted row in Table 1, which corresponds to a fixed temper­ a­ture of T −30°C. The numbers in this row are values of the function GsHd −fs30, Hd, which describes how the heat index increases as the relative humidity H increases when the actual temperature is T −30°C. The derivative of this function when H −60% is the rate of change of I with respect to H when H −60%:

G9s60d −lim h l 0 Gs60 1 hd 2 Gs60d h −lim h l 0 fs30, 60 1 hd 2 fs30, 60d h

By taking h −5 and 25, we approximate G9s60d using the tabular values:

G9s60d < Gs65d 2 Gs60d 5 − fs30, 65d 2 fs30, 60d 5 −42 2 38 5 −0.4

G9s60d < Gs55d 2 Gs60d 25 − fs30, 55d 2 fs30, 60d 25 −37 2 38 25 −0.2

By averaging these values we get the estimate G9s60d < 0.3. This says that, when the temperature is 30°C and the relative humidity is 60%, the heat index rises about 0.3°C for every percent that the relative humidity rises. In general, if f is a function of two variables x and y, suppose we let only x vary while keeping y fixed, say y −b, where b is a constant. Then we are really considering a function of a single variable x, namely, tsxd −fsx, bd. If t has a derivative at a, then we call it the partial derivative of f with respect to x at sa, bd and denote it by fxsa, bd. Thus

1 fxsa, bd −t9sad where tsxd −fsx, bd

By the definition of a derivative, we have

t9sad −lim h l 0 tsa 1 hd 2 tsad h

and so Equation 1 becomes

2 fxsa, bd −lim h l 0 fsa 1 h, bd 2 fsa, bd h

Similarly, the partial derivative of f with respect to y at sa, bd, denoted by fysa, bd, is obtained by keeping x fixed sx −ad and finding the ordinary derivative at b of the function Gsyd −fsa, yd:

3 fysa, bd −lim h l 0 fsa, b 1 hd 2 fsa, bd h

With this notation for partial derivatives, we can write the rates of change of the heat index I with respect to the actual temperature T and relative humidity H when T −30°C and H −60% as follows: fTs30, 60d < 1.75 fHs30, 60d < 0.3 If we now let the point sa, bd vary in Equations 2 and 3, fx and fy become functions of two variables.

4 If f is a function of two variables, its partial derivatives are the functions fx and fy defined by

fxsx, yd −lim h l 0 fsx 1 h, yd 2 fsx, yd h

fysx, yd −lim h l 0 fsx, y 1 hd 2 fsx, yd h

There are many alternative notations for partial derivatives. For instance, instead of fx we can write f1 or D1 f (to indicate differentiation with respect to the first variable) or −fy−x. But here −fy−x can’t be interpreted as a ratio of differentials.

Notations for Partial Derivatives If z −fsx, yd, we write fxsx, yd −fx −−f | −x −− | −x fsx, yd −−z −x −f1 −D1 f −Dx f fysx, yd −fy −−f | −y −− | −y fsx, yd −−z −y −f2 −D2 f −Dy f

To compute partial derivatives, all we have to do is remember from Equation 1 that the partial derivative with respect to x is just the ordinary derivative of the function t of a single variable that we get by keeping y fixed. Thus we have the following rule.

Rule for Finding Partial Derivatives of z −f sx, yd 1. To find fx , regard y as a constant and differentiate fsx, yd with respect to x. 2. To find fy , regard x as a constant and differentiate fsx, yd with respect to y. Definition

EXAMPLE 1 If fsx, yd −x 3 1 x 2y 3 2 2y 2, find fxs2, 1d and fys2, 1d. SOLUTION Holding y constant and differentiating with respect to x, we get

fxsx, yd −3x 2 1 2xy 3

and so fxs2, 1d −3 22 1 2 2 13 −16

Holding x constant and differentiating with respect to y, we get fysx, yd −3x 2y 2 2 4y fys2, 1d −3 22 12 2 4 1 −8 ■ EXAMPLE 2 If fsx, yd −sinS x 1 1 yD, calculate −f −x and −f −y.

SOLUTION Using the Chain Rule for functions of one variable, we have

−f −x −cosS x 1 1 yD − −x S x 1 1 yD −cosS x 1 1 yD 1 1 1 y

−f −y −cosS x 1 1 yD − −y S x 1 1 yD −2cosS x 1 1 yD x s1 1 yd2  ■

■ Interpretations of Partial Derivatives To give a geometric interpretation of partial derivatives, we recall that the equation z −fsx, yd represents a surface S (the graph of f ). If fsa, bd −c, then the point Psa, b, cd lies on S. By fixing y −b, we are restricting our attention to the curve C1 in which the ver­tical plane y −b intersects S. (In other words, C1 is the trace of S in the plane y −b.d Likewise, the vertical plane x −a intersects S in a curve C2. Both of the curves C1 and C2 pass through the point P. (See Figure 1.) Note that the curve C1 is the graph of the function tsxd −fsx, bd, so the slope of its tangent T1 at P is t9sad −fxsa, bd. The curve C2 is the graph of the function Gsyd −fsa, yd, so the slope of its tangent T2 at P is G9sbd −fysa, bd. Thus the partial derivatives fxsa, bd and fysa, bd can be interpreted geometrically as the slopes of the tangent lines at Psa, b, cd to the traces C1 and C2 of S in the planes y −b and x −a.

EXAMPLE 3 If fsx, yd −4 2 x 2 2 2y 2, find fxs1, 1d and fys1, 1d and interpret these numbers as slopes.

SOLUTION We have fxsx, yd −22x fysx, yd −24y

fxs1, 1d −22 fys1, 1d −24 The graph of f is the paraboloid z −4 2 x 2 2 2y 2 and the vertical plane y −1 intersects it in the parabola z −2 2 x 2, y −1. (As in the preceding discussion, we label it C1 in Figure 2.) The slope of the tangent line to this parabola at the point s1, 1, 1d is fxs1, 1d −22. (Notice that the tangent line slopes downward in the positive x-direction.) Similarly, the curve C2 in which the plane x −1 intersects the paraboloid is the parabola z −3 2 2y 2, x −1, and the slope of the tangent line at s1, 1, 1d is fys1, 1d −24. (See Figure 3.) 0

(a, b, 0) C™ C¡ T¡

P(a, b, c) S T™ z

y x

FIGURE 1 The partial derivatives of f at sa, bd are the slopes of the tangents to C1 and C2.

(1, 1, 1) z=4-≈-2¥

(1, 1) 2 y=1 C¡

(1, 1, 1) z=4-≈-2¥

(1, 1) 2 x=1 C™ z

y

x z

y

x FIGURE 2 | FIGURE 3 |  | ■

As we have seen in the case of the heat index function at the beginning of this section, partial derivatives can also be interpreted as rates of change. If z −fsx, yd, then −zy−x represents the rate of change of z with respect to x when y is fixed. Similarly, −zy−y represents the rate of change of z with respect to y when x is fixed.

EXAMPLE 4 In Exercise 14.1.39 we defined the body mass index (BMI) of a person as

Bsm, hd −m h2

Calculate the partial derivatives of B for a young man with m −64 kg and h −1.68 m and interpret them.

SOLUTION Regarding h as a constant, we see that the partial derivative with respect to m is −B −m sm, hd − − −m S m h2D −1 h2

so −B −m s64, 1.68d − 1 s1.68d2 < 0.35 skgym2dykg

This is the rate at which the man’s BMI increases with respect to his weight when he weighs 64 kg and his height is 1.68 m. So if his weight increases by a small amount, one kilogram for instance, and his height remains unchanged, then his BMI will increase from Bs64, 1.68d < 22.68 by about 0.35. Now we regard m as a constant. The partial derivative with respect to h is

−B −h sm, hd −− −h S m h2D −mS2 2 h3D −2 2m h3

so −B −h s64, 1.68d −2 2 64 s1.68d3 < 227 skgym2dym

This is the rate at which the man’s BMI increases with respect to his height when he weighs 64 kg and his height is 1.68 m. So if the man is still growing and his weight stays unchanged while his height increases by a small amount, say 1 cm, then his BMI will decrease by about 27s0.01d −0.27. ■

EXAMPLE 5 Find −zy−x and −zy−y if z is defined implicitly as a function of x and y by the equation x 3 1 y 3 1 z3 1 6xyz 1 4 −0 Then evaluate these partial derivatives at the point s21, 1, 2d. SOLUTION To find −zy−x, we differentiate implicitly with respect to x, being careful to treat y as a constant and z as a function (of x):

3x 2 1 3z2 −z −x 1 6yz 1 6xy −z −x −0 Solving this equation for −zy−x , we obtain −z −x −2 x 2 1 2yz z 2 1 2xy

Similarly, implicit differentiation with respect to y gives

−z −y −2 y 2 1 2xz z 2 1 2xy Notice that the point s21, 1, 2d satisfies the equation x 3 1 y 3 1 z 3 1 6xyz 1 4 −0 so it lies on the surface. At this point −z −x −2s21d2 1 2 1 2 22 1 2s21d 1 −25 2 and −z −y −212 1 2s21d 2 22 1 2s21d 1 −3 2 ■

■ Functions of Three or More Variables Partial derivatives can also be defined for functions of three or more variables. For example, if f is a function of three variables x, y, and z, then its partial derivative with respect to x is defined as

fxsx, y, zd −lim h l 0 fsx 1 h, y, zd 2 fsx, y, zd h and it is found by regarding y and z as constants and differentiating fsx, y, zd with respect to x. If w −fsx, y, zd, then fx −−wy−x can be interpreted as the rate of change of w with respect to x when y and z are held fixed. But we can’t interpret it geometrically because the graph of f lies in four-dimensional space. In general, if u is a function of n variables, u −fsx1, x2, . . . , xnd, its partial deriva­tive with respect to the ith variable xi is

−u −xi −lim h l 0 fsx1, . . . , xi21, xi 1 h, xi11, . . . , xnd 2 fsx1, . . . , xi, . . . , xnd h

and we also write −u −xi −−f −xi −fxi −fi −Di f

EXAMPLE 6 Find fx, fy, and fz if fsx, y, zd −e x y ln z. SOLUTION Holding y and z constant and differentiating with respect to x, we have fx −ye x y ln z

Similarly, fy −xe x y ln z and fz −e xy z  ■ z

y

x (_1, 1, 2) Some software can plot surfaces defined by implicit equations in three variables. Figure 4 shows such a plot of the surface defined by the equation in Example 5.

FIGURE 4

■ Higher Derivatives If f is a function of two variables, then its partial derivatives fx and fy are also functions of two variables, so we can consider their partial derivatives s fxdx , s fxdy , s fydx , and s fydy , which are called the second partial derivatives of f. If z −fsx, yd, we use the following notation: s fxdx −fxx −f11 −− −x S −f −xD −−2f −x 2 −−2z −x 2

s fxdy −fxy −f12 −− −y S −f −xD − −2f −y −x − −2z −y −x

s fydx −fyx −f21 −− −x S −f −yD − −2f −x −y − −2z −x −y

s fydy −fyy −f22 −− −y S −f −yD −−2f −y 2 −−2z −y 2

Thus the notation fx y (or −2fy−y −x) means that we first differentiate with respect to x and then with respect to y, whereas in computing fyx the order is reversed.

EXAMPLE 7 Find the second partial derivatives of fsx, yd −x 3 1 x 2y 3 2 2y 2 SOLUTION In Example 1 we found that fxsx, yd −3x 2 1 2xy 3 fysx, yd −3x 2y 2 2 4y Therefore fxx −− −x s3x 2 1 2xy 3d −6x 1 2y 3 fxy −− −y s3x 2 1 2xy 3d −6xy 2

fyx −− −x s3x 2y 2 2 4yd −6xy 2 fyy −− −y s3x 2y 2 2 4yd −6x 2y 2 4 ■

Notice that fx y −fyx in Example 7. This is not just a coincidence. It turns out that the mixed partial derivatives fx y and fyx are equal for most functions that one meets in practice. The following theorem, which was discovered by the French mathematician Alexis Clairaut (1713–1765), gives conditions under which we can assert that fx y −fyx. The proof is given in Appendix F.

Clairaut’s Theorem Suppose f is defined on a disk D that contains the point sa, bd. If the functions fx y and fyx are both continuous on D, then fx ysa, bd −fyxsa, bd

Partial derivatives of order 3 or higher can also be defined. For instance,

fx yy −s fx ydy −− −y S −2f −y −xD − −3f −y 2 −x

and using Clairaut’s Theorem it can be shown that fx yy −fyx y −fyyx if these functions are continuous. Clairaut Alexis Clairaut was a child prodigy in mathematics: he read l’Hospital’s textbook on calculus when he was 10 and presented a paper on geometry to the French Academy of Sciences when he was 13. At the age of 18, Clairaut published Recherches sur les courbes à double courbure, which was the first s stematic treatise on threedimensional analytic geometry and included the calculus of space curves.

EXAMPLE 8 Calculate fxx yz if fsx, y, zd −sins3x 1 yzd.

SOLUTION fx −3 coss3x 1 yzd

fxx −29 sins3x 1 yzd

fxx y −29z coss3x 1 yzd

fxx yz −29 coss3x 1 yzd 1 9yz sins3x 1 yzd ■

■ Partial Differential Equations Partial derivatives occur in partial differential equations that express certain physical laws. For instance, the partial differential equation

−2u −x 2 1 −2u −y 2 −0

is called Laplace’s equation after Pierre Laplace (1749–1827). Solutions of this equa­ tion are called harmonic functions; they play a role in problems of heat conduction, fluid flow, and electric potential.

EXAMPLE 9 Show that the function usx, yd −e x sin y is a solution of Laplace’s equation.

SOLUTION We first compute the needed second-order partial derivatives: ux −e x sin y uy −e x cos y uxx −e x sin y uyy −2e x sin y

So uxx 1 uyy −e x sin y 2 e x sin y −0

Therefore u satisfies Laplace’s equation. ■

The wave equation −2u −t 2 −a2 −2u −x 2

describes the motion of a waveform, which could be an ocean wave, a sound wave, a light wave, or a wave traveling along a vibrating string. For instance, if usx, td represents the displacement of a vibrating violin string at time t and at a distance x from one end of the string (as in Figure 5), then usx, td satisfies the wave equation. Here the constant a depends on the density of the string and on the tension in the string.

EXAMPLE 10 Verify that the function usx, td −sinsx 2 atd satisfies the wave equation.

SOLUTION ux −cossx 2 atd ut −2a cossx 2 atd uxx −2sinsx 2 atd utt −2a 2 sinsx 2 atd −a 2uxx

So u satisfies the wave equation. ■ u(x, t) x FIGURE 5

Partial differential equations involving functions of three variables are also very important in science and engineering. The three-dimensional Laplace equation is

5 −x 2 1 −2u | −2u | −y 2 1 −2u −z 2 −0 and one application is in geophysics. If usx, y, zd represents magnetic field strength at position sx, y, zd, then it satisfies Equation 5. The strength of the magnetic field indicates the distribution of iron-rich minerals and reflects different rock types and the location of faults.

14.3 Exercises

1. At the beginning of this section we discussed the function I −f sT, Hd, where I is the heat index, T is the actual temperature, and H is the relative humidity. Use Table 1 to estimate fTs34, 75d and fHs34, 75d. What are the practical interpretations of these values? 2. The wave heights h in the open sea depend on the speed v of the wind and the length of time t that the wind has been blowing at that speed. Values of the function h −f sv, td are recorded in feet in the following table.

0.6 1.2 1.5 2.8 4.3 5.8 7.4 0.6 1.3 2.2 4.0 6.4 8.9 11.3 0.6 1.5 2.4 4.9 7.7 11.0 14.4 0.6 1.5 2.5 5.2 8.6 12.2 16.6 0.6 1.5 2.7 5.5 9.5 13.8 19.0 0.6 1.6 2.8 5.8 10.1 14.7 20.5 0.6 1.6 2.8 5.9 10.2 15.3 21.1 v t

20 30 40 60 80 100 120 Duration (hours)

Wind speed (km/h) 5 | 10 | 15 | 20 | 30 | 40 | 50

(a) What are the meanings of the partial derivatives −hy−v and −hy−t ? (b) Estimate the values of fvs40, 15d and fts40, 15d. What are the practical interpretations of these values? (c) What appears to be the value of the following limit?

lim t l ` −h −t

3. The temperature T (in °Cd at a location in the Northern Hemisphere depends on the longitude x, latitude y, and time t, so we can write T −f sx, y, td. Let’s measure time in hours from the beginning of January. (a) What are the meanings of the partial derivatives −Ty−x, −Ty−y, and −Ty−t? (b) Honolulu has longitude 158°W and latitude 21°N. Suppose that at 9:00 am on January 1 the wind is blowing hot air to the northeast, so the air to the west and south is warm and the air to the north and east is cooler. Would you expect fxs158, 21, 9d, fys158, 21, 9d, and fts158, 21, 9d to be positive or negative? Explain. 4–5 Determine the signs of the partial derivatives for the function f whose graph is shown.

1 x

y z

2

4. (a) fxs1, 2d (b) fys1, 2d 5. (a) fxs21, 2d (b) fys21, 2d

6. A contour map is given for a function f. Use it to estimate fxs2, 1d and fys2, 1d.

3 x y

3 _2 0 6 8 10 14 16 12

18 2 4 _4

1

7. If f sx, yd −16 2 4x 2 2 y 2, find fxs1, 2d and fys1, 2d and interpret these numbers as slopes. Illustrate with either handdrawn sketches or computer plots.

8. If f sx, yd −s4 2 x 2 2 4y 2 , find fxs1, 0d and fys1, 0d and inter­pret these numbers as slopes. Illustrate with either handdrawn sketches or computer plots. 9–36 Find the first partial derivatives of the function. 9. f sx, yd −x 4 1 5xy 3 10. f sx, yd −x 2y 2 3y 4

11. tsx, yd −x 3 sin y 12. tsx, td −e xt

13. z −lnsx 1 t 2d 14. w −u v2

15. f sx, yd −ye xy 16. tsx, yd −sx 2 1 xyd3

17. tsx, yd −ysx 1 x 2yd5 18. f sx, yd − x sx 1 yd2 19. f sx, yd −ax 1 by cx 1 dy 20. w − ev u 1 v 2

21. tsu, vd −su 2v 2 v 3d5 22. usr, d −sinsr cos d

23. Rsp, qd −tan21spq 2d 24. f sx, yd −x y

25. Fsx, yd −y y cosse td dt | x | 26. Fs , d −y | st 3 1 1 |  dt

27. f sx, y, zd −x 3yz 2 1 2yz 28. f sx, y, zd −xy 2e2xz
