# 5.5 The Substitution Rule

The Substitution Rule

Because of the Fundamental Theorem, it’s important to be able to find antiderivatives. But our antidifferentiation formulas don’t tell us how to evaluate integrals such as

1 y 2xs1 1 x 2 dx To find this integral we use the problem-solving strategy of introducing something extra. Here the “something extra” is a new variable; we change from the variable x to a new variable u.

■ Substitution: Indefinite Integrals Suppose that we let u be the quantity under the root sign in (1), u −1 1 x 2. Then the differential of u is du −2x dx. Notice that if the dx in the notation for an integral were to be interpreted as a differential, then the differential 2x dx would occur in (1) and so, formally, without justifying our calculation, we could write

2 y 2xs1 1 x 2 dx −y s1 1 x 2 2x dx −y su du

−2 | 3u3y2 1 C −2 | 3s1 1 x 2d3y2 1 C 5.5

PS

Differentials were defined in Sec­tion 3.10. If u −f sxd, then du −f 9sxd dx References

1. Carl Boyer and Uta Merzbach, A History of Mathematics (New York: Wiley, 1987), Chapter 19.

2. Carl Boyer, The History of the Calculus and Its Conceptual Development (New York: Dover, 1959), Chapter V.

3. C. H. Edwards, The Historical Development of the Calculus (New York: Springer- Verlag, 1979), Chapters 8 and 9.

4. Howard Eves, An Introduction to the History of Mathematics, 6th ed. (New York: Saunders, 1990), Chapter 11.

5. C. C. Gillispie, ed., Dictionary of Scientific Biography (New York: Scribner’s, 1974). See the article on Leibniz by Joseph Hofmann in Volume VIII and the article on Newton by I. B. Cohen in Volume X.

6. Victor Katz, A History of Mathematics: An Introduction (New York: HarperCollins, 1993), Chapter 12.

7. Morris Kline, Mathematical Thought from Ancient to Modern Times (New York: Oxford University Press, 1972), Chapter 17.

Source Books

1. John Fauvel and Jeremy Gray, eds., The History of Mathematics: A Reader (London: MacMillan Press, 1987), Chapters 12 and 13.

2. D. E. Smith, ed., A Sourcebook in Mathematics (New York: Dover, 1959), Chapter V.

3. D. J. Struik, ed., A Sourcebook in Mathematics, 1200 –1800 (Princeton, NJ: Princeton University Press, 1969), Chapter V.

But now we can check that we have the correct answer by using the Chain Rule to differentiate the final function of Equation 2:

dx f2 | d | 3s1 1 x 2d3y2 1 Cg −2 3 3 2s1 1 x 2d1y2 2x −2xs1 1 x 2

In general, this method works whenever we have an integral that we can write in the form y fstsxdd t9sxd dx. Observe that if F9−f, then

3 y F9stsxddt9sxd dx −Fstsxdd 1 C because, by the Chain Rule,

d dx fFstsxddg −F9stsxdd t9sxd If we make the “change of variable” or “substitution” u −tsxd, then from Equation 3 we have y F9stsxddt9sxd dx −Fstsxdd 1 C −Fsud 1 C −y F9sud du or, writing F9 −f, we get y fstsxddt9sxd dx −y fsud du Thus we have proved the following rule.

4 The Substitution Rule If u −tsxd is a differentiable function whose range is an interval I and f is continuous on I, then

y fstsxddt9sxd dx −y fsud du

Notice that the Substitution Rule for integration was proved using the Chain Rule for differentiation. Notice also that if u −tsxd, then du −t9sxd dx, so a way to remember the Sub­stitution Rule is to think of dx and du in (4) as differentials. Thus the Substitution Rule says: it is permissible to operate with dx and du after integral signs as if they were differentials.

EXAMPLE 1 Find y x 3 cossx 4 1 2d dx. SOLUTION We make the substitution u −x 4 1 2 because its differential is du −4x 3 dx, which, apart from the constant factor 4, occurs in the integral. Thus, using x 3 dx −1 4 du and the Substitution Rule, we have y x 3 cossx 4 1 2d dx −y cos u 1 4 du −1 4 y cos u du −1 4 sin u 1 C −1 4 sinsx 4 1 2d 1 C Notice that at the final stage we had to return to the original variable x. n Check the answer by differentiating it.

The idea behind the Substitution Rule is to replace a relatively complicated integral by a simpler integral. This is accomplished by changing from the original variable x to a new variable u that is a function of x. Thus in Example 1 we replaced the integral y x 3 cossx 4 1 2d dx by the simpler integral 1 4 y cos u du. The main challenge in using the Substitution Rule is to think of an appropriate substitution. You should try to choose u to be some function in the integrand whose differential also occurs (except for a constant factor). This was the case in Example 1. If that is not pos­sible, try choosing u to be some complicated part of the integrand (perhaps the inner function in a composite function). Finding the right substitution is a bit of an art. It’s not unusual to guess wrong; if your first guess doesn’t work, try another substitution.

EXAMPLE 2 Evaluate y s2x 1 1 dx. SOLUTION 1 Let u −2x 1 1. Then du −2 dx, so dx −1 2 du. Thus the Substitution Rule gives

y s2x 1 1 dx −y su 1 2 du −1 2 y u 1y2 du −1 2 u 3y2 3y2 1 C −1 3u 3y2 1 C

−1 3s2x 1 1d3y2 1 C

SOLUTION 2 Another possible substitution is u −s2x 1 1. Then

du − dx s2x 1 1 so dx −s2x 1 1 du −u du

(Or observe that u 2 −2x 1 1, so 2u du −2 dx.) Therefore

y s2x 1 1 dx −y u u du −y u 2 du −u 3 3 1 C −1 3s2x 1 1d3y2 1 C n

EXAMPLE 3 Find y x s1 2 4x 2 dx. SOLUTION Let u −1 2 4x 2. Then du −28x dx, so x dx −21 8 du and y x s1 2 4x 2 dx −21 8y 1 su du −21 8y u21y2 du −21 | 8(2su ) 1 C −21 | 4s1 2 4x 2 1 C n

The answer to Example 3 could be checked by differentiation, but instead let’s check it with a graph. In Figure 1 we have used a computer to graph both the integrand fsxd −xys1 2 4x 2 and its indefinite integral tsxd −21 4s1 2 4x 2 (we take the case C −0). Notice that tsxd decreases when fsxd is negative, increases when fsxd is positive, and has its minimum value when fsxd −0. So it seems reasonable, from the graphical evi­dence, that t is an antiderivative of f. 1

_1 _1 1 ©= ƒ dx f

FIGURE 1 f sxd − x s1 2 4x 2 tsxd −y f sxd dx −21 4 s1 2 4x 2

EXAMPLE 4 Evaluate y e 5x dx. SOLUTION If we let u −5x, then du −5 dx, so dx −1 5 du. Therefore y e 5x dx −1 | 5 y e u du −1 | 5 e u 1 C −1 | 5 e 5x 1 C n

NOTE With some experience, you might be able to evaluate integrals like those in Examples 1– 4 without going to the trouble of making an explicit substitution. By recognizing the pattern in Equation 3, where the integrand on the left side is the product of the derivative of an outer function and the derivative of the inner function, we could work Example 1 as follows:

y x 3 cossx 4 1 2d dx −y cossx 4 1 2d x 3 dx −1 4 y cossx 4 1 2d s4x 3d dx −1 4 y cossx 4 1 2d d dx sx 4 1 2d dx −1 4 sinsx 4 1 2d 1 C

Similarly, the solution to Example 4 could be written like this:

y e 5x dx −1 | 5 y 5e 5x dx −1 | 5 y d dx se 5xd dx −1 5e 5x 1 C

The following example, however, is more complicated and so an explicit substitution is advisable.

EXAMPLE 5 Find y s1 1 x 2 x 5 dx. SOLUTION An appropriate substitution becomes more apparent if we factor x 5 as x 4 x. Let u −1 1 x 2. Then du −2x dx, so x dx −1 2 du. Also x 2 −u 2 1, so x 4 −su 2 1d2:

y s1 1 x 2 x 5 dx −y s1 1 x 2 x 4 ∙ x dx −y su su 2 1d2 1 2 du −1 2 y su su 2 2 2u 1 1d du −1 2 y su 5y2 2 2u 3y2 1 u 1y2d du −1 | 2(2 | 7u 7y2 2 2 2 | 5 u 5y2 1 2 | 3 u 3y2) 1 C −1 | 7s1 1 x 2d7y2 2 2 | 5s1 1 x 2d5y2 1 1 | 3s1 1 x 2d3y2 1 C  n

EXAMPLE 6 Evaluate y tan x dx. SOLUTION First we write tangent in terms of sine and cosine: y tan x dx −y sin x cos x dx This suggests that we should substitute u −cos x, since then du −2sin x dx and so sin x dx −2du: y tan x dx −y sin x cos x dx −2y 1 u du −2ln |u| 1 C −2ln |cos x| 1 C n

Notice that 2ln|cos x| −lns|cos x| 21d −lns1y|cos x|d −ln|sec x|, so the result of Exam­ple 6 can also be written as

5 y tan x dx −ln|sec x| 1 C

■ Substitution: Deﬁnite Integrals When evaluating a definite integral by substitution, two methods are possible. One method is to evaluate the indefinite integral first and then use the Fundamental Theorem. For instance, using the result of Example 2, we have y 4 0 s2x 1 1 dx −y s2x 1 1 dxg 0 4

−1 3s2x 1 1d3y2g 0 | 4 −1 | 3s9d3y2 2 1 3s1d3y2

−1 3s27 2 1d −26 3 Another method, which is usually preferable, is to change the limits of integration when the variable is changed.

6 The Substitution Rule for Defini e Integrals If t9 is continuous on fa, bg and f is continuous on the range of u −tsxd, then y | a fstsxddt9sxd dx −y | b | tsbd tsad fsud du This rule says that when using a substitution in a definite integral, we must put everything in terms of the new variable u, not only x and dx but also the limits of integration. The new limits of integration are the values of u that correspond to x −a and x −b. PROOF Let F be an antiderivative of f. Then, by (3), Fstsxdd is an antiderivative of fstsxdd t9sxd, so by Part 2 of the Fundamental Theorem, we have y b a fstsxddt9sxd dx −Fstsxddg b a −Fstsbdd 2 Fstsadd

But, applying FTC2 a second time, we also have

y | tsad fsud du −Fsudgtsad | tsbd | tsbd −Fstsbdd 2 Fstsadd ■

EXAMPLE 7 Evaluate y 4 0 s2x 1 1 dx using (6).

SOLUTION Using the substitution from Solution 1 of Example 2, we have u −2x 1 1 and dx −1 2 du. To find the new limits of integration we note that when x −0, u −2s0d 1 1 −1 and when x −4, u −2s4d 1 1 −9

Therefore y | 0 s 2x 1 1 dx −y | 4 | 9 1 1 2 su du

−1 2 2 3u 3y2g1 9

−1 | 3s93y2 2 13y2d −26 | 3  n

Observe that when using (6) we do not return to the variable x after integrating. We simply evaluate the expression in u between the appropriate values of u.

EXAMPLE 8 Evaluate y 2 1 dx s3 2 5xd2 . SOLUTION Let u −3 2 5x. Then du −25 dx, so dx −21 5 du. When x −1, u −22 and when x −2, u −27. Thus

y 2 1 s3 2 5xd2 −2 1 | dx | 5 y 27 22 du u 2 −21 5 F21 uG 27

22 −1 5uG 27

22

−1 5 S2 1 7 1 1 2D −1 14  n

EXAMPLE 9 Evaluate y | 1 ln x | e x dx. SOLUTION We let u −ln x because its differential du −s1yxd dx occurs in the integral. When x −1, u −ln 1 −0; when x −e, u −ln e −1. Thus

y | 1 ln x | e | x dx −y | 0 u du −u 2 | 1 2G 0 1 −1 2  n

■ Symmetry The next theorem uses the Substitution Rule for Definite Integrals (6) to simplify the calculation of integrals of functions that possess symmetry properties.

7 Integrals of Symmetric Functions Suppose f is continuous on f2a, ag. (a) If f is even f fs2xd −fsxdg, then y 2a fsxd dx −2 y | a | 0 fsxd dx. | a

(b) If f is odd f fs2xd −2fsxdg, then y a 2a fsxd dx −0.

PROOF We split the integral in two:

8 y | 2a fsxd dx −y | a | 2a fsxd dx 1 y | 0 | 0 fsxd dx −2y | a | 0 fsxd dx 1 y | 2a | a 0 fsxd dx

In the first integral on the far right side we make the substitution u −2x. Then du −2dx and when x −2a, u −a. Therefore

2y | 0 fsxd dx −2y | 2a | 0 fs2ud s2dud −y | a | a 0 fs2ud du

and so Equation 8 becomes

9 y | 2a fsxd dx −y | a | 0 fs2ud du 1 y | a | a 0 fsxd dx

(a) If f is even, then fs2ud −fsud so Equation 9 gives

y | 2a fsxd dx −y | a | 0 fsud du 1 y | a | 0 fsxd dx −2 y | a | a 0 fsxd dx Another way of writing the integral given in Example 8 is y 2 1 1 s3 2 5xd2 dx

Because the function f sxd −sln xdyx in Example 9 is positive for x . 1, the integral represents the area of the shaded region in Figure 2.

x 0 y 0.5

1 e y=ln x x

FIGURE 2

(b) If f is odd, then fs2ud −2fsud and so Equation 9 gives

y | 2a fsxd dx −2y | a | 0 fsud du 1 y | a | a 0 fsxd dx −0 n

Theorem 7 is illustrated by Figure 3. For the case where f is positive and even, part (a) says that the area under y −fsxd from 2a to a is twice the area from 0 to a because of sym­metry. Recall that an integral yb a fsxd dx can be expressed as the area above the x-axis and below y −fsxd minus the area below the axis and above the curve. So part (b) says the integral is 0 because the areas cancel.

EXAMPLE 10 Because fsxd −x 6 1 1 satisfies fs2xd −fsxd, it is even and so

y | 22 sx 6 1 1d dx −2 y | 2 | 0 sx 6 1 1d dx | 2 −2 f1 | 7 x 7 1 xg 0 | 2 −2(128 | 7 1 2) −284 7  n

EXAMPLE 11 Because fsxd −stan xdys1 1 x 2 1 x 4d satisfies fs2xd −2fsxd, it is odd and so y 1 21 tan x 1 1 x 2 1 x 4 dx −0 n 0 y

_a | a | x (a) ƒ even, j ƒ dx=2 j ƒ dx 0 a _a a

0 x _a a y

(b) ƒ odd, j ƒ dx=0 _a a

FIGURE 3

5.5 Exercises

1–8 Evaluate the integral by making the given substitution. 1. y cos 2x dx, u −2x

2. y xe2x 2 dx, u −2x 2 3. y x 2sx 3 1 1 dx, u −x 3 1 1

4. y sin2 cos d , u −sin 5. y x 3 x4 2 5 dx, u −x4 2 5

6. y 1 x 2 Î1 1 1 x dx, u −1 1 1 x

7. y cos st st dt, u −st

8. y zsz 2 1 dz, u −z 2 1 9–54 Evaluate the indefinite integral. 9. y xs1 2 x 2 dx 10. y s5 2 3xd10 dx

11. y t 3e2t 4 dt 12. y sint s1 1 cost dt 13. y sinsty3d dt 14. y sec2 2 d 15. y dx 4x 1 7 16. y y 2s4 2 y 3d2y3 dy 17. y cos 1 1 sin d 18. y z 2 z 3 1 1 dz 19. y cos3 sin d 20. y e25r dr 21. y e u s1 2 e ud2 du 22. y sins1yxd x 2 dx

23. y a 1 bx 2 s3ax 1 bx 3 dx 24. y t 1 1 3t 2 1 6t 2 5 dt 25. y sln xd2 x dx 26. y sin x sinscos xd dx

27. y sec2 tan3 d 28. y x sx 1 2 dx 29. y Sx 2 1 | x 2DSx 2 1 2 | xD 5 dx

30. y dx ax 1 b sa ± 0d

31. y ers2 1 3erd3y2 dr | 32. y | earcsin x s1 2 x 2 dx

33. y sec2 tan d 34. y sec 2x tan2 x dx

35. y sarctan xd2 x 2 1 1 dx 36. y 1 sx 2 1 1darctan x dx

37. y 5t sins5td dt 38. y sin cos 1 1 sin2 d

39. y cos s1 1 5td dt 40. y cossyxd x 2 dx

41. y scot x csc2x dx | 42. y | 2 t 2 t 1 3 dt

43. y sinh2x cosh x dx | 44. y | dt cos2 ts1 1 tan t 45. y sin 2x 1 1 cos2x dx 46. y sin x 1 1 cos2x dx

47. y cot x dx 48. y cossln td t dt

49. y dx s1 2 x 2 sin21x 50. y x 1 1 x 4 dx

51. y 1 1 x 1 1 x 2 dx 52. y x 2s2 1 x dx 53. y xs2x 1 5d8 dx 54. y x 3sx 2 1 1 dx

55–58 Evaluate the indefinite integral. Illustrate and check that your answer is reasonable by graphing both the function and its antiderivative (take C −0). 55. y xsx 2 2 1d3 dx 56. y tan2 sec2 d 57. y ecos x sin x dx 58. y sin x cos4x dx ; 59–80 Evaluate the definite integral. 59. y 1 0 cossty2d dt 60. y 1 0 s3t 2 1d50 dt

61. y 0 s | 1 | 3 1 1 7x dx 62. y y3 csc2( 1 | 2y3 | 2t) dt

63. y y6 0 sin t cos2t dt 64. y 4

1 s2 1 sx sx dx

65. y 2 1 e1yx x 2 dx 66. y 1 0 e x 1 1 e2x dx

67. y y4 2y4 sx 3 1 x 4 tan xd dx 68. y y2 0 cos x sinssin xd dx

69. y 13 0 dx s 3 s1 1 2xd2 70. y a 0 xsa 2 2 x 2 dx

71. y 0 xsx 2 1 a 2 dx | a | sa . 0d

72. y y3 2y3 x 4 sin x dx

73. y 2 1 xsx 2 1 dx 74. y 4 0 x s1 1 2x dx

75. y e4 e dx xsln x 76. y 2 0 sx 2 1desx21d2 dx

77. y 1 0 e z 1 1 e z 1 z dz 78. y 4 1 1 sx 1 1dsx dx

79. y 1 0 dx (1 1 sx )4 80. y 16 1 x1y2 1 1 x 3y4 dx

81–82 Use a graph to give a rough estimate of the area of the region that lies under the given curve. Then find the exact area. 81. y −s2x 1 1, 0 < x < 1

82. y −2 sin x 2 sin 2x, 0 < x <

83. Evaluate y 2 22 sx 1 3ds4 2 x 2 dx by writing it as a sum of two integrals and interpreting one of those integrals in terms of an area.

84. Evaluate y 1 0 xs1 2 x 4 dx by making a substitution and interpreting the resulting integral in terms of an area. ;

92. Alabama Instruments Company has set up a production line to manufacture a new calculator. The rate of production of these calculators after t weeks is

dx dt −5000S1 2 100 st 1 10d2D calculatorsyweek (Notice that production approaches 5000 per week as time goes on, but the initial production is lower because of the workers’ unfamiliarity with the new techniques.) Find the number of calculators produced from the beginning of the third week to the end of the fourth week. 93. If f is continuous and y 0 f sxd dx −10, find y | 4 | 0 f s2xd dx. | 2

94. If f is continuous and y 0 f sxd dx −4, find y | 9 | 0 xf sx 2d dx. | 3

95. If f is continuous on R, prove that

y | a f s2xd dx −y | b | 2a 2b f sxd dx

For the case where f sxd > 0 and 0 , a , b, draw a dia­gram to interpret this equation geometrically as an equality of areas. 96. If f is continuous on R, prove that

y | a f sx 1 cd dx −y | b | b1c a1c f sxd dx

For the case where f sxd > 0, draw a diagram to interpret this equation geometrically as an equality of areas. 97. If a and b are positive numbers, show that

y | 0 x as1 2 xdb dx −y | 1 | 0 x bs1 2 xda dx | 1 98. If f is continuous on f0, g, use the substitution u − 2 x to show that

y | 0 xf ssin xd dx − | 2 y 0 f ssin xd dx

99. Use Exercise 98 to evaluate the integral

y 0 x sin x 1 1 cos2x dx

100. (a) If f is continuous, prove that

y y2 0 f scos xd dx −y y2 0 f ssin xd dx

(b) Use part (a) to evaluate

y y2 0 cos2x dx and y y2 0 sin2x dx 85. Which of the following areas are equal? Why?

y=2x´

0 x y

1

y=esin x sin 2x

0 x y

π 2 1 y=eœ„x

0 x y

1

86. A model for the basal metabolism rate, in kcalyh, of a young man is Rstd −85 2 0.18 cossty12d, where t is the time in hours measured from 5:00 am. What is the total basal metabolism of this man, y 24 0 Rstd dt, over a 24-hour time period? 87. An oil storage tank ruptures at time t −0 and oil leaks from the tank at a rate of rstd −100e20.01t liters per minute. How much oil leaks out during the first hour? 88. A bacteria population starts with 400 bacteria and grows at a rate of rstd −s450.268de1.12567t bacteria per hour. How many bacteria will there be after three hours? 89. Breathing is cyclic and a full respiratory cycle from the beginning of inhalation to the end of exhalation takes about 5 seconds. The maximum rate of air flow into the lungs is about 0.5 Lys. This explains, in part, why the function f std −1 2 sins2ty5d has often been used to model the rate of air flow into the lungs. Use this model to find the volume of inhaled air in the lungs at time t. 90. The rate of growth of a fish population was modeled by the equation

Gstd − 60,000e20.6t s1 1 5e20.6td2

where t is the number of years since 2000 and G is measured in kilograms per year. If the biomass was 25,000 kg in the year 2000, what is the predicted biomass for the year 2020? 91. Dialysis treatment removes urea and other waste products from a patient’s blood by diverting some of the bloodflow externally through a machine called a dialyzer. The rate at which urea is removed from the blood (in mgymin) is often well described by the equation ustd − r V C0e2rtyV

where r is the rate of flow of blood through the dialyzer (in mLymin), V is the volume of the patient’s blood (in mL), and C0 is the amount of urea in the blood (in mg) at time t −0. Evaluate the integral y 30 0 ustd dt and interpret it.

Determine whether the statement is true or false. If it is true, explain why. If it is false, explain why or give an example that disproves the statement. 1. If f and t are continuous on fa, bg, then

y | a f f sxd 1 tsxdg dx −y | b | a f sxd dx 1 y | b | b a tsxd dx

2. If f and t are continuous on fa, bg, then

y b a f f sxdtsxdg dx −Sy b a f sxd dxDSy b a tsxd dxD 3. If f is continuous on fa, bg, then

y | a 5f sxd dx −5 y | b | b a f sxd dx

4. If f is continuous on fa, bg, then

y | a xf sxd dx −x y | b | b a f sxd dx

5. If f is continuous on fa, bg and f sxd > 0, then

y b a sf sxd dx −Îy b a f sxd dx

6. y | a f sxd dx −y | b | b a f szd dz 7. If f 9 is continuous on f1, 3g, then y 3 1 f 9svd dv −f s3d 2 f s1d. 8. If vstd is the velocity at time t of a particle moving along a line, then y b a vstd dt is the distance traveled during the time period a < t < b. 9. y a f 9sxd [ f sxd]4 dx −1 | b | 5 [ f sxd]5 1 C

10. If f and t are differentiable and f sxd > tsxd for a , x , b, then f 9sxd > t9sxd for a , x , b. 11. If f and t are continuous and f sxd > tsxd for a < x < b, then y | a f sxd dx > y | b | b a tsxd dx 12. y 5 25 sax 2 1 bx 1 cd dx −2 y 5 0 sax 2 1 cd dx 13. All continuous functions have derivatives. 14. All continuous functions have antiderivatives. 15. y 0 e x2 dx −y | 3 | 5 0 e x 2 dx 1 y 3 5 e x2 dx 16. If y 1 0 f sxd dx −0, then f sxd −0 for 0 < x < 1. 17. If f is continuous on fa, bg, then d dxSy b a f sxd dxD −f sxd 18. y 2 0 sx 2 x 3d dx represents the area under the curve y −x 2 x 3 from 0 to 2. 19. y 1 22 1 x 4 dx −23 8 20. If f has a discontinuity at 0, then y 1 21 f sxd dx does not exist. TRUE–FALSE QUIZ 5 REVIEW

CONCEPT CHECK

1. (a) Write an expression for a Riemann sum of a function f. Explain the meaning of the notation that you use. (b) If f sxd > 0, what is the geometric interpretation of a Riemann sum? Illustrate with a diagram. (c) If f sxd takes on both positive and negative values, what is the geometric interpretation of a Riemann sum? Illustrate with a diagram.

2. (a) Write the definition of the definite integral of a continuous function from a to b. (b) What is the geometric interpretation of y b a f sxd dx if f sxd > 0? (c) What is the geometric interpretation of y b a f sxd dx if f sxd takes on both positive and negative values? Illustrate with a diagram.

3. State the Midpoint Rule.

4. State both parts of the Fundamental Theorem of Calculus. 5. (a) State the Net Change Theorem. (b) If rstd is the rate at which water flows into a reservoir, what does y | t1 rstd dt represent? | t2 6. Suppose a particle moves back and forth along a straight line with velocity vstd, measured in meters per second, and accelera­tion astd. (a) What is the meaning of y 120 60 vstd dt ? (b) What is the meaning of y 120 60 | vstd| dt ? (c) What is the meaning of y 120 60 astd dt ? 7. (a) Explain the meaning of the indefinite integral y f sxd dx. (b) What is the connection between the definite integral y b a f sxd dx and the indefinite integral y f sxd dx ? 8. Explain exactly what is meant by the statement that “differen­ tiation and integration are inverse processes.” 9. State the Substitution Rule. In practice, how do you use it? Answers to the Concept Check are available at StewartCalculus.com.

1. Use the given graph of f to find the Riemann sum with six subintervals. Take the sample points to be (a) left endpoints and (b) midpoints. In each case draw a diagram and explain what the Riemann sum represents.

2 x y

2

0 6 y=ƒ

2. (a) Evaluate the Riemann sum for f sxd −x 2 2 x 0 < x < 2 with four subintervals, taking the sample points to be right endpoints. Explain, with the aid of a diagram, what the Riemann sum represents. (b) Use the definition of a definite integral (with right end­points) to calculate the value of the integral

y | 0 sx 2 2 xd dx | 2 (c) Use the Fundamental Theorem to check your answer to part (b). (d) Draw a diagram to explain the geometric meaning of the integral in part (b).

3. Evaluate y | 0 (x 1 s1 2 x 2 ) dx | 1 by interpreting it in terms of areas.

4. Express

lim n l ` o n

i−1 sin xi Dx

as a definite integral on the interval f0, g and then evaluate the integral.

5. If y | 0 f sxd dx −10 and y | 6 | 0 f sxd dx −7, find y | 4 | 4 f sxd dx. | 6 6. (a) Write y 5 1 sx 1 2x 5d dx as a limit of Riemann sums, taking the sample points to be right endpoints. Use a computer algebra system to evaluate the sum and to compute the limit. (b) Use the Fundamental Theorem to check your answer to part (a). 7. The figure shows the graphs of f, f 9, and y x 0 f std dt. Identify each graph, and explain your choices.

y

x a b c

8. Evaluate: (a) y 1 0 d dx searctan xd dx (b) d dx y 1 0 earctan x dx

(c) d dx y x 0 earctan t dt

9. The graph of f consists of the three line segments shown. If tsxd −y x 0 f std dt, find ts4d and t9s4d. y

0 | 2 | t 1 f

10. If f is the function in Exercise 9, find t0s4d. 11–42 Evaluate the integral, if it exists. 11. y 0 21 sx 2 1 5xd dx 12. y T 0 sx 4 2 8x 1 7d dx

13. y 1 0 s1 2 x 9d dx 14. y 1 0 s1 2 xd9 dx

15. y 9 1 su 2 2u2 u du 16. y 0 (s | 1 | 4 u 1 1) | 2 du

17. y 1 0 ysy2 1 1d5 dy 18. y 2 0 y 2s1 1 y 3 dy

19. y 5 1 dt st 2 4d2 20. y 1 0 sins3td dt

21. y 1 0 v2 cossv3d dv 22. y 1 21 sin x 1 1 x 2 dx 23. y y4 2y4 t 4 tan t 2 1 cos t dt 24. y 21 22 z 2 1 1 z dz

25. y x x 2 1 1 dx 26. y dx x 2 1 1 EXERCISES

27. y x 1 2 sx 2 1 4x dx 28. y csc2 x 1 1 cot x dx 29. y sin t cos t dt 30. y sin x cosscos xd dx 31. y esx sx dx 32. y sinsln xd x dx

33. y tan x lnscos xd dx 34. y x s1 2 x 4 dx 35. y x 3 1 1 x 4 dx 36. y sinhs1 1 4xd dx 37. y sec tan 1 1 sec d 38. y y4 0 s1 1 tan td3 sec2t dt

39. y xs1 2 xd2y3 dx | 40. y | x x 2 3 dx 41. y 3 0 | x 2 2 4| dx 42. y 4 0 | sx 2 1 | dx

43–44 Evaluate the indefinite integral. Illustrate and check that your answer is reasonable by graphing both the function and its antiderivative (take C −0). 43. y cos x s1 1 sin x dx 44. y x 3 sx 2 1 1 dx

45. Use a graph to give a rough estimate of the area of the region that lies under the curve y −xsx , 0 < x < 4. Then find the exact area. 46. Graph the function f sxd −cos2x sin x and use the graph to guess the value of the integral y 2 0 f sxd dx. Then evaluate the integral to confirm your guess. 47. Find the area under the graph of y −x 2 1 5 and above the x-axis, between x −0 and x −4. 48. Find the area under the graph of y − sin x and above the x-axis, between x −0 and x −y2. 49–50 The regions A, B, and C bounded by the graph of f and the x-axis have areas 3, 2, and 1, respectively. Evaluate the integral. y

x A f

B C

0 1

49. (a) y 5 1 f sxd dx (b)- y 5 1 | f sxd| dx 50. (a) y 4 1 f sxd dx 1 y 5 3 f sxd dx (b)- ;

;

;

y | 1 2f sxd dx 1 y | 3 | 5 3 6f sxd dx 51–56 Find the derivative of the function.

51. Fsxd −y x 0 t 2 1 1 t 3 dt 52. Fsxd −y 1 x st 1 sin t dt

53. tsxd −y x 4 0 cosst 2d dt 54. tsxd −y sin x 1 1 2 t 2 1 1 t 4 dt

55. y −y | sx e t | x t dt 56. y −y 3x11 2x sinst 4d dt

57–58 Use Property 8 of integrals to estimate the value of the integral. 57. y 3 1 sx 2 1 3 dx 58. y 4 2 1 x 3 1 2 dx

59–62 Use the properties of integrals to verify the inequality. 59. y 1 0 x 2 cos x dx < 1 3 60. y y2 y4 sin x x dx < s2 2

61. y 1 0 e x cos x dx < e 2 1 62. y 1 0 x sin21x dx < y4

63. Use the Midpoint Rule with n −6 to approximate y 3 0 sinsx 3d dx. Round to four decimal places.

64. A particle moves along a line with velocity function vstd −t 2 2 t, where v is measured in meters per second. Find (a) the displacement and (b) the distance traveled by the particle during the time interval f0, 5g.

65. Let rstd be the rate at which the world’s oil is consumed, where t is measured in years starting at t −0 on January 1, 2000, and rstd is measured in barrels per year. What does y | 15 rstd dt represent? | 20

66. A radar gun was used to record the speed of a runner at the times given in the table. Use the Midpoint Rule to estimate the distance the runner covered during those 5 seconds.

t (s) | v smysd | t (s) | v smysd

0 | 0 | 3.0 | 10.51 0.5 | 4.67 | 3.5 | 10.67 1.0 | 7.34 | 4.0 | 10.76 1.5 | 8.86 | 4.5 | 10.81 2.0 | 9.73 | 5.0 | 10.81 2.5 10.22

67. A population of honeybees increased at a rate of rstd bees per week, where the graph of r is as shown. Use the

71. Estimate the value of the number c such that the area under the curve y −sinh cx between x −0 and x −1 is equal to 1. 72. Suppose that the temperature in a long, thin rod placed along the x-axis is initially Cys2ad if | x| < a and 0 if | x| . a. It can be shown that if the heat diffusivity of the rod is k, then the temperature of the rod at the point x at time t is

Tsx, td − C as4kt y | 0 e 2sx2ud2ys4ktd du | a To find the temperature distribution that results from an initial hot spot concentrated at the origin, we need to compute lim a l 0 Tsx, td. Use l’Hospital’s Rule to find this limit. 73. If f is a continuous function such that

y x 1 f std dt −sx 2 1de 2x 1 y x 1 e 2t f std dt

for all x, find an explicit formula for f sxd. 74. Suppose h is a function such that hs1d −22, h9s1d −2, h0s1d −3, hs2d −6, h9s2d −5, h0s2d −13, and h0 is continuous everywhere. Evaluate y 2 1 h0sud du. 75. If f 9 is continuous on fa, bg, show that

2 y b a f sxd f 9sxd dx −f f sbdg 2 2 f f sadg 2

76. Find

lim h l 0 1 h y 21h 2 s1 1 t 3 dt

77. If f is continuous on f0, 1g, prove that

y | 0 f sxd dx −y | 1 | 1 0 f s1 2 xd dx

78. Evaluate

lim n l ` 1 n FS 1 nD 9 1S 2 nD 9 1S 3 nD 9 1 ∙∙∙1S n nD 9G ; Midpoint Rule with six subintervals to estimate the increase in the bee population during the first 24 weeks.

r

0 4 | 8 | 12 | 16 | 20 | 24 | t (weeks) 4000 8000 12000

68. Let f sxd −H 2x 2 1 2s1 2 x 2 if 23 < x < 0 if 0 < x < 1

Evaluate y 1 23 f sxd dx by interpreting the integral as a difference of areas. 69. If f is continuous and y 2 0 f sxd dx −6, evaluate y y2 0 f s2 sin d cos d

70. The Fresnel function Ssxd −y 0 sin(1 | x | 2t 2) dt was introduced

in Section 5.3. Fresnel also used the function

Csxd −y | 0 cos(1 | x | 2t 2) dt in his theory of the diffraction of light waves. (a) On what intervals is C increasing? (b) On what intervals is C concave upward? (c) Use a graph to solve the following equation correct to two decimal places:

y | 0 cos(1 | x | 2t 2) dt −0.7 (d) Plot the graphs of C and S on the same screen. How are these graphs related? ;

;

Before you look at the solution of the following example, cover it up and first try to solve the problem yourself.

EXAMPLE Evaluate lim x l3 S x x 2 3 y | 3 sin t | x t dtD. SOLUTION Let’s start by having a preliminary look at the ingredients of the function. What happens to the first factor, xysx 2 3d, when x approaches 3? The numerator approaches 3 and the denominator approaches 0, so we have x x 2 3 l ` as x l 31 and x x 2 3 l 2` as x l 32 The second factor approaches y 3 3 ssin tdyt dt, which is 0. It’s not clear what happens to the function as a whole. (One factor is becoming large while the other is becoming small.) So how do we proceed? One of the principles of problem solving is recognizing something familiar. Is there a part of the function that reminds us of something we’ve seen before? Well, the integral

y | 3 sin t | x t dt

has x as its upper limit of integration and that type of integral occurs in Part 1 of the Fundamental Theorem of Calculus: d dx y x a fstd dt −fsxd

This suggests that differentiation might be involved. Once we start thinking about differentiation, the denominator sx 2 3d reminds us of something else that should be familiar: one of the forms of the definition of the derivative in Chapter 2 is

F9sad −lim x l a Fsxd 2 Fsad x 2 a and with a −3 this becomes

F9s3d −lim x l 3 Fsxd 2 Fs3d x 2 3 So what is the function F in our situation? Notice that if we define

Fsxd −y | 3 sin t | x t dt

then Fs3d −0. What about the factor x in the numerator? That’s just a red herring, so let’s factor it out and put together the calculation:

lim x l3 S x x 2 3 y | 3 sin t | x t dtD −lim x l3 x lim x l3 y | 3 sin t | x t dt

x 2 3 −3 lim x l3 Fsxd 2 Fs3d x 2 3 −3F9s3d −3 sin 3 3 −sin 3 | (FTC1) | n PS Review the Principles of Problem Solving following Chapter 1.

Another approach is to use l’Hospital’s Rule. Problems Plus

1. If x sin x −y x2 0 f std dt, where f is a continuous function, find f s4d. 2. Suppose f is continuous, f s0d −0, f s1d −1, f 9sxd . 0, and y 0 f sxd dx −1 | 1 | 3. Find the value of the integral y | 0 f 21syd dy. | 1 3. If y 4 0 esx22d4 dx −k, find the value of y 4 0 xesx22d4 dx. 4. (a) Graph several members of the family of functions f sxd −s2cx 2 x 2dyc 3 for c . 0 and look at the regions enclosed by these curves and the x-axis. Make a conjecture about how the areas of these regions are related. (b) Prove your conjecture in part (a). (c) Take another look at the graphs in part (a) and use them to sketch the curve traced out by the vertices (highest points) of the family of functions. Can you guess what kind of curve this is? (d) Find an equation of the curve you sketched in part (c).

5. If f sxd −y tsxd 0 1 s1 1 t 3 dt, where tsxd −y cos x 0 f1 1 sinst 2dg dt, find f 9sy2d.

6. If f sxd −y x 0 x 2 sinst 2d dt, find f 9sxd. 7. Evaluate lim x l 0 s1yxd y x 0 s1 2 tan 2td1yt dt. [Assume that the integrand is defined and continuous at t −0; see Exercise 5.3.82.] 8. The figure shows two regions in the first quadrant: Astd is the area under the curve y −sinsx 2d from 0 to t, and Bstd is the area of the triangle with vertices O, P, and st, 0d. Find lim t l 01 fAstdyBstdg.

O y

x t y=sin{≈}

A(t) P{t, sin(t@)}

O y

x t B(t) P{t, sin(t@)}

9. Find the interval fa, bg for which the value of the integral y b a s2 1 x 2 x 2d dx is a maximum.

10. Use an integral to estimate the sum o 10,000

i−1 si .

11. (a) Evaluate y n 0 v xb dx, where n is a positive integer. (b) Evaluate y b a v xb dx, where a and b are real numbers with 0 < a , b. 12. Find d 2 | dx 2 y | x 0 Sy sin t 1 s1 1 u4 duDdt. 13. Suppose the coefficients of the cubic polynomial Psxd −a 1 bx 1 cx 2 1 dx 3 satisfy the equation a 1 b | 2 1 c | 3 1 d 4 −0 Show that the equation Psxd −0 has a solution between 0 and 1. Can you generalize this result for an nth-degree polynomial? 14. A circular disk of radius r is used in an evaporator and is rotated in a vertical plane. If it is to be partially submerged in the liquid so as to maximize the exposed wetted area of the disk, show that the center of the disk should be positioned at a height rys1 1 2 above the surface of the liquid. Problems

;

15. Prove that if f is continuous, then y 0 f sudsx 2 ud du −y | x | x 0 Sy u 0 f std dtD du. 16. The figure shows a parabolic segment, that is, a portion of a parabola cut off by a chord AB. It also shows a point C on the parabola with the property that the tangent line at C is parallel to the chord AB. Archimedes proved that the area of the parabolic segment is 4 3 times the area of the inscribed triangle ABC. Verify Archimedes’ result for the parabola y −4 2 x 2 and the line y −x 1 2.

A C

B

17. Given the point sa,bd in the first quadrant, find the downward-opening parabola that passes through the point sa,bd and the origin such that the area under the parabola is a minimum. 18. The figure shows a region consisting of all points inside a square that are closer to the center than to the sides of the square. Find the area of the region.

2 2 2

2

19. Evaluate

lim n l ` S 1 sn sn 1 1 1 1 sn sn 1 2 1 ∙∙∙1 1 sn sn 1 n D 20. For any number c, we let fcsxd be the smaller of the two numbers sx 2 cd2 and sx 2 c 2 2d2. Then we define tscd −y 1 0 fcsxd dx. Find the maximum and minimum values of tscd if 22 < c < 2.
