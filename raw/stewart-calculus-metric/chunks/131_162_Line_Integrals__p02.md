# 16.2 Line Integrals

1–8 Evaluate the line integral, where C is the given plane curve. 1. yC y ds, C: x −t 2, y −2t, 0 < t < 3 2. yC sxyyd ds, C: x −t 3, y −t 4, 1 < t < 2 3. yC xy 4 ds, C is the right half of the circle x 2 1 y 2 −16 4. yC xe y ds, C is the line segment from s2, 0d to s5, 4d 5. yC sx 2y 1 sin xd dy, C is the arc of the parabola y −x 2 from s0, 0d to s, 2d 6. yC e x dx, C is the arc of the curve x −y 3 from s21, 21d to s1, 1d 7. yC sx 1 2yd dx 1 x 2 dy

0 y

x C (2, 1)

(3, 0)

8. yC x 2 dx 1 y 2 dy

≈+¥=4

0 y

x C

(2, 0) (0, 2)

(_1, 1) 9–18 Evaluate the line integral, where C is the given space curve. 9. yC x 2y ds, C: x −cos t, y −sin t, z −t, 0 < t < y2

10. yC y 2z ds, C is the line segment from s3, 1, 2d to s1, 2, 5d

11. yC xe yz ds, C is the line segment from (0, 0, 0) to (1, 2, 3)

12. yC sx 2 1 y 2 1 z2d ds, C: x −t, y −cos 2t, z −sin 2t, 0 < t < 2

13. yC xye yz dy, C: x −t, y −t 2, z −t 3, 0 < t < 1

14. yC ye z dz 1 x ln x dy 2 y dx, C: x −e t, y −2t, z −ln t, 1 < t < 2

15. yC z dx 1 xy dy 1 y 2 dz, C: x −sin t, y −cos t, z −tan t, 2y4 < t < y4

16. yC y dx 1 z dy 1 x dz, C: x −st , y −t, z −t 2, 1 < t < 4

17. yC z2 dx 1 x 2 dy 1 y 2 dz, C is the line segment from s1, 0, 0d to s4, 1, 2d

18. yC sy 1 zd dx 1 sx 1 zd dy 1 sx 1 yd dz, C consists of line segments from s0, 0, 0d to s1, 0, 1d and from s1, 0, 1d to s0, 1, 2d

19. Let F be the vector field shown in the figure. (a) If C1 is the vertical line segment from s23, 23d to s23, 3d, determine whether yC1 F dr is positive, negative, or zero. (b) If C2 is the counterclockwise-oriented circle with radius 3 and center the origin, determine whether yC2 F dr is positive, negative, or zero. y

x 0 1 1

2 3 2 3

_3 | _2 | _1

_3 _2 _1

20. The figure shows a vector field F and two curves C1 and C2. Are the line integrals of F over C1 and C2 positive, negative, or zero? Explain.

y

x C¡ C™

21–24 Evaluate the line integral yC F dr, where C is given by the vector function rstd. 21. Fsx, yd −xy 2 i 2 x 2 j, rstd −t 3 i 1 t 2 j, 0 < t < 1 22. Fsx, y, zd −sx 1 y 2d i 1 xz j 1 sy 1 zd k, rstd −t 2 i 1 t 3 j 2 2t k, 0 < t < 2 23. Fsx, y, zd −sin x i 1 cos y j 1 xz k, rstd −t 3 i 2 t 2 j 1 t k, 0 < t < 1 24. Fsx, y, zd −xz i 1 z 3 j 1 y k , rstd −e t i 1 e 2t j 1 e2t k, 21 < t < 1

25–28 Use a calculator or computer to evaluate the line integral correct to four decimal places. 25. yC F dr, where Fsx, yd −sx 1 y i 1 syyxd j and rstd −sin2t i 1 sin t cos t j, y6 < t < y3 26. yC F dr, where Fsx, y, zd −yze x i 1 zxe y j 1 xye z k and rstd −sin t i 1 cos t j 1 tan t k, 0 < t < y4 27. yC xy arctan z ds, where C has parametric equations x −t 2, y −t 3, z −st , 1 < t < 2 28. yC z lnsx 1 yd ds, where C has parametric equations x −1 1 3t, y −2 1 t 2, z −t 4, 21 < t < 1

29–30 Use a graph of the vector field F and the curve C to guess whether the line integral of F over C is positive, negative, or zero. Then evaluate the line integral. 29. Fsx, yd −sx 2 yd i 1 xy j, C is the arc of the circle x 2 1 y 2 −4 traversed counterclockwise from (2, 0) to s0, 22d

30. Fsx, yd − x sx 2 1 y 2 i 1 y sx 2 1 y 2 j, C is the parabola y −1 1 x 2 from s21, 2d to (1, 2)

31. (a) Evaluate the line integral yC F dr, where Fsx, yd −e x21 i 1 xy j and C is given by rstd −t 2 i 1 t 3 j, 0 < t < 1. (b) Illustrate part (a) by graphing C and the vectors from the vector field corresponding to t −0, 1ys2 , and 1 (as in Figure 14). 32. (a) Evaluate the line integral yC F dr, where Fsx, y, zd −x i 2 z j 1 y k and C is given by rstd −2t i 1 3t j 2 t 2 k, 21 < t < 1. (b) Illustrate part (a) by graphing C and the vectors from the vector field corresponding to t −61 and 6 1 2 (as in Figure 14).

33. Use a computer algebra system to find the exact value of yC x 3y 2z ds, where C is the curve with parametric equations x −e2t cos 4t, y −e2t sin 4t, z −e2t, 0 < t < 2. 34. (a) Find the work done by the force field Fsx, yd −x 2 i 1 xy j on a particle that moves once around the circle x 2 1 y 2 −4 oriented in the counterclockwise direction. (b) Graph the force field and circle on the same screen. Use the graph to explain your answer to part (a).

35. A thin wire is bent into the shape of a semicircle x 2 1 y 2 −4, x > 0. If the linear density is a constant k, find the mass and center of mass of the wire.

36. A thin wire has the shape of the first-quadrant portion of the circle with center the origin and radius a. If the density function is sx, yd −kxy, find the mass and center of mass of the wire.

37. (a) Write the formulas similar to Equations 4 for the center of mass sx, y, zd of a thin wire in the shape of a space curve C if the wire has density function sx, y, zd. ;

;

;

;

47. A 72.5-kg man carries a 11-kg can of paint up a helical staircase that encircles a silo with a radius of 6 m. If the silo is 27 m high and the man makes exactly three complete revolutions climbing to the top, how much work is done by the man against gravity?

48. Suppose there is a hole in the can of paint in Exercise 47 and 4 kg of paint leaks steadily out of the can during the man’s ascent. How much work is done?

49. (a) Show that a constant force field does zero work on a particle that moves once uniformly around the circle x 2 1 y 2 −1. (b) Is this also true for a force field Fsxd −kx, where k is a constant and x −kx, yl?

50. The base of a circular fence with radius 10 m is given by x −10 cos t, y −10 sin t. The height of the fence at position sx, yd is given by the function hsx, yd −4 1 0.01sx 2 2 y 2d, so the height varies from 3 m to 5 m. Suppose that 1 L of paint covers 100 m2. Sketch the fence and determine how much paint you will need if you paint both sides of the fence.

51. If C is a smooth curve given by a vector function rstd, a < t < b, and v is a constant vector, show that

yC v dr −v frsbd 2 rsadg 52. If C is a smooth curve given by a vector function rstd, a < t < b, show that

yC r d r −1 | 2f| rsbd | | 2 2 | | rsad | | 2g 53. An object moves along the curve C shown in the figure from (1, 2) to (9, 8). The lengths of the vectors in the force field F are measured in newtons by the scales on the axes. Estimate the work done by F on the object.

0 1 1 y (meters)

x (meters) C

C

54. Experiments show that a steady current I in a long wire pro­ duces a magnetic field B that is tangent to any circle that lies in the plane perpendicular to the wire and whose center is the (b) Find the center of mass of a wire in the shape of the helix x −2 sin t, y −2 cos t, z −3t, 0 < t < 2, if the density is a constant k. 38. Find the mass and center of mass of a wire in the shape of the helix x −t, y −cos t, z −sin t, 0 < t < 2, if the density at any point is equal to the square of the distance from the origin. 39. If a wire with linear density sx, yd lies along a plane curve C, its moments of inertia about the x- and y-axes are defined as

Ix −yC y 2 sx, yd ds Iy −yC x 2 sx, yd ds Find the moments of inertia for the wire in Example 3. 40. If a wire with linear density sx, y, zd lies along a space curve C, its moments of inertia about the x-, y-, and z-axes are defined as Ix −yC s y 2 1 z2d sx, y, zd ds Iy −yC sx 2 1 z2d sx, y, zd ds Iz −yC sx 2 1 y 2d sx, y, zd ds Find the moments of inertia for the wire in Exercise 37(b).

41. Find the work done by the force field Fsx, yd −x i 1 s y 1 2d j in moving an object along an arch of the cycloid rstd −st 2 sin td i 1 s1 2 cos td j 0 < t < 2 42. Find the work done by the force field Fsx, yd −x 2 i 1 ye x j on a particle that moves along the parabola x −y 2 1 1 from s1, 0d to s2, 1d. 43. Find the work done by the force field Fsx, y, zd −kx 2 y 2, y 2 z2, z 2 x 2 l on a particle that moves along the line segment from s0, 0, 1d to s2, 1, 0d. 44. The force exerted by an electric charge at the origin on a charged particle at a point sx, y, zd with position vector r −kx, y, z l is Fsrd −Kry| r| 3 where K is a constant. (See Example 16.1.5.) Find the work done as the particle moves along a straight line from s2, 0, 0d to s2, 1, 5d. 45. The position of an object with mass m at time t is rstd −at 2 i 1 bt 3 j, 0 < t < 1. (a) What is the force acting on the object at time t ? (b) What is the work done by the force during the time interval 0 < t < 1?

46. An object with mass m moves with position function rstd −a sin t i 1 b cos t j 1 ct k, 0 < t < y2. Find the work done on the object during this time period.
