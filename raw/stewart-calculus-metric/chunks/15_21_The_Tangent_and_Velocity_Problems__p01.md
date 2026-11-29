# 2.1 The Tangent and Velocity Problems

# CHAPTER 2    Limits and Derivatives

The Tangent and Velocity Problems In this section we see how limits arise when we attempt to find the tangent to a curve or the velocity of an object. ■ The Tangent Problem The word tangent is derived from the Latin word tangens, which means “touching.” We can think of a tangent to a curve as a line that touches the curve and follows the same direction as the curve at the point of contact. How can this idea be made precise? For a circle we could simply follow Euclid and say that a tangent is a line that intersects the circle once and only once, as in Figure 1(a). For more complicated curves this definition is inadequate. Figure l(b) shows a line that appears to be a tangent to the curve C at point P, but it intersects C twice. To be specific, let’s look at the problem of trying to find a tangent line to the parabola y −x 2 in the following example. EXAMPLE 1 Find an equation of the tangent line to the parabola y −x 2 at the point Ps1, 1d. SOLUTION We will be able to find an equation of the tangent line as soon as we know its slope m. The difficulty is that we know only one point, P, on , whereas we need two points to compute the slope. But observe that we can compute an approximation to m by choosing a nearby point Qsx, x 2d on the parabola (as in Figure 2) and computing the slope mPQ of the secant line PQ. (A secant line, from the Latin word secans, meaning cutting, is a line that cuts [intersects] a curve more than once.) We choose x ± 1 so that Q ± P. Then mPQ −x 2 2 1 x 2 1 For instance, for the point Qs1.5, 2.25d we have mPQ −2.25 2 1 1.5 2 1 −1.25 0.5 −2.5 The tables in the margin show the values of mPQ for several values of x close to 1. The closer Q is to P, the closer x is to 1 and, it appears from the tables, the closer mPQ is to 2. This suggests that the slope of the tangent line should be m −2. We say that the slope of the tangent line is the limit of the slopes of the secant lines, and we express this symbolically by writing Q lP mPQ −m and lim x l 1 x 2 2 1 x 2 1 −2 Assuming that the slope of the tangent line is indeed 2, we use the point-slope form of the equation of a line [ y 2 y1 −msx 2 x1d, see Appendix B] to write the equation of the tangent line through s1, 1d as

y 2 1 −2sx 2 1d or y −2x 2 1 ■ 2.1 (a) (b) P FIGURE 1 y y=≈ Q{x, ≈} P(1, 1) FIGURE 2 mPQ 1.5 2.5 1.1 2.1 1.01 2.01 1.001 2.001 mPQ 0.5 1.5 0.9 1.9 0.99 1.99 0.999 1.999

SECTION 2.1 The Tangent and Velocity Problems Figure 3 illustrates the limiting process that occurs in Example 1. As Q approaches P along the parabola, the corresponding secant lines rotate about P and approach the tangent line . Q approaches P from the right Q approaches P from the left P y Q P y Q P y Q P y Q P y Q P y Q Many functions that occur in the sciences are not described by explicit equations; they are defined by experimental data. The next example shows how to estimate the slope of the tangent line to the graph of such a function. EXAMPLE 2 A pulse laser operates by storing charge on a capacitor and releasing it suddenly when the laser is fired. The data in the table describe the charge Q remaining on the capacitor (measured in coulombs) at time t (measured in seconds after the laser is fired). Use the data to draw the graph of this function and estimate the slope of the tangent line at the point where t −0.04. (Note: The slope of the tangent line represents the electric current flowing from the capacitor to the laser [measured in amperes].) SOLUTION In Figure 4 we plot the given data and use these points to sketch a curve that approximates the graph of the function. Q t 0.02 0.04 0.06 0.08 0.1 (seconds) (coulombs) FIGURE 3 t Q 0.02 8.187 0.04 6.703 0.06 5.488 0.08 4.493 0.1 3.676 FIGURE 4

# CHAPTER 2    Limits and Derivatives

Given the points Ps0.04, 6.703d and Rs0, 10d on the graph, we find that the slope of the secant line PR is mPR −10 2 6.703 0 2 0.04 −282.425 The table at the left shows the results of similar calculations for the slopes of other secant lines. From this table we would expect the slope of the tangent line at t −0.04 to lie somewhere between 274.20 and 260.75. In fact, the average of the slopes of the two closest secant lines is 2s274.20 2 60.75d −267.475 So, by this method, we estimate the slope of the tangent line to be about 267.5. Another method is to draw an approximation to the tangent line at P and measure the sides of the triangle ABC, as in Figure 5. t Q A B P 0.02 0.04 0.06 0.08 0.1 (seconds) (coulombs) This gives an estimate of the slope of the tangent line as

|BC| < 2 8.0 2 5.4 0.06 2 0.02 −265.0 ■ ■ The Velocity Problem If you watch the speedometer of a car as you drive in city traffic, you see that the speed doesn’t stay the same for very long; that is, the velocity of the car is not constant. We assume from watching the speedometer that the car has a definite velocity at each moment, but how is the “instantaneous” velocity defined? Let’s consider the velocity problem: Find the instantaneous velocity of an object moving along a straight path at a specific time if the position of the object at any time is known. In the next example, we investigate the velocity of a falling ball. Through experiments carried out four centuries ago, Galileo discovered that the distance fallen by any freely falling body is proportional to the square of the time it has been falling. (This model for free fall neglects air resistance.) If the distance fallen after t seconds is denoted by sstd and measured in meters, then (at the earth’s surface) Galileo’s observation is expressed by the equation sstd −4.9t 2 R mPR (0, 10) 282.425 (0.02, 8.187) 274.200 (0.06, 5.488) 260.750 (0.08, 4.493) 255.250 (0.1, 3.676) 250.450 FIGURE 5 The physical meaning of the answer in Example 2 is that the electric current flowing from the capacitor to the laser after 0.04 seconds is about 265 amperes.

SECTION 2.1 The Tangent and Velocity Problems XAMPLE 3 Suppose that a ball is dropped from the upper observation deck of he CN Tower in Toronto, 450 m above the ground. Find the velocity of the ball after seconds. OLUTION The difficulty in finding the instantaneous velocity at 5 seconds is that e are dealing with a single instant of time st −5d, so no time interval is involved. owever, we can approximate the desired quantity by computing the average velocity ver the brief time interval of a tenth of a second from t −5 to t −5.1: average velocity −change in position time elapsed −ss5.1d 2 ss5d 0.1 −4.9s5.1d2 2 4.9s5d2 0.1 −49.49 mys he following table shows the results of similar calculations of the average velocity over successively smaller time periods. Time interval Average velocity smysd 5 < t < 5.1 49.49 5 < t < 5.05 49.245 5 < t < 5.01 49.049 5 < t < 5.001 49.0049 It appears that as we shorten the time period, the average velocity is becoming closer to 49 mys. The instantaneous velocity when t −5 is defined to be the limiting value of these average velocities over shorter and shorter time periods that start at t −5. Thus it appears that the (instantaneous) velocity after 5 seconds is 49 mys. ■ You may have the feeling that the calculations used in solving this problem are very similar to those used earlier in this section to find tangents. In fact, there is a close connection between the tangent problem and the velocity problem. If we draw the graph of the distance function of the ball (as in Figure 6) and we consider the points Ps5, 4.9s5d 2d and Qs5 1 h, 4.9s5 1 hd2d on the graph, then the slope of the secant line PQ is mPQ −4.9s5 1 hd2 2 4.9s5d 2 s5 1 hd 2 5 which is the same as the average velocity over the time interval f5, 5 1 hg. Therefore the velocity at time t −5 (the limit of these average velocities as h approaches 0) must be equal to the slope of the tangent line at P (the limit of the slopes of the secant lines). Examples 1 and 3 show that in order to solve tangent and velocity problems we must be able to find limits. After studying methods for computing limits in the next five sections, we will return to the problems of finding tangents and velocities in Section 2.7. FIGURE 6 t s Q 5+h slope of secant line average velocity P s=4.9t@ t s slope of tangent line instantaneous velocity P s=4.9t@ Steve Allen / Stockbyte / Getty Images CN Tower in Toronto

# CHAPTER 2    Limits and Derivatives

2.1 Exercises 1. A tank holds 1000 liters of water, which drains from the bottom of the tank in half an hour. The values in the table show the volume V of water remaining in the tank (in liters) after t minutes. t smind V sLd

(a) If P is the point s15, 250d on the graph of V, find the slopes of the secant lines PQ when Q is the point on the graph with t −5, 10, 20, 25, and 30.

(b) Estimate the slope of the tangent line at P by averaging the slopes of two secant lines.

(c) Use a graph of V to estimate the slope of the tangent line at P. (This slope represents the rate at which the water is flowing from the tank after 15 minutes.) 2. A student bought a smartwatch that tracks the number of steps she walks throughout the day. The table shows the number of steps recorded t minutes after 3:00 pm on the first day she wore the watch. t smind Steps

(a) Find the slopes of the secant lines corresponding to the given intervals of t. What do these slopes represent? (i) [0, 40] (ii) [10, 20] (iii) [20, 30]

(b) Estimate the student’s walking pace, in steps per minute, at 3:20 pm by averaging the slopes of two secant lines. 3. The point Ps2, 21d lies on the curve y −1ys1 2 xd.

(a) If Q is the point sx, 1ys1 2 xdd, find the slope of the secant line PQ (correct to six decimal places) for the following values of x : (i) 1.5 (ii) 1.9 (iii) 1.99 (iv) 1.999 (v) 2.5 (vi) 2.1 (vii) 2.01 (viii) 2.001

(b) Using the results of part (a), guess the value of the slope of the tangent line to the curve at Ps2, 21d.

(c) Using the slope from part (b), find an equation of the tangent line to the curve at Ps2, 21d. 4. The point Ps0.5, 0d lies on the curve y −cos x .

(a) If Q is the point sx, cos xd, find the slope of the secant line PQ (correct to six decimal places) for the following values of x : (i) 0 (ii) 0.4 (iii) 0.49 (iv) 0.499 (v) 1 (vi) 0.6 (vii) 0.51 (viii) 0.501

(b) Using the results of part (a), guess the value of the slope of the tangent line to the curve at Ps0.5, 0d.

(c) Using the slope from part (b), find an equation of the tangent line to the curve at Ps0.5, 0d.

(d) Sketch the curve, two of the secant lines, and the tangent line. 5. The deck of a bridge is suspended 80 meters above a river. If a pebble falls off the side of the bridge, the height, in meters, of the pebble above the water surface after t seconds is given by y −80 2 4.9t 2.

(a) Find the average velocity of the pebble for the time period beginning when t −4 and lasting (i) 0.1 seconds (ii) 0.05 seconds (iii) 0.01 seconds

(b) Estimate the instantaneous velocity of the pebble after 4 seconds. 6. If a rock is thrown upward on the planet Mars with a velocity of 10 mys, its height in meters t seconds later is given by y −10 t 2 1.86t 2.

(a) Find the average velocity over the given time intervals: (i) [1, 2] (ii) [1, 1.5] (iii) [1, 1.1] (iv) [1, 1.01] (v) [1, 1.001]

(b) Estimate the instantaneous velocity when t −1. 7. The table shows the position of a motorcyclist after acceler­ ating from rest. t ssecondsd s (meters) 1.5 6.3 14.2 24.1 38.0 53.9

(a) Find the average velocity for each time period: (i) f2, 4g (ii) f3, 4g (iii) f4, 5g (iv) f4, 6g

(b) Use the graph of s as a function of t to estimate the instantaneous velocity when t −3. 8. The displacement (in centimeters) of a particle moving back and forth along a straight line is given by the equation of motion s −2 sin t 1 3 cos t, where t is measured in seconds.

(a) Find the average velocity during each time period: (i) f1, 2g (ii) f1, 1.1g (iii) f1, 1.01g (iv) f1, 1.001g

(b) Estimate the instantaneous velocity of the particle when t −1. 9. The point Ps1, 0d lies on the curve y −sins10yxd.

(a) If Q is the point sx, sins10yxdd, find the slope of the secant line PQ (correct to four decimal places) for x −2, 1.5, 1.4, 1.3, 1.2, 1.1, 0.5, 0.6, 0.7, 0.8, and 0.9. Do the slopes appear to be approaching a limit?

(b) Use a graph of the curve to explain why the slopes of the secant lines in part (a) are not close to the slope of the tangent line at P.

(c) By choosing appropriate secant lines, estimate the slope of the tangent line at P. ;
