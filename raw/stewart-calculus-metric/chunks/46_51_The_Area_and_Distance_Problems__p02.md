# 5.1 The Area and Distance Problems

(c) Improve your estimates in part (b) by using eight rectangles. 7. Evaluate the upper and lower sums for f sxd −6 2 x 2, 22 < x < 2, with n −2, 4, and 8. Illustrate with diagrams like Figure 14. ;

# CHAPTER 5    Integrals

8. Evaluate the upper and lower sums for f sxd −1 1 cossxy2d 2 < x < with n −3, 4, and 6. Illustrate with diagrams like Figure 14. 9. The speed of a runner increased steadily during the first three seconds of a race. Her speed at half-second intervals is given in the table. Find lower and upper estimates for the distance that she traveled during these three seconds. t (s) 0.5 1.0 1.5 2.0 2.5 3.0 v (mys) 1.9 3.3 4.5 5.5 5.9 6.2 10. The table shows speedometer readings at 10-second intervals during a 1-minute period for a car racing at the Daytona International Speedway in Florida.

(a) Estimate the distance the race car traveled during this time period using the velocities at the beginning of the time intervals.

(b) Give another estimate using the velocities at the end of the time periods.

(c) Are your estimates in parts (a) and (b) upper and lower estimates? Explain. Time(s) Velocity (miyh) 182.9 168.0 106.6 99.8 124.5 176.1 175.6 11. Oil leaked from a tank at a rate of rstd liters per hour. The rate decreased as time passed and values of the rate at twohour time intervals are shown in the table. Find lower and upper estimates for the total amount of oil that leaked out. t (h) rstd (Lyh) 8.7 7.6 6.8 6.2 5.7 5.3 12. When we estimate distances from velocity data, it is sometimes necessary to use times t0, t1, t2, t3, . . . that are not equally spaced. We can still estimate distances using the time periods Dti −ti 2 ti21. For example, in 1992 the space shuttle Endeavour was launched on mission STS-49 in order to install a new perigee kick motor in an Intelsat communications satellite. The table, provided by NASA, gives the velocity data for the shuttle between liftoff and the jettisoning of the solid rocket boosters. Use these data to estimate the height above the earth’s surface of the Endeavour, 62 seconds after liftoff. Event Time ssd Velocity smysd Launch Begin roll maneuver End roll maneuver Throttle to 89% Throttle to 67% Throttle to 104% Maximum dynamic pressure Solid rocket booster separation 13. The velocity graph of a braking car is shown. Use it to esti­mate the distance traveled by the car while the brakes are applied. √ t (seconds) (m/s) 14. The velocity graph of a car accelerating from rest to a speed of 120 kmyh over a period of 30 seconds is shown. Estimate the distance traveled during this period. √ t (seconds) (km/h) 15. In a person infected with measles, the virus level N (measured in number of infected cells per mL of blood plasma) reaches a peak density at about t −12 days (when a rash appears) and then decreases fairly rapidly as a result of immune response. The area under the graph of Nstd from t −0 to t −12 (as shown in the figure) is equal to the total amount of infection needed to develop symptoms (measured in density of infected cells 3 time). The function N has been modeled by the function f std −2tst 2 21dst 1 1d Use this model with six subintervals and their midpoints to

SECTION 5.1 The Area and Distance Problems

(b) Show that Rn 2 Ln −b 2 a n f f sbd 2 f sadg

Then draw a diagram to illustrate this equation by showing that the n rectangles representing Rn 2 Ln can be reassem­bled to form a single rectangle whose area is the right-hand side of the equation.

(c) Deduce that Rn 2 A , b 2 a n f f sbd 2 f sadg 26. If A is the area under the curve y −e x from 1 to 3, use Exercise 25 to find a value of n such that Rn 2 A , 0.0001. 27–28 With a programmable calculator (or a computer), it is pos­sible to evaluate the expressions for the sums of areas of approximating rectangles, even for large values of n, using looping. (On a TI use the Is. command or a For-EndFor loop, on a Casio use Isz, on an HP or in BASIC use a FOR-NEXT loop.) Compute the sum of the areas of approximating rect­angles using equal subintervals and right end­points for n −10, 30, 50, and 100. Then guess the value of the exact area. 27. The region under y −x 4 from 0 to 1 28. The region under y −cos x from 0 to y2 29–30 Some computer algebra systems have commands that will draw approximating rectangles and evaluate the sums of their areas, at least if xi* is a left or right endpoint. (For instance, in Maple use leftbox, rightbox, leftsum, and rightsum.) 29. Let f sxd −1ysx 2 1 1d, 0 < x < 1.

(a) Find the left and right sums for n −10, 30, and 50.

(b) Illustrate by graphing the rectangles in part (a).

(c) Show that the exact area under f lies between 0.780 and 0.791. 30. Let f sxd −ln x, 1 < x < 4.

(a) Find the left and right sums for n −10, 30, and 50.

(b) Illustrate by graphing the rectangles in part (a).

(c) Show that the exact area under f lies between 2.50 and 2.59. 31. (a) Express the area under the curve y −x 5 from 0 to 2 as a limit.

(b) Use a computer algebra system to find the sum in your expression from part (a).

(c) Evaluate the limit in part (a). 32. Find the exact area of the region under the graph of y −e2x from 0 to 2 by using a computer algebra system to evaluate the sum and then the limit in Example 3(a). Compare your answer with the estimate obtained in Example 3(b). estimate the total amount of infection needed to develop symptoms of measles. N t (days) N=f(t) Source: J. M. Heffernan et al., “An In-Host Model of Acute Infection: Measles as a Case Study,” Theoretical Population Biology 73 (2006): 134– 47. 16–19 Use Definition 2 to find an expression for the area under the graph of f as a limit. Do not evaluate the limit. 16. fsxd −x 2e x, 0 < x < 4 17. fsxd −2 1 sin2x, 0 < x < 18. fsxd −x 1 ln x, 3 < x < 8 19. fsxd −xsx 3 1 8, 1 < x < 5 20–23 Determine a region whose area is equal to the given limit. Do not evaluate the limit. 20. lim n l ` o n i−1 nS nD 21. lim n l ` o n i−1 n 1 1 s2iynd 22. lim n l ` o n i−1 n Î1 1 3i n

23. lim n l ` o n i−1

4n tan i 4n 24. (a) Use Definition 2 to express the area under the curve y −x3 from 0 to 1 as a limit.

(b) The following formula for the sum of the cubes of the first n integers is proved in Appendix E. Use it to evaluate the limit in part (a). 13 1 23 1 33 1 ∙∙∙1 n 3 −F nsn 1 1d 2 G 25. Let A be the area under the graph of an increasing continuous function f from a to b, and let ­Ln and Rn be the approximations to A with n subintervals using left and right endpoints, respectively.

(a) How are A, Ln, and Rn related?
