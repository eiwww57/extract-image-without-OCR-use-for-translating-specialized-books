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

52. y −x tanh21sx 53. y −cos(estan 3x ) 54. y −sin2(cosssin x )

55. If f std −s4t 1 1, find f 99s2d. 56. If ts d − sin , find t99sy6d. 57. Find y99 if x 6 1 y 6 −1.

58. Find f sndsxd if f sxd −1ys2 2 xd.

59. Use mathematical induction to show that if f sxd −xe x, then f sndsxd −sx 1 nde x. (Note: See Principles of Problem Solving following Chapter 1.)

60. Evaluate lim tl 0 t 3 tan3 s2td .

61–63 Find an equation of the tangent line to the curve at the given point.

61. y −4 sin2x, sy6, 1d 62. y −x2 2 1 x2 1 1, s0, 21d

63. y −s1 1 4 sin x , s0, 1d

64–65 Find equations of the tangent line and normal line to the curve at the given point. 64. x2 1 4xy 1 y2 −13, s2, 1d

65. y −s2 1 xde2x, s0, 2d

66. If f sxd −xesin x, find f 9sxd. Graph f and f 9 on the same screen and comment.

67. (a) If f sxd −xs5 2 x , find f 9sxd. (b) Find equations of the tangent lines to the curve y −xs5 2 x at the points s1, 2d and s4, 4d. (c) Illustrate part (b) by graphing the curve and tangent lines on the same screen. (d) Check to see that your answer to part (a) is reasonable by comparing the graphs of f and f 9. ;

;

; EXERCISES

79. f sxd −tse xd 80. f sxd −e tsxd 81. f sxd −ln | tsxd| 82. f sxd −tsln xd

83–85 Find h9 in terms of f 9 and t9.

83. hsxd − f sxdtsxd f sxd 1 tsxd 84. hsxd −Î f sxd tsxd 85. hsxd −f stssin 4xdd

86. (a) Graph the function f sxd −x 2 2 sin x in the viewing rectangle f0, 8g by f22, 8g. (b) On which interval is the average rate of change larger: f1, 2g or f2, 3g? (c) At which value of x is the instantaneous rate of change larger: x −2 or x −5? (d) Check your visual estimates in part (c) by computing f 9sxd and comparing the numerical values of f 9s2d and f 9s5d.

87. At what point on the curve

y −flnsx 1 4dg2

is the tangent horizontal?

88. (a) Find an equation of the tangent line to the curve y −e x that is parallel to the line x 2 4y −1. (b) Find an equation of the tangent to the curve y −e x that passes through the origin. 89. Find a parabola y −ax 2 1 bx 1 c that passes through the point s1, 4d and whose tangent lines at x −21 and x −5 have slopes 6 and 22, respectively. 90. The function Cstd −Kse2at 2 e2btd, where a, b, and K are positive constants and b . a, is used to model the concentration at time t of a drug injected into the bloodstream. (a) Show that limt l ` Cstd −0. (b) Find C9std, the rate of change of drug concentration in the blood. (c) When is this rate equal to 0?

91. An equation of motion of the form s −Ae2ct cosst 1 d represents damped oscillation of an object. Find the velocity and acceleration of the object.

92. A particle moves along a horizontal line so that its coordinate at time t is x −sb 2 1 c 2t 2 , t > 0, where b and c are positive constants. (a) Find the velocity and acceleration functions. (b) Show that the particle always moves in the positive direction. ; 68. (a) If f sxd −4x 2 tan x, 2y2 , x , y2, find f 9 and f99. (b) Check to see that your answers to part (a) are reasonable by comparing the graphs of f, f 9, and f99.

69. At what points on the curve y −sin x 1 cos x, 0 < x < 2, is the tangent line horizontal?

70. Find the points on the ellipse x 2 1 2y 2 −1 where the tangent line has slope 1.

71. If f sxd −sx 2 adsx 2 bdsx 2 cd, show that

f 9sxd f sxd − 1 x 2 a 1 1 x 2 b 1 1 x 2 c

72. (a) By differentiating the double-angle formula

cos 2x −cos2x 2 sin2x

obtain the double-angle formula for the sine function. (b) By differentiating the addition formula

sinsx 1 ad −sin x cos a 1 cos x sin a

obtain the addition formula for the cosine function.

73. Suppose that

f s1d −2 | f 9s1d −3 | f s2d −1 f 9s2d −2 ts1d −3 | t9s1d −1 | ts2d −1 | t9s2d −4 (a) If Ssxd −f sxd 1 tsxd, find S9s1d. (b) If Psxd −f sxdtsxd, find P9s2d. (c) If Qsxd −f sxdytsxd, find Q9s1d. (d) If Csxd −f stsxdd, find C9s2d.

74. If f and t are the functions whose graphs are shown, let Psxd −f sxdtsxd, Qsxd −f sxdytsxd, and Csxd −f stsxdd. Find (a) P9s2d, (b) Q9s2d, and (c) C9s2d.

0 g

f y

x 1 1

75–82 Find f 9 in terms of t9. 75. f sxd −x 2tsxd 76. f sxd −tsx 2d

77. f sxd −ftsxdg2 78. f sxd −tstsxdd ;

93. A particle moves on a vertical line so that its coordinate at time t is y −t 3 2 12t 1 3, t > 0. (a) Find the velocity and acceleration functions. (b) When is the particle moving upward and when is it moving downward? (c) Find the distance that the particle travels in the time interval 0 < t < 3. (d) Graph the position, velocity, and acceleration functions for 0 < t < 3. (e) When is the particle speeding up? When is it slowing down? 94. The volume of a right circular cone is V −1 3r 2h, where r is the radius of the base and h is the height. (a) Find the rate of change of the volume with respect to the height if the radius is constant. (b) Find the rate of change of the volume with respect to the radius if the height is constant. 95. The mass of part of a wire is x(1 1 sx ) kilograms, where x is measured in meters from one end of the wire. Find the linear density of the wire when x −4 m. 96. The cost, in dollars, of producing x units of a certain commodity is Csxd −920 1 2x 2 0.02x 2 1 0.00007x 3 (a) Find the marginal cost function. (b) Find C9s100d and explain its meaning. (c) Compare C9s100d with the cost of producing the 101st item.

97. A bacteria culture contains 200 cells initially and grows at a rate proportional to its size. After half an hour the population has increased to 360 cells. (a) Find the number of cells after t hours. (b) Find the number of cells after 4 hours. (c) Find the rate of growth after 4 hours. (d) When will the population reach 10,000?

98. Cobalt-60 has a half-life of 5.24 years. (a) Find the mass that remains from a 100-mg sample after 20 years. (b) How long would it take for the mass to decay to 1 mg? 99. Let Cstd be the concentration of a drug in the bloodstream. As the body eliminates the drug, Cstd decreases at a rate that is proportional to the amount of the drug that is present at the time. Thus C9std −2kCstd, where k is a positive number called the elimination constant of the drug. (a) If C0 is the concentration at time t −0, find the concentration at time t. (b) If the body eliminates half the drug in 30 hours, how long does it take to eliminate 90% of the drug? ; 100. A cup of hot chocolate has temperature 80°C in a room kept at 20°C. After half an hour the hot chocolate cools to 60°C. (a) What is the temperature of the chocolate after another half hour? (b) When will the chocolate have cooled to 40°C? 101. The volume of a cube is increasing at a rate of 10 cm3ymin. How fast is the surface area increasing when the length of an edge is 30 cm?

102. A paper cup has the shape of a cone with height 10 cm and radius 3 cm (at the top). If water is poured into the cup at a rate of 2 cm3ys, how fast is the water level rising when the water is 5 cm deep? 103. A balloon is rising at a constant speed of 2 mys. A boy is cycling along a straight road at a speed of 5 mys. When he passes under the balloon, it is 15 m above him. How fast is the distance between the boy and the balloon increasing 3 s later?

104. A waterskier skis over the ramp shown in the figure at a speed of 10 mys. How fast is she rising as she leaves the ramp?

1 m 5 m

105. The angle of elevation of the sun is decreasing at a rate of 0.25 radyh. How fast is the shadow cast by a 400-meter-tall building increasing when the angle of elevation of the sun is y6? 106. (a) Find the linear approximation to f sxd −s25 2 x 2 near 3. (b) Illustrate part (a) by graphing f and the linear approximation. (c) For what values of x is the linear approximation accurate to within 0.1? 107. (a) Find the linearization of f sxd −s 3 1 1 3x at a −0. State the corresponding linear approximation and use it to give an approximate value for s 3 1.03 . (b) Determine the values of x for which the linear approximation given in part (a) is accurate to within 0.1. 108. Evaluate dy if y −x 3 2 2x 2 1 1, x −2, and dx −0.2. ;

;

113. Evaluate lim x l 0 s1 1 tan x 2 s1 1 sin x x 3 .

114. Suppose f is a differentiable function such that f stsxdd −x and f 9sxd −1 1 f f sxdg2. Show that t9sxd −1ys1 1 x 2d.

115. Find f 9sxd if it is known that

d dx f f s2xdg −x 2

116. Show that the length of the portion of any tangent line to the astroid x 2y3 1 y 2y3 −a 2y3 cut off by the coordinate axes is constant. 109. A window has the shape of a square surmounted by a semi­- circle. The base of the window is measured as having width 60 cm with a possible error in measurement of 0.1 cm. Use differentials to estimate the maximum error possible in computing the area of the window.

110–112 Express the limit as a derivative and evaluate.

110. lim x l1 x 17 2 1 x 2 1

111. lim h l 0 s 4 16 1 h 2 2 h 112. lim ly3 cos 2 0.5 2 y3

Try to solve the following examples yourself before reading the solutions.

EXAMPLE 1 How many lines are tangent to both of the parabolas y −21 2 x 2 and y −1 1 x 2 ? Find the coordinates of the points at which these tangents touch the parabolas.

SOLUTION To gain insight into this problem, it is essential to draw a diagram. So we sketch the parabolas y −1 1 x 2 (which is the standard parabola y −x 2 shifted 1 unit upward) and y −21 2 x 2 (which is obtained by reflecting the first parabola about the x-axis). If we try to draw a line tangent to both parabolas, we soon discover that there are only two possibilities, as illustrated in Figure 1. Let P be a point at which one of these tangents touches the upper parabola and let a be its x-coordinate. (The choice of notation for the unknown is important. Of course we could have used b or c or x0 or x1 instead of a. However, it’s not advisable to use x in place of a because that x could be confused with the variable x in the equation of the parabola.) Then, since P lies on the parabola y −1 1 x 2, its y-coordinate must be 1 1 a 2. Because of the symmetry shown in Figure 1, the coordinates of the point Q where the tangent touches the lower parabola must be s2a, 2s1 1 a 2dd. To use the given information that the line is a tangent, we equate the slope of the line PQ to the slope of the tangent line at P. We have mPQ −1 1 a 2 2 s21 2 a 2d a 2 s2ad −1 1 a 2 a If fsxd −1 1 x 2, then the slope of the tangent line at P is f9sad −2a. Thus the condition that we need to use is that 1 1 a 2 a −2a

Solving this equation, we get 1 1 a 2 −2a 2, so a 2 −1 and a −61. Therefore the points are (1, 2) and s21, 22d. By symmetry, the two remaining points are s21, 2d and s1, 22d. ■

EXAMPLE 2 For what values of c does the equation ln x −cx 2 have exactly one solution?

SOLUTION One of the most important principles of problem solving is to draw a diagram, even if the problem as stated doesn’t explicitly mention a geometric situation. Our present problem can be reformulated geometrically as follows: for what values of c does the curve y −ln x intersect the curve y −cx 2 in exactly one point? Let’s start by graphing y −ln x and y −cx 2 for various values of c. We know that, for c ± 0, y −cx 2 is a parabola that opens upward if c . 0 and downward if c , 0. Figure 2 shows the parabolas y −cx 2 for several positive values of c. Most of them don’t intersect y −ln x at all and one intersects twice. We have the feeling that there must be a value of c (somewhere between 0.1 and 0.3) for which the curves intersect exactly once, as in Figure 3. To find that particular value of c, we let a be the x-coordinate of the single point of intersection. In other words, ln a −ca 2, so a is the unique solution of the given equation. We see from Figure 3 that the curves just touch, so they have a common tangent line when x −a. That means the curves y −ln x and y −cx 2 have the same slope when x −a. Therefore 1 a −2ca x y

P

Q 1

_1

FIGURE 1

0 3≈≈ 0.3≈ 0.1≈ ≈ 1 2

x y

y=ln x

FIGURE 2

y=c≈ c=? y

0 | a | x y=ln x

FIGURE 3 Problems Plus

Solving the equations ln a −ca 2 and 1ya −2ca, we get ln a −ca 2 −c 1 2c −1 2 Thus a −e 1y2 and c −ln a a 2 −ln e 1y2 e −1 2e

For negative values of c we have the situation illustrated in Figure 4: all parabolas y −cx 2 with negative values of c intersect y −ln x exactly once. And let’s not forget about c −0: the curve y −0x 2 −0 is just the x-axis, which intersects y −ln x exactly once. To summarize, the required values of c are c −1ys2ed and c < 0. ■

1. Find points P and Q on the parabola y −1 2 x 2 so that the triangle ABC formed by the x-axis and the tangent lines at P and Q is an equilateral triangle (see the figure).

x y

P Q A

B | 0 | C

2. Find the point where the curves y −x 3 2 3x 1 4 and y −3sx 2 2 xd are tangent to each other, that is, have a common tangent line. Illustrate by sketching both curves and the common tangent. 3. Show that the tangent lines to the parabola y −ax 2 1 bx 1 c at any two points with x-coordinates p and q must intersect at a point whose x-coordinate is halfway between p and q.

4. Show that d dxS sin2x 1 1 cot x 1 cos2x 1 1 tan xD −2cos 2x. 5. If f sxd −lim t l x sec t 2 sec x t 2 x , find the value of f 9sy4d.

6. Find the values of the constants a and b such that

lim x l 0 s 3 ax 1 b 2 2 x −5 12

7. Show that sin21stanh xd −tan21ssinh xd. 8. A car is traveling at night along a highway shaped like a parabola with its vertex at the origin (see the figure). The car starts at a point 100 m west and 100 m north of the origin and travels in an easterly direction. There is a statue located 100 m east and 50 m north of the origin. At what point on the highway will the car’s headlights illuminate the statue?

9. Prove that d n dx n ssin4x 1 cos4xd −4n21 coss4x 1 ny2d. y

x 0 y=ln x

FIGURE 4

Problems

;

x y

FIGURE FOR PROBLEM 8

10. If f is differentiable at a, where a . 0, evaluate the following limit in terms of f 9sad:

lim x l a f sxd 2 f sad sx 2 sa 11. The figure shows a circle with radius 1 inscribed in the parabola y −x 2. Find the center of the circle.

x 0 y

1 1 y=≈

12. Find all values of c such that the parabolas y −4x 2 and x −c 1 2y 2 intersect each other at right angles. 13. How many lines are tangent to both of the circles x 2 1 y 2 −4 and x 2 1 sy 2 3d2 −1? At what points do these tangent lines touch the circles? 14. If f sxd −x 46 1 x 45 1 2 1 1 x , calculate f s46ds3d. Express your answer using factorial notation: n! −1 2 3 ∙∙∙ sn 2 1d n 15. The figure shows a rotating wheel with radius 40 cm and a connecting rod AP with length 1.2 m. The pin P slides back and forth along the x-axis as the wheel rotates counter­ clockwise at a rate of 360 revolutions per minute. (a) Find the angular velocity of the connecting rod, d ydt, in radians per second, when −y3. (b) Express the distance x −| OP| in terms of . (c) Find an expression for the velocity of the pin P in terms of .

A P(x, 0) ¨ å x y

O

16. Tangent lines T1 and T2 are drawn at two points P1 and P2 on the parabola y −x 2 and they intersect at a point P. Another tangent line T is drawn at a point between P1 and P2; it intersects T1 at Q1 and T2 at Q2. Show that | PQ1| | PP1| 1 | PQ2| | PP2| −1

17. Show that d n dx n se ax sin bxd −r ne ax sinsbx 1 n d where a and b are positive numbers, r 2 −a 2 1 b 2, and −tan21sbyad.

18. Evaluate lim x l e sin x 2 1 x 2 .

19. Let T and N be the tangent and normal lines to the ellipse x 2y9 1 y 2y4 −1 at any point P on the ellipse in the first quadrant. Let xT and yT be the x- and y-intercepts of T and xN and yN be the intercepts of N. As P moves along the ellipse in the first quadrant (but not on the axes), what values can xT, yT, xN, and yN take on? First try to guess the answers just by looking at the figure. Then use calculus to solve the problem and see how good your intuition is.

xN xT yT

yN 3 2 T

N P

x y

0

20. Evaluate lim x l 0 sins3 1 xd2 2 sin 9 x .

21. (a) Use the identity for tansx 2 yd (see Equation 15b in Appendix D) to show that if two lines L1 and L 2 intersect at an angle , then

tan −m2 2 m1 1 1 m1m2

where m1 and m2 are the slopes of L1 and L 2, respectively. (b) The angle between the curves C1 and C2 at a point of intersection P is defined to be the angle between the tangent lines to C1 and C2 at P (if these tangent lines exist). Use part (a) to find, correct to the nearest degree, the angle between each pair of curves at each point of intersection. (i) y −x 2 and y −sx 2 2d2 (ii) x 2 2 y 2 −3 and x 2 2 4x 1 y 2 1 3 −0 22. Let Psx1, y1d be a point on the parabola y 2 −4px with focus Fsp, 0d. Let be the angle between the parabola and the line segment FP, and let  be the angle between the horizontal line y −y1 and the parabola as in the figure. Prove that −. (Thus, by a prin­ciple of geometrical optics, light from a source placed at F will be reflected along a line parallel to the x-axis. This explains why paraboloids, the surfaces obtained by rotating parabolas about their axes, are used as the shape of some automobile headlights and mirrors for telescopes.)

0 x y

F(p, 0) P(⁄, ›)

¥=4px y=› å ∫

23. Suppose that we replace the parabolic mirror of Problem 22 by a spherical mirror. Although the mirror has no focus, we can show the existence of an approximate focus. In the figure, C is a semicircle with center O. A ray of light coming in toward the mirror parallel to the axis along the line PQ will be reflected to the point R on the axis so that /PQO −/OQR (the angle of incidence is equal to the angle of reflection). What happens to the point R as P is taken closer and closer to the axis? 24. If f and t are differentiable functions with f s0d −ts0d −0 and t9s0d ± 0, show that

lim x l 0 f sxd tsxd − f 9s0d t9s0d

25. Evaluate lim x l 0 sinsa 1 2xd 2 2 sinsa 1 xd 1 sin a x 2 .

26. (a) The cubic function f sxd −xsx 2 2dsx 2 6d has three distinct zeros: 0, 2, and 6. Graph f and its tangent lines at the average of each pair of zeros. What do you notice? (b) Suppose the cubic function f sxd −sx 2 adsx 2 bdsx 2 cd has three distinct zeros: a, b, and c. Prove, with the help of a computer algebra system, that a tangent line drawn at the average of the zeros a and b intersects the graph of f at the third zero. 27. For what value of k does the equation e2x −ksx have exactly one solution? 28. For which positive numbers a is it true that a x > 1 1 x for all x ?

29. If

y − x sa 2 2 1 2 2 sa 2 2 1 arctan sin x a 1 sa 2 2 1 1 cos x

show that y9 − 1 a 1 cos x.

30. Given an ellipse x 2ya 2 1 y 2yb 2 −1, where a ± b, find the equation of the set of all points from which there are two tangents to the curve whose slopes are (a) reciprocals and (b) negative reciprocals. 31. Find the two points on the curve y −x 4 2 2x 2 2 x that have a common tangent line. 32. Suppose that three points on the parabola y −x 2 have the property that their normal lines intersect at a common point. Show that the sum of their x-coordinates is 0.

33. A lattice point in the plane is a point with integer coordinates. Suppose that circles with radius r are drawn using all lattice points as centers. Find the smallest value of r such that any line with slope 2 5 intersects some of these circles. 34. A cone of radius r centimeters and height h centimeters is lowered point first at a rate of 1 cmys into a tall cylinder of radius R centimeters that is partially filled with water. How fast is the water level rising at the instant the cone is completely submerged?

35. A container in the shape of an inverted cone has height 16 cm and radius 5 cm at the top. It is partially filled with a liquid that oozes through the sides at a rate proportional to the area of the container that is in contact with the liquid. (The surface area of a cone is rl, where r is the radius and l is the slant height.) If we pour the liquid into the container at a rate of 2 cm3ymin, then the height of the liquid decreases at a rate of 0.3 cmymin when the height is 10 cm. If our goal is to keep the liquid at a constant height of 10 cm, at what rate should we pour the liquid into the container? O R P Q

¨ ¨

C A

FIGURE FOR PROBLEM 23
