# 15.5 Surface Area

deviation 0.5 and Y is normally distributed with mean 20 and standard deviation 0.1. Evaluate a double integral numerically to find the given probability correct to three decimal places. (a) Ps40 < X < 50, 20 < Y < 25d (b) Ps4sX 2 45d2 1 100sY 2 20d2 < 2d 34. Xavier and Yolanda both have classes that end at noon and they agree to meet every day after class. They arrive at the coffee shop independently. Xavier’s arrival time is X and Yolanda’s arrival time is Y, where X and Y are measured in minutes after noon. The individual density functions are f1sxd −H e2x 0 if x > 0 if x , 0 f2syd −H 1 50y 0 if 0 < y < 10 otherwise

(Xavier arrives sometime after noon and is more likely to arrive promptly than late. Yolanda always arrives by 12:10 pm and is more likely to arrive late than promptly.) After Yolanda arrives, she’ll wait for up to half an hour for Xavier, but he won’t wait for her. Find the probability that they meet. 35. When studying the spread of an epidemic, we assume that the probability that an infected individual will spread the disease to an uninfected individual is a function of the distance between them. Consider a circular city of radius 10 kilometers in which the population is uniformly distributed. For an uninfected individual at a fixed point Asx0, y0d, assume that the probability function is given by f sPd −1 20f20 2 dsP, Adg where dsP, Ad denotes the distance between points P and A. (a) Suppose the exposure of a person to the disease is the sum of the probabilities of catching the disease from all members of the population. Assume that the infected people are uniformly distributed throughout the city, with k infected individuals per square kilometer. Find a double integral that represents the exposure of a person residing at A. (b) Evaluate the integral for the case in which A is the center of the city and for the case in which A is located on the edge of the city. Where would you prefer to live? 29. The joint density function for a pair of random variables X and Y is f sx, yd −H Cxs1 1 yd 0 if 0 < x < 1, 0 < y < 2 otherwise

(a) Find the value of the constant C. (b) Find PsX < 1, Y < 1d. (c) Find PsX 1 Y < 1d.

30. (a) Verify that f sx, yd −H 4xy 0 if 0 < x < 1, 0 < y < 1 otherwise

is a joint density function. (b) If X and Y are random variables whose joint density function is the function f in part (a), find (i) P(X > 1 | 2) | (ii) P(X > 1 | 2, Y < 1 | 2) (c) Find the expected values of X and Y.

31. Suppose X and Y are random variables with joint density function f sx, yd −H 0.1e2s0.5x10.2yd 0 if x > 0, y > 0 otherwise

(a) Verify that f is indeed a joint density function. (b) Find the following probabilities. (i) PsY > 1d (ii) PsX < 2, Y < 4d (c) Find the expected values of X and Y.

32. (a) A lamp has two bulbs, each of a type with average lifetime 1000 hours. Assuming that we can model the probability of failure of a bulb by an exponential density function with mean  −1000, find the probability that both of the lamp’s bulbs fail within 1000 hours. (b) Another lamp has just one bulb of the same type as in part (a). If one bulb burns out and is replaced by a bulb of the same type, find the probability that the two bulbs fail within a total of 1000 hours. 33. Suppose that X and Y are independent random variables, where X is normally distributed with mean 45 and standard

Surface Area

In this section we apply double integrals to the problem of computing the area of a surface. In Section 8.2 we found the area of a very special type of surface––a surface of revolution––by the methods of single-variable calculus. Here we compute the area of a surface with equation z −fsx, yd, the graph of a function of two variables. Let S be a surface with equation z −fsx, yd, where f has continuous partial derivatives. For simplicity in deriving the surface area formula, we assume that fsx, yd > 0 and the domain D of f is a rectangle. We divide D into small rectangles Rij with area DA −Dx Dy. If sxi, yjd is the corner of Rij closest to the origin, let Pijsxi, yj, fsxi, yjdd be 15.5

In Section 16.6 we will deal with areas of more general surfaces, called parametric surfaces, and so this section may be omitted if that later section will be covered.

the point on S directly above it (see Figure 1). The tangent plane to S at Pij is an approximation to S near Pij. So the area DTij of the part of this tangent plane (a parallelogram) that lies directly above Rij is an approximation to the area DSij of the part of S that lies directly above Rij. Thus the sum DTij is an approximation to the total area of S, and this approximation appears to improve as the number of rectangles increases. Therefore we define the surface area of S to be

1 | AsSd −lim | m, nl` o m

i−1 o n

j−1 DTij

To find a formula that is more convenient than Equation 1 for computational purposes, we let a and b be the vectors that start at Pij and lie along the sides of the parallelogram with area DTij. (See Figure 2.) Then DTij −|a 3 b|. Recall from Section 14.3 that fxsxi, yjd and fysxi, yjd are the slopes of the tangent lines through Pij in the directions of a and b. Therefore a −Dx i 1 fxsxi, yjd Dx k b −Dy j 1 fysxi, yjd Dyk and a 3 b −Z i Dx 0 j 0 Dy k fxsxi, yjd Dx fysxi, yjd Dy Z −2fxsxi, yjd Dx Dy i 2 fysxi, yjd Dx Dy j 1 Dx Dy k −f2fxsxi, yjdi 2 fysxi, yjdj 1 kg DA

Thus DTij −|a 3 b| −sf fxsxi, yjdg2 1 f fysxi, yjdg2 1 1 DA From Definition 1 we then have

AsSd −lim m, nl ` o m

i−1 o n

j−1 DTij

−lim m, nl ` o m

i−1 o n

j−1 sf fxsxi, yjdg2 1 f fysxi, yjdg2 1 1 DA

and by the definition of a double integral we get the following formula.

2 The area of the surface with equation z −fsx, yd, sx, yd [ D, where fx and fy are continuous, is AsSd −y Dy sf fxsx, ydg2 1 f fysx, ydg2 1 1 dA

We will verify in Section 16.6 that this formula is consistent with our previous formula for the area of a surface of revolution. If we use the alternative notation for partial derivatives, we can rewrite Formula 2 as follows:

3 AsSd −yy D Î1 1S −z −xD 2 1S −z −yD 2 dA y 0 z

x Î ÎTij Pij

Îy

Îx

D ÎA Rij (xi, yj)

FIGURE 1

y 0 z

x ÎTij Pij

Îy

Îx b a

FIGURE 2

Notice the similarity between the surface area formula in Equation 3 and the arc length formula from Section 8.1: L −y b aÎ1 1S dy dxD 2 dx

EXAMPLE 1 Find the surface area of the part of the surface z −x 2 1 2y 1 2 that lies above the triangular region T in the xy-plane with vertices s0, 0d, s1, 0d, and s1, 1d. SOLUTION The region T is shown in Figure 3 and is described by T −hsx, yd | 0 < x < 1, 0 < y < xj Using Formula 2 with fsx, yd −x 2 1 2y 1 2 , we get

A −y Ty ss2xd2 1 s2d2 1 1 dA −y 0 y | 1 | 0 s4x 2 1 5 dy dx | x

−y 0 xs4x 2 1 5 dx −1 | 1 | 8 2 3s4x 2 1 5d3y2g0 1 | −1 | 12(27 2 5s5 | )

Figure 4 shows the portion of the surface whose area we have just computed. ■

EXAMPLE 2 Find the area of the part of the paraboloid z −x 2 1 y 2 that lies under the plane z −9. SOLUTION The plane intersects the paraboloid in the circle x 2 1 y 2 −9, z −9. Therefore the given surface lies above the disk D with center the origin and radius 3. (See Figure 5.) Using Formula 3, we have

A −y Dy Î1 1S −z −xD 2 1S −z −yD 2 dA −y Dys1 1 s2xd2 1 s2yd2 dA −y Dy s1 1 4sx 2 1 y 2d dA Converting to polar coordinates, we obtain

A −y | 0 y | 2 | 0 s1 1 4r 2 r dr d −y | 3 | 0 d y | 2 | 3 0 1 8s1 1 4r 2 s8rd dr

−2(1 | 8) 2 | 3s1 1 4r 2d3y2g0 3 − 6 (37s37 2 1)  ■ x y=x

T

(1, 0) (1, 1)

(0, 0) y

FIGURE 3

x 0 z

T

FIGURE 4

9

x z

y 3 D

FIGURE 5

15.5 Exercises

1–2 Find the area of the indicated part of the surface (above the region D). 1. 2.

y (2, _2, 0) x z z=10+x+¥

D 2 _2 

D z=3+xy

≈+¥¯1, z=0 y x z 3–14 Find the area of the surface. 3. The part of the plane 5x 1 3y 2 z 1 6 −0 that lies above the rectangle f1, 4g 3 f2, 6g

4. The part of the plane 6x 1 4y 1 2z −1 that lies inside the cylinder x 2 1 y 2 −25

5. The part of the plane 3x 1 2y 1 z −6 that lies in the first octant 6. The part of the surface 2y 1 4z 2 x 2 −5 that lies above the triangle with vertices s0, 0d, s2, 0d, and s2, 4d 7. The part of the paraboloid z −1 2 x 2 2 y 2 that lies above the plane z −22
