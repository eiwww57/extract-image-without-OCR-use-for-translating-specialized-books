# 4.7 Optimization Problems

(b) Show that the minimum and maximum points of every curve in the family lie on the parabola y −22x 2 1 1 (shown in red).

1  2

x y 39. Investigate the family of curves given by the equation f sxd −x 4 1 cx 2 1 x. Start by determining the transitional value of c at which the number of inflection points changes. Then graph several members of the family to see what shapes are possible. There is another transitional value of c at which the number of critical numbers changes. Try to discover it graphically. Then prove what you have discovered. 40. (a) Investigate the family of polynomials given by the equa­tion f sxd −2x 3 1 cx 2 1 2x For what values of c does the curve have maximum and minimum points? (b) Show that the minimum and maximum points of every curve in the family lie on the curve y −x 2 x 3. Illustrate by graphing this curve and several members of the family.

Optimization Problems

The methods we have learned in this chapter for finding extreme values have practical applications in many areas of life: A businessperson wants to minimize costs and maximize profits. A traveler wants to minimize transportation time. Fermat’s Principle in optics states that light follows the path that takes the least time. In this section we solve such problems as maximizing areas, volumes, and profits and minimizing distances, times, and costs. In solving such practical problems the greatest challenge is often to convert the word problem into a mathematical optimization problem by setting up the function that is to be maximized or minimized. Let’s recall the problem-solving principles discussed in the Principles of Problem Solving following Chapter 1 and adapt them to this situation:

Steps In Solving Optimization Problems 1. Understand the Problem The first step is to read the problem carefully until it is clearly understood. Ask yourself: What is the unknown? What are the given quantities? What are the given conditions? 2. Draw a Diagram In most problems it is useful to draw a diagram and identify the given and required quantities on the diagram. 3. Introduce Notation Assign a symbol to the quantity that is to be maximized or minimized (let’s call it Q for now). Also select symbols sa, b, c, . . . , x, yd for other unknown quantities and label the diagram with these symbols. It may help to use initials as suggestive symbols—for example, A for area, h for height, t for time. 4. Express Q in terms of some of the other symbols from Step 3. 5. If Q has been expressed as a function of more than one variable in Step 4, use the given information to find relationships (in the form of equations) among these variables. Then use these equations to eliminate all but one of the variables in the expression for Q. Thus Q will be expressed as a function of one variable x, say, Q −fsxd. Write the domain of this function in the given context. 6. Use the methods of Sections 4.1 and 4.3 to find the absolute maximum or minimum value of f. In particular, if the domain of f is a closed interval, then the Closed Interval Method in Section 4.1 can be used. 4.7

PS

EXAMPLE 1 A farmer has 1200 m of fencing and wants to fence off a rectangular field that borders a straight river. He needs no fence along the river. What are the dimensions of the field that has the largest area?

SOLUTION In order to get a feeling for what is happening in this problem, let’s experiment with some specific cases. Figure 1 (not to scale) shows three possible ways of laying out the 1200 m of fencing.

Area=100 · 1000=100,000 m@ 400 m 400 m

400 m

Area=400 · 400=160,000 m@ 500 m 200 m

500 m

Area=500 · 200=100,000 m@ 100 m 1000 m 100 m

We see that when we try shallow, wide fields or deep, narrow fields, we get relatively small areas. It seems plausible that there is some intermediate configuration that produces the largest area. Figure 2 illustrates the general case. We wish to maximize the area A of the rectangle. Let x and y be the depth and width of the rectangle (in meters). Then we express A in terms of x and y: A −xy We want to express A as a function of just one variable, so we eliminate y by expressing it in terms of x. To do this we use the given information that the total length of the fencing is1200 m. Thus

2x 1 y −1200 From this equation we have y −1200 2 2x, which gives A −xy −xs1200 2 2xd −1200x 2 2x 2 Note that the largest x can be is 600 (this uses all the fence for the depth and none for the width) and x can’t be negative, so the function that we wish to maximize is Asxd −1200x 2 2x 2 0 < x < 600 The derivative is A9sxd −1200 2 4x, so to find the critical numbers we solve the equation

1200 2 4x −0 which gives x −300. The maximum value of A must occur either at this critical number or at an endpoint of the interval. Since As0d −0, As300d −180,000, and As600d −0, the Closed Interval Method gives the maximum value as As300d −180,000. [Alternatively, we could have observed that A0sxd −24 , 0 for all x, so A is always concave downward and the local maximum at x −300 must be an absolute maximum.] The corresponding y-value is y −1200 2 2s300d −600, so the rectangular field should be 300 m deep and 600 m wide.  n PS Understand the problem PS Analogy: Try special cases PS Draw diagrams

FIGURE 1

FIGURE 2 x | A | x y PS Introduce notation

EXAMPLE 2 A cylindrical can is to be made to hold 1 L of oil. Find the dimensions that will minimize the cost of the metal to manufacture the can.

SOLUTION Draw a diagram as in Figure 3, where r is the radius and h the height (both in centimeters). In order to minimize the cost of the metal, we minimize the total surface area of the cylinder (top, bottom, and sides). From Figure 4 we see that the sides are made from a rectangular sheet with dimensions 2r and h. So the surface area is

A −2r 2 1 2rh

We would like to express A in terms of one variable, r. To eliminate h we use the fact that the volume is given as 1 L, which is equivalent to 1000 cm3. Thus

r 2h −1000

which gives h −1000ysr 2d. Substitution of this into the expression for A gives A −2r 2 1 2rS 1000 r 2D −2r 2 1 2000 r

We know that r must be positive, and there are no limitations on how large r can be. Therefore the function that we want to minimize is

Asrd −2r 2 1 2000 r r . 0

To find the critical numbers, we differentiate:

A9srd −4r 2 2000 r 2 −4sr 3 2 500d r 2

Then A9srd −0 when r 3 −500, so the only critical number is r −s 3 500y . Since the domain of A is s0, `d, we can’t use the argument of Example 1 concerning endpoints. But we can observe that A9srd , 0 for r , s 3 500y and A9srd . 0 for r . s 3 500y , so A is decreasing for all r to the left of the critical number and increasing for all r to the right. Thus r −s 3 500y must give rise to an absolute minimum. [Alternatively, we could argue that Asrd l ` as r l 01 and Asrd l ` as r l `, so there must be a minimum value of Asrd, which must occur at the critical number. See Figure 5.] The value of h corresponding to r −s 3 500y is

h −1000 r 2 − 1000 s500yd2y3 −2Î 3 500 −2r

Thus, to minimize the cost of the can, the radius should be s 3 500y cm and the height should be equal to twice the radius, namely, the diameter. n

NOTE 1 The argument used in Example 2 to justify the absolute minimum is a variant of the First Derivative Test (which applies only to local maximum or minimum values) and is stated here for future reference. r h

FIGURE 3

r

Area 2{πr@} Area (2πr)h 2πr

h

FIGURE 4

r y

0 10 1000 y=A(r)

FIGURE 5

In the Applied Project following this section we investigate the most economical shape for a can by taking into account other manufacturing costs.

First Derivative Test for Absolute Extreme Values Suppose that c is a critical number of a continuous function f defined on an interval. (a) If f9sxd . 0 for all x , c and f9sxd , 0 for all x . c, then fscd is the absolute maximum value of f. (b) If f9sxd , 0 for all x , c and f9sxd . 0 for all x . c, then fscd is the absolute minimum value of f.

NOTE 2 An alternative method for solving optimization problems is to use implicit differentiation. Let’s look at Example 2 again to illustrate the method. We work with the same equations A −2r 2 1 2rh r 2h −1000

but instead of eliminating h, we differentiate both equations implicitly with respect to r (treating both A and h as functions of r):

A9 −4r 1 2rh9 1 2h r 2h9 1 2rh −0

The minimum occurs at a critical number, so we set A9 −0, simplify, and arrive at the equations 2r 1 rh9 1 h −0 rh9 1 2h −0

and subtraction gives 2r 2 h −0, or h −2r.

EXAMPLE 3 Find the point on the parabola y 2 −2x that is closest to the point s1, 4d. SOLUTION The distance between the point s1, 4d and the point sx, yd is

d −ssx 2 1d2 1 sy 2 4d2

(See Figure 6.) But if sx, yd lies on the parabola, then x −1 2 y 2, so the expression for d becomes d −s( 1 | 2 y 2 2 1) | 2 1 sy 2 4d2 (Alternatively, we could have substituted y −s2x to get d in terms of x alone.) Instead of minimizing d, we minimize its square:

d 2 −fsyd −(1 2 y 2 2 1) 2 1 sy 2 4d2

(You should convince yourself that the minimum of d occurs at the same point as the minimum of d 2, but d 2 is easier to work with.) Note that there is no restriction on y, so the domain is all real numbers. Differentiating, we obtain

f9syd −2(1 2 y 2 2 1)y 1 2sy 2 4d −y 3 2 8

so f9syd −0 when y −2. Observe that f9syd , 0 when y , 2 and f9syd . 0 when y . 2, so by the First Derivative Test for Absolute Extreme Values, the absolute minimum occurs when y −2. (Or we could simply say that because of the geometric nature of the problem, it’s obvious that there is a closest point but not a farthest point.) The corresponding value of x is x −1 2 y 2 −2. Thus the point on y 2 −2x closest to s1, 4d is s2, 2d. [The distance between the points is d −sfs2d −s5 .] n x y

0 1 1 2 | 3 | 4 ¥=2x (1, 4)

(x, y)

FIGURE 6

EXAMPLE 4 A woman launches her boat from point A on a bank of a straight river, 3 km wide, and wants to reach point B, 8 km downstream on the opposite bank, as quickly as possible (see Figure 7). She could row her boat directly across the river to point C and then run to B, or she could row directly to B, or she could row to some point D between C and B and then run to B. If she can row 6 kmyh and run 8 kmyh, where should she land to reach B as soon as possible? (We assume that the speed of the water is negligible compared with the speed at which the woman rows.)

SOLUTION If we let x be the distance from C to D, then the running distance is |DB| −8 2 x and the Pythagorean Theorem gives the rowing distance as |AD| −sx 2 1 9 . We use the equation time −distance rate Then the rowing time is sx 2 1 9 y6 and the running time is s8 2 xdy8, so the total time T as a function of x is Tsxd −sx 2 1 9 6 1 8 2 x 8 The domain of this function T is f0, 8g. Notice that if x −0, she rows to C and if x −8, she rows directly to B. The derivative of T is

T9sxd − x 6 sx 2 1 9 2 1 8

Thus, using the fact that x > 0, we have

T9sxd −0 &? x 6 sx 2 1 9 −1 8 &? 4x −3sx 2 1 9

&? 16x 2 −9sx 2 1 9d &? 7x 2 −81 &? x − 9 s7 The only critical number is x −9ys7 . To see whether the minimum occurs at this critical number or at an endpoint of the domain f0, 8g, we follow the Closed Interval Method by evaluating T at all three points: Ts0d −1.5 TS 9 s7 D −1 1 s7 8 < 1.33 Ts8d −s73 6 < 1.42

Since the smallest of these values of T occurs when x −9ys7 , the absolute minimum value of T must occur there. Figure 8 illustrates this calculation by showing the graph of T. Thus the woman should land the boat at a point 9ys7 km (<3.4 km) downstream from her starting point. n

EXAMPLE 5 Find the area of the largest rectangle that can be inscribed in a semicircle of radius r. SOLUTION 1 Let’s take the semicircle to be the upper half of the circle x 2 1 y 2 −r 2 with center the origin. Then the word inscribed means that the rectangle has two vertices on the semicircle and two vertices on the x-axis as shown in Figure 9. Let sx, yd be the vertex that lies in the first quadrant. Then the rectangle has sides of lengths 2x and y, so its area is A −2xy 8 km C

D

B A 3 km

x

FIGURE 7

x T

0 1

2 | 4 | 6 y=T(x)

FIGURE 8

x y

0 2x (x, y) y _r r

FIGURE 9

To eliminate y we use the fact that sx, yd lies on the circle x 2 1 y 2 −r 2 and so y −sr 2 2 x 2 . Thus A −2xsr 2 2 x 2 The domain of this function is 0 < x < r. Its derivative is

A9 −2sr 2 2 x 2 2 2x 2 sr 2 2 x 2 −2sr 2 2 2x 2d sr 2 2 x 2 which is 0 when 2x 2 −r 2, that is, x −rys2 (since x > 0). This value of x gives a maximum value of A since As0d −0 and Asrd −0. Therefore the area of the largest inscribed rectangle is AS r s2 D −2 r s2 Îr 2 2 r 2 2 −r 2

SOLUTION 2 A simpler solution is possible if we think of using an angle as a variable. Let be the angle shown in Figure 10. Then the area of the rectangle is

As d −s2r cos dsr sin d −r 2s2 sin cos d −r 2 sin 2 We know that sin 2 has a maximum value of 1 and it occurs when 2 −y2. So As d has a maximum value of r 2 and it occurs when −y4. Notice that this trigonometric solution doesn’t involve differentiation. In fact, we didn’t need to use calculus at all. n

■Applications to Business and Economics In Section 3.7 we introduced the idea of marginal cost. Recall that if Csxd, the cost function, is the cost of producing x units of a certain product, then the marginal cost is the rate of change of C with respect to x. In other words, the marginal cost function is the derivative, C9sxd, of the cost function. Now let’s consider marketing. Let psxd be the price per unit that the company can charge if it sells x units. Then p is called the demand function (or price function) and we would expect it to be a decreasing function of x. (More units sold corresponds to a lower price.) If x units are sold and the price per unit is psxd, then the total revenue is Rsxd −quantity 3 price −xpsxd and R is called the revenue function. The derivative R9 of the revenue function is called the marginal revenue function and it is the rate of change of revenue with respect to the num­ber of units sold. If x units are sold, then the total profit is Psxd −Rsxd 2 Csxd and P is called the profit function. The marginal profit function is P9, the derivative of the profit function. In Exercises 65 – 69 you are asked to use the marginal cost, revenue, and profit functions to minimize costs and maximize revenues and profits.

EXAMPLE 6 A store has been selling 200 TV monitors a week at $350 each. A market survey indicates that for each $10 rebate offered to buyers, the number of monitors sold will increase by 20 a week. Find the demand function and the revenue function. How large a rebate should the store offer to maximize revenue?

SOLUTION If x is the number of monitors sold per week, then the weekly increase in sales is x 2 200. For each increase of 20 units sold, the price is decreased by $10. So r

¨ r cos ¨ r sin ¨

FIGURE 10

for each additional unit sold, the decrease in price will be 1 20 3 10 and the demand function is psxd −350 2 10 | 20sx 2 200d −450 2 1 | 2 x The revenue function is Rsxd −xpsxd −450x 2 1 2 x 2 Since R9sxd −450 2 x, we see that R9sxd −0 when x −450. This value of x gives an absolute maximum by the First Derivative Test (or simply by observing that the graph of R is a parabola that opens downward). The corresponding price is ps450d −450 2 1 2s450d −225 and the rebate is 350 2 225 −125. Therefore, to maximize revenue, the store should offer a rebate of $125. n

4.7 Exercises

1. Consider the following problem: find two numbers whose sum is 23 and whose product is a maximum. (a) Make a table of values, like the one below, so that the sum of the numbers in the first two columns is always 23. On the basis of the evidence in your table, estimate the answer to the problem. (b) Use calculus to solve the problem and compare with your answer to part (a).

First number | Second number | Product

1 2 3 ... 22 21 20 ... 22 42 60 ...

2. Find two numbers whose difference is 100 and whose product is a minimum. 3. Find two positive numbers whose product is 100 and whose sum is a minimum. 4. The sum of two positive numbers is 16. What is the smallest possible value of the sum of their squares? 5. What is the maximum vertical distance between the line y −x 1 2 and the parabola y −x 2 for 21 < x < 2? 6. What is the minimum vertical distance between the parabolas y −x 2 1 1 and y −x 2 x 2 ? 7. Find the dimensions of a rectangle with perimeter 100 m whose area is as large as possible. 8. Find the dimensions of a rectangle with area 1000 m2 whose perimeter is as small as possible. 9. A model used for the yield Y of an agricultural crop as a function of the nitrogen level N in the soil (measured in appropriate units) is

Y − kN 1 1 N 2

where k is a positive constant. What nitrogen level gives the best yield?

10. The rate sin mg carbonym3yhd at which photosynthesis takes place for a species of phytoplankton is modeled by the function

P − 100I I 2 1 I 1 4

where I is the light intensity (measured in thousands of footcandles). For what light intensity is P a maximum?

11. Consider the following problem: a farmer with 300 m of fencing wants to enclose a rectangular area and then divide it into four pens with fencing parallel to one side of the rectangle. What is the largest possible total area of the four pens? (a) Draw several diagrams illustrating the situation, some with shallow, wide pens and some with deep, narrow pens. Find the total areas of these configurations. Does it appear that there is a maximum area? If so, estimate it. (b) Draw a diagram illustrating the general situation. Introduce notation and label the diagram with your symbols. (c) Write an expression for the total area. (d) Use the given information to write an equation that relates the variables. (e) Use part (d) to write the total area as a function of one variable. (f ) Finish solving the problem and compare the answer with your estimate in part (a).

12. Consider the following problem: a box with an open top is to be constructed from a square piece of cardboard, 3 m wide, by

19. If 1200 cm2 of material is available to make a box with a square base and an open top, find the largest possible volume of the box. 20. A box with an open top is to be constructed from a 2 m by 1 m rectangular piece of cardboard by cutting out squares or rectangles from each of the four corners, as shown in the figure, and bending up the sides. One of the longer sides of the box is to have a double layer of cardboard, which is obtained by folding the side twice. Find the largest volume that such a box can have. x 2x

x x

21. A rectangular storage container without a lid is to have a volume of 10 m3. The length of its base is twice the width. Material for the base costs $10 per square meter. Material for the sides costs $6 per square meter. Find the cost of materials for the least expensive such container. 22. Rework Exercise 21 assuming the container has a lid that is made from the same material as the sides. 23. A package to be mailed using the US postal service may not measure more than 274 cm in length plus girth. (Length is the longest dimension and girth is the largest distance around the package, perpendicular to the length.) Find the dimensions of the rectangular box with square base of greatest volume that may be mailed.

length length girth girth

24. Refer to Exercise 23. Find the dimensions of the cylindrical mailing tube of greatest volume that may be mailed using the US postal service.

25. Find the point on the line y −2x 1 3 that is closest to the origin. 26. Find the point on the curve y −sx that is closest to the point s3, 0d. 27. Find the points on the ellipse 4x 2 1 y 2 −4 that are farthest away from the point s1, 0d. cutting out a square from each of the four corners and bending up the sides. Find the largest volume that such a box can have. (a) Draw several diagrams to illustrate the situation, some short boxes with large bases and some tall boxes with small bases. Find the volumes of several such boxes. Does it appear that there is a maximum volume? If so, estimate it. (b) Draw a diagram illustrating the general situation. Introduce notation and label the diagram with your symbols. (c) Write an expression for the volume. (d) Use the given information to write an equation that relates the variables. (e) Use part (d) to write the volume as a function of one variable. (f ) Finish solving the problem and compare the answer with your estimate in part (a). 13. A farmer wants to fence in an area of 15,000 m2 in a rectangular field and then divide it in half with a fence parallel to one of the sides of the rectangle. How can he do this so as to minimize the cost of the fence? 14. A farmer has 400 m of fencing for enclosing a trapezoidal field along a river as shown. One of the parallel sides is three times longer than the other. No fencing is needed along the river. Find the largest area the farmer can enclose.

3x

x

15. A farmer wants to fence in a rectangular plot of land adjacent to the north wall of his barn. No fencing is needed along the barn, and the fencing along the west side of the plot is shared with a neighbor who will split the cost of that portion of the fence. If the fencing costs $30 per linear meter to install and the farmer is not willing to spend more than $1800, find the dimensions for the plot that would enclose the most area. 16. If the farmer in Exercise 15 wants to enclose 750 square meters of land, what dimensions will minimize the cost of the fence? 17. (a) Show that of all the rectangles with a given area, the one with smallest perimeter is a square. (b) Show that of all the rectangles with a given perimeter, the one with greatest area is a square. 18. A box with a square base and open top must have a volume of 32,000 cm3. Find the dimensions of the box that minimize the amount of material used.

28. Find, correct to two decimal places, the coordinates of the point on the curve y −sin x that is closest to the point s4, 2d. 29. Find the dimensions of the rectangle of largest area that can be inscribed in a circle of radius r. 30. Find the area of the largest rectangle that can be inscribed in the ellipse x 2ya2 1 y 2yb 2 −1. 31. Find the dimensions of the rectangle of largest area that can be inscribed in an equilateral triangle of side L if one side of the rectangle lies on the base of the triangle. 32. Find the area of the largest trapezoid that can be inscribed in a circle of radius 1 and whose base is a diameter of the circle. 33. Find the dimensions of the isosceles triangle of largest area that can be inscribed in a circle of radius r. 34. If the two equal sides of an isosceles triangle have length a, find the length of the third side that maximizes the area of the triangle. 35. If one side of a triangle has length a and another has length 2a, show that the largest possible area of the triangle is a 2. 36. A rectangle has its base on the x-axis and its upper two vertices on the parabola y −4 2 x 2. What is the largest possible area of the rectangle? 37. A right circular cylinder is inscribed in a sphere of radius r. Find the largest possible volume of such a cylinder. 38. A right circular cylinder is inscribed in a cone with height h and base radius r. Find the largest possible volume of such a cylinder. 39. A right circular cylinder is inscribed in a sphere of radius r. Find the largest possible surface area of such a cylinder. 40. A Norman window has the shape of a rectangle surmounted by a semicircle. (Thus the diameter of the semicircle is equal to the width of the rectangle. See Exercise 1.1.72.) If the perimeter of the window is 10 m, find the di am

41. The top and bottom margins of a poster are each 6 cm and the side margins are each 4 cm. If the area of printed material ; on the poster is fixed at 384 cm2, find the dimensions of the poster with the smallest area.

4 6

4

6

42. A poster is to have an area of 900 cm2 with 2.5 cm margins at the bottom and sides and a 5 cm margin at the top. What dimensions will give the largest printed area? 43. A piece of wire 10 m long is cut into two pieces. One piece is bent into a square and the other is bent into an equilateral triangle. How should the wire be cut so that the total area enclosed is (a) a maximum? (b) A minimum? 44. Answer Exercise 43 if one piece is bent into a square and the other into a circle. 45. If you are offered one slice from a round pizza (in other words, a sector of a circle) and the slice must have a perimeter of 60 cm, what diameter pizza will reward you with the largest slice? 46. A fence 2 m tall runs parallel to a tall building at a distance of 1 m from the building. What is the length of the shortest ladder that will reach from the ground over the fence to the wall of the building?

P P

47. A cone-shaped drinking cup is made from a circular piece of paper of radius R by cutting out a sector and joining the edges CA and CB. Find the maximum capacity of such a cup.

A R

C B

in cell construction. (a) Calculate dSyd . (b) What angle should the bees prefer? (c) Determine the minimum surface area of the cell in terms of s and h. Note: Actual measurements of the angle in beehives have been made, and the measures of these angles seldom differ from the calculated value by more than 28.

s ¨ apex

open end h

54. A boat leaves a dock at 2:00 pm and travels due south at a speed of 20 kmyh. Another boat has been heading due east at 15 kmyh and reaches the same dock at 3:00 pm. At what time were the two boats closest together? 55. Solve the problem in Example 4 if the river is 5 km wide and point B is only 5 km downstream from A. 56. A woman at a point A on the shore of a circular lake with radius 3 km wants to arrive at the point C diametrically opposite A on the other side of the lake in the shortest possible time (see the figure). She can walk at the rate of 6 kmyh and row a boat at 3 kmyh. How should she proceed?

¨ B

3 3

57. An oil refinery is located on the north bank of a straight river that is 2 km wide. A pipeline is to be constructed from the refinery to storage tanks located on the south bank of the river 6 km east of the refinery. The cost of laying pipe is $400,000ykm over land to a point P on the north bank and $800,000ykm under the river to the tanks. To minimize the cost of the pipeline, where should P be located? 58. Suppose the refinery in Exercise 57 is located 1 km north of the river. Where should P be located? 59. The illumination of an object by a light source is directly proportional to the strength of the source and inversely proportional to the square of the distance from the source. If 48. A cone-shaped paper drinking cup is to be made to hold 27 cm3 of water. Find the height and radius of the cup that will use the smallest amount of paper. 49. A cone with height h is inscribed in a larger cone with height H so that its vertex is at the center of the base of the larger cone. Show that the inner cone has maximum volume when h −1 3 H. 50. An object with weight W is dragged along a horizontal plane by a force acting along a rope attached to the object. If the rope makes an angle with a plane, then the magnitude of the force is

F − W sin 1 cos

where is a constant called the coefficient of friction. For what value of is F smallest? 51. If a resistor of R ohms is connected across a battery of E volts with internal resistance r ohms, then the power (in watts) in the external resistor is

P − E 2R sR 1 rd2

If E and r are fixed but R varies, what is the maximum value of the power? 52. For a fish swimming at a speed v relative to the water, the energy expenditure per unit time is proportional to v 3. It is believed that migrating fish try to minimize the total energy required to swim a fixed distance. If the fish are swimming against a current u su , vd, then the time required to swim a distance L is Lysv 2 ud and the total energy E required to swim the distance is given by

Esvd −av 3 L v 2 u

where a is the proportionality constant. (a) Determine the value of v that minimizes E. (b) Sketch the graph of E. Note: This result has been verified experimentally; migrating fish swim against a current at a speed 50% greater than the current speed. 53. In a beehive, each cell is a regular hexagonal prism, open at one end; the other end is capped by three congruent rhombi forming a trihedral angle at the apex, as in the figure. Let be the angle at which each rhombus meets the altitude, s the side length of the hexagon, and h the length of the longer base of the trapezoids on the sides of the cell. It can be shown that if s and h are held fixed, then the volume of the cell is constant (independent of ), and for a given value of the surface area S of the cell is S −6sh 2 3 | 2s2 cot 1 3 | 2s3 | s 2 csc It is believed that bees form their cells in such a way as to minimize surface area, thus using the least amount of wax

two light sources, one three times as strong as the other, are placed 4 m apart, where should an object be placed on the line between the sources so as to receive the least illumination? 60. Find an equation of the line through the point s3, 5d that cuts off the least area from the first quadrant.

61. Let a and b be positive numbers. Find the length of the shortest line segment that is cut off by the first quadrant and passes through the point sa, bd. 62. At which points on the curve y −1 1 40x 3 2 3x 5 does the tangent line have the largest slope?

63. What is the shortest possible length of the line segment that is cut off by the first quadrant and is tangent to the curve y −3yx at some point? 64. What is the smallest possible area of the triangle that is cut off by the first quadrant and whose hypotenuse is tangent to the parabola y −4 2 x 2 at some point? 65. (a) If Csxd is the cost of producing x units of a commodity, then the average cost per unit is csxd −Csxdyx. Show that if the average cost is a minimum, then the marginal cost equals the average cost. (b) If Csxd −16,000 1 200x 1 4x 3y2, in dollars, find (i) the cost, average cost, and marginal cost at a production level of 1000 units; (ii) the production level that will minimize the average cost; and (iii) the minimum average cost. 66. (a) Show that if the profit Psxd is a maximum, then the marginal revenue equals the marginal cost. (b) If Csxd −16,000 1 500x 2 1.6x 2 1 0.004x 3 is the cost function and psxd −1700 2 7x is the demand function, find the production level that will maximize profit.

67. A baseball team plays in a stadium that seats 55,000 spectators. With ticket prices at $10, the average attendance had been 27,000. When ticket prices were lowered to $8, the average attendance rose to 33,000. (a) Find the demand function, assuming that it is linear. (b) How should ticket prices be set to maximize revenue?

68. During the summer months Terry makes and sells necklaces on the beach. Last summer she sold the necklaces for $10 each and her sales averaged 20 per day. When she increased the price by $1, she found that the average decreased by two sales per day. (a) Find the demand function, assuming that it is linear. (b) If the material for each necklace costs $6, what selling price should Terry set to maximize her profit?

69. A retailer has been selling 1200 tablet computers a week at $350 each. The marketing department estimates that an additional 80 tablets will sell each week for every $10 that the price is lowered. (a) Find the demand function. (b) What should the price be set at in order to maximize revenue? (c) If the retailer’s weekly cost function is Csxd −35,000 1 120x what price should it choose in order to maximize its profit? 70. A company operates 16 oil wells in a designated area. Each pump, on average, extracts 240 barrels of oil daily. The company can add more wells but every added well reduces the average daily ouput of each of the wells by 8 barrels. How many wells should the company add in order to maximize daily production? 71. Show that of all the isosceles triangles with a given perime­ter, the one with the greatest area is equilateral. 72. Consider the situation in Exercise 57 if the cost of laying pipe under the river is considerably higher than the cost of laying pipe over land ($400,000ykm). You may suspect that in some instances, the minimum distance possible under the river should be used, and P should be located 6 km from the refinery, directly across from the storage tanks. Show that this is never the case, no matter what the “under river” cost is. 73. Consider the tangent line to the ellipse x 2 a 2 1 y2 b2 −1 at a point s p, qd in the first quadrant. (a) Show that the tangent line has x-intercept a2yp and y-intercept b2yq. (b) Show that the portion of the tangent line cut off by the coordinate axes has minimum length a 1 b. (c) Show that the triangle formed by the tangent line and the coordinate axes has minimum area ab. 74. The frame for a kite is to be made from six pieces of wood. The four exterior pieces have been cut with the lengths indicated in the figure. To maximize the area of the kite, how long should the diagonal pieces be?

a a b

b

75. A point P needs to be located somewhere on the line AD so that the total length L of cables linking P to the points A, B, and C is minimized (see the figure). Express L as a function of x −| AP| and use the graphs of L and dLydx to estimate the minimum value of L.

B C P A

2 m 3 m D 5 m ;

79. The upper right-hand corner of a piece of paper, 30 centimeters by 20 centimeters , as in the figure, is folded over to the bottom edge. How would you fold the paper so as to minimize the length of the fold? In other words, how would you choose x to minimize y?

x y 20 30

80. A steel pipe is being carried down a hallway that is 3 m wide. At the end of the hall there is a right-angled turn into a narrower hallway, 2 m wide. What is the length of the longest pipe that can be carried horizontally around the corner?

2

¨

3

81. An observer stands at a point P, one unit away from a track. Two runners start at the point S in the figure and run along the track. One runner runs three times as fast as the other. Find the maximum value of the observer’s angle of sight between the runners.

S 1 P

¨

82. A rain gutter is to be constructed from a metal sheet of width 30 cm by bending up one-third of the sheet on each side through an angle . How should be chosen so that the gutter will carry the maximum amount of water?

10 cm | 10 cm | 10 cm ¨ ¨ 76. The graph shows the fuel consumption c of a car (measured in liters per hour) as a function of the speed v of the car. At very low speeds the engine runs inefficiently, so initially c decreases as the speed increases. But at high speeds the fuel consumption increases. You can see that csvd is minimized for this car when v < 48 kmyh. However, for fuel efficiency, what must be minimized is not the consumption in gallons per hour but rather the fuel consumption in liters per kilometer. Let’s call this consumption G. Using the graph, estimate the speed at which G has its minimum value.

√ c

0 40 | 80 | 120

77. Let v1 be the velocity of light in air and v2 the velocity of light in water. According to Fermat’s Principle, a ray of light will travel from a point A in the air to a point B in the water by a path ACB that minimizes the time taken. Show that

sin 1 sin 2 −v1 v2

where 1 (the angle of incidence) and 2 (the angle of refraction) are as shown. This equation is known as Snell’s Law.

C A

B ¨¡

¨™

78. Two vertical poles PQ and ST are secured by a rope PRS going from the top of the first pole to a point R on the ground between the poles and then to the top of the second pole as in the figure. Show that the shortest length of such a rope occurs when 1 − 2.

Q | R | T P S

¨¡ ¨™

83. Where should the point P be chosen on the line segment AB so as to maximize the angle ?

5 2

A B

P ¨ 3

84. A painting in an art gallery has height h and is hung so that its lower edge is a distance d above the eye of an observer (as in the figure). How far from the wall should the observer stand to get the best view? (In other words, where should the observer stand so as to maximize the angle subtended at his eye by the painting?)

¨ h

d

85. Find the maximum area of a rectangle that can be circum­ scribed about a given rectangle with length L and width W. [Hint: Express the area as a function of an angle .]

L W

86. The blood vascular system consists of blood vessels (arteries, arterioles, capillaries, and veins) that convey blood from the heart to the organs and back to the heart. This system should work so as to minimize the energy expended by the heart in pumping the blood. In particular, this energy is reduced when the resistance of the blood is lowered. One of Poiseuille’s Laws gives the resistance R of the blood as

R −C L r 4

where L is the length of the blood vessel, r is the radius, and C is a positive constant determined by the viscosity of the blood. (Poiseuille established this law experimentally, but it also follows from Equation 8.4.2.) The figure shows a main blood vessel with radius r1 branching at an angle into a smaller vessel with radius r2.

b

A B r¡ r™

¨ C

a vascular branching

(a) Use Poiseuille’s Law to show that the total resistance of the blood along the path ABC is R −CS a 2 b cot r1 4 1 b csc r2 4 D where a and b are the distances shown in the figure. (b) Prove that this resistance is minimized when

cos −r 4 2 r 4 1

(c) Find the optimal branching angle (correct to the nearest degree) when the radius of the smaller blood vessel is two-thirds the radius of the larger vessel. 87. Ornithologists have determined that some species of birds tend to avoid flights over large bodies of water during daylight hours. It is believed that more energy is required to fly over water than over land because air generally rises over land and falls over water during the day. A bird with these tendencies is released from an island that is 5 km from the nearest point B on a straight shoreline, flies to a point C on the shoreline, and then flies along the shoreline to its nesting area D. Assume that the bird instinctively chooses a path that will minimize its energy expenditure. Points B and D are 13 km apart. (a) In general, if it takes 1.4 times as much energy to fly over water as it does over land, to what point C should the bird fly in order to minimize the total energy expended in returning to its nesting area? (b) Let W and L denote the energy (in joules) per kilometer flown over water and land, respectively. What would a large value of the ratio WyL mean in terms of the bird’s flight? What would a small value mean? Determine the ratio WyL corresponding to the minimum expenditure of energy. (c) What should the value of WyL be in order for the bird to fly directly to its nesting area D? What should the value of WyL be for the bird to fly to B and then along the shore to D? (d) If the ornithologists observe that birds of a certain species reach the shore at a point 4 km from B, how many times

APPLIED PROJECT The Shape of a Can

directly proportional to the strength of the source and inversely proportional to the square of the distance from the source. (a) Find an expression for the intensity Isxd at the point P. (b) If d −5 m, use graphs of Isxd and I9sxd to show that the intensity is minimized when x −5 m, that is, when P is at the midpoint of ,. (c) If d −10 m, show that the intensity (perhaps surpris­ ingly) is not minimized at the midpoint. (d) Somewhere between d −5 m and d −10 m there is a transitional value of d at which the point of minimal illumination abruptly changes. Estimate this value of d by graphical methods. Then find the exact value of d.

P

d

10 m x r

13 km B C island

5 km

nest D

88. Two light sources of identical strength are placed 10 m apart. An object is to be placed at a point P on a line ,, paral­lel to the line joining the light sources and at a distance d meters from it (see the figure). We want to locate P on , so that the intensity of illumination is minimized. We need to use the fact that the intensity of illumination for a single source is ;

In this project we investigate the most economical shape for a can. We first interpret this to mean that the volume V of a cylindrical can is given and we need to find the height h and radius r that minimize the cost of the metal to construct the can (see the figure). If we disregard any waste metal in the manufacturing process, then the problem is to minimize the surface area of the cylinder. We solved this problem in Example 4.7.2 and we found that h −2r ; that is, the height should be the same as the diameter. But if you go to your cupboard or your supermarket with a ruler, you will discover that the height is usually greater than the diameter and the ratio hyr varies from 2 up to about 3.8. Let’s see if we can explain this phenomenon. 1. The material for the cans is cut from sheets of metal. The cylindrical sides are formed by bending rectangles; these rectangles are cut from the sheet with little or no waste. But if the top and bottom discs are cut from squares of side 2r (as in the figure), this leaves considerable waste metal, which may be recycled but has little or no value to the can makers. If this is the case, show that the amount of metal used is minimized when

h r −8 < 2.55

2. A more efficient packing of the discs is obtained by dividing the metal sheet into hexagons and cutting the circular lids and bases from the hexagons (see the figure). Show that if this strategy is adopted, then

h r −4s3 < 2.21

3. The values of hyr that we found in Problems 1 and 2 are a little closer to the ones that actually occur on supermarket shelves, but they still don’t account for everything. If we look more closely at some real cans, we see that the lid and the base are formed from discs with radius larger than r that are bent over the ends of the can. If we allow for this we would increase hyr. More significantly, in addition to the cost of the metal we need to incorporate the manufacturing of the can into the cost. Let’s assume that most of the Discs cut from squares r h

Discs cut from hexagons APPLIED PROJECT THE SHAPE OF A CAN

(continued )

expense is incurred in joining the sides to the rims of the cans. If we cut the discs from hexagons as in Problem 2, then the total cost is proportional to 4s3 r 2 1 2rh 1 ks4r 1 hd  where k is the reciprocal of the length that can be joined for the cost of one unit area of metal. Show that this expression is minimized when s 3 V k −Î 3 h r 2 2 hyr hyr 2 4s3 4. Plot s 3 V yk as a function of x −hyr and use your graph to argue that when a can is large or joining is cheap, we should make hyr approximately 2.21 (as in Problem 2). But when the can is small or joining is costly, hyr should be substantially larger. 5. Our analysis shows that large cans should be almost square but small cans should be tall and thin. Take a look at the relative shapes of the cans in a supermarket. Is our conclusion usually true in practice? Are there exceptions? Can you suggest reasons why small cans are not always tall and thin? ;

Small birds like finches alternate between flapping their wings and keeping them folded while gliding (see Figure 1). In this project we analyze this phenomenon and try to determine how frequently a bird should flap its wings. Some of the principles are the same as for fixed-wing aircraft and so we begin by considering how required power and energy depend on the speed of airplanes.1

FIGURE 1

1. The power needed to propel an airplane forward at velocity v is

P −Av 3 1 BL2 v

where A and B are positive constants specific to the particular aircraft and L is the lift, the upward force supporting the weight of the plane. Find the speed that minimizes the required power.

2. The speed found in Problem 1 minimizes power but a faster speed might use less fuel. The energy needed to propel the airplane a unit distance is E −Pyv. At what speed is energy minimized? APPLIED PROJECT PLANES AND BIRDS: MINIMIZING ENERGY

1. Adapted from R. McNeill Alexander, Optima for Animals (Princeton, NJ: Princeton University Press, 1996.)
