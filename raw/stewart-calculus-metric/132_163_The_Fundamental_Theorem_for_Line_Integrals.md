# 16.3 The Fundamental Theorem for Line Integrals

# CHAPTER 16    Vector Calculus

axis of the wire (as in the figure). Ampère’s Law relates the electric current to its magnetic effects and states that yC B dr − 0I where I is the net current that passes through any surface bounded by a closed curve C, and 0 is a constant called the permeability of free space. By taking C to be a circle with radius r, show that the magnitude B −| B| of the magnetic field at a distance r from the center of the wire is B − 0I 2r B The Fundamental Theorem for Line Integrals Recall from Section 5.3 that Part 2 of the Fundamental Theorem of Calculus can be written as y b a F9sxd dx −Fsbd 2 Fsad where F9 is continuous on fa, bg. Equation 1 says that to evaluate the definite integral of F9 on fa, bg, we need only know the values of F at a and b, the endpoints of the interval. In this section we formulate a similar result for line integrals. ■ The Fundamental Theorem for Line Integrals If we think of the gradient vector =f of a function f of two or three variables as a sort of derivative of f , then the following theorem can be regarded as a version of the Funda­ mental Theorem for line integrals. 2 Theorem Let C be a smooth curve given by the vector function rstd, a < t < b. Let f be a differentiable function of two or three variables whose gradient vector =f is continuous on C. Then yC =f dr −fsrsbdd 2 fsrsadd NOTE 1 Theorem 2 says that we can evaluate the line integral of a conservative vector field (the gradient vector field of the potential function f ) simply by knowing the value of f at the endpoints of C. In fact, Theorem 2 says that the line integral of =f is the net change in f. If f is a function of two variables and C is a plane curve with initial point Asx1, y1d and terminal point Bsx2, y2d, as in Figure 1(a), then Theorem 2 becomes yC =f dr −fsx2, y2d 2 fsx1, y1d If f is a function of three variables and C is a space curve joining the point Asx1, y1, z1d to the point Bsx2, y2, z2d, as in Figure 1(b), then we have yC =f dr −fsx2, y2, z2d 2 fsx1, y1, z1d 16.3 A(x¡, y¡) B(x™, y™) y (a) A(x¡, y¡, z¡) B(x™, y™, z™) y z (b) FIGURE 1

SECTION 16.3 The Fundamental Theorem for Line Integrals NOTE 2 Under the hypotheses of Theorem 2, if C1 and C2 are smooth curves with the same initial points and the same terminal points, then we can conclude that yC1 =f dr −yC2 =f dr We prove Theorem 2 for the case where f is a function of three variables. PROOF OF THEOREM 2 Using Definition 16.2.13, we have yC =f dr −y b a =fsrstdd r9std dt −y b aS −f −x dx dt 1 −f −y dy dt 1 −f −z dz dtD dt −y b a d dt fsrstdd dt (by the Chain Rule) −fsrsbdd 2 fsrsadd The last step follows from the Fundamental Theorem of Calculus (Equation 1). ■ NOTE 3 Although we have proved Theorem 2 for smooth curves, it is also true for piecewise-smooth curves. This can be seen by subdividing C into a finite number of smooth curves and adding the resulting integrals. EXAMPLE 1 Find the work done by the gravitational field Fsxd −2 mMG |x| 3 x in moving a particle with mass m from the point s3, 4, 12d to the point s2, 2, 0d along a piecewise-smooth curve C. (See Example 16.1.4.) SOLUTION From Section 16.1 we know that F is a conservative vector field and, in fact, F −=f, where fsx, y, zd − mMG sx 2 1 y 2 1 z 2 Therefore, by Theorem 2, the work done is W −yC F dr −yC =f dr −fs2, 2, 0d 2 fs3, 4, 12d

− mMG s2 2 1 2 2 2 mMG s3 2 1 4 2 1 12 2 −mMGS 2s2 2 1 13D ■ ■ Independence of Path Suppose C1 and C2 are two piecewise-smooth curves (which are called paths) that have the same initial point A and terminal point B. We know from Example 16.2.4 that, in general, yC1 F dr ± yC2 F dr. But in Note 2 we observed that y

C1 =f dr −y

C2 =f dr

# CHAPTER 16    Vector Calculus

whenever =f is continuous (see Figure 2). In other words, the line integral of a conservative vector field depends only on the initial point and terminal point of a curve. In general, if F is a continuous vector field with domain D, we say that the line integral yC F dr is independent of path if yC1 F dr −yC2 F dr for any two paths C1 and C2 in D that have the same initial points and the same terminal points. With this terminology we can say that line integrals of conservative vector fields are independent of path. A curve is called closed if its terminal point coincides with its initial point, that is, rsbd −rsad. (See Figure 3.) If yC F dr is independent of path in D and C is any closed path in D, we can choose any two points A and B on C and regard C as being composed of the path C1 from A to B followed by the path C2 from B to A. (See Fig­ure 4.) Then yC F dr −y

C1 F dr 1 y

C2 F dr −y

C1 F dr 2 y

2C2 F dr −0 since C1 and 2C2 have the same initial and terminal points. Conversely, if it is true that yC F dr −0 whenever C is a closed path in D, then we demonstrate independence of path as follows. Take any two paths C1 and C2 from A to B in D and define C to be the curve consisting of C1 followed by 2C2. Then 0 −yC F dr −y

C1 F dr 1 y

2C2 F dr −y

C1 F dr 2 y

C2 F dr and so yC1 F dr −yC2 F dr. Thus we have proved the following theorem. 3 Theorem yC F dr is independent of path in D if and only if yC F dr −0 for every closed path C in D. Since we know that the line integral of any conservative vector field F is independent of path, it follows that yC F dr −0 for any closed path. The physical interpretation is that the work done by a conservative force field (such as the gravitational or electric field in Section 16.1) as it moves an object around a closed path is 0. The following theorem says that the only vector fields that are independent of path are conservative. It is stated and proved for plane curves, but there is a similar version for space curves. We assume that D is open, which means that for every point P in D there is a disk with center P that lies entirely in D. (So D doesn’t contain any of its boundary points.) In addition, we assume that D is connected: this means that any two points in D can be joined by a path that lies in D. 4 Theorem Suppose F is a vector field that is continuous on an open connected region D. If yC F dr is independent of path in D, then F is a conservative vector field on D; that is, there exists a function f such that =f −F. PROOF Let Asa, bd be a fixed point in D. We construct the desired potential function f by defining fsx, yd −y sx, yd sa, bd F dr for any point sx, yd in D. Since yC F dr is independent of path, it does not matter which path C from sa, bd to sx, yd is used to evaluate fsx, yd. Since D is open, there exists a disk contained in D with center sx, yd. Choose any point sx1, yd in the disk with x1 , x and let C consist of any path C1 from sa, bd to sx1, yd followed by the horizontal FIGURE 3 A closed curve C¡ C™ B A FIGURE 4 FIGURE 2 y

C1 =f dr −y

C2 =f dr A B C¡ y C™

SECTION 16.3 The Fundamental Theorem for Line Integrals line segment C2 from sx1, yd to sx, yd. (See Figure 5.) Then fsx, yd −y

C1 F dr 1 y

C2 F dr −y sx1, yd sa, bd F dr 1 y

C2 F dr Notice that the first of these integrals does not depend on x, so − −x fsx, yd −0 1 − −x y

C2 F dr If we write F −P i 1 Q j, then y

C2 F dr −y

C2 P dx 1 Q dy On C2, y is constant, so dy −0. Using t as the parameter, where x1 < t < x, we have − −x fsx, yd −− −x yC2 P dx 1 Q dy −− −x y x1 Pst, yd dt −Psx, yd by Part 1 of the Fundamental Theorem of Calculus (see Section 5.3). A similar argument, using a vertical line segment (see Figure 6), shows that − −y fsx, yd −− −y y

C2 P dx 1 Q dy −− −y y y y1 Qsx, td dt −Qsx, yd Thus F −P i 1 Q j −−f −x i 1 −f −y j −=f which says that F is conservative. ■ ■ Conservative Vector Fields and Potential Functions The question remains: how can we determine whether or not a vector field F is con­ servative? And if we know that a field F is conservative, how can we find a potential function f? Suppose it is known that F −P i 1 Q j is conservative, where P and Q have contin­ uous first-order partial derivatives. Then there is a function f such that F −=f, that is, P −−f −x and Q −−f −y Therefore, by Clairaut’s Theorem, −P −y − −2f −y −x − −2f −x −y −−Q −x 5 Theorem If Fsx, yd −Psx, yd i 1 Qsx, yd j is a conservative vector field, where P and Q have continuous first-order partial derivatives on a domain D, then throughout D we have −P −y −−Q −x The converse of Theorem 5 is true only for a special type of region. To explain this, we first need the concept of a simple curve, which is a curve that doesn’t intersect itself anywhere between its endpoints. [See Figure 7; rsad −rsbd for a simple closed curve, but rst1d ± rst2d when a , t1 , t2 , b.] (a, b) y (x¡, y) C¡ C™ (x, y) FIGURE 5 (a, b) y (x, y) C¡ C™ (x, y¡) FIGURE 6 simple, not closed not simple, not closed simple, closed not simple, closed FIGURE 7 Types of curves

# CHAPTER 16    Vector Calculus

In Theorem 4 we needed an open connected region. For the next theorem we need a stronger condition. A simply-connected region in the plane is a connected region D such that every simple closed curve in D encloses only points that are in D. Notice from Figure 8 that, intuitively speaking, a simply-connected region contains no hole and can’t consist of two separate pieces. simply-connected region regions that are not simply-connected FIGURE 8 In terms of simply-connected regions, we can now state a partial converse to Theorem 5 that gives a convenient method for verifying that a vector field on R 2 is conservative. The proof will be sketched in Section 16.4 as a consequence of Green’s Theorem. 6 Theorem Let F −P i 1 Q j be a vector field on an open simply-connected region D. Suppose that P and Q have continuous first-order partial derivatives and −P −y −−Q −x throughout D Then F is conservative. EXAMPLE 2 Determine whether or not the given vector field is conservative. (a) Fsx, yd −sx 2 yd i 1 sx 2 2d j (b) Fsx, yd −s3 1 2xyd i 1 sx 2 2 3y 2d j SOLUTION (a) Let Psx, yd −x 2 y and Qsx, yd −x 2 2. Then −P −y −21 −Q −x −1 Since −Py−y ± −Qy−x, F is not conservative by Theorem 5. (b) Let Psx, yd −3 1 2xy and Qsx, yd −x 2 2 3y 2. Then −P −y −2x −−Q −x Also, the domain of F is the entire plane sD −R 2d, which is open and simplyconnected. Therefore we can apply Theorem 6 and conclude that F is conservative. ■ In Example 2(b), Theorem 6 told us that F is conservative, but it did not tell us how to find the (potential) function f such that F −=f. The proof of Theorem 4 gives us a clue as to how to find f. We use “partial integration” as in the following example. Figures 9 and 10 show the vector fields in Examples 2(a) and 2(b), respec­tively. The vectors in Figure 9 that start on the closed curve C all appear to point in roughly the same direction as C. So it looks as if yC F dr . 0 and therefore F is not conservative. The calculation in Example 2(a) confirms this impression. Some of the vectors near the curves C1 and C2 in Figure 10 point in approximately the same direction as the curves, whereas others point in the opposite direc­ tion. So it appears plau­sible that line integrals around all closed paths are 0. Example 2(b) shows that F is indeed conservative. _10 _10 FIGURE 9 C™ C¡ _2 _2 FIGURE 10

SECTION 16.3 The Fundamental Theorem for Line Integrals EXAMPLE 3 If Fsx, yd −s3 1 2xyd i 1 sx 2 2 3y 2d j, find a function f such that F −=f. SOLUTION From Example 2(b) we know that F is conservative and so there exists a function f with =f −F, that is, fxsx, yd −3 1 2xy fysx, yd −x 2 2 3y 2 Integrating (7) with respect to x, we obtain fsx, yd −3x 1 x 2y 1 tsyd Notice that the constant of integration is a constant with respect to x, that is, a function of y, which we have called tsyd. Next we differentiate both sides of (9) with respect to y : fysx, yd −x 2 1 t9syd Comparing (8) and (10), we see that t9syd −23y 2 Integrating with respect to y, we have tsyd −2y 3 1 K where K is a constant. Putting this in (9), we have fsx, yd −3x 1 x 2y 2 y 3 1 K as the desired potential function. ■ EXAMPLE 4 Evaluate the line integral yC F dr, where Fsx, yd −s3 1 2xyd i 1 sx 2 2 3y 2d j and C is the curve given by rstd −e t sin t i 1 e t cos t j 0 < t < SOLUTION 1 From Example 2(b) we know that F is conservative, so we can use Theorem 2. In Example 3 we found that a potential function for F is fsx, yd −3x 1 x 2y 2 y 3 (choosing K −0). According to Theorem 2, we need to know only the initial and terminal points of C , namely, rs0d −s0, 1d and rsd −s0, 2ed. Then yC F dr −yC =f dr −fs0, 2ed 2 fs0, 1d −e 3 2 s21d −e 3 1 1 This method is much shorter than the straightforward method for evaluating line integrals that we learned in Section 16.2. SOLUTION 2 Because F is conservative, we know that yC F dr is independent of path. Let's replace the curve C with another (simpler) curve C1 that has the same initial point

# CHAPTER 16    Vector Calculus

and the same terminal point as C. Let C1 be the straight line segment from s0, 1d to s0, 2ed as shown in Figure 11. Then C1 is represented by rstd −2t j 21 < t < e and yC F dr −yC1 F dr −y e 21 Fsrstdd r9std dt −y e 21 s3 i 2 3t 2 jd s2jd dt

−y e 21 3t 2 dt −t 3| e 21 −e 3 1 1  ■ A criterion for determining whether or not a vector field F on R 3 is conservative is given in Section 16.5. Meanwhile, the next example shows that the technique for finding the potential function is much the same as for vector fields on R 2. EXAMPLE 5 If Fsx, y, zd −y 2 i 1 s2xy 1 e 3 zd j 1 3ye 3 z k, find a function f such that =f −F. SOLUTION If there is such a function f, then fxsx, y, zd −y 2

fysx, y, zd −2xy 1 e 3 z fzsx, y, zd −3ye 3 z

Integrating (11) with respect to x, we get fsx, y, zd −xy 2 1 tsy, zd where tsy, zd is a constant with respect to x. Then differentiating (14) with respect to y, we have fysx, y, zd −2xy 1 tysy, zd and comparison with (12) gives tysy, zd −e 3 z Thus tsy, zd −ye 3 z 1 hszd and we rewrite (14) as fsx, y, zd −xy 2 1 ye 3 z 1 hszd Finally, differentiating with respect to z and comparing with (13), we obtain h9szd −0 and therefore hszd −K, a constant. The desired function is fsx, y, zd −xy 2 1 ye 3 z 1 K It is easily verified that =f −F. ■ ■ Conservation of Energy Let’s apply the ideas of this chapter to a continuous force field F that moves an object along a path C given by rstd, a < t < b, where rsad −A is the initial point and rsbd −B is the terminal point of C. According to Newton’s Second Law of Motion (see Sec­ tion 13.4), the force Fsrstdd at a point on C is related to the acceleration astd −r0std by the equation Fsrstdd −mr0std y _10 _20 (0, _eπ) (0, 1) C¡ FIGURE 11

SECTION 16.3 The Fundamental Theorem for Line Integrals So the work done by the force on the object is W −yC F dr −y b a Fsrstdd r9std dt −y b a mr0std r9std dt −m 2 y b a d dt fr9std r9stdg dt (Theorem 13.2.3, Formula 4) −m 2 y b a d dt |r9std| 2 dt −m 2 f|r9std| 2ga b (Fundamental Theorem of Calculus) −m 2 (|r9sbd| 2 2 |r9sad| 2) Therefore W −1 2m|vsbd| 2 2 1 2m|vsad| where v −r9 is the velocity. The quantity 1 2m|vstd| 2, that is, half the mass times the square of the speed, is called the kinetic energy of the object. Therefore we can rewrite Equation 15 as W −KsBd 2 KsAd which says that the work done by the force field along C is equal to the change in kinetic energy at the endpoints of C. Now let’s further assume that F is a conservative force field; that is, we can write F −=f. In physics, the potential energy of an object at the point sx, y, zd is defined as Psx, y, zd −2fsx, y, zd, so we have F −2=P. Then by Theorem 2 we have W −yC F dr −2yC =P dr −2fPsrsbdd 2 Psrsaddg −PsAd 2 PsBd Comparing this equation with Equation 16, we see that PsAd 1 KsAd −PsBd 1 KsBd which says that if an object moves from one point A to another point B under the influence of a conservative force field, then the sum of its potential energy and its kinetic energy remains constant. This is called the Law of Conservation of Energy and it is the reason the vector field is called conservative. 16.3 Exercises 1. The figure shows a curve C and a contour map of a function f whose gradient is continuous. Find yC =f dr. y 2. A table of values of a function f with continuous gradient is given. Find yC =f dr, where C has parametric equations x −t 2 1 1 y −t 3 1 t 0 < t < 1 y

# CHAPTER 16    Vector Calculus

3–10 Determine whether or not F is a conservative vector field. If it is, find a function f such that F −=f. 3. Fsx, yd −sxy 1 y 2d i 1 sx 2 1 2xyd j 4. Fsx, yd −sy 2 2 2xd i 1 2xy j 5. Fsx, yd −y 2e xy i 1 s1 1 xyde xy j 6. Fsx, yd −ye x i 1 se x 1 e yd j 7. Fsx, yd −sye x 1 sin yd i 1 se x 1 x cos yd j 8. Fsx, yd −s2xy 1 y22d i 1 sx 2 2 2xy23d j, y . 0 9. Fsx, yd −sy 2 cos x 1 cos yd i 1 s2y sin x 2 x sin yd j 10. Fsx, yd −sln y 1 yyxd i 1 sln x 1 xyyd j 11. The figure shows the vector field Fsx, yd −k2xy, x 2l and three curves that start at (1, 2) and end at (3, 2).

(a) Explain why yC F dr has the same value for all three curves.

(b) What is this common value? y 12. Evaluate yC F dr for the vector field Fsx, yd −2xy i 1 sx 2 1 sin yd j and the curve C shown.

(a) (b) y (2, π/2) y 13. Let Fsx, yd −s3x 2 1 y 2d i 1 2xy j and let C be the curve shown. (2, 0) y (_2, 0) y=_ œ„„„„„ 4-≈

(a) Evaluate yC F dr directly.

(b) Show that F is conservative and find a function f such that F −=f.

(c) Evaluate yC F dr using Theorem 2.

(d) Evaluate yC F dr by first replacing C by a simpler curve that has the same initial and terminal points. 14 –15 A vector field F and a curve C are given. (a) Show that F is conservative and find a potential function f. (b) Evaluate yC F dr using Theorem 2. (c) Evaluate yC F dr by first replacing C with a line segment that has the same initial and terminal points. 14. Fsx, yd −ksin y 1 e x, x cos yl,

C: x −t, y −ts3 2 td, 0 < t < 3 15. Fsx, yd −kye xy, xe xyl,

C: x −sin t, y −e t21s1 2 cos td, 0 < t < 1 16. Evaluate yC =f dr, where f sx, y, zd −xy 2z 1 x 2 and C is the curve x −t 2, y −e t 221, z −t 2 1 t, 21 < t < 1. 17–24 (a) Find a function f such that F −=f and (b) use part (a) to evaluate yC F dr along the given curve C. 17. Fsx, yd −k2x, 4yl,

C is the arc of the parabola x −y 2 from s4, 22d to s1, 1d 18. Fsx, yd −s3 1 2xy 2d i 1 2x 2y j,

C is the arc of the hyperbola y −1yx from s1, 1d to (4, 1 4) 19. Fsx, yd −x 2y 3 i 1 x 3y 2 j,

C: rstd −kt 3 2 2t, t 3 1 2tl, 0 < t < 1 20. Fsx, yd −s1 1 xyde xy i 1 x 2e xy j, C: rstd −cos t i 1 2 sin t j, 0 < t < y2 21. Fsx, y, zd −2xy i 1 sx 2 1 2yzd j 1 y 2 k, C is the line segment from s2, 23, 1d to s25, 1, 2d 22. Fsx, y, zd −sy2z 1 2xz2d i 1 2xyz j 1 sxy 2 1 2x 2zd k, C: x −st , y −t 1 1, z −t 2, 0 < t < 1

SECTION 16.3 The Fundamental Theorem for Line Integrals 35. Show that if the vector field F −P i 1 Q j 1 R k is conservative and P, Q, R have continuous first-order partial derivatives, then −P −y −−Q −x −P −z −−R −x −Q −z −−R −y 36. Use Exercise 35 to show that the line integral yC y dx 1 x dy 1 xyz dz is not independent of path. 37–40 Determine whether or not the given set is (a) open, (b) connected, and (c) simply-connected. 37. hsx, yd | 0 , y , 3j 38. hsx, yd | 1 , | x| , 2j 39. hsx, yd | 1 < x 2 1 y 2 < 4, y > 0j 40. hsx, yd | sx, yd ± s2, 3dj 41. Let Fsx, yd −2y i 1 x j x 2 1 y 2 .

(a) Show that −Py−y −−Qy−x.

(b) Show that yC F dr is not independent of path. [Hint: Compute y

C1 F dr and y

C2 F dr, where C1 and C2 are the upper and lower halves of the circle x 2 1 y 2 −1 from s1, 0d to s21, 0d.] Does this contradict Theorem 6? 42. Inverse Square Fields Suppose that F is an inverse square force field, that is, Fsrd −cr | r|

for some constant c, where r −x i 1 y j 1 z k.

(a) Find the work done by F in moving an object from a point P1 along a path to a point P2 in terms of the distances d1 and d2 from these points to the origin.

(b) An example of an inverse square field is the gravitational field F −2smMGdry| r| 3 discussed in Example 16.1.4. Use part (a) to find the work done by the gravitational field when the earth moves from aphelion (at a maximum distance of 1.52 3 108 km from the sun) to perihelion (at a minimum distance of 1.47 3 108 km). (Use the values m −5.97 3 1024 kg, M −1.99 3 1030 kg, and G −6.67 3 10211 N∙m2ykg2.d

(c) Another example of an inverse square field is the elec­tric force field F −«qQry| r| 3 discussed in Example 16.1.5. Suppose that an electron with a charge of 21.6 3 10219 C is located at the origin. A positive unit charge is positioned a distance 10212 m from the elec­tron and moves to a position half that distance from the electron. Use part (a) to find the work done by the electric force field. (Use the value « −8.985 3 10 9.) 23. Fsx, y, zd −yze xz i 1 e xz j 1 xye xz k, C: rstd −st 2 1 1d i 1 st 2 2 1d j 1 st 2 2 2td k, 0 < t < 2 24. Fsx, y, zd −sin y i 1 sx cos y 1 cos zd j 2 y sin z k, C: rstd −sin t i 1 t j 1 2t k, 0 < t < y2 25–26 Show that the line integral is independent of path and evaluate the integral. 25. yC 2xe2y dx 1 s2y 2 x 2e2yd dy, C is any path from s1, 0d to s2, 1d 26. yC sin y dx 1 sx cos y 2 sin yd dy, C is any path from s2, 0d to s1, d 27. Suppose you’re asked to determine the curve that requires the least work for a force field F to move a particle from one point to another point. You decide to check first whether F is conservative, and indeed it turns out that it is. How would you reply to the request? 28. Suppose an experiment determines that the amount of work required for a force field F to move a particle from the point s1, 2d to the point s5, 23d along a curve C1 is 1.2 J and the work done by F in moving the particle along another curve C2 between the same two points is 1.4 J. What can you say about F? Why? 29–30 Find the work done by the force field F in moving an object from P to Q. 29. Fsx, yd −x 3 i 1 y 3 j; Ps1, 0d, Qs2, 2d 30. Fsx, yd −s2x 1 yd i 1 x j; Ps1, 1d, Qs4, 3d 31–32 Is the vector field shown in the figure conservative? Explain. 31. 32. y y 33. If Fsx, yd −sin y i 1 s1 1 x cos yd j, use a plot to guess whether F is conservative. Then determine whether your guess is correct. 34. Let F −=f, where f sx, yd −sinsx 2 2yd. Find curves C1 and C2 that are not closed and satisfy the equation.

(a) yC1 F dr −0 (b) yC2 F dr −1 ;
