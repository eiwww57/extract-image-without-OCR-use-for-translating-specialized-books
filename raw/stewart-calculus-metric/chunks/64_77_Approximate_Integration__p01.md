# 7.7 Approximate Integration

Approximate Integration

There are two situations in which it is impossible to find the exact value of a definite integral. The first situation arises from the fact that in order to evaluate y b a fsxd dx using the Fun­damental Theorem of Calculus we need to know an antiderivative of f. Sometimes, however, it is difficult, or even impossible, to find an antiderivative (see Section 7.5). For example, it is impossible to evaluate the following integrals exactly:

y | 0 ex 2 dx y | 1 | 1 21 s1 1 x 3 dx

The second situation arises when the function is determined from a scientific experi­ ment through instrument readings or collected data. There may be no formula for the function (see Example 5). 7.7 2. (a) Use a computer to evaluate the following integrals. (i) y sin x cos 2x dx | (ii) y sin 3x cos 7x dx | (iii) y sin 8x cos 3x dx (b) Based on the pattern of your responses in part (a), guess the value of the integral

y sin ax cos bx dx (c) Check your guess with the computer. Then prove it using the techniques of Section 7.2. For what values of a and b is it valid?

3. (a) Use a computer to evaluate the following integrals. (i) y ln x dx | (ii) y x ln x dx | (iii) y x 2 ln x dx (iv) y x 3 ln x dx (v) y x7 ln x dx (b) Based on the pattern of your responses in part (a), guess the value of

y x n ln x dx (c) Use integration by parts to prove the conjecture that you made in part (b). For what values of n is it valid?

4. (a) Use a computer to evaluate the following integrals. (i) y xe x dx | (ii) y x 2e x dx | (iii) y x 3e x dx (iv) y x 4e x dx (v) y x 5e x dx (b) Based on the pattern of your responses in part (a), guess the value of y x 6e x dx. Then use the computer to check your guess. (c) Based on the patterns in parts (a) and (b), make a conjecture as to the value of the integral y x ne x dx when n is a positive integer. (d) Use mathematical induction to prove the conjecture you made in part (c).

In both cases we need to find approximate values of definite integrals. We already know one such method. Recall that the definite integral is defined as a limit of Riemann sums, so any Riemann sum could be used as an approximation to the integral: if we divide fa, bg into n subintervals of equal length Dx −sb 2 adyn, then we have

y | a fsxd dx < o | b | n i−1 fsxi*d Dx

where x i* is any point in the ith subinterval fxi21, xig. If x i* is chosen to be the left end­ point of the interval, then x i* −xi21 and we have

1 y | a fsxd dx < Ln −o | b | n i−1 fsxi21d Dx

If fsxd > 0, then the integral represents an area and Equation 1 represents an approxima­ tion of this area by the rectangles shown in Figure 1(a). If we choose x i* to be the right endpoint, then x i* −xi and we have

2 y | a fsxd dx < Rn −o | b | n i−1 fsxid Dx

[See Figure 1(b).] The approximations Ln and Rn defined by Equations 1 and 2 are called the left endpoint approximation and right endpoint approximation, respectively.

■ The Midpoint and Trapezoidal Rules In Section 5.2 we considered the case where x i* in the Riemann sum is chosen to be the midpoint xi of the subinterval fxi21, xig. Figure 2 shows the midpoint approximation Mn for the area in Figure 1. It appears that Mn is a better approximation than either Ln or Rn.

Midpoint Rule y b a fsxd dx < Mn −Dx f fs x1d 1 fs x2d 1 ∙∙∙1 fs xndg

where Dx −b 2 a n

and xi −1 2sxi21 1 xid −midpoint of fxi21, xig

Another approximation, called the Trapezoidal Rule, results from averaging the approximations in Equations 1 and 2:

y | a fsxd dx < 1 | b 2 Fo n

i−1 fsxi21d Dx 1 o n

i−1 fsxid DxG −Dx 2 Fo n

i−1 s fsxi21d 1 fsxiddG −Dx 2 fs fsx0d 1 fsx1dd 1 s fsx1d 1 fsx2dd 1 ∙∙∙1 s fsxn21d 1 fsxnddg

−Dx 2 f fsx0d 1 2 fsx1d 1 2 fsx2d 1 ∙∙∙1 2 fsxn21d 1 fsxndg (a) Left endpoint approximation y

0 | x¸ | ⁄ | x™ | ‹ | x¢ | x

(b) Right endpoint approximation x¸ | ⁄ | x™ | ‹ | x¢ y

x 0

FIGURE 1

⁄– | x–™ | –‹ | –x¢ | x y

0

FIGURE 2 Midpoint approximation

Trapezoidal Rule

y | a fsxd dx < Tn −Dx | b 2 f fsx0d 1 2 fsx1d 1 2 fsx2d 1 ∙∙∙1 2 fsxn21d 1 fsxndg where Dx −sb 2 adyn and xi −a 1 i Dx.

The reason for the name Trapezoidal Rule can be seen from Figure 3, which illustrates the case with fsxd > 0 and n −4. The area of the trapezoid that lies above the ith subinterval is Dx S fsxi21d 1 fsxid 2 D −Dx 2 f fsxi21d 1 fsxidg

and if we add the areas of all these trapezoids, we get the right side of the Trapezoidal Rule.

EXAMPLE 1 Use (a) the Trapezoidal Rule and (b) the Midpoint Rule with n −5 to approximate the integral y 2 1 s1yxd dx. SOLUTION (a) With n −5, a −1, and b −2, we have Dx −s2 2 1dy5 −0.2, and so the Trape­zoidal Rule gives

y | 1 1 | 2 | x dx < T5 −0.2 2 f fs1d 1 2 fs1.2d 1 2 fs1.4d 1 2 fs1.6d 1 2 fs1.8d 1 fs2dg −0.1S 1 1 1 2 1.2 1 2 1.4 1 2 1.6 1 2 1.8 1 1 2D < 0.695635 This approximation is illustrated in Figure 4. (b) The midpoints of the five subintervals are 1.1, 1.3, 1.5, 1.7, and 1.9, so the Mid­ point Rule gives

y | 1 1 | 2 x dx < Dx f fs1.1d 1 fs1.3d 1 fs1.5d 1 fs1.7d 1 fs1.9dg

−1 5 S 1 1.1 1 1 1.3 1 1 1.5 1 1 1.7 1 1 1.9D < 0.691908 This approximation is illustrated in Figure 5. ■

■ Error Bounds for the Midpoint and Trapezoidal Rules In Example 1 we deliberately chose an integral whose value can be computed explicitly so that we can see how accurate the Trapezoidal and Midpoint Rules are. By the Funda­ mental Theorem of Calculus,

y | 1 1 | 2 | x dx −ln xg 1 | 2 −ln 2 −0.693147 . . . 0 y

x¸ | ⁄ | ¤ | ‹ | x¢ | x

FIGURE 3 Trapezoidal approximation

FIGURE 4 1 2 1 x y=

FIGURE 5 1 2 1 x y=

The error in using an approximation is defined to be the amount that needs to be added to the approximation to make it exact. From the values in Example 1 we see that the errors in the Trapezoidal and Midpoint Rule approximations for n −5 are ET < 20.002488 and EM < 0.001239 In general, we have ET −y b a fsxd dx 2 Tn and EM −y b a fsxd dx 2 Mn

The following tables show the results of calculations similar to those in Example 1, but for n −5, 10, and 20 and for the left and right endpoint approximations as well as the Trap­ezoidal and Midpoint Rules.

n | Ln | Rn | Tn | Mn

5 | 0.745635 | 0.645635 | 0.695635 | 0.691908 10 | 0.718771 | 0.668771 | 0.693771 | 0.692835 20 | 0.705803 | 0.680803 | 0.693303 | 0.693069

n | EL | ER | ET | EM

5 | 20.052488 | 0.047512 | 20.002488 | 0.001239 10 | 20.025624 | 0.024376 | 20.000624 | 0.000312 20 | 20.012656 | 0.012344 | 20.000156 | 0.000078

We can make several observations from these tables: 1. In all of the methods we get more accurate approximations when we increase the value of n. (But very large values of n result in so many arithmetic operations that we have to beware of accumulated round-off error.) 2. The errors in the left and right endpoint approximations are opposite in sign and appear to decrease by a factor of about 2 when we double the value of n. 3. The Trapezoidal and Midpoint Rules are much more accurate than the endpoint approximations. 4. The errors in the Trapezoidal and Midpoint Rules are opposite in sign and appear to decrease by a factor of about 4 when we double the value of n. 5. The size of the error in the Midpoint Rule is about half the size of the error in the Trapezoidal Rule.

Figure 6 shows why we can usually expect the Midpoint Rule to be more accurate than the Trapezoidal Rule. The area of a typical rectangle in the Midpoint Rule is the same as the area of the trapezoid ABCD whose upper side is tangent to the graph at P. The area of this trapezoid is closer to the area under the graph than is the area of the trapezoid AQRD used in the Trapezoidal Rule. [The midpoint error (shaded red) is smaller than the trapezoidal error (shaded blue).] These observations are corroborated in the following error estimates, which are proved in books on numerical analysis. Notice that Observation 4 corresponds to the n2 in each denominator because s2nd2 −4n2. The fact that the estimates depend on the size of the second derivative is not surprising if you look at Figure 6, because f 0sxd measures how much the graph is curved. [Recall that f 0sxd measures how fast the slope of y −fsxd changes.] y b a f sxd dx −approximation 1 error

Approximations to y | 1 1 | 2 x dx

Corresponding errors

It turns out that these observations are true in most cases.

C

P

D A B R

Q C

P

D A B

xi-1 xi i-1 x–i

FIGURE 6

3 Error Bounds Suppose | f 0sxd| < K for a < x < b. If ET and EM are the errors in the Trapezoidal and Midpoint Rules, then

|ET| < Ksb 2 ad3 12n2 and |EM| < Ksb 2 ad3 24n2

Let’s apply this error estimate to the Trapezoidal Rule approximation in Example 1. If fsxd −1yx, then f9sxd −21yx 2 and f 0sxd −2yx 3. Because 1 < x < 2, we have 1yx < 1, so | f 0sxd| −Z 2 x 3 Z < 2 13 −2

Therefore, taking K −2, a −1, b −2, and n −5 in the error estimate (3), we see that

|ET| < 2s2 2 1d3 12s5d2 − 1 150 < 0.006667

Comparing this error estimate of 0.006667 with the actual error of about 0.002488, we see that it can happen that the actual error is substantially less than the upper bound for the error given by (3).

EXAMPLE 2 How large should we take n in order to guarantee that the Trapezoidal and Midpoint Rule approximations for y 2 1 s1yxd dx are accurate to within 0.0001? SOLUTION We saw in the preceding calculation that | f 0sxd| < 2 for 1 < x < 2, so we can take K −2, a −1, and b −2 in (3). Accuracy to within 0.0001 means that the size of the error should be less than 0.0001. Therefore we choose n so that

2s1d3 12n2 , 0.0001

Solving the inequality for n, we get

n2 . 2 12s0.0001d

and so n . 1 s0.0006 < 40.8

Thus n −41 will ensure the desired accuracy. For the same accuracy with the Midpoint Rule we choose n so that

2s1d3 24n2 , 0.0001 and so n . 1 s0.0012 < 29 ■ K can be any number larger than all the values of | f 0sxd|, but smaller values of K give better error bounds.

It’s quite possible that a lower value for n would suffice, but 41 is the smallest value for which the error bound formula can guarantee accuracy to within 0.0001.

EXAMPLE 3 (a) Use the Midpoint Rule with n −10 to approximate the integral y1 0 ex 2 dx. (b) Give an upper bound for the error involved in this approximation.

SOLUTION (a) Since a −0, b −1, and n −10, the Midpoint Rule gives

y 1 0 ex 2dx < Dx f fs0.05d 1 fs0.15d 1 ∙∙∙1 fs0.85d 1 fs0.95dg

−0.1fe 0.0025 1 e 0.0225 1 e 0.0625 1 e 0.1225 1 e 0.2025 1 e 0.3025 1 e 0.4225 1 e 0.5625 1 e 0.7225 1 e 0.9025g < 1.460393

Figure 7 illustrates this approximation. (b) Since fsxd −ex 2, we have f9sxd −2xex 2 and f 0sxd −s2 1 4x 2dex 2. Also, since 0 < x < 1, we have x 2 < 1 and so 0 < f 0sxd −s2 1 4x 2dex 2 < 6e

Taking K −6e, a −0, b −1, and n −10 in the error estimate (3), we see that an upper bound for the error is

6es1d3 24s10d2 − e 400 < 0.007 ■

■ Simpson’s Rule Another rule for approximate integration results from using parabolas instead of straight line segments to approximate a curve. As before, we divide fa, bg into n subintervals of equal length h −Dx −sb 2 adyn, but this time we assume that n is an even number. Then on each consecutive pair of intervals we approximate the curve y −fsxd > 0 by a parabola as shown in Figure 8. If yi −fsxid, then Pisxi, yid is the point on the curve lying above x i . A typical parabola passes through three consecutive points Pi, Pi11, and Pi12 .

0 y

a=x¸ | ⁄ | x™ | x£ | x¢ | x∞ | xß=b | x P¸ P¡

P™ P¢ P£ Pß P∞

0 y

_h | h | x P¸(_h, y¸) P¡(0, ›)

P™(h, ﬁ)

To simplify our calculations, we first consider the case where x0 −2h, x1 −0, and x2 −h. (See Figure 9.) We know that the equation of the parabola through P0, P1, and P2 FIGURE 7 0 y

x 1 y=ex2

Error estimates give upper bounds for the error. They are theoretical, worst-case scenarios. The actual error in this case turns out to be about 0.0023.

FIGURE 8 FIGURE 9

is of the form y −Ax 2 1 Bx 1 C and so the area under the parabola from x −2h to x −h is

y h 2h sAx 2 1 Bx 1 Cd dx −2 y h 0 sAx 2 1 Cd dx −2FA x 3 3 1 CxG 0 h

−2SA h 3 3 1 ChD −h 3 s2Ah 2 1 6Cd

But, since the parabola passes through P0s2h, y0d, P1s0, y1d, and P2sh, y2d, we have y0 −As2hd2 1 Bs2hd 1 C −Ah 2 2 Bh 1 C y1 −C y2 −Ah 2 1 Bh 1 C

and therefore y0 1 4y1 1 y2 −2Ah 2 1 6C Thus we can rewrite the area under the parabola as

h 3 sy0 1 4y1 1 y2d

Now by shifting this parabola horizontally we do not change the area under it. This means that the area under the parabola through P0, P1, and P2 from x −x0 to x −x2 in Figure 8 is still h 3 sy0 1 4y1 1 y2d

Similarly, the area under the parabola through P2, P3, and P4 from x −x2 to x −x4 is h 3 sy2 1 4y3 1 y4d

If we compute the areas under all the parabolas in this manner and add the results, we get

y | a fsxd dx < h | b | 3 sy0 1 4y1 1 y2d 1 h 3 sy2 1 4y3 1 y4d 1 ∙∙∙1 h 3 syn22 1 4yn21 1 ynd

−h 3 sy0 1 4y1 1 2y2 1 4y3 1 2y4 1 ∙∙∙1 2yn22 1 4yn21 1 ynd Although we have derived this approximation for the case in which fsxd > 0, it is a rea­sonable approximation for any continuous function f and is called Simpson’s Rule after the English mathematician Thomas Simpson (1710–1761). Note the pattern of coefficients: 1, 4, 2, 4, 2, 4, 2, . . . , 4, 2, 4, 1.

Simpson’s Rule

y | a fsxd dx < Sn −Dx | b 3 f fsx0d 1 4 fsx1d 1 2 fsx2d 1 4 fsx3d 1 ∙∙∙ 1 2 fsxn22d 1 4 fsxn21d 1 fsxndg where n is even and Dx −sb 2 adyn. Here we have used Theorem 5.5.7. Notice that Ax 2 1 C is an even function and Bx is odd.

Simpson Thomas Simpson was a weaver who taught himself mathematics and went on to become one of the best English mathematicians of the 18th century. What we call Simpson’s Rule was actually known to Cavalieri and Gregory in the 17th century, but Simpson popularized it in his book Mathematical Dissertations (1743).

EXAMPLE 4 Use Simpson’s Rule with n −10 to approximate y2 1 s1yxd dx. SOLUTION Putting fsxd −1yx, n −10, and Dx −0.1 in Simpson’s Rule, we obtain

y | 1 1 | 2 x dx < S10

−Dx 3 f fs1d 1 4 fs1.1d 1 2 fs1.2d 1 4 fs1.3d 1 ∙∙∙1 2 fs1.8d 1 4 fs1.9d 1 fs2dg

−0.1 3 S 1 1 1 4 1.1 1 2 1.2 1 4 1.3 1 2 1.4 1 4 1.5 1 2 1.6 1 4 1.7 1 2 1.8 1 4 1.9 1 1 2D < 0.693150  ■

Notice that, in Example 4, Simpson’s Rule gives us a much better approximation sS10 < 0.693150d to the true value of the integral sln 2 < 0.693147. . .d than does the Trapezoidal Rule sT10 < 0.693771d or the Midpoint Rule sM10 < 0.692835d. It turns out (see Exercise 50) that the approximations in Simpson’s Rule are weighted averages of those in the Trapezoidal and Midpoint Rules:

S2n −1 | 3Tn 1 2 | 3Mn

(Recall that ET and EM usually have opposite signs and that |EM| is about half the size of |ET|.) In many applications of calculus we need to evaluate an integral even if no explicit formula is known for y as a function of x. A function may be given graphically or as a table of values of collected data. If there is evidence that the values are not changing rapidly, then Simpson’s Rule (or the Midpoint Rule or Trapezoidal Rule) can still be used to find an approximate value for y b a y dx, the integral of y with respect to x.

EXAMPLE 5 Figure 10 shows data traffic on the link from the United States to SWITCH, the Swiss academic and research network, during one full day. Dstd is the data throughput, measured in megabits per second sMbysd. Use Simpson’s Rule to estimate the total amount of data transmitted on the link from midnight to noon on that day.

0 2 4 6 D 8

3 | 6 | 9 | 12 | 15 | 18 | 21 24 t (hours)

SOLUTION Because we want the units to be consistent and Dstd is measured in mega­bits per second, we convert the units for t from hours to seconds. If we let Astd be the amount of data (in megabits) transmitted by time t, where t is measured in seconds, then A9std −Dstd. So, by the Net Change Theorem (see Section 5.4), the total amount FIGURE 10

of data transmitted by noon (when t −12 3 602 −43,200) is

As43,200d −y 43,200 0 Dstd dt

We estimate the values of Dstd at hourly intervals from the graph and compile them in the table.

t (hours) | t (seconds) | Dstd | t (hours) | t (seconds) | Dstd

0 | 0 | 3.2 | 7 | 25,200 | 1.3 1 | 3,600 | 2.7 | 8 | 28,800 | 2.8 2 | 7,200 | 1.9 | 9 | 32,400 | 5.7 3 | 10,800 | 1.7 | 10 | 36,000 | 7.1 4 | 14,400 | 1.3 | 11 | 39,600 | 7.7 5 | 18,000 | 1.0 | 12 | 43,200 | 7.9 6 | 21,600 | 1.1

Then we use Simpson’s Rule with n −12 and Dt −3600 to estimate the integral:

y 43,200 0 Astd dt < Dt 3 fDs0d 1 4Ds3600d 1 2Ds7200d 1 ∙∙∙1 4Ds39,600d 1 Ds43,200dg

< 3600 3 f3.2 1 4s2.7d 1 2s1.9d 1 4s1.7d 1 2s1.3d 1 4s1.0d

1 2s1.1d 1 4s1.3d 1 2s2.8d 1 4s5.7d 1 2s7.1d 1 4s7.7d 1 7.9g

−143,880

Thus the total amount of data transmitted from midnight to noon is about 144,000 megab­its, or 144 gigabits (18 gigabytes). ■

■ Error Bound for Simpson’s Rule The first table in the margin shows how Simpson’s Rule compares with the Midpoint Rule for the integral y2 1 s1yxd dx, whose value is about 0.69314718. The second table shows how the error ES in Simpson’s Rule decreases by a factor of about 16 when n is doubled. (In Exercises 27 and 28 you are asked to verify this for two additional inte­ grals.) That is consistent with the appearance of n 4 in the denominator of the following error estimate for Simpson’s Rule. It is similar to the estimates given in (3) for the Trape­ zoidal and Midpoint Rules, but it uses the fourth derivative of f.

4 Error Bound for Simpson’s Rule Suppose that | f s4dsxd| < K for a < x < b. If ES is the error involved in using Simpson’s Rule, then

|ES| < Ksb 2 ad5 180n 4

EXAMPLE 6 How large should we take n in order to guarantee that the Simpson’s Rule approximation for y 2 1 s1yxd dx is accurate to within 0.0001? n | Mn | Sn

4 | 0.69121989 | 0.69315453 8 | 0.69266055 | 0.69314765 16 | 0.69302521 | 0.69314721

n | EM | ES

4 | 0.00192729 | 20.00000735 8 | 0.00048663 | 20.00000047 16 | 0.00012197 | 20.00000003

SOLUTION If fsxd −1yx, then f s4dsxd −24yx 5. Since x > 1, we have 1yx < 1 and so | f s4dsxd| −Z 24 x 5 Z < 24 Therefore we can take K −24 in (4). Thus, for an error less than 0.0001, we should choose n so that 24s1d5 180n 4 , 0.0001

This gives n 4 . 24 180s0.0001d

and so n . 1 s 4 0.00075 < 6.04

Therefore n −8 (n must be even) gives the desired accuracy. (Compare this with Example 2, where we obtained n −41 for the Trapezoidal Rule and n −29 for the Midpoint Rule.) ■

EXAMPLE 7 (a) Use Simpson’s Rule with n −10 to approximate the integral y 1 0 ex 2 dx. (b) Estimate the error involved in this approximation.

SOLUTION (a) If n −10, then Dx −0.1 and Simpson’s Rule gives

y | 0 ex 2dx < Dx | 1 3 f fs0d 1 4 fs0.1d 1 2 fs0.2d 1 ∙∙∙1 2 fs0.8d 1 4 fs0.9d 1 fs1dg

−0.1 3 fe 0 1 4e 0.01 1 2e 0.04 1 4e 0.09 1 2e 0.16 1 4e 0.25 1 2e 0.36 1 4e 0.49 1 2e 0.64 1 4e 0.81 1 e 1g

< 1.462681

(b) The fourth derivative of fsxd −ex 2 is f s4dsxd −s12 1 48x 2 1 16x 4dex 2

and so, since 0 < x < 1, we have 0 < f s4dsxd < s12 1 48 1 16de 1 −76e

Therefore, putting K −76e, a −0, b −1, and n −10 in (4), we see that the error is at most 76es1d5 180s10d4 < 0.000115

(Compare this with Example 3.) Thus, correct to three decimal places, we have

y 1 0 ex 2 dx < 1.463 ■ Many calculators and software applications have a built-in algorithm that computes an approximation of a definite integral. Some of these algorithms use Simpson’s Rule; others use more sophisticated techniques such as adaptive numerical integration. This means that if a function fluctuates much more on a certain part of the interval than it does elsewhere, then that part gets divided into more sub­intervals. This strategy reduces the number of calculations required to achieve a prescribed accuracy.

Figure 11 illustrates the calculation in Example 7. Notice that the parabolic arcs are so close to the graph of y −ex 2 that they are practically indistinguishable from it.

0 y

x 1 y=ex2

FIGURE 11

7.7 Exercises
