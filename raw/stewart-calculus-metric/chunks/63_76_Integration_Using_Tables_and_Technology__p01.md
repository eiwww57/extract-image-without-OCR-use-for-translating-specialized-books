# 7.6 Integration Using Tables and Technology

SECTION 7.6 Integration Using Tables and Technology 89. y s1 2 sin x dx 90. y sin x cos x sin4x 1 cos4x dx 91. y 1 SÎ 9 2 x 2Î 9 2 x

D dx 92. y ssin x 1 cos xd2 dx 93. y y6 s1 1 sin 2

94. We know that Fsxd −y 0 ee t dt is a continuous function by FTC1, though it is not an elementary function. The functions y e x x dx and y 1 ln x dx are not elementary either, but they can be expressed in terms of F. Evaluate the following integrals in terms of F.

(a) y 1 e x x dx

(b) y 2 1 ln x dx 95. The functions y −e x 2 and y −x 2e x 2 don’t have elementary antiderivatives, but y −s2x 2 1 1de x 2 does. Evaluate y s2x 2 1 1de x 2 dx. 73. y sin 2x 1 1 cos4x dx 74. y y3 y4 lnstan xd sin x cos x dx 75. y sx 1 1 1 sx dx 76. y x 2 x 6 1 3x 3 1 2 dx 77. y s3 1 s1 1 x 2

x 2 78. y 1 1 2e x 2 e2x dx 79. y e 2x 1 1 e x dx 80. y lnsx 1 1d x 2 81. y x 1 arcsin x s1 2 x 2 dx 82. y 4 x 1 10 x 2 x 83. y x ln x 2 x 84. y x 2 sx2 1 1 dx 85. y xe x s1 1 e x dx 86. y 1 1 sin x 1 2 sin x dx 87. y x sin2x cos x dx 88. y sec x cos 2x sin x 1 sec x dx Integration Using Tables and Technology In this section we describe how to use tables and mathematical software to integrate functions that have elementary antiderivatives. You should bear in mind, though, that even the most powerful computer software can’t find explicit formulas for the anti­derivatives of functions like e x 2 or the other functions described at the end of Section 7.5. ■ Tables of Integrals Tables of indefinite integrals are very useful when we are confronted by an integral that is difficult to evaluate by hand. In some cases, the results obtained are of a simpler form than those given by a computer. A relatively brief table of 120 integrals, catego­ rized by form, is provided on Reference Pages 6–10 at the back of the book. More extensive tables, containing hundreds or thousands of entries, are available in separate publications or on the Internet. When using such tables, remember that integrals do not often occur in exactly the form listed. Usually we need to use the Substitution Rule or algebraic manipulation to transform a given integral into one of the forms in the table. EXAMPLE 1 The region bounded by the curves y −arctan x, y −0, and x −1 is rotated about the y-axis. Find the volume of the resulting solid. SOLUTION Using the method of cylindrical shells, we see that the volume is V −y 0 2x arctan x dx 7.6

# CHAPTER 7    Techniques of Integration

In the section of the Table of Integrals titled Inverse Trigonometric Forms we locate Formula 92: y u tan21u du −u 2 1 1 tan21u 2 u 2 1 C So the volume is V −2 y 0 x tan21x dx −2F x 2 1 1 tan21x 2 x 2G −fsx 2 1 1d tan21x 2 xg 0 1 −s2 tan21 1 2 1d

−f2sy4d 2 1g −1 2 2 2  ■ EXAMPLE 2 Use the Table of Integrals to find y x 2 s5 2 4x 2 dx. SOLUTION If we look at the section of the table titled Forms Involving sa 2 2 u 2 , we see that the closest entry is Formula 34: y u 2 sa 2 2 u 2 du −2 u 2 sa 2 2 u 2 1 a 2 2 sin21S u aD 1 C This is not exactly what we have, but we will be able to use it if we first make the substitution u −2x: y x 2 s5 2 4x 2 dx −y suy2d2 s5 2 u 2 du 2 −1 8 y u 2 s5 2 u 2 du Then we use Formula 34 with a 2 −5 (so a −s5

): y x 2 s5 2 4x 2 dx −1 8 y u 2 s5 2 u 2 du −1 8 S2 u 2 s5 2 u 2 1 5 2 sin21 u s5 D 1 C

−2 x 8 s5 2 4x 2 1 5 16 sin21S 2x s5 D 1 C ■ EXAMPLE 3 Use the Table of Integrals to evaluate y x 3 sin x dx. SOLUTION If we look in the section called Trigonometric Forms, we see that none of the entries explicitly includes a u 3 factor. However, we can use the reduction formula in entry 84 with n −3: y x 3 sin x dx −2x 3 cos x 1 3 y x 2 cos x dx We now need to evaluate y x 2 cos x dx. We can use the reduction formula in entry 85 with n −2, followed by Formula 82: y x 2 cos x dx −x 2 sin x 2 2 y x sin x dx −x 2 sin x 2 2ssin x 2 x cos xd 1 K The Table of Integrals appears on Reference Pages 6–10 at the back of the book. Remember that when we make the substitution u −2x (so x −uy2), we must also substitute du −2 dx (so dx −duy2). 85. y u n cos u du −u n sin u 2 n y u n21 sin u du

SECTION 7.6 Integration Using Tables and Technology Combining these results, we get y x 3 sin x dx −2x 3 cos x 1 3x 2 sin x 1 6x cos x 2 6 sin x 1 C where C −3K. ■ EXAMPLE 4 Use the Table of Integrals to find y xsx 2 1 2x 1 4 dx. SOLUTION Since the table gives forms involving sa 2 1 x 2 , sa 2 2 x 2 , and sx 2 2 a 2 , but not sax 2 1 bx 1 c , we first complete the square: x 2 1 2x 1 4 −sx 1 1d2 1 3 If we make the substitution u −x 1 1 (so x −u 2 1), the integrand will involve the pattern sa 2 1 u 2 : y xsx 2 1 2x 1 4 dx −y su 2 1d su 2 1 3 du −y usu 2 1 3 du 2 y su 2 1 3 du The first integral is evaluated using the substitution t −u 2 1 3: y usu 2 1 3 du −1 2 y st dt −1 2 2 3t 3y2 −1 3su 2 1 3d3y2 For the second integral we use Formula 21 with a −s3 : y su 2 1 3 du −u 2 su 2 1 3 1 3 2 ln(u 1 su 2 1 3

) Therefore y xsx 2 1 2x 1 4 dx −1 3 sx 2 1 2x 1 4d3y2 2 x 1 1 sx 2 1 2x 1 4 2 3 2 ln(x 1 1 1 sx 2 1 2x 1 4 ) 1 C

■ ■ Integration Using Technology We have seen that the use of tables involves matching the form of the given integrand with the forms of the integrands in the tables. Computers are particularly good at match­ ing pat­terns. And just as we used substitutions in conjunction with tables, a computer algebra system (CAS) or mathematical software with similar capabilities can perform sub­stitutions that transform a given integral into one that occurs in its stored formulas. So it isn’t surprising that we have software that excels at integration. That doesn’t mean that integration by hand is an obsolete skill. We will see that a hand computation sometimes produces an indefinite integral in a form that is more convenient than a machine answer. To begin, let’s see what happens when we ask a computer to integrate the relatively simple function y −1ys3x 2 2d. Using the substitution u −3x 2 2, an easy calcula­ tion by hand gives y 3x 2 2 dx −1 3 ln |3x 2 2| 1 C 21. y sa 2 1 u 2 du −u 2 sa 2 1 u 2 1 a 2 2 ln(u 1 sa 2 1 u 2 ) 1 C

# CHAPTER 7    Techniques of Integration

whereas some software packages return the answer 3 lns3x 2 2d The first thing to notice is that the constant of integration is missing. In other words, we were given a particular antiderivative, not the most general one. Therefore, when mak­ ing use of a machine integration, we might have to add a constant. Second, the absolute value signs were not included in the machine answer. That is fine if our prob­lem is con­ cerned only with values of x greater than 2 3. But if we are interested in other val­ues of x, then we need to insert the absolute value symbol. In the next example we reconsider the integral of Example 4, but this time we use technology to get an answer. EXAMPLE 5 Use a computer to find y xsx 2 1 2x 1 4 dx. SOLUTION Different software may respond with different forms of the answer. One computer algebra system gives 3sx 2 1 2x 1 4d3y2 2 1 4s2x 1 2dsx 2 1 2x 1 4 2 3 2 arcsinh s3

3 s1 1 xd This looks different from the answer we found in Example 4, but it is equivalent because the third term can be rewritten using the identity arcsinh x −ln(x 1 sx 2 1 1) Thus arcsinh s3 s1 1 xd −lnF s3 s1 1 xd 1 s1 3s1 1 xd2 1 1G −ln 1 s3 f1 1 x 1 ss1 1 xd2 1 3 g −ln 1 s3 1 ln(x 1 1 1 sx 2 1 2x 1 4 ) The resulting extra term 23 2 ln(1ys3) can be absorbed into the constant of integration. Another software package gives the answer S 6 1 x 6 1 x 2 3D sx 2 1 2x 1 4 2 3 2 sinh21S 1 1 x s3 Here the first two terms of the answer to Example 4 were combined into a single term by factoring. ■ EXAMPLE 6 Use a computer to evaluate y xsx 2 1 5d8 dx. SOLUTION A computer may give the answer 18 x 18 1 5 2 x 16 1 50x 14 1 1750 3 x 12 1 4375x 10 1 21875x 8 1 218750 x 6 1 156250x 4 1 390625 x 2 The software must have expanded sx 2 1 5d8 using the Binomial Theorem and then integrated each term. This is equation 3.11.3.

SECTION 7.6 Integration Using Tables and Technology If we integrate by hand instead, using the substitution u −x 2 1 5, we get y xsx 2 1 5d8 dx −1 18sx 2 1 5d9 1 C For most purposes, this is a more convenient form of the answer. ■ EXAMPLE 7 Use a computer to find y sin5x cos2x dx. SOLUTION In Example 7.2.2 we found that y sin5x cos2x dx −21 3 cos3x 1 2 5 cos5x 2 1 7 cos7x 1 C Depending on the software used, you may get the answer 7 sin4x cos3x 2 4 35 sin2x cos3x 2 105 cos3x or you might get 2 5 64 cos x 2 192 cos 3x 1 320 cos 5x 2 448 cos 7x We suspect that there are trigonometric identities which show that these three answers are equivalent. In fact, you may be able to use the software to simplify its initial result, using trigonometric identities, to produce the same form of the answer as in Equation 1. ■ 7.6 Exercises 1–6 Use the formula in the indicated entry of the Table of Integrals on Reference Pages 6–10 to evaluate the integral. 1. y y2 cos 5x cos 2x dx ; entry 80 2. y 0 sx 2 x 2 dx ; entry 113 3. y x arcsinsx 2d dx ; entry 87 4. y tan

s2 1 cos

; entry 57 5. y y 5 s4 1 y 4

dy ; entry 26 6. y st 6 2 5 t dt ; entry 41 7–34 Use the Table of Integrals on the Reference Pages to evaluate the integral. 7. y y8 arctan 2x dx 8. y 0 x 2s4 2 x 2 dx 9. y cos x sin2x 2 9 dx 10. y ex 4 2 e2x dx 11. y s9x 2 1 4 x 2 12. y s2y 2 2 3 y 2 dy 13. y

0 cos6

14. y x s2 1 x 4 dx 15. y arctan sx sx 16. y

0 x 3 sin x dx 17. y coths1yyd y2 dy 18. y e3t se2t 2 1 dt 19. y ys6 1 4y 2 4y2 dy 20. ­y 2x 3 2 3x 2 21. y sin2x cos x lnssin xd dx 22. y sin 2

s5 2 sin

23. y sin 2

scos4 1 4

24. y 0 x 3s4x 2 2 x 4 dx 25. y x 3e 2x dx 26. y x 3 arcsinsx 2d dx

# CHAPTER 7    Techniques of Integration

27. y cos5y dy 28. y ssln xd2 2 9 x ln x 29. y cos21sx 22d x 3 30. y s1 2 e2x 31. y se 2x 2 1 dx 32. y sin 2 arctanssin d d

33. y x 4 sx 10 2 2 dx 34. y sec 2 tan 2

s9 2 tan 2

35. The region under the curve y −sin2x from 0 to is rotated about the x-axis. Find the volume of the resulting solid. 36. Find the volume of the solid obtained when the region under the curve y −arcsin x, x > 0, is rotated about the y-axis. 37. Verify Formula 53 in the Table of Integrals (a) by differen­ tia­tion and (b) by using the substitution t −a 1 bu. 38. Verify Formula 31 (a) by differentiation and (b) by substituting u −a sin . 39–46 Use a computer to evaluate the integral. Compare the answer with the result of using a table of integrals. If the answers are not the same, show that they are equivalent. 39. y sec4x dx 40. y csc5x dx 41. y x 2sx 2 1 4 dx 42. y e xs3e x 1 2d 43. y cos4x dx 44. y x 2s1 2 x 2 dx 45. y tan5x dx 46. y s1 1 s 3 x dx 47. (a) Use the table of integrals to evaluate Fsxd −y f sxd dx, where f sxd − xs1 2 x 2

What is the domain of f and F ?

(b) Use mathematical software to evaluate Fsxd. What is the domain of the function F that the software produces? Is there a discrepancy between this domain and the domain of the function F that you found in part (a)? 48. Machines sometimes need a helping hand from human beings. Try using a computer to evaluate y s1 1 ln xd s1 1 sx ln xd2 dx If it doesn’t return an answer, make a substitution that changes the integral into one that the machine can evaluate. In this project mathematical software is used to investigate indefinite integrals of families of functions. By observing the patterns that occur in the integrals of several members of the fam­ ily, you will first guess, and then prove, a general formula for the integral of any member of the family. 1. (a) Use a computer to evaluate the following integrals. (i) y sx 1 2dsx 1 3d dx (ii) y sx 1 1dsx 1 5d dx (iii) y sx 1 2dsx 2 5d dx (iv) y sx 1 2d2 dx (b) Based on the pattern of your responses in part (a), guess the value of the integral y sx 1 adsx 1 bd dx

if a ± b. What if a −b? (c) Check your guess by using the software to evaluate the integral in part (b). Then prove it using partial fractions. DISCOVERY PROJECT PATTERNS IN INTEGRALS
