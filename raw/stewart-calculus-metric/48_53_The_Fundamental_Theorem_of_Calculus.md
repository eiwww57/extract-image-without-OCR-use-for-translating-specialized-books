# 5.3 The Fundamental Theorem of Calculus

The Fundamental Theorem of Calculus

The Fundamental Theorem of Calculus is appropriately named because it establishes a con­nection between the two branches of calculus: differential calculus and integral calculus. Differential calculus arose from the tangent problem, whereas integral calculus arose from a seemingly unrelated problem, the area problem. Newton’s mentor at Cambridge, Isaac Barrow (1630 –1677), discovered that these two problems are actually closely related. In fact, he realized that differentiation and integration are inverse processes. The Fundamental Theorem of Calculus gives the precise inverse relationship between the derivative and the integral. It was Newton and Leibniz who exploited this relationship and used it to develop calculus into a systematic mathema­tical method. In particular, they saw that the Fundamental Theorem enabled them to compute areas and integrals very easily without having to compute them as limits of sums as we did in Sections 5.1 and 5.2.

■ The Fundamental Theorem of Calculus, Part 1 The first part of the Fundamental Theorem deals with functions defined by an equa­tion of the form

1 tsxd −y x a fstd dt

where f is a continuous function on fa, bg and x varies between a and b. Observe that t depends only on x, which appears as the variable upper limit in the integral. If x is a fixed number, then the integral y x a fstd dt is a definite number. If we then let x vary, the number y x a fstd dt also varies and defines a function of x denoted by tsxd. If f happens to be a positive function, then tsxd can be interpreted as the area under the graph of f from a to x, where x can vary from a to b. (Think of t as the “area so far” function; see Figure 1.)

EXAMPLE 1 If f is the function whose graph is shown in Figure 2 and tsxd −y x 0 fstd dt, find the values of ts0d, ts1d, ts2d, ts3d, ts4d, and ts5d. Then sketch a rough graph of t. SOLUTION First we notice that ts0d −y 0 0 fstd dt −0. From Figure 3 we see that ts1d is the area of a triangle: ts1d −y 0 fstd dt −1 | 1 | 2 s1 2d −1

To find ts2d we add to ts1d the area of a rectangle: ts2d −y | 0 fstd dt −y | 2 | 0 fstd dt 1 y | 1 | 2 1 fstd dt −1 1 s1 2d −3

FIGURE 3 g(1)=1 t 0 1

1 2 y

t 0 1

1 2

2 y

g(2)=3 t 0 1

1 2

2 y

3

g(3)Å4.3 t 0 1

1 2

4 2 y

g(4)Å3 t 0 1

1 2

4 2 y

g(5)Å1.7 5.3

0 y

a | x | b | t area=© y=f(t)

FIGURE 1

t 0 1

1 2

4 2 y y=f(t)

FIGURE 2

We estimate that the area under f from 2 to 3 is about 1.3, so ts3d −ts2d 1 y 3 2 fstd dt < 3 1 1.3 −4.3

For t . 3, fstd is negative and so we start subtracting areas: ts4d −ts3d 1 y 4 3 fstd dt < 4.3 1 s21.3d −3.0 ts5d −ts4d 1 y 5 4 fstd dt < 3 1 s21.3d −1.7

We use these values to sketch the graph of t in Figure 4. Notice that, because fstd is positive for t , 3, we keep adding area for t , 3 and so t is increasing up to x −3, where it attains a maximum value. For x . 3, t decreases because fstd is negative. n

If we take fstd −t and a −0, then, using Exercise 5.2.47, we have

tsxd −y | 0 t dt −x 2 | x 2 Notice that t9sxd −x, that is, t9 −f . In other words, if t is defined as the integral of f by Equation 1, then t turns out to be an antiderivative of f, at least in this case. And if we sketch the derivative of the function t shown in Figure 4 by estimating slopes of tangents, we get a graph like that of f in Figure 2. So we suspect that t9−f in Example 1 too. To see why this might be generally true we consider any continuous function f with fsxd > 0. Then tsxd −y x a fstd dt can be interpreted as the area under the graph of f from a to x, as in Figure 1. In order to compute t9sxd from the definition of a derivative we first observe that, for h . 0, tsx 1 hd 2 tsxd is obtained by subtracting areas, so it is the area under the graph of f from x to x 1 h (the blue area in Figure 5). For small h you can see from the figure that this area is approximately equal to the area of the rectangle with height fsxd and width h : tsx 1 hd 2 tsxd < hfsxd

so tsx 1 hd 2 tsxd h < fsxd

Intuitively, we therefore expect that

t9sxd −lim h l 0 tsx 1 hd 2 tsxd h −fsxd

The fact that this is true, even when f is not necessarily positive, is the first part of the Fun­damental Theorem of Calculus.

The Fundamental Theorem of Calculus, Part 1 If f is continuous on fa, bg, then the function t defined by tsxd −y x a fstd dt a < x < b

is continuous on fa, bg and differentiable on sa, bd, and t9sxd −fsxd. We abbreviate the name of this theorem as FTC1. In words, it says that the derivative of a definite integral with respect to its upper limit is the integrand evaluated at the upper limit. FIGURE 4 tsxd −y x 0 f std dt x 0 1

1 2

4 2 y

3 4

5 3 g

y

0 | a | b | t x x+h h

ƒ

FIGURE 5

PROOF If x and x 1 h are in sa, bd, then

tsx 1 hd 2 tsxd −y x1h a fstd dt 2 y x a fstd dt −Sy x a fstd dt 1 y x1h x fstd dtD 2 y x a fstd dt (by Property 5 of integrals) −y x1h x fstd dt

and so, for h ± 0, 2 tsx 1 hd 2 tsxd h −1 h y x1h x fstd dt

For now let’s assume that h . 0. Since f is continuous on fx, x 1 hg, the Extreme Value Theorem says that there are numbers u and v in fx, x 1 hg such that fsud −m and fsvd −M, where m and M are the absolute minimum and maximum values of f on fx, x 1 hg. (See Figure 6.) By Property 8 of integrals, we have mh < y x1h x fstd dt < Mh

that is, fsudh < y x1h x fstd dt < fsvdh

Since h . 0, we can divide this inequality by h:

fsud < 1 h y x1h x fstd dt < fsvd

Now we use Equation 2 to replace the middle part of this inequality:

3 fsud < tsx 1 hd 2 tsxd h < fsvd

Inequality 3 can be proved in a similar manner for the case where h , 0. (See Exercise 87.) Now we let h l 0. Then u l x and v l x because u and v lie between x and x 1 h. Therefore

lim h l 0 fsud −lim u l x fsud −fsxd and lim h l 0 fsvd −lim v l x fsvd −fsxd

because f is continuous at x. We conclude, from (3) and the Squeeze Theorem, that

4 t9sxd −lim h l 0 tsx 1 hd 2 tsxd h −fsxd

If x −a or b, then Equation 4 can be interpreted as a one-sided limit. Then Theo­ rem 2.8.4 (modified for one-sided limits) shows that t is continuous on fa, bg. ■

Using Leibniz notation for derivatives, we can write FTC1 as

5 d dx y x a fstd dt −fsxd

when f is continuous. Roughly speaking, Equation 5 says that if we first integrate f and then differentiate the result, we get back to the original function f. 0 y

x | u | √=x+h | x y=ƒ

m M

FIGURE 6

EXAMPLE 2 Find the derivative of the function tsxd −y x 0 s1 1 t 2 dt. SOLUTION Since fstd −s1 1 t 2 is continuous, Part 1 of the Fundamental Theorem of Calculus gives t9sxd −s1 1 x 2  n

EXAMPLE 3 Although a formula of the form tsxd −y x a fstd dt may seem like a strange way of defining a function, books on physics, chemistry, and statistics are full of such functions. For instance, the Fresnel function

Ssxd −y x 0 sinst 2y2d dt

is named after the French physicist Augustin Fresnel (1788 –1827), who is famous for his works in optics. This function first appeared in Fresnel’s theory of the diffraction of light waves, but more recently it has been applied to the design of highways. Part 1 of the Fundamental Theorem tells us how to differentiate the Fresnel function: S9sxd −sinsx 2y2d This means that we can apply all the methods of differential calculus to analyze S (see Exercise 81). Figure 7 shows the graphs of fsxd −sinsx 2y2d and the Fresnel function Ssxd −y x 0 fstd dt. A computer was used to graph S by computing the value of this integral for many values of x. It does indeed look as if Ssxd is the area under the graph of f from 0 to x [until x < 1.4 when Ssxd becomes a difference of areas]. Figure 8 shows a larger part of the graph of S. If we now start with the graph of S in Figure 7 and think about what its derivative should look like, it seems reasonable that S9sxd −fsxd. [For instance, S is increasing when fsxd . 0 and decreasing when fsxd , 0.] So this gives a visual confirmation of Part 1 of the Fundamental Theorem of Calculus. n

EXAMPLE 4 Find d dx y x4 1 sec t dt.

SOLUTION Here we have to be careful to use the Chain Rule in conjunction with FTC1. Let u −x 4. Then d dx y | 1 sec t dt −d | x 4 | dx y | u 1 sec t dt

−d du Fy u 1 sec t dtG du dx (by the Chain Rule) −sec u du dx (by FTC1)

−secsx 4d 4x 3 |  | n

■ The Fundamental Theorem of Calculus, Part 2 In Section 5.2 we computed integrals from the definition as a limit of Riemann sums and we saw that this procedure is sometimes long and difficult. The second part of the Fun­ damental Theorem of Calculus, which follows easily from the first part, provides us with a much simpler method for the evaluation of integrals. 1 0 x 1 y

f S

FIGURE 7 f sxd −sinsx 2y2d Ssxd −y x 0 sinst 2y2d dt

y

1 0.5

x

FIGURE 8 The Fresnel function Ssxd −y x 0 sinst 2y2d dt

The Fundamental Theorem of Calculus, Part 2 If f is continuous on fa, bg, then y b a fsxd dx −Fsbd 2 Fsad

where F is any antiderivative of f, that is, a function F such that F9−f. We abbreviate this theorem as FTC2.

PROOF Let tsxd −y x a fstd dt. We know from Part 1 that t9sxd −fsxd; that is, t is an antiderivative of f. If F is any other antiderivative of f on fa, bg, then we know from Corollary 4.2.7 that F and t differ by a constant: 6 Fsxd −tsxd 1 C for a , x , b. But both F and t are continuous on fa, bg and so, by taking limits of both sides of Equation 6 (as x l a1 and x l b2), we see that it also holds when x −a and x −b. So Fsxd −tsxd 1 C for all x in fa, bg. If we put x −a in the formula for tsxd, we get tsad −y a a fstd dt −0

So, using Equation 6 with x −b and x −a, we have Fsbd 2 Fsad −ftsbd 1 Cg 2 ftsad 1 Cg −tsbd 2 tsad −tsbd −y b a fstd dt ■

Part 2 of the Fundamental Theorem states that if we know an antiderivative F of f, then we can evaluate yb a fsxd dx simply by subtracting the values of F at the endpoints of the interval fa, bg. It’s very surprising that yb a fsxd dx, which was defined by a complicated pro­cedure involving all of the values of fsxd for a < x < b, can be found by knowing the val­ues of Fsxd at only two points, a and b. Although the theorem may be surprising at first glance, it becomes plausible if we interpret it in physical terms. If vstd is the velocity of an object and sstd is its position at time t, then vstd −s9std, so s is an antiderivative of v. In Section 5.1 we considered an object that always moves in the positive direction and made the observation that the area under the velocity curve is equal to the distance traveled. In symbols:

y b a vstd dt −ssbd 2 ssad

That is exactly what FTC2 says in this context.

EXAMPLE 5 Evaluate the integral y 3 1 e x dx.

SOLUTION The function fsxd −e x is continuous everywhere and we know that an anti­derivative is Fsxd −e x, so Part 2 of the Fundamental Theorem gives

y 3 1 e x dx −Fs3d 2 Fs1d −e 3 2 e

Notice that FTC2 says we can use any antiderivative F of f. So we may as well use the simplest one, namely Fsxd −e x, instead of e x 1 7 or e x 1 C. n Compare the calculation in Example 5 with the much harder one in Example 5.2.4.

We often use the notation Fsxdg a b −Fsbd 2 Fsad

So the equation of FTC2 can be written as

y | a fsxd dx −Fsxdg a | b b where F9−f

Other common notations are Fsxd|a b and fFsxdg a b.

EXAMPLE 6 Find the area under the parabola y −x 2 from 0 to 1. SOLUTION An antiderivative of fsxd −x 2 is Fsxd −1 3 x 3. The required area A is found using Part 2 of the Fundamental Theorem:

A −y | 0 x 2 dx −x 3 | 1 3G 0 1 | −13 | 3 2 03 3 −1 3 n

If you compare the calculation in Example 6 with the one in Example 5.1.2, you will see that the Fundamental Theorem gives a much shorter method.

EXAMPLE 7 Evaluate y | 3 dx | 6 x .

SOLUTION The given integral is another way of writing

y | 3 1 | 6 x dx

An antiderivative of fsxd −1yx is Fsxd −ln |x| and, because 3 < x < 6, we can write Fsxd −ln x. So

y | 3 1 | 6 | x dx −ln xg | 6 | 3 −ln 6 2 ln 3 −ln 6 3 −ln 2 n

EXAMPLE 8 Find the area under the cosine curve from 0 to b, where 0 < b < y2. SOLUTION Since an antiderivative of fsxd −cos x is Fsxd −sin x, we have

A −y | 0 cos x dx −sin xg | b | b 0 −sin b 2 sin 0 −sin b

In particular, taking b −y2, we have proved that the area under the cosine curve from 0 to y2 is sinsy2d −1. (See Figure 9.) n

When the French mathematician Gilles de Roberval first found the area under the sine and cosine curves in 1635, this was a very challenging problem that required a great deal of ingenuity. If we didn’t have the benefit of the Fundamental Theorem, we would have to compute a difficult limit of sums using obscure trigonometric identities (or use a computer algebra system as in Exercise 5.1.33). It was even more difficult for Roberval because the apparatus of limits had not been invented in 1635. But in the 1660s and 1670s, when the Fundamental Theorem was discovered by Barrow and Notation

In applying the Fundamental Theorem we use a particular antiderivative F of f. It is not necessary to use the most general antiderivative.

y

0 1

x y=cos x

area=1 π 2

FIGURE 9

exploited by Newton and Leibniz, such problems became very easy, as you can see from Example 8.

EXAMPLE 9 What is wrong with the following calculation?

y | 21 1 | 3 | x2 dx −x21 21G 3

21 −2 1 3 2 1 −2 4 3

SOLUTION To start, we notice that this calculation must be wrong because the answer is negative but fsxd −1yx 2 > 0 and Property 6 of integrals says that y b a fsxd dx > 0 when f > 0. The Fundamental Theorem of Calculus applies to continuous functions. It can’t be applied here because fsxd −1yx 2 is not continuous on f21, 3g. In fact, f has an infinite discontinuity at x −0, and we will see in Section 7.8 that

y | 21 1 | 3 x 2 dx does not exist. n

■ Differentiation and Integration as Inverse Processes We end this section by bringing together the two parts of the Fundamental Theorem.

The Fundamental Theorem of Calculus Suppose f is continuous on fa, bg. 1. If tsxd −y x a fstd dt, then t9sxd −fsxd. 2. y b a fsxd dx −Fsbd 2 Fsad, where F is any antiderivative of f, that is, F9−f.

We noted that Part 1 can be rewritten as

d dx y x a fstd dt −fsxd

This says that if we integrate a continuous function f and then differentiate the result, we arrive back at the original function f. We could use Part 2 to write

y x a F9std dt −Fsxd 2 Fsad

which says that if we differentiate a function F and then integrate the result, we arrive back at the original function F, except for the constant Fsad. So taken together, the two parts of the Fundamental Theorem of Calculus say that integration and differentiation are inverse processes. The Fundamental Theorem of Calculus is unquestionably the most important theo­ rem in calculus and, indeed, it ranks as one of the great accomplishments of the human mind. Before it was discovered, from the time of Eudoxus and Archimedes to the time of Galileo and Fermat, problems of finding areas, volumes, and lengths of curves were so difficult that only a genius could meet the challenge, and even then, only for very special cases. But now, armed with the systematic method that Newton and Leibniz fashioned out of the Funda­mental Theorem, we will see in the chap­ters to come that these challenging problems are accessible to all of us.

5.3 Exercises

1. Explain exactly what is meant by the statement that “differenti­ation and integration are inverse processes.” 2. Let tsxd −y x 0 fstd dt, where f is the function whose graph is shown. (a) Evaluate tsxd for x −0, 1, 2, 3, 4, 5, and 6. (b) Estimate ts7d. (c) Where does t have a maximum value? Where does it have a minimum value? (d) Sketch a rough graph of t.

t y

0 1 1 | 4 | 6 f

3. Let tsxd −y x 0 f std dt, where f is the function whose graph is shown. (a) Evaluate ts0d, ts1d, ts2d, ts3d, and ts6d. (b) On what interval is t increasing? (c) Where does t have a maximum value? (d) Sketch a rough graph of t.

1 | 5 | t y

1 0 f

4. Let tsxd −y x 0 f std dt, where f is the function whose graph is shown. (a) Use Part 1 of the Fundamental Theorem of Calculus to graph t9. (b) Find ts3d, t9s3d, and t0s3d. (c) Does t have a local maximum, a local minimum, or neither at x −6? (d) Does t have a local maximum, a local minimum, or neither at x −9? y

0 t 1 1 | 3 | 6 | 9 f 5–6 The graph of a function f is shown. Let t be the function that represents the area under the graph of f between 0 and x. (a) Use geometry to find a formula for tsxd. (b) Verify that t is an antiderivative of f and explain how this confirms Part 1 of the Fundamental Theorem of Calculus for the function f.

5.

t y

0 x f(t)=3 6.

t y

0 x f(t)=3t

7–8 Sketch the area represented by tsxd. Then find t9sxd in two ways: (a) by using Part 1 of the Fundamental Theorem and (b) by evaluating the integral using Part 2 and then differentiating.

7. tsxd −y 1 t 2 dt | x | 8. tsxd −y | 0 s2 1 sin td dt | x

9–20 Use Part 1 of the Fundamental Theorem of Calculus to find the derivative of the function.

9. tsxd −y 0 st 1 t 3 dt | x | 10. tsxd −y | 1 lns1 1 t 2d dt | x

11. tswd −y 0 sins1 1 t 3d dt | w | 12. hsud −y | u 0 st t 1 1 dt

13. Fsxd −y 0 x s1 1 sec t dt FHint: y x s1 1 sec t dt −2y | 0 | x 0 s1 1 sec t dtG 14. Aswd −y 21 w e t1t 2 dt

15. hsxd −y e x 1 ln t dt 16. hsxd −y sx 1 z 2 z 4 1 1 dz

17. y −y 3x12 1 t 1 1 t 3 dt 18. y −y tan x 0 e2t 2 dt

19. y −y y4 sx tan d 20. y −y 4 1yx Î1 1 1 t dt

21–24 Use Part 2 of the Fundamental Theorem of Calculus to evaluate the integral and interpret the result as an area or a difference of areas. Illustrate with a sketch. 21. y 2 21 x 3 dx 22. y 4 0 sx 2 2 4xd dx

59–62 Use a graph to give a rough estimate of the area of the region that lies beneath the given curve. Then find the exact area. 59. y −s | 3 x , 0 < x < 27 | 60. y −x 24, 1 < x < 6 61. y −sin x, 0 < x < 62. y −sec2x, 0 < x < y3

63–66 What is wrong with the equation?

63. y 1 22 x24 dx −x23 23G 1

22 −2 3 8

64. y 2 21 4 x 3 dx −2 2 x 2G 2

21 −3 2 65. y y3 sec tan d −sec g y3 −23

66. y 0 sec2x dx −tan xg 0 −0

67–71 Find the derivative of the function.

67. tsxd −y 3x 2x u 2 2 1 u 2 1 1 du F Hint: y 2x f sud du −y | 3x | 0 2x f sud du 1 y 3x 0 f sud duG 68. tsxd −y 112x 122x t sin t dt

69. Fsxd −y x2 x et 2 dt

70. Fsxd −y 2x sx arctan t dt

71. y −y sin x cos x lns1 1 2vd dv

72. If f sxd −y x 0 s1 2 t 2de t 2 dt, on what interval is f increasing? 73. On what interval is the curve

y −y x 0 t 2 t 2 1 t 1 2 dt

concave downward? 74. Let Fsxd −y x 1 f std dt, where f is the function whose graph is shown. Where is F concave downward?

y

_1 | 0 | 1 | t f ;

; 23. y 2 y2 s2 sin xd dx 24. y 2 21 se x 1 2d dx

25–54 Evaluate the integral. 25. y 3 1 sx2 1 2x 2 4d dx 26. y 1 21 x 100 dx

27. y 0 ( 4 | 2 | 5t 32 3 | 4t 2 1 2 | 5t) dt 28. y 1 0 (1 2 8v3 1 16v7) dv

29. y 9 1 sx dx 30. y 8 1 x 22y3 dx

31. y 4 0 st 2 1 t 3y2d dt 32. y 3 1 S 1 z2 1 1 z3D dz 33. y 0 y2 cos d 34. y 5 25 e dx

35. y 1 0 su 1 2dsu 2 3d du 36. y 4 0 s4 2 tdst dt

37. y 4 1 2 1 x 2 sx dx 38. y 2 21 s3u 2 2dsu 1 1d du 39. y 3 1 S2x 1 1 xD dx 40. y 5 5 st 2 1 sin t dt 41. y y3 0 sec tan d 42. y 3 1 y 3 2 2y2 2 y y 2 dy

43. y 1 0 s1 1 rd3 dr 44. y 3 0 s2 sin x 2 e xd dx

45. y 2 1 v3 1 3v6 v4 dv 46. y 18 1 Î 3 z dz 47. y 1 0 sx e 1 e xd dx 48. y 1 0 cosh t dt

49. y s3 1ys3 8 1 1 x 2 dx 50. y 3 1 s3x 1 1d2 x 3 dx

51. y 4 0 2s ds 52. y 1ys2 1y2 4 s1 2 x 2 dx

53. y 0 f sxd dx where f sxd −H sin x cos x if 0 < x , y2 if y2 < x <

54. y 2 22 f sxd dx where f sxd −H 2 4 2 x 2 if 22 < x < 0 if 0 , x < 2

55–58 Sketch the region enclosed by the given curves and calculate its area. 55. y −sx , y −0, x −4 56. y −x 3, y −0, x −1 57. y −4 2 x 2, y −0 58. y −2x 2 x 2, y −0

75. Let Fsxd −y x 2 et 2 dt. Find an equation of the tangent line to the curve y −Fsxd at the point with x-coordinate 2. 76. If f sxd −y sin x 0 s1 1 t 2 dt and tsyd −y | 3 f sxd dx, find | y t0sy6d. 77–78 Use l’Hospital’s Rule to evaluate the limit.

77. lim x l 0 1 x 2 y x 0 2t st 3 1 1 dt 78. lim x l ` 1 x 2 y x 0 lns1 1 etd dt

79. If f s1d −12, f 9 is continuous, and y 4 1 f 9sxd dx −17, what is the value of f s4d? 80. The Error Function The error function

erfsxd − 2 s y x 0 e2t 2 dt

is used in probability, statistics, and engineering. (a) Show that y | a e2t 2 dt −1 | b | 2 s | ferfsbd 2 erfsadg. (b) Show that the function y −e x 2 erfsxd satisfies the differential equation y9 −2xy 1 2ys . 81. The Fresnel Function The Fresnel function S was defined in Example 3 and graphed in Figures 7 and 8. (a) At what values of x does this function have local maxi­mum values? (b) On what intervals is the function concave upward? (c) Use a graph to solve the following equation correct to two decimal places: y x 0 sinst 2y2d dt −0.2 82. The Sine Integral Function The sine integral function Sisxd −y | 0 sin t | x t dt

is important in electrical engineering. [The integrand f std −ssin tdyt is not defined when t −0, but we know that its limit is 1 when t l 0. So we define f s0d −1 and this makes f a continuous function everywhere.] (a) Draw the graph of Si. (b) At what values of x does this function have local maxi­mum values? (c) Find the coordinates of the first inflection point to the right of the origin. (d) Does this function have horizontal asymptotes? (e) Solve the following equation correct to one decimal place: y | 0 sin t | x t dt −1

83–84 Let tsxd −y x 0 f std dt, where f is the function whose graph is shown. (a) At what values of x do the local maximum and minimum values of t occur? (b) Where does t attain its absolute maximum value? (c) On what intervals is t concave downward? (d) Sketch the graph of t. 83. y

2 t 0 _1 _2 1 2

4 | 6 | 8 3

f

84. y

0 | 1 | 3 | 5 | 7 | 9 | t f

_0.2 0.2 0.4

85–86 Evaluate the limit by first recognizing the sum as a Riemann sum for a function defined on f0, 1g.

85. lim n l ` o n

i−1 S i 4 n5 1 i n2D 86. lim n l ` 1 n SÎ 1 n 1Î 2 n 1Î 3 n 1 ∙∙∙1Î n n D 87. Justify (3) for the case h , 0. 88. If f is continuous and t and h are differentiable functions, show that

dx y | d | hsxd tsxd f std dt −f shsxdd h9sxd 2 f stsxdd t9sxd 89. (a) Show that 1 < s1 1 x 3 < 1 1 x 3 for x > 0. (b) Show that 1 < y1 0 s1 1 x 3 dx < 1.25. 90. (a) Show that cossx 2d > cos x for 0 < x < 1. (b) Deduce that y | 0 cossx 2d dx > 1 | y6 | 2. 91. Show that 0 < y 10 5 x 2 x 4 1 x 2 1 1 dx < 0.1

by comparing the integrand to a simpler function.

92. Let

f sxd − 0 x 2 2 x 0 if x , 0 if 0 < x < 1 if 1 , x < 2 if x . 2
