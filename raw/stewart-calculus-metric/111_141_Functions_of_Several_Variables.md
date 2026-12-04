# 14.1 Functions of Several Variables

Functions of Several Variables

In this section we study functions of two or more variables from four points of view: ● verbally (by a description in words) ● numerically (by a table of values) ● algebraically (by an explicit formula) ● visually (by a graph or level curves)

■ Functions of Two Variables The temperature T at a point on the surface of the earth at any given time depends on the longitude x and latitude y of the point. We can think of T as being a function of the two variables x and y, or as a function of the pair sx, yd. We indicate this functional dependence by writing T −fsx, yd. The volume V of a circular cylinder depends on its radius r and its height h. In fact, we know that V −r 2h. We say that V is a function of r and h, and we can write Vsr, hd −r 2h.

We often write z −fsx, yd to make explicit the value taken on by f at the general point sx, yd. The variables x and y are independent variables and z is the dependent variable. [Compare this with the notation y −fsxd for functions of a single variable.] A function of two variables is just a function whose domain is a subset of R2 and whose range is a subset of R. One way of visualizing such a function is by means of an arrow diagram (see Figure 1), where the domain D is represented as a subset of the xy-plane and the range is a set of numbers on a real line, shown as a z-axis. For instance, if fsx, yd represents the temperature at a point sx, yd in a flat metal plate with the shape of D, we can think of the z-axis as a thermometer displaying the recorded temperatures. If a function f is given by a formula and no domain is specified, then the domain of f is understood to be the set of all pairs sx, yd for which the given expression defines a real number.

EXAMPLE 1 For each of the following functions, evaluate fs3, 2d and find and sketch the domain. (a) fsx, yd −sx 1 y 1 1 x 2 1 (b) fsx, yd −x lnsy 2 2 xd

SOLUTION (a) fs3, 2d −s3 1 2 1 1 3 2 1 −s6 2 The expression for f makes sense if the denominator is not 0 and the quantity under the square root sign is nonnegative. So the domain of f is D −hsx, yd | x 1 y 1 1 > 0, x ± 1j 14.1

y

x 0 z

D f(a, b) f(x, y) (x, y)

(a, b) 0

FIGURE 1 Definition A function f of two variables is a rule that assigns to each ordered pair of real numbers sx, yd in a set D a unique real number denoted by fsx, yd.The set D is the domain of f and its range is the set of values that f takes on, that is, h fsx, yd | sx, yd [ Dj.

The inequality x 1 y 1 1 > 0, or y > 2x 2 1, describes the points that lie on or above the line y −2x 2 1, while x ± 1 means that the points on the line x −1 must be excluded from the domain (see Figure 2).

(b) fs3, 2d −3 lns22 2 3d −3 ln 1 −0

Since lnsy 2 2 xd is defined only when y 2 2 x . 0, that is, x , y 2, the domain of f is D −hsx, yd | x , y 2j. This is the set of points to the left of the parabola x −y 2. (See Figure 3.)

x 0 y

_1 _1 x=1 x+y+1=0

FIGURE 2 Domain of f sx, yd −sx 1 y 1 1 x 2 1 x 0 y

x=¥

FIGURE 3 Domain of f sx, yd −x lnsy 2 2 xd ■

EXAMPLE 2 Find the domain and range of tsx, yd −s9 2 x 2 2 y 2 . SOLUTION The domain of t is D −hsx, yd | 9 2 x 2 2 y 2 > 0j −hsx, yd | x 2 1 y 2 < 9j which is the disk with center s0, 0d and radius 3. (See Figure 4.) The range of t is 5z | z −s9 2 x 2 2 y 2 , sx, yd [ D6 Since z is a positive square root, z > 0. Also, because 9 2 x 2 2 y 2 < 9, we have

s9 2 x 2 2 y 2 < 3

So the range is hz | 0 < z < 3j −f0, 3g ■

Not all functions can be represented by explicit formulas. The function in the next example is described verbally and by numerical estimates of its values.

EXAMPLE 3 In regions with severe winter weather, the wind-chill index is often used to describe the apparent severity of the cold. This index W is a subjective temperature that depends on the actual temperature T and the wind speed v. So W is a function of ≈+¥=9

_3 | 3 | x y

FIGURE 4 Domain of tsx, yd −s9 2 x 2 2 y 2

T and v, and we can write W −fsT, vd. Table 1 records values of W compiled by the US National Weather Service and the Meteorological Service of Canada.

Table 1 Wind-chill index as a function of air temperature and wind speed

4 2 7 13 19 24 30 36 41 47 3 3 9 15 21 27 33 39 45 51 2 4 11 17 23 29 35 41 48 54 1 5 12 18 24 30 37 43 49 56 1 6 12 19 25 32 38 44 51 57 0 6 13 20 26 33 39 46 52 59 1 7 14 21 27 34 41 48 54 61 1 8 15 22 29 35 42 49 56 63 2 9 16 23 30 36 43 50 57 64 2 9 16 23 30 37 44 51 58 65 3 10 17 24 31 38 45 52 60 67 T v | 5 | 10 | 15 | 20 | 25 | 30 | 40 | 50 | 60 | 70 | 80 5 0 5 10 15 20 25 30 35 40 Wind speed (km/h)

Actual temperature (°C)

For instance, the table shows that if the actual temperature is 25°C and the wind speed is 50 kmyh, then subjectively it would feel as cold as a temperature of about 215°C with no wind. So

fs25, 50d −215 ■

EXAMPLE 4 In 1928 Charles Cobb and Paul Douglas published a study in which they modeled the growth of the American economy during the period 1899 – 1922. They considered a simplified view of the economy in which production output is determined by the amount of labor involved and the amount of capital invested. While many other factors affect economic performance, this model proved to be remarkably accurate. The function Cobb and Douglas used to model production was of the form

1 PsL, Kd −bL K 12

where P is the total production (the monetary value of all goods produced in a year), L is the amount of labor (the total number of person-hours worked in a year), and K is the amount of capital invested (the monetary worth of all machinery, equipment, and buildings). In the Discovery Project following Section 14.3 we will show how the form of Equation 1 follows from certain economic assumptions. Cobb and Douglas used economic data published by the government to obtain Table 2. They took the year 1899 as a baseline and P, L, and K for 1899 were each assigned the value 100. The values for other years were expressed as percentages of the 1899 values. Cobb and Douglas used the method of least squares to fit the data of Table 2 to the function

2 PsL, Kd −1.01L0.75K 0.25

(See Exercise 81 for the details.) The Wind-Chill Index The wind-chill index measures how cold it feels when it’s windy. It is based on a model of how fast a human face loses heat. It was developed through clinical trials in which volunteers were exposed to a variety of temper­atures and wind speeds in a refrigerated wind tunnel.

Table 2 Year | P | L | K 1899 | 100 | 100 | 100 1900 | 101 | 105 | 107 1901 | 112 | 110 | 114 1902 | 122 | 117 | 122 1903 | 124 | 122 | 131 1904 | 122 | 121 | 138 1905 | 143 | 125 | 149 1906 | 152 | 134 | 163 1907 | 151 | 140 | 176 1908 | 126 | 123 | 185 1909 | 155 | 143 | 198 1910 | 159 | 147 | 208 1911 | 153 | 148 | 216 1912 | 177 | 155 | 226 1913 | 184 | 156 | 236 1914 | 169 | 152 | 244 1915 | 189 | 156 | 266 1916 | 225 | 183 | 298 1917 | 227 | 198 | 335 1918 | 223 | 201 | 366 1919 | 218 | 196 | 387 1920 | 231 | 194 | 407 1921 | 179 | 146 | 417 1922 | 240 | 161 | 431

If we use the model given by the function in Equation 2 to compute the production in the years 1910 and 1920, we get the values Ps147, 208d −1.01s147d0.75s208d0.25 < 161.9 Ps194, 407d −1.01s194d0.75s407d0.25 < 235.8

which are quite close to the actual values, 159 and 231. The production function (1) has subsequently been used in many settings, ranging from individual firms to global economics. It has become known as the Cobb-Douglas production function. Its domain is hsL, Kd | L > 0, K > 0j because L and K represent labor and capital and are therefore never negative. ■

■ Graphs Another way of visualizing the behavior of a function of two variables is to consider its graph.

The graph of a function f of two variables is a surface S with equation z −fsx, yd. We can visualize the graph S of f as lying directly above or below its domain D in the xy-plane (see Figure 5).

EXAMPLE 5 Sketch the graph of the function fsx, yd −6 2 3x 2 2y. SOLUTION The graph of f has the equation z −6 2 3x 2 2y, or 3x 1 2y 1 z −6, which represents a plane. To graph the plane we first find the intercepts. Putting y −z −0 in the equation, we get x −2 as the x-intercept. Similarly, the y-intercept is 3 and the z-intercept is 6. This helps us sketch the portion of the graph that lies in the first octant in Figure 6. ■

The function in Example 5 is a special case of the function

fsx, yd −ax 1 by 1 c

which is called a linear function. The graph of such a function has the equation

z −ax 1 by 1 c or ax 1 by 2 z 1 c −0

so it is a plane (see Section 12.5). In much the same way that linear functions of one variable are important in single-variable calculus, we will see that linear functions of two variables play a central role in multivariable calculus.

EXAMPLE 6 Sketch the graph of tsx, yd −s9 2 x 2 2 y 2 . SOLUTION In Example 2 we found that the domain of t is the disk with center s0, 0d and radius 3. The graph of t has equation z −s9 2 x 2 2 y 2 . We square both sides of this equation to obtain z2 −9 2 x 2 2 y 2, or x 2 1 y 2 1 z2 −9, which we recognize as an equation of the sphere with center the origin and radius 3. But, since z > 0, the graph of t is just the top half of this sphere (see Figure 7). ■ f(x, y) 0 z

y x D {x, y, f(x, y)}

(x, y, 0) S

FIGURE 5

(2, 0, 0) (0, 3, 0) z

y x (0, 0, 6)

FIGURE 6

0 (0, 3, 0) (0, 0, 3)

(3, 0, 0) y z

x FIGURE 7 Graph of tsx, yd −s9 2 x 2 2 y 2 Definition If f is a function of two variables with domain D, then the graph of f is the set of all points sx, y, zd in R3 such that z −fsx, yd and sx, yd is in D.

NOTE An entire sphere can’t be represented by a single function of x and y. As we saw in Example 6, the upper hemisphere of the sphere x 2 1 y 2 1 z2 −9 is represented by the function tsx, yd −s9 2 x 2 2 y 2 . The lower hemisphere is represented by the function hsx, yd −2s9 2 x 2 2 y 2 .

EXAMPLE 7 Use a computer to draw the graph of the Cobb-Douglas production function PsL, Kd −1.01L0.75K 0.25. SOLUTION Figure 8 shows the graph of P for values of the labor L and capital K that lie between 0 and 300. The computer has drawn the surface by plotting vertical traces. We see from these traces that the value of the production P increases as either L or K increases, as expected.

0 100 200 300 L 100 0 200 300 K 0 100 200 300

P

■

EXAMPLE 8 Find the domain and range and sketch the graph of hsx, yd −4x 2 1 y 2. SOLUTION Notice that hsx, yd is defined for all possible ordered pairs of real numbers sx, yd, so the domain is R2, the entire xy-plane. The range of h is the set f0, `d of all nonnegative real numbers. [Notice that x 2 > 0 and y 2 > 0, so hsx, yd > 0 for all x and y.] The graph of h has the equation z −4x 2 1 y 2, which is the elliptic paraboloid that we sketched in Example 12.6.4. Horizontal traces are ellipses and vertical traces are parabolas (see Figure 9).

z

y x ■

Many software applications are available for graphing functions of two variables. In some programs, traces in the vertical planes x −k and y −k are drawn for equally spaced values of k. FIGURE 8

FIGURE 9 Graph of hsx, yd −4x 2 1 y 2

Fig­ure 10 shows computer-generated graphs of several functions. Notice that we get an especially good picture of a function when rotation is used to give views from different vantage points. In parts (a) and (b) the graph of f is very flat and close to the xy-plane except near the origin; this is because e2x 22y 2 is very small when x or y is large.

(c) f(x, y)=sin x+sin y z

x y

x z

y (d) f(x, y)=sin x sin y xy (a) f(x, y)=(≈+3¥)e_≈_¥ z

y x (b) f(x, y)=(≈+3¥)e_≈_¥ x z

FIGURE 10

■Level Curves and Contour Maps So far we have two methods for visualizing functions: arrow diagrams and graphs. A third method, borrowed from mapmakers, is a contour map on which points of constant elevation are joined to form contour curves, or level curves.

Definition The level curves of a function f of two variables are the curves with equations fsx, yd −k, where k is a constant (in the range of f ).

A level curve fsx, yd −k is the set of all points in the domain of f at which f takes on a given value k. In other words, it is a curve in the xy-plane that shows where the graph of f has height k (above or below the xy-plane). A collection of level curves is called a contour map. Contour maps are most descriptive when the level curves

fsx, yd −k are drawn for equally spaced values of k , and we assume that this is the case unless indicated otherwise. You can see from Figure 11 the relation between level curves and horizontal traces. The level curves fsx, yd −k are just the traces of the graph of f in the horizontal plane z −k projected down to the xy-plane. So if you draw a contour map of a function and visualize the level curves being lifted up to the surface at the indicated height, then you can mentally piece together a picture of the graph. The surface is steeper where the level curves are close together and somewhat flatter where they are farther apart.

/21(620(071

   



5500

L on esome Cr | ee | k A

B y x 0 z 45

KRUL]RQWDO UDFH

k=35 k=40

k=20 k=25 k=30 k=45

f(x, y)=20 OHYHO FXUYH

FIGURE 11 FIGURE 12

One common example of level curves occurs in topographic maps of mountainous regions, such as the map in Figure 12. The level curves are curves of constant elevation above sea level. If you walk along one of these contour lines, you neither ascend nor descend. Another common example is the temperature function introduced in the opening paragraph of this section. Here the level curves are called isothermals; they join locations with the same temperature. Figure 13 shows a weather map of the world indicating the average July temperatures. The isothermals are the curves that separate the colored bands. In weather maps of atmospheric pressure at a given time as a function of longitude and latitude, the level curves are called isobars; they join locations with the same pressure (see Exercise 34). Surface winds tend to flow from areas of high pressure across the isobars toward areas of low pressure and are strongest where the isobars are tightly packed. A contour map of worldwide precipitation is shown in Figure 14. Here the level curves are not labeled but they separate the colored regions and the amount of precipitation in each region is indicated in the color key.

KEY

Under 25 Precipitation (cm/yr)

25 to 50 100 to 200 50 to 100 Over 250 200 to 250 20°

20° 0° 80°

40°

30°

30° 10°

10° 50° 60° 70°

40°

50° 90°

20°

20° 0° 80°

40°

30°

30° 10°

10° 50° 60° 70°

40°

50° 90° FIGURE 13 Average air temperature near sea level in July (degrees Celsius) ˜ °˛ °˝

˙° ˙ˆ ˜ –°

˜

–° –ˇ –°˙ °˛

°˛ °˝

°˝ ˙°

˙° ˙ˆ °˛ °˝ ˙° ˙ˆ

˙ˆ ˙ˆ

˙ˆ ˘˙ ˘˙ ˘ˇ ˙°

EXAMPLE 9 A contour map for a function f is shown in Figure 15. Use it to estimate the values of fs1, 3d and fs4, 5d.

y

0 | 1 | 2 | 3 | 4 | 5 | x 1 2 3 4 5 50

50

60 70 80

60 70 80

SOLUTION The point (1, 3) lies partway between the level curves with z-values 70 and 80. We estimate that fs1, 3d < 73

Similarly, we estimate that fs4, 5d < 56 ■

EXAMPLE 10 Sketch the level curves of the function fsx, yd −6 2 3x 2 2y for the values k −26, 0, 6, 12. SOLUTION The level curves are

6 2 3x 2 2y −k or 3x 1 2y 1 sk 2 6d −0

This is a family of lines with slope 23 2. The four particular level curves with k −26, 0, 6, and 12 are 3x 1 2y 2 12 −0, 3x 1 2y 2 6 −0, 3x 1 2y −0, and 3x 1 2y 1 6 −0. They are sketched in Figure 16. For equally spaced values of k the level curves are equally spaced parallel lines because the graph of f is a plane (see Figure 6).

x y

0 k=12 | k=6 | k=0 | k=_6 ■

EXAMPLE 11 Sketch the level curves of the function

tsx, yd −s9 2 x 2 2 y 2 for k −0, 1, 2, 3

SOLUTION The level curves are s9 2 x 2 2 y 2 −k or x 2 1 y 2 −9 2 k 2 FIGURE 15

FIGURE 16 Contour map of f sx, yd −6 2 3x 2 2y

This is a family of concentric circles with center s0, 0d and radius s9 2 k 2 . The cases k −0, 1, 2, 3 are shown in Figure 17. Try to visualize these level curves lifted up to form a surface and compare with the graph of t (a hemisphere) in Figure 7. ■

EXAMPLE 12 Sketch some level curves of the function hsx, yd −4x 2 1 y 2 1 1. SOLUTION The level curves are

4x 2 1 y 2 1 1 −k or x 2 1 4 sk 2 1d 1 y 2 k 2 1 −1

which, for k . 1, describes a family of ellipses with semiaxes 1 2sk 2 1 and sk 2 1 . Figure 18(a) shows a contour map of h drawn by a computer. Figure 18(b) shows these level curves lifted up to the graph of h (an elliptic paraboloid) where they become horizontal traces. We see from Figure 18 how the graph of h is put together from the level curves.

z

x y x y

(a) Contour map (b) Horizontal traces are raised level curves. ■

EXAMPLE 13 Plot level curves for the Cobb-Douglas production function of Example 4.

SOLUTION In Figure 19 we use a computer to draw a contour plot for the Cobb- Douglas production function

PsL, Kd −1.01L0.75K 0.25

Level curves are labeled with the value of the production P. For instance, the level curve labeled 140 shows all values of the labor L and capital investment K that result in a production of P −140. We see that, for a fixed value of P, as L increases K decreases, and vice versa. ■

For some purposes, a contour map is more useful than a graph. That is certainly true in Example 13. (Compare Figure 19 with Figure 8.) It is also true in estimating function values, as in Example 9. FIGURE 18 The graph of hsx, yd −4x 2 1 y 2 1 1 is formed by lifting the level curves.

100 100 200 300 K

200 | 300 | L 100 140 180 220

FIGURE 19 y

x 0 k=3 k=2 k=1 k=0

(3, 0)

FIGURE 17 Contour map of tsx, yd −s9 2 x 2 2 y 2

Figure 20 shows some computer-generated level curves together with the corre­ sponding computer-generated graphs. Notice that the level curves in part (c) crowd together near the origin. That corresponds to the fact that the graph in part (d) is very steep near the origin.

(a) Level curves of f(x, y)=_xye_≈_¥ x y

(c) Level curves of f(x, y)= _3y ≈+¥+1 y

x

(d) f(x, y)= _3y ≈+¥+1 z

y x (b) Two views of f(x, y)=_xye_≈_¥ z

y x z

■ Functions of Three or More Variables A function of three variables, f, is a rule that assigns to each ordered triple sx, y, zd in a domain D R 3 a unique real number denoted by fsx, y, zd. For instance, the temperature T at a point on the surface of the earth depends on the longitude x and latitude y of the point and on the time t, so we could write T −fsx, y, td.

EXAMPLE 14 Find the domain of f if fsx, y, zd −lnsz 2 yd 1 xy sin z

SOLUTION The expression for fsx, y, zd is defined as long as z 2 y . 0, so the domain of f is D −hsx, y, zd [ R 3 | z . yj This is a half-space consisting of all points that lie above the plane z −y. ■ FIGURE 20

It’s very difficult to visualize a function f of three variables by its graph, since that would lie in a four-dimensional space. However, we do gain some insight into f by examining its level surfaces, which are the surfaces with equations fsx, y, zd −k, where k is a constant. If the point sx, y, zd moves along a level surface, the value of fsx, y, zd remains fixed.

EXAMPLE 15 Find the level surfaces of the function fsx, y, zd −x 2 1 y 2 1 z2 SOLUTION The level surfaces are x 2 1 y 2 1 z2 −k, where k > 0. These form a family of concentric spheres with radius sk . (See Figure 21.) Thus, as sx, y, zd varies over any sphere with center O, the value of fsx, y, zd remains fixed.

x y z ≈+¥+z@=3

≈+¥+z@=1 ≈+¥+z@=2

■

EXAMPLE 16 Describe the level surfaces of the function fsx, y, zd −x 2 2 y 2 z 2 SOLUTION The level surfaces are x 2 2 y 2 z 2 −k, or y −x 2 2 z 2 2 k, a family of hyperbolic paraboloids. Figure 22 shows the level surfaces for k −0 and k −65.

x y z

k=5 | k=0 | k=_5 | ■

Functions of any number of variables can be considered. A function of n vari­ ables is a rule that assigns a number z −fsx1, x2, . . . , xnd to an n-tuple sx1, x2, . . . , xnd FIGURE 21

FIGURE 22

of real numbers. We denote by Rn the set of all such n-tuples. For example, if a company uses n different ingredients in making a food product, ci is the cost per unit of the ith ingredient, and xi units of the ith ingredient are used, then the total cost C of the ingredients is a function of the n variables x1, x2, . . . , xn: 3 C −fsx1, x2, . . . , xnd −c1x1 1 c2x2 1 ∙∙∙1 cnxn The function f is a real-valued function whose domain is a subset of R n. Some­times we use vector notation to write such functions more compactly: If x −kx1, x2, . . . , xn l, we often write fsxd in place of fsx1, x2, . . . , xnd. With this notation we can rewrite the function defined in Equation 3 as fsxd −c x where c −kc1, c2, . . . , cn l and c x denotes the dot product of the vectors c and x in Vn . In view of the one-to-one correspondence between points sx1, x2, . . . , xnd in R n and their position vectors x −kx1, x2, . . . , xn l in Vn , we have three ways of looking at a function f defined on a subset of Rn : 1. As a function of n real variables x1, x2, . . . , xn 2. As a function of a single point variable sx1, x2, . . . , xnd 3. As a function of a single vector variable x −kx1, x2, . . . , xn l We will see that all three points of view are useful.

14.1 Exercises

1. If f sx, yd −x 2yys2x 2 y 2d, find (a) f s1, 3d (b) f s22, 21d (c) f sx 1 h, yd (d) f sx, xd 2. If tsx, yd −x sin y 1 y sin x, find (a) ts, 0d (b) tsy2, y4d (c) ts0, yd (d) tsx, y 1 hd 3. Let tsx, yd −x 2 lnsx 1 yd. (a) Evaluate ts3, 1d. (b) Find and sketch the domain of t. (c) Find the range of t. 4. Let hsx, yd −esy2x2 . (a) Evaluate hs22, 5d. (b) Find and sketch the domain of h. (c) Find the range of h. 5. Let Fsx, y, zd −sy 2 sx 2 2z . (a) Evaluate Fs3, 4, 1d. (b) Find and describe the domain of F. 6. Let f sx, y, zd − ln(z 2 sx 2 1 y 2 ). (a) Evaluate f s4, 23, 6d. (b) Find and describe the domain of f. 7–16 Find and sketch the domain of the function. 7. f sx, yd −sx 2 2 1 sy 2 1 8. f sx, yd −s 4 x 2 3y 9. qsx, yd −sx 1 s4 2 4x 2 2 y 2 10. tsx, yd − lnsx 2 1 y 2 2 9d

11. tsx, yd −x 2 y x 1 y

12. tsx, yd − lns2 2 xd 1 2 x 2 2 y2

13. psx, yd −sxy x 1 1

14. f sx, yd −sin21sx 1 yd

15. f sx, y, zd −s4 2 x 2 1 s9 2 y2 1 s1 2 z 2 16. f sx, y, zd −lns16 2 4x 2 2 4y2 2 z2d

17. A model for the surface area of a human body is given by the function S −f sw, hd −0.0072w 0.425h 0.725

where w is the weight (in kilograms), h is the height (in centimeters), and S is measured in square meters. (a) Find f s73, 178d and interpret it. (b) What is your own surface area?

21. The wave heights h in the open sea depend on the speed v of the wind and the length of time t that the wind has been blowing at that speed. Values of the function h −f sv, td are recorded in feet in Table 4. (a) What is the value of f s40, 15d? What is its meaning? (b) What is the meaning of the function h −f s30, td? Describe the behavior of this function. (c) What is the meaning of the function h −f sv, 30d? Describe the behavior of this function.

Table 4 Wave height as a function of wind speed and duration

0.6 1.2 1.5 2.8 4.3 5.8 7.4 0.6 1.3 2.2 4.0 6.4 8.9 11.3 0.6 1.5 2.4 4.9 7.7 11.0 14.4 0.6 1.5 2.5 5.2 8.6 12.2 16.6 0.6 1.5 2.7 5.5 9.5 13.8 19.0 0.6 1.6 2.8 5.8 10.1 14.7 20.5 0.6 1.6 2.8 5.9 10.2 15.3 21.1 √ t

20 30 40 60 80 100 120 Duration (hours)

Wind speed (km/h) 5 | 10 | 15 | 20 | 30 | 40 | 50

22. A company makes three sizes of cardboard boxes: small, medium, and large. It costs $2.50 to make a small box, $4.00 for a medium box, and $4.50 for a large box. Fixed costs are $8000. (a) Express the cost of making x small boxes, y medium boxes, and z large boxes as a function of three variables: C −f sx, y, zd. (b) Find f s3000, 5000, 4000d and interpret it. (c) What is the domain of f?

23–31 Sketch the graph of the function. 23. f sx, yd −y 24. f sx, yd −x 2 25. f sx, yd −10 2 4x 2 5y 26. f sx, yd −cos y 27. f sx, yd −sin x 28. f sx, yd −2 2 x 2 2 y 2 29. f sx, yd −x 2 1 4y 2 1 1 30. f sx, yd −s4x 2 1 y 2 31. f sx, yd −s4 2 4x 2 2 y 2 18. A manufacturer has modeled its yearly production function P (the monetary value of its entire production in millions of dollars) as a Cobb-Douglas function

PsL, Kd −1.47L 0.65K 0.35

where L is the number of labor hours (in thousands) and K is the invested capital (in millions of dollars). Find Ps120, 20d and interpret it.

19. In Example 3 we considered the function W −f sT, vd, where W is the wind-chill index, T is the actual temperature, and v is the wind speed. A numerical representation is given in Table 1. (a) What is the value of f s215, 40d? What is its meaning? (b) Describe in words the meaning of the question “For what value of v is f s220, vd −230?” Then answer the question. (c) Describe in words the meaning of the question “For what value of T is f sT, 20d −249?” Then answer the question. (d) What is the meaning of the function W −f s25, vd? Describe the behavior of this function. (e) What is the meaning of the function W −f sT, 50d? Describe the behavior of this function.

20. The temperature-humidity index I (or humidex, for short) is the perceived air temperature when the actual temperature is T and the relative humidity is h, so we can write I −f sT, hd. The following table of values of I is an excerpt from a table compiled by the National Oceanic & Atmospheric Administration.

Table 3 Apparent temperature as a function of temperature and humidity

20 25 30 36 43 20 25 31 39 47 20 26 34 42 51 21 28 36 45 55 22 30 38 48 59 23 32 41 51 63 T h | 20 | 30 | 40 | 50 | 60 | 70

20 25 30 35 40 Actual temperature (°C) Relative humidity (%)

(a) What is the value of f s95, 70d? What is its meaning? (b) For what value of h is f s90, hd −100? (c) For what value of T is f sT, 50d −88? (d) What are the meanings of the functions I −f s80, hd and I −f s100, hd? Compare the behavior of these two functions of h.

32. Match the function with its graph (labeled I –VI). Give reasons for your choices.

(a) f sx, yd − 1 1 1 x 2 1 y 2 (b) f sx, yd − 1 1 1 x 2y 2

(c) f sx, yd −lnsx 2 1 y2d (d) f sx, yd −cos sx 2 1 y2 (e) f sx, yd −| xy| (f ) f sx, yd −coss xyd

z

y x I z

y x II

III z

y x y x z IV

y

x z V | VI | z

y x

33. A contour map for a function f is shown. Use it to esti­mate the values of f s23, 3d and f s3, 22d. What can you say about the shape of the graph? y

0 | 1 | x 1 70 | 60 50 | 40

30 20 10 34. Shown is a contour map of atmospheric pressure in North America on a particular day. On the level curves (isobars) the pressure is indicated in millibars (mb). (a) Estimate the pressure at C (Chicago), N (Nashville), S (San Francisco), and V (Vancouver). (b) At which of these locations were the winds strongest? (See the discussion preceding Example 9.)

&

1 9

6 1004 1008 1012 1016

1012 1008 1016

35. Level curves (isothermals) are shown for the typical water temperature sin °Cd in Long Lake (Minnesota) as a function of depth and time of year. Estimate the temperature in the lake on June 9 (day 160) at a depth of 10 m and on June 29 (day 180) at a depth of 5 m.

20 16

15 120 10 Depth (m) 12 8

8 12 16 20 5 0

160 200 Day of the year 240 280

36. Two contour maps are shown. One is for a function f whose graph is a cone. The other is for a function t whose graph is a paraboloid. Which is which, and why?

I II

x x y y

43.

0 0

0 5

5 4

4 3

3 2

2 1

1 y

x 44.

_3 _2 _1 0 1 2 3 y

x

45–52 Draw a contour map of the function showing several level curves. 45. f sx, yd −x 2 2 y2 46. f sx, yd −xy

47. f sx, yd −sx 1 y 48. f sx, yd −lnsx 2 1 4y 2d

49. f sx, yd −ye x 50. f sx, yd −y 2 arctan x

51. f sx, yd −s 3 x 2 1 y2 52. f sx, yd −yysx 2 1 y2d

53–54 Sketch both a contour map and a graph of the given function and compare them. 53. f sx, yd −x 2 1 9y 2 54. f sx, yd −s36 2 9x 2 2 4y 2

55. A thin metal plate, located in the xy-plane, has temperature Tsx, yd at the point sx, yd. Sketch some level curves (isothermals) if the temperature function is given by

Tsx, yd − 100 1 1 x 2 1 2y 2

56. If Vsx, yd is the electric potential at a point sx, yd in the xy-plane, then the level curves of V are called equipotential curves because at all points on such a curve the electric potential is the same. Sketch some equipotential curves if Vsx, yd −cysr 2 2 x 2 2 y 2 , where c is a positive constant.

57–60 Graph the function using various domains and viewpoints. If your software also produces level curves, then plot some contour lines of the same function and compare with the graph. 57. f sx, yd −xy 2 2 x 3 (monkey saddle)

58. f sx, yd −xy 3 2 yx 3 (dog saddle)

59. f sx, yd −e2sx 21y 2dy3ssinsx 2d 1 cossy 2dd

60. f sx, yd −cos x cos y ; 37. Locate the points A and B on the map of Lonesome Mountain (Figure 12). How would you describe the terrain near A ? Near B ?

38. Make a rough sketch of a contour map for the function whose graph is shown.

y

x z

39. The body mass index (BMI) of a person is defined by

Bsm, hd −m h2

where m is the person’s mass (in kilograms) and h is the person’s height (in meters). Draw the level curves Bsm, hd −18.5, Bsm, hd −25, Bsm, hd −30, and Bsm, hd −40. A rough guideline is that a person is underweight if the BMI is less than 18.5; optimal if the BMI lies between 18.5 and 25; overweight if the BMI lies between 25 and 30; and obese if the BMI exceeds 30. Shade the region corresponding to optimal BMI. Does someone who weighs 62 kg and is 152 cm tall fall into the optimal category?

40. The body mass index is defined in Exercise 39. Draw the level curve of this function corresponding to someone who is 200 cm tall and weighs 80 kg. Find the weights and heights of two other people with that same level curve.

41–44 A contour map of a function is shown. Use it to make a rough sketch of the graph of f. 41.

13 14 12 11 y

x 42.

_8

_6 _4

8 y

x

61–66 Match the function (a) with its graph (labeled A – F below) and (b) with its contour map (labeled I –VI). Give reasons for your choices. 61. z −sinsxyd 62. z −e x cos y

63. z −sinsx 2 yd 64. z −sin x 2 sin y

65. z −s1 2 x 2ds1 2 y 2d 66. z − x 2 y 1 1 x 2 1 y 2 67–70 Describe the level surfaces of the function. 67. f sx, y, zd −2y 2 z 1 1 68. tsx, y, zd −x 1 y 2 2 z 2 69. tsx, y, zd −x 2 1 y 2 2 z 2 70. f sx, y, zd −x 2 1 2y 2 1 3z 2

z

y x A | B | C | z

y

x z

y x

z

y x D | z | E | F

y x z

y x

IV | V | VI

x y

x y

x y II

x y III

x y I

x y
