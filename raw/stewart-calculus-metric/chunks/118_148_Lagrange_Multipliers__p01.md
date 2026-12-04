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
