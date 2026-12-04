# 14.8 Lagrange Multipliers

Lagrange Multipliers

In Example 14.7.6 we maximized a volume function V −xyz subject to the constraint 2xz 1 2yz 1 xy −12, which expressed the side condition that the surface area was 12 m2. In this section we present Lagrange’s method for maximizing or minimizing a general function fsx, y, zd subject to a constraint (or side condition) of the form tsx, y, zd −k.

■ Lagrange Multipliers: One Constraint First we explain the geometric basis of Lagrange’s method for functions of two variables. We start by trying to find the extreme values of fsx, yd subject to a constraint of the form tsx, yd −k. In other words, we seek the extreme values of fsx, yd when the point sx, yd is restricted to lie on the level curve tsx, yd −k. Figure 1 shows this curve together with several level curves of f. These have the equations fsx, yd −c, where c −7, 8, 9, 10, 11. To maximize fsx, yd subject to tsx, yd −k is to find the largest value of c such that the level curve fsx, yd −c intersects tsx, yd −k. It appears from Figure 1 that this happens when these curves just touch each other, that is, when they have a common tangent line. (Otherwise, the value of c could be increased further.) This means that the normal lines at the point sx0, y0d where they touch are identical. So the gradient vectors are parallel; that is, =fsx0, y0d − =tsx0, y0d for some scalar . This kind of argument also applies to the problem of finding the extreme values of fsx, y, zd subject to the constraint tsx, y, zd −k. Thus the point sx, y, zd is restricted to lie on the level surface S with equation tsx, y, zd −k. Instead of the level curves in Figure 1, we consider the level surfaces fsx, y, zd −c and argue that if the maximum value of f is fsx0, y0, z0d −c, then the level surface fsx, y, zd −c is tangent to the level surface tsx, y, zd −k and so the corresponding gradient vectors are parallel. This intuitive argument can be made precise as follows. Suppose that a function f has an extreme value at a point Psx0, y0, z0d on the surface S and let C be a curve with vector equation rstd −kxstd, ystd, zstdl that lies on S and passes through P. If t0 is the parameter value corresponding to the point P, then rst0d −kx0, y0, z0 l. The composite function hstd −fsxstd, ystd, zstdd represents the values that f takes on the curve C. Since f has an extreme value at sx0, y0, z0d, it follows that h has an extreme value at t0, so h9st0d −0. But if f is differentiable, we can use the Chain Rule to write 0 −h9st0d −fxsx0, y0, z0dx9st0d 1 fysx0, y0, z0dy9st0d 1 fzsx0, y0, z0dz9st0d −=fsx0, y0, z0d r9st0d This shows that the gradient vector =fsx0, y0, z0d is orthogonal to the tangent vector r9st0d to every such curve C. But we already know from Section 14.6 that the gradient vector 14.8

f(x, y)=11 f(x, y)=10 f(x, y)=9 f(x, y)=8 f(x, y)=7 x y

0 g(x, y)=k

FIGURE 1 5. (a) Suppose f is any function with continuous second-order partial derivatives such that f s0, 0d −0 and (0, 0) is a critical point of f. Write an expression for the seconddegree Taylor polynomial, Q, of f at (0, 0). (b) What can you conclude about Q from Problem 4? (c) In view of the quadratic approximation f sx, yd < Qsx, yd, what does part (b) suggest about f ?

of t, =tsx0, y0, z0d, is also orthogonal to r9st0d for every such curve (see Equation 14.6.18). This means that the gradient vectors =fsx0, y0, z0d and =tsx0, y0, z0d must be parallel. There­fore, if =tsx0, y0, z0d ± 0, there is a number  such that

1 =fsx0, y0, z0d − =tsx0, y0, z0d

The number  in Equation 1 is called a Lagrange multiplier. The procedure based on Equation 1 is as follows.

Method of Lagrange Multipliers To find the maximum and minimum values of fsx, y, zd subject to the constraint tsx, y, zd −k [assuming that these extreme values exist and =t ± 0 on the surface tsx, y, zd −k]: 1. Find all values of x, y, z, and  such that

=fsx, y, zd − =tsx, y, zd

and tsx, y, zd −k 2. Evaluate f at all the points sx, y, zd that result from step 1. The largest of these values is the maximum value of f; the smallest is the minimum value of f. In deriving Lagrange’s method we assumed that =t ± 0. In each of our examples you can check that =t ± 0 at all points where tsx, y, zd −k. See Exercise 35 for what can go wrong if =t −0. Exercise 34 shows what can happen if =t is undefined.

If we write the vector equation =f − =t in terms of components, then the equations in step 1 become

fx −tx fy −ty fz −tz tsx, y, zd −k

This is a system of four equations in the four unknowns x, y, z, and , and we must find all possible solutions (although the explicit values of  are not needed for the conclusion of the method). If x −x0 , y −y0 , z −z0 is a solution to this system of equations and the corresponding value of  is not 0, then =fsx0, y0, z0d and =tsx0, y0, z0d are parallel (as we argued geometrically at the beginning of the section). If the value of  is 0, then =fsx0, y0, z0d −0 and so sx0, y0, z0d is a critical point of f. It follows that fsx0, y0, z0d is a possible local extreme value of f on its domain, and hence also a possible extreme value of f subject to the given constraint (see Exercise 61). For functions of two variables the method of Lagrange multipliers is similar to the method just described. To find the extreme values of fsx, yd subject to the constraint tsx, yd −k, we look for values of x, y, and  such that =fsx, yd − =tsx, yd and tsx, yd −k

This amounts to solving three equations in three unknowns:

fx −tx fy −ty tsx, yd −k

EXAMPLE 1 Find the extreme values of the function fsx, yd −x 2 1 2y 2 on the circle x 2 1 y 2 −1. SOLUTION We are asked for the extreme values of f subject to the constraint tsx, yd −x 2 1 y 2 −1. Using Lagrange multipliers, we solve the equations =f − =t Lagrange multipliers are named after the French-Italian mathematician Joseph-Louis Lagrange (1736–1813). See Section 4.2 for a biographical sketch of Lagrange.

and tsx, yd −1, which can be written as fx − tx fy − ty tsx, yd −1 or as

2 2x −2x

3 4y −2y

4 x 2 1 y 2 −1

From (2) we have 2xs1 2 d −0, so x −0 or  −1. If x −0, then (4) gives y −61. If  −1, then y −0 from (3), so then (4) gives x −61. Therefore f has possible extreme values at the points s0, 1d, s0, 21d, s1, 0d, and s21, 0d. Evaluating f at these four points, we find that fs0, 1d −2 fs0, 21d −2 fs1, 0d −1 fs21, 0d −1 Therefore the maximum value of f on the circle x 2 1 y 2 −1 is fs0, 61d −2 and the minimum value is fs61, 0d −1. In geometric terms, these correspond to the highest and lowest points on the curve C in Figure 2, where C consists of those points on the paraboloid z −x2 1 2y2 that are directly above the constraint circle x2 1 y2 −1. Figure 3 shows a contour map of f. The extreme values of fsx, yd −x 2 1 2y 2 correspond to the level curves of f that just touch the circle x 2 1 y 2 −1.

z

x y C

≈+¥=1 z=≈+2¥

FIGURE 2 x y

0

≈+¥=1 f(x, y)=2 f(x, y)=1

FIGURE 3 ■

Our next illustration of Lagrange’s method is to reconsider the problem given in Example 14.7.6.

EXAMPLE 2 A rectangular box without a lid is to be made from 12 m2 of cardboard. Find the maximum volume of such a box.

SOLUTION As in Example 14.7.6, we let x, y, and z be the length, width, and height, respectively, of the box in meters. Then we wish to maximize

V −xyz subject to the constraint tsx, y, zd −2xz 1 2yz 1 xy −12 Many of the optimization problems that we encountered in Section 4.7 can be viewed as optimizing a function of two variables subject to a constraint. In Exercises 17–22 you are asked to revisit several problems from Section 4.7 and solve them using the method of Lagrange multipliers.

Using the method of Lagrange multipliers, we look for values of x, y, z, and  such that =V − =t and tsx, y, zd −12. This gives the equations Vx −tx Vy −ty Vz −tz 2xz 1 2yz 1 xy −12 which become 5 yz −s2z 1 yd

6 xz −s2z 1 xd

7 xy −s2x 1 2yd

8 2xz 1 2yz 1 xy −12 There are no general rules for solving systems of equations. Sometimes some ingenuity is required. In the present example you might notice that if we multiply (5) by x, (6) by y, and (7) by z, then the left sides of these equations will be identical. Doing this, we have 9 xyz −s2xz 1 xyd

10 xyz −s2yz 1 xyd

11 xyz −s2xz 1 2yzd In general  can be 0, but here we observe that  ± 0 because  −0 would imply yz −xz −xy −0 from (5), (6), and (7) and this would contradict (8). Therefore, from (9) and (10), we have 2xz 1 xy −2yz 1 xy which gives xz −yz. But z ± 0 (since z −0 would give V −0), so x −y. From (10) and (11) we have 2yz 1 xy −2xz 1 2yz which gives 2xz −xy and so (since x ± 0) y −2z. If we now put x −y −2z in (8), we get 4z2 1 4z2 1 4z2 −12 Since x, y, and z are all positive, we therefore have z −1 and so x −2 and y −2. Thus we have only one point where f may have an extreme value; how do we know if this point corresponds to a maximum or minimum? As in Example 14.7.6, we argue that there must be a maximum volume, which must occur at the point we found. ■

EXAMPLE 3 Find the points on the sphere x 2 1 y 2 1 z2 −4 that are closest to and farthest from the point s3, 1, 21d. SOLUTION The distance from a point sx, y, zd to the point s3, 1, 21d is d −ssx 2 3d2 1 sy 2 1d2 1 sz 1 1d2 but the algebra is simpler if we instead maximize and minimize the square of the distance: d 2 −fsx, y, zd −sx 2 3d2 1 sy 2 1d2 1 sz 1 1d2 Another method for solving the system of equations (5­–8) is to solve each of Equations 5, 6, and 7 for  and then to equate the resulting expressions.

The constraint is that the point sx, y, zd lies on the sphere, that is, tsx, y, zd −x 2 1 y 2 1 z2 −4 According to the method of Lagrange multipliers, we solve =f − =t, t −4. This gives

12 2sx 2 3d −2x

13 2sy 2 1d −2y

14 2sz 1 1d −2z

15 x 2 1 y 2 1 z2 −4

The simplest way to solve these equations is to solve for x, y, and z in terms of  from (12), (13), and (14), and then substitute these values into (15). From (12) we have

x 2 3 −x ›? xs1 2 d −3 ›? x − 3 1 2 

[Note that 1 2  ± 0 because  −1 is impossible from (12).] Similarly, (13) and (14) give

y − 1 1 2  z −2 1 1 2 

Therefore, from (15), we have

32 s1 2 d2 1 12 s1 2 d2 1 s21d2 s1 2 d2 −4 which gives s1 2 d2 −11 4 , 1 2  −6s11y2, so  −1 6 s11 2

These values of  then give the corresponding points sx, y, zd: S 6 s11 , 2 s11 , 2 2 s11 D and S2 6 s11 , 2 2 s11 , 2 s11 D It’s easy to see that f has a smaller value at the first of these points, so the closest point is (6ys11, 2ys11, 22ys11) and the farthest is (26ys11, 22ys11, 2ys11). ■

EXAMPLE 4 Find the extreme values of fsx, yd −x 2 1 2y 2 on the disk D −hsx, yd | x 2 1 y 2 < 1j. SOLUTION According to the procedure in (14.7.9), we compare the values of f at the critical points in D with the extreme values of f on the boundary of D. Since fx −2x and fy −4y, the only critical point is s0, 0d. We compare the value of f at that point with the extreme values on the boundary that we found in Example 1 using Lagrange multipliers: fs0, 0d −0 | fs61, 0d −1 | fs0, 61d −2 FIGURE 4 Figure 4 shows the sphere and the nearest point P in Example 3. Can you see how to find the coordinates of P without using calculus?

z

y x

(3, 1, _1) P

Therefore the maximum value of f on D is fs0, 61d −2 and the minimum value is fs0, 0d −0. Figure 5 shows the portion of the graph of f above the disk D. You can see that the highest point on the surface occurs at s0, 61d and the lowest point is at the origin. Figure 6 shows a contour map of f superimposed on the disk D.

≈+¥¯1 z

x y z=f(x, y)

D

FIGURE 5 x y

0 f(x, y)=2 f(x, y)=1

D

FIGURE 6 ■

■ Lagrange Multipliers: Two Constraints Suppose now that we want to find the maximum and minimum values of a function fsx, y, zd subject to two constraints (side conditions) of the form tsx, y, zd −k and hsx, y, zd −c. Geometrically, this means that we are looking for the extreme values of f when sx, y, zd is restricted to lie on the curve of intersection C of the level surfaces tsx, y, zd −k and hsx, y, zd −c. (See Figure 7.) Suppose f has such an extreme value at a point Psx0, y0, z0d. We know from the beginning of this section that =f is orthogonal to C at P. But we also know that =t is orthogonal to tsx, y, zd −k and =h is orthogonal to hsx, y, zd −c, so =t and =h are both orthogonal to C. This means that the gradient vector =fsx0, y0, z0d is in the plane determined by =tsx0, y0, z0d and =hsx0, y0, z0d. (We assume that these gradient vectors are not zero and not parallel.) So there are numbers  and  (both called Lagrange multi­pliers) such that

16 =fsx0, y0, z0d − =tsx0, y0, z0d 1  =hsx0, y0, z0d

In this case Lagrange’s method is to look for extreme values by solving five equations in the five unknowns x, y, z, , and . These equations are obtained by writing Equa­tion 16 in terms of its components and using the constraint equations:

fx −tx 1 hx fy −ty 1 hy fz −tz 1 hz tsx, y, zd −k hsx, y, zd −c h=c

g=k C ±f

FIGURE 7

EXAMPLE 5 Find the maximum value of the function fsx, y, zd −x 1 2y 1 3z on the curve of intersection of the plane x 2 y 1 z −1 and the cylinder x 2 1 y 2 −1. SOLUTION We maximize the function fsx, y, zd −x 1 2y 1 3z subject to the constraints tsx, y, zd −x 2 y 1 z −1 and hsx, y, zd −x 2 1 y 2 −1. The Lagrange condition is =f − =t 1  =h, so we solve the equations

17 1 − 1 2x

18 2 −2 1 2y

19 3 −

20 x 2 y 1 z −1

21 x 2 1 y 2 −1

Putting  −3 [from (19) ] in (17), we get 2x −22, so x −21y. Similarly, (18) gives y −5ys2d. Substitution in (21) then gives

1 2 1 25 42 −1

and so 2 −29 4 ,  −6s29 y2. Then x −72ys29 , y −65ys29 , and, from (20), z −1 2 x 1 y −1 6 7ys29 . The corresponding values of f are

7 2 s29 1 2S6 5 s29 D 1 3S1 6 7 s29 D −3 6 s29 Therefore the maximum value of f on the given curve is 3 1 s29 . ■ y

x z

FIGURE 8 The cylinder x 2 1 y 2 −1 intersects the plane x 2 y 1 z −1 in an ellipse (Figure 8). Example 5 asks for the maximum value of f when sx, y, zd is restricted to lie on the ellipse.

14.8 Exercises

1. Pictured are a contour map of f and a curve with equation tsx, yd −8. Estimate the maximum and minimum values of f subject to the constraint that tsx, yd −8. Explain your reasoning.

y

x 0 70 60 50 40

30 20 10 g(x, y)=8

2. (a) Use a graphing calculator or computer to graph the circle x 2 1 y 2 −1. On the same screen, graph several curves of the form x 2 1 y −c until you find two that ; just touch the circle. What is the significance of the values of c for these two curves? (b) Use Lagrange multipliers to find the extreme values of f sx, yd −x 2 1 y subject to the constraint x 2 1 y 2 −1. Compare your answers with those in part (a). 3–16 Each of these extreme value problems has a solution with both a maximum value and a minimum value. Use Lagrange multipliers to find the extreme values of the function subject to the given constraint. 3. f sx, yd −x 2 2 y 2, x 2 1 y 2 −1 4. f sx, yd −x 2y, x 2 1 y 4 −5 5. f sx, yd −xy, 4x 2 1 y 2 −8 6. f sx, yd −xe y, x 2 1 y 2 −2 7. f sx, yd −2x 2 1 6y 2, x 4 1 3y 4 −1 8. f sx, yd −xye2x 22y 2, 2x 2 y −0 9. f sx, y, zd −2x 1 2y 1 z, x 2 1 y 2 1 z 2 −9 10. f sx, y, zd −exyz, 2x 2 1 y 2 1 z 2 −24

34. Consider the problem of maximizing the function f sx, yd −2x 1 3y subject to the constraint sx 1 sy −5. (a) Try using Lagrange multipliers to solve the problem. (b) Does f s25, 0d give a larger value than the one in part (a)? (c) Solve the problem by graphing the constraint equation and several level curves of f. (d) Explain why the method of Lagrange multipliers fails to solve the problem. (e) What is the significance of f s9, 4d?

35. Consider the problem of minimizing the function f sx, yd −x on the curve y 2 1 x 4 2 x 3 −0 (a piriform). (a) Try using Lagrange multipliers to solve the problem. (b) Show that the minimum value is f s0, 0d −0 but the Lagrange condition =f s0, 0d −=ts0, 0d is not satisfied for any value of . (c) Explain why Lagrange multipliers fail to find the minimum value in this case.

36. (a) Use software that plots implicitly defined curves to estimate the minimum and maximum values of f sx, yd −x 3 1 y 3 1 3xy subject to the con­straint sx 2 3d2 1 sy 2 3d2 −9 by graphical methods. (b) Solve the problem in part (a) with the aid of Lagrange multipliers. You will need to solve the equations numerically. Compare your answers with those in part (a).

37. The total production P of a certain product depends on the amount L of labor used and the amount K of capital investment. In Section 14.1 and the project following Section 14.3 we discussed how the Cobb-Douglas model P −bL K 12 follows from certain economic assumptions, where b and are positive constants and , 1. If the cost of a unit of labor is m and the cost of a unit of capital is n, and the company can spend only p dollars as its total budget, then maximizing the production P is subject to the constraint mL 1 nK −p. Show that the maximum production occurs when

L − p m and K −s1 2 dp n

38. Referring to Exercise 37, we now suppose that the production is fixed at bL K 12 −Q, where Q is a constant. What values of L and K minimize the cost function CsL, Kd −mL 1 nK ?

39. Use Lagrange multipliers to prove that the rectangle with maximum area that has a given perimeter p is a square.

40. Use Lagrange multipliers to prove that the triangle with maximum area that has a given perimeter p is equilateral. Hint: Use Heron’s formula for the area:

A −ssss 2 xdss 2 ydss 2 zd

where s −py2 and x, y, z are the lengths of the sides. ; 11. f sx, y, zd −xy 2z, x 2 1 y 2 1 z2 −4 12. f sx, y, zd −x 2 1 y 2 1 z 2, x 2 1 y 2 1 z 2 1 xy −12 13. f sx, y, zd −x 2 1 y 2 1 z2, x 4 1 y 4 1 z4 −1 14. f sx, y, zd −x 4 1 y 4 1 z4, x 2 1 y 2 1 z2 −1 15. f sx, y, z, td −x 1 y 1 z 1 t, x 2 1 y 2 1 z2 1 t 2 −1 16. f sx1, x2, . . . , xnd −x1 1 x2 1 ∙∙∙1 xn, x 2 | 1 1 x 2 | 2 1 ∙∙∙1 x 2 | n −1

17–22 Use Lagrange multipliers to give an alternate solution to the indicated exercise in Section 4.7. 17. Exercise 3 18. Exercise 8 19. Exercise 7 20. Exercise 18 21. Exercise 25 22. Exercise 24

23–24 The method of Lagrange multipliers assumes that the extreme values exist, but that is not always the case. Show that the problem of finding the minimum value of f subject to the given constraint can be solved using Lagrange multipliers, but f does not have a maximum value with that constraint. 23. f sx, yd −x 2 1 y 2, xy −1 24. f sx, y, zd −x 2 1 2y 2 1 3z 2, x 1 2y 1 3z −10

25–26 Use Lagrange multipliers to find the maximum value of f subject to the given constraint. Then show that f has no minimum value with that constraint. 25. f sx, yd −e xy, x 3 1 y 3 −16 26. f sx, y, zd −4x 1 2y 1 z, x 2 1 y 1 z 2 −1

27–29 Find the extreme values of f on the region described by the inequality. 27. f sx, yd −x 2 1 y 2 1 4x 2 4y, x 2 1 y 2 < 9 28. f sx, yd −2x 2 1 3y 2 2 4x 2 5, x 2 1 y 2 < 16 29. f sx, yd −e 2xy, x 2 1 4y 2 < 1

30–33 Find the extreme values of f subject to both constraints. 30. f sx, y, zd −z; x 2 1 y 2 −z 2, x 1 y 1 z −24 31. f sx, y, zd −x 1 y 1 z; x 2 1 z 2 −2, x 1 y −1 32. f sx, y, zd −x 2 1 y 2 1 z 2; x 2 y −1, y 2 2 z 2 −1 33. f sx, y, zd −yz 1 xy; xy −1, y 2 1 z2 −1

41–53 Use Lagrange multipliers to give an alternate solution to the indicated exercise in Section 14.7. 41. Exercise 43 42. Exercise 44 43. Exercise 45 44. Exercise 46 45. Exercise 47 46. Exercise 48 47. Exercise 49 48. Exercise 50 49. Exercise 51 50. Exercise 52 51. Exercise 53 52. Exercise 54 53. Exercise 57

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

55–56 Find the absolute maximum and minimum values of f on the set D. 55. f sx, yd −4xy 2 2 x 2y 2 2 xy 3; D is the closed triangular region in the xy-plane with vertices s0, 0d, s0, 6d, and s6, 0d 56. f sx, yd −e2x 22y 2sx 2 1 2y 2d; D is the disk x 2 1 y 2 < 4

57. Use a graph or level curves or both to estimate the local maximum and minimum values and saddle points of f sx, yd −x 3 2 3x 1 y 4 2 2y 2. Then use calculus to find these values precisely. ; 58. Use a graphing calculator or computer (or Newton’s method) to find the critical points of f sx, yd −12 1 10y 2 2x 2 2 8xy 2 y 4 correct to three decimal places. Then classify the critical points and find the highest point on the graph.

59–62 Use Lagrange multipliers to find the maximum and minimum values of f subject to the given constraint(s). 59. f sx, yd −x 2y, x 2 1 y 2 −1

60. f sx, yd −1 | x 1 1 | y , 1 | x 2 1 1 y 2 −1

61. f sx, y, zd −xyz, x 2 1 y 2 1 z 2 −3

62. f sx, y, zd −x 2 1 2y 2 1 3z2; x 1 y 1 z −1, x 2 y 1 2z −2

63. Find the points on the surface xy 2z3 −2 that are closest to the origin.

64. In this problem we identify a point sa, bd on the line 16x 1 15y −100 such that the sum of the distances from s23, 0d to sa, bd and from sa, bd to s3, 0d is a minimum. (a) Write a function f that gives the sum of the distances from s23, 0d to a point sx, yd and from sx, yd to s3, 0d. Let tsx, yd −16x 1 15y. Following the method of Lagrange multipliers, we wish to find the minimum value of f subject to the constraint tsx, yd −100. Graph the constraint curve along with several level curves of f, and then use the graph to estimate the minimum value of f. What point sa, bd on the line minimizes f ? (b) Verify that the gradient vectors =f sa, bd and =tsa, bd are parallel.

65. A pentagon is formed by placing an isosceles triangle on a rectangle, as shown in the figure. If the pentagon has fixed perimeter P, find the lengths of the sides of the pentagon that maximize the area of the pentagon.

= = ¨ ;

;

1. A rectangle with length L and width W is cut into four smaller rectangles by two lines parallel to the sides. Find the maximum and minimum values of the sum of the squares of the areas of the smaller rectangles. 2. Marine biologists have determined that when a shark detects the presence of blood in the water, it will swim in the direction in which the concentration of the blood increases most rapidly. Based on certain tests, the concentration of blood (in parts per million) at a point Psx, yd on the surface of seawater is approximated by Csx, yd −e2sx212y2dy104 where x and y are measured in meters in a rectangular coordinate system with the blood source at the origin. (a) Identify the level curves of the concentration function and sketch several members of this family together with a path that a shark will follow to the source. (b) Suppose a shark is at the point sx0, y0d when it first detects the presence of blood in the water. Find an equation of the shark’s path by setting up and solving a differential equation. 3. A long piece of galvanized sheet metal with width w is to be bent into a symmetric form with three straight sides to make a rain gutter. A cross-section is shown in the figure. (a) Determine the dimensions that allow the maximum possible flow; that is, find the dimensions that give the maximum possible cross-sectional area. (b) Would it be better to bend the metal into a gutter with a semicircular cross-section?

¨ ¨ x x w-2x

4. For what values of the number r is the function f sx, y, zd −H sx 1 y 1 zdr x 2 1 y 2 1 z 2 if sx, y, zd ± s0, 0, 0d

0 if sx, y, zd −s0, 0, 0d

continuous on R 3 ? 5. Suppose f is a differentiable function of one variable. Show that all tangent planes to the surface z −x f syyxd intersect in a common point. 6. (a) Newton’s method for approximating a solution of an equation f sxd −0 (see Section 4.8) can be adapted to approximating a solution of a system of equations f sx, yd −0 and tsx, yd −0. The surfaces z −f sx, yd and z −tsx, yd intersect in a curve that intersects the xy-plane at the point sr, sd, which is the solution of the system. If an initial approximation sx1, y1d is close to this point, then the tangent planes to the surfaces at sx1, y1d intersect in a straight line that intersects the xy-plane in a point sx2, y2d, which should be closer to sr, sd. (Compare with Figure 4.8.2.) Show that

x2 −x1 2 fty 2 fyt fx ty 2 fy tx and y2 −y1 2 fxt 2 ftx fx ty 2 fy tx

where f, t, and their partial derivatives are evaluated at sx1, y1d. If we continue this procedure, we obtain successive approximations sxn, ynd. (b) It was Thomas Simpson (1710 –1761) who formulated Newton’s method as we know it today and who extended it to functions of two variables as in part (a). (See the Problems Plus

biography of Simpson in Section 7.7.) The example that he gave to illustrate the method was to solve the system of equations x x 1 y y −1000 x y 1 y x −100 In other words, he found the points of intersection of the curves in the figure. Use the method of part (a) to find the coordinates of the points of intersection correct to six decimal places.

y

4

2

0 2 | 4 | x xx+yy=1000

xy+yx=100

7. If the ellipse x 2ya 2 1 y 2yb 2 −1 is to enclose the circle x 2 1 y 2 −2y, what values of a and b minimize the area of the ellipse? 8. Show that the maximum value of the function f sx, yd −sax 1 by 1 cd2 x 2 1 y 2 1 1 is a 2 1 b 2 1 c 2.  Hint: One method for attacking this problem is to use the Cauchy-Schwarz Inequality: | a b| < | a|| b| (See Exercise 12.3.61.)
