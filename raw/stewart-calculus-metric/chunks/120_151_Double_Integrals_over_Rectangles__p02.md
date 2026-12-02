# 15.1 Double Integrals over Rectangles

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
