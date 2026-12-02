# Appendixes

40. (a) Equation 15a (b) Equation 15b

41. (a) Equation 19a (b) Equation 19b (c) Equation 19c

42–58 Prove the identity. 42. cosS 2 2 xD −sin x 43. sinS 2 1 xD −cos x 44. sins 2 xd −sin x

45. sin cot −cos 46. ssin x 1 cos xd2 −1 1 sin 2x

47. sec y 2 cos y −tan y sin y

48. tan2 2 sin2 −tan2 sin2

49. cot2 1 sec2 −tan2 1 csc2

50. 2 csc 2t −sec t csc t

51. tan 2 − 2 tan 1 2 tan2

52. 1 1 2 sin 1 1 1 1 sin −2 sec2

53. sin x sin 2x 1 cos x cos 2x −cos x

54. sin2x 2 sin2y −sinsx 1 yd sinsx 2 yd

55. sin 1 2 cos −csc 1 cot

56. tan x 1 tan y −sinsx 1 yd cos x cos y

57. sin 3 1 sin −2 sin 2 cos

58. cos 3 −4 cos3 2 3 cos

APPENDIX D Trigonometry A35

80. In triangle ABC, a −100, c −200, and /B −160°. Find b and /A, correct to two decimal places.

81. Find the area of triangle ABC, correct to five decimal places, if | AB| −10 cm | BC| −3 cm /B −107° 82. In triangle ABC, a −4, b −5, and c −7. Find the area of the triangle. 83–88 Graph the function by starting with the graphs in Fig­ ures 18 and 19 and applying the transformations of Section 1.3 where appropriate. 83. y −cosSx 2 3D 84. y −tan 2x

85. y −1 3 tanSx 2 2D 86. y −1 1 sec x 87. y −| sin x| 88. y −2 1 sinSx 1 4D 89. Use the figure to prove the subtraction formula

coss 2 d −cos cos  1 sin sin 

[Hint: Compute c 2 in two ways (using the Law of Cosines and the distance formula) and compare the two expressions.]

0 y

B(cos ∫, sin ∫)

∫ 1 A(cos å, sin å)

1

å c

x

90. Use the formula in Exercise 89 to prove the addition formula for cosine (13b).

91. Use the addition formula for cosine and the identities cosS 2 2 D −sin sinS 2 2 D −cos to prove the subtraction formula (14a) for the sine function. 59–64 If sin x −1 3 and sec y −5 4, where x and y lie between 0 and y2, evaluate the expression. 59. sinsx 1 yd 60. cossx 1 yd

61. cossx 2 yd 62. sinsx 2 yd

63. sin 2y 64. cos 2y

65–72 Find all values of x in the interval f0, 2g that satisfy the equation. 65. 2 cos x 2 1 −0 66. 3 cot2x −1

67. 2 sin2x −1 68. | tan x| −1 69. sin 2x −cos x

70. 2 cos x 1 sin 2x −0

71. sin x −tan x

72. 2 1 cos 2x −3 cos x

73–76 Find all values of x in the interval f0, 2g that satisfy the inequality. 73. sin x < 1 | 2 | 74. 2 cos x 1 1 . 0

75. 21 , tan x , 1 76. sin x . cos x

77. In triangle ABC, /A −50°, /B −68°, and c −230. Use the Law of Sines to find the remaining side lengths and angles, correct to two decimal places.

78. In triangle ABC, a −3.0, b −4.0, and /C −53°. Use the Law of Cosines to find c, correct to two decimal places. 79. In order to find the distance | AB| across a small inlet, a point C was located as in the figure and the following measure­ ments were recorded: /C −103° | AC| −820 m | BC| −910 m Use the Law of Cosines to find the required distance.

A

C

B

A36 APPENDIX E Sigma Notation

Sigma Notation A convenient way of writing sums uses the Greek letter (capital sigma, corresponding to our letter S) and is called sigma notation.

1

o n

i−m ai −am 1 am11 1 am12 1 ∙∙∙1 an21 1 an

With function notation, Definition 1 can be written as

o n

i−m fsid −fsmd 1 fsm 1 1d 1 fsm 1 2d 1 ∙∙∙1 fsn 2 1d 1 fsnd

Thus the symbol n i−m indicates a summation in which the letter i (called the index of summation) takes on consecutive integer values beginning with m and ending with n, that is, m, m 1 1, . . . , n. Other letters can also be used as the index of summation.

EXAMPLE 1 (a) o 4

i−1 i 2 −12 1 22 1 32 1 42 −30

(b) o n

i−3 i −3 1 4 1 5 1 ∙∙∙1 sn 2 1d 1 n

(c) o 5

j−0 2 j −20 1 21 1 22 1 23 1 24 1 25 −63

(d) o n

k−1 1 | k −1 1 1 | 2 1 1 | 3 1 ∙∙∙1 1 n

(e) o 3

i−1 i 2 1 | i 2 1 3 −1 2 1 | 12 1 3 1 2 2 1 | 22 1 3 1 3 2 1 | 32 1 3 −0 1 1 | 7 1 1 | 6 −13 42

(f ) o 4

i−1 2 −2 1 2 1 2 1 2 −8 ■

EXAMPLE 2 Write the sum 23 1 33 1 ∙∙∙1 n 3 in sigma notation. SOLUTION There is no unique way of writing a sum in sigma notation. We could write

23 1 33 1 ∙∙∙1 n 3 −o n

i−2 i 3

or 23 1 33 1 ∙∙∙1 n 3 −o n21

j−1 s j 1 1d3

or 23 1 33 1 ∙∙∙1 n 3 −o n22

k−0 sk 1 2d3 ■

The following theorem gives three simple rules for working with sigma notation. E

This tells us to end with i=n. This tells us to add. This tells us to start with i=m. µ ai n

i m Definition If am, am11, . . . , an are real numbers and m and n are integers such that m < n, then

APPENDIX E Sigma Notation A37

2 Theorem If c is any constant (that is, it does not depend on i ), then

(a) o n

i−m cai −c o n

i−m ai (b) o n

i−m sai 1 bid −o n

i−m ai 1 o n

i−m bi

(c) o n

i−m sai 2 bid −o n

i−m ai 2 o n

i−m bi

PROOF To see why these rules are true, all we have to do is write both sides in expanded form. Rule (a) is just the distributive property of real numbers:

cam 1 cam11 1 ∙ ∙ ∙1 can −csam 1 am11 1 ∙ ∙ ∙1 and

Rule (b) follows from the associative and commutative properties:

sam 1 bmd 1 sam11 1 bm11d 1 ∙ ∙ ∙1 san 1 bnd −sam 1 am11 1 ∙ ∙ ∙1 and 1 sbm 1 bm11 1 ∙ ∙ ∙1 bnd

Rule (c) is proved similarly. ■

EXAMPLE 3 Find o n

i−1 1.

SOLUTION o n

i−1 1 −1 1 1 1 ∙∙∙1 1 −n ■

EXAMPLE 4 Prove the formula for the sum of the first n positive integers:

o n

i−1 i −1 1 2 1 3 1 ∙∙∙1 n −nsn 1 1d 2

SOLUTION This formula can be proved by mathematical induction or by the following method used by the German mathematician Karl Friedrich Gauss (1777–1855) when he was ten years old. Write the sum S twice, once in the usual order and once in reverse order:

S −1 1 | 2 | 1 | 3 | 1 ∙∙∙1 sn 2 1d 1 n S −n 1 sn 2 1d 1 sn 2 2d 1 ∙∙∙1 2 1 1

Adding all columns vertically, we get

2S −sn 1 1d 1 sn 1 1d 1 sn 1 1d 1 ∙∙∙1 sn 1 1d 1 sn 1 1d

On the right side there are n terms, each of which is n 1 1, so

2S −nsn 1 1d or S −nsn 1 1d 2  ■

EXAMPLE 5 Prove the formula for the sum of the squares of the first n positive integers: o n

i−1 i 2 −12 1 22 1 32 1 ∙∙∙1 n 2 −nsn 1 1ds2n 1 1d 6 n terms

Mathematical induction is discussed in Principles of Problem Solving following Chapter 1.

A38 APPENDIX E Sigma Notation

SOLUTION 1 Let S be the desired sum. We start with the telescoping sum (or collapsing sum):

o n

i−1 fs1 1 id3 2 i 3g −s23 2 13d 1 s33 2 23d 1 s43 2 33d 1 ∙∙∙1 fsn 1 1d3 2 n 3g

−sn 1 1d3 2 13 −n 3 1 3n 2 1 3n

On the other hand, using Theorem 2 and Examples 3 and 4, we have

o n

i−1 fs1 1 id3 2 i 3g −o n

i−1 f3i 2 1 3i 1 1g −3 o n

i−1 i 2 1 3 o n

i−1 i 1 o n

i−1 1

−3S 1 3 nsn 1 1d 2 1 n −3S 1 3 | 2n 2 1 5 | 2n

Thus we have n 3 1 3n 2 1 3n −3S 1 3 2n 2 1 5 2n

Solving this equation for S, we obtain

3S −n 3 1 3 2n 2 1 1 2n

or S −2n 3 1 3n 2 1 n 6 −nsn 1 1ds2n 1 1d 6

SOLUTION 2 Let Sn be the given formula.

1. S1 is true because 12 −1s1 1 1ds2 1 1 1d 6 2. Assume that Sk is true; that is,

12 1 22 1 32 1 ∙∙∙1 k 2 −ksk 1 1ds2k 1 1d 6 Then

12 1 22 1 32 1 ∙∙∙1 sk 1 1d2 −s12 1 22 1 32 1 ∙∙∙1 k 2d 1 sk 1 1d2 −ksk 1 1ds2k 1 1d 6 1 sk 1 1d2

−sk 1 1d ks2k 1 1d 1 6sk 1 1d 6 −sk 1 1d 2k 2 1 7k 1 6 6

−sk 1 1dsk 1 2ds2k 1 3d 6

−sk 1 1dfsk 1 1d 1 1gf2sk 1 1d 1 1g 6

So Sk11 is true.

By the Principle of Mathematical Induction, Sn is true for all n. ■ Most terms cancel in pairs.

Principle of Mathematical Induction Let Sn be a statement involving the positive integer n. Suppose that 1. S1 is true. 2. If Sk is true, then Sk11 is true. Then Sn is true for all positive integers n.

APPENDIX E Sigma Notation A39

We list the results of Examples 3, 4, and 5 together with a similar result for cubes (see Exercises 37–40) as Theorem 3. These formulas are needed for finding areas and evaluating integrals in Chapter 5.

3 Theorem Let c be a constant and n a positive integer. Then

(a) o n

i−1 1 −n (b) o n

i−1 c −nc

(c) o n

i−1 i −nsn 1 1d 2 (d) o n

i−1 i 2 −nsn 1 1ds2n 1 1d 6

(e) o n

i−1 i 3 −F nsn 1 1d 2 G 2

EXAMPLE 6 Evaluate o n

i−1 is4i 2 2 3d.

SOLUTION Using Theorems 2 and 3, we have

o n

i−1 is4i 2 2 3d −o n

i−1 s4i 3 2 3id −4 o n

i−1 i 3 2 3 o n

i−1 i −4F nsn 1 1d 2 G 2 2 3 nsn 1 1d 2

−nsn 1 1df2nsn 1 1d 2 3g 2 −nsn 1 1ds2n 2 1 2n 2 3d 2  ■

EXAMPLE 7 Find lim n l ` o n

i−1 3 n FS i nD 2 1 1G. SOLUTION

lim n l ` o n

i−1 3 n FS i nD 2 1 1G −lim n l ` o n i−1F 3 n 3 i 2 1 3 nG −lim n l ` F 3 n 3 o n

i−1 i 2 1 3 n o n

i−1 1G −lim n l ` F 3 n 3 nsn 1 1ds2n 1 1d 6 1 3 n nG −lim n l ` F 1 2 n n S n 1 1 n DS 2n 1 1 n D 1 3G −lim n l ` F 1 2 1S1 1 1 | nDS2 1 1 | nD 1 3G −1 | 2 1 1 2 1 3 −4 |  ■ The type of calculation in Example 7 arises in Chapter 5 when we compute areas.

A40 APPENDIX E Sigma Notation

E Exercises

1–10 Write the sum in expanded form.

1. o 5

i−1 si 2. o 6

i−1 1 i 1 1

3. o 6

i−4 3i 4. o 6

i−4 i 3

5. o 4

k−0 2k 2 1 2k 1 1 6. o 8

k−5 x k

7. o n

i−1 i 10 8. o n13

j−n j 2

9. o n21

j−0 s21d j 10. o n

i−1 f sxid Dxi

11–20 Write the sum in sigma notation. 11. 1 1 2 1 3 1 4 1 ∙∙∙1 10 12. s3 1 s4 1 s5 1 s6 1 s7 13. 1 | 2 1 2 | 3 1 3 | 4 1 4 | 5 1 ∙∙∙1 19 20 14. 3 | 7 1 4 | 8 1 5 | 9 1 6 | 10 1 ∙∙∙1 23 27 15. 2 1 4 1 6 1 8 1 ∙∙∙1 2n 16. 1 1 3 1 5 1 7 1 ∙∙∙1 s2n 2 1d

17. 1 1 2 1 4 1 8 1 16 1 32 18. 1 | 1 1 1 | 4 1 1 | 9 1 1 | 16 1 1 | 25 1 1 36 19. x 1 x 2 1 x 3 1 ∙∙∙1 x n 20. 1 2 x 1 x 2 2 x 3 1 ∙∙∙1 s21dnx n

21–35 Find the value of the sum.

21. o 8

i−4 s3i 2 2d 22. o 6

i−3 isi 1 2d

23. o 6

j−1 3 j11 24. o 8

k−0 cos k

25. o 20

n−1 s21dn 26. o 100

i−1 4

27. o 4

i−0 s2i 1 i 2d 28. o 4

i−22 232i

29. o n

i−1 2i 30. o n

i−1 s2 2 5id

31. o n

i−1 si 2 1 3i 1 4d 32. o n

i−1 s3 1 2id2

33. o n

i−1 si 1 1dsi 1 2d 34. o n

i−1 isi 1 1dsi 1 2d 35. o n

i−1 si 3 2 i 2 2d

36. Find the number n such that o n

i−1 i −78.

37. Prove formula (b) of Theorem 3. 38. Prove formula (e) of Theorem 3 using mathematical induction. 39. Prove formula (e) of Theorem 3 using a method similar to that of Example 5, Solution 1 [start with s1 1 id4 2 i 4g. 40. Prove formula (e) of Theorem 3 using the following method published by Abu Bekr Mohammed ibn Alhusain Alkarchi in about ad 1010. The figure shows a square ABCD in which sides AB and AD have been divided into segments of lengths 1, 2, 3, . . . , n. Thus the side of the square has length nsn 1 1dy2 so the area is fnsn 1 1dy2g2. But the area is also the sum of the areas of the n “gnomons” G1, G2, . . . , Gn shown in the figure. Show that the area of Gi is i 3 and con­ clude that formula (e) is true.

1 2 3 | 4 | 5 . . . A | n | B 1 2 3 4 5 n D

... C

Gn

G™ G£ G¢ G∞ . ..

41. Evaluate each telescoping sum.

(a) o n

i−1 fi 4 2 si 2 1d4g (b) o 100

i−1 s5i 2 5i21d

(c) o 99

i−3 S 1 i 2 1 i 1 1D (d) o n

i−1 sai 2 ai21d

42. Prove the generalized triangle inequality: Zo n

i−1 ai Z < o n i−1| ai| 43–46 Find the limit.

43. lim n l ` o n

i−1 1 n S i nD 2 44. lim n l ` o n

i−1 1 n FS i nD 3 1 1G 45. lim n l ` o n

i−1 2 n FS 2i nD 3 1 5S 2i nDG

APPENDIX F Proofs of Theorems A41

48. Evaluate o n

i−1 3 2i21.

49. Evaluate o n

i−1 s2i 1 2i d.

50. Evaluate o m i−1Fo n

j−1 si 1 jdG. 46. lim n l ` o n

i−1 3 n FS1 1 3i nD 3 2 2S1 1 3i nDG 47. Prove the formula for the sum of a finite geometric series with first term a and common ratio r ± 1:

o n

i−1 ar i21 −a 1 ar 1 ar 2 1 ∙∙∙1 ar n21 −asr n 2 1d r 2 1

Proofs of Theorems

In this appendix we present proofs of several theorems that are stated in the main body of the text. The sections in which they occur are indicated in the margin.

Limit Laws Suppose that c is a constant and the limits lim x l a fsxd −L and lim x l a tsxd −M exist. Then 1. lim x l a f fsxd 1 tsxdg −L 1 M 2. lim x l a f fsxd 2 tsxdg −L 2 M

3. lim | x l a fcfsxdg −cL | 4. lim | x l a f fsxdtsxdg −LM

5. lim x l a fsxd tsxd −L M if M ± 0 Section 2.3

PROOF OF LAW 4 Let « . 0 be given. We want to find  . 0 such that if 0 , |x 2 a| ,  then | fsxdtsxd 2 LM| , « In order to get terms that contain | fsxd 2 L| and |tsxd 2 M|, we add and subtract Ltsxd as follows: | fsxdtsxd 2 LM| −| fsxdtsxd 2 Ltsxd 1 Ltsxd 2 LM| −|f fsxd 2 Lg tsxd 1 Lftsxd 2 Mg| < |f fsxd 2 Lg tsxd| 1 |Lftsxd 2 Mg| (Triangle Inequality) −| fsxd 2 L||tsxd| 1 |L||tsxd 2 M| We want to make each of these terms less than «y2. Since lim x l a tsxd −M, there is a number 1 . 0 such that if 0 , |x 2 a| , 1 then |tsxd 2 M| , « 2(1 1 |L|) Also, there is a number 2 . 0 such that if 0 , |x 2 a| , 2, then |tsxd 2 M| , 1 and therefore |tsxd| −|tsxd 2 M 1 M| < |tsxd 2 M| 1 |M| , 1 1 |M| F

A42 APPENDIX F Proofs of Theorems

Since lim x l a fsxd −L, there is a number 3 . 0 such that if 0 , |x 2 a| , 3 then | fsxd 2 L| , « 2(1 1 |M|) Let  −minh1, 2, 3j. If 0 , |x 2 a| , , then we have 0 , |x 2 a| , 1, 0 , |x 2 a| , 2, and 0 , |x 2 a| , 3, so we can combine the inequalities to obtain | fsxdtsxd 2 LM| < | fsxd 2 L||tsxd| 1 |L||tsxd 2 M| , « 2(1 1 |M|) (1 1 |M|) 1 |L| « 2(1 1 |L|) , « 2 1 « 2 −« This shows that lim x l a f fsxd tsxdg −LM. ■

PROOF OF LAW 3 If we take tsxd −c in Law 4, we get

x l a fcfsxdg −lim | lim | x l a ftsxd fsxdg −lim | x l a tsxd lim | x l a fsxd

−lim | x l a c lim | xl a fsxd

−c lim | xla fsxd | (by Law 8) | ■

PROOF OF LAW 2 Using Law 1 and Law 3 with c −21, we have

lim x l a f fsxd 2 tsxdg −lim x l a f fsxd 1 s21dtsxdg −lim xl a fsxd 1 lim x l a s21dtsxd

−lim | x l a fsxd 1 s21d lim | x l a tsxd −lim | x l a fsxd 2 lim | x l a tsxd  | ■

PROOF OF LAW 5 First let us show that

lim x l a 1 tsxd −1 M

To do this we must show that, given « . 0, there exists  . 0 such that if 0 , |x 2 a| ,  then Z 1 tsxd 2 1 M Z , «

Observe that Z 1 tsxd 2 1 M Z −|M 2 tsxd| |Mtsxd| We know that we can make the numerator small. But we also need to know that the denominator is not small when x is near a. Since lim x l a tsxd −M, there is a number 1 . 0 such that, whenever 0 , |x 2 a| , 1, we have |tsxd 2 M| , |M| 2

and therefore |M| −|M 2 tsxd 1 tsxd| < |M 2 tsxd| 1 |tsxd| , |M| 2 1 |tsxd|

APPENDIX F Proofs of Theorems A43

This shows that if 0 , |x 2 a| , 1 then |tsxd| . |M| 2

and so, for these values of x,

1 |Mtsxd| − 1 |M||tsxd| , 1 |M| 2 |M| − 2 M 2

Also, there exists 2 . 0 such that if 0 , |x 2 a| , 2 then |tsxd 2 M| , M 2 2 « Let  −minh1, 2j. Then, for 0 , |x 2 a| , , we have Z 1 tsxd 2 1 M Z −|M 2 tsxd| |Mtsxd| , 2 M 2 M 2 2 « −«

It follows that lim x l a 1ytsxd −1yM. Finally, using Law 4, we obtain

lim x l a fsxd tsxd −lim x l a Sfsxd 1 tsxdD −lim x l a fsxd lim x l a 1 | tsxd −L 1 | M −L M  ■

2 Theorem If fsxd < tsxd for all x in an open interval that contains a (except possibly at a) and lim x l a fsxd −L and lim x l a tsxd −M

then L < M.

PROOF We use the method of proof by contradiction. Suppose, if possible, that L . M. Law 2 of limits says that

lim x l a ftsxd 2 fsxdg −M 2 L

Therefore, for any « . 0, there exists  . 0 such that if 0 , |x 2 a| ,  then |ftsxd 2 fsxdg 2 sM 2 Ld| , « In particular, taking « −L 2 M (noting that L 2 M . 0 by hypothesis), we have a number  . 0 such that if 0 , |x 2 a| ,  then |ftsxd 2 fsxdg 2 sM 2 Ld| , L 2 M Since b < |b| for any number b, we have if 0 , |x 2 a| ,  then ftsxd 2 fsxdg 2 sM 2 Ld , L 2 M which simplifies to if 0 , |x 2 a| ,  then tsxd , fsxd But this contradicts fsxd < tsxd. Thus the inequality L . M must be false. Therefore L < M. ■

A44 APPENDIX F Proofs of Theorems

3 The Squeeze Theorem If fsxd < tsxd < hsxd for all x in an open interval that contains a (except possibly at a) and x l a fsxd −lim | lim | x l a hsxd −L

then | x l a tsxd −L | lim

PROOF Let « . 0 be given. Since lim x l a fsxd −L, there is a number 1 . 0 such that if 0 , |x 2 a| , 1 then | fsxd 2 L| , « that is, if 0 , |x 2 a| , 1 then L 2 « , fsxd , L 1 « Since lim x l a hsxd −L, there is a number 2 . 0 such that if 0 , |x 2 a| , 2 then |hsxd 2 L| , « that is, if 0 , |x 2 a| , 2 then L 2 « , hsxd , L 1 « Let  −minh1, 2j. If 0 , |x 2 a| , , then 0 , |x 2 a| , 1 and 0 , |x 2 a| , 2, so L 2 « , fsxd < tsxd < hsxd , L 1 « In particular, L 2 « , tsxd , L 1 « and so |tsxd 2 L| , «. Therefore lim x l a tsxd −L. ■

Theorem If f is a one-to-one continuous function defined on an interval sa, bd, then its inverse function f 21 is also continuous. Section 2.5

PROOF First we show that if f is both one-to-one and continuous on sa, bd, then it must be either increasing or decreasing on sa, bd. If it were neither increasing nor decreasing, then there would exist numbers x1, x2, and x3 in sa, bd with x1 , x2 , x3 such that fsx2d does not lie between fsx1d and fsx3d. There are two possibilities: either (1) fsx3d lies between fsx1d and fsx2d or (2) fsx1d lies between fsx2d and fsx3d. (Draw a picture.) In case (1) we apply the Intermediate Value Theorem to the continuous function f to get a number c between x1 and x2 such that fscd −fsx3d. In case (2) the Intermediate Value Theorem gives a number c between x2 and x3 such that fscd −fsx1d. In either case we have contradicted the fact that f is one-to-one. Let us assume, for the sake of definiteness, that f is increasing on sa, bd. We take any number y0 in the domain of f 21 and we let f 21sy0d −x0; that is, x0 is the number in sa, bd such that fsx0d −y0. To show that f 21 is continuous at y0 we take any « . 0 such that the interval sx0 2 «, x0 1 «d is contained in the interval sa, bd. Since f is increasing, it maps the numbers in the interval sx0 2 «, x0 1 «d onto the numbers in the interval s fsx0 2 «d, fsx0 1 «dd and f 21 reverses the correspondence. If we let  denote the smaller of the numbers 1 −y0 2 fsx0 2 «d and 2 −fsx0 1 «d 2 y0, then the interval sy0 2 , y0 1 d is contained in the interval s fsx0 2 «d, fsx0 1 «dd and so is

APPENDIX F Proofs of Theorems A45

mapped into the interval sx0 2 «, x0 1 «d by f 21. (See the arrow diagram in Figure 1.) We have therefore found a number  . 0 such that if |y 2 y0| ,  then | f 21syd 2 f 21sy0d| , « This shows that lim y l y0 f 21syd −f 21sy0d and so f 21 is continuous at any number y0 in its domain.

x y

x¸ y¸

f f –!

b a f(x¸-∑) f(x¸+∑)

x¸-∑ x¸+∑ ∂¡ ∂™ }

{ | { | } | } {

f

 ■

8 Theorem If f is continuous at b and lim x la tsxd −b, then

lim x l a f (tsxd) −fsbd

PROOF Let « . 0 be given. We want to find a number  . 0 such that if 0 , |x 2 a| ,  then | f (tsxd) 2 fsbd| , « Since f is continuous at b, we have

lim y l b fsyd −fsbd

and so there exists 1 . 0 such that if 0 , |y 2 b| , 1 then | fsyd 2 fsbd| , « Since lim x l a tsxd −b, there exists  . 0 such that if 0 , |x 2 a| ,  then |tsxd 2 b| , 1 Combining these two statements, we see that whenever 0 , |x 2 a| ,  we have |tsxd 2 b| , 1, which implies that | f (tsxd) 2 fsbd| , «. Therefore we have proved that limx l a f (tsxd) −fsbd. ■

The proof of the following result was promised when we proved that lim l 0 sin −1.

Theorem If 0 , , y2, then < tan .

PROOF Figure 2 shows a sector of a circle with center O, central angle , and radius 1. Then |AD| −|OA| tan −tan FIGURE 1

Section 3.3

A46 APPENDIX F Proofs of Theorems

We approximate the arc AB by an inscribed polygonal path consisting of n equal line segments and we look at a typical segment PQ. We extend the lines OP and OQ to meet AD in the points R and S. Then we draw RT ||PQ as in Figure 2. Observe that /RTO −/PQO , 90°

and so /RTS . 90°. Therefore we have |PQ| , |RT| , |RS| If we add n such inequalities, we get Ln , |AD| −tan where Ln is the length of the inscribed polygonal path. Thus, by Theorem 2.3.2, we have

lim nl ` Ln < tan

But the arc length is defined in Equation 8.1.1 as the limit of the lengths of inscribed polygonal paths, so

−lim | n l ` Ln < tan  | ■

Theorem If f is a one-to-one differentiable function with inverse function f 21 and f9s f 21sadd ± 0, then the inverse function is differentiable at a and

s f 21d9sad − 1 f9s f 21sadd Section 3.6

PROOF Write the definition of derivative as in Equation 2.7.5:

s f 21d9sad −lim x l a f 21sxd 2 f 21sad x 2 a

If fsbd −a, then f 21sad −b. And if we let y −f 21sxd, then fsyd −x. Since f is dif­ ferentiable, it is continuous, so f 21 is continuous (see Section 2.5). Thus if x l a, then f 21sxd l f 21sad, that is, y l b. Therefore

s f 21d9sad −lim x l a f 21sxd 2 f 21sad x 2 a −lim x l b y 2 b fsyd 2 fsbd

−lim y l b 1 fsyd 2 fsbd y 2 b − 1

lim y l b fsyd 2 fsbd y 2 b
