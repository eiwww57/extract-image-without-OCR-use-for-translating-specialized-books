# 7.3 Trigonometric Substitution

75–77 Prove the formula, where m and n are positive integers.

75. y 2 sin mx cos nx dx −0

76. y 2 sin mx sin nx dx −H 0 if m ± n if m −n

77. y 2 cos mx cos nx dx −H 0 if m ± n if m −n 78. A finite Fourier series is given by the sum

f sxd −o N

n−1 an sin nx

−a1 sin x 1 a2 sin 2x 1 ∙∙∙1 aN sin Nx Use the result of Exercise 76 to show that the mth coefficient am is given by the formula

am −1 y 2 f sxd sin mx dx

Trigonometric Substitution In finding the area of a circle or an ellipse, an integral of the form y sa 2 2 x 2 dx arises, where a . 0. If the integral were y xsa 2 2 x 2 dx, the substitution u −a 2 2 x 2 would be effective but, as it stands, y sa 2 2 x 2 dx is more difficult. If we change the variable from x to by the substitution x −a sin , then the identity 1 2 sin2 −cos2 allows us to eliminate the root sign because sa 2 2 x 2 −sa 2 2 a 2 sin2 −sa 2s1 2 sin 2 d −sa 2 cos2 −a|cos | Notice the difference between the substitution u −a 2 2 x 2 (in which the new variable is a function of the old one) and the substitution x −a sin (the old variable is a function of the new one). In general, we can make a substitution of the form x −tstd by using the Substitution Rule in reverse. To make our calculations simpler, we assume that t has an inverse func­ tion; that is, t is one-to-one. In this case, if we replace u by x and x by t in the Substitution Rule (Equation 5.5.4), we obtain

y fsxd dx −y fststddt9std dt This kind of substitution is called inverse substitution. We can make the inverse substitution x −a sin provided that it defines a one-to-one function. This can be accomplished by restricting to lie in the interval f2y2, y2g. In the following table we list trigonometric substitutions that are effective for the given radical expressions because of the specified trigonometric identities. In each case the restriction on is imposed to ensure that the function that defines the substitution is one-to-one. (These are the same intervals used in Section 1.5 in defining the inverse functions.)

Table of Trigonometric Substitutions

Expression | Substitution | Identity

sa 2 2 x 2 x −a sin , 2 2 < < 2 1 2 sin2 −cos2

sa 2 1 x 2 x −a tan , 2 2 , , 2 1 1 tan2 −sec2

sx 2 2 a 2 x −a sec , 0 < , 2 or < , 3 2 sec2 2 1 −tan2 7.3

EXAMPLE 1 Evaluate y s9 2 x 2 x 2 dx.

SOLUTION Let x −3 sin , where 2y2 < < y2. Then dx −3 cos d and s9 2 x 2 −s9 2 9 sin2 −s9 cos2 −3|cos | −3 cos (Note that cos > 0 because 2y2 < < y2.) Thus the Inverse Substitution Rule gives y s9 2 x 2 x 2 dx −y 3 cos 9 sin2 3 cos d

−y cos2 sin2 d −y cot2 d −y scsc2 2 1d d −2cot 2 1 C Because this is an indefinite integral, we must return to the original variable x. This can be done either by using trigonometric identities to express cot in terms of sin −xy3 or by drawing a diagram, as in Figure 1, where is interpreted as an angle of a right triangle. Since sin −xy3, we label the opposite side and the hypotenuse as having lengths x and 3. Then the Pythagorean Theorem gives the length of the adjacent side as s9 2 x 2 , so we can simply read the value of cot from the figure: cot −s9 2 x 2 x

(Although . 0 in the diagram, this expression for cot is valid even when , 0.) Since sin −xy3, we have −sin21sxy3d and so

y s9 2 x 2 x 2 dx −2cot 2 1 C −2 s9 2 x 2 x 2 sin21S x 3D 1 C ■

EXAMPLE 2 Find the area enclosed by the ellipse x 2 a 2 1 y 2 b 2 −1

SOLUTION Solving the equation of the ellipse for y, we get y 2 | b 2 −1 2 x 2 | a 2 −a 2 2 x 2 a 2 or y −6 b a sa 2 2 x 2

Because the ellipse is symmetric with respect to both axes, the total area A is four times the area in the first quadrant (see Figure 2). The part of the ellipse in the first quadrant is given by the function y −b a sa 2 2 x 2 0 < x < a

and so 1 4 A −y | 0 b | a a sa 2 2 x 2 dx

To evaluate this integral we substitute x −a sin . Then dx −a cos d . To change 3

¨ x

œ„„„„„ 9-≈ FIGURE 1 sin −x 3

y

0 x (0, b)

(a, 0)

FIGURE 2 x 2 a 2 1 y 2 b 2 −1

the limits of integration we note that when x −0, sin −0, so −0; when x −a, sin −1, so −y2. Also sa 2 2 x 2 −sa 2 2 a 2 sin2 −sa 2 cos2 −a|cos | −a cos since 0 < < y2. Therefore

A −4 b a y | 0 sa 2 2 x 2 dx −4 b | a | a y | y2 0 a cos a cos d

−4ab y y2 0 cos2 d −4ab y y2 0 1 2s1 1 cos 2 d d

−2abf 1 1 2 sin 2 g 0 y2 −2abS 2 1 0 2 0D −ab We have shown that the area of an ellipse with semiaxes a and b is ab. In particular, taking a −b −r, we have proved the famous formula that the area of a circle with radius r is r 2. ■

NOTE Because the integral in Example 2 was a definite integral, we changed the limits of integration and did not have to convert back to the original variable x.

EXAMPLE 3 Find y 1 x 2sx 2 1 4 dx. SOLUTION Let x −2 tan , 2y2 , , y2. Then dx −2 sec2 d and sx 2 1 4 −s4stan 2 1 1d −s4 sec 2 −2|sec | −2 sec So we have y | x 2sx 2 1 4 −y | dx | 4 tan2 2 sec −1 | 2 sec2 d | 4 y sec tan2 d

To evaluate this trigonometric integral we put everything in terms of sin and cos :

sec tan2 − cos cos2 | 1 | sin2 −cos sin2

Therefore, making the substitution u −sin , we have

y | x 2sx 2 1 4 −1 | dx | 4 y cos | sin2 d −1 | 4 y du u 2

−1 4 S2 1 uD 1 C −2 1 4 sin 1 C

−2 csc 4 1 C

We use Figure 3 to determine that csc −sx 2 1 4 yx and so

y dx x 2sx 2 1 4 −2 sx 2 1 4 4x 1 C ■ œ„„„„„ ≈+4

2 ¨ x

FIGURE 3 tan −x 2

EXAMPLE 4 Find y x sx 2 1 4 dx. SOLUTION It would be possible to use the trigonometric substitution x −2 tan here (as in Example 3). But the direct substitution u −x 2 1 4 is simpler, because then du −2x dx and

y | sx 2 1 4 dx −1 | x | 2 y du su −su 1 C −sx 2 1 4 1 C ■

NOTE Example 4 illustrates the fact that even when trigonometric substitutions are pos­ sible, they may not give the easiest solution. You should look for a simpler method first.

EXAMPLE 5 Evaluate y dx sx 2 2 a 2 , where a . 0. SOLUTION 1 We let x −a sec , where 0 , , y2 or , , 3y2. Then dx −a sec tan d and sx 2 2 a 2 −sa 2ssec 2 2 1d −sa 2 tan2 −a|tan | −a tan Therefore

y dx sx 2 2 a 2 −y a sec tan a tan d −y sec d −ln|sec 1 tan | 1 C The triangle in Figure 4 gives tan −sx 2 2 a 2 ya, so we have

y dx sx 2 2 a 2 −ln Z x a 1 sx 2 2 a 2 a Z 1 C −ln|x 1 sx 2 2 a 2 | 2 ln a 1 C Writing C1 −C 2 ln a, we have

1 y dx sx 2 2 a 2 −ln |x 1 sx 2 2 a 2 | 1 C1 SOLUTION 2 For x . 0 the hyperbolic substitution x −a cosh t can also be used. Using the identity cosh2y 2 sinh2y −1, we have

sx 2 2 a 2 −sa 2scosh2t 2 1d −sa 2 sinh2t −a sinh t

Since dx −a sinh t dt, we obtain

y dx sx 2 2 a 2 −y a sinh t dt a sinh t −y dt −t 1 C

Since cosh t −xya, we have t −cosh21sxyad and

2 y dx sx 2 2 a 2 −cosh21S x aD 1 C Although Formulas 1 and 2 look quite different, they are actually equivalent by Formula 3.11.4. ■ œ„„„„„

a ¨ x ≈-a@

FIGURE 4 sec −x a

NOTE As Example 5 illustrates, hyperbolic substitutions can be used in place of trigo­ nometric substitutions and sometimes they lead to simpler answers. But we usually use trigonometric substitutions because trigonometric identities are more familiar than hyperbolic identities.

EXAMPLE 6 Find y 3s3y2 0 x 3 s4x 2 1 9d3y2 dx. SOLUTION First we note that s4x 2 1 9d3y2 −ss4x 2 1 9 )3 so trigonometric substitution is appropriate. Although s4x 2 1 9 is not quite one of the expressions in the table of trigonometric substitutions, it becomes one of them if we make the preliminary substitution u −2x, which gives su2 1 9. Then we substitute u −3 tan or, equivalently, x −3 2 tan , which gives dx −3 2 sec2 d and s4x 2 1 9 −s9 tan2 1 9 −3 sec When x −0, tan −0, so −0; when x −3s3 y2, tan −s3 , so −y3.

y 3s3y2 0 x 3 s4x 2 1 9d3y2 dx −y y3 0 27 8 tan3 27 sec3 3 2 sec2 d

−3 16 y y3 0 tan3 sec d −3 16 y y3 0 sin3 cos2 d

−3 16 y y3 0 1 2 cos2 cos2 sin d

Now we substitute u −cos so that du −2sin d . When −0, u −1; when −y3, u −1 2. Therefore

y 3s3y2 0 x 3 s4x 2 1 9d3y2 dx −2 3 16 y | 1 1 2 u2 | 1y2 u2 du

−3 16 y 1y2 1 s1 2 u 22d du −3 16 Fu 1 1 uG 1 1y2

−3 16 f(1 2 1 2) 2 s1 1 1dg −3 32  ■

EXAMPLE 7 Evaluate y x s3 2 2x 2 x 2 dx. SOLUTION We can transform the integrand into a function for which trigonometric substitution is appropriate by first completing the square under the root sign:

3 2 2x 2 x 2 −3 2 sx 2 1 2xd −3 1 1 2 sx 2 1 2x 1 1d

−4 2 sx 1 1d2

This suggests that we make the substitution u −x 1 1. Then du −dx and x −u 2 1, so y | s3 2 2x 2 x 2 dx −y | x | u 2 1 s4 2 u 2 du As Example 6 shows, trigonometric substitution is sometimes a good idea when sx 2 1 a2dny2 occurs in an integral, where n is any integer. The same is true when sa2 2 x 2dny2 or sx 2 2 a2dny2 occur.

We now substitute u −2 sin , giving du −2 cos d and s4 2 u 2 −2 cos , so

y x s3 2 2x 2 x 2 dx −y 2 sin 2 1 2 cos 2 cos d

−y s2 sin 2 1d d −22 cos 2 1 C −2s4 2 u 2 2 sin21S u 2D 1 C −2s3 2 2x 2 x 2 2 sin21S x 1 1 2 D 1 C ■ Figure 5 shows the graphs of the integrand in Example 7 and its indefinite integral (with C −0). Which is which?

FIGURE 5 _4

_5 3

2

7.3 Exercises

1–4 (a) Determine an appropriate trigonometric substitution. (b) Apply the substitution to transform the integral into a trigonometric integral. Do not evaluate the integral. 1. y x 3 s1 1 x 2 dx 2. y x 3 s9 2 x 2 dx 3. y x 2 sx 2 2 2 dx 4. y x 3 s9 2 4x 2d3y2 dx

5–8 Evaluate the integral using the indicated trigonometric substitution. Sketch and label the associated right triangle. 5. y x 3 s1 2 x 2 dx x − sin

6. y x 3 s9 1 x 2 dx x −3 tan

7. y s4x 2 2 25 x dx | x −5 | 2 sec

8. y s2 2 x 2 x 2 dx x −s2 sin

9–36 Evaluate the integral. 9. y x 3s16 1 x 2 dx 10. y x 2 s9 2 x 2 dx 11. y sx2 2 1 x 4 dx 12. y 3 0 x s36 2 x 2 dx 13. y a 0 dx sa2 1 x 2d3y2, a . 0 14. y dt t 2st 2 2 16 15. y 3 2 dx sx2 2 1d3y2 16. y 2y3 0 s4 2 9x 2 dx

17. y 1y2 0 x s1 2 4x 2 dx 18. y 2 0 dt s4 1 t2 19. y sx 2 2 9 x 3 dx 20. y 1 0 dx sx 2 1 1d2

21. y a 0 x 2sa 2 2 x 2 dx 22. y s3y4 1y4 s1 2 4x 2 dx

23. y x sx 2 2 7 dx 24. y x s1 1 x 2 dx 25. y s1 1 x 2 x dx 26. y 0.3 0 x s9 2 25x 223y2 dx 27. y 0.6 0 x 2 s9 2 25x 2 dx 28. y 1 0 sx 2 1 1 dx

29. y dx sx2 1 2x 1 5 30. y 1 0 sx 2 x 2 dx

31. y x2 s3 1 2x 2 x2 dx 32. y x 2 s3 1 4x 2 4x 2d3y2 dx

33. y sx 2 1 2x dx | 34. y | x 2 1 1 sx 2 2 2x 1 2d2 dx

35. y xs1 2 x 4 dx 36. y y2 0 cos t s1 1 sin2t dt

37. (a) Use trigonometric substitution to show that

y dx sx 2 1 a 2 −ln(x 1 sx 2 1 a 2 ) 1 C

(b) Use the hyperbolic substitution x −a sinh t to show that

y dx sx 2 1 a 2 −sinh21S x aD 1 C These formulas are connected by Formula 3.11.3. 38. Evaluate y x 2 sx 2 1 a 2d3y2 dx

(a) by trigonometric substitution. (b) by the hyperbolic substitution x −a sinh t. 39. Find the average value of f sxd −sx 2 2 1yx, 1 < x < 7. 40. Find the area of the region bounded by the hyperbola 9x 2 2 4y 2 −36 and the line x −3. 41. Prove the formula A −1 2r 2 for the area of a sector of a circle with radius r and central angle . [Hint: Assume 0 , , y2 and place the center of the circle at the origin so it has the equation x 2 1 y 2 −r 2. Then A is the sum of the area of the triangle POQ and the area of the region PQR in the figure.]

O x y

R Q ¨ P

42. Evaluate the integral

y dx x 4sx 2 2 2 Graph the integrand and its indefinite integral on the same screen and check that your answer is reasonable. 43. Find the volume of the solid obtained by rotating about the x-axis the region enclosed by the curves y −9ysx 2 1 9d, y −0, x −0, and x −3. 44. Find the volume of the solid obtained by rotating about the line x −1 the region under the curve y −xs1 2 x 2 , 0 < x < 1. 45. (a) Use trigonometric substitution to verify that y 0 sa 2 2 t 2 dt −1 | x | 2a 2 sin21sxyad 1 1 | 2x sa 2 2 x 2 ; (b) Use the figure to give trigonometric interpretations of both terms on the right side of the equation in part (a).

¨ ¨ y=œ„„„„„ a@-t@

t 0 y a

x

46. The parabola y −1 2x 2 divides the disk x 2 1 y 2 < 8 into two parts. Find the areas of both parts.

47. A torus is generated by rotating the circle x 2 1 sy 2 Rd2 −r 2 about the x-axis. Find the volume enclosed by the torus.

48. A charged rod of length L produces an electric field at point Psa, bd given by

EsPd −y L2a 2a b 4«0sx 2 1 b 2d3y2 dx

where  is the charge density per unit length on the rod and «0 is the free space permittivity (see the figure). Evaluate the integral to determine an expression for the electric field EsPd.

0 x y

L P(a, b)

49. Find the area of the crescent-shaped region (called a lune) bounded by arcs of circles with radii r and R. (See the figure.)

R r

50. A water storage tank has the shape of a cylinder with diameter 10 m. It is mounted so that the circular cross-sections are vertical. If the depth of the water is 7 m, what per­cent­ age of the total capacity is being used?
