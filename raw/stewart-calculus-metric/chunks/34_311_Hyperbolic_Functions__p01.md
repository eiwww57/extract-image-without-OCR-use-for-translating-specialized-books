# 3.11 Hyperbolic Functions

Hyperbolic Functions ■ Hyperbolic Functions and Their Derivatives Certain combinations of the exponential functions e x and e2x arise so frequently in mathe­ matics and its applications that they deserve to be given special names. In many ways they are analogous to the trigonometric functions, and they have the same relationship to the hyperbola that the trigonometric functions have to the circle. For this reason they are collectively called hyperbolic functions and individually called hyperbolic sine, hyperbolic cosine, and so on.

sinh x −e x 2 e2x 2 csch x − 1 sinh x cosh x −e x 1 e2x 2 sech x − 1 cosh x

tanh x −sinh x cosh x coth x −cosh x sinh x 3.11  Show that the quadratic function that satisfies conditions (i), (ii), and (iii) is Psxd −f sad 1 f 9sadsx 2 ad 1 1 2 f 99sadsx 2 ad2

4. Find the quadratic approximation to f sxd −sx 1 3 near a −1. Graph f, the quadratic approximation, and the linear approximation from Example 3.10.2 on a common screen. What do you conclude? 5. Instead of being satisfied with a linear or quadratic approximation to f sxd near x −a, let’s try to find better approximations with higher-degree polynomials. We look for an nth-degree polynomial Tnsxd −c0 1 c1sx 2 ad 1 c2sx 2 ad2 1 c3sx 2 ad3 1 ∙∙∙1 cnsx 2 adn such that Tn and its first n derivatives have the same values at x −a as f and its first n derivatives. By differentiating repeatedly and setting x −a, show that these conditions are satisfied if c0 −f sad, c1 −f 9sad, c2 −1 2 f 99sad, and in general ck − f skdsad k!

 where k! −1 ? 2 ? 3 ? 4 ? ∙∙∙? k. The resulting polynomial

Tnsxd −f sad 1 f 9sadsx 2 ad 1 f99sad 2! sx 2 ad2 1 ∙∙∙1 f sndsad n! sx 2 adn

 is called the nth-degree Taylor polynomial of f centered at a. (We will study Taylor polynomials in more detail in Chapter 11.) 6. Find the 8th-degree Taylor polynomial centered at a −0 for the function f sxd −cos x. Graph f together with the Taylor polynomials T2, T4, T6, T8 in the viewing rectangle f25, 5g by f21.4, 1.4g and comment on how well they approximate f.

Definition of the Hyperbolic Functions

The graphs of hyperbolic sine and hyperbolic cosine can be sketched using graphical addition as in Figures 1 and 2.

y

0 x

y=_1 y=1 1 2 y= ´

y=_ e–® 1 2 y=sinh x

0 y

x y= e–® 1 2 1 2 y= ´ y=cosh x

1

0 y

x

FIGURE 1 y −sinh x −1 | 2e x 2 1 | 2e2x FIGURE 2 y −cosh x −1 | 2e x 1 1 | 2e2x FIGURE 3 y −tanh x

Note that sinh has domain R and range R, whereas cosh has domain R and range f1, `d. The graph of tanh is shown in Figure 3. It has horizontal asymptotes y −61. (See Exercise 27.) Some of the mathematical uses of hyperbolic functions will be seen in Chapter 7. Applications to science and engineering occur whenever an entity such as light, velocity, electricity, or radioactivity is gradually absorbed or extinguished because the decay can be represented by hyperbolic functions. The most famous application is the use of hyperbolic cosine to describe the shape of a hanging wire. It can be proved that if a heavy flexible cable (such as an overhead power line) is suspended between two points at the same height, then it takes the shape of a curve with equation y −c 1 a coshsxyad called a catenary (see Figure 4). (The Latin word catena means “chain.”) Another application of hyperbolic functions occurs in the description of ocean waves: the velocity of a water wave with length L moving across a body of water with depth d is modeled by the function v −Î tL 2 tanhS 2d L D where t is the acceleration due to gravity (see Figure 5 and Exercise 57). The hyperbolic functions satisfy a number of identities that are similar to well-known trigonometric identities. We list some of them here and leave most of the proofs to the exercises.

Hyperbolic Identities sinhs2xd −2sinh x coshs2xd −cosh x cosh2x 2 sinh2x −1 1 2 tanh2x −sech2x sinhsx 1 yd −sinh x cosh y 1 cosh x sinh y coshsx 1 yd −cosh x cosh y 1 sinh x sinh y y

0 x

FIGURE 4 A catenary y −c 1 a coshsxyad

d L

FIGURE 5 Idealized water wave

EXAMPLE 1 Prove (a) cosh2x 2 sinh2x −1 and (b) 1 2 tanh2x −sech2x. SOLUTION (a) cosh2x 2 sinh2x −S e x 1 e2x 2 D 2 2S e x 2 e2x 2 D 2

−e 2x 1 2 1 e22x 4 2 e 2x 2 2 1 e22x 4 −4 4 −1 (b) We start with the identity proved in part (a):

cosh2x 2 sinh2x −1

If we divide both sides by cosh2x, we get

1 2 sinh2x cosh2x − 1 cosh2x

or | 1 2 tanh2x −sech2x  | ■

The identity proved in Example 1(a) gives a clue to the reason for the name “hyperbolic” functions: If t is any real number, then the point Pscos t, sin td lies on the unit circle x 2 1 y 2 −1 because cos2t 1 sin2t −1. In fact, t can be interpreted as the radian measure of /POQ in Figure 6. For this reason the trigonometric functions are sometimes called circular functions. Likewise, if t is any real number, then the point Pscosh t, sinh td lies on the right branch of the hyperbola x 2 2 y 2 −1 because cosh2t 2 sinh2t −1 and cosh t > 1. This time, t does not represent the measure of an angle. However, it turns out that t represents twice the area of the shaded hyperbolic sector in Figure 7, just as in the trigonometric case t represents twice the area of the shaded circular sector in Figure 6. The derivatives of the hyperbolic functions are easily computed. For example,

d dx ssinh xd −d dx S e x 2 e2x 2 D −e x 1 e2x 2 −cosh x

We list the differentiation formulas for the hyperbolic functions as Table 1. The remaining proofs are left as exercises. Note the analogy with the differentiation formulas for trigonometric functions, but note that the signs are different in some cases.

1 Derivatives of Hyperbolic Functions d dx ssinh xd −cosh x d dx scsch xd −2csch x coth x

d dx scosh xd −sinh x d dx ssech xd −2sech x tanh x

d dx stanh xd −sech2x d dx scoth xd −2csch2x O y

x P(cos t, sin t)

≈+¥=1 Q

FIGURE 6

FIGURE 7 0 y

x

≈-¥=1 P(cosh t, sinh t) The Gateway Arch in St. Louis was designed using a hyperbolic cosine function (see Exercise 56). Stockbyte/Stockbyte/Getty Images

Any of these differentiation rules can be combined with the Chain Rule, as in the next example.

EXAMPLE 2 If y −cosh sx , find dyydx . SOLUTION Using (1) and the Chain Rule, we have

dy dx −d dx (cosh sx ) −sinh sx d dx sx −sinh sx 2sx  ■

■ Inverse Hyperbolic Functions and Their Derivatives You can see from Figures 1 and 3 that sinh and tanh are one-to-one functions and so they have inverse functions denoted by sinh21 and tanh21. Figure 2 shows that cosh is not oneto-one, but if we restrict the domain to the interval f0, `d, then the function y −cosh x is one-to-one and attains all the values in its range f1, `d. The inverse hyperbolic cosine function is defined as the inverse of this restricted function.

2 y −sinh21x &? sinh y −x y −cosh21x &? | cosh y −x | and | y > 0 y −tanh21x &? tanh y −x

The remaining inverse hyperbolic functions are defined similarly (see Exercise 32). We sketch the graphs of sinh21, cosh21, and tanh21 in Figures 8, 9, and 10 by referring to Figures 1, 2, and 3.

0 y

x 0 y

x 1 0 y

_1 | 1 | x

FIGURE 8 y −sinh21x domain −R range −R FIGURE 9 y −cosh21x domain −f1, `d range −f0, `d FIGURE 10 y −tanh21x domain −s21, 1d range −R

Since the hyperbolic functions are defined in terms of exponential functions, it’s not surprising to learn that the inverse hyperbolic functions can be expressed in terms of logarithms. In particular, we have:

3 sinh21x −ln(x 1 sx 2 1 1) x [ R

4 cosh21x −ln(x 1 sx 2 2 1) x > 1

5 tanh21x −1 2 lnS 1 1 x 1 2 xD 21 , x , 1 Formula 3 is proved in Example 3. The proofs of Formulas 4 and 5 are requested in Exercises 30 and 31.

EXAMPLE 3 Show that sinh21x −ln(x 1 sx 2 1 1). SOLUTION Let y −sinh21x. Then x −sinh y −e y 2 e2y 2

so e y 2 2x 2 e2y −0

or, multiplying by e y, e 2y 2 2xe y 2 1 −0

This is really a quadratic equation in e y: se yd2 2 2xse yd 2 1 −0

Solving by the quadratic formula, we get

e y −2x 6 s4x 2 1 4 2 −x 6 sx 2 1 1

Note that e y . 0, but x 2 sx 2 1 1 , 0 (because x , sx 2 1 1 ). Thus the minus sign is inadmissible and we have e y −x 1 sx 2 1 1

Therefore y −lnse yd −ln(x 1 sx 2 1 1)

This shows that sinh21x −ln(x 1 sx 2 1 1) (See Exercise 29 for another method.) ■

6 Derivatives of Inverse Hyperbolic Functions d dx ssinh21xd − 1 s1 1 x 2 d dx scsch21xd −2 1 |x| sx 2 1 1 d dx scosh21xd − 1 sx 2 2 1 d dx ssech21xd −2 1 x s1 2 x 2 d dx stanh21xd − 1 1 2 x 2 d dx scoth21xd − 1 1 2 x 2

The inverse hyperbolic functions are all differentiable because the hyperbolic functions are differentiable (see Appendix F ). The formulas in Table 6 can be proved either by the method for inverse functions or by differentiating Formulas 3, 4, and 5.

EXAMPLE 4 Prove that d dx ssinh21xd − 1 s1 1 x 2 . SOLUTION 1 Let y −sinh21x. Then sinh y −x. If we differentiate this equation implicitly with respect to x, we get

cosh y dy dx −1 Notice that the formulas for the derivatives of tanh21x and coth21x appear to be identical. But the domains of these functions have no numbers in common: tanh21x is defined for | x| , 1, whereas coth21x is defined for | x| . 1.

Since cosh2y 2 sinh2y −1 and cosh y > 0, we have cosh y −s1 1 sinh2y , so dy dx − 1 cosh y − 1 s1 1 sinh2y − 1 s1 1 x 2

SOLUTION 2 From Equation 3 (proved in Example 3), we have

d dx ssinh21xd −d dx ln(x 1 sx 2 1 1)

− 1 x 1 sx 2 1 1 d dx (x 1 sx 2 1 1)

− 1 x 1 sx 2 1 1 S1 1 x sx 2 1 1D − sx 2 1 1 1 x (x 1 sx 2 1 1 )sx 2 1 1

− 1 sx 2 1 1  ■

EXAMPLE 5 Find d dx ftanh21ssin xdg.

SOLUTION Using Table 6 and the Chain Rule, we have

d dx ftanh21ssin xdg − 1 1 2 ssin xd2 d dx ssin xd

− 1 1 2 sin2x cos x −cos x cos2x −sec x ■

3.11 Exercises

1–6 Find the numerical value of each expression. 1. (a) sinh 0 (b) cosh 0

2. (a) tanh 0 (b) tanh 1 3. (a) coshsln 5d (b) cosh 5

4. (a) sinh 4 (b) sinhsln 4d 5. (a) sech 0 (b) cosh21 1

6. (a) sinh 1 (b) sinh21 1

7. Write 8 sinh x 1 5 cosh x in terms of e x and e2x. 8. Write 2e 2x 1 3e22x in terms of sinh 2x and cosh 2x. 9. Write sinhsln xd as a rational function of x. 10. Write coshs4 ln xd as a rational function of x . 11–23 Prove the identity. 11. sinhs2xd −2sinh x (This shows that sinh is an odd function.) 12. coshs2xd −cosh x (This shows that cosh is an even function.) 13. cosh x 1 sinh x −e x 14. cosh x 2 sinh x −e2x 15. sinhsx 1 yd −sinh x cosh y 1 cosh x sinh y 16. coshsx 1 yd −cosh x cosh y 1 sinh x sinh y

33. Prove the formula given in Table 6 for the derivative of each of the following functions. (a) cosh21 (b) tanh21 (c) coth21

34. Prove the formula given in Table 6 for the derivative of each of the following functions. (a) sech21 (b) csch21

35–53 Find the derivative. Simplify where possible. 35. f sxd −cosh 3x 36. f sxd −e x cosh x

37. hsxd −sinhsx 2d 38. tsxd −sinh2x

39. Gstd −sinhsln td 40. Fstd −lnssinh td

41. f sxd −tanhsx 42. Hsvd −e tanh 2v

43. y −sech x tanh x 44. y −sechstanh xd

45. tstd −t cothst 2 1 1 46. f std −1 1 sinh t 1 2 sinh t

47. f sxd −sinh21s22xd 48. tsxd −tanh21sx 3d

49. y −cosh21ssec d, 0 ⩽ , y2

50. y −sech21ssin d, 0 , , y2

51. Gsud −cosh21s1 1 u 2 , u . 0

52. y −x tanh21x 1 lns1 2 x 2

53. y −x sinh21sxy3d 2 s9 1 x 2

54. Show that d dxÎ 4 1 1 tanh x 1 2 tanh x −1 2exy2.

55. Show that d dx arctanstanh xd −sech 2x.

56. The Gateway Arch The Gateway Arch in St. Louis was designed by Eero Saarinen and was constructed using the equation

y −211.49 2 20.96 cosh 0.03291765x

for the central curve of the arch, where x and y are measured in meters and | x| < 91.20. (a) Graph the central curve. (b) What is the height of the arch at its center? (c) At what points is the height 100 m? (d) What is the slope of the arch at the points in part (c)? ; 17. coth2x 2 1 −csch2x

18. tanhsx 1 yd − tanh x 1 tanh y 1 1 tanh x tanh y

19. sinh 2x −2 sinh x cosh x

20. cosh 2x −cosh2x 1 sinh2x 21. tanhsln xd −x 2 2 1 x 2 1 1

22. 1 1 tanh x 1 2 tanh x −e 2x 23. scosh x 1 sinh xdn −cosh nx 1 sinh nx (n any real number)

24. If tanh x −12 13, find the values of the other hyperbolic functions at x.

25. If cosh x −5 3 and x . 0, find the values of the other hyperbolic functions at x.

26. (a) Use the graphs of sinh, cosh, and tanh in Figures 1–3 to draw the graphs of csch, sech, and coth. (b) Check the graphs that you sketched in part (a) by using a graphing calculator or computer to produce them.

27. Use the definitions of the hyperbolic functions to find each of the following limits. (a) lim | x l ` tanh x | (b) lim | x l2` tanh x

(c) lim | x l ` sinh x | (d) lim | x l2` sinh x

(e) lim | x l ` sech x | (f ) lim | x l ` coth x

(g) lim x l 01 coth x (h) lim x l 02 coth x

(i) | x l2` csch x | lim | ( j) lim xl` sinh x e x

28. Prove the formulas given in Table 1 for the derivatives of the functions (a) cosh, (b) tanh, (c) csch, (d) sech, and (e) coth.

29. Give an alternative solution to Example 3 by letting y −sinh21x and then using Exercise 13 and Example 1(a) with x replaced by y.

30. Prove Equation 4.

31. Prove Equation 5 using (a) the method of Example 3 and (b) Exercise 22 with x replaced by y.

32. For each of the following functions (i) give a definition like those in (2), (ii) sketch the graph, and (iii) find a formula similar to Equation 3. (a) csch21 (b) sech21 (c) coth21 ;

57. If a water wave with length L moves with velocity v in a body of water with depth d, then v −Î tL 2 tanhS 2d L D where t is the acceleration due to gravity. (See Figure 5.) Explain why the approximation v <Î tL 2

is appropriate in deep water.

58. A flexible cable always hangs in the shape of a catenary y −c 1 a coshsxyad, where c and a are constants and a . 0 (see Figure 4 and Exercise 60). Graph several members of the family of functions y −a coshsxyad. How does the graph change as a varies? 59. A telephone line hangs between two poles 14 m apart in the shape of the catenary y −20 coshsxy20d 2 15, where x and y are measured in meters. (a) Find the slope of this curve where it meets the righthand pole. (b) Find the angle between the line and the pole.

y

_7 | 0 | 7 | x 5 ¨

60. Using principles from physics it can be shown that when a cable is hung between two poles, it takes the shape of a curve y −f sxd that satisfies the differential equation

d 2y dx 2 −t TÎ1 1S dy dxD 2

where  is the linear density of the cable, t is the acceleration due to gravity, T is the tension in the cable at its lowest point, and the coordinate system is chosen appropriately. Verify that the function

y −f sxd −T t coshS tx T D is a solution of this differential equation. ; 61. A cable with linear density  −2 kgym is strung from the tops of two poles that are 200 m apart. (a) Use Exercise 60 to find the tension T so that the cable is 60 m above the ground at its lowest point. How tall are the poles? (b) If the tension is doubled, what is the new low point of the cable? How tall are the poles now?

62. A model for the velocity of a falling object after time t is vstd −Î mt k tanhStÎ tk m D where m is the mass of the object, t −9.8 mys2 is the acceleration due to gravity, k is a constant, t is measured in seconds, and v in mys. (a) Calculate the terminal velocity of the object, that is, limtl` vstd. (b) If a person skydives from a plane, the value of the constant k depends on his or her position. For a “belly-toearth” position, k −0.515 kgys, but for a “feet-first” position, k −0.067 kgys. If a 60-kg person descends in belly-to-earth position, what is the terminal velocity? What about feet-first? Source: L. Long et al., “How Terminal Is Terminal Velocity?” American Mathematical Monthly 113 (2006): 752–55.

63. (a) Show that any function of the form

y −A sinh mx 1 B cosh mx

satisfies the differential equation y99 −m 2y. (b) Find y −ysxd such that y99 −9y, ys0d −24, and y9s0d −6.

64. If x −lnssec 1 tan d, show that sec −cosh x.

65. At what point of the curve y −cosh x does the tangent have slope 1?

66. Investigate the family of functions

fnsxd −tanhsn sin xd

where n is a positive integer. Describe what happens to the graph of fn when n becomes large.

67. Show that if a ± 0 and b ± 0, then there exist numbers and  such that ae x 1 be2x equals either

sinhsx 1 d or coshsx 1 d

In other words, almost every function of the form f sxd −ae x 1 be2x is a shifted and stretched hyperbolic sine or hyperbolic cosine function. ;

3 REVIEW

CONCEPT CHECK

1. State each differentiation rule both in symbols and in words. (a) The Power Rule (b) The Constant Multiple Rule (c) The Sum Rule (d) The Difference Rule (e) The Product Rule (f ) The Quotient Rule (g) The Chain Rule

2. State the derivative of each function. (a) y −x n | (b) y −e x | (c) y −b x (d) y −ln x | (e) y −logb x | (f ) y −sin x (g) y −cos x | (h) y −tan x | (i) y −csc x ( j) y −sec x | (k) y −cot x | (l) y −sin21x (m)	y −cos21x | (n) y −tan21x | (o) y −sinh x ( p) y −cosh x | (q) y −tanh x | (r) y −sinh21x (s) y −cosh21x (t) y −tanh21x 3. (a) How is the number e defined? (b) Express e as a limit. (c) Why is the natural exponential function y −e x used more often in calculus than the other exponential functions y −b x ? (d) Why is the natural logarithmic function y −ln x used more often in calculus than the other logarithmic func- ­tions y −log b x ?

4. (a) Explain how implicit differentiation works. (b) Explain how logarithmic differentiation works.

5. Give several examples of how the derivative can be interpreted as a rate of change in physics, chemistry, biology, economics, or other sciences.

6. (a) Write a differential equation that expresses the law of natural growth. (b) Under what circumstances is this an appropriate model for population growth? (c) What are the solutions of this equation?

7. (a) Write an expression for the linearization of f at a. (b) If y −f sxd, write an expression for the differential dy. (c) If dx −Dx, draw a picture showing the geometric meanings of Dy and dy. Answers to the Concept Check are available at StewartCalculus.com.

Determine whether the statement is true or false. If it is true, explain why. If it is false, explain why or give an example that disproves the statement. 1. If f and t are differentiable, then d dx f f sxd 1 tsxdg −f 9sxd 1 t9sxd 2. If f and t are differentiable, then d dx f f sxdtsxdg −f 9sxdt9sxd 3. If f and t are differentiable, then d dx f f stsxddg −f 9stsxddt9sxd

4. If f is differentiable, then d dx sf sxd − f 9sxd 2sf sxd . 5. If f is differentiable, then d dx f(sx ) − f 9sxd 2sx . 6. If y −e2, then y9 −2e. 7. d dx s10 xd −x10 x21

8. d dx sln 10d −1 10

9. d dx stan2xd −d dx ssec2xd

10. d dx | x 2 1 x| −| 2x 1 1|

11. The derivative of a polynomial is a polynomial.

12. If f sxd −sx 6 2 x 4d5, then f s31dsxd −0.

13. The derivative of a rational function is a rational function.

14. An equation of the tangent line to the parabola y −x 2 at s22, 4d is y 2 4 −2xsx 1 2d.

15. If tsxd −x 5, then lim x l 2 tsxd 2 ts2d x 2 2 −80. TRUE-FALSE QUIZ

1–54 Calculate y9.

1. y −sx 2 1 x 3d4 2. y − 1 sx 2 1 s 5 x 3 3. y −x 2 2 x 1 2 sx 4. y − tan x 1 1 cos x

5. y −x 2 sin x 6. y −x cos21x 7. y −t 4 2 1 t 4 1 1 8. xe y −y sin x

9. y −lnsx ln xd 10. y −emx cos nx

11. y −sx cos sx 12. y −sarcsin 2xd2

13. y −e1yx x 2 14. y −ln sec x

15. y 1 x cos y −x 2y 16. y −S u 2 1 u 2 1 u 1 1D 4

17. y −sarctan x 18. y −cotscsc xd 19. y −tanS t 1 1 t 2D 20. y −e x sec x

21. y −3 x ln x 22. y −secs1 1 x 2d

23. y −s1 2 x 21d21 | 24. y −1ys | 3 x 1 sx

25. sinsxyd −x2 2 y 26. y −ssin sx 27. y −log 5 s1 1 2xd 28. y −scos xdx

29. y −ln sin x 2 1 | 2 sin2x | 30. y − sx 2 1 1d4 s2x 1 1d3s3x 2 1d5

31. y −x tan21s4xd 32. y −e cos x 1 cosse xd 33. y −ln| sec 5x 1 tan 5x| 34. y −10tan

35. y −cots3x 2 1 5d 36. y −st lnst 4d 37. y −sin(tan s1 1 x 3 ) 38. y −x sec21x

39. y −5 arctan s1yxd

40. y −sin21scos d, 0 , ,

41. y −x tan21x 2 1 2 lns1 1 x 2d

42. y −lnsarcsin x 2d 43. y −tan2ssin d

44. y 1 ln y −xy 2 45. y −sx 1 1 s2 2 xd5 sx 1 3d7 46. y −sx 1 d4 x 4 1 4 47. y −x sinhsx 2d

48. y −sin mx x 49. y −lnscosh 3xd 50. y −ln Z x 2 2 4 2x 1 5 Z 51. y −cosh21ssinh xd
