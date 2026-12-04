# 5.4 Indefinite Integrals and the Net Change Theorem

95. A manufacturing company owns a major piece of equip- ­ment that depreciates at the (continuous) rate f std, where t is the time measured in months since its last overhaul. Because a fixed cost A is incurred each time the machine is overhauled, the company wants to determine the optimal time T (in months) between overhauls. (a) Explain why y t 0 f ssd ds represents the loss in value of the machine over the period of time t since the last overhaul. (b) Let C −Cstd be given by

Cstd −1 t FA 1 y t 0 f ssd dsG What does C represent and why would the company want to minimize C ? (c) Show that C has a minimum value at the numbers t −T where CsTd −f sTd. and tsxd −y x 0 f std dt (a) Find an expression for tsxd similar to the one for f sxd. (b) Sketch the graphs of f and t. (c) Where is f differentiable? Where is t differentiable? 93. Find a function f and a number a such that 6 1 y x a f std t 2 dt −2sx for all x . 0 94. The area labeled B is three times the area labeled A. Express b in terms of a.

0 y

x a A y=´

0 y

x b B y=´

Indefinite Integrals and the Net Change Theorem

We saw in Section 5.3 that the second part of the Fundamental Theorem of Calculus provides a very powerful method for evaluating the definite integral of a function, assuming that we can find an antiderivative of the function. In this section we introduce a notation for antiderivatives, review the formulas for antiderivatives, and use them to evaluate definite integrals. We also reformulate FTC2 in a way that makes it easier to apply to science and engineering problems.

■ Indefinite Integrals Both parts of the Fundamental Theorem establish connections between antiderivatives and definite integrals. Part 1 says that if f is continuous, then y x a fstd dt is an antiderivative of f. Part 2 says that y b a fsxd dx can be found by evaluating Fsbd 2 Fsad, where F is an antiderivative of f. We need a convenient notation for antiderivatives that makes them easy to work with. Because of the relation between antiderivatives and integrals given by the Fundamental Theorem, the notation y fsxd dx is traditionally used for an antiderivative of f and is called an indefinite integral. Thus

y fsxd dx −Fsxd means F9sxd −fsxd

For example, we can write y x 2 dx −x 3 3 1 C because d dx S x 3 3 1 CD −x 2 So we can regard an indefinite integral as representing an entire family of functions (one antiderivative for each value of the constant C ). You should distinguish carefully between definite and indefinite integrals. A def­inite integral y b a fsxd dx is a number, whereas an indefinite integral y fsxd dx is a func­tion (or 5.4

family of functions). The connection between them is given by Part 2 of the Fundamental Theorem: if f is continuous on fa, bg, then

y | a fsxd dx −y fsxd dxg a | b | b The effectiveness of the Fundamental Theorem depends on having a supply of anti­ derivatives of functions. We therefore restate the Table of Antidifferentiation Formulas from Section 4.9, together with a few others, in the notation of indefinite integrals. Any formula can be verified by differentiating the function on the right side and ob­tain­ing the integrand. For instance, y sec2x dx −tan x 1 C because d dx stan x 1 Cd −sec2x

1 Table of Indefini e Integrals y cfsxd dx −c y fsxd dx y f fsxd 1 tsxdg dx −y fsxd dx 1 y tsxd dx y k dx −kx 1 C y x n dx − x n11 n 1 1 1 C sn ± 21d y 1 x dx −ln |x| 1 C y e x dx −e x 1 C y b x dx −b x ln b 1 C y sin x dx −2cos x 1 C y cos x dx −sin x 1 C y sec2x dx −tan x 1 C y csc2x dx −2cot x 1 C y sec x tan x dx −sec x 1 C y csc x cot x dx −2csc x 1 C y 1 x 2 1 1 dx −tan21x 1 C y 1 s1 2 x 2 dx −sin21x 1 C y sinh x dx −cosh x 1 C y cosh x dx −sinh x 1 C

Recall from Theorem 4.9.1 that the most general antiderivative on a given interval is obtained by adding a constant to a particular antiderivative. We adopt the convention that when a formula for a general indefinite integral is given, it is valid only on an interval. Thus we write y 1 x 2 dx −2 1 x 1 C with the understanding that it is valid on the interval s0, `d or on the interval s2`, 0d. This is true despite the fact that the general antiderivative of the function fsxd −1yx 2, x ± 0, is

Fsxd − 2 1 x 1 C1 if x , 0

2 1 x 1 C2 if x . 0

EXAMPLE 1 Find the general indefinite integral

y s10x 4 2 2 sec2xd dx SOLUTION Using our convention and Table 1, we have

y s10x 4 2 2 sec2xd dx −10 y x 4 dx 2 2 y sec2x dx −10 x 5 5 2 2 tan x 1 C −2x 5 2 2 tan x 1 C

You should check this answer by differentiating it. n

EXAMPLE 2 Evaluate y cos sin2 d .

SOLUTION This indefinite integral isn’t immediately apparent from Table 1, so we use trigonometric identities to rewrite the function before integrating:

y cos sin2 d −y S 1 sin DS cos sin D d −y csc cot d −2csc 1 C n

EXAMPLE 3 Evaluate y | 0 sx 3 2 6xd dx. | 3 SOLUTION Using FTC2 and Table 1, we have

y | 0 sx 3 2 6xd dx −x 4 | 3 | 4 2 6 x 2 2G 0 3

−(1 | 4 34 2 3 32) 2 (1 | 4 04 2 3 02) −81 4 2 27 2 0 1 0 −26.75 Compare this calculation with Example 5.2.3. n

EXAMPLE 4 Find y 2

0 S2x 3 2 6x 1 3 x 2 1 1D dx and interpret the result in terms of areas.

SOLUTION The Fundamental Theorem gives

y 2

0 S2x 3 2 6x 1 3 x 2 1 1D dx −2 x 4 4 2 6 x 2 2 1 3 tan21xG 0 2

−1 2 x 4 2 3x 2 1 3 tan21xg 2 0 −1 2s24d 2 3s22d 1 3 tan21 2 2 0

−24 1 3 tan21 2 4

_4 _1.5 1.5

FIGURE 1

The indefinite integral in Example 1 is graphed in Figure 1 for several values of C. Here the value of C is the y-intercept.

Figure 2 shows the graph of the integrand in Example 4. We know from Section 5.2 that the value of the integral can be interpreted as a net area: the sum of the areas labeled with a plus sign minus the area labeled with a minus sign.

0 y

2 x 3

FIGURE 2

This is the exact value of the integral. If a decimal approximation is desired, we can use a calculator to approximate tan21 2. Doing so, we get y 2

0 S2x 3 2 6x 1 3 x 2 1 1D dx < 20.67855 n

EXAMPLE 5 Evaluate y 9 1 2t 2 1 t 2st 2 1 t 2 dt.

SOLUTION First we need to write the integrand in a simpler form by carrying out the division: y 9 1 2t 2 1 t 2st 2 1 t 2 dt −y | 1 s2 1 t 1y2 2 t22d dt | 9 −2t 1 t 3y2 3 2 2 t21 21G 1 9 −2t 1 2 3 t 3y2 1 1 tG 1 9

−(2 9 1 2 | 3 9 3y2 1 1 | 9) 2 (2 1 1 2 | 3 13y2 1 1 | 1) −18 1 18 1 1 | 9 2 2 2 2 | 3 2 1 −32 4 9  n

■ The Net Change Theorem Part 2 of the Fundamental Theorem says that if f is continuous on fa, bg, then y b a fsxd dx −Fsbd 2 Fsad

where F is any antiderivative of f. This means that F9 −f, so the equation can be rewritten as y b a F9sxd dx −Fsbd 2 Fsad

We know that F9sxd represents the rate of change of y −Fsxd with respect to x and Fsbd 2 Fsad is the change in y when x changes from a to b. [Note that y could, for instance, increase, then decrease, then increase again. Although y might change in both directions, Fsbd 2 Fsad represents the net change in y.] So we can reformulate FTC2 in words as follows.

Net Change Theorem The integral of a rate of change is the net change: y b a F9sxd dx −Fsbd 2 Fsad

The principle expressed in the Net Change Theorem applies to all of the rates of change in the natural and social sciences that we discussed in Section 3.7. These applications show that part of the power of mathematics is in its abstractness. A single abstract idea (in this case the integral) can have many different interpretations. Here are a few instances of how the Net Change Theorem can be applied. ● If Vstd is the volume of water in a reservoir at time t, then its derivative V9std is the rate at which water flows into the reservoir at time t. So y t2 t1 V9std dt −Vst2d 2 Vst1d

is the change in the amount of water in the reservoir between time t1 and time t2.

● If fCgstd is the concentration of the product of a chemical reaction at time t, then the rate of reaction is the derivative dfCgydt. So

y t2 t1 dfCg dt dt −fCgst2d 2 fCgst1d is the change in the concentration of C from time t1 to time t2. ● If the mass of a rod measured from the left end to a point x is msxd, then the linear density is sxd −m9sxd. So y b a sxd dx −msbd 2 msad

is the mass of the segment of the rod that lies between x −a and x −b. ● If the rate of growth of a population is dnydt, then

y t2 t1 dn dt dt −nst2d 2 nst1d is the net change in population during the time period from t1 to t2. (The population increases when births happen and decreases when deaths occur. The net change takes into account both births and deaths.) ● If Csxd is the cost of producing x units of a commodity, then the marginal cost is the derivative C9sxd. So y x2 x1 C9sxd dx −Csx2d 2 Csx1d

is the increase in cost when production is increased from x1 units to x2 units. ● If an object moves along a straight line with position function sstd, then its velocity is vstd −s9std, so 2 y t2 t1 vstd dt −sst2d 2 sst1d

is the net change of position, or displacement, of the object during the time period from t1 to t2. In Section 5.1 we guessed that this was true for the case where the object moves in the positive direction, but now we have proved that it is always true. ● If we want to calculate the distance the object travels during a time interval, we have to consider the intervals when vstd > 0 (the object moves to the right) and also the intervals when vstd < 0 (the object moves to the left). In both cases the distance is computed by integrating | vstd|, the speed. Therefore 3 y t2 t1 | vstd|dt −total distance traveled Figure 3 shows how both displacement and distance traveled can be interpreted in terms of areas under a velocity curve. displacement −y t2 t1 vstddt −A1 2 A2 1 A3

distance −y t2 t1 |vstd|dt −A1 1 A2 1 A3 ● The acceleration of the object is astd −v9std, so

y t2 t1 astd dt −vst2d 2 vst1d

is the change in velocity from time t1 to time t2. √

0 t A¡

A™ A£ t¡ t™ √(t)

FIGURE 3

EXAMPLE 6 A particle moves along a line so that its velocity at time t is vstd −t 2 2 t 2 6 (measured in meters per second). (a) Find the displacement of the particle during the time period 1 < t < 4. (b) Find the distance traveled during this time period.

SOLUTION (a) By Equation 2, the displacement is

ss4d 2 ss1d −y | 1 vstd dt −y | 4 | 1 st 2 2 t 2 6d dt | 4 −F t 3 3 2 t 2 2 2 6tG 1 4 −2 9 2

This means that the particle moved 4.5 m toward the left. (b) Note that vstd −t 2 2 t 2 6 −st 2 3dst 1 2d and so vstd < 0 on the interval f1, 3g and vstd > 0 on f3, 4g. Thus, from Equation 3, the distance traveled is

y | 1 | vstd|dt −y | 4 | 1 f2vstdg dt 1 y | 3 | 4 3 vstd dt −y | 1 s2t 2 1 t 1 6d dt 1 y | 3 | 3 st 2 2 t 2 6d dt | 4 −F2 t 3 3 1 t 2 2 1 6tG 3

1 1F t 3 3 2 t 2 2 2 6tG 3 4

−61 6 < 10.17 m |  | n

EXAMPLE 7 Figure 4 shows the power consumption in the city of San Francisco for a day in September (P is measured in megawatts; t is measured in hours starting at midnight). Estimate the energy used on that day.

P

0 | 3 | 6 | 9 | 12 | 15 | 18 | 21 | t 400 600 800

200

Pacific Gas & Electric

SOLUTION Power is the rate of change of energy: Pstd −E9std. So, by the Net Change Theorem, y 24 0 Pstd dt −y 24 0 E9std dt −Es24d 2 Es0d

is the total amount of energy used on that day. We approximate the value of the integral To integrate the absolute value of vstd, we use Property 5 of integrals from Section 5.2 to split the integral into two parts, one where vstd < 0 and one where vstd > 0.

FIGURE 4

using the Midpoint Rule with 12 subintervals and Dt −2:

y 24 0 Pstd dt < fPs1d 1 Ps3d 1 Ps5d 1 ∙∙∙1 Ps21d 1 Ps23dg Dt

< s440 1 400 1 420 1 620 1 790 1 840 1 850 1 840 1 810 1 690 1 670 1 550ds2d −15,840 The energy used was approximately 15,840 megawatt-hours. n

How did we know what units to use for energy in Example 7? The integral y 24 0 Pstd dt is defined as the limit of sums of terms of the form Psti*d Dt. Now Psti*d is measured in megawatts and Dt is measured in hours, so their product is measured in megawatt-hours. The same is true of the limit. In general, the unit of measurement for y b a fsxd dx is the product of the unit for fsxd and the unit for x. A note on units

5.4 Exercises

1–4 Verify by differentiation that the formula is correct. 1. y ln x dx −x ln x 2 x 1 C 2. y tan2 x dx −tan x 2 x 1 C 3. y 1 x 2s1 1 x 2 dx −2s1 1 x 2 x 1 C

4. y xsa 1 bx dx − 2 15b2 s3bx 2 2adsa 1 bxd3y2 1 C

5–24 Find the general indefinite integral. 5. y s3x 2 1 4x 1 1d dx 6. y (5 1 2sx ) dx 7. y sx 1 cos xd dx 8. y Ss 3 x 1 1 s 3 x D dx 9. y sx1.3 1 7x 2.5d dx 10. y s 4 x5 dx

11. y (5 1 2 3x2 1 3 4x3) dx 12. y (u6 2 2u5 2 u3 1 2 7) du

13. y su 1 4ds2u 1 1d du 14. y st st 2 1 3t 1 2d dt 15. y 1 1 sx 1 x x dx 16. y Sx 2 1 1 1 1 x 2 1 1D dx 17. y Se x 1 1 xD dx 18. y s2 1 3xd dx 19. y ssin x 1 sinh xd dx 20. y S 1 1 r r D 2 dr

21. y s2 1 tan2 d d 22. y sec t ssec t 1 tan td dt 23. y 3 csc2t dt 24. y sin 2x sin x dx

25–26 Find the general indefinite integral. Illustrate by graph­ing several members of the family on the same screen. 25. y (cos x 1 1 2x) dx 26. y se x 2 2x 2d dx

27–54 Evaluate the definite integral. 27. y 3 22 sx 2 2 3d dx 28. y 2 1 s4x 3 2 3x 2 1 2xd dx

29. y 4 1 s8t 3 2 6t 22d dt 30. y 0 ( 1 | 8 | 8 1 1 | 2 w 1 1 | 3 w1y3) dw

31. y 2 0 s2x 2 3ds4x 2 1 1d dx 32. y 2 1 S 1 x 2 2 4 x 3D dx 33. y 3 1 S 3x 2 1 4x 1 1 x D dx 34. y 1 21 ts1 2 td2 dt

35. y 4 1 S 4 1 6u su D du 36. y 1 0 4 1 1 p2 dp 37. y y3 y6 s4 sec2yd dy 38. y y2 0 (st 2 3 cos t) dt ;

39. y 0 x(s | 1 | 3 x 1 s | 4 x ) dx 40. y 4 1 sy 2 y y 2 dy

41. y 2 1 S x 2 2 2 xD dx 42. y 1 0 s5x 2 5 xd dx 43. y 2 22 ssinh x 1 cosh xd dx 44. y y4 0 s3e x 2 4 sec x tan xd dx

45. y y4 0 1 1 cos2 cos2 d 46. y y3 0 sin 1 sin tan2 sec 2 d

47. y 4 3 Î 3 x dx 48. y 10 210 2e x sinh x 1 cosh x dx

49. y s3y2 0 dr s1 2 r 2 50. y y2 y6 csc t cot t dt

51. y 1ys3 0 t 2 2 1 t 4 2 1 dt 52. y 2 0 | 2x 2 1| dx 53. y 2 21 (x 2 2| x|) dx 54. y 3y2 0 | sin x| dx

55. Use a graph to estimate the x-intercepts of the curve y −1 2 2x 2 5x 4. Then use this information to estimate the area of the region that lies under the curve and above the x-axis. 56. Repeat Exercise 55 for the curve y −sx 2 1 1d21 2 x 4. 57. The area of the region that lies to the right of the y-axis and to the left of the parabola x −2y 2 y 2 (the shaded region in the figure) is given by the integral y 2 0 s2y 2 y 2d dy. (Turn your head clockwise and think of the region as lying below the curve x −2y 2 y 2 from y −0 to y −2.) Find the area of the region.

0 y

x 1 x=2y-¥ 2

58. The boundaries of the shaded region are the y-axis, the line y −1, and the curve y −s 4 x . Find the area of this region by writing x as a function of y and integrating with respect to y (as in Exercise 57).

y=$œ„x y=1

0 y

x 1 1 ;

; 59. If w9std is the rate of growth of a child in kilograms per year, what does y | 5 w9std dt represent? | 10 60. The current in a wire is defined as the derivative of the charge: Istd −Q9std. (See Example 3.7.3.) What does y | a Istd dt represent? | b 61. If oil leaks from a tank at a rate of rstd liters per minute at time t, what does y 120 0 rstd dt represent?

62. A honeybee population starts with 100 bees and increases at a rate of n9std bees per week. What does 100 1 y 15 0 n9std dt represent?

63. In Section 4.7 we defined the marginal revenue function R9sxd as the derivative of the revenue function Rsxd, where x is the number of units sold. What does y 5000 1000 R9sxd dx represent?

64. If f sxd is the slope of a trail at a distance of x kilometers from the start of the trail, what does y 5 3 f sxd dx represent? 65. If hstd is a person’s heart rate in beats per minute t minutes into an exercise session, what does y 30 0 hstd dt represent? 66. If the units for x are meters and the units for asxd are kilograms per meter, what are the units for daydx ? What units does y | 2 asxd dx have? | 8 67. If x is measured in meters and f sxd is measured in newtons, what are the units for y 100 0 f sxd dx ?

68. The graph shows the velocity (in mys) of an electric autonomous vehicle moving along a straight track. At t −0 the vehicle is at the charging station. (a) How far is the vehicle from the charging station when t −2, 4, 6, 8, 10, and 12? (b) At what times is the vehicle farthest from the charging station? (c) What is the total distance traveled by the vehicle?

y

0 t 1 2 | 4 | 6 8 | 10 | 12

69–70 The velocity function (in mys) is given for a particle moving along a line. Find (a) the displacement and (b) the distance traveled by the particle during the given time interval. 69. vstd −3t 2 5, 0 < t < 3 70. vstd −t 2 2 2t 2 3, 2 < t < 4

is 25,000 L, use the Midpoint Rule to estimate the amount of water in the tank four days later.

3 2000

_1000 r

0 | 1 | 2 | 4 | t 1000

79. The graph of a car’s acceleration astd, measured in mys2, is shown. Use the Midpoint Rule to estimate the increase in the velocity of the car during the six-second time interval.

0 1

2 | 4 | 6 2 3 a

t (seconds)

80. Lake Lanier in Georgia, USA, is a reservoir created by Buford Dam on the Chattahoochee River. The table shows the rate of inflow of water, in cubic meters per second, as measured every morning at 7:30 am by the US Army Corps of Engineers. Use the Midpoint Rule to estimate the amount of water that flowed into Lake Lanier from July 18th, 2013, at 7:30 am to July 26th at 7:30 am.

Day Inflow rate sm3ysd

July 18 149 July 19 181 July 20 72 July 21 120 July 22 85 July 23 108 July 24 70 July 25 74 July 26 85

81. A bacteria population is 4000 at time t −0 and its rate of growth is 1000 2t bacteria per hour after t hours. What is the population after one hour? 82. Shown is the graph of traffic on an Internet service provider’s T1 data line from midnight to 8:00 am. D is the data throughput, measured in megabits per second. Use the Midpoint Rule 71–72 The acceleration function (in mys2 ) and the initial velocity are given for a particle moving along a line. Find (a) the velocity at time t and (b) the distance traveled during the given time interval. 71. astd −t 1 4, vs0d −5, 0 < t < 10

72. astd −2t 1 3, vs0d −24, 0 < t < 3

73. The linear density of a rod of length 4 m is given by  sxd −9 1 2sx measured in kilograms per meter, where x is measured in meters from one end of the rod. Find the total mass of the rod.

74. Water flows from the bottom of a storage tank at a rate of rstd −200 2 4t liters per minute, where 0 < t < 50. Find the amount of water that flows from the tank during the first 10 minutes.

75. The velocity of a car was read from its speedometer at 10-second intervals and recorded in the table. Use the Midpoint Rule to estimate the distance traveled by the car.

t (s) | v skmyhd | t (s) | v skmyhd

0 | 0 | 60 | 90 10 | 61 | 70 | 85 20 | 84 | 80 | 80 30 | 93 | 90 | 76 40 | 89 | 100 | 72 50 82

76. Suppose that a volcano is erupting and readings of the rate rstd at which solid materials are spewed into the atmosphere are given in the table. The time t is measured in seconds and the units for rstd are tonnes (metric tons) per second.

t | 0 | 1 | 2 | 3 | 4 | 5 | 6

rstd | 2 | 10 | 24 | 36 | 46 | 54 | 60

(a) Give upper and lower estimates for the total quantity Qs6d of erupted materials after six seconds. (b) Use the Midpoint Rule to estimate Qs6d.

77. The marginal cost of manufacturing x meter of a certain fabric is C9sxd −3 2 0.01x 1 0.000006x 2 (in dollars per meter). Find the increase in cost if the production level is raised from 2000 meters to 4000 meters.

78. Water flows into and out of a storage tank. A graph of the rate of change rstd of the volume of water in the tank, in liters per day, is shown. If the amount of water in the tank at time t −0

to estimate the total amount of data transmitted during that time period.

0 0.4

4 6 0.8

2 8 D

t (hours)

83. Shown is a graph of the electric power consumption in the New England states (Connecticut, Maine, Massachusetts, New

P

0 | 3 | 6 | 9 | 12 | 15 | 18 | 21 | t 10 12 14 16

Hours past midnight Gigawatts

Source: US Energy Information Administration Hampshire, Rhode Island, and Vermont) for October 22, 2010 (P is measured in gigawatts and t is measured in hours starting at midnight). Use the fact that power is the rate of change of energy to estimate the electric energy used on that day. 84. In 1992 the space shuttle Endeavour was launched on mission STS-49 in order to install a new perigee kick motor in an Intelsat communications satellite. The table gives the velocity data for the shuttle between liftoff and the jettisoning of the solid rocket boosters. (a) Use a graphing calculator or computer to model these data by a third-degree polynomial. (b) Use the model in part (a) to estimate the height reached by the Endeavour, 125 seconds after liftoff.

Event Time (s) Velocity smysd

Launch | 0 | 0 Begin roll maneuver 10 56

End roll maneuver | 15 | 97 Throttle to 89% | 20 | 136 Throttle to 67% | 32 | 226 Throttle to 104% | 59 | 404 Maximum dynamic pressure 62 440

Solid rocket booster separation 125 1265

We sometimes read that the inventors of calculus were Sir Isaac Newton (1642 – 1727) and Gottfried Wilhelm Leibniz (1646 –1716). But we know that the basic ideas behind integration were investigated 2500 years ago by ancient Greeks such as Eudoxus and Archimedes, and methods for finding tangents were pioneered by Pierre Fermat (1601–1665), Isaac Barrow (1630 –1677), and others. Barrow ––who taught at Cambridge and was a major influence on Newton––was the first to understand the inverse relationship between differentiation and integration. What Newton and Leibniz did was to use this relationship, in the form of the Fundamental Theorem of Calculus, in order to develop calculus into a systematic mathematical discipline. It is in this sense that both Newton and Leibniz are credited with the invention of calculus. Search the Internet to find out more about the contributions of these men, and consult one or more of the given references. Write an essay on one of the following three topics. You can include biographical details, but the main thrust of your report should be a description, in some detail, of their methods and notations. In particular, you should consult one of the source books, which give excerpts from the original publications of Newton and Leibniz, translated from Latin to English.

● The Role of Newton in the Development of Calculus ● The Role of Leibniz in the Development of Calculus ● The Controversy between the Followers of Newton and Leibniz over Priority in the Invention of Calculus WRITING PROJECT NEWTON, LEIBNIZ, AND THE INVENTION OF CALCULUS
