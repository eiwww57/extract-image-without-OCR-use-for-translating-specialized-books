# 5.2 The Definite Integral

33. Find the exact area under the cosine curve y −cos x from x −0 to x −b, where 0 < b < y2. (Use a computer algebra system both to evaluate the sum and compute the limit.) In particular, what is the area if b −y2? 34. (a) Let An be the area of a polygon with n equal sides inscribed in a circle with radius r. By dividing the polygon into n congruent triangles with central angle 2yn, show that

An −1 2nr 2 sin 2 n

(b) Show that limn l ` An −r 2. [Hint: Use Equation 3.3.5.]

The Definite Integral

We saw in Section 5.1 that a limit of the form

1 | n l ` o | lim n

i−1 fsxi*d Dx −lim n l ` f fsx1*d Dx 1 fsx2*d Dx 1 ∙∙∙1 fsxn*d Dxg

arises when we compute an area. We also saw that it arises when we try to find the dis­ tance traveled by an object. It turns out that this same type of limit occurs in a wide vari­ety of situations even when f is not necessarily a positive function. In Chapters 6 and 8 we will see that limits of this type also arise in finding lengths of curves, volumes of solids, centers of mass, force due to water pressure, and work, as well as other quantities.

■ The Definite Integral We give limits of the form (1) a special name and notation.

2

y a fsxd dx −lim | b | n l ` o n

i−1 fsxi*d Dx

provided that this limit exists and gives the same value for all possible choices of sample points. If it does exist, we say that f is integrable on fa, bg.

The precise meaning of the limit that defines the integral is as follows:

For every number « . 0 there is an integer N such that Z y b a fsxd dx 2 o n

i−1 fsxi*d Dx Z , « for every integer n . N and for every choice of xi* in fxi21, xig.

NOTE 1 The symbol y was introduced by Leibniz and is called an integral sign. It is an elongated S and was chosen because an integral is a limit of sums. In the notation y b a fsxd dx, fsxd is called the integrand and a and b are called the limits of integration; a is the lower limit and b is the upper limit. For now, the symbol dx has no meaning by itself; y b a fsxd dx is all one symbol. The dx simply indicates that the independent vari­able is x. The procedure of calculating an integral is called integration. 5.2

Definition of a Definite Integral If f is a function defined for a < x < b, we divide the interval fa, bg into n subintervals of equal width Dx −sb 2 adyn. We let x0 s−ad, x1, x2, . . . , xn s−bd be the endpoints of these subintervals and we let x1*, x2*, . . . , xn* be any sample points in these subintervals, so xi* lies in the ith subinterval fxi21, xig. Then the definite integral of f from a to b is

NOTE 2 The definite integral y b a fsxd dx is a number; it does not depend on x. In fact, we could use any letter in place of x without changing the value of the integral:

y | a fsxd dx −y | b | a fstd dt −y | b | b a fsrd dr

NOTE 3 The sum o n

i−1 fsxi*d Dx

that occurs in Definition 2 is called a Riemann sum after the German mathematician Bernhard Riemann (1826 –1866). So Definition 2 says that the definite integral of an integrable function can be approximated to within any desired degree of accuracy by a Riemann sum. We know that if f happens to be positive, then the Riemann sum can be interpreted as a sum of areas of approximating rectangles (see Figure 1). By comparing Definition 2 with the definition of area in Section 5.1, we see that the definite integral y b a fsxd dx can be interpreted as the area under the curve y −fsxd from a to b. (See Figure 2.)

xi* 0 y

x a Îx y=ƒ

0 y

b | a | b | x

FIGURE 1 If f sxd > 0, the Riemann sum o f sxi*d Dx is the sum of areas of rectangles. FIGURE 2 If f sxd > 0, the integral y b a fsxd dx is the area under the curve y −f sxd from a to b.

If f takes on both positive and negative values, as in Figure 3, then the Riemann sum is the sum of the areas of the rectangles that lie above the x-axis and the negatives of the areas of the rectangles that lie below the x-axis (the areas of the blue rectangles minus the areas of the gold rectangles). When we take the limit of such Riemann sums, we get the situation illustrated in Figure 4. A definite integral can be interpreted as a net area, that is, a difference of areas: y b a fsxd dx −A1 2 A2

where A1 is the area of the region above the x-axis and below the graph of f, and A2 is the area of the region below the x-axis and above the graph of f.

0 y=ƒ y

a | b | x y=ƒ y

0 | a | b | x

FIGURE 3 o f sxi*d Dx is an approximation to the net area. FIGURE 4 y b a fsxd dx is the net area. Riemann Bernhard Riemann received his Ph.D. under the direction of the legendary Gauss at the University of Göttingen and remained there to teach. Gauss, who was not in the habit of praising other mathematicians, spoke of Riemann’s “creative, active, truly mathematical mind and gloriously fertile originality.” The definition (2) of an integral that we use is due to Riemann. He also made major contributions to the theory of functions of a complex variable, mathematical physics, number theory, and the foundations of geometry. Riemann’s broad concept of space and geometry turned out to be the right setting, 50 years later, for Einstein’s general relativity theory. Riemann’s health was poor throughout his life, and he died of tuberculosis at the age of 39.

EXAMPLE 1 Evaluate the Riemann sum for fsxd −x 3 2 6x, 0 < x < 3, with n −6 subintervals and taking the sample endpoints to be right endpoints.

SOLUTION With n −6 subintervals, the interval width is Dx −s3 2 0dy6 −1 2 and the right endpoints are

x1 −0.5 x2 −1.0 x3 −1.5 x4 −2.0 x5 −2.5 x6 −3.0 So the Riemann sum is

R6 −o 6

i−1 fsxid Dx

−fs0.5d Dx 1 fs1.0d Dx 1 fs1.5d Dx 1 fs2.0d Dx 1 fs2.5d Dx 1 fs3.0d Dx −1 2s22.875 2 5 2 5.625 2 4 1 0.625 1 9d

−23.9375

Notice that f is not a positive function and so the Riemann sum does not represent a sum of areas of rectangles. But it does represent the sum of the areas of the blue rectangles (above the x-axis) minus the sum of the areas of the gold rectangles (below the x-axis) in Figure 5. n

NOTE 4 Although we have defined y b a fsxd dx by dividing fa, bg into subintervals of equal width, there are situations in which it is advantageous to work with subintervals of unequal width. For instance, in Exercise 5.1.12, NASA provided velocity data at times that were not equally spaced, but we were still able to estimate the distance traveled. And there are methods for numerical integration that take advantage of unequal subintervals. If the subinterval widths are Dx1, Dx2, . . . , Dxn, we have to ensure that all these widths approach 0 in the limiting process. This happens if the largest width, max Dxi, approaches 0. So in this case the definition of a definite integral becomes

y b a fsxd dx − | max Dxi l 0 o | lim n

i−1 fsxi*d Dxi

We have defined the definite integral for an integrable function, but not all functions are integrable (see Exercises 81–82). The following theorem shows that the most commonly occurring functions are in fact integrable. The theorem is proved in more advanced courses.

3 Theorem If f is continuous on fa, bg, or if f has only a finite number of jump discontinuities, then f is integrable on fa, bg; that is, the definite integral yb a fsxd dx exists.

If f is integrable on fa, bg, then the limit in Definition 2 exists and gives the same value no matter how we choose the sample points xi*. To simplify the calculation of the integral we often take the sample points to be right endpoints. Then xi* −xi and the definition of an integral simplifies as follows. FIGURE 5 0 y

3 x 5 y=˛-6x

4 Theorem If f is integrable on fa, bg, then

y a fsxd dx −lim | b | nl` o n

i−1 fsxid Dx

where Dx −b 2 a n and xi −a 1 i Dx

EXAMPLE 2 Express

lim n l ` o n

i−1 sx i 3 1 xi sin xid Dx

as an integral on the interval f0, g. SOLUTION Comparing the given limit with the limit in Theorem 4, we see that they will be identical if we choose fsxd −x 3 1 x sin x. We are given that a −0 and b −. Therefore, by Theorem 4 we have

lim n l ` o n

i−1 sx i 3 1 xi sin xid Dx −y 0 sx 3 1 x sin xd dx n

Later, when we apply the definite integral to physical situations, it will be important to recognize limits of sums as integrals, as we did in Example 2. When Leibniz chose the notation for an integral, he chose the ingredients as reminders of the limiting process. In general, when we write

lim n l ` o n

i−1 fsx i*d Dx −y b a fsxd dx

we replace lim o by y, xi* by x, and Dx by dx.

■ Evaluating Definite Integrals In order to use a limit to evaluate a definite integral, we need to know how to work with sums. The following four equations give formulas for sums of powers of positive integers. Equation 6 may be familiar to you from a course in algebra. Equations 7 and 8 were discussed in Section 5.1 and are proved in Appendix E.

Sums of Powers

5 o n

i−1 1 −n

6 o n

i−1 i −nsn 1 1d 2

7 o n

i−1 i 2 −nsn 1 1ds2n 1 1d 6

8 o n

i−1 i 3 −F nsn 1 1d 2 G 2

The remaining formulas are simple rules for working with sigma notation:

Properties of Sums

9 o n

i−1 cai −c o n

i−1 ai

10 o n

i−1 sai 1 bid −o n

i−1 ai 1 o n

i−1 bi

11 o n

i−1 sai 2 bid −o n

i−1 ai 2 o n

i−1 bi Formulas 9 –11 are proved by writing out each side in expanded form. The left side of Equation 9 is ca1 1 ca2 1 ∙∙∙1 can The right side is csa1 1 a2 1 ∙∙∙1 and These are equal by the distributive property. The other formulas are discussed in Appendix E. In the next example we calculate a definite integral of the function f from Example 1.

EXAMPLE 3 Evaluate y | 0 sx 3 2 6xd dx. | 3 SOLUTION We use Theorem 4. We have fsxd −x 3 2 6x, a −0, b −3, and Dx −b 2 a n −3 2 0 n −3 n Then the endpoints of the subintervals are x0 −0, x1 −0 1 1s3ynd −3yn, x2 −0 1 2s3ynd −6yn, x3 −0 1 3s3ynd −9yn, and in general, xi −0 1 iS 3 nD −3i n Thus

y | 0 sx 3 2 6xd dx −lim | 3 | n l ` o | n i−1 fsxid Dx −lim n l ` o n

i−1 fS 3i nD 3 n

−lim n l ` 3 n o n

i−1 FS 3i nD 3 2 6S 3i nDG  (Equation 9 with c −3yn)

−lim n l ` 3 n o n

i−1 F 27 n 3 i 3 2 18 n iG −lim n l ` F 81 n 4 o n

i−1 i 3 2 54 n 2 o n

i−1 iG (Equations 11 and 9)

−lim n l ` H 81 n 4 F nsn 1 1d 2 G 2 2 54 n 2 nsn 1 1d 2 J (Equations 8 and 6) −lim n l ` F 81 4 S1 1 1 nD 2 2 27S1 1 1 nDG −81 4 2 27 −2 27 4 −26.75 This integral can’t be interpreted as an area because f takes on both positive and negative values. But it can be interpreted as the difference of areas A1 2 A2 , where A1 and A2 are shown in Figure 6. n In the sum, n is a constant (unlike i ), so we can move 3yn in front of the o sign.

A™ A¡ 0 y

3 x 5 y=˛-6x

FIGURE 6 y 3 0 sx3 2 6xd dx −A1 2 A2 −26.75

Figure 7 illustrates the calculation in Example 3 by showing the positive and negative terms in the right Riemann sum Rn for n −40. The values in the table show the Riemann sums approaching the exact value of the integral, 26.75, as n l `.

0 y

3 x 5 y=˛-6x n Rn

40 26.3998 100 26.6130 500 26.7229 1000 26.7365 5000 26.7473

A much simpler method (made possible by the Fundamental Theorem of Calculus) for evaluating integrals like the one in Example 3 will be given in Section 5.3.

EXAMPLE 4 (a) Set up an expression for y 3 1 e x dx as a limit of sums. (b) Use a computer algebra system to evaluate the expression.

SOLUTION (a) Here we have fsxd −e x, a −1, b −3, and

Dx −b 2 a n −2 n

So x0 −1, x1 −1 1 2yn, x2 −1 1 4yn, x3 −1 1 6yn, and

xi −1 1 2i n

From Theorem 4, we get

y | 1 e x dx −lim | 3 | n l ` o | n i−1 fsxid Dx

−lim n l ` o n

i−1 fS1 1 2i nD 2 n

−lim n l ` 2 n o n

i−1 e112iyn

(b) If we ask a computer algebra system to evaluate the sum and simplify, we obtain

o n

i−1 e 112iyn −e s3n12dyn 2 e sn12dyn e 2yn 2 1

Now we ask the computer algebra system to evaluate the limit:

y | 1 e x dx −lim | 3 | n l ` 2 n e s3n12dyn 2 e sn12dyn e 2yn 2 1 −e 3 2 e n FIGURE 7 R40 < 26.3998

Because f sxd −e x is positive, the integral in Example 4 represents the area shown in Figure 8.

x y

0 1 3 10 y=´

FIGURE 8

A computer algebra system is able to find an explicit expression for this sum because it is a geometric series. The limit could be found using l’Hospital’s Rule.

EXAMPLE 5 Evaluate the following integrals by interpreting each in terms of areas. (a) y 1 0 s1 2 x 2 dx (b) y 3 0 sx 2 1d dx

SOLUTION (a) Since fsxd −s1 2 x 2 > 0, we can interpret this integral as the area under the curve y −s1 2 x 2 from 0 to 1. But, because y 2 −1 2 x 2, we get x 2 1 y 2 −1, which shows that the graph of f is the quarter-circle with radius 1 in Figure 9. Therefore

y 0 s1 2 x 2 dx −1 | 1 | 4 s1d2 − 4 (In Section 7.3 we will be able to prove that the area of a circle of radius r is r 2.) (b) The graph of y −x 2 1 is the line with slope 1 shown in Figure 10. We compute the integral as the difference of the areas of the two triangles:

y 3 0 sx 2 1d dx −A1 2 A2 −1 | 2s2 ∙ 2d 2 1 | 2s1 ∙ 1d −1.5 n

■ The Midpoint Rule We often choose the sample point xi* to be the right endpoint of the ith subinterval because it is convenient for computing the limit. But if the purpose is to find an approximation to an integral, it is usually better to choose xi* to be the midpoint of the interval, which we denote by xi. Any Riemann sum is an approximation to an integral, but if we use midpoints we get the following approximation.

Midpoint Rule y b

a fsxd dx < o n

i−1 fsxid Dx −Dx f fsx1d 1 ∙∙∙1 fsxndg

where Dx −b 2 a n

and xi −1 2sxi21 1 xid −midpoint of fxi21, xig

EXAMPLE 6 Use the Midpoint Rule with n −5 to approximate y 2 1 1 x dx.

SOLUTION The endpoints of the five subintervals are 1, 1.2, 1.4, 1.6, 1.8, and 2.0, so the midpoints are 1.1, 1.3, 1.5, 1.7, and 1.9. (See Figure 11.) The width of the subintervals is Dx −s2 2 1dy5 −1 5, so the Midpoint Rule gives

y | 1 1 | 2 x dx < Dx f fs1.1d 1 fs1.3d 1 fs1.5d 1 fs1.7d 1 fs1.9dg

−1 5 S 1 1.1 1 1 1.3 1 1 1.5 1 1 1.7 1 1 1.9D < 0.691908 x y

1 0 1 y= 1-≈ or ≈+¥=1 œ„„„„„

FIGURE 9

x y

1 0

_1 3 y=x-1

A¡ (3, 2)

A™

FIGURE 10

1 | 2 | x Îx=0.2

1.2 | 1.4 | 1.6 | 1.8 1.1 | 1.3 | 1.5 | 1.7 | 1.9 FIGURE 11 The endpoints and midpoints of the subintervals used in Example 6

Since fsxd −1yx . 0 for 1 < x < 2, the integral represents an area, and the approximation given by the Midpoint Rule is the sum of the areas of the rectangles shown in Figure 12. n

At the moment we don’t know how accurate the approximation in Example 6 is, but in Section 7.7 we will learn a method for estimating the error involved in using the Midpoint Rule. At that time we will discuss other methods for approximating definite integrals. If we apply the Midpoint Rule to the integral in Example 3, we get the picture in Fig­ ure 13. The approximation M40 < 26.7563 is much closer to the true value 26.75 than the right endpoint approximation, R40 < 26.3998, shown in Figure 7.

0 y

3 x 5 y=˛-6x

■ Properties of the Definite Integral When we defined the definite integral y b a fsxd dx, we implicitly assumed that a , b. But the definition as a limit of Riemann sums makes sense even if a . b. Notice that if we interchange a and b, then Dx changes from sb 2 adyn to sa 2 bdyn. Therefore

y | b fsxd dx −2y | a | b a fsxd dx

If a −b, then Dx −0 and so

y a a fsxd dx −0

We now develop some basic properties of integrals that will help us to evaluate integrals in a simple manner. We assume that f and t are continuous functions.

Properties of the Integral 1. y b a c dx −csb 2 ad, where c is any constant 2. y a f fsxd 1 tsxdg dx −y | b | b a fsxd dx 1 y b a tsxd dx 3. y | a cfsxd dx −c y | b | b a fsxd dx, where c is any constant 4. y a f fsxd 2 tsxdg dx −y | b | b a fsxd dx 2 y b a tsxd dx 0 x y

1 2 y= 1 x

FIGURE 12

FIGURE 13 M40 < 26.7563

Property 1 says that the integral of a constant function fsxd −c is the constant times the length of the interval. If c . 0 and a , b, this is to be expected because csb 2 ad is the area of the shaded rectangle in Figure 14.

0 y

a | b | x c y=c

area=c(b-a)

Property 2 says that the integral of a sum is the sum of the integrals. For positive functions it says that the area under f 1 t is the area under f plus the area under t. Figure 15 helps us understand why this is true: in view of how graphical addition works, the corresponding vertical line segments have equal height. In general, Property 2 follows from Theorem 4 and the fact that the limit of a sum is the sum of the limits:

y b a f fsxd 1 tsxdg dx −lim n l ` o n

i−1 f fsxid 1 tsxidg Dx

−lim n l ` Fo n

i−1 fsxid Dx 1 o n

i−1 tsxid DxG −lim n l ` o n

i−1 fsxid Dx 1 lim n l ` o n

i−1 tsxid Dx

−y | a fsxd dx 1 y | b | b a tsxd dx

Property 3 can be proved in a similar manner and says that the integral of a constant times a function is the constant times the integral of the function. In other words, a constant (but only a constant) can be taken in front of an integral sign. Property 4 is proved by writing f 2 t −f 1 s2td and using Properties 2 and 3 with c −21.

EXAMPLE 7 Use the properties of integrals to evaluate y 1 0 s4 1 3x 2d dx.

SOLUTION Using Properties 2 and 3 of integrals, we have

y 1 0 s4 1 3x 2d dx −y 1 0 4 dx 1 y 1 0 3x 2 dx −y 1 0 4 dx 1 3 y 1 0 x 2 dx

We know from Property 1 that y 1 0 4 dx −4s1 2 0d −4

and we found in Example 5.1.2 that y 1 0 x 2 dx −1 3. So

y 1 0 s4 1 3x 2d dx −y 1 0 4 dx 1 3 y 1 0 x 2 dx

−4 1 3 ∙ 1 | 3 −5 |  n FIGURE 14 y b a c dx −csb 2 ad

y

0 | a | b | x f g f+g

FIGURE 15 y b a f fsxd 1 tsxdgdx − y | a fsxddx 1 y | b | b a tsxddx

Property 3 seems intuitively reasonable because we know that multiplying a function by a positive number c stretches or shrinks its graph vertically by a factor of c. So it stretches or shrinks each approximating rectangle by a factor of c and therefore it has the effect of multiplying the area by c.

The next property tells us how to combine integrals of the same function over adjacent intervals.

5. | y | c a fsxd dx 1 y c fsxd dx −y | b | a fsxd dx | b

This is not easy to prove in general, but for the case where fsxd > 0 and a , c , b Property 5 can be seen from the geometric interpretation in Figure 16: the area under y −fsxd from a to c plus the area from c to b is equal to the total area from a to b.

EXAMPLE 8 If it is known that y10 0 fsxd dx −17 and y8 | 0 fsxd dx −12, find y10 | 8 fsxd dx. SOLUTION By Property 5, we have

y | 0 fsxd dx 1 y | 8 | 8 fsxd dx −y | 10 | 10 0 fsxd dx

so y | 8 fsxd dx −y | 10 | 0 fsxd dx 2 y | 10 | 8 0 fsxd dx −17 2 12 −5 n

Properties 1–5 are true whether a , b, a −b, or a . b. The following properties, in which we compare sizes of functions and sizes of integrals, are true only if a < b.

Comparison Properties of the Integral 6. If fsxd > 0 for a < x < b, then y b a fsxd dx > 0. 7. If fsxd > tsxd for a < x < b, then y b a fsxd dx > y b a tsxd dx.

8. If m < fsxd < M for a < x < b, then msb 2 ad < y b a fsxd dx < Msb 2 ad

If fsxd > 0, then y b a fsxd dx represents the area under the graph of f, so the geometric interpretation of Property 6 is simply that areas are positive. (It also follows directly from the definition because all the quantities involved are positive.) Property 7 says that a bigger function has a bigger integral. It follows from Properties 6 and 4 because f 2 t > 0. Property 8 is illustrated by Figure 17 for the case where fsxd > 0. If f is continuous, we could take m and M to be the absolute minimum and maximum values of f on the inter­- val fa, bg. In this case Property 8 says that the area under the graph of f is greater than the area of the rectangle with height m and less than the area of the rectangle with height M.

PROOF OF PROPERTY 8 Since m < fsxd < M, Property 7 gives y | a m dx < y | b | a fsxd dx < y | b | b a M dx

Using Property 1 to evaluate the integrals on the left and right sides, we obtain msb 2 ad < y b a fsxd dx < Msb 2 ad ■

Property 8 is useful when all we want is a rough estimate of the size of an integral with­out going to the bother of using the Midpoint Rule. 0 y

a | c | b | x y=ƒ

FIGURE 16

0 y

m M

a | b | x y=ƒ

FIGURE 17

EXAMPLE 9 Use Property 8 to estimate y 1 0 e2x 2 dx.

SOLUTION Because fsxd −e2x 2 is a decreasing function on f0, 1g, its absolute maximum value is M −fs0d −1 and its absolute minimum value is m −fs1d −e21. Thus, by Property 8, e21s1 2 0d < y 1 0 e2x 2 dx < 1s1 2 0d

or e21 < y 1 0 e2x 2dx < 1 Since e21 < 0.3679, we can write 0.367 < y 1 0 e2x 2 dx < 1 n

The result of Example 9 is illustrated in Figure 18. The integral is greater than the area of the lower rectangle and less than the area of the square. y

x 1 0 1 y=1

y=e–x2

y=1/e

FIGURE 18

5.2 Exercises

1. Evaluate the Riemann sum for f sxd −x 2 1, 26 < x < 4, with five subintervals, taking the sample points to be right endpoints. Explain, with the aid of a diagram, what the Riemann sum represents. 2. If fsxd −cos x 0 < x < 3y4 evaluate the Riemann sum with n −6, taking the sample points to be left endpoints. (Give your answer correct to six decimal places.) What does the Riemann sum represent? Illustrate with a diagram. 3. If f sxd −x 2 2 4, 0 < x < 3, evaluate the Riemann sum with n −6, taking the sample points to be midpoints. What does the Riemann sum represent? Illustrate with a diagram. 4. (a) Evaluate the Riemann sum for f sxd −1yx, 1 < x < 2, with four terms, taking the sample points to be right endpoints. (Give your answer correct to six decimal places.) Explain what the Riemann sum represents with the aid of a sketch. (b) Repeat part (a) with midpoints as the sample points. 5. The graph of a function f is given. Estimate y 10 0 f sxd dx using five subintervals with (a) right endpoints, (b) left endpoints, and (c) midpoints.

x y

0 1

1 6. The graph of a function t is shown. Estimate y4 22 tsxd dx with six subintervals using (a) right endpoints, (b) left endpoints, and (c) midpoints.

x y

0 1

1

7. A table of values of an increasing function f is shown. Use the table to find lower and upper estimates for y 30 10 f sxd dx.

x | 10 | 14 | 18 | 22 | 26 | 30

fsxd | 212 | 26 | 22 | 1 | 3 | 8

8. The table gives the values of a function obtained from an experiment. Use them to estimate y 9 3 f sxd dx using three equal subintervals with (a) right endpoints, (b) left end­points, and (c) midpoints. If the function is known to be an increasing function, can you say whether your estimates are less than or greater than the exact value of the integral?

x | 3 | 4 | 5 | 6 | 7 | 8 | 9

fsxd | 23.4 | 22.1 | 20.6 | 0.3 | 0.9 | 1.4 | 1.8

23–24 Show that the definite integral is equal to limn l ` Rn and then evaluate the limit.

23. y 4 0 sx 2 x 2d dx, Rn −4 n o n

i−1 F 4 i n 2 16 i 2 n2 G 24. y 3 1 sx 3 1 5x 2d dx, Rn −2 n o n

i−1 F6 1 26 i n 1 32 i 2 n2 1 8 i 3 n3G

25–26 Express the integral as a limit of Riemann sums using right endpoints. Do not evaluate the limit. 25. y 3 1 s4 1 x2 dx

26. y 5 2 Sx 2 1 1 xD dx

27–34 Use the form of the definition of the integral given in Theorem 4 to evaluate the integral. 27. y 2 0 3x dx 28. y 3 0 x 2 dx

29. y 3 0 s5x 1 2d dx 30. y 4 0 s6 2 x 2d dx

31. y 5 1 s3x 2 1 7xd dx 32. y 2 21 s4x 2 1 x 1 2d dx

33. y 1 0 sx 3 2 3x 2d dx 34. y 2 0 s2x 2 x 3d dx

35. The graph of f is shown. Evaluate each integral by inter-­ preting it in terms of areas. (a) y 2 0 f sxd dx (b) y 5 0 f sxd dx

(c) y 7 5 f sxd dx (d) y 7 3 f sxd dx

(e) y 7 3 | f sxd| dx (f ) y 0 2 f sxd dx

x y

0 2

2 | 4 | 6 | 8 y=ƒ 9–10 Use the Midpoint Rule with n −4 to approximate the integral. 9. y 8 0 x 2 dx 10. y 2 0 s8x 1 3d dx

11–14 Use the Midpoint Rule with the given value of n to approximate the integral. Round the answer to four decimal places. 11. y 3 0 esx dx, n −6 12. y 1 0 sx 3 1 1 dx, n −5

13. y 3 1 x x 2 1 8 dx, n −5 14. y 0 x sin2x dx, n −4

15. Use a computer algebra system that evaluates midpoint approximations and graphs the corresponding rectangles (use RiemannSum or middlesum and middlebox commands in Maple) to check the answer to Exercise 13 and illustrate with a graph. Then repeat with n −10 and n −20.

16. Use a computer algebra system to compute the left and right Riemann sums for the function f sxd −xysx 1 1d on the interval f0, 2g with n −100. Explain why these estimates show that

0.8946 , y 2 0 x x 1 1 dx , 0.9081

17. Use a calculator or computer to make a table of values of right Riemann sums Rn for the integral y 0 sin x dx with n −5, 10, 50, and 100. What value do these numbers appear to be approaching?

18. Use a calculator or computer to make a table of values of left and right Riemann sums Ln and Rn for the integral y2 0 e2x 2 dx with n −5, 10, 50, and 100. Between what two numbers must the value of the integral lie? Can you make a similar statement for the integral y2 21 e2x 2 dx ? Explain.

19–22 Express the limit as a definite integral on the given interval.

19. lim n l ` o n

i−1 e xi 1 1 xi Dx, f0, 1g

20. lim n l ` o n

i−1 xis1 1 x 3 | i Dx, | f2, 5g

21. lim n l ` o n

i−1 f5sxi*d3 2 4xi*g Dx, f2, 7]

22. lim n l ` o n

i−1 xi* sxi*d2 1 4 Dx, f1, 3g

36. The graph of t consists of two straight lines and a semi­- circle. Evaluate each integral by interpreting it in terms of areas. (a) y 2 0 tsxd dx (b) y 6 2 tsxd dx (c) y 7 0 tsxd dx

x y

0 2

4 7 4 y=©

37–38 (a) Use the form of the definition of the integral given in Theorem 4 to evaluate the given integral. (b) Confirm your answer to part (a) graphically by interpreting the integral in terms of areas. 37. y 3 0 4x dx 38. y 21 (2 2 1 | 4 | 2 x) dx

39–40 (a) Find an approximation to the integral using a Riemann sum with right endpoints and n −8. (b) Draw a diagram like Figure 3 to illustrate the approximation in part (a). (c) Use Theorem 4 to evaluate the integral. (d) Interpret the integral in part (c) as a difference of areas and illustrate with a diagram like Figure 4. 39. y 8 0 s3 2 2xd dx 40. y 4 0 sx 2 2 3xd dx

41–46 Evaluate the integral by interpreting it in terms of areas. 41. y 5 22 s10 2 5xd dx 42. y 3 21 s2x 2 1d dx

43. y 3 24 | | 1 | 2 x| dx 44. y 1 0 | 2x 2 1| dx

45. y 0 23 (1 1 s9 2 x 2 ) dx 46. y 24 (2x 2 s16 2 x 2 | 4 | ) dx

47. Prove that y b a x dx −b 2 2 a 2 2 .

48. Prove that y b a x 2 dx −b 3 2 a 3 3 . 49–50 Express the integral as a limit of sums. Then evaluate, using a computer algebra system to find both the sum and the limit. 49. y 0 sin 5x dx 50. y 10 2 x 6 dx

51. Evaluate y 1 1 s1 1 x 4 dx.

52. Given that y 0 sin4 x dx −3 8, what is y 0 sin4 d ?

53. In Example 5.1.2 we showed that y 0 x 2 dx −1 | 1 | 3. Use this fact and the properties of integrals to evaluate y 1 0 s5 2 6x 2d dx.

54. Use the properties of integrals and the result of Example 4 to evaluate y | 1 s2e x 2 1d dx. | 3 55. Use the result of Example 4 to evaluate y 3 1 e x12 dx. 56. Use the result of Exercise 47 and the fact that y y2 0 cos x dx −1 (from Exercise 5.1.33), together with the properties of integrals, to evaluate y y2 0 s2 cos x 2 5xd dx. 57. Write as a single integral in the form yb a f sxd dx :

y | 22 f sxd dx 1 y | 2 | 2 f sxd dx 2 y | 5 | 21 22 f sxd dx

58. If y | 2 f sxd dx −7.3 and y | 8 | 2 f sxd dx −5.9, find y | 4 | 4 f sxd dx. | 8 59. If y | 0 f sxd dx −37 and y | 9 | 0 tsxd dx −16, find | 9

y 9 0 f2 f sxd 1 3tsxdg dx

60. Find y | 0 f sxd dx if | 5 f sxd −H 3 for x , 3 x for x > 3

61. For the function f whose graph is shown, list the following quantities in increasing order, from smallest to largest, and explain your reasoning. (A)	y | 0 f sxd dx | 8 | (B)	y | 0 f sxd dx | 3 | (C)	y | 3 f sxd dx | 8 (D)	y | 4 f sxd dx | 8 | (E) f 9s1d y

0 x 2

5

75–76 Use properties of integrals, together with Exercises 47 and 48, to prove the inequality. 75. y 3 1 sx 4 1 1 dx > 26 3 76. y y2 0 x sin x dx < 2 8

77. Which of the integrals y 1 arctan x dx, y | 2 | 1 arctan sx dx, and | 2 y 2 1 arctanssin xd dx has the largest value? Why? 78. Which of the integrals y 0 cossx 2d dx, y | 0.5 | 0 cos sx dx is larger? | 0.5 Why?

79. Prove Property 3 of integrals.

80. (a) For the function f shown in the graph, verify graphically that the following inequality holds:

uy | a f sxd dx u < y | b | a | f sxd| dx | b

a | 0 | b | x y

f

(b) Prove that the inequality from part (a) holds for any function f that is continuous on [a, b]. (c) Show that

uy | a f sxd sin 2x dx u < y | b | a | f sxd| dx | b

81. Let f sxd −0 if x is any rational number and f sxd −1 if x is any irrational number. Show that f is not integrable on f0, 1g.

82. Let f s0d −0 and f sxd −1yx if 0 , x < 1. Show that f is not integrable on f0, 1g. [Hint: Show that the first term in the Riemann sum, f sx1*d Dx, can be made arbitrarily large.]

83–84 Express the limit as a definite integral.

83. lim n l ` o n

i−1 i 4 n 5 [Hint: Consider f sxd −x 4.]

84. lim n l ` 1 n o n

i−1 1 1 1 siynd2

85. Find y 2 1 x 22 dx. Hint: Choose xi* to be the geometric mean of xi21 and xi (that is, xi* −sxi21xi ) and use the identity

1 msm 1 1d −1 m 2 1 m 1 1 62. If Fsxd −y x 2 f std dt, where f is the function whose graph is given, which of the following values is largest? (A)	Fs0d | (B)	Fs1d | (C)	Fs2d (D)	Fs3d (E)	Fs4d

y

0 | 1 | 2 | 3 | 4 | t y=f(t)

63. Each of the regions A, B, and C bounded by the graph of f and the x-axis has area 3. Find the value of y 2 24 f f sxd 1 2x 1 5g dx

y

_4 | _2 | 0 | 2 | x A B C

64. Suppose f has absolute minimum value m and absolute maximum value M. Between what two values must y 2 0 f sxd dx lie? Which property of integrals allows you to make your conclusion? 65–68 Use the properties of integrals to verify the inequality without evaluating the integrals. 65. y 4 0 sx 2 2 4x 1 4d dx > 0

66. y 1 0 s1 1 x 2 dx < y 1 0 s1 1 x dx

67. 2 < y 1 21 s1 1 x 2 dx < 2s2

68. | 12 < y | y6 sin x dx < s3 | y3 12

69–74 Use Property 8 of integrals to estimate the value of the integral. 69. y 1 0 x3 dx 70. y 3 0 1 x 1 4 dx 71. y y3 y4 tan x dx 72. y 2 0 sx 3 2 3x 1 3d dx

73. y 2 0 xe2x dx 74. y 2 sx 2 2 sin xd dx

1. (a) Draw the line y −2t 1 1 and use geometry to find the area under this line, above the t-axis, and between the vertical lines t −1 and t −3. (b) If x . 1, let Asxd be the area of the region that lies under the line y −2t 1 1 between t −1 and t −x. Sketch this region and use geometry to find an expression for Asxd. (c) Differentiate the area function Asxd. What do you notice? 2. (a) If x > 21, let

Asxd −y x 21 s1 1 t 2d dt

Asxd represents the area of a region. Sketch that region. (b) Use the result of Exercise 5.2.48 to find an expression for Asxd. (c) Find A9sxd. What do you notice? (d) If x > 21 and h is a small positive number, then Asx 1 hd 2 Asxd represents the area of a region. Describe and sketch the region. (e) Draw a rectangle that approximates the region in part (d). By comparing the areas of these two regions, show that

Asx 1 hd 2 Asxd h < 1 1 x 2

(f ) Use part (e) to give an intuitive explanation for the result of part (c). 3. (a) Draw the graph of the function f sxd −cossx 2d in the viewing rectangle f0, 2g by f21.25, 1.25g. (b) If we define a new function t by

tsxd −y x 0 cosst 2d dt

then tsxd is the area under the graph of f from 0 to x [until f sxd becomes negative, at which point tsxd becomes a difference of areas]. Use part (a) to determine the value of x at which tsxd starts to decrease. [Unlike the integral in Problem 2, it is impossible to evaluate the integral defining t to obtain an explicit expression for tsxd.] (c) Use the integration command on a calculator or computer to estimate ts0.2d, ts0.4d, ts0.6d, . . . , ts1.8d, ts2d. Then use these values to sketch a graph of t. (d) Use your graph of t from part (c) to sketch the graph of t9 using the interpretation of t9sxd as the slope of a tangent line. How does the graph of t9 compare with the graph of f? 4. Suppose f is a continuous function on the interval fa, bg and we define a new function t by the equation

tsxd −y x a f std dt

Based on your results in Problems 1– 3, conjecture an expression for t9sxd. ; DISCOVERY PROJECT AREA FUNCTIONS
