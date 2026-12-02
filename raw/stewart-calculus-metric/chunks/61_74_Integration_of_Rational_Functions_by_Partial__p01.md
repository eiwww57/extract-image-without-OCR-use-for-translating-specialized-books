# 7.4 Integration of Rational Functions by Partial Fractions

Integration of Rational Functions by Partial Fractions

In this section we show how to integrate any rational function (a ratio of polynomials) by expressing it as a sum of simpler fractions, called partial fractions, that we already know how to integrate. To illustrate the method, observe that by taking the fractions 2ysx 2 1d and 1ysx 1 2d to a common denominator we obtain

2 x 2 1 2 1 x 1 2 −2sx 1 2d 2 sx 2 1d sx 2 1dsx 1 2d − x 1 5 x 2 1 x 2 2

If we now reverse the procedure, we see how to integrate the function on the right side of this equation:

y x 1 5 x 2 1 x 2 2 dx −y S 2 x 2 1 2 1 x 1 2D dx −2 ln|x 2 1| 2 ln|x 1 2| 1 C ■ The Method of Partial Fractions To see how the method of partial fractions works in general, let’s consider a rational function fsxd −Psxd Qsxd

where P and Q are polynomials. It’s possible to express f as a sum of simpler frac­ tions pro­vided that the degree of P is less than the degree of Q. Such a rational function is called proper. Recall that if Psxd −anx n 1 an21x n21 1 ∙∙∙1 a1x 1 a0

where an ± 0, then the degree of P is n and we write degsPd −n. If f is improper, that is, degsPd > degsQd, then we must take the preliminary step of dividing Q into P (by long division) until a remainder Rsxd is obtained such that degsRd , degsQd. The result is

1 fsxd −Psxd Qsxd −Ssxd 1 Rsxd Qsxd

where S and R are also polynomials. As the following example illustrates, sometimes this preliminary step is all that is required.

EXAMPLE 1 Find y x 3 1 x x 2 1 dx.

SOLUTION Since the degree of the numerator is greater than the degree of the denominator, we first perform the long division. This enables us to write

y x 3 1 x x 2 1 dx −y Sx 2 1 x 1 2 1 2 x 2 1D dx −x 3 3 1 x 2 2 1 2x 1 2 ln|x 2 1| 1 C ■ 7.4

x-1 ≈+x +2 ˛-≈ ≈+x ≈-x 2x 2x-2 2 ˛ +x )

If the denominator Qsxd in Equation 1 is factorable, then the next step is to factor Qsxd as far as possible. It can be shown that any polynomial Q can be factored as a product of linear factors (of the form ax 1 bd and irreducible quadratic factors (of the form ax 2 1 bx 1 c, where b 2 2 4ac , 0). For instance, if Qsxd −x 4 2 16, we could factor it as

Qsxd −sx 2 2 4dsx 2 1 4d −sx 2 2dsx 1 2dsx 2 1 4d

The third step is to express the proper rational function RsxdyQsxd (from Equation 1) as a sum of partial fractions of the form

A sax 1 bdi or Ax 1 B sax 2 1 bx 1 cd j

A theorem in algebra guarantees that it is always possible to do this. We explain the details for the four cases that occur. CASE I The denominator Qsxd is a product of distinct linear factors. This means that we can write

Qsxd −sa1x 1 b1dsa2x 1 b2d ∙∙∙sak x 1 bkd

where no factor is repeated (and no factor is a constant multiple of another). In this case the partial fraction theorem states that there exist constants A1, A2, . . . , Ak such that

2 Rsxd Qsxd − A1 a1x 1 b1 1 A2 a2x 1 b2 1 ∙∙∙1 Ak akx 1 bk

These constants can be determined as in the following example.

EXAMPLE 2 Evaluate y x 2 1 2x 2 1 2x 3 1 3x 2 2 2x dx.

SOLUTION Since the degree of the numerator is less than the degree of the denominator, we don’t need to divide. We factor the denominator as

2x 3 1 3x 2 2 2x −xs2x 2 1 3x 2 2d −xs2x 2 1dsx 1 2d

Since the denominator has three distinct linear factors, the partial fraction decomposition of the integrand (2) has the form

3 x 2 1 2x 2 1 xs2x 2 1dsx 1 2d −A x 1 B 2x 2 1 1 C x 1 2

To determine the values of A, B, and C, we multiply both sides of this equation by the least common denominator, xs2x 2 1dsx 1 2d, obtaining

4 x 2 1 2x 2 1 −As2x 2 1dsx 1 2d 1 Bxsx 1 2d 1 Cxs2x 2 1d

Expanding the right side of Equation 4 and writing it in the standard form for polyno­mials, we get

5 x 2 1 2x 2 1 −s2A 1 B 1 2Cdx 2 1 s3A 1 2B 2 Cdx 2 2A Another method for finding A, B, and C is given in the note after this example.

The polynomials on each side of Equation 5 are identical, so the coefficients of corresponding terms must be equal. The coefficient of x 2 on the right side, 2A 1 B 1 2C, must equal the coefficient of x 2 on the left side—namely, 1. Likewise, the coefficients of x are equal and the constant terms are equal. This gives the following system of equations for A, B, and C:

2A 1 B 1 2C −1

3A 1 2B 2 C −2

22A −21

Solving, we get A −1 | 2, B −1 | 5, and C −2 1 | 10, and so

y x 2 1 2x 2 1 2x 3 1 3x 2 2 2x dx −y S 1 | 2 1 | x 1 1 5 1 2x 2 1 2 1 10 1 x 1 2D dx −1 | 2 ln |x| 1 1 | 10 ln |2x 2 1| 2 1 | 10 ln |x 1 2| 1 K

In integrating the middle term we have made the mental substitution u −2x 2 1, which gives du −2 dx and dx −1 2 du. ■

NOTE We can use an alternative method to find the coefficients A, B, and C in Exam­ple 2. Equation 4 is an identity; it is true for every value of x. Let’s choose values of x that simplify the equation. If we put x −0 in Equation 4, then the second and third terms on the right side vanish and the equation then becomes 22A −21, or A −1 2. Likewise, x −1 2 gives 5By4 −1 4 and x −22 gives 10C −21, so B −1 5 and C −2 1 10. (You may object that Equation 3 is not valid for x −0, 1 2, or 22, so why should Equation 4 be valid for those values? In fact, Equation 4 is true for all values of x, even x −0, 1 2, and 22. See Exercise 75 for the reason.)

EXAMPLE 3 Find y dx x 2 2 a 2 , where a ± 0.

SOLUTION The method of partial fractions gives

1 x 2 2 a 2 − 1 sx 2 adsx 1 ad − A x 2 a 1 B x 1 a

and therefore Asx 1 ad 1 Bsx 2 ad −1

Using the method of the preceding note, we put x −a in this equation and get As2ad −1, so A −1ys2ad. If we put x −2a, we get Bs22ad −1, so B −21ys2ad. Thus y | x 2 2 a 2 −1 | dx 2a y S 1 x 2 a 2 1 x 1 aD dx −1 2a (ln |x 2 a| 2 ln |x 1 a|) 1 C We could check our work by taking the terms to a common denominator and adding them.

Since ln x 2 ln y −lnsxyyd, we can write the integral as

6 y | x 2 2 a 2 −1 | dx 2a ln Z x 2 a x 1 a Z 1 C (See Exercises 61–62 for ways of using Formula 6.) ■

CASE II Qsxd is a product of linear factors, some of which are repeated. Suppose the first linear factor sa1x 1 b1d is repeated r times; that is, sa1x 1 b1dr occurs in the factorization of Qsxd. Then instead of the single term A1ysa1x 1 b1d in Equation 2, we would use

7 A1 a1x 1 b1 1 A2 sa1x 1 b1d2 1 ∙∙∙1 Ar sa1x 1 b1dr

By way of illustration, we could write

x 3 2 x 1 1 x 2sx 2 1d3 −A x 1 B x 2 1 C x 2 1 1 D sx 2 1d2 1 E sx 2 1d3

but we prefer to work out in detail a simpler example.

EXAMPLE 4 Find y x 4 2 2x 2 1 4x 1 1 x 3 2 x 2 2 x 1 1 dx.

SOLUTION The first step is to divide. The result of long division is

x 4 2 2x 2 1 4x 1 1 x 3 2 x 2 2 x 1 1 −x 1 1 1 4x x 3 2 x 2 2 x 1 1

The second step is to factor the denominator Qsxd −x 3 2 x 2 2 x 1 1. Since Qs1d −0, we know that x 2 1 is a factor and we obtain x 3 2 x 2 2 x 1 1 −sx 2 1dsx 2 2 1d −sx 2 1dsx 2 1dsx 1 1d −sx 2 1d2sx 1 1d

Since the linear factor x 2 1 occurs twice, the partial fraction decomposition is

4x sx 2 1d2sx 1 1d − A x 2 1 1 B sx 2 1d2 1 C x 1 1

Multiplying by the least common denominator, sx 2 1d2sx 1 1d, we get

8 4x −Asx 2 1dsx 1 1d 1 Bsx 1 1d 1 Csx 2 1d2 −sA 1 Cdx 2 1 sB 2 2Cdx 1 s2A 1 B 1 Cd

Now we equate coefficients:

A 1 C −0 2 B 2 2C −4 2A 1 B 1 C −0

Solving, we obtain A −1, B −2, and C −21, so

y x 4 2 2x 2 1 4x 1 1 x 3 2 x 2 2 x 1 1 dx −y Fx 1 1 1 1 x 2 1 1 2 sx 2 1d2 2 1 x 1 1G dx −x 2 2 1 x 1 ln |x 2 1| 2 | x 2 1 2 ln |x 1 1| 1 K | 2

−x 2 2 1 x 2 2 x 2 1 1 ln Z x 2 1 x 1 1 Z 1 K  ■

NOTE We could also determine the coefficients A, B, and C in Example 4 by following the method given after Example 2. Putting x −1 in Equation 8 gives 4 −2B, so B −2 and, likewise, putting x −21 gives 24 −4C, so C −21. There is no value of x that makes the second and third terms on the right side of Equation 8 vanish, so we can’t find the value of A as easily. But we can choose a third value for x that still gives a useful relationship between A, B, and C. For instance x −0 gives 0 −2A 1 B 1 C, so A −1.

CASE III Qsxd contains irreducible quadratic factors, none of which is repeated. If Qsxd has the factor ax 2 1 bx 1 c, where b 2 2 4ac , 0, then, in addition to the partial fractions in Equations 2 and 7, the expression for RsxdyQsxd will have a term of the form

9 Ax 1 B ax 2 1 bx 1 c

where A and B are constants to be determined. For instance, the function given by fsxd −xyfsx 2 2dsx 2 1 1dsx 2 1 4dg has a partial fraction decomposition of the form

x sx 2 2dsx 2 1 1dsx 2 1 4d − x 2 2 1 Bx 1 C | A | x 2 1 1 1 Dx 1 E x 2 1 4

The term given in (9) can be integrated by completing the square (if necessary) and using the formula

10 y | x 2 1 a 2 −1 | dx a tan21S x aD 1 C EXAMPLE 5 Evaluate y 2x 2 2 x 1 4 x 3 1 4x dx.

SOLUTION Since x 3 1 4x −xsx 2 1 4d can’t be factored further, we write

2x 2 2 x 1 4 xsx 2 1 4d −A x 1 Bx 1 C x 2 1 4

Multiplying by xsx 2 1 4d, we have 2x 2 2 x 1 4 −Asx 2 1 4d 1 sBx 1 Cdx −sA 1 Bdx 2 1 Cx 1 4A

Equating coefficients, we obtain

A 1 B −2 C −21 4A −4

Therefore A −1, B −1, and C −21 and so y 2x 2 2 x 1 4 x 3 1 4x dx −y S 1 x 1 x 2 1 x 2 1 4D dx In order to integrate the second term we split it into two parts:

y x 2 1 | x 2 1 4 dx −y | x 2 1 4 dx 2 y | x | 1 x 2 1 4 dx We make the substitution u −x 2 1 4 in the first of these integrals so that du −2x dx. We evaluate the second integral by means of Formula 10 with a −2: y 2x 2 2 x 1 4 xsx 2 1 4d dx −y 1 | x dx 1 y | x 2 1 4 dx 2 y | x | 1 x 2 1 4 dx −ln |x| 1 1 2 lnsx 2 1 4d 2 1 2 tan21sxy2d 1 K ■

EXAMPLE 6 Evaluate y 4x 2 2 3x 1 2 4x 2 2 4x 1 3 dx.

SOLUTION Since the degree of the numerator is not less than the degree of the denominator, we first divide and obtain 4x 2 2 3x 1 2 4x 2 2 4x 1 3 −1 1 x 2 1 4x 2 2 4x 1 3 Notice that the quadratic 4x 2 2 4x 1 3 is irreducible because its discriminant is b 2 2 4ac −232 , 0. This means it can’t be factored, so we don’t need to use the partial fraction technique. To integrate the given function we complete the square in the denominator: 4x 2 2 4x 1 3 −s2x 2 1d2 1 2

This suggests that we make the substitution u −2x 2 1. Then du −2 dx and x −1 2su 1 1d, so y 4x 2 2 3x 1 2 4x 2 2 4x 1 3 dx −y S1 1 x 2 1 4x 2 2 4x 1 3D dx −x 1 1 2 y 1 2su 1 1d 2 1 u 2 1 2 du −x 1 1 4 y u 2 1 u 2 1 2 du

−x 1 1 4 y u u 2 1 2 du 2 1 4 y 1 u 2 1 2 du

−x 1 1 8 lnsu 2 1 2d 2 1 4 1 s2 tan21S u s2 D 1 C −x 1 1 8 lns4x 2 2 4x 1 3d 2 1 4s2 tan21S 2x 2 1 s2 D 1 C ■

NOTE Example 6 illustrates the general procedure for integrating a partial fraction of the form Ax 1 B ax 2 1 bx 1 c where b 2 2 4ac , 0

We complete the square in the denominator and then make a substitution that brings the integral into the form

y Cu 1 D | u2 1 a2 du −C y | u2 1 a2 du 1 D y | u | 1 u2 1 a2 du

Then the first integral is a logarithm and the second is expressed in terms of tan21.

CASE IV Qsxd contains a repeated irreducible quadratic factor. If Qsxd has the factor sax 2 1 bx 1 cdr, where b 2 2 4ac , 0, then instead of the single partial fraction (9), the sum

11 A1x 1 B1 ax 2 1 bx 1 c 1 A2x 1 B2 sax 2 1 bx 1 cd2 1 ∙∙∙1 Arx 1 Br sax 2 1 bx 1 cdr

occurs in the partial fraction decomposition of RsxdyQsxd. Each of the terms in (11) can be integrated by using a substitution or by first completing the square if necessary.

EXAMPLE 7 Write out the form of the partial fraction decomposition of the function x 3 1 x 2 1 1 xsx 2 1dsx 2 1 x 1 1dsx 2 1 1d3 SOLUTION x 3 1 x 2 1 1 xsx 2 1dsx 2 1 x 1 1dsx 2 1 1d3

− A x 1 B x 2 1 1 x 2 1 x 1 1 1 Ex 1 F | Cx 1 D | x 2 1 1 1 Gx 1 H sx 2 1 1d2 1 Ix 1 J sx 2 1 1d3  ■

EXAMPLE 8 Evaluate y 1 2 x 1 2x 2 2 x 3 xsx 2 1 1d2 dx.

SOLUTION The form of the partial fraction decomposition is

1 2 x 1 2x 2 2 x 3 xsx 2 1 1d2 −A | x 1 Bx 1 C | x 2 1 1 1 Dx 1 E sx 2 1 1d2

Multiplying by xsx 2 1 1d2, we have 2x 3 1 2x 2 2 x 1 1 −Asx 2 1 1d2 1 sBx 1 Cdxsx 2 1 1d 1 sDx 1 Edx −Asx 4 1 2x 2 1 1d 1 Bsx 4 1 x 2d 1 Csx 3 1 xd 1 Dx 2 1 Ex −sA 1 Bdx 4 1 Cx 3 1 s2A 1 B 1 Ddx 2 1 sC 1 Edx 1 A

If we equate coefficients, we get the system

A 1 B −0 C −21 2A 1 B 1 D −2 C 1 E −21 A −1 It would be extremely tedious to work out by hand the numerical values of the coefficients in Example 7. Most computer algebra systems, however, can find the numerical values very quickly:

A −21, | B −1 | 8, | C −D −21, E −15 | 8 , | F −21 | 8, | G −H −3 | 4, I −21 | 2, | J −1 2

which has the solution A −1, B −21, C −21, D −1, and E −0. Thus

y 1 2 x 1 2x 2 2 x 3 xsx 2 1 1d2 dx −y S 1 x 2 x 1 1 x 2 1 1 1 x sx 2 1 1d2D dx −y dx | x 2 y | x 2 1 1 dx 2 y | x | x 2 1 1 1 y | dx | x dx sx 2 1 1d2

−ln |x| 2 1 | 2 lnsx 2 1 1d 2 tan21x 2 | 1 2sx 2 1 1d 1 K ■

NOTE Example 8 worked out rather nicely because the coefficient E turned out to be 0. In general, we might get a term of the form 1ysx 2 1 1d2. One way to integrate such a term is to make the substitution x −tan . Another method is to use the formula in Exercise 76. Partial fractions can sometimes be avoided when integrating a rational function. For instance, although the integral y x 2 1 1 xsx 2 1 3d dx

could be evaluated by using the method of Case III, it’s much easier to observe that if u −xsx 2 1 3d −x 3 1 3x, then du −s3x 2 1 3d dx and so

y x 2 1 1 xsx 2 1 3d dx −1 3 ln |x 3 1 3x| 1 C

■ Rationalizing Substitutions Some nonrational functions can be changed into rational functions by means of appropri­ ate substitutions. In particular, when an integrand contains an expression of the form s n tsxd, then the substitution u −s n tsxd may be effective. Other instances appear in the exercises.

EXAMPLE 9 Evaluate y sx 1 4 x dx.

SOLUTION Let u −sx 1 4 . Then u 2 −x 1 4, so x −u 2 2 4 and dx −2u du. Therefore

y sx 1 4 x dx −y | u 2 2 4 2u du −2 y | u | u 2 u 2 2 4 du −2 y S1 1 4 u 2 2 4D du We can evaluate this integral either by factoring u 2 2 4 as su 2 2dsu 1 2d and using partial fractions or by using Formula 6 with a −2:

y sx 1 4 x dx −2 y du 1 8 y du u 2 2 4

−2u 1 8 1 2 2 lnZ u 2 2 u 1 2 Z 1 C −2sx 1 4 1 2 lnZ sx 1 4 2 2 sx 1 4 1 2 Z 1 C ■ In the second and fourth terms we made the mental substitution u −x 2 1 1.

7.4 Exercises

1–6 Write out the form of the partial fraction decomposition of the function (as in Example 7). Do not determine the numerical values of the coefficients.

1. (a) 1 sx 2 3dsx 1 5d (b) 2x 1 5 sx 2 2d2sx 2 1 2d

2. (a) x 2 6 x 2 1 x 2 6 (b) 1 x 2 1 x 4

3. (a) x 2 1 4 x 3 2 3x 2 1 2x (b) x 3 1 x xs2x 2 1d2sx 2 1 3d2

4. (a) 5 x 4 2 1 (b) x 4 1 x 1 1 sx 3 2 1dsx 2 2 1d

5. (a) x 5 1 1 sx 2 2 xdsx 4 1 2x 2 1 1d (b) x 2 x 2 1 x 2 6

6. (a) x 6 x 2 2 4 (b) x 4 sx 2 2 x 1 1dsx 2 1 2d2

7–40 Evaluate the integral. 7. y 5 sx 2 1dsx 1 4d dx 8. y x 2 12 x 2 2 4x dx

9. y 5x 1 1 s2x 1 1dsx 2 1d dx 10. y y sy 1 4ds2y 2 1d dy 11. y 1 0 2 2x2 1 3x 1 1 dx 12. y 1 0 x 2 4 x 2 2 5x 1 6 dx

13. y 1 xsx 2 ad dx 14. y 1 sx 1 adsx 1 bd dx 15. y x 2 x 2 1 dx 16. y 3t 2 2 t 1 1 dt

17. y 2 1 4y 2 2 7y 2 12 ysy 1 2dsy 2 3d dy 18. y 2 1 3x 2 1 6x 1 2 x 2 1 3x 1 2 dx

19. y 1 0 x 2 1 x 1 1 sx 1 1d2sx 1 2d dx 20. y 3 2 xs3 2 5xd s3x 2 1dsx 2 1d2 dx 21. y dt st 2 2 1d2 22. y 3x 2 1 12x 2 20 x 4 2 8x 2 1 16 dx

23. y 10 sx 2 1dsx 2 1 9d dx 24. y 3x 2 2 x 1 8 x 3 1 4x dx

25. y 0 21 x 3 2 4x 1 1 x 2 2 3x 1 2 dx 26. y 2 1 x 3 1 4x 2 1 x 2 1 x 3 1 x 2 dx

27. y 4x x 3 1 x 2 1 x 1 1 dx 28. y x 2 1 x 1 1 sx 2 1 1d2 dx 29. y x 3 1 4x 1 3 x4 1 5x 2 1 4 dx 30. y x 3 1 6x 2 2 x 4 1 6x 2 dx 31. y x 1 4 x 2 1 2x 1 5 dx 32. y 1 0 x x 2 1 4x 1 13 dx

33. y 1 x 3 2 1 dx 34. ­y x 3 2 2x 2 1 2x 2 5 x 4 1 4x 2 1 3 dx

35. y 1 0 x 3 1 2x x 4 1 4x 2 1 3 dx 36. y x 5 1 x 2 1 x 3 1 1 dx

37. y 5x4 1 7x 2 1 x 1 2 xsx 2 1 1d2 dx 38. y x 4 1 3x 2 1 1 x 5 1 5x 3 1 5x dx 39. y x 2 2 3x 1 7 sx 2 2 4x 1 6d2 dx 40. y x 3 1 2x 2 1 3x 2 2 sx 2 1 2x 1 2d2 dx

41–56 Make a substitution to express the integrand as a rational function and then evaluate the integral. 41. y dx xsx 2 1 42. y dx 2sx 1 3 1 x 43. y dx x 2 1 xsx 44. y 1 0 1 1 1 s 3 x dx

45. y x 3 s 3 x 2 1 1 dx 46. y dx (1 1 sx )2 47. y 1 sx 2 s 3 x dx fHint: Substitute u − 6sx .g

48. y 1 x 2 x1y5 dx

49. y 1 x 2 3sx 1 2 dx 50. y s1 1 sx x dx

51. y e 2x e 2x 1 3e x 1 2 dx 52. y sin x cos2x 2 3 cos x dx

53. y sec 2 t tan2 t 1 3 tan t 1 2 dt 54. y e x se x 2 2dse 2x 1 1d dx

55. y dx 1 1 e x 56. y cosh t sinh2t 1 sinh4t dt

57–58 Use integration by parts, together with the techniques of this section, to evaluate the integral. 57. y lnsx 2 2 x 1 2d dx 58. y x tan21x dx

59. Use a graph of f sxd −1ysx 2 2 2x 2 3d to decide whether y 2 0 f sxd dx is positive or negative. Use the graph to give a rough estimate of the value of the integral and then use partial fractions to find the exact value. ;

60. Evaluate y 1 x 2 1 k dx

by considering several cases for the constant k. 61–62 Evaluate the integral by completing the square and using Formula 6. 61. y dx x 2 2 2x 62. y 2x 1 1 4x 2 1 12x 2 7 dx

63. Weierstrass Substitution The German mathematician Karl Weierstrass (1815–1897) noticed that the substitution t −tansxy2d will convert any rational function of sin x and cos x into an ordinary rational function of t. (a) If t −tansxy2d, 2 , x , , sketch a right triangle or use trigonometric identities to show that

cos x 2 − 1 s1 1 t 2 and sin x 2 − t s1 1 t 2 (b) Show that

cos x −1 2 t 2 1 1 t 2 and sin x − 2t 1 1 t 2

(c) Show that dx − 2 1 1 t 2 dt .

64–67 Use the substitution in Exercise 63 to transform the integrand into a rational function of t and then evaluate the integral. 64. y dx 1 2 cos x 65. y 1 3 sin x 2 4 cos x dx 66. y y2 y3 1 1 1 sin x 2 cos x dx 67. y y2 0 sin 2x 2 1 cos x dx

68–69 Find the area of the region under the given curve from 1 to 2.

68. y − 1 x 3 1 x 69. y −x 2 1 1 3x 2 x 2

70. Find the volume of the resulting solid if the region under the curve y − 1 x 2 1 3x 1 2

from x −0 to x −1 is rotated about (a) the x-axis and (b) the y-axis. 71. One method of slowing the growth of an insect population without using pesticides is to introduce into the population a number of sterile males that mate with fertile females but pro­ duce no offspring. (The photo shows a screw-worm fly, the first pest effectively eliminated from a region by this method.) Let P represent the number of female insects in a population and S the number of sterile males introduced each generation. Let r be the per capita rate of production of females by females, provided their chosen mate is not sterile. Then the female population is related to time t by

t −y P 1 S Pfsr 2 1dP 2 Sg dP

Suppose an insect population with 10,000 females grows at a rate of r −1.1 and 900 sterile males are added initially. Evaluate the integral to give an equation relating the female population to time. (Note that the resulting equation can’t be solved explicitly for P.)

USDA 72. Factor x 4 1 1 as a difference of squares by first adding and subtracting the same quantity. Use this factorization to evalu­ ate y 1ysx 4 1 1d dx. 73. (a) Use a computer algebra system to find the partial fraction decomposition of the function

f sxd − 4x 3 2 27x 2 1 5x 2 32 30x 5 2 13x 4 1 50x 3 2 286x 2 2 299x 2 70 (b) Use part (a) to find y f sxd dx (by hand) and compare with the result of using the CAS to integrate f directly. Comment on any discrepancy. 74. (a) Use a computer algebra system to find the partial fraction decomposition of the function

f sxd − 12x 5 2 7x 3 2 13x 2 1 8 100x 6 2 80x 5 1 116x 4 2 80x 3 1 41x 2 2 20x 1 4 (b) Use part (a) to find y f sxd dx and graph f and its indefinite integral on the same screen. (c) Use the graph of f to discover the main features of the graph of y f sxd dx. 75. Suppose that F, G, and Q are polynomials and

Fsxd Qsxd −Gsxd Qsxd for all x except when Qsxd −0. Prove that Fsxd −Gsxd for all x. [Hint: Use continuity.] 76. (a) Use integration by parts to show that, for any positive integer n, y dx sx 2 1 a2dn − x 2a2sn 2 1dsx 2 1 a2dn21

1 2a2sn 2 1d y | 2n 2 3 | dx sx 2 1 a2dn21
