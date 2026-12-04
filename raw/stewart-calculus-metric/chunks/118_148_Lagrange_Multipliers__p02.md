# 14.8 Lagrange Multipliers

54. A package in the shape of a rectangular box can be mailed by the US Postal Service if the sum of its length and girth (the perimeter of a cross-section perpendicular to the length; see Exercise 4.7.23) is at most 108 inches. Use Lagrange multipliers to find the dimensions of the package with largest volume that can be mailed. 55. A grain silo is to be built by attaching a hemispherical roof and a flat floor onto a circular cylinder. Use Lagrange multipliers to show that for a total surface area S, the volume of the silo is maximized when the radius and height of the cylinder are equal. 56. Find the maximum and minimum volumes of a rectangular box whose surface area is 1500 cm2 and whose total edge length is 200 cm. 57. The plane x 1 y 1 2z −2 intersects the paraboloid z −x 2 1 y 2 in an ellipse. Find the points on this ellipse that are nearest to and farthest from the origin. 58. The plane 4x 2 3y 1 8z −5 intersects the cone z2 −x 2 1 y 2 in an ellipse. (a) Graph the cone and the plane, and observe the elliptical intersection. (b) Use Lagrange multipliers to find the highest and lowest points on the ellipse. 59– 60 Find the maximum and minimum values of f subject to the given constraints. Use a computer algebra system to solve ; the system of equations that arises in using Lagrange multipliers. (If your CAS finds only one solution, you may need to use additional commands.) 59. f sx, y, zd −ye x2z; 9x 2 1 4y 2 1 36z2 −36, xy 1 yz −1

60. f sx, y, zd −x 1 y 1 z; x 2 2 y 2 −z, x 2 1 z2 −4

61. Use Lagrange multipliers to find the extreme values of f sx, yd −3x 2 1 y 2 subject to the constraint x 2 1 y 2 −4y. Show that the minimum value corresponds to  −0.

62. (a) Maximize n i−1 xiyi subject to the constraints n | i−1 x 2 | i −1 and n | i−1 yi | 2 −1. (b) Put

xi − ai s a 2 j and yi − bi s b 2 j

to show that

o aibi < s a 2 j s b 2 j

for any numbers a1, . . . , an, b1, . . . , bn. This inequality is known as the Cauchy-Schwarz Inequality.

63. (a) Find the maximum value of f sx1, x2, . . . , xnd −s n x1x2 ∙∙∙xn given that x1, x2, . . . , xn are positive numbers and x1 1 x2 1 ∙∙∙1 xn −c, where c is a constant. (b) Deduce from part (a) that if x1, x2, . . . , xn are positive numbers, then

s n x1x2 ∙∙∙xn < x1 1 x2 1 ∙∙∙1 xn n

This inequality says that the geometric mean of n numbers is no larger than the arithmetic mean of the numbers. Under what circumstances are these two means equal?

Many rockets — such as the Saturn V that first put men on the moon — are designed to use three stages in their ascent into space. A large first stage initially propels the rocket until its fuel is consumed, at which point the stage is jettisoned to reduce the mass of the rocket. The smaller second and third stages function similarly in order to place the rocket’s payload into orbit about the earth. (With this design, at least two stages are required in order to reach the necessary velocities, and using three stages has proven to be a good compromise between cost and performance.) Our goal here is to determine the individual masses of the three stages, which are to be designed to minimize the total mass of the rocket while enabling it to reach a desired velocity. APPLIED PROJECT ROCKET SCIENCE

NASA

APPLIED PROJECT Rocket Science

For a single-stage rocket consuming fuel at a constant rate, the change in velocity resulting from the acceleration of the rocket vehicle has been modeled by DV −2c lnS1 2 s1 2 SdMr P 1 Mr D where Mr is the mass of the rocket engine including initial fuel, P is the mass of the payload, S is a structural factor determined by the design of the rocket (specifically, it is the ratio of the mass of the rocket vehicle without fuel to the total mass of the rocket with fuel), and c is the (constant) speed of exhaust relative to the rocket. Now consider a rocket with three stages and a payload of mass A. Assume that outside forces are negligible and that c and S remain constant for each stage. If Mi is the mass of the ith stage, we can initially consider the rocket engine to have mass M1 and its payload to have mass M2 1 M3 1 A; the second and third stages can be handled similarly. 1. Show that the velocity attained by the rocket after all three stages have been jettisoned is given by vf −cFlnS M1 1 M2 1 M3 1 A SM1 1 M2 1 M3 1 AD 1 lnS M2 1 M3 1 A SM2 1 M3 1 AD 1 lnS M3 1 A SM3 1 ADG 2. We wish to minimize the total mass M −M1 1 M2 1 M3 of the rocket engine subject to the constraint that the desired velocity vf from Problem 1 is attained. The method of Lagrange multipliers is appropriate here, but difficult to implement using the current expressions. To simplify, we define variables Ni so that the constraint equation may be expressed as vf −csln N1 1 ln N2 1 ln N3d. Since M is now difficult to express in terms of the Ni’s, we wish to use a simpler function that will be minimized at the same place as M. Show that M1 1 M2 1 M3 1 A M2 1 M3 1 A −s1 2 SdN1 1 2 SN1

M2 1 M3 1 A M3 1 A −s1 2 SdN2 1 2 SN2

M3 1 A A −s1 2 SdN3 1 2 SN3 and conclude that

M 1 A A − s1 2 Sd3N1N2N3 s1 2 SN1ds1 2 SN2ds1 2 SN3d

3. Verify that lnssM 1 AdyAd is minimized at the same location as M; use Lagrange multipliers and the results of Problem 2 to find expressions for the values of Ni where the minimum occurs subject to the constraint vf −csln N1 1 ln N2 1 ln N3d. [Hint: Use properties of logarithms to help simplify the expressions.]

4. Find an expression for the minimum value of M as a function of vf.

5. If we want to put a three-stage rocket into orbit 160 km above the earth’s surface, a final velocity of approximately 28,000 kmyh is required. Suppose that each stage is built with a structural factor S −0.2 and an exhaust speed of c −9600 kmyh. (a) Find the minimum total mass M of the rocket engines as a function of A. (b) Find the mass of each individual stage as a function of A. (They are not equally sized.) 6. The same rocket would require a final velocity of approximately 39,700 kmyh in order to escape earth’s gravity. Find the mass of each individual stage that would minimize the total mass of the rocket engines and allow the rocket to propel a 200-kg probe into deep space. NASA/Lori Losey

At a hydroelectric generating station, water is piped from a dam to the power station. The rate at which the water flows through the pipe varies, depending on external conditions. The power station has three different hydroelectric turbines, each with a known (and unique) power function that gives the amount of electric power generated as a function of the water flow arriving at the turbine. The incoming water can be apportioned in different volumes to each turbine, so the goal of this project is to determine how to distribute water among the turbines to give the maximum total energy production for any rate of flow. Using experimental evidence and Bernoulli’s equation, the following quadratic models were determined for the power output of each turbine, along with the allowable flows of operation: KW1 −s218.89 1 0.1277Q1 2 4.08 1025Q 2 1 ds170 2 1.6 1026Q 2 T d KW2 −s224.51 1 0.1358Q2 2 4.69 1025Q 2 2 ds170 2 1.6 1026Q 2 T d KW3 −s227.02 1 0.1380Q3 2 3.84 1025Q 2 3 ds170 2 1.6 1026Q 2 T d

250 < Q1 < 1110, 250 < Q2 < 1110, 250 < Q3 < 1225 where Qi −flow through turbine i in cubic meters per second KWi −power generated by turbine i in kilowatts QT −total flow through the station in cubic meters per second 1. If all three turbines are being used, we wish to determine the flow Qi to each turbine that will give the maximum total energy production. Our limitations are that the flows must sum to the total incoming flow and the given domain restrictions must be observed. Consequently, use Lagrange multipliers to find the values for the individual flows (as functions of QT) that maximize the total energy production

KW1 1 KW2 1 KW3 subject to the constraints Q1 1 Q2 1 Q3 −QT and the domain restrictions on each Qi.

2. For which values of QT is your result valid? 3. For an incoming flow of 70 m3ys, determine the distribution to the turbines and verify (by trying some nearby distributions) that your result is indeed a maximum.

4. Until now we have assumed that all three turbines are operating; is it possible in some situa­tions that more power could be produced by using only one turbine? Make a graph of the three power functions and use it to help decide if an incoming flow of 30 m3ys should be distributed to all three turbines or routed to just one. (If you determine that only one turbine should be used, which one would it be?) What if the flow is only 17 m3ys? 5. Perhaps for some flow levels it would be advantageous to use two turbines. If the incoming flow is 40 m3ys, which two turbines would you recommend using? Use Lagrange multi-pliers to determine how the flow should be distributed between the two turbines to maximize the energy produced. For this flow, is using two turbines more efficient than using all three? 6. If the incoming flow is 96 m3ys, what distribution would you recommend to the station management? APPLIED PROJECT HYDRO-TURBINE OPTIMIZATION

Romaset / Shutterstock.com

14 REVIEW

CONCEPT CHECK

1. (a) What is a function of two variables? (b) Describe three methods for visualizing a function of two variables. 2. What is a function of three variables? How can you visualize such a function? 3. What does lim sx, yd l sa, bd f sx, yd −L

mean? How can you show that such a limit does not exist? 4. (a) What does it mean to say that f is continuous at sa, bd? (b) If f is continuous on R2, what can you say about its graph? 5. (a) Write expressions for the partial derivatives fxsa, bd and fysa, bd as limits. (b) How do you interpret fxsa, bd and fysa, bd geometrically? How do you interpret them as rates of change? (c) If f sx, yd is given by a formula, how do you calculate fx and fy ? 6. What does Clairaut’s Theorem say? 7. How do you find a tangent plane to each of the following types of surfaces? (a) A graph of a function of two variables, z −f sx, yd (b) A level surface of a function of three variables, Fsx, y, zd −k 8. Define the linearization of f at sa, bd. What is the corre­sponding linear approximation? What is the geometric interpretation of the linear approximation? 9. (a) What does it mean to say that f is differentiable at sa, bd? (b) How do you usually verify that f is differentiable? 10. If z −f sx, yd, what are the differentials dx, dy, and dz ? 11. State the Chain Rule for the case where z −f sx, yd and x and y are functions of one variable. What if x and y are functions of two variables? 12. If z is defined implicitly as a function of x and y by an equation of the form Fsx, y, zd −0, how do you find −zy−x and −zy−y?

13. (a) Write an expression as a limit for the directional derivative of f at sx0, y0d in the direction of a unit vector u −k a, b l. How do you interpret it as a rate? How do you interpret it geometrically? (b) If f is differentiable, write an expression for Du f sx0, y0d in terms of fx and fy.

14. (a) Define the gradient vector =f for a function f of two or three variables. (b) Express Du f in terms of =f. (c) Explain the geometric significance of the gradient.

15. What do the following statements mean? (a) f has a local maximum at sa, bd. (b) f has an absolute maximum at sa, bd. (c) f has a local minimum at sa, bd. (d) f has an absolute minimum at sa, bd. (e) f has a saddle point at sa, bd.

16. (a) If f has a local maximum at sa, bd, what can you say about its partial derivatives at sa, bd? (b) What is a critical point of f?

17. State the Second Derivatives Test.

18. (a) What is a closed set in R 2? What is a bounded set? (b) State the Extreme Value Theorem for functions of two variables. (c) How do you find the values that the Extreme Value Theorem guarantees?

19. Explain how the method of Lagrange multipliers works in finding the extreme values of f sx, y, zd subject to the constraint tsx, y, zd −k. What if there is a second constraint hsx, y, zd −c? Answers to the Concept Check are available at StewartCalculus.com.

Determine whether the statement is true or false. If it is true, explain why. If it is false, explain why or give an example that disproves the statement.

1. fysa, bd −lim y l b f sa, yd 2 f sa, bd y 2 b 2. There exists a function f with continuous second-order partial derivatives such that fxsx, yd −x 1 y 2 and fysx, yd −x 2 y 2. 3. fxy − −2f −x −y

4. Dk f sx, y, zd −fzsx, y, zd 5. If f sx, yd l L as sx, yd l sa, bd along every straight line through sa, bd, then limsx, yd l sa, bd f sx, yd −L . 6. If fxsa, bd and fysa, bd both exist, then f is differentiable at sa, bd. TRUE-FALSE QUIZ

7. If f has a local minimum at sa, bd and f is differentiable at sa, bd, then =f sa, bd −0.

8. If f is a function, then

lim sx, yd l s2, 5d fsx, yd −fs2, 5d

9. If f sx, yd −ln y, then =f sx, yd −1yy. 10. If s2, 1d is a critical point of f and fxxs2, 1d fyys2, 1d , f fx ys2, 1dg 2 then f has a saddle point at s2, 1d. 11. If f sx, yd −sin x 1 sin y, then 2s2 < Du f sx, yd < s2 . 12. If f sx, yd has two local maxima, then f must have a local minimum.

1–2 Find and sketch the domain of the function. 1. f sx, yd −lnsx 1 y 1 1d 2. f sx, yd −s4 2 x 2 2 y 2 1 s1 2 x 2

3–4 Sketch the graph of the function. 3. f sx, yd −1 2 y 2 4. f sx, yd −x 2 1 sy 2 2d2

5–6 Sketch several level curves of the function. 5. f sx, yd −s4x 2 1 y 2 6. f sx, yd −e x 1 y

7. Make a rough sketch of a contour map for the function whose graph is shown.

2 x z

2 y

8. The contour map of a function f is shown. (a) Estimate the value of f s3, 2d. (b) Is fx s3, 2d positive or negative? Explain. (c) Which is greater, fy s2, 1d or fy s2, 2d? Explain.

0 y

x 80 70 60 50 40 30 20 5

1

1 | 2 | 3 | 4 3

2 4 9–10 Evaluate the limit or show that it does not exist.

9. lim sx, yd l s1, 1d 2xy x 2 1 2y 2 | 10. | lim sx, yd l s0, 0d 2xy x 2 1 2y 2

11. A metal plate is situated in the xy-plane and occupies the rectangle 0 < x < 10, 0 < y < 8, where x and y are measured in meters. The temperature at the point sx, yd in the plate is Tsx, yd, where T is measured in degrees Celsius. Temperatures at equally spaced points were measured and recorded in the table. (a) Estimate the values of the partial derivatives Txs6, 4d and Tys6, 4d. What are the units? (b) Estimate the value of Du Ts6, 4d, where u −si 1 jdys2 . Interpret your result. (c) Estimate the value of Txys6, 4d.

30 52 78 98 96 92 38 56 74 87 90 92 45 60 72 80 86 91 51 62 68 75 80 87 55 61 66 71 75 78 x y

0 2 4 6 8 10 0 | 2 | 4 | 6 | 8

12. Find a linear approximation to the temperature function Tsx, yd in Exercise 11 near the point (6, 4). Then use it to estimate the temperature at the point (5, 3.8). 13–17 Find the first partial derivatives.

13. f sx, yd −s5y 3 1 2x 2yd8 14. tsu, vd −u 1 2v u 2 1 v 2 15. Fs , d − 2 lns 2 1  2d 16. Gsx, y, zd −e xz sinsyyzd 17. Ssu, v, wd −u arctan(vsw ) EXERCISES

34. The two legs of a right triangle are measured as 5 m and 12 m with a possible error in measurement of at most 0.2 cm in each. Use differentials to estimate the maximum error in the calculated value of (a) the area of the triangle and (b) the length of the hypotenuse. 35. If u −x 2y3 1 z4, where x −p 1 3p2, y −pe p, and z −p sin p, use the Chain Rule to find duydp. 36. If v −x 2 sin y 1 ye xy, where x −s 1 2t and y −st, use the Chain Rule to find −vy−s and −vy−t when s −0 and t −1. 37. Suppose z −f sx, yd, where x −tss, td, y −hss, td, ts1, 2d −3, tss1, 2d −21, tts1, 2d −4, hs1, 2d −6, hss1, 2d −25, hts1, 2d −10, fxs3, 6d −7, and fys3, 6d −8. Find −zy−s and −zy−t when s −1 and t −2. 38. Use a tree diagram to write out the Chain Rule for the case where w −f st, u, vd, t −ts p, q, r, sd, u −us p, q, r, sd, and v −vs p, q, r, sd are all differentiable functions. 39. If z −y 1 f sx 2 2 y 2d, where f is differentiable, show that

y −z −x 1 x −z −y −x

40. The length x of a side of a triangle is increasing at a rate of 3 inys, the length y of another side is decreasing at a rate of 2 inys, and the contained angle is increasing at a rate of 0.05 radianys. How fast is the area of the triangle changing when x −40 inches, y −50 inches, and −y6? 41. If z −f su, vd, where u −xy, v −yyx, and f has continuous second partial derivatives, show that

x 2 −2z | −x 2 2 y 2 −2z | −y 2 −24uv −2z | −u −v 1 2v −z −v

42. If cossxyzd −1 1 x 2y 2 1 z 2, find −z −x and −z −y. 43. Find the gradient of the function f sx, y, zd −x 2e yz2.

44. (a) When is the directional derivative of f a maximum? (b) When is it a minimum? (c) When is it 0? (d) When is it half of its maximum value?

45–46 Find the directional derivative of f at the given point in the indicated direction. 45. f sx, yd −x 2e2y, s22, 0d, in the direction toward the point s2, 23d 46. f sx, y, zd −x 2y 1 xs1 1 z , s1, 2, 3d, in the direction of v −2i 1 j 2 2k

47. Find the maximum rate of change of f sx, yd −x 2y 1 sy at the point s2, 1d. In which direction does it occur? 18. The speed of sound traveling through ocean water is a function of temperature, salinity, and pressure. It has been modeled by the function C −1449.2 1 4.6T 2 0.055T 2 1 0.00029T 3 1 s1.34 2 0.01TdsS 2 35d 1 0.016D where C is the speed of sound (in meters per second), T is the temperature (in degrees Celsius), S is the salinity (the concentration of salts in parts per thousand, which means the number of grams of dissolved solids per 1000 g of water), and D is the depth below the ocean surface (in meters). Compute −Cy−T, −Cy−S, and −Cy−D when T −10°C, S −35 parts per thousand, and D −100 m. Explain the physical significance of these partial derivatives. 19–22 Find all second partial derivatives of f. 19. f sx, yd −4x 3 2 xy 2 20. z −xe22y 21. f sx, y, zd −x ky lz m 22. v −r cosss 1 2td

23. If z −xy 1 xe yyx, show that x −z −x 1 y −z −y −xy 1 z. 24. If z −sinsx 1 sin td, show that

−z | −x −2z | −x −t −−z | −t −2z −x 2

25–29 Find equations of (a) the tangent plane and (b) the normal line to the given surface at the specified point. 25. z −3x 2 2 y 2 1 2x, s1, 22, 1d 26. z −e x cos y, s0, 0, 1d 27. x 2 1 2y 2 2 3z 2 −3, s2, 21, 1d 28. xy 1 yz 1 zx −3, s1, 1, 1d 29. sinsxyzd −x 1 2y 1 3z, s2, 21, 0d

30. Use a computer to graph the surface z −x 2 1 y 4 and its tangent plane and normal line at s1, 1, 2d on the same screen. Choose the domain and viewpoint so that you get a good view of all three objects. 31. Find the points on the hyperboloid x 2 1 4y 2 2 z2 −4 where the tangent plane is parallel to the plane 2x 1 2y 1 z −5 32. Find du if u −lns1 1 se 2t d. 33. Find the linear approximation of the function f sx, y, zd −x 3sy 2 1 z 2 at the point (2, 3, 4) and use it to estimate the number s1.98d3ss3.01d 2 1 s3.97d 2 . ;

48. Find the direction in which f sx, y, zd −ze x y increases most rapidly at the point s0, 1, 2d. What is the maximum rate of increase? 49. The contour map shows wind speed in km/h during Hurricane Andrew on August 24, 1992. Use it to estimate the value of the directional derivative of the wind speed at Homestead, Florida, in the direction of the eye of the hurricane.

Key West 50 60 70 80 100 110 110 120 120 130 140 130 150

90 100

0 Distance in kilometers 16 | 32 | 48 | 64 Homestead

50. Find parametric equations of the tangent line at the point s22, 2, 4d to the curve of intersection of the surface z −2x 2 2 y 2 and the plane z −4. 51–54 Find the local maximum and minimum values and saddle points of the function. You are encouraged to graph the function with a domain and viewpoint that reveals all the important aspects of the function. 51. f sx, yd −x 2 2 xy 1 y 2 1 9x 2 6y 1 10 52. f sx, yd −x 3 2 6xy 1 8y 3 53. f sx, yd −3xy 2 x 2y 2 xy 2 54. f sx, yd −sx 2 1 yde yy2
