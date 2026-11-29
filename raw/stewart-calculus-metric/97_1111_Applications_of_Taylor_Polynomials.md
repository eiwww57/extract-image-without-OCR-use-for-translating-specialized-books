# 11.11 Applications of Taylor Polynomials

SECTION 11.11 Applications of Taylor Polynomials Applications of Taylor Polynomials In this section we explore two types of applications of Taylor polynomials. First we look at how they are used to approximate functions –– computer scientists employ them because polynomials are the simplest of functions. Then we investigate how physicists and engineers use them in such fields as relativity, optics, blackbody radiation, electric dipoles, the velocity of water waves, and building highways across a desert. ■ Approximating Functions by Polynomials Suppose that fsxd is equal to the sum of its Taylor series at a: fsxd −o ` n−0 f sndsad n! sx 2 adn 11.11 WRITING PROJECT HOW NEWTON DISCOVERED THE BINOMIAL SERIES The Binomial Theorem, which gives the expansion of sa 1 bdk, was known to Chinese mathe­maticians many centuries before the time of Newton for the case where the exponent k is a positive integer. In 1665, when he was 22, Newton was the first to discover the infinite series expansion of sa 1 bdk when k is a fractional exponent (positive or negative). He didn’t publish his discovery, but he stated it and gave examples of how to use it in a letter (now called the epistola prior) dated June 13, 1676, that he sent to Henry Oldenburg, secretary of the Royal Society of London, to transmit to Leibniz. When Leibniz replied, he asked how Newton had discovered the binomial series. Newton wrote a second letter, the epistola posterior of October 24, 1676, in which he explained in great detail how he arrived at his discovery by a very indirect route. He was investigating the areas under the curves y −s1 2 x 2d ny2 from 0 to x for n −0, 1, 2, 3, 4, . . . . These are easy to calculate if n is even. By observing patterns and interpolating, Newton was able to guess the answers for odd values of n. Then he realized he could get the same answers by expressing s1 2 x 2d ny2 as an infinite series. Write an essay on Newton’s discovery of the binomial series. Start by giving the statement of the binomial series in Newton’s notation (see the epistola prior on page 285 of [4] or page 402 of [2]). Explain why Newton’s version is equivalent to Theorem 11.10.17. Then read Newton’s epistola posterior (page 287 in [4] or page 404 in [2]) and explain the patterns that Newton discovered in the areas under the curves y −s1 2 x 2d ny2. Show how he was able to guess the areas under the remaining curves and how he verified his answers. Finally, explain how these discoveries led to the binomial series. The books by Edwards [1] and Katz [3] contain commentaries on Newton’s letters. 1. C. H. Edwards, Jr., The Historical Development of the Calculus (New York: Springer- Verlag, 1979), pp. 178–87. 2. Jahn Fauvel and Jeremy Gray, eds., The History of Mathematics: A Reader (Basingstoke, UK: MacMillan Education, 1987). 3. Victor Katz, A History of Mathematics: An Introduction, 3rd ed. (Boston: Addison- Wesley, 2009), pp. 543–82. 4. D. J. Struik, ed., A Source Book in Mathematics, 1200–1800 (Cambridge, MA: Harvard University Press, 1969).

# CHAPTER 11     Sequences, Series, and Power Series

In Section 11.10 we introduced the notation Tnsxd for the nth partial sum of this series and called it the nth-degree Taylor polynomial of f at a. Thus Tnsxd −o n i−0 f sidsad i! sx 2 adi −fsad 1 f9sad 1! sx 2 ad 1 f 0sad 2! sx 2 ad2 1 ∙∙∙1 f sndsad n! sx 2 adn Since f is the sum of its Taylor series, we know that Tnsxd l fsxd as n l ` and so Tn can be used as an approximation to f: fsxd < Tnsxd. Notice that the first-degree Taylor polynomial T1sxd −fsad 1 f9sadsx 2 ad is the same as the linearization of f at a that we discussed in Section 3.10. Notice also that T1 and its derivative have the same values at a that f and f9 have. In general, it can be shown that the derivatives of Tn at a agree with those of f up to and including derivatives of order n. To illustrate these ideas let’s take another look at the graphs of y −e x and its first few Taylor polynomials, as shown in Figure 1. The graph of T1 is the tangent line to y −e x at s0, 1d; this tangent line is the best linear approximation to e x near s0, 1d. The graph of T2 is the parabola y −1 1 x 1 x 2y2, and the graph of T3 is the cubic curve y −1 1 x 1 x 2y2 1 x 3y6, which is a closer fit to the exponential curve y −e x than T2. The next Taylor polynomial T4 would be an even better approximation, and so on. The values in the table give a numerical demonstration of the convergence of the Taylor polynomials Tnsxd to the function y −e x. We see that when x −0.2 the convergence is very rapid, but when x −3 it is somewhat slower. In fact, the farther x is from 0, the more slowly Tnsxd converges to e x. When using a Taylor polynomial Tn to approximate a function f, we have to ask the ques­tions: How good an approximation is it? How large should we take n to be in order to achieve a desired accuracy? To answer these questions we need to look at the absolute value of the remainder: |Rnsxd| −| fsxd 2 Tnsxd| There are three possible methods for estimating the size of the error: 1. We can use a calculator or computer to graph |Rnsxd| −| fsxd 2 Tnsxd| and thereby estimate the error. 2. If the series happens to be an alternating series, we can use the Alternating Series Estimation Theorem. 3. In all cases we can use Taylor’s Inequality (Theorem 11.10.9), which says that if | f sn11dsxd| < M, then |Rnsxd| < sn 1 1d! |x 2 a| n11 EXAMPLE 1 (a) Approximate the function fsxd −s 3 x by a Taylor polynomial of degree 2 at a −8. (b) How accurate is this approximation when 7 < x < 9? y y=´ y=T£(x) (0, 1) y=T™(x) y=T¡(x) FIGURE 1 x −0.2 x −3.0 T2sxd 1.220000 8.500000 T4sxd 1.221400 16.375000 T6sxd 1.221403 19.412500 T8sxd 1.221403 20.009152 T10sxd 1.221403 20.079665 e x 1.221403 20.085537

SECTION 11.11 Applications of Taylor Polynomials SOLUTION (a) fsxd −s 3 x −x 1y3 fs8d −2 f9sxd −1 3 x22y3

f9s8d −1 f 0sxd −22 9 x25y3

f 0s8d − f -sxd −10 27 x28y3 Thus the second-degree Taylor polynomial is T2sxd −fs8d 1 f9s8d 1! sx 2 8d 1 f 0s8d 2! sx 2 8d2 −2 1 1 12sx 2 8d 2 288sx 2 8d2 The desired approximation is s 3 x < T2sxd −2 1 1 12sx 2 8d 2 288sx 2 8d2 (b) The Taylor series is not alternating when x , 8, so we can’t use the Alternating Series Estimation Theorem in this example. But we can use Taylor’s Inequality with n −2 and a −8: |R2sxd| < M 3! |x 2 8| where | f -sxd| < M. Because x > 7, we have x 8y3 > 78y3 and so f -sxd −10 x 8y3 < 10 78y3 , 0.0021 Therefore we can take M −0.0021. Also 7 < x < 9, so 21 < x 2 8 < 1 and |x 2 8| < 1. Then Taylor’s Inequality gives |R2sxd| < 0.0021 3! 13 −0.0021 , 0.0004 Thus, if 7 < x < 9, the approximation in part (a) is accurate to within 0.0004. ■ Let’s check the calculation in Example 1 graphically. Figure 2 shows that the graphs of y −s 3 x and y −T2sxd are very close to each other when x is near 8. Fig­ure 3 shows the graph of |R2sxd| computed from the expression |R2sxd| −|s 3 x 2 2sxd| We see from the graph that |R2sxd| , 0.0003 when 7 < x < 9. Thus the error estimate from graphical methods is slightly better than the error estimate from Taylor’s Inequality in this case. EXAMPLE 2 (a) What is the maximum error possible in using the approximation sin x < x 2 x 3 3! 1 x 5 5! when 20.3 < x < 0.3? Use this approximation to find sin 12° correct to six decimal places. (b) For what values of x is this approximation accurate to within 0.00005? 2.5 T™ y=#œ„x FIGURE 2 0.0003 y=| R™(x)| FIGURE 3

# CHAPTER 11     Sequences, Series, and Power Series

SOLUTION (a) Notice that the Maclaurin series sin x −x 2 x 3 3! 1 x 5 5! 2 x 7 7! 1 ∙∙∙ is alternating for all nonzero values of x, and the successive terms decrease in size because | x | , 1, so we can use the Alternating Series Estimation Theorem. The error in approximating sin x by the first three terms of its Maclaurin series is at most Z x 7 7! Z −|x| If 20.3 < x < 0.3, then |x| < 0.3, so the error is smaller than s0.3d7 5040 < 4.3 3 1028 To find sin 12° we first convert to radian measure: sin 12° −sinS 180D −sinS

15D < 15 2S

15D 3 1 3! 1S

15D 5 1 5! < 0.20791169 Thus, correct to six decimal places, sin 12° < 0.207912. (b) The error will be smaller than 0.00005 if |x| 5040 , 0.00005 Solving this inequality for x, we get |x| 7 , 0.252 or |x| , s0.252d1y7 < 0.821 So the given approximation is accurate to within 0.00005 when |x| , 0.82. ■ What if we use Taylor’s Inequality to solve Example 2? Since f s7dsxd −2cos x, we have | f s7dsxd| < 1 and so |R6sxd| < 1 7! |x| So we get the same estimates as with the Alternating Series Estimation Theorem. What about graphical methods? Figure 4 shows the graph of |R6sxd| −| sin x 2 (x 2 1 6 x 3 1 120 x 5)| and we see from it that |R6sxd| , 4.3 3 1028 when |x| < 0.3. This is the same estimate that we obtained in Example 2. For part (b) we want |R6sxd| , 0.00005, so we graph both y −|R6sxd| and y −0.00005 in Figure 5. From the coordinates of the right intersection point we find that the inequality is satisfied when |x| , 0.82. Again this is the same estimate that we obtained in the solution to Example 2. 4.3  10–* _0.3 0.3 y=|Rß(x)| FIGURE 4 0.00006 _1 y=|Rß(x)| y=0.00005 FIGURE 5

SECTION 11.11 Applications of Taylor Polynomials If we had been asked to approximate sin 72° instead of sin 12° in Example 2, it would have been wise to use the Taylor polynomials at a −y3 (instead of a −0) because they are better approximations to sin x for values of x close to y3. Notice that 72° is close to 60° (or y3 radians) and the derivatives of sin x are easy to compute at y3. Figure 6 shows the graphs of the Maclaurin polynomial approximations T1sxd −x

T3sxd −x 2 x 3 3! T5sxd −x 2 x 3 3! 1 x 5 5! T7sxd −x 2 x 3 3! 1 x 5 5! 2 x 7 7! to the sine curve. You can see that as n increases, Tnsxd is a good approximation to sin x on a larger and larger interval. y T¶ T∞ T£ y=sin x T¡ One use of the type of calculation done in Examples 1 and 2 occurs in calculators and computers. For instance, when you press the sin or e x key on your calculator, or when a computer programmer uses a subroutine for a trigonometric or exponential or Bessel function, in many machines a polynomial approximation is calculated. The polynomial is often a Taylor polynomial that has been modified so that the error is spread more evenly throughout an interval. ■ Applications to Physics Taylor polynomials are also used frequently in physics. In order to gain insight into an equa­tion, a physicist often simplifies a function by considering only the first two or three terms in its Taylor series. In other words, the physicist uses a Taylor polynomial as an approximation to the function. Taylor’s Inequality can then be used to gauge the accuracy of the approximation. The following example shows one way in which this idea is used in special relativity. EXAMPLE 3 In Einstein’s theory of special relativity the mass m of an object moving with velocity v is m − m0 s1 2 v 2yc 2 where m0 is the mass of the object when at rest and c is the speed of light. The kinetic energy k of the object is the difference between its total energy and its energy at rest: K −mc2 2 m0c2 (a) Show that when v is very small compared with c, this expression for K agrees with classical Newtonian physics: K −1 2m0v2. FIGURE 6

# CHAPTER 11     Sequences, Series, and Power Series

(b) Use Taylor’s Inequality to estimate the difference in these expressions for K when | v| < 100 mys. SOLUTION (a) Using the expressions given for K and m, we get K −mc2 2 m0c2 − m0c2 s1 2 v 2yc 2 2 m0c2 −m0c2FS1 2 v2 c2D 21y2 2 1G With x −2v2yc2, the Maclaurin series for s1 1 xd21y2 is most easily computed as a binomial series with k −21 2. (Notice that |x| , 1 because v , c.) Therefore we have s1 1 xd21y2 −1 2 1 2 x 1 (21 2)(23 2) 2! x 2 1 (21 2)(23 2)(25 2) 3! x 3 1 ∙∙∙ −1 2 1 2 x 1 3 8 x 2 2 5 16 x 3 1 ∙∙∙ and K −m0c2FS1 1 1 2 v2 c2 1 3 8 v4 c 4 1 5 16 v6 c 6 1 ∙∙∙D 2 1G −m0c2S 2 v2 c2 1 3 8 v4 c 4 1 5 16 v6 c 6 1 ∙∙∙D If v is much smaller than c, then all terms after the first are very small when compared with the first term. If we omit them, we get K < m0c2S 2 v2 c2D −1 2m0v2 (b) If x −2v 2yc2, fsxd −m0c2fs1 1 xd21y2 2 1g, and M is a number such that | f 0sxd| < M, then we can use Taylor’s Inequality to write |R1sxd| < M 2! x 2 We have f 0sxd −3 4m0c2s1 1 xd25y2 and we are given that | v| < 100 mys, so | f 0sxd| − 3m0c2 4s1 2 v 2yc2d5y2 < 3m0c2 4s1 2 1002yc2d5y2 s−Md Thus, with c −3 3 108 mys, |R1sxd| < 1 3m0c2 4s1 2 1002yc2d5y2 1004 c 4 , s4.17 3 10210dm0 So when | v| < 100 mys, the magnitude of the error in using the Newtonian expression for kinetic energy is at most s4.2 3 10210dm0. ■ √ K K=mc@-m¸c@ K = m¸√@ FIGURE 7 The upper curve in Figure 7 is the graph of the expression for the kinetic energy K of an object with velocity v in special relativity. The lower curve shows the function used for K in classical Newtonian physics. When v is much smaller than the speed of light, the curves are practically identical.

SECTION 11.11 Applications of Taylor Polynomials Another application to physics occurs in optics. Figure 8 depicts a wave from the point source S meeting a spherical interface of radius R centered at C. The ray SA is refracted toward P. A h P R S ¨t ¨r ¨i ˙ Lo so si n¡ n™ Using Fermat’s principle that light travels so as to minimize the time taken, one can derive the equation n1 ,o 1 n2 ,i −1 R S n2si ,i 2 n1so ,o D where n1 and n2 are indexes of refraction and ,o, ,i, so, and si are the distances indicated in Figure 8. By the Law of Cosines, applied to triangles ACS and ACP, we have ,o −sR 2 1 sso 1 Rd2 2 2Rsso 1 Rd cos 

,i −sR 2 1 ssi 2 Rd2 1 2Rssi 2 Rd cos 

Because Equation 1 is cumbersome to work with, Gauss, in 1841, simplified it by using the linear approximation cos  < 1 for small values of . (This amounts to using the Taylor polynomial of degree 1.) Then Equation 1 becomes the following simpler equation [as you are asked to show in Exercise 34(a)]: n1 so 1 n2 si −n2 2 n1 R The resulting optical theory is known as Gaussian optics, or first-order optics, and has become the basic theoretical tool used to design lenses. A more accurate theory is obtained by approximating cos  by its Taylor polynomial of degree 3 (which is the same as the Taylor polynomial of degree 2). This takes into account rays for which  is not so small, that is, rays that strike the surface at greater distances h above the axis. In Exercise 34(b) you are asked to use this approximation to derive the more accurate equation n1 so 1 n2 si −n2 2 n1 R 1 h 2F n1 2so S so 1 1 RD 1 n2 2si S R 2 1 siD 2G The resulting optical theory is known as third-order optics. Other applications of Taylor polynomials to physics and engineering are explored in Exercises 32, 33, 35, 36, 37, and 38, and in the Applied Project following this section. FIGURE 8 Refraction at a spherical interface Here we use the identity coss 2 d −2cos 

# CHAPTER 11     Sequences, Series, and Power Series

11.11 Exercises 1. (a) Find the Taylor polynomials up to degree 5 for f sxd −sin x centered at a −0. Graph f and these polynomials on a common screen.

(b) Evaluate f and these polynomials at x −y4, y2, and .

(c) Comment on how the Taylor polynomials converge to f sxd. 2. (a) Find the Taylor polynomials up to degree 3 for f sxd −tan x centered at a −0. Graph f and these polynomials on a common screen.

(b) Evaluate f and these polynomials at x −y6, y4, and y3.

(c) Comment on how the Taylor polynomials converge to f sxd. 3–10 Find the Taylor polynomial T3sxd for the function f centered at the number a. Graph f and T3 on the same screen. 3. f sxd −e x, a −1 4. f sxd −sin x, a −y6 5. f sxd −cos x, a −y2 6. f sxd −e2x sin x, a −0 7. f sxd −ln x, a −1 8. f sxd −x cos x, a −0 9. f sxd −xe 22x, a −0 10. f sxd −tan21x, a −1 11–12 Use a computer algebra system to find the Taylor polynomials Tn centered at a for n −2, 3, 4, 5. Then graph these polynomials and f on the same screen. 11. f sxd −cot x, a −y4 12. f sxd −s 3 1 1 x 2 , a −0 13–22 (a) Approximate f by a Taylor polynomial with degree n at the number a. (b) Use Taylor’s Inequality to estimate the accuracy of the approx­- ima­tion f sxd < Tnsxd when x lies in the given interval. (c) Check your result in part (b) by graphing | Rnsxd|. 13. f sxd −1yx, a −1, n −2, 0.7 < x < 1.3 14. f sxd −x21y2, a −4, n −2, 3.5 < x < 4.5 15. f sxd −x 2y3, a −1, n −3, 0.8 < x < 1.2 16. f sxd −sin x, a −y6, n −4, 0 < x < y3 17. f sxd −sec x, a −0, n −2, 20.2 < x < 0.2 18. f sxd −lns1 1 2xd, a −1, n −3, 0.5 < x < 1.5 19. f sxd −e x2, a −0, n −3, 0 < x < 0.1 20. f sxd −x ln x, a −1, n −3, 0.5 < x < 1.5 21. f sxd −x sin x, a −0, n −4, 21 < x < 1 22. f sxd −sinh 2x, a −0, n −5, 21 < x < 1 ; ; ; ; 23. Use the information from Exercise 5 to estimate cos 80° correct to five decimal places. 24. Use the information from Exercise 16 to estimate sin 38° correct to five decimal places. 25. Use Taylor’s Inequality to determine the number of terms of the Maclaurin series for e x that should be used to estimate e 0.1 to within 0.00001. 26. How many terms of the Maclaurin series for lns1 1 xd do you need to use to estimate ln 1.4 to within 0.001? 27–29 Use the Alternating Series Estimation Theorem or Taylor’s Inequality to estimate the range of values of x for which the given approximation is accurate to within the stated error. Check your answer graphically. 27. sin x < x 2 x 3 6 (| error| , 0.01) 28. cos x < 1 2 x 2 2 1 x 4 24 (| error| , 0.005) 29. arctan x < x 2 x 3 3 1 x 5 5 (| error| , 0.05) 30. Suppose you know that f snds4d − s21dnn! 3nsn 1 1d and the Taylor series of f centered at 4 converges to f sxd for all x in the interval of convergence. Show that the fifthdegree Taylor polynomial approximates f s5d with error less than 0.0002. 31. A car is moving with speed 20 mys and acceleration 2 mys2 at a given instant. Using a second-degree Taylor polyno­mial, estimate how far the car moves in the next second. Would it be reasonable to use this polynomial to estimate the distance traveled during the next minute? 32. The resistivity  of a conducting wire is the reciprocal of the conductivity and is measured in units of ohm-meters (V-m). The resistivity of a given metal depends on the temperature according to the equation std − 20e st220d where t is the temperature in °C. There are tables that list the values of  (called the temperature coefficient) and  20 (the resistivity at 20°C) for various metals. Except at very low temperatures, the resis­tivity varies almost linearly with tem­perature and so it is common to approximate the expression for std by its first- or second-degree Taylor polynomial at t −20.

(a) Find expressions for these linear and quadratic approximations. ;

SECTION 11.11 Applications of Taylor Polynomials where ke is a constant (called Coulomb’s constant). Show that V < keR2 for large d R P 37. If a surveyor measures differences in elevation when making plans for a highway across a desert, corrections must be made for the curvature of the earth.

(a) If R is the radius of the earth and L is the length of the highway, show that the correction is C −R secsLyRd 2 R

(b) Use a Taylor polynomial to show that C < L 2 2R 1 5L 4 24R 3

(c)  pa m long. (T ) R R 38. The period of a pendulum with length L that makes a maxi­ mum angle 0 with the vertical is T −4ÎL t y y2

s1 2 k2 sin2x

where k −sin( 1 0) and t is the acceleration due to gravity. (In Exercise 7.7.42 we approximated this integral using Simpson’s Rule.)

(a) Expand the integrand as a binomial series and use the result of Exercise 7.1.56 to show that T −2Î L t F1 1 12 22 k 2 1 1232 2242 k 4 1 123252 224262 k 6 1 ∙∙∙G

If 0 is not too large, the approximation T < 2sLyt , obtained by using only the first term in the series, is often used. A better approximation is obtained by using two terms: T < 2Î t (1 1 1 4k 2)

(b) For copper, the tables give  −0.0039y°C and  20 −1.7 3 1028 V-m. Graph the resistivity of copper and the linear and quadratic approximations for 2250°C < t < 1000°C.

(c) For what values of t does the linear approximation agree with the exponential expression to within one percent? 33. An electric dipole consists of two electric charges of equal magnitude and opposite sign. If the charges are q and 2q and are located at a distance d from each other, then the electric field E at the point P in the figure is E −q D2 2 q sD 1 dd2 By expanding this expression for E as a series in powers of dyD, show that E is approximately proportional to 1yD 3 when P is far away from the dipole. P q -q 34. (a) Derive Equation 3 for Gaussian optics from Equation 1 by approximating cos  in Equation 2 by its first-degree Taylor polynomial.

(b) Show that if cos  is replaced by its third-degree Taylor polynomial in Equation 2, then Equation 1 becomes Equation 4 for third-order optics. [Hint: Use the first two terms in the binomial series for ,o 21 and ,i 21. Also, use  < sin .] 35. If a water wave with length L moves with velocity v across a body of water with depth d, as shown in the figure, then v 2 −tL 2 tanh 2d

(a) If the water is deep, show that v < stLys2d .

(b) If the water is shallow, use the Maclaurin series for tanh to show that v < std . (Thus in shallow water the velocity of a wave tends to be independent of the length of the wave.)

(c) Use the Alternating Series Estimation Theorem to show that if L . 10d, then the estimate v 2 < td is accurate to within 0.014tL. 36. A uniformly charged disk has radius R and surface charge density  as in the figure. The electric potential V at a point P at a distance d along the perpendicular central axis of the disk is V −2ke(sd 2 1 R2 2 d) ; ;

# CHAPTER 11     Sequences, Series, and Power Series

(b) Notice that all the terms in the series after the first one have coefficients that are at most 1 4. Use this fact to compare this series with a geometric series and show that 2ÎL t (1 1 1 4k 2) < T < 2ÎL t 4 2 3k 2 4 2 4k 2

(c) Use the inequalities in part (b) to estimate the period of a pendulum with L −1 meter and 0 −10°. How does it compare with the estimate T < 2sLyt ? What if

0 −42°? 39. In Section 4.8 we considered Newton’s method for approximating a solution r of the equation f sxd −0, and from an initial approximation x1 we obtained successive approximations x2, x3, . . . , where xn11 −xn 2 f sxnd f 9sxnd

Use Taylor’s Inequality with n −1, a −xn, and x −r to show that if f 0sxd exists on an interval I containing r, xn, and xn11, and | f 0sxd| < M, | f 9sxd| > K for all x [ I, then | xn11 2 r| < M 2K | xn 2 r| [This means that if xn is accurate to d decimal places, then xn11 is accurate to about 2d decimal places. More precisely, if the error at stage n is at most 102m, then the error at stage n 1 1 is at most sMy2Kd1022m.] Any object emits radiation when heated. A blackbody is a system that absorbs all the radiation that falls on it. For instance, a matte black surface or a large cavity with a small hole in its wall (like a blast furnace) is a blackbody and emits blackbody radiation. Even the radiation from the sun is close to being blackbody radiation. Proposed in the late 19th century, the Rayleigh-Jeans Law expresses the energy density of blackbody radiation of wavelength  as f sd −8kT 4 where  is measured in meters, T is the temperature in kelvins (K), and k is Boltzmann’s constant. The Rayleigh-Jeans Law agrees with experimental measurements for long wavelengths but disagrees drastically for short wavelengths. [The law predicts that f sd l ` as  l 01 but experiments have shown that f sd l 0.] This fact is known as the ultraviolet catastrophe. In 1900 Max Planck found a better model (known now as Planck’s Law) for blackbody radiation: f sd − 8hc25 e hcyskT d 2 1 where  is measured in meters, T is the temperature (in kelvins), and h −Planck>s constant −6.6262 3 10234 J∙s c −speed of light −2.997925 3 108 mys k −Boltzmann>s constant −1.3807 3 10223 JyK 1. Use l’Hospital’s Rule to show that  l 01 f sd −0 and lim  l ` f sd −0 for Planck’s Law. So this law models blackbody radiation better than the Rayleigh-Jeans Law for short wavelengths. Luke Dodd / SCIENCE PHOTO LIBRARY / Getty Images APPLIED PROJECT RADIATION FROM THE STARS

# CHAPTER 11    Review

2. Use a Taylor polynomial to show that, for large wavelengths, Planck’s Law gives approximately the same values as the Rayleigh-Jeans Law. 3. Graph f as given by both laws on the same screen and comment on the similarities and differences. Use T −5700 K (the temperature of the sun). (You may want to change from meters to the more convenient unit of micrometers: 1 mm −1026 m.) 4. Use your graph in Problem 3 to estimate the value of  for which f sd is a maximum under Planck’s Law. 5. Investigate how the graph of f changes as T varies. (Use Planck’s Law.) In particular, graph f for the stars Betelgeuse (T −3400 K), Procyon (T −6400 K), and Sirius (T −9200 K), as well as the sun. How does the total radiation emitted (the area under the curve) vary with T? Use the graph to comment on why Sirius is known as a blue star and Betelgeuse as a red star. ; ; REVIEW CONCEPT CHECK 1. (a) What is a convergent sequence?

(b) What is a convergent series?

(c) What does limn l ` an −3 mean?

(d) What does ` n−1 an −3 mean? 2. (a) What is a bounded sequence?

(b) What is a monotonic sequence?

(c) What can you say about a bounded monotonic sequence? 3. (a) What is a geometric series? Under what circumstances is it convergent? What is its sum?

(b) What is a p-series? Under what circumstances is it convergent? 4. Suppose o an −3 and sn is the nth partial sum of the series. What is limn l ` an? What is limn l ` sn? 5. State the following.

(a) The Test for Divergence

(b) The Integral Test

(c) The Direct Comparison Test

(d) The Limit Comparison Test

(e) The Alternating Series Test

(f) The Ratio Test

(g) The Root Test 6. (a) What is an absolutely convergent series?

(b) What can you say about such a series?

(c) What is a conditionally convergent series? 7. (a) If a series is convergent by the Integral Test, how do you estimate its sum?

(b) If a series is convergent by the Direct Comparison Test, how do you estimate its sum?

(c) If a series is convergent by the Alternating Series Test, how do you estimate its sum? 8. (a) Write the general form of a power series.

(b) What is the radius of convergence of a power series?

(c) What is the interval of convergence of a power series? 9. Suppose f sxd is the sum of a power series with radius of convergence R.

(a) How do you differentiate f ? What is the radius of convergence of the series for f 9?

(b) How do you integrate f ? What is the radius of convergence of the series for y f sxd dx ? 10. (a) Write an expression for the nth-degree Taylor polyno­mial of f centered at a.

(b) Write an expression for the Taylor series of f centered at a.

(c) Write an expression for the Maclaurin series of f.

(d) How do you show that f sxd is equal to the sum of its Taylor series?

(e) State Taylor’s Inequality. 11. Write the Maclaurin series and the interval of convergence for each of the following functions.

(a) 1ys1 2 xd (b) e x (c) sin x

(d) cos x (e) tan21x (f ) lns1 1 xd 12. Write the binomial series expansion of s1 1 xdk. What is the radius of convergence of this series? Answers to the Concept Check are available at StewartCalculus.com.

# CHAPTER 11     Sequences, Series, and Power Series

Determine whether the statement is true or false. If it is true, explain why. If it is false, explain why or give an example that disproves the statement. 1. If limn l ` an −0, then an is convergent. 2. The series ` n−1 n 2sin 1 is convergent. 3. If limn l ` an −L, then limn l ` a2n11 −L. 4. If cn6n is convergent, then cns22dn is convergent. 5. If cn6n is convergent, then cns26dn is convergent. 6. If cnx n diverges when x −6, then it diverges when x −10. 7. The Ratio Test can be used to determine whether 1yn 3 converges. 8. The Ratio Test can be used to determine whether 1yn! converges. 9. If 0 < an < bn and bn diverges, then an diverges. 10. o ` n−0 s21dn n! −1 e 11. If 21 ,  , 1, then limn l `  n −0. 12. If an is divergent, then | an| is divergent. 13. If f sxd −2x 2 x 2 1 1 3 x 3 2 ∙∙∙ converges for all x, then f -s0d −2. 14. If hanj and hbnj are divergent, then han 1 bnj is divergent. 15. If hanj and hbnj are divergent, then hanbnj is divergent. 16. If hanj is decreasing and an . 0 for all n, then hanj is convergent. 17. If an . 0 and an converges, then s21dnan converges. 18. If an . 0 and limn l ` san11yand , 1, then limn l ` an −0. 19. 0.99999 . . . −1 20. If lim n l ` an −2, then lim n l ` san13 2 and −0. 21. If a finite number of terms are added to a convergent series, then the new series is still convergent. 22. If o ` n−1 an −A and o ` n−1 bn −B, then o ` n−1 anbn −AB. TRUE-FALSE QUIZ 1–8 Determine whether the sequence is convergent or divergent. If it is convergent, find its limit. 1. an −2 1 n3 1 1 2n3 2. an −9n11 10n 3. an − n3 1 1 n2 4. an −cossny2d 5. an −n sin n n2 1 1 6. an −ln n sn 7. hs1 1 3ynd4nj 8. hs210dnyn!j 9. A sequence is defined recursively by the equations a1 −1, an11 −1 3san 1 4d. Show that hanj is increasing and an , 2 for all n. Deduce that hanj is convergent and find its limit. 10. Show that lim n l ` n 4e 2n −0 and use a graph to find the smallest value of N that corresponds to « −0.1 in the precise definition of a limit. 11–22 Determine whether the series is convergent or divergent. 11. o ` n−1

n n3 1 1 12. o ` n−1 n2 1 1 n3 1 1 13. o ` n−1 n3 5n 14. o ` n−1 s21dn sn 1 1 ; 15. o ` n−2

nsln n 16. o ` n−1 lnS n 3n 1 1D 17. o ` n−1

cos 3n 1 1 s1.2dn 18. o ` n−1

n2n s1 1 2n2dn 19. o ` n−1 1 3 5 ∙∙∙ s2n 2 1d 5nn! 20. o ` n−1 s25d2n n2 9n 21. o ` n−1 s21dn21 sn n 1 1 22. o ` n−1 sn 1 1 2 sn 2 1 n 23–26 Determine whether the series is absolutely convergent, conditionally convergent, or divergent. 23. o ` n−1 s21dn21n 21y3 24. o ` n−1 s21dn21n 23 25. o ` n−1 s21dnsn 1 1d3n 22n11

26. o ` n−2 s21dnsn ln n EXERCISES

# CHAPTER 11    Review

44. Find the radius of convergence of the series o ` n−1 s2nd! sn!d2 x n 45. Find the Taylor series of f sxd −sin x at a −y6. 46. Find the Taylor series of f sxd −cos x at a −y3. 47–54 Find the Maclaurin series for f and the associated radius of convergence. You may use either the direct method (definition of a Maclaurin series) or the Maclaurin series listed in Table 11.10.1. 47. f sxd − x 2 1 1 x 48. f sxd −tan21sx 2d 49. f sxd −lns4 2 xd 50. f sxd −xe 2x 51. f sxd −sinsx 4d 52. f sxd −10 x 53. f sxd −1ys 4 16 2 x 54. f sxd −s1 2 3xd25 55. Evaluate y e x x dx as an infinite series. 56. Use series to approximate y 0 s1 1 x 4 dx correct to two decimal places. 57–58 (a) Approximate f by a Taylor polynomial with degree n at the number a. (b) Graph f and Tn on a common screen. (c) Use Taylor’s Inequality to estimate the accuracy of the approximation f sxd < Tnsxd when x lies in the given interval. (d) Check your result in part (c) by graphing | Rnsxd|. 57. f sxd −sx , a −1, n −3, 0.9 < x < 1.1 58. f sxd −sec x, a −0, n −2, 0 < x < y6 59. Use series to evaluate the following limit. xl 0 sin x 2 x x 3 60. The force due to gravity on an object with mass m at a height h above the surface of the earth is F − mtR2 sR 1 hd2 ; ; 27–31 Find the sum of the series. 27. o ` n−1 s23dn21 23n

28. o ` n−1

nsn 1 3d 29. o ` n−1 ftan21sn 1 1d 2 tan21ng 30. o ` n−0 s21dn n 32ns2nd! 31. 1 2 e 1 e 2 2! 2 e 3 3! 1 e 4 4! 2 ∙∙∙ 32. Express the repeating decimal 4.17326326326 . . . as a fraction. 33. Show that cosh x > 1 1 1 2x 2 for all x. 34. For what values of x does the series ` n−1 sln xdn converge? 35. Find the sum of the series o ` n−1 s21dn11 n 5 correct to four deci­mal places. 36. (a) Find the partial sum s5 of the series ` n−1 1yn6 and estimate the error in using it as an approximation to the sum of the series.

(b) Find the sum of this series correct to five decimal places. 37. Use the sum of the first eight terms to approximate the sum of the series ` n−1 s2 1 5nd21. Estimate the error involved in this approximation. 38. (a) Show that the series o ` n−1 n n s2nd! is convergent.

(b) Deduce that lim n l ` n n s2nd! −0. 39. Prove that if the series ` n−1 an is absolutely convergent, then the series o ` n−1 S n 1 1 n Dan is also absolutely convergent. 40 – 43 Find the radius of convergence and interval of convergence of the series. 40. o ` n−1 s21dn x n n25n 41. o ` n−1 sx 1 2dn n 4n 42. o ` n−1 2nsx 2 2dn sn 1 2d! 43. o ` n−0 2nsx 2 3dn sn 1 3

# CHAPTER 11     Sequences, Series, and Power Series

where R is the radius of the earth and t is the acceleration due to gravity for an object on the surface of the earth.

(a) Express F as a series in powers of hyR.

(b) Observe that if we approximate F by the first term in the series, we get the expression F < mt that is usually used when h is much smaller than R. Use the Alter­nating Series Estimation Theorem to estimate the range of values of h for which the approximation F < mt is accurate to within one percent. (Use R −6400 km.) ; 61. Suppose that f sxd − ` n−0 cnx n for all x.

(a) If f is an odd function, show that c0 −c2 −c4 −∙∙∙−0

(b) If f is an even function, show that c1 −c3 −c5 −∙∙∙−0 62. If f sxd −e x 2, show that f s2nds0d −s2nd! n! .

EXAMPLE Find the sum of the series o ` n−0 sx 1 2dn sn 1 3d!. SOLUTION The problem-solving principle that is relevant here is recognizing something familiar. Does the given series look anything like a series that we already know? Well, it does have some ingredients in common with the Maclaurin series for the exponential function: e x −o ` n−0 x n n! −1 1 x 1 x 2 2! 1 x 3 3! 1 ∙∙∙ We can make this series look more like our given series by replacing x by x 1 2: e x12 −o ` n−0 sx 1 2dn n! −1 1 sx 1 2d 1 sx 1 2d2 2! 1 sx 1 2d3 3! 1 ∙∙∙ But here the exponent in the numerator matches the number in the denominator whose factorial is taken. To make that happen in the given series, let’s multiply and divide by sx 1 2d3: o ` n−0 sx 1 2dn sn 1 3d! − sx 1 2d3 o ` n−0 sx 1 2dn13 sn 1 3d! −sx 1 2d23F sx 1 2d3 3! 1 sx 1 2d4 4! 1 ∙∙∙G We see that the series between brackets is just the series for e x12 with the first three terms missing. So

o ` n−0 sx 1 2dn sn 1 3d! −sx 1 2d23Fe x12 2 1 2 sx 1 2d 2 sx 1 2d2 2! G ■ 1. (a) Show that tan 1 2 x −cot 1 2 x 2 2 cot x.

(b) Find the sum of the series o ` n−1 2n tan x 2n 2. Let hPnj be a sequence of points determined as in the figure. Thus| AP1| −1, | PnPn11| −2n21, and angle APnPn11 is a right angle. Find limn l ` /Pn APn11. P∞ P¢ P£ P™ P¡ A Before you look at the solution of the example, cover it up and first try to solve the problem yourself. Problems Problems Plus

3. To construct the snowflake curve, start with an equilateral triangle with sides of length 1. Step 1 in the construction is to divide each side into three equal parts, construct an equilateral triangle on the middle part, and then delete the middle part (see the figure). Step 2 is to repeat step 1 for each side of the resulting polygon. This process is repeated at each succeeding step. The snowflake curve is the curve that results from repeating this process indefinitely.

(a) Let sn , ln , and pn represent the number of sides, the length of a side, and the total length of the nth approximating curve (the curve obtained after step n of the construction), respectively. Find formulas for sn , ln , and pn .

(b) Show that pn l ` as n l `.

(c) Sum an infinite series to find the area enclosed by the snowflake curve.

Note: Parts (b) and (c) show that the snowflake curve is infinitely long but encloses only a finite area. 4. Find the sum of the series 1 1 1 2 1 1 3 1 1 4 1 1 6 1 1 8 1 1 9 1 1 12 1 ∙∙∙

where the terms are the reciprocals of the positive integers whose only prime factors are 2s and 3s. 5. (a) Show that for xy ± 21, arctan x 2 arctan y −arctan x 2 y 1 1 xy

if the left side lies between 2y2 and y2.

(b) Show that arctan 120 119 2 arctan 1 239 −y4.

(c) Deduce the following formula of John Machin (1680–1751): 4 arctan 1 5 2 arctan 1 239 −

(d) Use the Maclaurin series for arctan to show that 0.1973955597 , arctan 1 5 , 0.1973955616

(e) Show that 0.004184075 , arctan 1 239 , 0.004184077

(f) Deduce that, correct to seven decimal places, < 3.1415927.

Machin used this method in 1706 to find correct to 100 decimal places. Recently, with the aid of computers, the value of has been computed to increasingly greater accuracy, well into the trillions of decimal places. 6. (a) Prove a formula similar to the one in Problem 5(a) but involving arccot instead of arctan.

(b) Find the sum of the series ` n−0 arccotsn 2 1 n 1 1d. 7. Use the result of Problem 5(a) to find the sum of the series g ` n−1 arctans2yn2d. 8. If a0 1 a1 1 a2 1 ∙∙∙1 ak −0, show that n l ` (a0sn 1 a1sn 1 1 1 a2sn 1 2 1 ∙∙∙1 aksn 1 k ) −0

If you don’t see how to prove this, try the problem-solving strategy of using analogy. Try the special cases k −1 and k −2 first. If you can see how to prove the assertion for these cases, then you will probably see how to prove it in general. FIGURE FOR PROBLEM 3 PS See Principles of Problem Solving following Chapter 1.

9. Find the interval of convergence of ` n−1 n3x n and find its sum. 10. Suppose you have a large supply of books, all the same size, and you stack them at the edge of a table, with each book extending farther beyond the edge of the table than the one beneath it. Show that it is possible to do this so that the top book extends entirely beyond the table. In fact, show that the top book can extend any distance at all beyond the edge of the table if the stack is high enough. Use the following method of stacking: The top book extends half its length beyond the second book. The second book extends a quarter of its length beyond the third. The third extends one-sixth of its length beyond the fourth, and so on. (Try it yourself with a deck of cards.) Consider centers of mass. 11. Find the sum of the series o ` n−2 lnS1 2 1 n 2D. 12. If p . 1, evaluate the expression 1 1 1 2 p 1 1 3p 1 1 4 p 1 ∙∙∙ 1 2 1 2 p 1 1 3p 2 1 4 p 1 ∙∙∙ 13. Suppose that circles of equal diameter are packed tightly in n rows inside an equilateral triangle. (The figure illustrates the case n −4.) If A is the area of the triangle and An is the total area occupied by the n rows of circles, show that n l ` An A −

2s3 14. A sequence hanj is defined recursively by the equations a0 −a1 −1 nsn 2 1dan −sn 2 1dsn 2 2dan21 2 sn 2 3dan22

Find the sum of the series ` n−0 an . 15. If the curve y −e 2xy10 sin x, x > 0, is rotated about the x-axis, the resulting solid looks like an infinite decreasing string of beads.

(a) Find the exact volume of the nth bead. (Use either a table of integrals or a computer algebra system.)

(b) Find the total volume of the beads. 16. Starting with the vertices P1s0, 1d, P2s1, 1d, P3s1, 0d, P4s0, 0d of a square, we construct further points as shown in the figure: P5 is the midpoint of P1P2, P6 is the midpoint of P2P3, P7 is the midpoint of P3P4, and so on. The polygonal spiral path P1P2P3P4P5P6P7 . . . approaches a point P inside the square.

(a) If the coordinates of Pn are sxn , ynd, show that 1 2 xn 1 xn11 1 xn12 1 xn13 −2 and find a similar equation for the y-coordinates.

(b) Find the coordinates of P. 17. Find the sum of the series o ` n−1

s21dn s2n 1 1d3n. 18. Carry out the following steps to show that 1 2 1 3 4 1 5 6 1 7 8 1 ∙∙∙−ln 2

(a) Use the formula for the sum of a finite geometric series (11.2.3) to get an expression for 1 2 x 1 x 2 2 x 3 1 ∙∙∙1 x 2n22 2 x 2n21 FIGURE FOR PROBLEM 10 FIGURE FOR PROBLEM 13 FIGURE FOR PROBLEM 16 P¡ P™ P¢ P£ P∞ Pß P¶ Pˆ P˜ P¡¸

(b) Integrate the result of part (a) from 0 to 1 to get an expression for 1 2 1 2 1 1 3 2 1 4 1 ∙∙∙1 2n 2 1 2 1 2n

as an integral.

(c) Deduce from part (b) that Z 1 2 1 3 4 1 5 6 1 ∙∙∙1 s2n 2 1ds2nd 2 y 1 1 x Z , y 0 x 2n dx

(d) Use part (c) to show that the sum of the given series is ln 2. 19. Find all the solutions of the equation 1 1 x 2! 1 x 2 4! 1 x 3 6! 1 x 4 8! 1 ∙∙∙−0

[Hint: Consider the cases x > 0 and x , 0 separately.] 20. Right-angled triangles are constructed as in the figure. Each triangle has height 1 and its base is the hypotenuse of the preceding triangle. Show that this sequence of triangles makes infinitely many turns around P by showing that

n is a divergent series. 21. Consider the series whose terms are the reciprocals of the positive integers that can be written in base 10 notation without using the digit 0. Show that this series is convergent and the sum is less than 90. 22. (a) Show that the Maclaurin series of the function f sxd − 1 2 x 2 x 2 is o ` n−1 fn x n

where fn is the nth Fibonacci number, that is, f1 −1, f2 −1, and fn −fn21 1 fn22 for n > 3. Find the radius of convergence of the series. [Hint: Write xys1 2 x 2 x 2d −c0 1 c1x 1 c2x 2 1 . . . and multiply both sides of this equation by 1 2 x 2 x 2.]

(b) By writing f sxd as a sum of partial fractions and thereby obtaining the Maclaurin series in a different way, find an explicit formula for the nth Fibonacci number. 23. Let u −1 1 x 3 3! 1 x 6 6! 1 x 9 9! 1 ∙∙∙ v −x 1 x 4 4! 1 x 7 7! 1 x 10 10! 1 ∙∙∙ w −x 2 2! 1 x 5 5! 1 x 8 8! 1 ∙∙∙

Show that u 3 1 v3 1 w3 2 3uvw −1. 24. Prove that if n . 1, the nth partial sum of the harmonic series is not an integer.

Hint: Let 2k be the largest power of 2 that is less than or equal to n and let M be the product of all odd integers that are less than or equal to n. Suppose that sn −m, an integer. Then M2ksn −M2km. The right side of this equation is even. Prove that the left side is odd by showing that each of its terms is an even integer, except for one. ¨¡ ¨™ ¨£ P FIGURE FOR PROBLEM 20
