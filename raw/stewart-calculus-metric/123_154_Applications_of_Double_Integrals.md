# 15.4 Applications of Double Integrals

(b) An equivalent definition of the improper integral in part (a) is y | R2y e2sx21y2d dA −lim | al `y | Say | e2sx21y2d dA

where Sa is the square with vertices s6a, 6ad. Use this to show that y | 2` e2x2 dx y | ` | ` 2` e2y2 dy − (c) Deduce that y ` 2` e2x2 dx −s (d) By making the change of variable t −s2 x, show that y | 2` e2x2y2 dx −s2 | ` (This is a fundamental result for probability and statistics.) 51. Use the result of Exercise 50(c) to evaluate the following integrals. (a) y ` 0 x 2e2x2 dx (b) y ` 0 sx e2x dx 48. Let D be the disk with center the origin and radius a. What is the average distance from points in D to the origin?

49. Use polar coordinates to combine the sum

y 1 1ys2 y x s12x2 xy dy dx 1 y 1 y | s2 | x 0 xy dy dx 1 y s2 y | 2 | s42x2 0 xy dy dx

into one double integral. Then evaluate the double integral.

50. (a) We define the improper integral (over the entire plane R2d

I −y R2y e2sx2 1 y2d dA −y | 2` y | ` | 2` e2sx21y2d dy dx | ` −lim al`y Day e2sx21y2d dA

where Da is the disk with radius a and center the origin. Show that

y | 2` y | ` | 2` e2sx21y2d dA − | `

Applications of Double Integrals

We have already seen one application of double integrals: computing volumes. Another geometric application is finding areas of surfaces and this will be done in the next section. In this section we explore physical applications such as computing mass, electric charge, center of mass, and moment of inertia. We will see that these physical ideas are also important when applied to probability density functions of two random variables.

■ Density and Mass In Section 8.3 we were able to use single integrals to compute moments and the center of mass of a thin plate or lamina with constant density. But now, equipped with the double integral, we can consider a lamina with variable density. Suppose the lamina occupies a region D of the xy-plane and its density (in units of mass per unit area) at a point sx, yd in D is given by sx, yd, where  is a continuous function on D. This means that sx, yd −lim Dm DA where Dm and DA are the mass and area of a small rectangle that contains sx, yd and the limit is taken as the dimensions of the rectangle approach 0. (See Figure 1.) To find the total mass m of the lamina we divide a rectangle R containing D into subrectangles Rij of the same size (as in Figure 2) and consider sx, yd to be 0 outside D. If we choose a point sxij*, yij*d in Rij, then the mass of the part of the lamina that occupies Rij is approximately sxij*, yij*d DA, where DA is the area of Rij. If we add all such masses, we get an approximation to the total mass:

m < o k

i−1 o l

j−1 sxij*, yij*d DA 15.4

Rij y

0 x (xij, yij) | * | *

FIGURE 2 The mass of each subrectangle Rij is approximated by sxij*, yij*d DA. 0 x y

D (x, y)

FIGURE 1

If we now increase the number of subrectangles, we obtain the total mass m of the lamina as the limiting value of the approximations:

1 | m −lim | k, l l ` o k

i−1 o l

j−1 sxij*, yij*d DA −y Dy sx, yd dA

Physicists also consider other types of density that can be treated in the same manner. For example, if an electric charge is distributed over a region D and the charge density (in units of charge per unit area) is given by sx, yd at a point sx, yd in D, then the total electric charge Q is given by

2 Q −y Dy sx, yd dA

EXAMPLE 1 Charge is distributed over the triangular region D in Figure 3 so that the charge density at sx, yd is sx, yd −xy, measured in coulombs per square meter (Cym2). Find the total charge.

SOLUTION From Equation 2 and Figure 3 we have

Q −y | Dy sx, yd dA −y | 0 y | 1 | 1 12x xy dy dx −y 1

0 Fx y 2 2G y−12x y−1 dx −y | 0 x | 1 | 2 f12 2 s1 2 xd2g dx

−1 2 y | 0 s2x 2 2 x 3d dx −1 | 1 2 F 2x 3 3 2 x 4 4G 0 1 −5 24

Thus the total charge is 5 24 C. ■

■ Moments and Centers of Mass In Section 8.3 we found the center of mass of a lamina with constant density; here we consider a lamina with variable density. Suppose the lamina occupies a region D and has density function sx, yd. Recall from Chapter 8 that we defined the moment of a particle about an axis as the product of its mass and its directed distance from the axis. We divide D into small rectangles as in Figure 2. Then the mass of Rij is approximately sxij*, yij*d DA, so we can approximate the moment of Rij with respect to the x-axis by fsxij*, yij*d DAg yij* If we now add these quantities and take the limit as the number of subrectangles be­comes large, we obtain the moment of the entire lamina about the x-axis:

3 | Mx − | lim m, nl ` o m

i−1 o n

j−1 yij* sxij*, yij*d DA −y Dy ysx, yd dA

Similarly, the moment about the y-axis is

4 | My − | lim m, nl ` o m

i−1 o n

j−1 xij* sxij*, yij*d DA −y Dy xsx, yd dA 1 y

0 x (1, 1) y=1

y=1-x D

FIGURE 3

As before, we define the center of mass sx, yd so that mx −My and my −Mx. The physical significance is that the lamina behaves as if its entire mass is concentrated at its center of mass. Thus the lamina balances horizontally when supported at its center of mass (see Figure 4).

5 The coordinates sx, yd of the center of mass of a lamina occupying the region D and having density function sx, yd are x −My | m −1 | m y Dy xsx, yd dA y −Mx m −1 | m y | Dy ysx, yd dA

where the mass m is given by m −y Dy sx, yd dA

EXAMPLE 2 Find the mass and center of mass of a triangular lamina with vertices s0, 0d, s1, 0d, and s0, 2d if the density function is sx, yd −1 1 3x 1 y. SOLUTION The triangle is shown in Figure 5. (Note that the equation of the upper boundary is y −2 2 2x.) The mass of the lamina is

m −y | Dy sx, yd dA −y | 0 y | 1 | 222x 0 s1 1 3x 1 yd dy dx

−y 1

0 Fy 1 3xy 1 y 2 2G y−0 y−222x dx

−4 y 1 0 s1 2 x 2d dx −4Fx 2 x 3 3G 0 1 −8 3

Then the formulas in (5) give x −1 | m y | Dy xsx, yd dA −3 | 8 y 0 y | 1 | 222x 0 sx 1 3x 2 1 xyd dy dx

−3 | 8 y | 1 0 Fxy 1 3x 2y 1 x y 2 2G y−0 y−222x dx

−3 2 y | 0 sx 2 x 3d dx −3 | 1 2F x 2 2 2 x 4 4G 0 1 −3 8

y −1 | m y | Dy ysx, yd dA −3 | 8 y 0 y | 1 | 222x 0 sy 1 3xy 1 y 2d dy dx

−3 | 8 y | 1 0 F y 2 | 2 1 3x y 2 | 2 1 y 3 3G y−0 y−222x dx −1 4 y 1 0 s7 2 9x 2 3x 2 1 5x 3d dx

−1 4 F7x 2 9 x 2 2 2 x 3 1 5 x 4 4G 0 1 −11 16

The center of mass is at the point (3 8, 11 16). ■ D (x, y)

FIGURE 4

0 y

x (1, 0) (0, 2) y=2-2x

” , ’ 3 8 11 16 D

FIGURE 5

EXAMPLE 3 The density at any point on a semicircular lamina is proportional to the distance from the center of the circle. Find the center of mass of the lamina. SOLUTION Let’s place the lamina as the upper half of the circle x 2 1 y 2 −a 2. (See Figure 6.) Then the distance from a point sx, yd to the center of the circle (the origin) is sx 2 1 y 2 . Therefore the density function is sx, yd −Ksx 2 1 y 2 where K is some constant. Both the density function and the shape of the lamina suggest that we convert to polar coordinates. Then sx 2 1 y 2 −r and the region D is given by 0 < r < a, 0 < < . Thus the mass of the lamina is

m −y | Dy sx, yd dA −y | Dy Ksx 2 1 y 2 dA

−y | 0 y | 0 sKrd r dr d −K y | a | 0 d y | 0 r 2 dr −K r 3 | a 3G 0 a −Ka3 3

Both the lamina and the density function are symmetric with respect to the y-axis, so the center of mass must lie on the y-axis, that is, x −0. The y-coordinate is given by

y −1 | m y | Dy ysx, yd dA − | Ka3 y | 3 | 0 y a 0 r sin sKrd r dr d

− a3 y | 3 | 0 sin d y a 0 r 3 dr − 3 a3 f2cos g0 F r 4 4G 0 a

− 3 a3 2a 4 4 −3a 2

Therefore the center of mass is located at the point s0, 3ays2dd. ■

■ Moment of Inertia The moment of inertia (also called the second moment) of a particle of mass m about an axis is defined to be mr 2, where r is the distance from the particle to the axis. We extend this concept to a lamina with density function sx, yd and occupying a region D by proceeding as we did for ordinary moments. We divide D into small rect­angles, approximate the moment of inertia of each subrectangle about the x-axis, and take the limit of the sum as the number of subrectangles becomes large. The result is the moment of inertia of the lamina about the x-axis:

6 | Ix − | lim m, nl ` o m

i−1 o n

j−1 syij*d2 sxij*, yij*d DA −y Dy y 2 sx, yd dA

Similarly, the moment of inertia about the y-axis is

7 | Iy − | lim m, nl ` o m

i−1 o n

j−1 sxij*d2 sxij*, yij*d DA −y Dy x 2 sx, yd dA 0 y

_a | a | x a

D ≈+¥=a@

”0, ’ 3a 2π

FIGURE 6

Compare the location of the center of mass in Example 3 with Example 8.3.4, where we found that the center of mass of a lamina with the same shape but uniform density is located at the point s0, 4ays3dd.

We also consider the moment of inertia about the origin, also called the polar moment of inertia:

8 I0 − lim m, nl ` o m

i−1 o n

j−1 fsxij*d2 1 syij*d2g sxij*, yij*d DA −y Dy sx 2 1 y 2d sx, yd dA

Note that I0 −Ix 1 Iy.

EXAMPLE 4 Find the moments of inertia Ix, Iy, and I0 of a homogeneous disk D with density sx, yd −, center the origin, and radius a. SOLUTION The boundary of D is the circle x 2 1 y 2 −a 2 and in polar coordinates D is described by 0 < < 2, 0 < r < a. By Formula 6,

Ix −y | Dy y 2 dA − y | 0 y | 2 | a 0 sr sin d2 r dr d

− y | 0 sin2 d y | 2 | 0 r 3 dr − y | a | 2 0 1 2 s1 2 cos 2 d d y a 0 r 3 dr

− | 2 f 2 1 | 2 sin 2 g | 2 0 F r 4 4G a

0 −a4 4

Similarly, Formula 7 gives

Iy −y | Dy x 2 dA − y | 0 y | 2 | a 0 sr cos d2 r dr d

− y 0 1 | 2 | 2 s1 1 cos 2 d d y | a 0 r 3 dr −a 4 4

(From the symmetry of the problem, it is expected that Ix −Iy .) We could use Formula 8 to compute I0 directly, or use

I0 −Ix 1 Iy −a4 4 1 a4 4 −a4 2  ■

In Example 4 notice that the mass of the disk is

m −density 3 area −sa 2d

so the moment of inertia of the disk about the origin (like a wheel about its axle) can be written as

I0 −a4 2 −1 | 2sa2da2 −1 | 2ma2

Thus if we increase the mass or the radius of the disk, we thereby increase the moment of inertia. In general, the moment of inertia plays much the same role in rotational motion that mass plays in linear motion. The moment of inertia of a wheel is what makes it

diffi­cult to start or stop the rotation of the wheel, just as the mass of a car is what makes it difficult to start or stop the motion of the car. The radius of gyration of a lamina about an axis is the number R such that

9 mR2 −I

where m is the mass of the lamina and I is the moment of inertia about the given axis. Equation 9 says that if the mass of the lamina were concentrated at a distance R from the axis, then the moment of inertia of this “point mass” would be the same as the moment of inertia of the lamina. In particular, the radius of gyration y with respect to the x-axis and the radius of gyration x with respect to the y-axis are given by the equations

10 my 2 −Ix mx 2 −Iy

Thus sx, yd is the point at which the mass of the lamina can be concentrated without changing the moments of inertia with respect to the coordinate axes. (Note the analogy with the center of mass.)

EXAMPLE 5 Find the radius of gyration about the x-axis of the disk in Example 4. SOLUTION As noted, the mass of the disk is m −a 2, so from Equations 10 we have

y 2 −Ix m − 1 | 4a 4 | a 2 −a 2

4

Therefore the radius of gyration about the x-axis is y −1 2a, which is half the radius of the disk. ■

■ Probability In Section 8.5 we considered the probability density function f of a continuous random variable X. This means that fsxd > 0 for all x, y ` 2` fsxd dx −1, and the probability that X lies between a and b is found by integrating f from a to b:

Psa < X < bd −y b a fsxd dx

Now we consider a pair of continuous random variables X and Y, such as the lifetimes of two components of a machine or the height and weight of an adult female chosen at random. The joint density function of X and Y is a function f of two variables such that the probability that sX, Yd lies in a region D is

PssX, Yd [ Dd −y Dy fsx, yd dA

In particular, if the region is a rectangle, then the probability that X lies between a and b and Y lies between c and d is

Psa < X < b, c < Y < dd −y a y | b | c fsx, yd dy dx | d

(See Figure 7.)

c

D d

y x z

a

b z=f(x, y)

Because probabilities aren’t negative and are measured on a scale from 0 to 1, the joint density function has the following properties:

fsx, yd > 0 y R2y fsx, yd dA −1 As in Exercise 15.3.50, the double integral over R2 is an improper integral defined as the limit of double integrals over expanding circles or squares, and we can write

y R2y fsx, yd dA −y ` 2` y ` 2` fsx, yd dx dy −1

EXAMPLE 6 If the joint density function for X and Y is given by fsx, yd −H0 Csx 1 2yd otherwise if 0 < x < 10, 0 < y < 10

find the value of the constant C. Then find PsX < 7, Y > 2d. SOLUTION We find the value of C by ensuring that the double integral of f over R2 is equal to 1. Because fsx, yd −0 outside the rectangle f0, 10g 3 f0, 10g, we have

y ` 2` y ` 2` fsx, yd dy dx −y | 0 y | 10 | 0 Csx 1 2yd dy dx −C y | 10 | 0 fxy 1 y 2g y−0 | 10 | y−10 dx −C y 10 0 s10x 1100d dx −1500C

Therefore 1500C −1 and so C − 1 1500. Now we can compute the probability that X is at most 7 and Y is at least 2: PsX < 7, Y > 2d −y | 2` y | 7 ` 2 fsx, yd dy dx −y | 0 y | 7 | 10 2 1 1500sx 1 2yd dy dx

− 1 1500 y | 0 fxy 1 y 2g y−2 | 7 | y−10 dx − 1 1500 y 7 0 s8x 1 96d dx

−868 | 1500 < 0.5787 |  ■ FIGURE 7 The probability that X lies between a and b and Y lies between c and d is the volume that lies above the rectangle D=[a, b]x[c, d] and below the graph of the joint density function.

Suppose X is a random variable with probability density function f1sxd and Y is a random variable with density function f2syd. Then X and Y are called independent random variables if their joint density function is the product of their individual density functions: fsx, yd −f1sxd f2syd

In Section 8.5 we modeled waiting times by using exponential density functions fstd −H 0 21e2ty if t , 0 if t > 0

where  is the mean waiting time. In the next example we consider a situation with two independent waiting times.

EXAMPLE 7 The manager of a movie theater determines that the average time moviegoers wait in line to buy a ticket for a film is 10 minutes and the average time they wait to buy popcorn is 5 minutes. Assuming that the waiting times are independent, find the probability that a moviegoer waits a total of less than 20 minutes before taking his or her seat.

SOLUTION Assuming that both the waiting time X for the ticket purchase and the waiting time Y in the refreshment line are modeled by exponential probability density functions, we can write the individual density functions as f1sxd −H 0 1 10e2xy10 if x , 0 if x > 0 f2syd −H 0 1 5e2yy5 if y , 0 if y > 0

Since X and Y are independent, the joint density function is the product: fsx, yd −f1sxd f2syd −H 1 50e2xy10e2yy5 0 if x > 0, y > 0 otherwise

We are asked for the probability that X 1 Y , 20:

PsX 1 Y , 20d −PssX, Yd [ Dd

where D is the triangular region shown in Figure 8. Thus PsX 1 Y , 20d −y | Dy fsx, yd dA −y | 0 y | 20 | 202x 0 1 50e2xy10e2yy5 dy dx

−1 50 y | 0 fe2xy10s25de2yy5g y−0 | 20 | y−202x dx −1 | 10 y | 20 0 e2xy10s1 2 e sx220dy5d dx

−1 10 y 20 0 se2xy10 2 e24e xy10d dx −1 1 e24 2 2e22 < 0.7476

This means that about 75% of the moviegoers wait less than 20 minutes before taking their seats. ■

■ Expected Values Recall from Section 8.5 that if X is a random variable with probability density function f, then its mean is  −y ` 2` x fsxd dx 20

20 D

0 y

x x+y=20

FIGURE 8

Now if X and Y are random variables with joint density function f, we define the X-mean and Y-mean, also called the expected values of X and Y, to be

11 1 −y R2y x fsx, yd dA 2 −y R2y yfsx, yd dA Notice how closely the expressions for 1 and 2 in (11) resemble the moments Mx and My of a lamina with density function  in Equations 3 and 4. In fact, we can think of probability as being like continuously distributed mass. We calculate probability the way we calculate mass—by integrating a density function. And because the total “probability mass” is 1, the expressions for x and y in (5) show that we can think of the expected values of X and Y, 1 and 2, as the coordinates of the “center of mass” of the probability distribution. In the next example we deal with normal distributions. As in Section 8.5, a single random variable is normally distributed if its probability density function is of the form

fsxd − 1 s2 e2sx2d2ys22d where  is the mean and  is the standard deviation.

EXAMPLE 8 A factory produces (cylindrically shaped) roller bearings that are sold as having diameter 4.0 cm and length 6.0 cm. In fact, the diameters X are normally distributed with mean 4.0 cm and standard deviation 0.01 cm while the lengths Y are normally distributed with mean 6.0 cm and standard deviation 0.01 cm. Assuming that X and Y are independent, write the joint density function and graph it. Find the probability that a bearing randomly chosen from the production line has either length or diameter that differs from the mean by more than 0.02 cm.

SOLUTION We are given that X and Y are normally distributed with 1 −4.0, 2 −6.0, and 1 −2 −0.01. So the individual density functions for X and Y are

f1sxd − 1 0.01s2 e2sx24d2y0.0002 f2syd − 1 0.01s2 e2s y26d2y0.0002 Since X and Y are independent, the joint density function is the product:

fsx, yd −f1sxd f2syd − 1 0.0002 e2sx24d2y0.0002e2sy26d2y0.0002 −5000 e25000fsx24d21s y26d2g

A graph of this function is shown in Figure 9. Let’s first calculate the probability that both X and Y differ from their means by less than 0.02 cm. Using a calculator or computer to estimate the integral, we have Ps3.98 , X , 4.02, 5.98 , Y , 6.02d −y 3.98 y | 4.02 | 5.98 fsx, yd dy dx | 6.02

−5000 y | 3.98 y | 4.02 | 6.02 5.98 e25000fsx24d21s y26d2g dy dx

< 0.91 Then the probability that either X or Y differs from its mean by more than 0.02 cm is approximately 1 2 0.91 −0.09 ■ 1500 1000 500 0

y 6.05 6 5.95 x 4.05 4 3.95 z

FIGURE 9 Graph of the bivariate normal joint density function in Example 8

15.4 Exercises

1. Electric charge is distributed over the rectangle 0 < x < 5, 2 < y < 5 so that the charge density at sx, yd is sx, yd −2x 1 4y (measured in coulombs per square meter). Find the total charge on the rectangle.

2. Electric charge is distributed over the disk x 2 1 y 2 < 1 so that the charge density at sx, yd is sx, yd −sx 2 1 y 2 (measured in coulombs per square meter). Find the total charge on the disk.

3–4 The figure shows a lamina that is shaded according to the given density function: darker shading indicates higher density. Estimate the location of the center of mass of the lamina, and then calculate its exact location. 3. sx, yd −x 2 4. sx, yd −xy

x 0 y 1

1 x 0 y 1

1

5–12 Find the mass and center of mass of the lamina that occupies the region D and has the given density function . 5. D −hsx, yd | 1 < x < 3, 1 < y < 4j; sx, yd −ky 2 6. D −hsx, yd | 0 < x < a, 0 < y < bj; sx, yd −1 1 x 2 1 y 2

7. D is the triangular region with vertices s0, 0d, s2, 1d, s0, 3d; sx, yd −x 1 y

8. D is the triangular region enclosed by the lines y −0, y −2x, and x 1 2y −1; sx, yd −x

9. D is bounded by y −1 2 x 2 and y −0; sx, yd −ky

10. D is bounded by y −x 1 2 and y −x 2; sx, yd −kx 2

11. D is bounded by the curves y −e2x, y −0, x −0, x −1; sx, yd −xy

12. D is enclosed by the curves y −0 and y −cos x, 2y2 < x < y2; sx, yd −y

13. A lamina occupies the part of the disk x 2 1 y 2 < 1 in the first quadrant. Find its center of mass if the density at any point is proportional to its distance from the x-axis. 14. Find the center of mass of the lamina in Exercise 13 if the density at any point is proportional to the square of its distance from the origin. 15. The boundary of a lamina consists of the semicircles y −s1 2 x 2 and y −s4 2 x 2 together with the portions of the x-axis that join them. Find the center of mass of the lamina if the density at any point is proportional to its distance from the origin. 16. Find the center of mass of the lamina in Exercise 15 if the density at any point is inversely proportional to its distance from the origin. 17. Find the center of mass of a lamina in the shape of an isosceles right triangle with equal sides of length a if the density at any point is proportional to the square of the distance from the vertex opposite the hypotenuse. 18. A lamina occupies the region inside the circle x 2 1 y 2 −2y but outside the circle x 2 1 y 2 −1. Find the center of mass if the density at any point is inversely proportional to its distance from the origin. 19. Find the moments of inertia Ix, Iy, I0 for the lamina of Exercise 5. 20. Find the moments of inertia Ix, Iy, I0 for the lamina of Exercise 8. 21. Find the moments of inertia Ix, Iy, I0 for the lamina of Exercise 17. 22. Consider a square fan blade with sides of length 2 and the lower left corner placed at the origin. If the density of the blade is sx, yd −1 1 0.1x, is it more difficult to rotate the blade about the x-axis or the y-axis? 23–26 A lamina with constant density sx, yd − occupies the given region. Find the moments of inertia Ix and Iy and the radii of gyration x and y. 23. The rectangle 0 < x < b, 0 < y < h 24. The triangle with vertices s0, 0d, sb, 0d, and s0, hd 25. The part of the disk x 2 1 y 2 < a2 in the first quadrant 26. The region under the curve y −sin x from x −0 to x −

27–28 Use a computer algebra system to find the mass, center of mass, and moments of inertia of the lamina that occupies the region D and has the given density function. 27. D is enclosed by the right loop of the four-leaved rose r −cos 2 ; sx, yd −x 2 1 y 2 28. D −hsx, yd | 0 < y < xe2x, 0 < x < 2j; sx, yd −x 2y 2
