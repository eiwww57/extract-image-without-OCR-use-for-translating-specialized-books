# 14.1 Functions of Several Variables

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
