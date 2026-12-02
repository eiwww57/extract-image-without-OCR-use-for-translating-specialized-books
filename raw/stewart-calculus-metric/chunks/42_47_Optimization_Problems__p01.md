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
