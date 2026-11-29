# 2.8 The Derivative as a Function

SECTION 2.8 The Derivative as a Function The Derivative as a Function ■ The Derivative Function In the preceding section we considered the derivative of a function f at a fixed number a: f9sad −lim h l 0 fsa 1 hd 2 fsad h Here we change our point of view and let the number a vary. If we replace a in Equation 1 by a variable x, we obtain f9sxd −lim h l 0 fsx 1 hd 2 fsxd h Given any number x for which this limit exists, we assign to x the number f9sxd. So we can regard f9 as a new function, called the derivative of f and defined by Equation 2. We know that the value of f9 at x, f9sxd, can be interpreted geometrically as the slope of the tangent line to the graph of f at the point sx, fsxdd. The function f9 is called the derivative of f because it has been “derived” from f by the limiting operation in Equation 2. The domain of f9 is the set hx | f9sxd existsj and may be smaller than the domain of f. EXAMPLE 1 The graph of a function f is given in Figure 1. Use it to sketch the graph of the derivative f9. y y=ƒ 2.8 FIGURE 1

2. Howard Eves, An Introduction to the History of Mathematics, 6th ed. (New York: Saunders, 1990), pp. 391, 395.

3. Morris Kline, Mathematical Thought from Ancient to Modern Times (New York: Oxford University Press, 1972), pp. 344, 346.

4. Uta Merzbach and Carl Boyer, A History of Mathematics, 3rd ed. (Hoboken, NJ: Wiley, 2011), pp. 323, 356.

# CHAPTER 2    Limits and Derivatives

SOLUTION We can estimate the value of the derivative at any value of x by drawing the tangent at the point sx, fsxdd and estimating its slope. For instance, for x −3 we draw a tangent at P in Figure 2 and estimate its slope to be about 22 3. (We have drawn a triangle to help estimate the slope.) Thus f9s3d < 22 3 < 20.67 and this allows us to plot the point P9s3, 20.67d on the graph of f9 directly beneath P. (The slope of the graph of f becomes the y-value on the graph of f9.) m=0 Pª(3, _0.67) y B A P y=ƒ y Aª Bª Cª y=fª(x) mÅ_ 2 m=_1 m=0 m=1 Dª The slope of the tangent drawn at A appears to be about 21, so we plot the point A9 with a y-value of 21 on the graph of f9 (directly beneath A). The tangents at B and D are horizontal, so the derivative is 0 there and the graph of f9 crosses the x-axis (where y −0) at the points B9 and D9, directly beneath B and D. Between B and D, the graph of f is steepest at C and the tangent line there appears to have slope 1, so the largest value of f9sxd between B9 and D9 is 1 (at C9). Notice that between B and D the tangents have positive slope, so f9sxd is positive there. (The graph of f9 is above the x-axis.) But to the right of D the tangents have negative slope, so f9sxd is negative there. (The graph of f9 is below the x-axis.) n EXAMPLE 2 (a) If fsxd −x 3 2 x, find a formula for f9sxd. (b) Illustrate this formula by comparing the graphs of f and f9. SOLUTION (a) When using Equation 2 to compute a derivative, we must remember that the variable FIGURE 2

SECTION 2.8 The Derivative as a Function is h and that x is temporarily regarded as a constant during the calculation of the limit.

f9sxd −lim h l 0 fsx 1 hd 2 fsxd h −lim h l 0 fsx 1 hd3 2 sx 1 hdg 2 fx 3 2 xg h

−lim h l 0 x 3 1 3x 2h 1 3xh 2 1 h 3 2 x 2 h 2 x 3 1 x h

−lim h l 0 3x 2h 1 3xh 2 1 h 3 2 h h

−lim h l 0 s3x 2 1 3xh 1 h 2 2 1d −3x 2 2 1 (b) We use a calculator to graph f and f9 in Figure 3. Notice that f9sxd −0 when f has horizontal tangents and f9sxd is positive when the tangents have positive slope. So these graphs serve as a check on our work in part (a). n EXAMPLE 3 If fsxd −sx , find the derivative of f. State the domain of f9. SOLUTION f9sxd −lim h l 0 fsx 1 hd 2 fsxd h −lim h l 0 sx 1 h 2 sx h −lim h l 0 S sx 1 h 2 sx h ? sx 1 h 1 sx sx 1 h 1 sx D (Rationalize the numerator.) −lim h l sx 1 hd 2 x h(sx 1 h 1 sx ) −lim h l h h(sx 1 h 1 sx ) −lim h l sx 1 h 1 sx − sx 1 sx − 2sx We see that f9sxd exists if x . 0, so the domain of f9 is s0, `d. This is slightly smaller than the domain of f, which is f0, `d. n Let’s check to see that the result of Example 3 is reasonable by looking at the graphs of f and f9 in Figure 4. When x is close to 0, sx is also close to 0, so f9sxd −1y(2sx ) is very large and this corresponds to the steep tangent lines near s0, 0d in Figure 4(a) and the large values of f9sxd just to the right of 0 in Figure 4(b). When x is large, f9sxd is very small and this corresponds to the flatter tangent lines at the far right of the graph of f and the horizontal asymptote of the graph of f9. (a) ƒ=œ„x y 2œ„x (b) fª(x)= y FIGURE 3 _2 _2 _2 _2 f fª FIGURE 4

# CHAPTER 2    Limits and Derivatives

EXAMPLE 4 Find f9 if fsxd −1 2 x 2 1 x . SOLUTION f9sxd −lim h l 0 fsx 1 hd 2 fsxd h − lim h l 0 1 2 sx 1 hd 2 1 sx 1 hd 2 1 2 x 2 1 x h − lim h l 0 s1 2 x 2 hds2 1 xd 2 s1 2 xds2 1 x 1 hd hs2 1 x 1 hds2 1 xd − lim h l 0 s2 2 x 2 2h 2 x 2 2 xhd 2 s2 2 x 1 h 2 x 2 2 xhd hs2 1 x 1 hds2 1 xd − lim h l 0 23h hs2 1 x 1 hds2 1 xd − lim h l 0 s2 1 x 1 hds2 1 xd −2 s2 1 xd2  n ■ Other Notations If we use the traditional notation y −fsxd to indicate that the independent variable is x and the dependent variable is y, then some common alternative notations for the derivative are as follows: f9sxd −y9 −dy dx −df dx −d dx fsxd −Dfsxd −Dx fsxd The symbols D and dydx are called differentiation operators because they indicate the operation of differentiation, which is the process of calculating a derivative. The symbol dyydx, which was introduced by Leibniz, should not be regarded as a ratio (for the time being); it is simply a synonym for f9sxd. Nonetheless, it is a very useful and suggestive notation, especially when used in conjunction with increment notation. Referring to Equation 2.7.6, we can rewrite the definition of derivative in Leibniz notation in the form dy dx −lim Dx l 0 Dy If we want to indicate the value of a derivative dyydx in Leibniz notation at a specific number a, we use the notation dy dx Z x−a or dy dxG x−a which is a synonym for f9sad. The vertical bar means “evaluate at.”

a b 2 c e −ad 2 bc bd e Leibniz Gottfried Wilhelm Leibniz was born in Leipzig in 1646 and studied law, theology, philosophy, and mathematics at the university there, graduating with a bachelor’s degree at age 17. After earning his doctorate in law at age 20, Leibniz entered the diplomatic service and spent most of his life traveling to the capitals of Europe on political missions. In particular, he worked to avert a French military threat against Germany and attempted to reconcile the Catholic and Protestant churches. His serious study of mathematics did not begin until 1672 while he was on a diplomatic mission in Paris. There he built a calculating machine and met scientists, like Huygens, who directed his attention to the latest develop­ments in mathematics and science. Leibniz sought to develop a symbolic logic and system of notation that would simplify logical reasoning. In particular, the version of calculus that he published in 1684 established the notation and the rules for finding derivatives that we use today. Unfortunately, a dreadful priority dispute arose in the 1690s between the followers of Newton and those of Leibniz as to who had invented calculus firs . Leibniz was even accused of plagiarism by members of the Royal Society in England. The truth is that each man invented calculus independently. Newton arrived at his version of calculus first bu , because of his fear of controversy, did not publish it immediately. So Leibniz’s 1684 account of calculus was the first o be published. Definition A function f is differentiable at a if f9sad exists. It is differentiable on an open interval sa, bd [or sa, `d or s2`, ad or s2`, `d] if it is differentiable at every number in the interval.

SECTION 2.8 The Derivative as a Function EXAMPLE 5 Where is the function fsxd −|x| differentiable? SOLUTION If x . 0, then |x| −x and we can choose h small enough that x 1 h . 0 and hence |x 1 h| −x 1 h. Therefore, for x . 0, we have f9sxd −lim h l 0 |x 1 h| 2 |x| h −lim h l 0 sx 1 hd 2 x h −lim h l 0 h h −lim h l 0 1 −1 and so f is differentiable for any x . 0. Similarly, for x , 0 we have |x| −2x and h can be chosen small enough that x 1 h , 0 and so |x 1 h| −2sx 1 hd. Therefore, for x , 0, f9sxd −lim h l 0 |x 1 h| 2 |x| h −lim h l 0 2sx 1 hd 2 s2xd h − lim h l 0 2h h −lim h l 0 s21d −21 and so f is differentiable for any x , 0. For x −0 we have to investigate f9s0d −lim h l 0 fs0 1 hd 2 fs0d h −lim h l 0 |0 1 h| 2 |0| h −lim hl0 |h| h (if it exists) Let’s compute the left and right limits separately: h l h −lim h l 01 h h −lim h l 01 1 −1 and h l h −lim h l 02 2h h −lim h l 02 s21d −21 Since these limits are different, f9s0d does not exist. Thus f is differentiable at all x except 0. A formula for f9 is given by f9sxd −H if x . 0 if x , 0 and its graph is shown in Figure 5(b). The fact that f9s0d does not exist is reflected geometrically in the fact that the curve y −|x| does not have a tangent line at s0, 0d. [See Figure 5(a).] n Both continuity and differentiability are desirable properties for a function to have. The following theorem shows how these properties are related. 4 Theorem If f is differentiable at a, then f is continuous at a. FIGURE 5 y _1 y (a) y=ƒ=| x | (b) y=fª(x)

# CHAPTER 2    Limits and Derivatives

PROOF To prove that f is continuous at a, we have to show that lim x l a fsxd −fsad. We will do this by showing that the difference fsxd 2 fsad approaches 0. The given information is that f is differentiable at a, that is, f9sad −lim x l a fsxd 2 fsad x 2 a exists (see Equation 2.7.5). To connect the given and the unknown, we divide and multiply fsxd 2 fsad by x 2 a (which we can do when x ± a): fsxd 2 fsad − fsxd 2 fsad x 2 a sx 2 ad Thus, using Limit Law 4, we can write x l a f fsxd 2 fsadg −lim x l a fsxd 2 fsad x 2 a sx 2 ad −lim x l a fsxd 2 fsad x 2 a ? lim x l a sx 2 ad −f9sad ? 0 −0 To use what we have just proved, we start with fsxd and add and subtract fsad: x l a fsxd −lim x l a f fsad 1 s fsxd 2 fsaddg −lim x l a fsad 1 lim x l a f fsxd 2 fsadg −fsad 1 0 −fsad Therefore f is continuous at a. ■ NOTE The converse of Theorem 4 is false; that is, there are functions that are continuous but not differentiable. For instance, the function fsxd −|x| is continuous at 0 because x l 0 fsxd −lim x l 0 |x| −0 −fs0d (See Example 2.3.7.) But in Example 5 we showed that f is not differentiable at 0. ■ How Can a Function Fail To Be Differentiable? We saw that the function y −|x| in Example 5 is not differentiable at 0 and Figure 5(a) shows that its graph changes direction abruptly when x −0. In general, if the graph of a function f has a “corner” or “kink” in it, then the graph of f has no tangent at this point and f is not differentiable there. [In trying to compute f9sad, we find that the left and right limits are different.] Theorem 4 gives another way for a function not to have a derivative. It says that if f is not continuous at a, then f is not differentiable at a. So at any discontinuity (for instance, a jump discontinuity) f fails to be differentiable. PS An important aspect of problem solving is trying to find a connection between the given and the unknown. See Step 2 (Think of a Plan) in Principles of Problem Solving following Chapter 1.

SECTION 2.8 The Derivative as a Function A third possibility is that the curve has a vertical tangent line when x −a; that is, f is continuous at a and x l a | f9sxd| −` This means that the tangent lines become steeper and steeper as x l a. Figure 6 shows one way that this can happen; Figure 7(c) shows another. Figure 7 illustrates the three possibilities that we have discussed. (a) A corner (c) A vertical tangent (b) A discontinuity y a y a y a A graphing calculator or computer provides another way of looking at differentiability. If f is differentiable at a, then when we zoom in toward the point sa, fsadd the graph straightens out and appears more and more like a line. (See Figure 8. We saw a specific example of this in Figure 2.7.2.) But no matter how much we zoom in toward a point like the ones in Figures 6 and 7(a), we can’t eliminate the sharp point or corner (see Figure 9). y a y a FIGURE 8 f is differentiable at a. FIGURE 9 f is not differentiable at a. ■ Higher Derivatives If f is a differentiable function, then its derivative f9 is also a function, so f9 may have a derivative of its own, denoted by s f9d9 −f 0. This new function f 0 is called the second derivative of f because it is the derivative of the derivative of f. Using Leibniz notation, we write the second derivative of y −fsxd as dx S dy dxD − d 2y dx 2 derivative of first derivative second derivative FIGURE 6 vertical tangent line y a FIGURE 7 Three ways for f not to be differentiable at a

# CHAPTER 2    Limits and Derivatives

EXAMPLE 6 If fsxd −x 3 2 x, find and interpret f 0sxd. SOLUTION In Example 2 we found that the first derivative is f9sxd −3x 2 2 1. So the second derivative is f99sxd −s f9d9sxd −lim h l 0 f9sx 1 hd 2 f9sxd h −lim h l 0 f3sx 1 hd2 2 1g 2 f3x 2 2 1g h −lim h l 0 3x 2 1 6xh 1 3h2 2 1 2 3x 2 1 1 h −lim h l 0 s6x 1 3hd −6x The graphs of f, f9, and f 0 are shown in Figure 10. f · fª f 1.5 _2 _1.5 We can interpret f 0sxd as the slope of the curve y −f9sxd at the point sx, f 9sxdd. In other words, it is the rate of change of the slope of the original curve y −fsxd. Notice from Figure 10 that f 0sxd is negative when y −f9sxd has negative slope and positive when y −f9sxd has positive slope. So the graphs serve as a check on our calculations. n In general, we can interpret a second derivative as a rate of change of a rate of change. The most familiar example of this is acceleration, which we define as follows. If s −sstd is the position function of an object that moves in a straight line, we know that its first derivative represents the velocity vstd of the object as a function of time: vstd −s9std −ds dt The instantaneous rate of change of velocity with respect to time is called the acceleration astd of the object. Thus the acceleration function is the derivative of the velocity function and is therefore the second derivative of the position function: astd −v9std −s0std or, in Leibniz notation, a −dv dt −d 2s dt 2 Acceleration is the change in velocity you feel when speeding up or slowing down in a car. The third derivative f - is the derivative of the second derivative: f-−s f 0d9. So f -sxd can be interpreted as the slope of the curve y −f 0sxd or as the rate of change of f 0sxd. If y −fsxd, then alternative notations for the third derivative are y- −f -sxd −d dx S d 2y dx 2D −d 3y dx 3 FIGURE 10

SECTION 2.8 The Derivative as a Function 2.8 Exercises 1–2 Use the given graph to estimate the value of each derivative. Then sketch the graph of f 9. 1. (a) f 9s0d (b) f 9s1d (c) f 9s2d (d) f 9s3d

(e) f 9s4d (f ) f 9s5d (g) f 9s6d (h) f 9s7d y y=ƒ 2. (a) f 9s23d (b) f 9s22d (c) f 9s21d

(d) f 9s0d (e) f 9s1d (f ) f 9s2d

(g) f 9s3d y y=ƒ We can also interpret the third derivative physically in the case where the function is the position function s −sstd of an object that moves along a straight line. Because s-−ss0d9 −a9, the third derivative of the position function is the derivative of the acceleration function and is called the jerk: j −da dt −d 3s dt 3 Thus the jerk j is the rate of change of acceleration. It is aptly named because a large jerk means a sudden change in acceleration, which causes an abrupt movement. The differentiation process can be continued. The fourth derivative f + is usually denoted by f s4d. In general, the nth derivative of f is denoted by f snd and is obtained from f by differentiating n times. If y −fsxd, we write y snd −f sndsxd −d ny dx n EXAMPLE 7 If fsxd −x3 2 x, find f -sxd and f s4dsxd. SOLUTION In Example 6 we found that f 0sxd −6x. The graph of the second derivative has equation y −6x and so it is a straight line with slope 6. Since the derivative f -sxd is the slope of f 0sxd, we have f -sxd −6 for all values of x. So f- is a constant function and its graph is a horizontal line. Therefore, for all values of x,

f s4dsxd −0 n We have seen that one application of second and third derivatives occurs in analyzing the motion of objects using acceleration and jerk. We will investigate another application of second derivatives in Section 4.3, where we show how knowledge of f 0 gives us information about the shape of the graph of f. In Chapter 11 we will see how second and higher derivatives enable us to represent functions as sums of infinite series.

# CHAPTER 2    Limits and Derivatives

3. Match the graph of each function in (a) – (d) with the graph of its derivative in I–IV. Give reasons for your choices. y y y y (b) (a) (c) (d) y y y y 4–11 Trace or copy the graph of the given function f. (Assume that the axes have equal scales.) Then use the method of Example 1 to sketch the graph of f 9 below it. 4. y

5. y 6. y

7. y 8. y

9. y 10. y

11. y 12. Shown is the graph of the population function Pstd for yeast cells in a laboratory culture. Use the method of Example 1 to graph the derivative P9std. What does the graph of P9 tell us about the yeast population? (yeast cells) t (hours) P 13. A rechargeable battery is plugged into a charger. The graph shows Cstd, the percentage of full capacity that the battery reaches as a function of time t elapsed (in hours).

(a) What is the meaning of the derivative C9std?

(b) Sketch the graph of C9std. What does the graph tell you? t (hours) Percentage of full charge 14. The graph (from the US Department of Energy) shows how driving speed affects gas mileage. Fuel economy F is measured in liters per 100 km and speed v is measured in kilometers per hour.

(a) What is the meaning of the derivative F9svd?

(b) Sketch the graph of F9svd.

SECTION 2.8 The Derivative as a Function 21–32 Find the derivative of the function using the definition of derivative. State the domain of the function and the domain of its derivative. 21. f sxd −3x 2 8 22. f sxd −mx 1 b 23. f std −2.5t 2 1 6t 24. f sxd −4 1 8x 2 5x 2 25. As pd −4p 3 1 3p 26. Fstd −t 3 2 5t 1 1 27. f sxd − x 2 2 4 28. Fsvd − v 1 2 29. tsud −u 1 1 4u 2 1 30. f sxd −x 4 31. f sxd − s1 1 x 32. tsxd − 1 1 sx 33. (a) Sketch the graph of f sxd −1 1 sx 1 3 by starting with the graph of y −sx and using the transformations of Sec­tion 1.3.

(b) Use the graph from part (a) to sketch the graph of f 9.

(c) Use the definition of a derivative to find f 9sxd. What are the domains of f and f 9?

(d) Graph f 9 and compare with your sketch in part (b). 34. (a) If f sxd −x 1 1yx, find f 9sxd.

(b) Check to see that your answer to part (a) is reasonable by comparing the graphs of f and f 9. 35. (a) If f sxd −x 4 1 2x, find f 9sxd.

(b) Check to see that your answer to part (a) is reasonable by comparing the graphs of f and f 9. 36. The table gives the number Nstd, measured in thousands, of minimally invasive cosmetic surgery procedures performed in the United States for various years t. t Nstd (thousands) 5,500 4,897 7,470 9,138 10,897 11,561 13,035 13,945 Source: American Society of Plastic Surgeons

(a) What is the meaning of N9std? What are its units?

(b) Construct a table of estimated values for N9std.

(c) Graph N and N9.

(d) How would it be possible to get more accurate values for N9std? ; ; ;

(c) At what speed should you drive if you want to save on gas? √ (km/h) F (L/100 km) 15. The graph shows how the average surface water temperature f of Lake Michigan varies over the course of a year (where t is measured in months with t −0 corresponding to January 1). The average was calculated from data obtained over a 20-year period ending in 2011. Sketch the graph of the derivative function f 9. When is f 9std largest? f t (months) (°C) 16–18 Make a careful sketch of the graph of f and below it sketch the graph of f 9 in the same manner as in Exercises 4 –11. Can you guess a formula for f 9sxd from its graph? 16. f sxd −sin x 17. f sxd −e x 18. f sxd −ln x 19. Let f sxd −x 2.

(a) Estimate the values of f 9s0d, f 9( 1 2), f 9s1d, and f 9s2d by zooming in on the graph of f.

(b) Use symmetry to deduce the values of f 9(21 2), f 9s21d, and f 9s22d.

(c) Use the results from parts (a) and (b) to guess a formula for f 9sxd.

(d) Use the definition of derivative to prove that your guess in part (c) is correct. 20. Let f sxd −x 3.

(a) Estimate the values of f 9s0d, f 9( 1 2), f 9s1d, f 9s2d, and f 9s3d by zooming in on the graph of f.

(b) Use symmetry to deduce the values of f 9(21 2), f 9s21d, f 9s22d, and f 9s23d.

(c) Use the values from parts (a) and (b) to graph f 9.

(d) Guess a formula for f 9sxd.

(e) Use the definition of derivative to prove that your guess in part (d) is correct. ; ;

# CHAPTER 2    Limits and Derivatives

37. The table gives the height as time passes of a typical pine tree grown for lumber at a managed site. Tree age (years) Height (meters) Source: Arkansas Forestry Commission If Hstd is the height of the tree after t years, construct a table of estimated values for H9 and sketch its graph. 38. Water temperature affects the growth rate of brook trout. The table shows the amount of weight gained by brook trout after 24 days in various water temperatures. Temperature (°C) 15.5 17.7 20.0 22.4 24.4 Weight gained (g) 37.2 31.0 19.8 9.7 29.8 If Wsxd is the weight gain at temperature x, construct a table of estimated values for W9 and sketch its graph. What are the units for W9sxd? Source: Adapted from J. Chadwick Jr., “Temperature Effects on Growth and Stress Physiology of Brook Trout: Implications for Climate Change Impacts on an Iconic Cold-Water Fish.” Masters Theses. Paper 897. 2012. scholarworks.umass.edu/theses/897. 39. Let P represent the percentage of a city’s electrical power that is produced by solar panels t years after January 1, 2020.

(a) What does dPydt represent in this context?

(b) Interpret the statement dP dt Z t −2 −3.5 40. Suppose N is the number of people in the United States who travel by car to another state for a vacation in a year when the average price of gasoline is p dollars per liter. Do you expect dNydp to be positive or negative? Explain. 41–44 The graph of f is given. State, with reasons, the numbers at which f is not differentiable. 41. _2 y 42. y _2 43. y

44. _2 4 x y 45. Graph the function f sxd −x 1 s| x| . Zoom in repeatedly, first toward the point (21, 0) and then toward the origin. What is different about the behavior of f in the vicinity of these two points? What do you conclude about the differentiability of f ? 46. Zoom in toward the points (1, 0), (0, 1), and (21, 0) on the graph of the function tsxd −sx 2 2 1d2y3. What do you notice? Account for what you see in terms of the differen­ tiability of t. 47–48 The graphs of a function f and its derivative f 9 are shown. Which is bigger, f 9s21d or f 99s1d ? 47. y 48. y 49. The figure shows the graphs of f, f 9, and f 0. Identify each curve, and explain your choices. y a b ; ;

SECTION 2.8 The Derivative as a Function 56. (a) The graph of a position function of a car is shown, where s is measured in meters and t in seconds. Use it to graph the velocity and acceleration of the car. What is the acceleration at t −10 seconds? t s

(b) Use the acceleration curve from part (a) to estimate the jerk at t −10 seconds. What are the units for jerk? 57. Let f sxd −s 3 x .

(a) If a ± 0, use Equation 2.7.5 to find f 9sad.

(b) Show that f 9s0d does not exist.

(c) Show that y −s 3 x has a vertical tangent line at s0, 0d. (Recall the shape of the graph of f. See Figure 1.2.13.) 58. (a) If tsxd −x 2y3, show that t9s0d does not exist.

(b) If a ± 0, find t9sad.

(c) Show that y −x 2y3 has a vertical tangent line at s0, 0d.

(d) Illustrate part (c) by graphing y −x 2y3. 59. Show that the function f sxd −| x 2 6| is not differentiable at 6. Find a formula for f 9 and sketch its graph. 60. Where is the greatest integer function f sxd −v x b not differentiable? Find a formula for f 9 and sketch its graph. 61. (a) Sketch the graph of the function f sxd −x| x|.

(b) For what values of x is f differentiable?

(c) Find a formula for f 9. 62. (a) Sketch the graph of the function tsxd −x 1 | x|.

(b) For what values of x is t differentiable?

(c) Find a formula for t9. 63. Derivatives of Even and Odd Functions Recall that a function f is called even if f s2xd −f sxd for all x in its domain and odd if f s2xd −2f sxd for all such x. Prove each of the following.

(a) The derivative of an even function is an odd function.

(b) The derivative of an odd function is an even function. 64–65 Left- and Right-Hand Derivatives The left-hand and right-hand derivatives of f at a are defined by f 92sad −lim h l 02 f sa 1 hd 2 f sad h and f 91sad −lim h l 01 f sa 1 hd 2 f sad h if these limits exist. Then f 9sad exists if and only if these onesided derivatives exist and are equal. ; 50. The figure shows graphs of f, f 9, f 0, and f -. Identify each curve, and explain your choices. y a b c d 51. The figure shows the graphs of three functions. One is the position function of a car, one is the velocity of the car, and one is its acceleration. Identify each curve, and explain your choices. t y a b 52. The figure shows the graphs of four functions. One is the position function of a car, one is the velocity of the car, one is its acceleration, and one is its jerk. Identify each curve, and explain your choices. t y a b 53–54 Use the definition of a derivative to find f 9sxd and f 0sxd. Then graph f, f 9, and f 0 on a common screen and check to see if your answers are reasonable. 53. f sxd −3x 2 1 2x 1 1 54. f sxd −x 3 2 3x 55. If f sxd −2x 2 2 x3, find f 9sxd, f 0sxd, f -sxd, and f s4dsxd. Graph f, f 9, f 0, and f - on a common screen. Are the graphs consistent with the geometric interpretations of these derivatives? ; ;

# CHAPTER 2    Limits and Derivatives

64. Find f 92s0d andf 91s0d for the given function f. Is f differentiable at 0?

(a) fsxd −H if x < 0 if x . 0

(b) fsxd −H if x < 0 x 2 if x . 0 65. Let fsxd − if x < 0 5 2 x if 0 , x , 4 5 2 x if x > 4

(a) Find f 92s4d and f 91s4d.

(b) Sketch the graph of f.

(c) Where is f discontinuous?

(d) Where is f not differentiable? 66. When you turn on a hot-water faucet, the temperature T of the water depends on how long the water has been running. In Example 1.1.4 we sketched a possible graph of T as a function of the time t that has elapsed since the faucet was turned on.

(a) Describe how the rate of change of T with respect to t varies as t increases.

(b) Sketch a graph of the derivative of T. 67. Nick starts jogging and runs faster and faster for 3 mintues, then he walks for 5 minutes. He stops at an intersection for 2 minutes, runs fairly quickly for 5 minutes, then walks for 4 minutes.

(a) Sketch a possible graph of the distance s Nick has covered after t minutes.

(b) Sketch a graph of dsydt. 68. Let be the tangent line to the parabola y −x 2 at the point s1, 1d. The angle of inclination of is the angle

that makes with the positive direction of the x-axis. Calculate correct to the nearest degree. REVIEW CONCEPT CHECK 1. Explain what each of the following means and illustrate with a sketch.

(a) lim x l a f sxd −L (b) lim x l a1 f sxd −L (c) lim x l a2 f sxd −L

(d) lim x l a f sxd −` (e) lim xl` f sxd −L 2. Describe several ways in which a limit can fail to exist. Illustrate with sketches. 3. State the following Limit Laws.

(a) Sum Law

(b) Difference Law

(c) Constant Multiple Law

(d) Product Law

(e) Quotient Law

(f ) Power Law

(g) Root Law 4. What does the Squeeze Theorem say? 5. (a) What does it mean to say that the line x −a is a vertical asymptote of the curve y −f sxd? Draw curves to illustrate the various possibilities.

(b) What does it mean to say that the line y −L is a horizontal asymptote of the curve y −f sxd? Draw curves to illustrate the various possibilities. 6. Which of the following curves have vertical asymptotes? Which have horizontal asymptotes?

(a) y −x 4 (b) y −sin x (c) y −tan x

(d) y −tan21x (e) y −e x (f ) y −ln x

(g) y −1yx (h) y −sx 7. (a) What does it mean for f to be continuous at a?

(b) What does it mean for f to be continuous on the interval s2`, `d? What can you say about the graph of such a function? 8. (a) Give examples of functions that are continuous on f21, 1g.

(b) Give an example of a function that is not continuous on f0, 1g. 9. What does the Intermediate Value Theorem say? 10. Write an expression for the slope of the tangent line to the curve y −f sxd at the point sa, f sadd. 11. Suppose an object moves along a straight line with position f std at time t. Write an expression for the instantaneous velocity of the object at time t −a. How can you interpret this velocity in terms of the graph of f ? Answers to the Concept Check are available at StewartCalculus.com.

# CHAPTER 2    Review

14. Define the second derivative of f. If f std is the position function of a particle, how can you interpret the second derivative? 15. (a) What does it mean for f to be differentiable at a?

(b) What is the relation between the differentiability and continuity of a function?

(c) Sketch the graph of a function that is continuous but not differentiable at a −2. 16. Describe several ways in which a function can fail to be differentiable. Illustrate with sketches. 12. If y −f sxd and x changes from x1 to x2, write expressions for the following.

(a) The average rate of change of y with respect to x over the interval fx1, x2g

(b) The instantaneous rate of change of y with respect to x at x −x1 13. Define the derivative f 9sad. Discuss two ways of interpreting this number. Determine whether the statement is true or false. If it is true, explain why. If it is false, explain why or give an example that disproves the statement. 1. lim x l 4 S 2x x 2 4 2 x 2 4D −lim x l 2x x 2 4 2 lim x l x 2 4 2. lim x l 1 x 2 1 6x 2 7 x 2 1 5x 2 6 − x l 1 sx 2 1 6x 2 7d x l 1 sx 2 1 5x 2 6d 3. lim x l 1 x 2 3 x 2 1 2x 2 4 − x l 1 sx 2 3d x l 1 sx 2 1 2x 2 4d 4. x 2 2 9 x 2 3 −x 1 3 5. lim x l 3 x 2 2 9 x 2 3 −lim x l 3 sx 1 3d 6. If limx l 5 f sxd −2 and limx l 5 tsxd −0, then limx l 5 f f sxdytsxdg does not exist. 7. If lim x l5 f sxd −0 and limx l 5 tsxd −0, then limx l 5 f f sxdytsxdg does not exist. 8. If neither limx l a f sxd nor limx l a tsxd exists, then limx l a f f sxd 1 tsxdg does not exist. 9. If limx l a f sxd exists but limx l a tsxd does not exist, then limx l a f f sxd 1 tsxdg does not exist. 10. If p is a polynomial, then limx l b psxd −psbd. 11. If limx l 0 f sxd −` and limx l 0 tsxd −`, then limx l 0 f f sxd 2 tsxdg −0. 12. A function can have two different horizontal asymptotes. 13. If f has domain f0, `d and has no horizontal asymptote, then lim x l ` f sxd −` or lim x l ` f sxd −2`. 14. If the line x −1 is a vertical asymptote of y −f sxd, then f is not defined at 1. 15. If f s1d . 0 and f s3d , 0, then there exists a number c between 1 and 3 such that f scd −0. 16. If f is continuous at 5 and f s5d −2 and f s4d −3, then lim x l 2 f s4x 2 2 11d −2. 17. If f is continuous on f21, 1g and f s21d −4 and f s1d −3, then there exists a number r such that | r| , 1 and f srd −. 18. Let f be a function such that lim x l 0 f sxd −6. Then there exists a positive number such that if 0 , | x| , , then | f sxd 2 6| , 1. 19. If f sxd . 1 for all x and lim x l 0 f sxd exists, then lim x l 0 f sxd . 1. 20. If f is continuous at a, then f is differentiable at a. 21. If f 9srd exists, then lim x l r f sxd −f srd. 22. d 2y dx 2 −S dy 23. The equation x 10 2 10x 2 1 5 −0 has a solution in the interval s0, 2d. 24. If f is continuous at a, so is | f |. 25. If | f | is continuous at a, so is f. 26. If f is differentiable at a, so is | f |. TRUE-FALSE QUIZ

# CHAPTER 2    Limits and Derivatives

1. The graph of f is given. y

(a) Find each limit, or explain why it does not exist.

(i) lim x l 21 f sxd (ii) x l 231 f sxd (iii) lim x l 23 f sxd

(iv) lim x l 4 f sxd (v) lim x l 0 f sxd (vi) lim x l 22 f sxd

(vii) lim x l ` f sxd (viii) lim x l 2` f sxd

(b) State the equations of the horizontal asymptotes.

(c) State the equations of the vertical asymptotes.

(d) At what numbers is f discontinuous? Explain. 2. Sketch the graph of a function f that satisfies all of the following conditions:

x l 2` f sxd −22, lim x l ` f sxd −0, lim x l 23 f sxd −`,

x l 32 f sxd −2`, lim x l 31 f sxd −2,

f is continuous from the right at 3 3–20 Find the limit. 3. lim x l 0 cossx 3 1 3xd 4. lim x l x 2 2 9 x 2 1 2x 2 3 5. lim x l x 2 2 9 x 2 1 2x 2 3 6. lim x l x 2 2 9 x 2 1 2x 2 3 7. lim h l 0 sh 2 1d3 1 1 h

8. lim t l 2 t 2 2 4 t 3 2 8 9. lim r l sr sr 2 9d4 10. lim v l 41 4 2 v | 4 2 v| 11. lim r l 21 r 2 2 3r 2 4 4r 2 1 r 2 3 12. lim t l 5 3 2 st 1 4 t 2 5 13. lim x l ` sx 2 2 9 2x 2 6 14. x l 2` sx 2 2 9 2x 2 6 15. lim x l 2 lnssin xd 16. x l 2` 1 2 2x 2 2 x 4 5 1 x 2 3x 4 17. lim x l ` (sx 2 1 4x 1 1 2 x) 18. lim x l ` e x2x 2 19. lim x l 01 tan21s1yxd 20. lim x l 1 S x 2 1 1 x 2 2 3x 1 2D 21–22 Use graphs to discover the asymptotes of the curve. Then prove what you have discovered. 21. y −cos2x x 2 22. y −sx 2 1 x 1 1 2 sx 2 2 x 23. If 2x 2 1 < f sxd < x 2 for 0 , x , 3, find lim x l1 f sxd. 24. Prove that lim x l 0 x 2 coss1yx 2d −0. 25–28 Prove the statement using the precise definition of a limit. 25. lim x l 2 s14 2 5xd −4 26. lim x l 0 s 3 x −0 27. lim x l 2 sx 2 2 3xd −22 28. lim x l sx 2 4 −` 29. Let fsxd −H s2x 3 2 x sx 2 3d2 if x , 0 if 0 < x , 3 if x . 3

(a) Evaluate each limit, if it exists. (i) x l 01 f sxd (ii) x l 02 f sxd (iii) lim x l 0 f sxd (iv) x l 32 f sxd (v) x l 31 f sxd (vi) lim x l 3 f sxd

(b) Where is f discontinuous?

(c) Sketch the graph of f. 30. Let tsxd − 2x 2 x 2 2 2 x x 2 4

if 0 < x < 2 if 2 , x < 3 if 3 , x , 4 if x > 4

(a) For each of the numbers 2, 3, and 4, determine whether t is continuous from the left, continuous from the right, or continuous at the number.

(b) Sketch the graph of t. 31–32 Show that the function is continuous on its domain. State the domain. 31. hsxd −xesin x 32. tsxd −sx 2 2 9 x 2 2 2 33–34 Use the Intermediate Value Theorem to show that there is a solution of the equation in the given interval. 33. x 5 2 x 3 1 3x 2 5 −0, s1, 2d 34. cossx −e x 2 2, s0, 1d ; EXERCISES

# CHAPTER 2    Review

44. y 45–46 Find the derivative of f using the definition of a derivative. What is the domain of f 9? 45. f sxd −2 x 2 46. f std − st 1 1 47. (a) If f sxd −s3 2 5x , use the definition of a derivative to find f 9sxd.

(b) Find the domains of f and f 9.

(c) Graph f and f 9 on a common screen. Compare the graphs to see whether your answer to part (a) is reasonable. 48. (a) Find the asymptotes of the graph of f sxd −4 2 x 3 1 x and use them to sketch the graph.

(b) Use your graph from part (a) to sketch the graph of f 9.

(c) Use the definition of a derivative to find f 9sxd.

(d) Graph f 9 and compare with your sketch in part (b). 49. The graph of f is shown. State, with reasons, the numbers at which f is not differentiable. y _1 50. The figure shows the graphs of f, f 9, and f 0. Identify each curve, and explain your choices. y a b ; ; 35. (a) Find the slope of the tangent line to the curve y −9 2 2x 2 at the point s2, 1d.

(b) Find an equation of this tangent line. 36. Find equations of the tangent lines to the curve y − 1 2 3x

at the points with x-coordinates 0 and 21. 37. The displacement (in meters) of an object moving in a straight line is given by s −1 1 2t 1 1 4t 2, where t is measured in seconds.

(a) Find the average velocity over each time period. (i) f1, 3g (ii) f1, 2g (iii) f1, 1.5g (iv) f1, 1.1g

(b) Find the instantaneous velocity when t −1. 38. According to Boyle’s Law, if the temperature of a confined gas is held fixed, then the product of the pressure P and the volume V is a constant. Suppose that, for a certain gas, PV −4000, where P is measured in pascals and V is measured in liters.

(a) Find the average rate of change of P as V increases from 3 L to 4 L.

(b) Express V as a function of P and show that the instantan­eous rate of change of V with respect to P is inversely proportional to the square of P. 39. (a) Use the definition of a derivative to find f 9s2d, where f sxd −x 3 2 2x.

(b) Find an equation of the tangent line to the curve y −x 3 2 2x at the point (2, 4).

(c) Illustrate part (b) by graphing the curve and the tangent line on the same screen. 40. Find a function f and a number a such that h l 0 s2 1 hd6 2 64 h −f 9sad 41. The total cost of repaying a student loan at an interest rate of r % per year is C −f srd.

(a) What is the meaning of the derivative f 9srd? What are its units?

(b) What does the statement f 9s10d −1200 mean?

(c) Is f 9srd always positive or does it change sign? 42–44 Trace or copy the graph of the function. Then sketch a graph of its derivative directly beneath. 42. y

43. y ;

# CHAPTER 2    Limits and Derivatives

51. Sketch the graph of a function f that satisfies all of the following conditions: The domain of f is all real numbers except 0, x l 02 f sxd −1, xl 01 fsxd −0, f 9sxd . 0 for all x in the domain of f, x l 2` f9sxd −0, lim x l ` f9sxd −1 52. Let Pstd be the percentage of Americans under the age of 18 at time t. The table gives values of this function in census years from 1950 to 2010. t Pstd t Pstd 31.1 25.7 35.7 25.7 34.0 24.0 28.0

(a) What is the meaning of P9std? What are its units?

(b) Construct a table of estimated values for P9std.

(c) Graph P and P9.

(d) How would it be possible to get more accurate values for P9std? 53. Let Bstd be the number of US $20 bills in circulation at time t. The table gives values of this function from 1995 to 2015, as of December 31, in billions. Interpret and estimate the value of B9s2010d. t Bstd 4.21 4.93 5.77 6.53 8.57 54. The total fertility rate at time t, denoted by Fstd, is an estimate of the average number of children born to each woman (assuming that current birth rates remain constant). The graph of the total fertility rate in the United States shows the fluctuations from 1940 to 2010.

(a) Estimate the values of F9s1950d, F9s1965d, and F9s1987d.

(b) What are the meanings of these derivatives?

(c) Can you suggest reasons for the values of these derivatives? t y 1.5 2.0 2.5 3.0 3.5 y=F(t) baby boom baby bust baby boomlet 55. Suppose that | f sxd| < tsxd for all x, where lim x l a tsxd −0. Find lim x l a f sxd. 56. Let f sxd −v x b 1 v2x b.

(a) For what values of a does lim x l a f sxd exist?

(b) At what numbers is f discontinuous?

Problems Plus In the Principles of Problem Solving following Chapter 1 we considered the problemsolving strategy of introducing something extra. In the following example we show how this principle is sometimes useful when we evaluate limits. The idea is to change the variable — to introduce a new variable that is related to the original variable —in such a way as to make the problem simpler. Later, in Section 5.5, we will make more extensive use of this general idea. EXAMPLE Evaluate lim x l 0 s 3 1 1 cx 2 1 , where c is a constant. SOLUTION As it stands, this limit looks challenging. In Section 2.3 we evaluated limits in which both numerator and denominator approached 0. There our strategy was to perform some sort of algebraic manipulation that led to a simplifying cancellation, but here it’s not clear what kind of algebra is necessary. So we introduce a new variable t by the equation t −s 3 1 1 cx

We also need to express x in terms of t, so we solve this equation: t 3 −1 1 cx x −t 3 2 1 sif c ± 0d Notice that x l 0 is equivalent to t l 1. This allows us to convert the given limit into one involving the variable t : x l 0 s 3 1 1 cx 2 1 −lim t l1 t 2 1 st 3 2 1dyc −lim t l1 cst 2 1d t 3 2 1 The change of variable allowed us to replace a relatively complicated limit by a simpler one of a type that we have seen before. Factoring the denominator as a difference of cubes, we get t l1 cst 2 1d t 3 2 1 −lim t l1 cst 2 1d st 2 1dst 2 1 t 1 1d −lim t l1 t 2 1 t 1 1 −c In making the change of variable we had to rule out the case c −0. But if c −0, the function is 0 for all nonzero x and so its limit is 0. Therefore, in all cases, the limit is cy3. n The following problems are meant to test and challenge your problem-solving skills. Some of them require a considerable amount of time to think through, so don’t be discouraged if you can’t solve them right away. If you get stuck, you might find it helpful to refer to the discussion of the principles of problem solving following Chapter 1. 1. Evaluate lim x l 1 s 3 x 2 1 sx 2 1. 2. Find numbers a and b such that lim x l 0 sax 1 b 2 2 −1. 3. Evaluate lim x l . Problems

4. The figure shows a point P on the parabola y −x 2 and the point Q where the perpendicular bisector of OP intersects the y-axis. As P approaches the origin along the parabola, what happens to Q? Does it have a limiting position? If so, find it. 5. Evaluate the following limits, if they exist, where v x b denotes the greatest integer function.

(a) lim x l 0 v x b (b) lim x l 0 x v1yx b 6. Sketch the region in the plane defined by each of the following equations.

(a) v xb 2 1 v yb 2 −1 (b) v xb 2 2 v yb 2 −3

(c) v x 1 yb 2 −1 (d) v xb 1 v yb −1 7. Let f sxd −xyv xb.

(a) Find the domain and range of f. (b) Evaluate limx l ` f sxd. 8. A fixed point of a function f is a number c in its domain such that f scd −c. (The function doesn’t move c; it stays fixed.)

(a) Sketch the graph of a continuous function with domain f0, 1g whose range also lies in f0, 1g. Locate a fixed point of f.

(b) Try to draw the graph of a continuous function with domain f0, 1g and range in f0, 1g that does not have a fixed point. What is the obstacle?

(c) Use the Intermediate Value Theorem to prove that any continuous function with domain f0, 1g and range in f0, 1g must have a fixed point. 9. If lim x l a f f sxd 1 tsxdg −2 and lim x l a f f sxd 2 tsxdg −1, find lim x l a f f sxd tsxdg. 10. (a) The figure shows an isosceles triangle ABC with /B −/C. The bisector of angle B intersects the side AC at the point P. Suppose that the base BC remains fixed but the altitude | AM| of the triangle approaches 0, so A approaches the midpoint M of BC. What happens to P during this process? Does it have a limiting position? If so, find it.

(b) Try to sketch the path traced out by P during this process. Then find an equation of this curve and use this equation to sketch the curve. 11. (a) If we start from 0° latitude and proceed in a westerly direction, we can let Tsxd denote the temperature at the point x at any given time. Assuming that T is a continuous function of x, show that at any fixed time there are at least two diametrically opposite points on the equator that have exactly the same temperature.

(b) Does the result in part (a) hold for points lying on any circle on the earth’s surface?

(c) Does the result in part (a) hold for barometric pressure and for altitude above sea level? 12. If f is a differentiable function and tsxd −x f sxd, use the definition of a derivative to show that t9sxd −x f 9sxd 1 f sxd. 13. Suppose f is a function that satisfies the equation f sx 1 yd −f sxd 1 f syd 1 x 2y 1 xy 2

for all real numbers x and y. Suppose also that x l 0 f sxd −1

(a) Find f s0d. (b) Find f 9s0d. (c) Find f 9sxd. 14. Suppose f is a function with the property that | f sxd| < x 2 for all x. Show that f s0d −0. Then show that f 9s0d −0. FIGURE FOR PROBLEM 4 P Q y=≈ y FIGURE FOR PROBLEM 10 A B P
