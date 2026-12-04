# 14.4 Tangent Planes and Linear Approximations

31–38 Find the differential of the function. 31. m −p5q3 32. z −x lnsy 2 1 1d 33. z −e22x cos 2t 34. u −sx 2 1 3y 2 35. H −x 2y 4 1 y 3z 5 36. w −xze2y22z2 37. R −  2 cos  38. T − v 1 1 uvw

39. If z −5x 2 1 y 2 and sx, yd changes from s1, 2d to s1.05, 2.1d, compare the values of Dz and dz. 40. If z −x 2 2 xy 1 3y 2 and sx, yd changes from s3, 21d to s2.96, 20.95d, compare the values of Dz and dz.

48. The pressure, volume, and temperature of a mole of an ideal gas are related by the equation PV −8.31T, where P is measured in kilopascals, V in liters, and T in kelvins. Use differentials to find the approximate change in the pressure if the volume increases from 12 L to 12.3 L and the temperature decreases from 310 K to 305 K. 49. If R is the total resistance of three resistors, connected in paral­lel, with resistances R1, R2, R3, then

1 R −1 R1 1 1 R2 1 1 R3

If the resistances are measured in ohms as R1 −25 V, R2 −40 V, and R3 −50 V, with a possible error of 0.5% in each case, estimate the maximum error in the calculated value of R. 50. A model for the surface area of a human body is given by S −0.0072w 0.425h 0.725, where w is the weight (in kilograms), h is the height (in centimeters), and S is measured in square meters. If the errors in measurement of w and h are at most 2%, use differentials to estimate the maximum percentage error in the calculated surface area. 51. In Exercise 14.1.39 and Example 14.3.4, the body mass index of a person was defined as Bsm, hd −myh2, where m is the mass in kilograms and h is the height in meters. (a) What is the linear approximation of Bsm, hd for a child with mass 23 kg and height 1.10 m? (b) If the child’s mass increases by 1 kg and height by 3 cm, use the linear approximation to estimate the new BMI. Compare with the actual new BMI. 52. Suppose you need to know an equation of the tangent plane to a surface S at the point Ps2, 1, 3d. You don’t have an equation for S but you know that the curves r1std −k2 1 3t, 1 2 t 2, 3 2 4t 1 t 2 l r2sud −k1 1 u2, 2u3 2 1, 2u 1 1 l both lie on S. Find an equation of the tangent plane at P. 53. Prove that if f is a function of two variables that is differentiable at sa, bd, then f is continuous at sa, bd. Hint: Show that

lim sDx, Dyd l s0, 0d f sa 1 Dx, b 1 Dyd −f sa, bd

54. (a) The function f sx, yd −H 0 xy x 2 1 y 2 if

if sx, yd ± s0, 0d

sx, yd −s0, 0d was graphed in Figure 4. Show that fxs0, 0d and fys0, 0d both exist but f is not differentiable at s0, 0d. [Hint: Use the result of Exercise 53.] (b) Explain why fx and fy are not continuous at s0, 0d. 41. The length and width of a rectangle are measured as 30 cm and 24 cm, respectively, with an error in measurement of at most 0.1 cm in each. Use differentials to estimate the maximum error in the calculated area of the rectangle.

42. Use differentials to estimate the amount of metal in a closed cylindrical can that is 10 cm high and 4 cm in diameter if the metal in the top and bottom is 0.1 cm thick and the metal in the sides is 0.05 cm thick.

43. Use differentials to estimate the amount of tin in a closed tin can with diameter 8 cm and height 12 cm if the tin is 0.04 cm thick.

44. The base and height of a triangle are measured as 70 cm and 40 cm, respectively. Suppose that each measurement has a possible error of at most « inches. (a) Use differentials to estimate the maximum error in the calculated area of the triangle. (b) What is the estimated maximum error in the area of the triangle if the base and height are measured with errors at most 0.64 cm?

45. The radius of a right circular cylinder is measured as 1 m, and the height is measured as 4 m. Suppose that each measurement has a possible error of at most « feet. (a) Use differentials to estimate the maximum error in the calculated volume of the cylinder. (b) If the computed volume must be accurate to within one cubic foot, determine the largest allowable value of «.

46. The wind-chill index is modeled by the function

W −13.12 1 0.6215T 2 11.37v 0.16 1 0.3965Tv 0.16

where T is the actual temperature sin °Cd and v is the wind speed sin kmyhd. The wind speed is measured as 26 kmyh, with a possible error of 62 kmyh, and the actual temperature is measured as 211°C, with a possible error of 61°C. Use differentials to estimate the maximum error in the calculated value of W due to the measurement errors in T and v.

47. The tension T in the string of the yo-yo in the figure is

T − mtR 2r 2 1 R 2 where m is the mass of the yo-yo and t is acceleration due to gravity. Use differentials to estimate the change in the tension if R is increased from 3 cm to 3.1 cm and r is increased from 0.7 cm to 0.8 cm. Does the tension increase or decrease?

R T

r

Many technological advances have occurred in sports that have contributed to increased athletic performance. One of the best known is the introduction, in 2008, of the Speedo LZR racer. It was claimed that this full-body swimsuit reduced a swimmer’s drag in the water. Figure 1 shows the number of world records broken in men’s and women’s long-course freestyle swimming events from 1990 to 2011.1 The dramatic increase in 2008 when the suit was introduced led people to claim that such suits were a form of technological doping. As a result, all full-body suits were banned from competition starting in 2010.

y

1990 | 1992 | 1994 | 1996 | 1998 | 2000 | 2002 | 2004 | 2006 | 2008 | 2010 2 6 10 14 18 Total number of records broken Women Men

FIGURE 1 Number of world records set in long-course men’s and women’s freestyle swimming event 1990 – 2011

It might be surprising that a simple reduction in drag could have such a big effect on performance. We can gain some insight into this using a simple mathematical model.2 The speed v of an object being propelled through water is given by vsP, Cd −S 2P kCD 1y3

where P is the power being used to propel the object, C is the drag coefficient, and k is a positive constant. Athletes can therefore increase their swimming speeds by increasing their power or reducing their drag coefficients. But how effective is each of these? To compare the effect of increasing power versus reducing drag, we need to somehow compare the two in common units. A frequently used approach is to determine the percentage change in speed that results from a given percentage change in power and in drag. If we work with percentages as fractions, then when power is changed by a fraction x swith x corresponding to 100x percent), P changes from P to P 1 xP. Likewise, if the drag coefficient is changed by a fraction y, this means that it has changed from C to C 1 yC. Finally, the fractional change in speed resulting from both effects is

1 vsP 1 xP, C 1 yCd 2 vsP, Cd vsP, Cd

1. Expression 1 gives the fractional change in speed that results from a change x in power and a change y in drag. Show that this reduces to the function f sx, yd −S 1 1 x 1 1 yD 1y3 2 1

Given the context, what is the domain of f? APPLIED PROJECT THE SPEEDO LZR RACER

1. L. Foster et al., “Influence of Full Body Swimsuits on Competitive Performance,” Procedia Engineering 34 (2012): 712–17. 2. Adapted from http://plus.maths.org/content/swimming.
