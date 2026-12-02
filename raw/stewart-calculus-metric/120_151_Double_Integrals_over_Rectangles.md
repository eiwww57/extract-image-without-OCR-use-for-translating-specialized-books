# 15.1 Double Integrals over Rectangles

Double Integrals over Rectangles

In much the same way that our attempt to solve the area problem led to the definition of a definite integral, we now seek to find the volume of a solid and in the process we arrive at the definition of a double integral.

■ Review of the Definite Integral First let’s recall the basic facts concerning definite integrals of functions of a single variable. If fsxd is defined for a < x < b, we start by dividing the interval fa, bg into n subintervals fxi21, xig of equal width Dx −sb 2 adyn and we choose sample points xi* in these subintervals. Then we form the Riemann sum

1 o n

i−1 fsxi*d Dx

and take the limit of such sums as n l ` to obtain the definite integral of f from a to b:

2 y a fsxd dx −lim | b | n l ` o n

i−1 fsxi*d Dx

In the special case where fsxd > 0, the Riemann sum can be interpreted as the sum of the areas of the approximating rectangles in Figure 1, and y b a fsxd dx represents the area under the curve y −fsxd from a to b.

0 | xi-1 | xi y

a | ⁄ | x™ | ‹ | xn-1 | b | x x¡* | x™* | x£* | xi* | xn* Îx

f(xi*)

■ Volumes and Double Integrals In a similar manner we consider a function f of two variables defined on a closed rectangle R −fa, bg 3 fc, dg −hsx, yd [ R2 | a < x < b, c < y < dj and we first suppose that fsx, yd > 0. The graph of f is a surface with equation z −fsx, yd. Let S be the solid that lies above R and under the graph of f, that is, S −hsx, y, zd [ R3 | 0 < z < fsx, yd, sx, yd [ Rj (See Figure 2.) Our goal is to find the volume of S. The first step is to divide the rectangle R into subrectangles. We accomplish this by dividing the interval fa, bg into m subintervals fxi21, xig of equal width Dx −sb 2 adym and dividing fc, dg into n subintervals fyj21, yjg of equal width Dy −sd 2 cdyn. By 15.1

FIGURE 1

0

R z=f(x, y)

c d a

b x z

y

FIGURE 2

drawing lines parallel to the coordinate axes through the endpoints of these subintervals, as in Figure 3, we form the subrectangles Rij −fxi21, xig 3 fyj21, yjg −hsx, yd | xi21 < x < xi, yj21 < y < yjj each with area DA −Dx Dy.

yj-1

(x*£™, y*£™) y yj y

x d

c ›

0 ⁄ Rij

a b (x*ij, y*ij) (xi, yj)

Îx Îy

xi-1 xi

If we choose a sample point sxij*, yij*d in each Rij, then we can approximate the part of S that lies above each Rij by a thin rectangular box (or “column”) with base Rij and height fsxij*, yij*d as shown in Figure 4. (Compare with Figure 1.) The volume of this box is the height of the box times the area of the base rectangle:

fsxij*, yij*d DA

If we follow this procedure for all the rectangles and add the volumes of the corresponding boxes, we get an approximation to the total volume of S:

3 V < o m

i−1 o n

j−1 fsxij*, yij*d DA

(See Figure 5.) This double sum means that for each subrectangle we evaluate f at the chosen point and multiply by the area of the subrectangle, and then we add the results.

FIGURE 4 FIGURE 5 0 z

y c d a

b x f(x*ij y*ij)

x y 0 z

,

Rij FIGURE 3 Dividing R into subrectangles

Our intuition tells us that the approximation given in (3) becomes better as m and n become larger and so we would expect that

4 | V − | m, n l ` o | lim m i−1o n

j−1 fsxij*, yij*d DA

We use the expression in Equation 4 to define the volume of the solid S that lies under the graph of f and above the rectangle R. (It can be shown that this definition is consistent with our formula for volume in Section 6.2.) Limits of the type that appear in Equation 4 occur frequently, not just in finding volumes but in a variety of other situations as well—as we will see in Section 15.4—even when f is not a positive function. So we make the following definition.

5 The double integral of f over the rectangle R is

y Ry fsx, yd dA − lim m, n l ` o m i−1o n

j−1 fsxij*, yij*d DA

if this limit exists. Notice the similarity between Definition 5 and the definition of a single integral in Equation 2.

The precise meaning of the limit in Definition 5 is that for every number « . 0 there is an integer N such that Z y Ry fsx, yd dA 2 o m

i−1 o n

j−1 fsxij*, yij*d DA Z , «

for all integers m and n greater than N and for any choice of sample points sxij*, yij*d in Rij. A function f is called integrable if the limit in Definition 5 exists. It is shown in courses on advanced calculus that all continuous functions are integrable. In fact, the double integral of f exists provided that f is “not too discontinuous.” In particular, if f is bounded on R [that is, there is a constant M such that | fsx, yd| < M for all sx, yd in R], and f is con­tinuous there, except possibly on a finite number of smooth curves, then f is integrable over R. The sample point sxij*, yij*d can be chosen to be any point in the subrectangle Rij, but if we choose it to be the upper right-hand corner of Rij [namely sxi, yjd, see Fig­ure 3], then the expression for the double integral looks simpler:

6 y Ry fsx, yd dA − lim m, n l ` o m

i−1 o n j−1 fsxi, yjd DA

By comparing Definitions 4 and 5, we see that a volume can be written as a double integral:

If fsx, yd > 0, then the volume V of the solid that lies above the rectangle R and below the surface z −fsx, yd is

V −y Ry fsx, yd dA The meaning of the double limit in Equation 4 is that we can make the double sum as close as we like to the number V [for any choice of sxij*, yij*d in Rij ] by taking m and n sufficiently large.

Although we have defined the double integral by dividing R into equal-sized subrectangles, we could have used subrectangles Rij of unequal size. But then we would have to ensure that all of their dimensions approach 0 in the limiting process. Definition

The sum in Definition 5,

o m

i−1 o n

j−1 fsxij*, yij*d DA

is called a double Riemann sum and is used as an approximation to the value of the double integral. [Notice how similar it is to the Riemann sum in (1) for a function of a single variable.] If f happens to be a positive function, then the double Riemann sum represents the sum of volumes of columns, as in Figure 5, and is an approximation to the volume under the graph of f.

EXAMPLE 1 Estimate the volume of the solid that lies above the square R −f0, 2g 3 f0, 2g and below the elliptic paraboloid z −16 2 x 2 2 2y 2. Divide R into four equal squares and choose the sample point to be the upper right corner of each square Rij. Sketch the solid and the approximating rectangular boxes.

SOLUTION The squares are shown in Figure 6. The paraboloid is the graph of fsx, yd −16 2 x 2 2 2y 2 and the area of each square is DA −1. Approximating the volume by the Riemann sum with m −n −2, we have

V < o 2

i−1 o 2

j−1 fsxi, yjd DA

−fs1, 1d DA 1 fs1, 2d DA 1 fs2, 1d DA 1 fs2, 2d DA

−13s1d 1 7s1d 1 10s1d 1 4s1d −34

This is the volume of the approximating rectangular boxes shown in Figure 7. ■

We get better approximations to the volume in Example 1 if we increase the number of squares. Figure 8 shows how the columns start to look more like the actual solid and the corresponding approximations become more accurate when we use 16, 64, and 256 squares. In Example 7 we will be able to show that the exact volume is 48.

(a) m=n=4, VÅ41.5 | (b) m=n=8, VÅ44.875 | (c) m=n=16, VÅ46.46875

EXAMPLE 2 If R −hsx, yd | 21 < x < 1, 22 < y < 2j, evaluate the integral y Ry s1 2 x 2 dA 0 y

1 2

1 | 2 | x (2, 2) R¡™ R™™

R¡¡ R™¡ (2, 1) (1, 1) (1, 2)

FIGURE 6

2 2 z=16-≈-2¥

x y z

FIGURE 7

FIGURE 8 The Riemann sum approximations to the volume under z −16 2 x 2 2 2y 2 become more accurate as m and n increase.

SOLUTION It would be very difficult to evaluate this integral directly from Definition 5 but, because s1 2 x 2 > 0, we can compute the integral by interpreting it as a volume. If z −s1 2 x 2 , then x 2 1 z2 −1 and z > 0, so the given double integral represents the volume of the solid S that lies below the circular cylinder x 2 1 z2 −1 and above the rectangle R. (See Figure 9.) The volume of S is the area of a semicircle with radius 1 times the length of the cylinder. Thus y Ry s1 2 x 2 dA −1 2s1d2 3 4 −2  ■

■ The Midpoint Rule The methods that we used for approximating single integrals (the Midpoint Rule, the Trapezoidal Rule, Simpson’s Rule) all have counterparts for double integrals. Here we consider only the Midpoint Rule for double integrals. This means that we use a double Rie­mann sum to approximate the double integral, where the sample point sxij*, yij*d in Rij is chosen to be the center sxi, yjd of Rij. In other words, xi is the midpoint of fxi21, xig and yj is the midpoint of fyj21, yjg.

Midpoint Rule for Double Integrals

y | Ry fsx, yd dA < o | m i−1 o n

j−1 fsxi, yjd DA

where xi is the midpoint of fxi21, xig and yj is the midpoint of fyj21, yjg.

EXAMPLE 3 Use the Midpoint Rule with m −n −2 to estimate the value of the integral yyR sx 2 3y 2d dA, where R −hsx, yd | 0 < x < 2, 1 < y < 2j. SOLUTION In using the Midpoint Rule with m −n −2, we evaluate fsx, yd −x 2 3y 2 at the centers of the four subrectangles shown in Figure 10. So x1 −1 | 2, x2 −3 | 2, y1 −5 | 4, and y2 −7 4. The area of each subrectangle is DA −1 2. Thus

y | Rysx 2 3y 2d dA < o | 2 i−1 o 2

j−1 fsxi, yjd DA

−fsx1, y1d DA 1 fsx1, y2d DA 1 fsx2, y1d DA 1 fsx2, y2d DA −f (1 | 2, 5 | 4) DA 1 f (1 | 2, 7 | 4) DA 1 f (3 | 2, 5 | 4) DA 1 f(3 | 2, 7 | 4) DA −(267 | 16)1 | 2 1 (2139 | 16 )1 | 2 1 (251 | 16)1 | 2 1 (2123 | 16 )1 2 −295 8 −211.875

Thus we have y Ry sx 2 3y 2d dA < 211.875 ■

NOTE In Example 5 we will see that the exact value of the double integral given in Example 3 is 212. (Remember that the interpretation of a double integral as a volume is valid only when the integrand f is a positive function. The integrand in Example 3 is not a positive function, so its integral is not a volume. In Examples 5 and 6 we will discuss how to interpret integrals of functions that are not always positive in terms of volumes.) If we keep dividing each subrectangle in Figure 10 into four smaller ones with similar S

x y z

(1, 0, 0) (0, 2, 0) (0, 0, 1)

FIGURE 9

0 y

1 2

1 | 2 | x 3 2 (2, 2) R¡™ R™™ R¡¡ R™¡

FIGURE 10

shape, we get the Midpoint Rule approximations displayed in the table in the margin. Notice how these approximations approach the exact value of the double integral, 212.

■ Iterated Integrals Recall that it is usually difficult to evaluate single integrals directly from the definition of an integral, but the Fundamental Theorem of Calculus provides a much easier method. The evaluation of double integrals from first principles is even more difficult, but here we see how to express a double integral as an iterated integral, which can then be eval­uated by calculating two single integrals. Suppose that f is a function of two variables that is integrable on the rectangle R −fa, bg 3 fc, dg. We use the notation y d c fsx, yd dy to mean that x is held fixed and fsx, yd is integrated with respect to y from y −c to y −d. This procedure is called partial integration with respect to y. (Notice its similarity to partial differentiation.) Now y d c fsx, yd dy is a number that depends on the value of x, so it defines a function of x: Asxd −y d c fsx, yd dy

If we now integrate the function A with respect to x from x −a to x −b, we get

7 y | a Asxd dx −y | b | b a Fy d c fsx, yd dyG dx The integral on the right side of Equation 7 is called an iterated integral. Usually the brackets are omitted. Thus

8 y | a y | b | c fsx, yd dy dx −y | d | b a Fy d c fsx, yd dyG dx means that we first integrate with respect to y (holding x fixed) from y −c to y −d, and then we integrate the resulting function of x with respect to x from x −a to x −b. Similarly, the iterated integral

9 y | c y | d | a fsx, yd dx dy −y | b | d c Fy b a fsx, yd dxG dy means that we first integrate with respect to x (holding y fixed) from x −a to x −b and then we integrate the resulting function of y with respect to y from y −c to y −d. Notice that in both Equations 8 and 9 we work from the inside out.

EXAMPLE 4 Evaluate the iterated integrals. (a) y 0 y | 3 | 2 1 x 2y dy dx (b)	y | 1 y | 2 | 3 0 x 2y dx dy SOLUTION (a) Regarding x as a constant, we obtain

y 2 1 x 2y dy −Fx 2 y 2 2G y−1 y−2 −x 2S 22 2D 2 x 2S 12 2D −3 2 x 2

Thus the function A in the preceding discussion is given by Asxd −3 2 x 2 in this example. We now integrate this function of x from 0 to 3:

y | 0 y | 3 | 1 x 2y dy dx −y | 2 | 3 0 Fy 2 1 x 2y dyG dx −y 3 0 3 2 x 2 dx −x 3 2G 0 3 −27 2 Number of subrectangles Midpoint Rule approximation

1 211.5000 4 211.8750 16 211.9687 64 211.9922 256 211.9980 1024 211.9995

(b) Here we first integrate with respect to x, regarding y as a constant:

y | 1 y | 2 | 0 x 2y dx dy −y | 3 | 2 1 Fy 3 0 x 2y dxG dy −y 2 1 F x 3 3 yG x−0 x−3 dy

−y | 1 9y dy −9 y 2 | 2 2G 1 2 −27 2  ■

Notice that in Example 4 we obtained the same answer whether we integrated with respect to y or x first. In general, it turns out (see Theorem 10) that the two iterated integrals in Equations 8 and 9 are always equal; that is, the order of integration does not matter. (This is similar to Clairaut’s Theorem on the equality of the mixed partial derivatives.) The following theorem gives a practical method for evaluating a double integral by expressing it as an iterated integral (in either order).

10 Fubini’s Theorem If f is continuous on the rectangle R −hsx, yd | a < x < b, c < y < dj then y | Ry fsx, yd dA −y | a y | b | c fsx, yd dy dx −y | d | c y | d | b a fsx, yd dx dy

More generally, this is true if we assume that f is bounded on R, f is discontinuous only on a finite number of smooth curves, and the iterated integrals exist. Theorem 10 is named after the Italian mathematician Guido Fubini (1879–1943), who proved a very general version of this theorem in 1907. But the version for continuous functions was known to the French mathematician Augustin-Louis Cauchy almost a century earlier.

The proof of Fubini’s Theorem is too difficult to include in this book, but we can at least give an intuitive indication of why it is true for the case where fsx, yd > 0. Recall that if f is positive, then we can interpret the double integral yyR fsx, yd dA as the volume V of the solid S that lies above R and under the surface z −fsx, yd. But we have another formula that we used for volume in Section 6.2, namely,

V −y b a Asxd dx

where Asxd is the area of a cross-section of S in the plane through x perpendicular to the x-axis. From Figure 11 you can see that Asxd is the area under the curve C whose equation is z −fsx, yd, where x is held constant and c < y < d. Therefore

Asxd −y d c fsx, yd dy and we have y | Ry fsx, yd dA −V −y | a Asxd dx −y | b | a y | b | d c fsx, yd dy dx

A similar argument, using cross-sections perpendicular to the y-axis as in Figure 12, shows that y | Ry fsx, yd dA −y | c y | d | b a fsx, yd dx dy a

x 0 z

x b y A(x)

FIGURE 11

0

x z

y d y c

FIGURE 12

EXAMPLE 5 Evaluate the double integral yyR sx 2 3y 2d dA, where R −hsx, yd | 0 < x < 2, 1 < y < 2j. (Compare with Example 3.) SOLUTION 1 Fubini’s Theorem gives

y | Ry sx 2 3y 2d dA −y | 0 y | 2 | 1 sx 2 3y 2d dy dx −y | 2 | 0 fxy 2 y 3g y−1 | 2 | y−2 dx

−y | 0 sx 2 7d dx −x 2 | 2 2 2 7xG 0 2 −212

SOLUTION 2 Again applying Fubini’s Theorem, but this time integrating with respect to x first, we have

y | Ry sx 2 3y 2d dA −y | 1 y | 2 | 2 0 sx 2 3y 2d dx dy −y 2

1 F x 2 2 2 3xy 2G x−0 x−2 dy

−y 2 1 s2 2 6y 2d dy −2y 2 2y 3g1 2 −212 ■

R 0 1 2

z=x-3¥ z

2 x y

EXAMPLE 6 Evaluate yyR y sinsxyd dA, where R −f1, 2g 3 f0, g. SOLUTION If we first integrate with respect to x, we get

y | Ry y sinsxyd dA −y | 0 y | 2 1 y sinsxyd dx dy

−y 0 yF21 y cossxydG x−1 x−2 dy

−y 0 s2cos 2y 1 cos yd dy

−21 2 sin 2y 1 sin yg0 −0 ■

NOTE In Example 6, if we reverse the order of integration and first integrate with respect to y, we get y | Ry y sinsxyd dA −y | 1 y | 2 0 y sinsxyd dy dx

but this order of integration is much more difficult than the method given in the example because it involves integration by parts twice. Therefore, when we evaluate double integrals it is wise to choose the order of integration that gives simpler integrals. Notice the negative answer in Example 5; nothing is wrong with that. The function f is not a positive function, so its integral doesn't represent a volume. From Figure 13 we see that f is always negative on R, so the value of the integral is the negative of the volume that lies above the graph of f and below R.

FIGURE 13

For a function f that takes on both positive and negative values, yyR f sx, yd dA is a difference of volumes: V1 2 V2, where V1 is the volume above R and below the graph of f, and V2 is the volume below R and above the graph. The fact that the integral in Example 6 is 0 means that these two volumes V1 and V2 are equal. (See Figure 14.)

z=y sin(xy) 1 0 _1

y 1 0 3 2 2 1 x z R

FIGURE 14

EXAMPLE 7 Find the volume of the solid S that is bounded by the elliptic paraboloid x 2 1 2y 2 1 z −16, the planes x −2 and y −2, and the three coordinate planes. SOLUTION We first observe that S is the solid that lies under the surface z −16 2 x 2 2 2y 2 and above the square R −f0, 2g 3 f0, 2g. (See Figure 15.) This solid was considered in Example 1, but we are now in a position to evaluate the double integral using Fubini’s Theorem. Therefore

V −y Ry s16 2 x 2 2 2y 2d dA −y 0 y | 2 | 2 0 s16 2 x 2 2 2y 2d dx dy

−y | 0 f16x 2 1 | 2 | 3x 3 2 2y 2xgx−0 | x−2 dy

−y | 0 (88 | 2 | 3 2 4y 2) dy −f88 3 y 2 4 3y3g0 2 −48 |  | ■

In the special case where fsx, yd can be factored as the product of a function of x only and a function of y only, the double integral of f can be written in a particularly simple form. To be specific, suppose that fsx, yd −tsxdhsyd and R −fa, bg 3 fc, dg. Then Fubini’s Theorem gives

y | Ry fsx, yd dA −y | c y | d | a tsxdhsyd dx dy −y | b | d c Fy b a tsxdhsyd dxG dy In the inner integral, y is a constant, so hsyd is a constant and we can write

y d c Fy b a tsxdhsyd dxG dy −y d c FhsydSy b a tsxd dxDG dy −y a tsxd dx y | b | c hsyd dy | d

since y b a tsxd dx is a constant. Therefore, in this case the double integral of f can be writ­ ten as the product of two single integrals:

11 y Ry tsxd hsyd dA −y | a tsxd dx y | b | d c hsyd dy where R −fa, bg 3 fc, dg

EXAMPLE 8 If R −f0, y2g 3 f0, y2g, then, by Equation 11,

y | Ry sin x cos y dA −y | y2 0 sin x dx y y2 0 cos y dy

−f2cos xg0 | y2 fsin yg0 | y2 −1 1 −1 ■

y x z

0 z=sin x cos y

R x y z

2 2 R

FIGURE 15

The function f sx, yd −sin x cos y in Example 8 is positive on R, so the integral represents the volume of the solid that lies above R and below the graph of f shown in Figure 16.

FIGURE 16

■ Average Value Recall from Section 6.5 that the average value of a function f of one variable defined on an interval fa, bg is favg − 1 b 2 a y b a fsxd dx

In a similar fashion we define the average value of a function f of two variables defined on a rectangle R to be favg − AsRd y | 1 | Ry fsx, yd dA

where AsRd is the area of R. If fsx, yd > 0, the equation AsRd 3 favg −y Ry fsx, yd dA says that the box with base R and height favg has the same volume as the solid that lies under the graph of f. [If z −fsx, yd describes a mountainous region and you chop off the tops of the mountains at height favg, then you can use them to fill in the valleys so that the region becomes completely flat. See Figure 17.]

EXAMPLE 9 The contour map in Figure 18 shows the snowfall, in centimeters, that fell on the state of Colorado on December 20 and 21, 2006. (The state is in the shape of a rectangle that measures 624 km west to east and 444 km south to north.) Use the contour map to estimate the average snowfall for the entire state of Colorado on those days.

30

30

20

0 | 10 | 20 30 40 30

40 40

50 50

60 60

60

70 70

70

80 80

80 90

90 100

100 110

SOLUTION Let’s place the origin at the southwest corner of the state. Then 0 < x < 624, 0 < y < 444, and fsx, yd is the snowfall, in centimeters, at a location x kilometers to the east and y kilometers to the north of the origin. If R is the rectangle that represents Colorado, then the average snowfall for the state on December 20–21 was

favg − AsRd y | 1 | Ry fsx, yd dA FIGURE 17

FIGURE 18

where AsRd −624 444. To estimate the value of this double integral, let’s use the Midpoint Rule with m −n −4. In other words, we divide R into 16 subrectangles of equal size, as in Figure 19. The area of each subrectangle is

DA −1 16s624ds444d −17,316 km2

30

30

20 0 10 20 30 40 30

40 40

50 50

60 60

60

70 70

70

80 80

80 90

90 100

100 110 444

624 0 y

x

Using the contour map to estimate the value of f at the center of each subrect­angle, we get

y | Ry fsx, yd dA < o | 4 i−1 o 4

j−1 fsxi, yjd DA

< DAf0 1 38 1 20 1 18 1 5 1 64 1 47 1 28

1 11 1 70 1 43 1 34 1 30 1 38 1 44 1 33g

−s17,316ds523d

Therefore favg < s17,316ds523d s624ds444d < 32.7

On December 20 –21, 2006, Colorado received an average of approximately 32.7 centimeters of snow. ■ FIGURE 19

15.1 Exercises

1. (a) Estimate the volume of the solid that lies below the surface z −xy and above the rectangle R −hsx, yd | 0 < x < 6, 0 < y < 4j Use a Riemann sum with m −3, n −2, and take the sample point to be the upper right corner of each square. (b) Use the Midpoint Rule to estimate the volume of the solid in part (a).

2. If R −f0, 4g 3 f21, 2g, use a Riemann sum with m −2, n −3 to estimate the value of yyR s1 2 xy 2d dA. Take the sample points to be (a) the lower right corners and (b) the upper left corners of the rectangles.

3. (a) Use a Riemann sum with m −n −2 to estimate the value of yyR xe2xy dA, where R −f0, 2g 3 f0, 1g. Take the sample points to be upper right corners. (b) Use the Midpoint Rule to estimate the integral in part (a).

4. (a) Estimate the volume of the solid that lies below the surface z −1 1 x 2 1 3y and above the rectangle R −f1, 2g 3 f0, 3g. Use a Riemann sum with m −n −2 and choose the sample points to be lower left corners. (b) Use the Midpoint Rule to estimate the volume in part (a).

5. Let V be the volume of the solid that lies under the graph of f sx, yd −s52 2 x 2 2 y 2 and above the rectangle given by 2 < x < 4, 2 < y < 6. Use the lines x −3 and y −4 to divide R into subrectangles. Let L and U be the Riemann sums computed using lower left corners and upper right corners, respectively. Without calculating the numbers V, L, and U, arrange them in increasing order and explain your reasoning.

6. A 8-meter by 12-meter swimming pool is filled with water. The depth is measured at 2-m intervals, starting at one corner of the pool, and the values are recorded in the table. Estimate the volume of water in the pool.

1 1

1 1.8 1.5 1 2 1 1 | 1.5 | 2

2 1 2.4 2.8 3 2.7 2.3 1 1.5 | 2.8 | 3 | 3 3 | 3.6 | 3 3.6 | 4 | 3.2 2.7 1.5 3 2 2.5 2 0 | 2 | 4 | 6 | 8 | 10 | 12 0 2 4 6 8

7. A contour map is shown for a function f on the square R −f0, 4g 3 f0, 4g. (a) Use the Midpoint Rule with m −n −2 to estimate the value of yyR f sx, yd dA. (b) Estimate the average value of f.

0 2 4

2 4 10

10 10 20

20 30 0 | 0 | 30 y

x

8. The contour map shows the temperature, in degrees Celsius, at 4:00 pm on a day in February in Colorado. (The state measures 624 km west to east and 444 km south to north.) Use the Midpoint Rule with m −n −4 to estimate the average temperature in Colorado at that time.

_8

_8 _6

_2

_6 _4 _4 _2

_4

0

_2 0

0 2 4 6

6

6 4 20 8

8 11 13 11 13 6

9–11 Evaluate the double integral by first identifying it as the volume of a solid. 9. yyR s2 dA, R −hsx, yd | 2 < x < 6, 21 < y < 5j 10. yyR s2x 1 1d dA, R −hsx, yd | 0 < x < 2, 0 < y < 4j 11. yyR s4 2 2yd dA, R −f0, 1g 3 f0, 1g

12. The integral yyR s9 2 y 2 dA, where R −f0, 4g 3 f0, 2g, represents the volume of a solid. Sketch the solid. 13–14 Find y | 0 f sx, yd dx and y | 2 | 0 f sx, yd dy | 3 13. f sx, yd −x 1 3x 2y 2 14. f sx, yd −ysx 1 2

15–26 Calculate the iterated integral. 15. y 1 y | 4 | 0 s6x 2y 2 2xd dy dx | 2 16. y 0 y | 1 | 0 sx 1 yd2 dx dy | 1

17. y 0 y | 1 | 1 sx 1 e2yd dx dy | 2

18. y 23 y | 1 | 1 sx 2 1 y22d dy dx | 2

19. y 23 y | 3 | y2 0 sy 1 y 2 cos xd dx dy

20. y 1 y | 3 | 5 1 ln y xy dy dx

21. y 1 y | 4 | 2 1 S x y 1 y xD dy dx 22. y 0 y | 1 | 0 ye x2y dx dy | 2

23. y 0 y | 3 | y2 0 t 2 sin3 d dt 24. y 0 y | 1 | 0 xysx 2 1 y 2 dy dx | 1

25. y 0 y | 1 | 0 vsu 1 v2d4 du dv | 1

26. y 0 y | 1 | 0 ss 1 t ds dt | 1

27–34 Calculate the double integral. 27. y Ry x sec2 y dA, R −hsx, yd | 0 < x < 2, 0 < y < y4j 28. y Ry sy 1 xy22d dA, R −hsx, yd | 0 < x < 2, 1 < y < 2j 29. y | Ry | xy 2 x 2 1 1 dA, R −hsx, yd | 0 < x < 1, 23 < y < 3j 30. y | Ry | tan s1 2 t 2 dA, R −hs , td | 0 < < y3, 0 < t < 1 2j

31. y Ry x sinsx 1 yd dA, R −f0, y6g 3 f0, y3g 32. y | Ry | x 1 1 xy dA, R −f0, 1g 3 f0, 1g 33. y Ry ye2xy dA, R −f0, 2g 3 f0, 3g 34. y | Ry | 1 1 1 x 1 y dA, R −f1, 3g 3 f1, 2g

35–37 Sketch the solid whose volume is given by the iterated integral. 35. y 0 y | 1 | 0 s4 2 x 2 2yd dx dy | 1 36. y 0 y | 1 | 0 s2 2 x 2 2 y 2d dy dx | 1

37. y 22 y | 2 | 21 s4 2 x 2d dy dx | 3

38. Consider the solid region S that lies under the surface z −x 2sy and above the rectangle R −f0, 2g 3 f1, 4g. (a) Find a formula for the area of a cross-section of S in the plane perpendicular to the x-axis at x for 0 ⩽x < 2. Then use the formula to compute the areas of the cross-sections illustrated.

x 0 1

1 2 z

(b) Find a formula for the area of a cross-section of S in the plane perpendicular to the y-axis at y for 1 < y ⩽4. Then use the formula to compute the areas of the cross-sections illustrated.

x 0 1

2 z

(c) Find the volume of S. 39–42 The figure shows a surface and a rectangle R in the xy-plane. (a) Set up an iterated integral for the volume of the solid that lies under the surface and above R. (b) Evaluate the iterated integral to find the volume of the solid. 39. 40.

0

x y 2 z=xy

2 z

R

x z=cos x cos y

y R -π/4

π/4 π/4 z
