# 5.1 The Area and Distance Problems

The Area and Distance Problems

In this section we discover that in trying to find the area under a curve or the distance traveled by a car, we end up with the same special type of limit.

■ The Area Problem We begin by attempting to solve the area problem: find the area of the region S that lies under the curve y −fsxd from a to b. This means that S, illustrated in Figure 1, is bounded by the graph of a continuous function f [where fsxd > 0], the vertical lines x −a and x −b, and the x-axis. In trying to solve the area problem we have to ask ourselves: what is the meaning of the word area? This question is easy to answer for regions with straight sides. For a rectangle, the area is defined as the product of the length and the width. The area of a triangle is half the base times the height. The area of a polygon is found by dividing it into triangles (as in Figure 2) and adding the areas of the triangles.

h

b A=lw | A= bh | A=A¡+A™+A£+A¢ l w

1 2 A¡ A™ A£ A¢

It isn’t so easy, however, to find the area of a region with curved sides. We all have an intuitive idea of what the area of a region is. But part of the area problem is to make this intuitive idea precise by giving an exact definition of area. Recall that in defining a tangent we first approximated the slope of the tangent line by slopes of secant lines and then we took the limit of these approximations. We pursue a sim­ilar idea for areas. We first approximate the region S by rectangles and then we take the limit of the sum of the areas of the approximating rectangles as we increase the number of rectangles. The follow­ing example illustrates the procedure.

EXAMPLE 1 Use rectangles to estimate the area under the parabola y −x 2 from 0 to 1 (the parabolic region S illustrated in Figure 3).

SOLUTION We first notice that the area of S must be somewhere between 0 and 1 because S is contained in a square with side length 1, but we can certainly do better than that. Suppose we divide S into four strips S1, S2, S3, and S4 by drawing the vertical lines x −1 | 4, x −1 | 2, and x −3 | 4 as in Figure 4(a).

(b) 0 1 (1, 1)

3 4 1 2 1 4 (a) 0 y

x 1 (1, 1) y=≈

3 4 1 2 1 4 S¢ S£ S™ S¡ y

x 5.1

Now is a good time to read (or reread) A Preview of Calculus, which discusses the unifying ideas of calculus and helps put in perspec­tive where we have been and where we are going.

0 y

a | b | x y=ƒ

S x=a x=b

FIGURE 1 S −hsx, yd| a < x < b, 0 < y < f sxdj

FIGURE 2

0 y

x 1 (1, 1)

y=≈

S

FIGURE 3

FIGURE 4

We can approximate each strip by a rectangle that has the same base as the strip and whose height is the same as the right edge of the strip [see Figure 4(b)]. In other words, the heights of these rectangles are the values of the function fsxd −x 2 at the right end­- points of the subintervals f0, 1 4g, f1 4, 1 2g, f1 2, 3 4g, and f3 4, 1g. Each rectangle has width 1 4 and the heights are (1 | 4) | 2, (1 | 2) | 2, (3 | 4) 2, and 12. If we let R4 be the sum of the areas of these approximating rectangles, we get

R4 −1 | 4 (1 | 4) 2 1 1 | 4 (1 | 2) | 2 1 1 | 4 (3 | 4) | 2 1 1 | 4 12 −15 32 −0.46875

From Figure 4(b) we see that the area A of S is less than R4, so

A , 0.46875

Instead of using the rectangles in Figure 4(b) we could use the smaller rectangles in Figure 5 whose heights are the values of f at the left endpoints of the subintervals. (The leftmost rectangle has collapsed because its height is 0.) The sum of the areas of these approximating rectangles is

L4 −1 | 4 02 1 1 | 4 (1 | 4) 2 1 1 | 4 (1 | 2) | 2 1 1 | 4 (3 | 4) | 2 −7 32 −0.21875

We see that the area of S is larger than L4, so we have lower and upper estimates for A:

0.21875 , A , 0.46875

We can repeat this procedure with a larger number of strips. Figure 6 shows what happens when we divide the region S into eight strips of equal width.

(a) Using left endpoints (b) Using right endpoints 0 1 (1, 1)

1 8 0 | 1 | 1 8 y=≈ (1, 1) y

x y

x

By computing the sum of the areas of the smaller rectangles sL8d and the sum of the areas of the larger rectangles sR8d, we obtain better lower and upper estimates for A:

0.2734375 , A , 0.3984375

So one possible answer to the question is to say that the true area of S lies somewhere between 0.2734375 and 0.3984375. We could obtain better estimates by increasing the number of strips. The table at the left shows the results of similar calculations (with a computer) using n rectangles whose heights are found with left endpoints sLnd or right endpoints sRnd. In particular, we see by using 50 strips that the area lies between 0.3234 and 0.3434. With 1000 strips we narrow it down even more: A lies between 0.3328335 and 0.3338335. A good estimate is obtained by averaging these numbers: A < 0.3333335. n 0 y

x 1 (1, 1)

3 4 1 2 1 4 y=≈

FIGURE 5

FIGURE 6 Approximating S with eight rectangles

n | L n | Rn

10 | 0.2850000 | 0.3850000 20 | 0.3087500 | 0.3587500 30 | 0.3168519 | 0.3501852 50 | 0.3234000 | 0.3434000 100 | 0.3283500 | 0.3383500 1000 | 0.3328335 | 0.3338335

From the values listed in the table in Example 1, it looks as if Rn is approaching 1 3 as n increases. We confirm this in the next example.

EXAMPLE 2 For the region S in Example 1, show that the approximating sums Rn approach 1 3, that is, lim n l ` Rn −1 3

SOLUTION Rn is the sum of the areas of the n rectangles in Figure 7. Each rectangle has width 1yn and the heights are the values of the function fsxd −x 2 at the points 1yn, 2yn, 3yn, . . . , nyn; that is, the heights are s1ynd2, s2ynd2, s3ynd2, . . . , snynd2. Thus

Rn −1 n fS 1 nD 1 1 n fS 2 nD 1 1 n fS 3 nD 1 ∙∙∙1 1 n fS n nD −1 n S 1 nD 2 1 1 n S 2 nD 2 1 1 n S 3 nD 2 1 ∙∙∙1 1 n S n nD 2

−1 n ∙ 1 n 2 s12 1 22 1 32 1 ∙∙∙1 n 2d

−1 n 3 s12 1 22 1 32 1 ∙∙∙1 n 2d

Here we need the formula for the sum of the squares of the first n positive integers:

1 12 1 22 1 32 1 ∙∙∙1 n 2 −nsn 1 1ds2n 1 1d 6

Perhaps you have seen this formula before. It is proved in Example 5 in Appendix E. Putting Formula 1 into our expression for Rn, we get

Rn −1 n 3 ∙ nsn 1 1ds2n 1 1d 6 −sn 1 1ds2n 1 1d 6n 2

Thus we have

lim n l ` Rn −lim n l ` sn 1 1ds2n 1 1d 6n 2

−lim n l ` 1 6 S n 1 1 n DS 2n 1 1 n D −lim n l ` 1 6 S1 1 1 | nDS2 1 1 | nD −1 6 1 2 −1 3  n

It can be shown that the approximating sums Ln in Example 2 also approach 1 3, that is,

lim n l ` Ln −1 3 FIGURE 7 1 n 0 y

x 1 (1, 1) y=≈

Here we are computing the limit of the sequence hRnj. Sequences and their limits will be studied in detail in Section 11.1. The idea is very similar to a limit at infinity (Section 2.6) except that in writing lim n l ` we restrict n to be a positive integer. In particular, we know that lim nl ` 1 n −0 When we write lim n l ` Rn −1 3 we mean that we can make Rn as close to 1 3 as we like by taking n sufficiently large.

From Figures 8 and 9 it appears that as n increases, both Ln and Rn become better and bet­ter approximations to the area of S. Therefore we define the area A to be the limit of the sums of the areas of the approximating rectangles, that is,

A −lim | n l ` Rn −lim | n l ` Ln −1 3

FIGURE 8 Right endpoints produce upper estimates because f sxd −x 2 is increasing. 1 0 y n=50 R∞¸=0.3434

1 0 y n=30 R£¸Å0.3502

0 | 1 | x | x | x y n=10 R¡¸=0.385

1 0 y n=10 L¡¸=0.285

x | 0 | 1 | x y n=30 L£¸Å0.3169

0 | 1 | x y n=50 L∞¸=0.3234

FIGURE 9 Left endpoints produce lower estimates because f sxd −x 2 is increasing.

Let’s apply the idea of Examples 1 and 2 to the more general region S of Figure 1. We start by subdividing S into n strips S1, S2, . . . , Sn of equal width as in Figure 10.

0 | a | b y

. . . | . . . | x y=ƒ

S¡ | S™ | S£ | Si | Sn

⁄ | x2 | ‹ | xi-1 | xi | xn-1 FIGURE 10

The width of the interval fa, bg is b 2 a, so the width of each of the n strips is

Dx −b 2 a n

These strips divide the interval fa, bg into n subintervals

fx0, x1g, | fx1, x2g, | fx2, x3g, | . . . , | fxn21, xng

where x0 −a and xn −b. The right endpoints of the subintervals are

x1 −a 1 Dx,

x2 −a 1 2 Dx,

x3 −a 1 3 Dx, ∙ ∙ ∙

and, in general, xi −a 1 i Dx. Now let’s approximate the ith strip Si by a rectangle with width Dx and height fsxid, which is the value of f at the right endpoint (see Figure 11). Then the area of the ith rectangle is fsxid Dx. What we think of intuitively as the area of S is approximated by the sum of the areas of these rectangles, which is

Rn −fsx1d Dx 1 fsx2d Dx 1 ∙∙∙1 fsxnd Dx

0 y

x Îx

f(xi)

a | ⁄ | x2 | ‹ | xi-1 | xi | b

Figure 12 shows this approximation for n −2, 4, 8, and 12. Notice that this approximation appears to become better and better as the number of strips increases, that is, as n l `. Therefore we define the area A of the region S in the following way.

0 y

a | ⁄ | x (a) n=2 0 y

a | ⁄ | x2 | ‹ | x (b) n=4 0 y

x a (c) n=8 0 y

b | b | b | a | b | x (d) n=12

FIGURE 12 FIGURE 11

2

A −lim n l ` Rn −lim n l ` f fsx1d Dx 1 fsx2d Dx 1 ∙∙∙1 fsxnd Dxg

It can be proved that the limit in Definition 2 always exists, since we are assuming that f is continuous. It can also be shown that we get the same value if we use left endpoints: 3 | A −lim | n l ` Ln −lim n l ` f fsx0d Dx 1 fsx1d Dx 1 ∙∙∙1 fsxn21d Dxg

In fact, instead of using left endpoints or right endpoints, we could take the height of the ith rectangle to be the value of f at any number xi* in the ith subinterval fxi21, xig. We call the numbers x1*, x2*, . . . , xn* the sample points. Figure 13 shows approximating rectangles when the sample points are not chosen to be endpoints. So a more general expression for the area of S is

4 A −lim n l ` f fsx1*d Dx 1 fsx 2*d Dx 1 ∙∙∙1 fsx n*d Dxg

0 | xi-1 | xi y

a | ⁄ | x2 | ‹ | xn-1 | b | x x¡* | x™* | x£* | xi* | xn* Îx

f(xi*)

NOTE To approximate the area under the graph of f we can form lower sums (or upper sums) by choosing the sample points xi* so that fsxi*d is the minimum (or maximum) value of f on the ith subinterval (see Figure 14). [Since f is continuous, we know that the minimum and maximum values of f exist on each subinterval by the Extreme Value Theorem.] It can be shown that an equivalent definition of area is the following: A is the unique number that is smaller than all the upper sums and bigger than all the lower sums.

0 y

0 | a | b | x y

0 | a | b | x y

a | b | x

(a) Lower sums | (b) Upper sums | (c) Upper and lower sums FIGURE 14 FIGURE 13 Definition The area A of the region S that lies under the graph of the continuous function f is the limit of the sum of the areas of approximating rectangles:

We saw in Examples 1 and 2, for instance, that the area (A −1 3) is trapped between all the left approximating sums Ln and all the right approximating sums Rn. The function in those examples, fsxd −x 2, happens to be increasing on f0, 1g and so the lower sums arise from left endpoints and the upper sums from right endpoints. (See Figures 8 and 9.)

We often use sigma notation to write sums with many terms more compactly. For instance, o n

i−1 fsxid Dx −fsx1d Dx 1 fsx2d Dx 1 ∙∙∙1 fsxnd Dx

So the expressions for area in Equations 2, 3, and 4 can be written as follows:

A −lim n l ` o n

i−1 fsxid Dx

A −lim n l ` o n

i−1 fsxi21d Dx

A −lim n l ` o n

i−1 fsxi*d Dx

We can also rewrite Formula 1 in the following way:

o n

i−1 i 2 −nsn 1 1ds2n 1 1d 6

EXAMPLE 3 Let A be the area of the region that lies under the graph of fsxd −e2x between x −0 and x −2. (a) Using right endpoints, find an expression for A as a limit. Do not evaluate the limit. (b) Estimate the area by taking the sample points to be midpoints and using four sub­- intervals and then ten subintervals.

SOLUTION (a) Since a −0 and b −2, the width of a subinterval is

Dx −2 2 0 n −2 n

So x1 −2yn, x2 −4yn, x3 −6yn, xi −2iyn, and xn −2nyn. The sum of the areas of the approximating rectangles is

Rn −fsx1d Dx 1 fsx2d Dx 1 ∙∙∙1 fsxnd Dx −e2x1 Dx 1 e2x2 Dx 1 ∙∙∙1 e2xn Dx −e22ynS 2 nD 1 e24ynS 2 nD 1 ∙∙∙1 e22nynS 2 nD According to Definition 2, the area is

A −lim n l ` Rn −lim n l ` 2 n se22yn 1 e24yn 1 e26yn 1 ∙∙∙1 e22nynd

Using sigma notation we could write

A −lim n l ` 2 n o n

i−1 e22iyn If you need practice with sigma notation, look at the examples and try some of the exercises in Appendix E. This tells us to end with i=n. This tells us to add. This tells us to start with i=m. µ f(xi) Îx n

i=m

It is difficult to evaluate this limit directly by hand, but with the aid of a computer algebra system it isn’t hard (see Exercise 32). In Section 5.3 we will be able to find A more easily using a different method. (b) With n −4 the subintervals of equal width Dx −0.5 are f0, 0.5g, f0.5, 1g, f1, 1.5g, and f1.5, 2g. The midpoints of these subintervals are x1* −0.25, x2* −0.75, x3* −1.25, and x4* −1.75, and the sum M4 of the areas of the four approximating rectangles (see Fig­ure 15) is M4 −o 4

i−1 fsxi*d Dx

−fs0.25d Dx 1 fs0.75d Dx 1 fs1.25d Dx 1 fs1.75d Dx −e20.25s0.5d 1 e20.75s0.5d 1 e21.25s0.5d 1 e21.75s0.5d −0.5se20.25 1 e20.75 1 e21.25 1 e21.75d < 0.8557 So an estimate for the area is A < 0.8557 With n −10 the subintervals are f0, 0.2g, f0.2, 0.4g, . . . , f1.8, 2g and the midpoints are x1* −0.1, x2* −0.3, x3* −0.5, . . . , x10* −1.9. Thus A < M10 −fs0.1d Dx 1 fs0.3d Dx 1 fs0.5d Dx 1 ∙∙∙1 fs1.9d Dx −0.2se20.1 1 e20.3 1 e20.5 1 ∙∙∙1 e21.9d < 0.8632 From Figure 16 it appears that this estimate is better than the estimate with n −4. n

■ The Distance Problem In Section 2.1 we considered the velocity problem: find the velocity of a moving object at a given instant if the distance of the object (from a starting point) is known at all times. Now let’s consider the distance problem: find the distance traveled by an object during a certain time period if the velocity of the object is known at all times. (In a sense this is the inverse problem of the velocity problem.) If the velocity remains constant, then the distance problem is easy to solve by means of the formula

distance −velocity 3 time But if the velocity varies, it’s not so easy to find the distance traveled. We investigate the problem in the following example.

EXAMPLE 4 Suppose the odometer on our car is broken and we want to estimate the distance driven over a 30-second time interval. We take speedometer readings every five seconds and record them in the following table:

Time (s) | 0 | 5 | 10 | 15 | 20 | 25 | 30 Velocity (kmyh) 27 | 34 | 39 | 47 | 51 | 50 | 45

In order to have the time and the velocity in consistent units, let’s convert the velocity readings to meters per second (1 kmyh − 1000y3600 mys):

Time (s) | 0 | 5 | 10 | 15 | 20 | 25 | 30 Velocity (mys) 8 | 9 | 10 | 12 | 13 | 12 | 11 1 2 1 y=e–®

0 y

x

FIGURE 15

FIGURE 16 y=e–®

1 1

0 y

x 2

During the first five seconds the velocity doesn’t change very much, so we can estimate the distance traveled during that time by assuming that the velocity is constant. If we take the velocity during that time interval to be the initial velocity (8 mys), then we obtain the approximate distance traveled during the first five seconds:

8 mys 3 5 s −40 m

Similarly, during the second time interval the velocity is approximately constant and we take it to be the velocity when t −5 s. So our estimate for the distance traveled from t −5 s to t −10 s is 9 mys 3 5 s −45 m

If we add similar estimates for the other time intervals, we obtain an estimate for the total distance traveled:

s8 3 5d 1 s9 3 5d 1 s10 3 5d 1 s12 3 5d 1 s13 3 5d 1 s12 3 5d −320 m

We could just as well have used the velocity at the end of each time period instead of the velocity at the beginning as our assumed constant velocity. Then our estimate becomes

s9 3 5d 1 s10 3 5d 1 s12 3 5d 1 s13 3 5d 1 s12 3 5d 1 s11 3 5d −335 m

Now let’s sketch an approximate graph of the velocity function of the car along with rectangles whose heights are the initial velocities for each time interval [see Figure 17(a)]. The area of the first rectangle is 8 3 5 −40, which is also our estimate for the distance traveled in the first five seconds. In fact, the area of each rectangle can be interpreted as a distance because the height represents velocity and the width represents time. The sum of the areas of the rectangles in Figure 17(a) is L6 −320, which is our initial estimate for the total distance traveled. If we want a more accurate estimate, we could take velocity readings more often, as illustrated in Figure 17(b). You can see that the more velocity readings we take, the closer the sum of the areas of the rectangles gets to the exact area under the velocity curve [see Figure 17(c)]. This suggests that the total distance traveled is equal to the area under the velocity graph. n

In general, suppose an object moves with velocity v −fstd, where a < t < b and fstd > 0 (so the object always moves in the positive direction). We take velocity readings at times t0 s− ad, t1, t2, . . . , tn s− bd so that the velocity is approximately constant on each subinterval. If these times are equally spaced, then the time between consecutive readings is Dt −sb 2 adyn. During the first time interval the velocity is approximately fst0d and so the distance traveled is approximately fst0d Dt. Similarly, the distance traveled during the second time interval is about fst1d Dt and the total distance traveled during the time inter­val fa, bg is approximately

fst0d Dt 1 fst1d Dt 1 ∙∙∙1 fstn21d Dt −o n

i−1 fsti21d Dt

If we use the velocity at right endpoints instead of left endpoints, our estimate for the total distance becomes

fst1d Dt 1 fst2d Dt 1 ∙∙∙1 fstnd Dt −o n

i−1 fstid Dt 10 20 10 20

5 15

30 0 √

t

(a)

10 20 10 20

30 0 √

t

(b)

10 20 10 20 5 15

5 15

30 0 √

t

(c)

FIGURE 17

The more frequently we measure the velocity, the more accurate our estimates become, so it seems plausible that the exact distance d traveled is the limit of such expressions:

5 | d −lim | nl` o n

i−1 fsti21d Dt −lim nl` o n

i−1 fstid Dt

We will see in Section 5.4 that this is indeed true. Because Equation 5 has the same form as our expressions for area in Equations 2 and 3, it follows that the distance traveled is equal to the area under the graph of the velocity func­tion. In Chapters 6 and 8 we will see that other quantities of interest in the natural and social sciences — such as the work done by a variable force or the cardiac output of the heart — can also be interpreted as the area under a curve. So when we compute areas in this chapter, bear in mind that they can be interpreted in a variety of practical ways.

5.1 Exercises

1. (a) By reading values from the given graph of f, use five rect­angles to find a lower estimate and an upper estimate for the area under the given graph of f from x −0 to x −10. In each case sketch the rectangles that you use. (b) Find new estimates using ten rectangles in each case.

y

0 | 4 | x 4

2 y=ƒ

8

2. (a) Use six rectangles to find estimates of each type for the area under the given graph of f from x −0 to x −12. (i) L6 (sample points are left endpoints) (ii) R6 (sample points are right endpoints) (iii) M6 (sample points are midpoints) (b) Is L6 an underestimate or overestimate of the true area? (c) Is R6 an underestimate or overestimate of the true area? (d) Which of the numbers L6, R6, or M6 gives the best estimate? Explain.

y

0 | 4 | x 4 8

y=ƒ

8 12 3. (a) Estimate the area under the graph of f sxd −1yx from x −1 to x −2 using four approximating rectangles and right endpoints. Sketch the graph and the rectangles. Is your estimate an underestimate or an overestimate? (b) Repeat part (a) using left endpoints.

4. (a) Estimate the area under the graph of f sxd −sin x from x −0 to x −y2 using four approximating rect­ angles and right endpoints. Sketch the graph and the rectangles. Is your estimate an underestimate or an overestimate? (b) Repeat part (a) using left endpoints.

5. (a) Estimate the area under the graph of f sxd −1 1 x 2 from x −21 to x −2 using three rectangles and right end­ points. Then improve your estimate by using six rect­ angles. Sketch the curve and the approximating rectangles. (b) Repeat part (a) using left endpoints. (c) Repeat part (a) using midpoints. (d) From your sketches in parts (a) – (c), which estimate appears to be the most accurate?

6. (a) Graph the function f sxd −e x2x 2 0 < x < 2 (b) Estimate the area under the graph of f using four approximating rectangles and taking the sample points to be (i) right endpoints and (ii) midpoints. In each case sketch the curve and the rectangles. (c) Improve your estimates in part (b) by using eight rectangles.

7. Evaluate the upper and lower sums for f sxd −6 2 x 2, 22 < x < 2, with n −2, 4, and 8. Illustrate with diagrams like Figure 14. ;

8. Evaluate the upper and lower sums for f sxd −1 1 cossxy2d 2 < x < with n −3, 4, and 6. Illustrate with diagrams like Figure 14. 9. The speed of a runner increased steadily during the first three seconds of a race. Her speed at half-second intervals is given in the table. Find lower and upper estimates for the distance that she traveled during these three seconds.

t (s) | 0 | 0.5 | 1.0 | 1.5 | 2.0 | 2.5 | 3.0

v (mys) | 0 | 1.9 | 3.3 | 4.5 | 5.5 | 5.9 | 6.2

10. The table shows speedometer readings at 10-second intervals during a 1-minute period for a car racing at the Daytona International Speedway in Florida. (a) Estimate the distance the race car traveled during this time period using the velocities at the beginning of the time intervals. (b) Give another estimate using the velocities at the end of the time periods. (c) Are your estimates in parts (a) and (b) upper and lower estimates? Explain.

Time(s) Velocity (miyh)

0 182.9 10 168.0 20 106.6 30 99.8 40 124.5 50 176.1 60 175.6

11. Oil leaked from a tank at a rate of rstd liters per hour. The rate decreased as time passed and values of the rate at twohour time intervals are shown in the table. Find lower and upper estimates for the total amount of oil that leaked out.

t (h) | 0 | 2 | 4 | 6 | 8 | 10

rstd (Lyh) | 8.7 | 7.6 | 6.8 | 6.2 | 5.7 | 5.3

12. When we estimate distances from velocity data, it is sometimes necessary to use times t0, t1, t2, t3, . . . that are not equally spaced. We can still estimate distances using the time periods Dti −ti 2 ti21. For example, in 1992 the space shuttle Endeavour was launched on mission STS-49 in order to install a new perigee kick motor in an Intelsat communications satellite. The table, provided by NASA, gives the velocity data for the shuttle between liftoff and the jettisoning of the solid rocket boosters. Use these data to estimate the height above the earth’s surface of the Endeavour, 62 seconds after liftoff.

Event | Time ssd | Velocity smysd

Launch | 0 | 0 Begin roll maneuver | 10 | 56 End roll maneuver | 15 | 97 Throttle to 89% | 20 | 136 Throttle to 67% | 32 | 226 Throttle to 104% | 59 | 404 Maximum dynamic pressure | 62 | 440 Solid rocket booster separation 125 1265

13. The velocity graph of a braking car is shown. Use it to esti­mate the distance traveled by the car while the brakes are applied.

√

t (seconds) 0 2 15 10 5

4 6 (m/s)

14. The velocity graph of a car accelerating from rest to a speed of 120 kmyh over a period of 30 seconds is shown. Estimate the distance traveled during this period.

40 80 120 √

t (seconds) 0 | 10 | 20 | 30 (km/h)

15. In a person infected with measles, the virus level N (measured in number of infected cells per mL of blood plasma) reaches a peak density at about t −12 days (when a rash appears) and then decreases fairly rapidly as a result of immune response. The area under the graph of Nstd from t −0 to t −12 (as shown in the figure) is equal to the total amount of infection needed to develop symptoms (measured in density of infected cells 3 time). The function N has been modeled by the function f std −2tst 2 21dst 1 1d Use this model with six subintervals and their midpoints to

(b) Show that

Rn 2 Ln −b 2 a n f f sbd 2 f sadg

Then draw a diagram to illustrate this equation by showing that the n rectangles representing Rn 2 Ln can be reassem­bled to form a single rectangle whose area is the right-hand side of the equation. (c) Deduce that

Rn 2 A , b 2 a n f f sbd 2 f sadg

26. If A is the area under the curve y −e x from 1 to 3, use Exercise 25 to find a value of n such that Rn 2 A , 0.0001.

27–28 With a programmable calculator (or a computer), it is pos­sible to evaluate the expressions for the sums of areas of approximating rectangles, even for large values of n, using looping. (On a TI use the Is. command or a For-EndFor loop, on a Casio use Isz, on an HP or in BASIC use a FOR-NEXT loop.) Compute the sum of the areas of approximating rect­angles using equal subintervals and right end­points for n −10, 30, 50, and 100. Then guess the value of the exact area. 27. The region under y −x 4 from 0 to 1 28. The region under y −cos x from 0 to y2

29–30 Some computer algebra systems have commands that will draw approximating rectangles and evaluate the sums of their areas, at least if xi* is a left or right endpoint. (For instance, in Maple use leftbox, rightbox, leftsum, and rightsum.) 29. Let f sxd −1ysx 2 1 1d, 0 < x < 1. (a) Find the left and right sums for n −10, 30, and 50. (b) Illustrate by graphing the rectangles in part (a). (c) Show that the exact area under f lies between 0.780 and 0.791.

30. Let f sxd −ln x, 1 < x < 4. (a) Find the left and right sums for n −10, 30, and 50. (b) Illustrate by graphing the rectangles in part (a). (c) Show that the exact area under f lies between 2.50 and 2.59.

31. (a) Express the area under the curve y −x 5 from 0 to 2 as a limit. (b) Use a computer algebra system to find the sum in your expression from part (a). (c) Evaluate the limit in part (a).

32. Find the exact area of the region under the graph of y −e2x from 0 to 2 by using a computer algebra system to evaluate the sum and then the limit in Example 3(a). Compare your answer with the estimate obtained in Example 3(b). estimate the total amount of infection needed to develop symptoms of measles.

0 N

t (days) 21 12 N=f(t) 1000

Source: J. M. Heffernan et al., “An In-Host Model of Acute Infection: Measles as a Case Study,” Theoretical Population Biology 73 (2006): 134– 47.

16–19 Use Definition 2 to find an expression for the area under the graph of f as a limit. Do not evaluate the limit. 16. fsxd −x 2e x, 0 < x < 4

17. fsxd −2 1 sin2x, 0 < x <

18. fsxd −x 1 ln x, 3 < x < 8

19. fsxd −xsx 3 1 8, 1 < x < 5

20–23 Determine a region whose area is equal to the given limit. Do not evaluate the limit.

20. lim n l ` o n

i−1 1 nS i nD 3

21. lim n l ` o n

i−1 2 n 1 1 1 s2iynd

22. lim n l ` o n

i−1 3 n Î1 1 3i n

23. lim n l ` o n

i−1 4n tan i 4n

24. (a) Use Definition 2 to express the area under the curve y −x3 from 0 to 1 as a limit. (b) The following formula for the sum of the cubes of the first n integers is proved in Appendix E. Use it to evaluate the limit in part (a). 13 1 23 1 33 1 ∙∙∙1 n 3 −F nsn 1 1d 2 G 2

25. Let A be the area under the graph of an increasing continuous function f from a to b, and let ­Ln and Rn be the approximations to A with n subintervals using left and right endpoints, respectively. (a) How are A, Ln, and Rn related?
