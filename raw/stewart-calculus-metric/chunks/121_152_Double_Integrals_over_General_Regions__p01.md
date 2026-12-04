# 15.2 Double Integrals over General Regions

51. Use a computer algebra system to find the exact value of the integral yyR x 5y 3e xy dA, where R −f0, 1g 3 f0, 1g. Then use the CAS to draw the solid whose volume is given by the integral.

52. Graph the solid that lies between the surfaces z −e2x2 cossx 2 1 y 2d and z −2 2 x 2 2 y 2 for | x| < 1, | y| < 1. Use a computer algebra system to approximate the volume of this solid correct to four decimal places.

53–54 Find the average value of f over the given rectangle. 53. f sx, yd −x 2y, R has vertices s21, 0d, s21, 5d, s1, 5d, s1, 0d

54. f sx, yd −e ysx 1 e y , R −f0, 4g 3 f0, 1g

55–56 Use symmetry to evaluate the double integral.

55. y | Ry | xy 1 1 x 4 dA, R −hsx, yd | 21 < x < 1, 0 < y < 1j

56. y Ry s1 1 x 2sin y 1 y 2sin xd dA, R −f2, g 3 f2, g

57. Use a computer algebra system to compute the iterated integrals

y | 0 y | 1 | 0 x 2 y | 1 sx 1 yd3 dy dx and y 0 y | 1 | 1 0 x 2 y sx 1 yd3 dx dy

Do the answers contradict Fubini’s Theorem? Explain what is happening.

58. (a) In what way are the theorems of Fubini and Clairaut similar? (b) If f sx, yd is continuous on fa, bg 3 fc, dg and

tsx, yd −y | a y | x | y c f ss, td dt ds

for a , x , b, c , y , d, show that txy −tyx −f sx, yd 41. 42.

R x 1 2 z=1+ye®† z

y

R z=≈+¥

x z

y 3 1 1 2

43. Find the volume of the solid that lies under the plane ­4x 1 6y 2 2z 1 15 −0 and above the rectangle R −hsx, yd | 21 < x < 2, 21 < y < 1j. 44. Find the volume of the solid that lies under the hyperbolic paraboloid z −3y 2 2 x 2 1 2 and above the rectangle R −f21, 1g 3 f1, 2g.

45. Find the volume of the solid lying under the elliptic paraboloid x 2y4 1 y 2y9 1 z −1 and above the rectangle R −f21, 1g 3 f22, 2g.

46. Find the volume of the solid enclosed by the surface z −x 2 1 xy 2 and the planes z −0, x −0, x −5, and y −62.

47. Find the volume of the solid enclosed by the surface z −1 1 x 2ye y and the planes z −0, x −61, y −0, and y −1.

48. Find the volume of the solid in the first octant bounded by the cylinder z −16 2 x 2 and the plane y −5.

49. Find the volume of the solid enclosed by the paraboloid z −2 1 x 2 1 sy 2 2d2 and the planes z −1, x −1, x −21, y −0, and y −4.

50. Graph the solid that lies between the surface z −2xyysx 2 1 1d and the plane z −x 1 2y and is bounded by the planes x −0, x −2, y −0, and y −4. Then find its volume. ;

Double Integrals over General Regions

For single integrals, the region over which we integrate is always an interval. But for double integrals, we want to be able to integrate a function not just over rectangles but also over regions of more general shape. 15.2

■ General Regions Consider a general region D like the one illustrated in Figure 1. We suppose that D is a bounded region, which means that D can be enclosed in a rectangular region R as in Figure 2. In order to integrate a function f over D we define a new function F with domain R by

1 Fsx, yd −H0 fsx, yd if if sx, yd is in D sx, yd is in R but not in D

FIGURE 1 FIGURE 2 0 y

x D y

0 x D R

If F is integrable over R, then we define the double integral of f over D by

2 y Dy fsx, yd dA −y Ry Fsx, yd dA where F is given by Equation 1

Definition 2 makes sense because R is a rectangle and so yyR Fsx, yd dA has been previously defined in Section 15.1. The procedure that we have used is reasonable because the values of Fsx, yd are 0 when sx, yd lies outside D and so they contribute nothing to the integral. This means that it doesn’t matter what rectangle R we use as long as it contains D. In the case where fsx, yd > 0, we can still interpret yyD fsx, yd dA as the volume of the solid that lies above D and under the surface z −fsx, yd (the graph of f ). You can see that this is reasonable by comparing the graphs of f and F in Figures 3 and 4 and remembering that yyR Fsx, yd dA is the volume under the graph of F.

y 0 z

x D graph of f

y 0 z

x D graph of F

FIGURE 3 FIGURE 4

Figure 4 also shows that F is likely to have discontinuities at the boundary points of D. Nonetheless, if f is continuous on D and the boundary curve of D is “well behaved”

(in a sense outside the scope of this book), then it can be shown that yyR Fsx, yd dA exists and therefore yyD fsx, yd dA exists. In particular, this is the case for the following two types of regions. A plane region D is said to be of type I if it lies between the graphs of two continuous functions of x, that is, D −hsx, yd | a < x < b, t1sxd < y < t2sxdj where t1 and t2 are continuous on fa, bg. Some examples of type I regions are shown in Figure 5.

0 y

a | b | x D y=g™(x)

y=g¡(x) 0 y

a | b | x D y=g™(x)

y=g¡(x) 0 y

a | b | x D y=g™(x)

y=g¡(x)

NOTE For a type I region, the functions t1 and t2 must be continuous but they do not need to be defined by a single formula. For instance, in the third region of Figure 5, t2 is a continuous piecewise defined function.

In order to evaluate yyD fsx, yd dA when D is a region of type I, we choose a rectangle R −fa, bg 3 fc, dg that contains D, as in Figure 6, and we let F be the function given by Equation 1; that is, F agrees with f on D and F is 0 outside D. Then, by Fubini’s Theorem, y | Dy fsx, yd dA −y | Ry Fsx, yd dA −y | a y | b | d c Fsx, yd dy dx

Observe that Fsx, yd −0 if y , t1sxd or y . t2sxd because sx, yd then lies outside D. Therefore y | c Fsx, yd dy −y | d | t1sxd Fsx, yd dy −y | t2sxd | t2sxd t1sxd fsx, yd dy

because Fsx, yd −fsx, yd when t1sxd < y < t2sxd. Thus we have the following formula that enables us to evaluate the double integral as an iterated integral.

3 If f is continuous on a type I region D described by D −hsx, yd | a < x < b, t1sxd < y < t2sxdj

then y | Dy fsx, yd dA −y | a y | b | t2sxd t1sxd fsx, yd dy dx

The integral on the right side of (3) is an iterated integral that is similar to the ones we considered in Section 15.1, except that in the inner integral we regard x as being constant not only in fsx, yd but also in the limits of integration, t1sxd and t2sxd. FIGURE 5 Some type I regions

FIGURE 6 d

0 x y

a | x | b c y=g¡(x) D y=g™(x)

We also consider plane regions of type II, which can be expressed as D −hsx, yd | c < y < d, h1syd < x < h2sydj where h1 and h2 are continuous. Three such regions are illustrated in Figure 7.

d

0 x y

c x=h¡(y) | x=h™(y) | x=h¡(y) | D | x=h™(y) d

0 x y

c D | x=h¡(y) | x=h™(y) d

0 x y

c D

Using the same methods that were used in establishing (3), we can show that the following result holds.

4 If f is continuous on a type II region D described by D −hsx, yd | c < y < d, h1syd < x < h2sydj then y | Dy fsx, yd dA −y | c y | d | h2s yd h1s yd fsx, yd dx dy

EXAMPLE 1 Evaluate yyD sx 1 2yd dA, where D is the region bounded by the parabolas y −2x 2 and y −1 1 x 2. SOLUTION The parabolas intersect when 2x 2 −1 1 x 2, that is, x 2 −1, so x −61. We note that the region D, sketched in Figure 8, is a type I region but not a type II region and we can write D −hsx, yd | 21 < x < 1, 2x 2 < y < 1 1 x 2j Since the lower boundary is y −2x 2 and the upper boundary is y −1 1 x 2, Equation 3 gives y | Dy sx 1 2yd dA −y | 21 y | 1 | 11x2 2x2 sx 1 2yd dy dx −y | 21 fxy 1 y 2g y−2x2 | 1 | y−11x2 dx −y 1 21 fxs1 1 x 2d 1 s1 1 x 2d2 2 xs2x 2d 2 s2x 2d2g dx −y 1 21 s23x 4 2 x 3 1 2x 2 1 x 1 1d dx

−23 x 5 | 5 2 x 4 | 4 1 2 x 3 | 3 1 x 2 2 1 xG 21 1 −32 15  ■

NOTE When we set up a double integral as in Example 1, it is essential to draw a diagram. Often it is helpful to draw a vertical arrow as in Figure 8. Then the limits of integration for the inner integral can be read from the diagram as follows: The arrow starts at the lower boundary y −t1sxd, which gives the lower limit in the integral, and the arrow ends at the upper boundary y −t2sxd, which gives the upper limit of integration. For a type II region the arrow is drawn horizontally from the left boundary to the right boundary. FIGURE 7 Some type II regions

x 1 _1 y

(_1, 2) (1, 2)

D y=2≈ y=1+≈

FIGURE 8

EXAMPLE 2 Find the volume of the solid that lies under the paraboloid z −x 2 1 y 2 and above the region D in the xy-plane bounded by the line y −2x and the parabola y −x 2. SOLUTION 1 From Figure 9 we see that D is a type I region and D −hsx, yd | 0 < x < 2, x 2 < y < 2xj Therefore the volume under z −x 2 1 y 2 and above D is V −y | Dy sx 2 1 y 2d dA −y | 0 y | 2 | 2x x2 sx 2 1 y 2d dy dx

−y 2

0 Fx 2y 1 y 3 3G y−x2 y−2x dx

−y 2

0 Fx 2s2xd 1 s2xd3 3 2 x 2x 2 2 sx 2d3 3 G dx −y 2

0 S2 x 6 3 2 x 4 1 14x 3 3 D dx −2 x 7 | 21 2 x 5 | 5 1 7x 4 6 G 0 2 −216 35

SOLUTION 2 From Figure 10 we see that D can also be written as a type II region: D −hsx, yd | 0 < y < 4, 1 2 y < x < sy j Therefore another expression for V is V −y | Dy sx 2 1 y 2d dA −y | 0 y | 4 | sy 1 2 y sx 2 1 y 2d dx dy

−y 4

0 F x 3 3 1 y 2xG x− 1 2 y x−sy dy −y 4

0 S y 3y2 3 1 y 5y2 2 y 3 24 2 y 3 2D dy −2 | 15y 5y2 1 2 | 7y 7y2 2 13 96y 4g 0 4 −216 35  ■

z=≈+¥

y=≈ y=2x

y z

x 

Figure 11 shows the solid whose volume is calculated in Example 2. It lies above the xy-plane, below the paraboloid z −x 2 1 y 2, and between the plane y −2x and the parabolic cylinder y −x 2. FIGURE 9 D as a type I region y

0 | 1 | 2 | x (2, 4)

D y=≈ y=2x

x=œ„y 1 2 x= y y 4

0 x D (2, 4)

FIGURE 10 D as a type II region

FIGURE 11

EXAMPLE 3 Evaluate yyD xy dA, where D is the region bounded by the line y −x 2 1 and the parabola y 2 −2x 1 6. SOLUTION The region D is shown in Figure 12. Again D is both type I and type II, but the description of D as a type I region is more complicated because the lower boundary consists of two parts. Therefore we prefer to express D as a type II region: D −hsx, yd | 22 < y < 4, 1 2 y2 2 3 < x < y 1 1j

(5, 4)

0 y

x _3 y=x-1

(_1, _2) y=_œ„„„„„ 2x+6

(a) D as a type I region (b) D as a type II region (5, 4)

x=y+1

(_1, _2) 0 y

x

_2 y=œ„„„„„ 2x+6 1 2 x= y@-3 D D

Then (4) gives y | Dy xy dA −y | 22 y | 4 | y11 1 2 y223 xy dx dy −y 4

22 F x 2 2 yG x−1 2 y223 x−y11 dy

−1 2 y | 22 yfsy 1 1d2 2 (1 | 4 | 2 y2 2 3)2g dy

−1 2 y 4

22 S2 y 5 4 1 4y 3 1 2y 2 2 8yD dy −1 2F2 y 6 24 1 y 4 1 2 y 3 3 2 4y 2G 22 4 −36 |  | ■

In Example 3, if we had expressed D as a type I region using Figure 12(a), then the lower boundary curve would be t1sxd −H 2s2x 1 6 if 23 < x < 21 x 2 1 if 21 , x < 5 and we would have obtained y | Dy xy dA −y | 23 y | 21 | 2s2x16 xy dy dx 1 y | s2x16 | 21 y | 5 | s2x16 x21 xy dy dx

which would have involved more work than the other method.

EXAMPLE 4 Find the volume of the tetrahedron bounded by the planes x 1 2y 1 z −2, x −2y, x −0, and z −0. SOLUTION In a question such as this, it’s wise to draw two diagrams: one of the three-dimensional solid and another of the plane region D over which it lies. Figure 13 shows the tetrahedron T bounded by the coordinate planes x −0, z −0, the vertical plane x −2y, and the plane x 1 2y 1 z −2. Since the plane x 1 2y 1 z −2 intersects the xy-plane (whose equation is z −0) in the line x 1 2y −2, we see that T lies FIGURE 12

(0, 1, 0) (0, 0, 2)

y

x 0 z

x+2y+z=2 x=2y

”1, , 0’ 1 2 T

FIGURE 13

above the triangular region D in the xy-plane bounded by the lines x −2y, x 1 2y −2, and x −0. (See Figure 14.) The plane x 1 2y 1 z −2 can be written as z −2 2 x 2 2y, so the required volume lies under the graph of the function z −2 2 x 2 2y and above D −hsx, yd | 0 < x < 1, xy2 < y < 1 2 xy2j Therefore V −y Dy s2 2 x 2 2yd dA −y | 0 y | 1 | 12xy2 xy2 s2 2 x 2 2yd dy dx

−y | 0 f2y 2 xy 2 y 2g y−xy2 | 1 | y−12xy2 dx

−y 1

0 F2 2 x 2 xS1 2 x | 2D 2S1 2 x | 2D 2 | 2 x 1 x 2 | 2 1 x 2 4G dx −y | 0 sx 2 2 2x 1 1d dx −x 3 | 1 3 2 x 2 1 xG 0 1 −1 3  ■

■ Changing the Order of Integration Fubini’s Theorem tells us that we can express a double integral as an iterated integral in two different orders. Sometimes one order is much more difficult to evaluate than the other—or even impossible. The next example shows how we can change the order of integration when presented with an iterated integral that is difficult to evaluate.

EXAMPLE 5 Evaluate the iterated integral y 0 y | 1 | x sinsy2d dy dx. | 1

SOLUTION If we try to evaluate the integral as it stands, we are faced with the task of first evaluating y sinsy 2d dy. But it’s impossible to do so in finite terms since y sinsy 2d dy is not an elementary function. (See the end of Section 7.5.) So we must change the order of integration. This is accomplished by first expressing the given iterated integral as a double integral. Using (3) backward, we have y | 0 y | 1 | x sinsy 2d dy dx −y | 1 | Dy sinsy 2d dA

where D −hsx, yd | 0 < x < 1, x < y < 1j We sketch this region D in Figure 15. Then from Figure 16 we see that an alternative description of D is D −hsx, yd | 0 < y < 1, 0 < x < yj This enables us to use (4) to express the double integral as an iterated integral in the reverse order: y | 0 y | 1 | x sinsy 2d dy dx −y | 1 | Dy sinsy 2d dA −y | 0 y | 1 | 0 sinsy 2d dx dy −y | y | 0 fx sinsy 2dgx−0 | 1 | x−y dy −y 1 0 y sinsy 2d dy −21 2 cossy 2dg0 1 −1 2s1 2 cos 1d ■ 0 | 1 | x y

D y=1

y=x

x 0 y

1

D x=0 x=y

FIGURE 16 D as a type II region FIGURE 15 D as a type I region y=x/2 ”1, ’ 1 2 D y

0 1

x 1 (or y=1-x/2) x+2y=2

FIGURE 14

■ Properties of Double Integrals We assume that all of the following integrals exist. For rectangular regions D the first three properties can be proved in the same manner as in Section 5.2. And then for general regions the properties follow from Definition 2.

5 y Dy f fsx, yd 1 tsx, ydg dA −y Dy fsx, yd dA 1 y Dy tsx, yd dA

6 y Dy cfsx, yd dA −c y Dy fsx, yd dA where c is a constant If fsx, yd > tsx, yd for all sx, yd in D, then

7 y | Dy fsx, yd dA > y | Dy tsx, yd dA

The next property of double integrals is similar to the property of single integrals given by the equation y | a fsxd dx −y | b | a fsxd dx 1 y | c | b c fsxd dx (Property 5 in Section 5.2). If D −D1 ø D2, where D1 and D2 don’t overlap except perhaps on their boundaries (see Figure 17), then

8 yy D fsx, yd dA −yy D1 fsx, yd dA 1 yy D2 fsx, yd dA

Property 8 can be used to evaluate double integrals over regions D that are neither type I nor type II but can be expressed as a union of regions of type I or type II. Figure 18 illustrates this procedure. (See Exercises 67 and 68.)

x 0 y

D

(a) D is neither type I nor type II. x 0 y

D¡ D™

(b) D=D¡ D™, D¡ is type I, D™ is type II.

The next property of integrals says that if we integrate the constant function fsx, yd −1 over a region D, we get the area of D:

9 y Dy 1 dA −AsDd

Figure 19 illustrates why Equation 9 is true: A solid cylinder whose base is D and whose height is 1 has volume AsDd 1 −AsDd, but we know that we can also write its volume as yyD 1 dA. Finally, we can combine Properties 6, 7, and 9 to prove the following property. (See Exercise 73.) 0 y

x D

D¡ D™

FIGURE 17

FIGURE 18

y 1 0 z

x D z=1

FIGURE 19 Cylinder with base D and height 1

10 If m < fsx, yd < M for all sx, yd in D, then m AsDd < y Dy fsx, yd dA < M AsDd

Figure 20 illustrates Property 10 for the case m . 0. The volume of the solid below the graph of z −fsx, yd and above D is between the volumes of the cylinders with base D and heights m and M. (Compare to Figure 5.2.17, which illustrates the analogous property for single integrals.)

EXAMPLE 6 Use Property 10 to estimate the integral yyD esin x cos y dA, where D is the disk with center the origin and radius 2.

SOLUTION Since 21 < sin x < 1 and 21 < cos y < 1, we have 21 < sin x cos y < 1 and, because the natural exponential function is increasing, we have e21 < e sin x cos y < e 1 −e Thus, using m −e 21 −1ye, M −e, and AsDd −s2d2 in Property 10, we obtain 4 e < y Dy e sin x cos y dA < 4e  ■ y z

z=M

z=m z=f(x, y)

x D

FIGURE 20

15.2 Exercises

1–6 Evaluate the iterated integral. 1. y 1 y | 5 | 0 s8x 2 2yd dy dx | x 2. y 0 y | 2 | 0 x 2y dx dy | y2

3. y 0 y | 1 | 0 xe y3 dx dy | y 4. y 0 y | y2 | x 0 x sin y dy dx

5. y 0 y | 1 | 0 cosss 3d dt ds | s2 6. y 0 y | 1 | 0 s1 1 ev dw dv | ev

7–10 (a) Express the double integral yyD fsx, yd dA as an iterated integral for the given function f and region D. (b) Evaluate the iterated integral. 7. f sx, yd −2y 8. f sx, yd −x 1 y

y=3x-≈

y=x (2, 2) y

0 x D (1, 1)

0 y

x D

2 9. f sx, yd −xy 10. f sx, yd −x

y

0 x D y=œ„x

y=x-2

0 y

x D y=6-x

y=≈

11–14 Evaluate the double integral. 11. y | Dy | y x 2 1 1 dA, D −hsx, yd | 0 < x < 4, 0 < y < sx j

12. y Dy s2x 1 yd dA, D −hsx, yd | 1 < y < 2, y 2 1 < x < 1j

13. y Dy e2y 2 dA, D −hsx, yd | 0 < y < 3, 0 < x < yj

14. y Dy ysx 2 2 y 2 dA, D −hsx, yd | 0 < x < 2, 0 < y < xj

15. Draw an example of a region that is (a) type I but not type II (b) type II but not type I

16. Draw an example of a region that is (a) both type I and type II (b) neither type I nor type II

17–18 Express D as a region of type I and also as a region of type II. Then evaluate the double integral in two ways. 17. y Dy x dA, D is enclosed by the lines y −x, y −0, x −1

18. y Dy xy dA, D is enclosed by the curves y −x 2, y −3x

19–22 Set up iterated integrals for both orders of integration. Then evaluate the double integral using the easier order and explain why it’s easier. 19. y Dy y dA, D is bounded by y −x 2 2, x −y 2 20. y Dy y 2e xy dA, D is bounded by y −x, y −4, x −0 21. y Dy sin2x dA, D is bounded by y −cos x, 0 ⩽x < y2, y −0, x −0 22. y Dy 6x 2 dA, D is bounded by y −x 3, y −2x 1 4, x −0

23–28 Evaluate the double integral. 23. y Dy x cos y dA, D is bounded by y −0, y −x 2, x −1 24. y Dy sx 2 1 2yd dA, D is bounded by y −x, y −x 3, x > 0 25. y Dy y 2 dA, D is the triangular region with vertices (0, 1), (1, 2), s4, 1d 26. y Dy xy dA, D is enclosed by the quarter-circle y −s1 2 x 2 , x > 0, and the axes 27. y Dy s2x 2 yd dA, D is bounded by the circle with center the origin and radius 2 28. y Dy y dA, D is the triangular region with vertices s0, 0d, s1, 1d, and s4, 0d 29–30 The figure shows a surface and a region D in the xy-plane. (a) Set up an iterated double integral for the volume of the solid that lies under the surface and above D. (b) Evaluate the iterated integral to find the volume of the solid. 29.  30.

x 1

(1, 1, 0) 1 z

y D z=1+xy

D x 1 1 z

y z=≈+¥

y=≈, z=0

31–40 Find the volume of the given solid. 31. Under the plane 3x 1 2y 2 z −0 and above the region enclosed by the parabolas y −x 2 and x −y 2 32. Under the surface z −1 1 x 2y2 and above the region enclosed by x −y 2 and x −4 33. Under the surface z −xy and above the triangle with vertices s1, 1d, s4, 1d, and s1, 2d 34. Enclosed by the paraboloid z −x 2 1 y 2 1 1 and the planes x −0, y −0, z −0, and x 1 y −2 35. The tetrahedron enclosed by the coordinate planes and the plane 2x 1 y 1 z −4 36. Bounded by the planes z −x, y −x, x 1 y −2, and z −0 37. Enclosed by the cylinders z −x 2, y −x 2 and the planes z −0, y −4 38. Bounded by the cylinder y 2 1 z2 −4 and the planes x −2y, x −0, z −0 in the first octant 39. Bounded by the cylinder x 2 1 y 2 −1 and the planes y −z, x −0, z −0 in the first octant 40. Bounded by the cylinders x 2 1 y 2 −r 2 and y 2 1 z2 −r 2

41. Use a graph to estimate the x-coordinates of the points of intersection of the curves y −x 4 and y −3x 2 x 2. If D is the region bounded by these curves, estimate yyD x dA. 42. Find the approximate volume of the solid in the first octant that is bounded by the planes y −x, z −0, and z −x and the cylinder y −cos x. (Use a graph to estimate the points of intersection.)

43–46 Find the volume of the solid by subtracting two volumes. 43. The solid enclosed by the parabolic cylinders y −1 2 x 2, y −x 2 2 1 and the planes x 1 y 1 z −2, 2x 1 2y 2 z 1 10 −0 44. The solid enclosed by the parabolic cylinder y −x 2 and the planes z −3y, z −2 1 y ;

;

67–68 Express D as a union of regions of type I or type II and evaluate the integral. 67. y | Dy x 2 dA | 68. y | Dy y dA

0 1

_1 _1 1 D (1, 1)

x y

0

_1 1

_1 x=y-Á y=(x+1)@ y

x

69–70 Use Property 10 to estimate the value of the integral.

69. y Sy s4 2 x 2y 2 dA, S −hsx, yd | x 2 1 y 2 < 1, x > 0j 70. y Ty sin4sx 1 yd dA, T is the triangle enclosed by the lines y −0, y −2x, and x −1

71–72 Find the average value of f over the region D. 71. f sx, yd −xy, D is the triangle with vertices s0, 0d, s1, 0d, and s1, 3d

72. f sx, yd −x sin y, D is enclosed by the curves y −0, y −x 2, and x −1

73. Prove Property 10.

74. In evaluating a double integral over a region D, a sum of iterated integrals was obtained as follows:

y | Dy f sx, yd dA −y | 0 y | 1 | 0 f sx, yd dx dy 1 y | 2y | 1 y | 3 | 32y 0 f sx, yd dx dy

Sketch the region D and express the double integral as an iterated integral with reversed order of integration.

75–79 Use geometry or symmetry, or both, to evaluate the double integral.

75. y Dy sx 1 2d dA, D −hsx, yd | 0 < y < s9 2 x 2 j

76. y Dy sR 2 2 x 2 2 y 2 dA, D is the disk with center the origin and radius R 45. The solid under the plane z −3, above the plane z −y, and between the parabolic cylinders y −x 2 and y −1 2 x 2 46. The solid in the first octant under the plane z −x 1 y, above the surface z −xy, and enclosed by the surfaces x −0, y −0, and x 2 1 y 2 −4

47–50 Sketch the solid whose volume is given by the iterated integral. 47. y 0 y | 1 | 12x 0 s1 2 x 2 yd dy dx 48. y 0 y | 1 | 12x2 0 s1 2 xd dy dx

49. y 0 y | 3 | y 0 s 9 2 x 2 dx dy 50. y 22 y | 2 | 32x2 21 e2y dy dx

51–54 Use a computer algebra system to find the exact volume of the solid. 51. Under the surface z −x 3y 4 1 xy 2 and above the region bounded by the curves y −x 3 2 x and y −x 2 1 x for x > 0 52. Between the paraboloids z −2x 2 1 y 2 and z −8 2 x 2 2 2y 2 and inside the cylinder x 2 1 y 2 −1 53. Enclosed by z −1 2 x 2 2 y 2 and z −0 54. Enclosed by z −x 2 1 y 2 and z −2y

55–60 Sketch the region of integration and change the order of integration. 55. y 0 y | 1 | 0 f sx, yd dx dy | y 56. y 0 y | 2 | x2 f sx, yd dy dx | 4

57. y y2 0 y 1 sin x f sx, yd dy dx 58. y 22 y | 2 | s42y2 0 f sx, yd dx dy

59. y 2 1 y ln x 0 f sx, yd dy dx 60. y 0 y | 1 | arctan x f sx, yd dy dx | y4

61–66 Evaluate the integral by reversing the order of integration. 61. y 0 y | 1 | 3y e x2 dx dy | 3 62. y 0 y | 1 | x2 sy sin y dy dx | 1

63. y 0 y | 1 | sx sy 3 1 1 | 1 | dy dx

64. y 0 y | 2 | yy2 y cossx 3 2 1d dx dy | 1

65. y 0 y | 1 | y2 arcsin y cos x s1 1 cos2x dx dy

66. y 0 y | 8 | 2 s 3 y e x 4 dx dy
