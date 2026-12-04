# 7.7 Approximate Integration

In these exercises, round your answers to six decimal places unless otherwise instructed. 1. Let I −y 4 0 f sxd dx, where f is the function whose graph is shown. (a) Use the graph to find L2, R2, and M2. (b) Are these underestimates or overestimates of I ? (c) Use the graph to find T2. How does it compare with I ? (d) For any value of n, list the numbers Ln, Rn, Mn, Tn, and I in increasing order.

f

x 1 y

2 3

0 | 1 | 2 | 3 | 4

2. The left, right, Trapezoidal, and Midpoint Rule approximations were used to estimate y 2 0 f sxd dx, where f is the function whose graph is shown. The estimates were 0.7811, 0.8675, 0.8632, and 0.9540, and the same number of subintervals were used in each case. (a) Which rule produced which estimate? (b) Between which two approximations does the true value of y | 0 f sxd dx lie? | 2 y

x 0 1

2 y=ƒ

3. Estimate y 1 0 cossx 2d dx using (a) the Trapezoidal Rule and (b) the Midpoint Rule, each with n −4. From a graph of the integrand, decide whether your answers are underesti­ mates or overestimates. What can you conclude about the true value of the integral? 4. Draw the graph of f sxd −sin( 1 2x 2) in the viewing rectangle f0, 1g by f0, 0.5g and let I −y1 0 f sxd dx. (a) Use the graph to decide whether L2, R2, M2, and T2 underestimate or overestimate I. (b) For any value of n, list the numbers Ln, Rn, Mn, Tn, and I in increasing order. (c) Compute L5, R5, M5, and T5. From the graph, which do you think gives the best estimate of I? 5–6 Use (a) the Midpoint Rule and (b) Simpson’s Rule to approximate the given integral with the specified value of n. Compare ;

; your results to the actual value to determine the error in each approximation. 5. y 0 x sin x dx, n −6 6. y 2 0 x s1 1 x 2 dx, n −8

7–18 Use (a) the Trapezoidal Rule, (b) the Midpoint Rule, and (c) Simpson’s Rule to approximate the given integral with the specified value of n. 7. y 1 0 s1 1 x 3 dx, n −4 8. y 4 1 sin sx dx, n −6

9. y 1 0 se x 2 1 dx, n −10

10. y 0 s | 2 | 3 1 2 x 2 dx, n −10

11. y 21 e x1cos x dx, n −6 | 2 | 12. y | 1 e1yx dx, n −8 | 3

13. y 0 sy cos y dy, n −8 | 4 | 14. y | 3 2 1 ln t dt, n −10

15. y 1 0 x 2 1 1 x4 dx, n −10 16. y | 1 sin t | 3 t dt, n −4

17. y 4 0 lns1 1 e xd dx, n −8

18. y 1 0 sx 1 x 3 dx, n −10

19. (a) Find the approximations T8 and M8 for the integral y1 0 cos sx 2d dx. (b) Estimate the errors in the approximations of part (a). (c) How large do we have to choose n so that the approxi­ mations Tn and Mn to the integral in part (a) are accurate to within 0.0001? 20. (a) Find the approximations T10 and M10 for y2 1 e 1yx dx. (b) Estimate the errors in the approximations of part (a). (c) How large do we have to choose n so that the approximations Tn and Mn to the integral in part (a) are accurate to within 0.0001? 21. (a) Find the approximations T10, M10, and S10 for y 0 sin x dx and the corresponding errors ET, EM, and ES. (b) Compare the actual errors in part (a) with the error esti­mates given by (3) and (4). (c) How large do we have to choose n so that the approxi­ mations Tn, Mn, and Sn to the integral in part (a) are accurate to within 0.00001? 22. How large should n be to guarantee that the Simpson’s Rule approximation to y 1 0 e x 2 dx is accurate to within 0.00001?

23. The trouble with the error estimates is that it is often very difficult to compute fourth derivatives and obtain a good upper bound K for | f s4dsxd| by hand. But mathematical software has no problem computing f s4d and graphing it, so we can easily find a value for K from a machine graph. This exercise deals with approximations to the integral I −y 2 0 f sxd dx, where f sxd −e cos x. In parts (b), (d), and (g), round your answers to 10 decimal places. (a) Use a graph to get a good upper bound for | f 0sxd|. (b) Use M10 to approximate I. (c) Use part (a) to estimate the error in part (b). (d) Use a calculator or computer to approximate I. (e) How does the actual error compare with the error estimate in part (c)? (f ) Use a graph to get a good upper bound for | f s4dsxd|. (g) Use S10 to approximate I. (h) Use part (f ) to estimate the error in part (g). (i) How does the actual error compare with the error estimate in part (h)? ( j) How large should n be to guarantee that the size of the error in using Sn is less than 0.0001?

24. Repeat Exercise 23 for the integral I −y 1 21 s4 2 x 3 dx.

25–26 Find the approximations Ln, Rn, Tn, and Mn for n −5, 10, and 20. Then compute the corresponding errors EL, ER, ET, and EM. (You may wish to use the sum command on a computer algebra system.) What observations can you make? In particular, what happens to the errors when n is doubled?

25. y 0 xe x dx | 1 | 26. y | 2 1 1 x 2 dx

27–28 Find the approximations Tn, Mn, and Sn for n −6 and n −12. Then compute the corresponding errors ET, EM, and ES. (You may wish to use the sum command on a computer algebra system.) What observations can you make? In particular, what happens to the errors when n is doubled?

27. y 0 x 4 dx | 2 | 28. y | 4 1 1 sx dx

29. Estimate the area under the graph in the figure by using (a) the Trapezoidal Rule, (b) the Midpoint Rule, and (c) Simpson’s Rule, each with n −6.

1 x y

0 | 1 | 2 | 3 | 4 | 5 | 6 30. The widths (in meters) of a kidney-shaped swimming pool were measured at 2-meter intervals as indicated in the fig­ ure. Use Simpson’s Rule with n −8 to estimate the area of the pool.

6.2 5.0 7.2 6.8 5.6 4.8 4.8

31. (a) Use the Midpoint Rule and the given data to estimate the value of the integral y5 1 f sxd dx.

x | f sxd | x | f sxd

1.0 | 2.4 | 3.5 | 4.0 1.5 | 2.9 | 4.0 | 4.1 2.0 | 3.3 | 4.5 | 3.9 2.5 | 3.6 | 5.0 | 3.5 3.0 3.8

(b) If it is known that 22 < f 0sxd < 3 for all x, estimate the error involved in the approximation in part (a). 32. (a) A table of values of a function t is given. Use Simp­ son’s Rule to estimate y1.6 0 tsxd dx.

x | tsxd | x | tsxd

0.0 | 12.1 | 1.0 | 12.2 0.2 | 11.6 | 1.2 | 12.6 0.4 | 11.3 | 1.4 | 13.0 0.6 | 11.1 | 1.6 | 13.2 0.8 11.7

(b) If 25 < ts4dsxd < 2 for 0 < x < 1.6, estimate the error involved in the approximation in part (a). 33. A graph of the temperature in Boston on a summer day is shown. Use Simpson’s Rule with n −12 to estimate the average temperature on that day.

0 4 20 25

15

8 | noon | 4 | 8 | t (°C) T

34. A radar gun was used to record the speed of a runner during the first 5 seconds of a race (see the table). Use Simpson’s

Rule to estimate the total amount of data transmitted during that time period.

0 0.4

4 6 0.8

2 8 D

t (hours)

39. Use Simpson’s Rule with n −8 to estimate the volume of the solid obtained by rotating the region shown in the figure about (a) the x-axis and (b) the y-axis.

0 4 4

2 | 6 | 8 | 10 2 y

x

40. The table shows values of a force function f sxd, where x is measured in meters and f sxd in newtons. Use Simpson’s Rule to estimate the work done by the force in moving an object a distance of 18 m.

x | 0 | 3 | 6 | 9 | 12 | 15 | 18

f sxd | 9.8 | 9.1 | 8.5 | 8.0 | 7.7 | 7.5 | 7.4

41. The region bounded by the curve y −1ys1 1 e2x d, the x- and y-axes, and the line x −10 is rotated about the x-axis. Use Simpson’s Rule with n −10 to estimate the volume of the resulting solid. 42. The figure shows a pendulum with length L that makes a maximum angle 0 with the vertical. Using Newton’s Second Law, it can be shown that the period T (the time for one com­ plete swing) is given by T −4Î L t y y2

0 dx s1 2 k 2 sin2x where k −sin( 1 2 0) and t is the acceleration due to gravity. If L −1 m and 0 −42°, use Simpson’s Rule with n −10 to find the period.

¨¸ Rule to estimate the distance the runner covered during those 5 seconds.

t (s) | v (mys) | t (s) | v (mys)

0 | 0 | 3.0 | 10.51 0.5 | 4.67 | 3.5 | 10.67 1.0 | 7.34 | 4.0 | 10.76 1.5 | 8.86 | 4.5 | 10.81 2.0 | 9.73 | 5.0 | 10.81 2.5 10.22

35. The graph of the acceleration astd of a car, measured in mys2, is shown. Use Simpson’s Rule to estimate the increase in the velocity of the car during the 6-second time interval.

a

0 | 2 | 4 | 6 2 4 6

t (seconds)

36. Water leaked from a tank at a rate of rstd liters per hour, where the graph of r is as shown. Use Simpson’s Rule to estimate the total amount of water that leaked out during the first 6 hours.

r

0 | 2 | 4 | 6 2 4

t (seconds)

37. The table (provided by San Diego Gas and Electric) gives the power consumption P in megawatts in San Diego County from midnight to 6:00 am on a day in December. Use Simpson’s Rule to estimate the energy used during that time period. (Use the fact that power is the derivative of energy.)

t | P | t | P

0:00 | 1814 | 3:30 | 1611 0:30 | 1735 | 4:00 | 1621 1:00 | 1686 | 4:30 | 1666 1:30 | 1646 | 5:00 | 1745 2:00 | 1637 | 5:30 | 1886 2:30 | 1609 | 6:00 | 2052 3:00 1604

38. Shown is the graph of traffic on an Internet service provider’s T1 data line from midnight to 8:00 am, where D is the data throughput, measured in megabits per second. Use Simpson’s
