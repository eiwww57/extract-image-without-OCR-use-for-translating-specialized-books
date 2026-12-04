# 14.7 Maximum and Minimum Values

PROOF OF THEOREM 3, PART (a) We compute the second-order directional derivative of f in the direction of u −kh, kl. The first-order derivative is given by Theorem 14.6.3:

Du f −fxh 1 fyk

Applying this theorem a second time, we have

D 2 u f −DusDu f d −− −x sDu f dh 1 − −y sDu f dk

−s fxxh 1 fyxkdh 1 s fxyh 1 fyykdk −fxxh2 1 2fxyhk 1 fyyk 2 (by Clairaut’s Theorem)

If we complete the square in this expression, we obtain

10 D 2 u f −fxxSh 1 fxy fxx kD 2 1 k 2 fxx s fxx fyy 2 f 2 xyd

We are given that fxxsa, bd . 0 and Dsa, bd . 0. But fxx and D −fxx fyy 2 fxy 2 are continuous functions, so there is a disk B with center sa, bd and radius . 0 such that fxxsx, yd . 0 and Dsx, yd . 0 whenever sx, yd is in B. Therefore, by looking at Equation 10, we see that Du 2 fsx, yd . 0 whenever sx, yd is in B. This means that if C is the curve obtained by intersecting the graph of f with the vertical plane through Psa, b, fsa, bdd in the direction of u, then C is concave upward on an interval of length 2 . This is true in the direction of every vector u, so if we restrict sx, yd to lie in B, the graph of f lies above its horizontal tangent plane at P. Thus fsx, yd > fsa, bd whenever sx, yd is in B. This shows that fsa, bd is a local minimum. ■

14.7 Exercises

1. Suppose s1, 1d is a critical point of a function f with continuous second derivatives. In each case, what can you say about f? (a) fxxs1, 1d −4, fx ys1, 1d −1, fyys1, 1d −2 (b) fxxs1, 1d −4, fx ys1, 1d −3, fyys1, 1d −2

2. Suppose (0, 2) is a critical point of a function t with continuous second derivatives. In each case, what can you say about t? (a) txxs0, 2d −21, tx ys0, 2d −6, tyys0, 2d −1 (b) txxs0, 2d −21, tx ys0, 2d −2, tyys0, 2d −28 (c) txxs0, 2d −4, tx ys0, 2d −6, tyys0, 2d −9

3–4 Use the level curves in the figure to predict the location of the critical points of f and whether f has a saddle point or a local maximum or minimum at each critical point. Explain your reasoning. Then use the Second Derivatives Test to confirm your predictions. 3. f sx, yd −4 1 x 3 1 y 3 2 3xy

x y

4 4.2 5 6 1 1

3.7

3.7 3.2

3.2 2 1 0 _1

_1

at each of them. Which of them give rise to maximum values? Minimum values? Saddle points? 25–28 Use a graph or level curves or both to estimate the local maximum and minimum values and saddle point(s) of the function. Then use calculus to find these values precisely. 25. f sx, yd −x 2 1 y 2 1 x22y22 26. f sx, yd −sx 2 yde2x 22y 2 27. f sx, yd −sin x 1 sin y 1 sinsx 1 yd, 0 < x < 2, 0 < y < 2 28. f sx, yd −sin x 1 sin y 1 cossx 1 yd, 0 < x < y4, 0 < y < y4

29–32 Find the critical points of f correct to three decimal places (as in Example 4). Then classify the critical points and find the highest or lowest points on the graph, if any. 29. f sx, yd −x 4 1 y 4 2 4x 2y 1 2y 30. f sx, yd −y 6 2 2y 4 1 x 2 2 y 2 1 y 31. f sx, yd −x 4 1 y 3 2 3x 2 1 y 2 1 x 2 2y 1 1 32. f sx, yd −20e2x22y2 sin 3x cos 3y, | x| < 1, | y| < 1

33– 40 Find the absolute maximum and minimum values of f on the set D. 33. f sx, yd −x 2 1 y 2 2 2x, D is the closed triangular region with vertices s2, 0d, s0, 2d, and s0, 22d 34. f sx, yd −x 1 y 2 xy, D is the closed triangular region with vertices s0, 0d, s0, 2d, and s4, 0d 35. f sx, yd −x 2 1 y 2 1 x 2y 1 4, D −hsx, yd | | x| < 1, | y| < 1j 36. f sx, yd −x 2 1 xy 1 y 2 2 6y, D −hsx, yd | 23 < x < 3, 0 < y < 5j 37. f sx, yd −x 2 1 2y 2 2 2x 2 4y 1 1, D −hsx, yd | 0 < x < 2, 0 < y < 3j 38. f sx, yd −xy 2, D −hsx, yd | x > 0, y > 0, x 2 1 y 2 < 3j 39. f sx, yd −2x 3 1 y 4, D −hsx, yd | x 2 1 y 2 < 1j 40. f sx, yd −x 3 2 3x 2 y 3 1 12y, D is the quadrilateral whose vertices are s22, 3d, s2, 3d, s2, 2d, and s22, 22d

41. For functions of one variable it is impossible for a con­tinuous function to have two local maxima and no local minimum. But for functions of two variables such functions exist. Show that the function f sx, yd −2sx 2 2 1d2 2 sx 2y 2 x 2 1d2 has only two critical points, but has local maxima at both of them. Then produce a graph with a carefully chosen domain and viewpoint to see how this is possible. ;

; 4. f sx, yd −3x 2 x 3 2 2y 2 1 y 4

y

x _2.5 _2.9 _2.7 _1 _1.5 1.9 1.7 1.5 1.5

1 0.5 0 _2

1 1

_1

_1

5–22 Find the local maximum and minimum values and saddle point(s) of the function. You are encouraged to use a calculator or computer to graph the function with a domain and viewpoint that reveals all the important aspects of the function. 5. f sx, yd −x 2 1 xy 1 y 2 1 y 6. f sx, yd −xy 2 2x 2 2y 2 x 2 2 y 2 7. f sx, yd −2x2 2 8xy 1 y4 2 4y3 8. f sx, yd −x 3 1 y 3 1 3xy 9. f sx, yd −sx 2 yds1 2 xyd 10. f sx, yd −yse x 2 1d 11. f sx, yd −ysx 2 y 2 2 2x 1 7y 12. f sx, yd −2 2 x 4 1 2x 2 2 y 2 13. f sx, yd −x 3 2 3x 1 3xy 2 14. f sx, yd −x 3 1 y 3 2 3x 2 2 3y 2 2 9x 15. f sx, yd −x 4 2 2x 2 1 y 3 2 3y 16. f sx, yd −x 2 1 y 4 1 2xy 17. f sx, yd −xy 2 x 2y 2 xy 2 18. f sx, yd −s6x 2 x 2ds4y 2 y 2d 19. f sx, yd −e x cos y 20. f sx, yd −sx 2 1 y 2de2x 21. f sx, yd −y 2 2 2y cos x, 21 < x < 7 22. f sx, yd −sin x sin y, 2 , x , , 2 , y ,

23. Show that f sx, yd −x 2 1 4y 2 2 4xy 1 2 has an infinite number of critical points and that D −0 at each one. Then show that f has a local (and absolute) minimum at each critical point. 24. Show that f sx, yd −x 2ye2x 22y 2 has maximum values at (61, 1ys2 ) and minimum values at (61, 21ys2 ). Show also that f has infinitely many other critical points and D −0

42. If a function of one variable is continuous on an interval and has only one critical number, then a local maximum has to be an absolute maximum. But this is not true for functions of two variables. Show that the function f sx, yd −3xe y 2 x 3 2 e 3y has exactly one critical point and that f has a local maxi­ mum there that is not an absolute maximum. Produce a graph with a carefully chosen domain and viewpoint to see how this is possible. 43. Find the shortest distance from the point s2, 0, 23d to the plane x 1 y 1 z −1. 44. Find the point on the plane x 2 2y 1 3z −6 that is closest to the point s0, 1, 1d. 45. Find the points on the cone z 2 −x 2 1 y 2 that are closest to the point s4, 2, 0d. 46. Find the points on the surface y 2 −9 1 xz that are closest to the origin. 47. Find three positive numbers whose sum is 100 and whose product is a maximum. 48. Find three positive numbers whose sum is 12 and the sum of whose squares is as small as possible. 49. Find the maximum volume of a rectangular box that is inscribed in a sphere of radius r. 50. Find the dimensions of the box with volume 1000 cm3 that has minimal surface area. 51. Find the volume of the largest rectangular box in the first octant with three faces in the coordinate planes and one vertex in the plane x 1 2y 1 3z −6. 52. Find the dimensions of the rectangular box with largest volume if the total surface area is given as 64 cm2. 53. Find the dimensions of a rectangular box of maximum volume such that the sum of the lengths of its 12 edges is a constant c. 54. The base of an aquarium with given volume V is made of slate and the sides are made of glass. If slate costs five times as much (per unit area) as glass, find the dimensions of the aquarium that minimize the cost of the materials. 55. A cardboard box without a lid is to have a volume of 32,000 cm3. Find the dimensions that minimize the amount of cardboard used. 56. A rectangular building is being designed to minimize heat loss. The east and west walls lose heat at a rate of 10 unitsym2 per day, the north and south walls at a rate of 8 unitsym2 per day, the floor at a rate of 1 unitym2 per day, and the roof at a rate of 5 unitsym2 per day. Each wall must be at least 30 m long, the height must be at least 4 m, and the volume must be exactly 4000 m3. (a) Find and sketch the domain of the heat loss as a function of the lengths of the sides. ; (b) Find the dimensions that minimize heat loss. (Check both the critical points and the points on the boundary of the domain.) (c) Could you design a building with even less heat loss if the restrictions on the lengths of the walls were removed? 57. If the length of the diagonal of a rectangular box must be L, what is the largest possible volume? 58. A model for the yield Y of an agricultural crop as a function of the nitrogen level N and phosphorus level P in the soil (measured in appropriate units) is YsN, Pd −kNPe2N2P where k is a positive constant. What levels of nitrogen and phosphorus result in the best yield? 59. The Shannon index (sometimes called the Shannon-Wiener index or Shannon-Weaver index) is a measure of diversity in an ecosystem. For the case of three species, it is defined as

H −2p1 ln p1 2 p2 ln p2 2 p3 ln p3 where pi is the proportion of species i in the ecosystem. (a) Express H as a function of two variables using the fact that p1 1 p2 1 p3 −1. (b) What is the domain of H ? (c) Find the maximum value of H. For what values of p1, p2, p3 does it occur? 60. Three alleles (alternative versions of a gene) A, B, and O determine the four blood types A (AA or AO), B (BB or BO), O (OO), and AB. The Hardy-Weinberg Law states that the proportion of individuals in a population who carry two different alleles is

P −2pq 1 2pr 1 2rq where p, q, and r are the proportions of A, B, and O in the population. Use the fact that p 1 q 1 r −1 to show that P is at most 2 3. 61. Method of Least Squares Suppose that a scientist has reason to believe that two quan­ti­ties x and y are related linearly, that is, y −mx 1 b, at least approximately, for some values of m and b. The scientist performs an experiment and collects data in the form of points sx1, y1d, sx2, y2d, . . . , sxn, ynd, and then plots these points. The points don’t lie exactly on a straight line, so the scientist wants to find constants m and b so that the line y −mx 1 b “fits” the points as well as possible (see the figure).

(⁄, ›) (xi, yi)

mxi+b di y

x 0

DISCOVERY PROJECT Quadratic Approximations and Critical Points

and m o n

i−1 xi 2 1 b o n

i−1 xi −o n

i−1 xiyi

Thus the line is found by solving these two equations in the two unknowns m and b. (See Section 1.2 for a further discussion and applications of the method of least squares.) 62. Find an equation of the plane that passes through the point s1, 2, 3d and cuts off the smallest volume in the first octant. Let di −yi 2 smxi 1 bd be the vertical deviation of the point sxi, yid from the line. The method of least squares determines m and b so as to minimize n i−1 d 2 i , the sum of the squares of these deviations. Show that, according to this method, the line of best fit is obtained when

m o n

i−1 xi 1 bn −o n

i−1 yi

DISCOVERY PROJECT QUADRATIC APPROXIMATIONS AND CRITICAL POINTS

The Taylor polynomial approximation to functions of one variable that we discussed in Chapter 11 can be extended to functions of two or more variables. Here we investigate qua­dratic approximations to functions of two variables and use them to give insight into the Second Derivatives Test for classifying critical points. In Section 14.4 we discussed the linearization of a function f of two variables at a point sa, bd: Lsx, yd −f sa, bd 1 fxsa, bdsx 2 ad 1 fysa, bdsy 2 bd Recall that the graph of L is the tangent plane to the surface z −f sx, yd at sa, b, f sa, bdd and the corresponding linear approximation is f sx, yd < Lsx, yd. The linearization L is also called the first-degree Taylor polynomial of f at sa, bd. 1. If f has continuous second-order partial derivatives at sa, bd, then the second-degree Taylor polynomial of f at sa, bd is Qsx, yd −f sa, bd 1 fxsa, bdsx 2 ad 1 fysa, bdsy 2 bd 1 1 2 fxxsa, bdsx 2 ad2 1 fx ysa, bdsx 2 adsy 2 bd 1 1 2 fyysa, bdsy 2 bd2 and the approximation f sx, yd < Qsx, yd is called the quadratic approximation to f at sa, bd. Verify that Q has the same first- and second-order partial derivatives as f at sa, bd. 2. (a) Find the first- and second-degree Taylor polynomials L and Q of f sx, yd −e2x 22y 2 at (0, 0). (b) Graph f, L, and Q. Comment on how well L and Q approximate f. 3. (a) Find the first- and second-degree Taylor polynomials L and Q for f sx, yd −xe y at (1, 0). (b) Compare the values of L, Q, and f at (0.9, 0.1). (c) Graph f, L, and Q. Comment on how well L and Q approximate f. 4. In this problem we analyze the behavior of the polynomial f sx, yd −ax 2 1 bxy 1 cy 2 (without using the Second Derivatives Test) by identifying the graph as a paraboloid. (a) By completing the square, show that if a ± 0, then f sx, yd −ax 2 1 bxy 1 cy 2 −aFSx 1 b 2a yD 2 1S 4ac 2 b 2 4a 2 Dy 2G (b) Let D −4ac 2 b 2. Show that if D . 0 and a . 0, then f has a local minimum at (0, 0). (c) Show that if D . 0 and a , 0, then f has a local maximum at (0, 0). (d) Show that if D , 0, then (0, 0) is a saddle point. ;

;

(continued )
