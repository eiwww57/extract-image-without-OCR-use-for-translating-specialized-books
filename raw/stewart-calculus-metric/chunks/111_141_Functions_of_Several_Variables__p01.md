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
