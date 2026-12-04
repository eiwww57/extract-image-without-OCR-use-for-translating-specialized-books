# 6.3 Volumes by Cylindrical Shells

Volumes by Cylindrical Shells

Some volume problems are very difficult to handle by the methods of the preceding section. For instance, let’s consider the problem of finding the volume of the solid obtained by rotating about the y-axis the region bounded by y −2x 2 2 x 3 and y −0. (See Figure 1.) If we slice perpendicular to the y-axis, we get a washer. But to compute the inner radius and the outer radius of the washer, we’d have to solve the cubic equation y −2x 2 2 x 3 for x in terms of y; that’s not easy. y

0 | 2 | x 1 y=2≈-˛

xL=? xR=?

■ The Method of Cylindrical Shells There is a method, called the method of cylindrical shells, that is easier to use in a case like the one shown in Figure 1. Figure 2 shows a cylindrical shell with inner radius r1, outer radius r2, and height h. Its volume V is calculated by subtracting the volume V1 of the inner cylinder from the volume V2 of the outer cylinder:

V −V2 2 V1 −r 2 | 2 h2 r 2 | 1 h −sr 2 | 2 2 r 2 | 1 dh −sr2 1 r1dsr2 2 r1dh −2 r2 1 r1 2 hsr2 2 r1d

If we let Dr −r2 2 r1 (the thickness of the shell) and r −1 2sr2 1 r1d (the average radius of the shell), then this formula for the volume of a cylindrical shell becomes

1 V −2rh Dr

and it can be remembered as

V −[circumference][height][thickness] Now let S be the solid obtained by rotating about the y-axis the region bounded by y −fsxd [where fsxd > 0], y −0, x −a, and x −b, where b . a > 0. (See Figure 3.)

x y

b y=ƒ

a b x y

0 y=ƒ

a 6.3

FIGURE 1

r r¡ Îr

h

FIGURE 2

FIGURE 3

We divide the interval fa, bg into n subintervals fxi21, xig of equal width Dx and let xi be the midpoint of the ith subinterval. If the rectangle with base fxi21, xig and height fsxid is rotated about the y-axis, then the result is a cylindrical shell with average radius xi, height fsxid, and thickness Dx. (See Figure 4.) So by Formula 1 its volume is Vi −s2xidf fsxidg Dx

x y

a b y=ƒ

xi– a | b | x xi-1 xi y=ƒ

x y

a b y=ƒ y

Therefore an approximation to the volume V of S is given by the sum of the volumes of these shells:

V < o n

i−1 Vi −o n

i−1 2xi fsx id Dx

This approximation appears to become better as n l `. But, from the definition of an inte­gral, we know that

lim n l ` o n

i−1 2xi fsxid Dx −y b a 2x fsxd dx

Thus the following formula appears plausible:

2 The volume of the solid in Figure 3, obtained by rotating about the y-axis the region under the curve y −fsxd from a to b, is

V −y b a 2x fsxd dx where 0 < a , b

The argument using cylindrical shells makes Formula 2 seem reasonable, but later we will be able to prove it (see Exercise 7.1.81). The best way to remember Formula 2 is to think of a typical shell, cut and flattened as in Figure 5, with radius x, circumference 2x, height fsxd, and thickness Dx or dx : V −y b a s2xd f fsxdg dx circumference | height | thickness

2πx Îx ƒ y

x x x ƒ FIGURE 4

FIGURE 5

This type of reasoning will be helpful in other situations, such as when we rotate regions about lines other than the y-axis.

EXAMPLE 1 Find the volume of the solid obtained by rotating about the y-axis the region bounded by y −2x 2 2 x 3 and y −0. SOLUTION From the sketch in Figure 6 we see that a typical shell has radius x, circumference 2x, and height fsxd −2x 2 2 x 3. So, by the shell method, the volume is

V −y 2 0 s2xd s2x 2 2 x 3d dx circumference | height | thickness −2 y | 0 s2x 3 2 x 4d dx −2f 1 | 2 | 2 x 4 2 1 | 5 x 5g0 | 2 −2(8 2 32 5 ) −16 5

It can be verified that the shell method gives the same answer as slicing. n

x y

NOTE Comparing the solution of Example 1 with the remarks at the beginning of this section, we see that the method of cylindrical shells is much easier than the washer method for this problem. We did not have to find the coordinates of the local maximum and we did not have to solve the equation of the curve for x in terms of y. However, in other examples the methods of the preceding section may be easier.

EXAMPLE 2 Find the volume of the solid obtained by rotating about the y-axis the region between y −x and y −x 2. SOLUTION The region and a typical shell are shown in Figure 8. We see that the shell has radius x, circumference 2x, and height x 2 x 2. So the volume is

V −y 1 0 s2xdsx 2 x 2d dx −2 y 1 0 sx 2 2 x 3d dx −2F x 3 3 2 x 4 4G 0 1 − 6  n

As the following example shows, the shell method works just as well if we rotate a region about the x-axis. We simply have to draw a diagram to identify the radius and height of a shell. y

x 2≈-˛ x x 2

FIGURE 6

FIGURE 7 Figure 7 shows a computer-generated picture of the solid whose volume we computed in Example 1.

0 x y y=x y=≈

x shell height=x-≈

FIGURE 8

EXAMPLE 3 Use cylindrical shells to find the volume of the solid obtained by rotating about the x-axis the region under the curve y −sx from 0 to 1. SOLUTION This problem was solved using disks in Example 6.2.2. To use shells we relabel the curve y −sx (in the figure in that example) as x −y 2 in Figure 9. For rotation about the x-axis we see that a typical shell has radius y, circumference 2y, and height 1 2 y 2. So the volume is V −y 1 0 s2yds1 2 y 2d dy −2 y 1 0 sy 2 y 3d dy −2F y 2 2 2 y 4 4G 0 1 − 2

In this problem the disk method was simpler. n

EXAMPLE 4 Find the volume of the solid obtained by rotating the region bounded by y −x 2 x 2 and y −0 about the line x −2. SOLUTION Figure 10 shows the region and a cylindrical shell formed by rotation about the line x −2. It has radius 2 2 x, circumference 2s2 2 xd, and height x 2 x 2.

0 y

x 1 | 1 | 2 | 3 | 4 x=2

x 2-x 0 y

x y=x-≈

The volume of the given solid is V −y 1 0 2s2 2 xdsx 2 x 2d dx

−2 y | 0 sx 3 2 3x 2 1 2xd dx | 1 −2F x 4 4 2 x 3 1 x 2G 0 1 − 2  n

■ Disks and Washers versus Cylindrical Shells When computing the volume of a solid of revolution, how do we know whether to use disks (or washers) or cylindrical shells? There are several considerations to take into account: Is the region more easily described by top and bottom boundary curves of the form y −fsxd, or by left and right boundaries x −tsyd? Which choice is easier to work with? Are the limits of integration easier to find for one variable versus the other? Does the region require two separate integrals when using x as the variable but only one integral in y? Are we able to evaluate the integral we set up with our choice of variable? If we decide that one variable is easier to work with than the other, then this dictates which method to use. Draw a sample rectangle in the region, corresponding to a crosssection of the solid. The thickness of the rectangle, either Dx or Dy, corresponds to the integration variable. If you imagine the rectangle revolving, it becomes either a disk (washer) or a shell. Sometimes either method works, as in the next example. 1 y

y shell radius=y shell height=1-¥

0 x x=1

1 x=¥ ¥

FIGURE 9

FIGURE 10

EXAMPLE 5 Figure 11 shows the region in the first quadrant bounded by the curves y −x 2 and y −2x. A solid is formed by rotating the region about the line x −21. Find the volume of the solid using (a) x as the variable of integration and (b) y as the variable of integration.

SOLUTION The solid is shown in Figure 12(a). (a) To find the volume using x as the variable of integration, we draw the sample rectangle vertically, as in Figure 12(b). Rotating the region about the line x −21 produces cylindrical shells, so the volume is V −y 2 0 2sx 1 1ds2x 2 x 2d dx −2 y 2 0 sx 2 1 2x 2 x 3d dx −2F x 3 3 1 x 2 2 x 4 4G 2

0 −16 3

(b) To find the volume using y as the variable of integration, we draw the sample rectangle horizontally as in Figure 12(c). Rotating the region about the line produces washer-shaped cross-sections, so the volume is

V −y 4 0 f(sy 1 1)2 2 ( 1 | 2y 1 1)2g dy − y | 4 0 (2sy 2 1 4 y 2) dy

−f 4 | 3 y 3y2 2 1 | 12 y 3g | 4 0 −16 3

_1 | 0 | 2 y=≈ y=2x x=_1

x x=œ„ y x=_1

x y

0 2 y=≈ y=2x x=_1

x Îx Îy x= y 1 2 y y

4 | 4 | 4

(a) | (b) | (c) _1 | _1 | 0 | 2

FIGURE 12  n y

_1 | 0 | 1 y=≈ y=2x x=_1

x 1

FIGURE 11

6.3 Exercises

1. Let S be the solid obtained by rotating the region shown in the figure about the y-axis. Explain why it is awkward to use the washer method to find the volume V of S. Sketch a typical approximating shell. What are its circumference and height? Use shells to find V.

0 x y

y=x(x-1)@ 2. Let S be the solid obtained by rotating the region shown in the figure about the y-axis. Sketch a typical cylindrical shell and find its circumference and height. Use shells to find the volume of S. Is this method preferable to using washers?

0 x y

œ„π y=sin{≈}

3–4 A solid is obtained by rotating the shaded region about the specified line. (a) Set up an integral using the method of cylindrical shells for the volume of the solid. (b) Evaluate the integral to find the volume of the solid. 3. About the y-axis 4. About the x-axis

x y

0 1

œ„„„ π/2 y=cos(≈)

x y

0 y=œ„x y=2-x 1

1 2

5–8 Set up, but do not evaluate, an integral for the volume of the solid obtained by rotating the region bounded by the given curves about the specified line. 5. y −ln x, y −0, x −2; about the y-axis

6. y −x 3, y −8, x −0; about the x-axis

7. y −sin21x, y −y2, x −0; about y −3

8. y −4x 2 x 2, y −x; about x −7

9–14 Use the method of cylindrical shells to find the volume generated by rotating the region bounded by the given curves about the y-axis. 9. y −sx , y −0, x −4 10. y −x 3, y −0, x −1, x −2

11. y −1yx, y −0, x −1, x −4 12. y −e2x 2, y −0, x −0, x −1 13. y −s5 1 x 2 , y −0, x −0, x −2

14. y −4x 2 x 2, y −x

15–20 Use the method of cylindrical shells to find the volume of the solid obtained by rotating the region bounded by the given curves about the x-axis. 15. xy −1, x −0, y −1, y −3 16. y −sx , x −0, y −2 17. y −x 3y2, y −8, x −0 18. x −23y 2 1 12y 2 9, x −0

19. x −1 1 sy 2 2d2, x −2

20. x 1 y −4, x −y2 2 4y 1 4 21–22 The region bounded by the given curves is rotated about the specified axis. Find the volume of the resulting solid using (a) x as the variable of integration and (b) y as the variable of integration. 21. y −x 2, y −8sx ; about the y-axis 22. y −x 3, y −4x 2; about the x-axis

23–24 A solid is obtained by rotating the shaded region about the specified axis. (a) Sketch the solid and a typical approximating cylindrical shell. (b) Use the method of cylindrical shells to set up an integral for the volume of the solid. (c) Evaluate the integral to find the volume. 23. About x −22 24. About y −21

x y

0 4 y=4x-≈

x y

0 y=œ„x

y=˛ (1, 1)

25–30 Use the method of cylindrical shells to find the volume generated by rotating the region bounded by the given curves about the specified axis. 25. y −x 3, y −8, x −0; about x −3

26. y −4 2 2x, y −0, x −0; about x −21 27. y −4x 2 x 2, y −3; about x −1 28. y −sx , x −2y ; about x −5 29. x −2y 2, y > 0, x −2; about y −2 30. x −2y 2, x −y2 1 1; about y −22

31–36 (a) Set up an integral for the volume of the solid obtained by rotating the region bounded by the given curve about the specified axis. (b) Use a calculator or computer to evaluate the integral correct to five decimal places. 31. y −xe2x, y −0, x −2; about the y-axis

32. y −tan x, y −0, x −y4; about x −y2

33. y −cos4x, y −2cos4x, 2y2 < x < y2; about x −

34. y −x, y −2xys1 1 x3d; about x −21 35. x −ssin y , 0 < y < , x −0; about y −4 36. x 2 2 y 2 −7, x −4; about y −5

37. Use the Midpoint Rule with n −5 to estimate the volume obtained by rotating about the y-axis the region under the curve y −s1 1 x 3 , 0 < x < 1. 38. If the region shown in the figure is rotated about the y-axis to form a solid, use the Midpoint Rule with n −5 to estimate the volume of the solid.

0 x y

2 4

2 | 4 | 6 | 8 | 10

39–42 Each integral represents the volume of a solid. Describe the solid. 39. y 3 0 2x 5 dx 40. y 3 1 2 y ln y dy

41. 2 y | 1 y 1 2 | 4 y 2 dy

42. y 1 0 2s2 2 xds3x 2 2xd dx

43–44 Use a graph to estimate the x-coordinates of the points of intersection of the given curves. Then use this information and a calculator or computer to estimate the volume of the solid obtained by rotating about the y-axis the region enclosed by these curves.

43. y −x 2 2 2x, y − x x 2 1 1

44. y −esin x, y −x 2 2 4x 1 5

45–46 Use a computer algebra system to find the exact volume of the solid obtained by rotating the region bounded by the given curves about the specified line. 45. y −sin2x, y −sin4x, 0 < x < ; about x −y2

46. y −x 3sin x, y −0, 0 < x < ; about x −21

47–52 A solid is obtained by rotating the shaded region about the specified line. (a) Set up an integral using any method to find the volume of the solid. (b) Evaluate the integral to find the volume of the solid. 47. About the y-axis 48. About the x-axis

x y

0 y=x/2 1 1+≈ y=

1 2 ”1, ’

x y

0 y=≈ y=2-≈

49. About the x-axis 50. About the y-axis

0 | π | x y y=œ„„„„ sin x

x y

0 y=4x-≈ y=x

51. About the line x −22 52. About the line y −3

0 x y

y=≈ y=˛

1 2 x y

0 2 x=2 x=3y-¥

53–59 The region bounded by the given curves is rotated about the specified axis. Find the volume of the resulting solid by any method. 53. y −2x 2 1 6x 2 8, y −0; about the y-axis 54. y −2x 2 1 6x 2 8, y −0; about the x-axis 55. y 2 2 x 2 −1, y −2; about the x-axis 56. y 2 2 x 2 −1, y −2; about the y-axis 57. x 2 1 sy 2 1d2 −1; about the y-axis

58. x −sy 2 3d2, x −4; about y −1

59. x −sy 2 1d2, x 2 y −1; about x −21

60. Let T be the triangular region with vertices s0, 0d, s1, 0d, and s1, 2d, and let V be the volume of the solid generated when T is rotated about the line x −a, where a . 1. Express a in terms of V.

61–63 Use cylindrical shells to find the volume of the solid. 61. A sphere of radius r
