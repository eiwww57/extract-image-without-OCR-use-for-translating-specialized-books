# 11.11 Applications of Taylor Polynomials

Applications of Taylor Polynomials

In this section we explore two types of applications of Taylor polynomials. First we look at how they are used to approximate functions –– computer scientists employ them because polynomials are the simplest of functions. Then we investigate how physicists and engineers use them in such fields as relativity, optics, blackbody radiation, electric dipoles, the velocity of water waves, and building highways across a desert.

■ Approximating Functions by Polynomials Suppose that fsxd is equal to the sum of its Taylor series at a:

fsxd −o `

n−0 f sndsad n! sx 2 adn 11.11 WRITING PROJECT HOW NEWTON DISCOVERED THE BINOMIAL SERIES

The Binomial Theorem, which gives the expansion of sa 1 bdk, was known to Chinese mathe­maticians many centuries before the time of Newton for the case where the exponent k is a positive integer. In 1665, when he was 22, Newton was the first to discover the infinite series expansion of sa 1 bdk when k is a fractional exponent (positive or negative). He didn’t publish his discovery, but he stated it and gave examples of how to use it in a letter (now called the epistola prior) dated June 13, 1676, that he sent to Henry Oldenburg, secretary of the Royal Society of London, to transmit to Leibniz. When Leibniz replied, he asked how Newton had discovered the binomial series. Newton wrote a second letter, the epistola posterior of October 24, 1676, in which he explained in great detail how he arrived at his discovery by a very indirect route. He was investigating the areas under the curves y −s1 2 x 2d ny2 from 0 to x for n −0, 1, 2, 3, 4, . . . . These are easy to calculate if n is even. By observing patterns and interpolating, Newton was able to guess the answers for odd values of n. Then he realized he could get the same answers by expressing s1 2 x 2d ny2 as an infinite series. Write an essay on Newton’s discovery of the binomial series. Start by giving the statement of the binomial series in Newton’s notation (see the epistola prior on page 285 of [4] or page 402 of [2]). Explain why Newton’s version is equivalent to Theorem 11.10.17. Then read Newton’s epistola posterior (page 287 in [4] or page 404 in [2]) and explain the patterns that Newton discovered in the areas under the curves y −s1 2 x 2d ny2. Show how he was able to guess the areas under the remaining curves and how he verified his answers. Finally, explain how these discoveries led to the binomial series. The books by Edwards [1] and Katz [3] contain commentaries on Newton’s letters.

1. C. H. Edwards, Jr., The Historical Development of the Calculus (New York: Springer- Verlag, 1979), pp. 178–87.

2. Jahn Fauvel and Jeremy Gray, eds., The History of Mathematics: A Reader (Basingstoke, UK: MacMillan Education, 1987).

3. Victor Katz, A History of Mathematics: An Introduction, 3rd ed. (Boston: Addison- Wesley, 2009), pp. 543–82.

4. D. J. Struik, ed., A Source Book in Mathematics, 1200–1800 (Cambridge, MA: Harvard University Press, 1969).

In Section 11.10 we introduced the notation Tnsxd for the nth partial sum of this series and called it the nth-degree Taylor polynomial of f at a. Thus

Tnsxd −o n

i−0 f sidsad i! sx 2 adi

−fsad 1 f9sad 1! sx 2 ad 1 f 0sad 2! sx 2 ad2 1 ∙∙∙1 f sndsad n! sx 2 adn

Since f is the sum of its Taylor series, we know that Tnsxd l fsxd as n l ` and so Tn can be used as an approximation to f: fsxd < Tnsxd. Notice that the first-degree Taylor polynomial

T1sxd −fsad 1 f9sadsx 2 ad

is the same as the linearization of f at a that we discussed in Section 3.10. Notice also that T1 and its derivative have the same values at a that f and f9 have. In general, it can be shown that the derivatives of Tn at a agree with those of f up to and including derivatives of order n. To illustrate these ideas let’s take another look at the graphs of y −e x and its first few Taylor polynomials, as shown in Figure 1. The graph of T1 is the tangent line to y −e x at s0, 1d; this tangent line is the best linear approximation to e x near s0, 1d. The graph of T2 is the parabola y −1 1 x 1 x 2y2, and the graph of T3 is the cubic curve y −1 1 x 1 x 2y2 1 x 3y6, which is a closer fit to the exponential curve y −e x than T2. The next Taylor polynomial T4 would be an even better approximation, and so on. The values in the table give a numerical demonstration of the convergence of the Taylor polynomials Tnsxd to the function y −e x. We see that when x −0.2 the convergence is very rapid, but when x −3 it is somewhat slower. In fact, the farther x is from 0, the more slowly Tnsxd converges to e x. When using a Taylor polynomial Tn to approximate a function f, we have to ask the ques­tions: How good an approximation is it? How large should we take n to be in order to achieve a desired accuracy? To answer these questions we need to look at the absolute value of the remainder: |Rnsxd| −| fsxd 2 Tnsxd| There are three possible methods for estimating the size of the error: 1. We can use a calculator or computer to graph |Rnsxd| −| fsxd 2 Tnsxd| and thereby estimate the error. 2. If the series happens to be an alternating series, we can use the Alternating Series Estimation Theorem. 3. In all cases we can use Taylor’s Inequality (Theorem 11.10.9), which says that if | f sn11dsxd| < M, then |Rnsxd| < | sn 1 1d! |x 2 a| | M n11

EXAMPLE 1 (a) Approximate the function fsxd −s 3 x by a Taylor polynomial of degree 2 at a −8. (b) How accurate is this approximation when 7 < x < 9? 0 x y y=´ y=T£(x)

(0, 1) y=T™(x) y=T¡(x)

FIGURE 1

x −0.2 x −3.0

T2sxd | 1.220000 | 8.500000 T4sxd | 1.221400 | 16.375000 T6sxd | 1.221403 | 19.412500 T8sxd | 1.221403 | 20.009152 T10sxd | 1.221403 | 20.079665

e x | 1.221403 | 20.085537

SOLUTION (a) fsxd −s | 3 x −x 1y3 | fs8d −2 f9sxd −1 | 3 x22y3 | f9s8d −1 12 f 0sxd −22 | 9 x25y3 | f 0s8d − | 1 144 f -sxd −10 27 x28y3 Thus the second-degree Taylor polynomial is T2sxd −fs8d 1 f9s8d 1! sx 2 8d 1 f 0s8d 2! sx 2 8d2

−2 1 1 | 12sx 2 8d 2 | 288sx 2 8d2 | 1 The desired approximation is s | 3 x < T2sxd −2 1 1 | 12sx 2 8d 2 | 288sx 2 8d2 | 1 (b) The Taylor series is not alternating when x , 8, so we can’t use the Alternating Series Estimation Theorem in this example. But we can use Taylor’s Inequality with n −2 and a −8: |R2sxd| < M 3! |x 2 8| 3

where | f -sxd| < M. Because x > 7, we have x 8y3 > 78y3 and so f -sxd −10 27 1 x 8y3 < 10 27 1 78y3 , 0.0021

Therefore we can take M −0.0021. Also 7 < x < 9, so 21 < x 2 8 < 1 and |x 2 8| < 1. Then Taylor’s Inequality gives |R2sxd| < 0.0021 3! 13 −0.0021 6 , 0.0004

Thus, if 7 < x < 9, the approximation in part (a) is accurate to within 0.0004. ■

Let’s check the calculation in Example 1 graphically. Figure 2 shows that the graphs of y −s 3 x and y −T2sxd are very close to each other when x is near 8. Fig­ure 3 shows the graph of |R2sxd| computed from the expression |R2sxd| −|s 3 x 2 2sxd| We see from the graph that |R2sxd| , 0.0003 when 7 < x < 9. Thus the error estimate from graphical methods is slightly better than the error estimate from Taylor’s Inequality in this case.

EXAMPLE 2 (a) What is the maximum error possible in using the approximation sin x < x 2 x 3 3! 1 x 5 5!

when 20.3 < x < 0.3? Use this approximation to find sin 12° correct to six decimal places. (b) For what values of x is this approximation accurate to within 0.00005? 2.5

0 15 T™

y=#œ„x

FIGURE 2

0.0003

7 9 y=| R™(x)|

0 FIGURE 3

SOLUTION (a) Notice that the Maclaurin series

sin x −x 2 x 3 | 3! 1 x 5 | 5! 2 x 7 7! 1 ∙∙∙

is alternating for all nonzero values of x, and the successive terms decrease in size because | x | , 1, so we can use the Alternating Series Estimation Theorem. The error in approximating sin x by the first three terms of its Maclaurin series is at most Z x 7 7! Z −|x| 7

5040

If 20.3 < x < 0.3, then |x| < 0.3, so the error is smaller than s0.3d7 5040 < 4.3 3 1028

To find sin 12° we first convert to radian measure: sin 12° −sinS 12 180D −sinS 15D < 15 2S 15D 3 1 3! 1S 15D 5 1 5! < 0.20791169

Thus, correct to six decimal places, sin 12° < 0.207912. (b) The error will be smaller than 0.00005 if |x| 7 5040 , 0.00005

Solving this inequality for x, we get |x| 7 , 0.252 or |x| , s0.252d1y7 < 0.821 So the given approximation is accurate to within 0.00005 when |x| , 0.82. ■

What if we use Taylor’s Inequality to solve Example 2? Since f s7dsxd −2cos x, we have | f s7dsxd| < 1 and so |R6sxd| < 1 7! |x| 7

So we get the same estimates as with the Alternating Series Estimation Theorem. What about graphical methods? Figure 4 shows the graph of |R6sxd| −| sin x 2 (x 2 1 6 x 3 1 | 120 x 5)| | 1 and we see from it that |R6sxd| , 4.3 3 1028 when |x| < 0.3. This is the same estimate that we obtained in Example 2. For part (b) we want |R6sxd| , 0.00005, so we graph both y −|R6sxd| and y −0.00005 in Figure 5. From the coordinates of the right intersection point we find that the inequality is satisfied when |x| , 0.82. Again this is the same estimate that we obtained in the solution to Example 2. 4.3  10–*

_0.3 0.3 0 y=|Rß(x)|

FIGURE 4

0.00006

_1 1 y=|Rß(x)|

0 y=0.00005

FIGURE 5

If we had been asked to approximate sin 72° instead of sin 12° in Example 2, it would have been wise to use the Taylor polynomials at a −y3 (instead of a −0) because they are better approximations to sin x for values of x close to y3. Notice that 72° is close to 60° (or y3 radians) and the derivatives of sin x are easy to compute at y3. Figure 6 shows the graphs of the Maclaurin polynomial approximations

T1sxd −x T3sxd −x 2 x 3 3!

T5sxd −x 2 x 3 3! 1 x 5 5! T7sxd −x 2 x 3 | 3! 1 x 5 | 5! 2 x 7 7!

to the sine curve. You can see that as n increases, Tnsxd is a good approximation to sin x on a larger and larger interval.

0 x y

T¶ T∞

T£ y=sin x T¡

One use of the type of calculation done in Examples 1 and 2 occurs in calculators and computers. For instance, when you press the sin or e x key on your calculator, or when a computer programmer uses a subroutine for a trigonometric or exponential or Bessel function, in many machines a polynomial approximation is calculated. The polynomial is often a Taylor polynomial that has been modified so that the error is spread more evenly throughout an interval.

■ Applications to Physics Taylor polynomials are also used frequently in physics. In order to gain insight into an equa­tion, a physicist often simplifies a function by considering only the first two or three terms in its Taylor series. In other words, the physicist uses a Taylor polynomial as an approximation to the function. Taylor’s Inequality can then be used to gauge the accuracy of the approximation. The following example shows one way in which this idea is used in special relativity.

EXAMPLE 3 In Einstein’s theory of special relativity the mass m of an object moving with velocity v is

m − m0 s1 2 v 2yc 2 where m0 is the mass of the object when at rest and c is the speed of light. The kinetic energy k of the object is the difference between its total energy and its energy at rest:

K −mc2 2 m0c2

(a) Show that when v is very small compared with c, this expression for K agrees with classical Newtonian physics: K −1 2m0v2. FIGURE 6

(b) Use Taylor’s Inequality to estimate the difference in these expressions for K when | v| < 100 mys. SOLUTION (a) Using the expressions given for K and m, we get

K −mc2 2 m0c2 − m0c2 s1 2 v 2yc 2 2 m0c2 −m0c2FS1 2 v2 c2D 21y2 2 1G With x −2v2yc2, the Maclaurin series for s1 1 xd21y2 is most easily computed as a binomial series with k −21 2. (Notice that |x| , 1 because v , c.) Therefore we have

s1 1 xd21y2 −1 2 1 2 x 1 (21 | 2)(23 | 2) 2! x 2 1 (21 | 2)(23 | 2)(25 | 2) 3! x 3 1 ∙∙∙

−1 2 1 | 2 x 1 3 | 8 x 2 2 5 | 16 x 3 1 ∙∙∙

and K −m0c2FS1 1 1 2 v2 | c2 1 3 | 8 v4 | c 4 1 5 | 16 v6 c 6 1 ∙∙∙D 2 1G −m0c2S 1 | 2 v2 | c2 1 3 | 8 v4 | c 4 1 5 | 16 v6 c 6 1 ∙∙∙D If v is much smaller than c, then all terms after the first are very small when compared with the first term. If we omit them, we get K < m0c2S 1 2 v2 c2D −1 2m0v2

(b) If x −2v 2yc2, fsxd −m0c2fs1 1 xd21y2 2 1g, and M is a number such that | f 0sxd| < M, then we can use Taylor’s Inequality to write

|R1sxd| < M 2! x 2

We have f 0sxd −3 4m0c2s1 1 xd25y2 and we are given that | v| < 100 mys, so

| f 0sxd| − 3m0c2 4s1 2 v 2yc2d5y2 < 3m0c2 4s1 2 1002yc2d5y2 s−Md

Thus, with c −3 3 108 mys,

|R1sxd| < 1 2 3m0c2 4s1 2 1002yc2d5y2 1004 c 4 , s4.17 3 10210dm0

So when | v| < 100 mys, the magnitude of the error in using the Newtonian expression for kinetic energy is at most s4.2 3 10210dm0. ■ √ K

0 K=mc@-m¸c@

K = m¸√@ 1 2 c

FIGURE 7 The upper curve in Figure 7 is the graph of the expression for the kinetic energy K of an object with velocity v in special relativity. The lower curve shows the function used for K in classical Newtonian physics. When v is much smaller than the speed of light, the curves are practically identical.

Another application to physics occurs in optics. Figure 8 depicts a wave from the point source S meeting a spherical interface of radius R centered at C. The ray SA is refracted toward P.

A

V h

C P R S ¨t ¨r

¨i

˙ Lo

so si Li

n¡ n™

Using Fermat’s principle that light travels so as to minimize the time taken, one can derive the equation

1 n1 ,o 1 n2 ,i −1 R S n2si ,i 2 n1so ,o D where n1 and n2 are indexes of refraction and ,o, ,i, so, and si are the distances indicated in Figure 8. By the Law of Cosines, applied to triangles ACS and ACP, we have

2 ,o −sR 2 1 sso 1 Rd2 2 2Rsso 1 Rd cos 

,i −sR 2 1 ssi 2 Rd2 1 2Rssi 2 Rd cos 

Because Equation 1 is cumbersome to work with, Gauss, in 1841, simplified it by using the linear approximation cos  < 1 for small values of . (This amounts to using the Taylor polynomial of degree 1.) Then Equation 1 becomes the following simpler equation [as you are asked to show in Exercise 34(a)]:

3 n1 so 1 n2 si −n2 2 n1 R

The resulting optical theory is known as Gaussian optics, or first-order optics, and has become the basic theoretical tool used to design lenses. A more accurate theory is obtained by approximating cos  by its Taylor polynomial of degree 3 (which is the same as the Taylor polynomial of degree 2). This takes into account rays for which  is not so small, that is, rays that strike the surface at greater distances h above the axis. In Exercise 34(b) you are asked to use this approximation to derive the more accurate equation

4 n1 so 1 n2 si −n2 2 n1 R 1 h 2F n1 2so S 1 so 1 1 RD 2 1 n2 2si S 1 R 2 1 siD 2G The resulting optical theory is known as third-order optics. Other applications of Taylor polynomials to physics and engineering are explored in Exercises 32, 33, 35, 36, 37, and 38, and in the Applied Project following this section. FIGURE 8 Refraction at a spherical interface

Here we use the identity

coss 2 d −2cos 

11.11 Exercises

1. (a) Find the Taylor polynomials up to degree 5 for f sxd −sin x centered at a −0. Graph f and these polynomials on a common screen. (b) Evaluate f and these polynomials at x −y4, y2, and . (c) Comment on how the Taylor polynomials converge to f sxd. 2. (a) Find the Taylor polynomials up to degree 3 for f sxd −tan x centered at a −0. Graph f and these polynomials on a common screen. (b) Evaluate f and these polynomials at x −y6, y4, and y3. (c) Comment on how the Taylor polynomials converge to f sxd. 3–10 Find the Taylor polynomial T3sxd for the function f centered at the number a. Graph f and T3 on the same screen. 3. f sxd −e x, a −1 4. f sxd −sin x, a −y6 5. f sxd −cos x, a −y2 6. f sxd −e2x sin x, a −0 7. f sxd −ln x, a −1 8. f sxd −x cos x, a −0 9. f sxd −xe 22x, a −0 10. f sxd −tan21x, a −1

11–12 Use a computer algebra system to find the Taylor polynomials Tn centered at a for n −2, 3, 4, 5. Then graph these polynomials and f on the same screen. 11. f sxd −cot x, a −y4 12. f sxd −s 3 1 1 x 2 , a −0

13–22 (a) Approximate f by a Taylor polynomial with degree n at the number a. (b) Use Taylor’s Inequality to estimate the accuracy of the approx­- ima­tion f sxd < Tnsxd when x lies in the given interval. (c) Check your result in part (b) by graphing | Rnsxd|. 13. f sxd −1yx, a −1, n −2, 0.7 < x < 1.3 14. f sxd −x21y2, a −4, n −2, 3.5 < x < 4.5 15. f sxd −x 2y3, a −1, n −3, 0.8 < x < 1.2 16. f sxd −sin x, a −y6, n −4, 0 < x < y3 17. f sxd −sec x, a −0, n −2, 20.2 < x < 0.2 18. f sxd −lns1 1 2xd, a −1, n −3, 0.5 < x < 1.5 19. f sxd −e x2, a −0, n −3, 0 < x < 0.1 20. f sxd −x ln x, a −1, n −3, 0.5 < x < 1.5 21. f sxd −x sin x, a −0, n −4, 21 < x < 1 22. f sxd −sinh 2x, a −0, n −5, 21 < x < 1 ;

;

;

; 23. Use the information from Exercise 5 to estimate cos 80° correct to five decimal places. 24. Use the information from Exercise 16 to estimate sin 38° correct to five decimal places. 25. Use Taylor’s Inequality to determine the number of terms of the Maclaurin series for e x that should be used to estimate e 0.1 to within 0.00001. 26. How many terms of the Maclaurin series for lns1 1 xd do you need to use to estimate ln 1.4 to within 0.001? 27–29 Use the Alternating Series Estimation Theorem or Taylor’s Inequality to estimate the range of values of x for which the given approximation is accurate to within the stated error. Check your answer graphically. 27. sin x < x 2 x 3 6 (| error| , 0.01) 28. cos x < 1 2 x 2 | 2 1 x 4 | 24 (| error| , 0.005)

29. arctan x < x 2 x 3 | 3 1 x 5 | 5 (| error| , 0.05)

30. Suppose you know that

f snds4d − s21dnn! 3nsn 1 1d and the Taylor series of f centered at 4 converges to f sxd for all x in the interval of convergence. Show that the fifthdegree Taylor polynomial approximates f s5d with error less than 0.0002. 31. A car is moving with speed 20 mys and acceleration 2 mys2 at a given instant. Using a second-degree Taylor polyno­mial, estimate how far the car moves in the next second. Would it be reasonable to use this polynomial to estimate the distance traveled during the next minute? 32. The resistivity  of a conducting wire is the reciprocal of the conductivity and is measured in units of ohm-meters (V-m). The resistivity of a given metal depends on the temperature according to the equation std − 20e st220d where t is the temperature in °C. There are tables that list the values of  (called the temperature coefficient) and  20 (the resistivity at 20°C) for various metals. Except at very low temperatures, the resis­tivity varies almost linearly with tem­perature and so it is common to approximate the expression for std by its first- or second-degree Taylor polynomial at t −20. (a) Find expressions for these linear and quadratic approximations. ;

where ke is a constant (called Coulomb’s constant). Show that

V < keR2 d for large d

R d P

37. If a surveyor measures differences in elevation when making plans for a highway across a desert, corrections must be made for the curvature of the earth. (a) If R is the radius of the earth and L is the length of the highway, show that the correction is C −R secsLyRd 2 R (b) Use a Taylor polynomial to show that

C < L 2 2R 1 5L 4 24R 3

(c)  pa m long. (T )

R L C

R

38. The period of a pendulum with length L that makes a maxi­ mum angle 0 with the vertical is T −4ÎL t y y2
