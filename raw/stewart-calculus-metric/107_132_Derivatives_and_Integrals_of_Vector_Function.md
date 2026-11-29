# 13.2 Derivatives and Integrals of Vector Functions

# CHAPTER 13    Vector Functions

61. Properties of Limits Suppose u and v are vector functions that possess limits as t l a and let c be a constant. Prove the following prop­erties of limits.

(a) lim t la fustd 1 vstdg −lim t la ustd 1 lim t la vstd

(b) lim t l a custd −c lim t l a ustd

(c) lim t l a fustd vstdg −lim t l a ustd lim t l a vstd

(d) lim t l a fustd 3 vstdg −lim t l a ustd 3 lim t l a vstd 62. Show that lim t l a rstd −b if and only if for every « . 0 there is a number . 0 such that if 0 , | t 2 a| , then | rstd 2 b| , « Derivatives and Integrals of Vector Functions Later in this chapter we are going to use vector functions to describe the motion of planets and other objects through space. Here we prepare the way by developing the calculus of vec­tor functions. ■ Derivatives The derivative r9 of a vector function r is defined in much the same way as for realvalued functions: dr dt −r9std −lim h l 0 rst 1 hd 2 rstd h if this limit exists. The geometric significance of this definition is shown in Figure 1. If the points P and Q have position vectors rstd and rst 1 hd, then PQ l represents the vector rst 1 hd 2 rstd, which can therefore be regarded as a secant vector. If h . 0, the scalar multiple s1yhdsrst 1 hd 2 rstdd has the same direction as rst 1 hd 2 rstd. As h l 0, it appears that this vector approaches a vector that lies on the tangent line. For this reason, the vector r9std is called the tangent vector to the curve defined by r at the point P, provided that r9std exists and r9std ± 0. The tangent line to C at P is defined to be the line through P parallel to the tangent vector r9std. (b) The tangent vector rª(t) (a) The secant vector PQ P Q r(t+h)-r(t) r(t) r(t+h) P Q r(t+h) r(t) rª(t) y z z y r(t+h)-r(t) h The following theorem gives us a convenient method for computing the derivative of a vector function r: just differentiate each component of r. 2 Theorem If rstd −k fstd, tstd, hstdl −fstd i 1 tstd j 1 hstd k, where f, t, and h are differentiable functions, then r9std −k f9std, t9std, h9stdl −f9std i 1 t9std j 1 h9std k 13.2 Notice that when 0 , h , 1, multiplying the secant vector by 1yh stretches the vector, as shown in Figure 1(b). FIGURE 1

SECTION 13.2 Derivatives and Integrals of Vector Functions PROOF r9std −lim Dt l 0 1 Dt frst 1 Dtd 2 rstdg −lim Dt l 0 1 Dt fk fst 1 Dtd, tst 1 Dtd, hst 1 Dtdl 2 k fstd, tstd, hstdlg −lim Dt l 0 K fst 1 Dtd 2 fstd Dt , tst 1 Dtd 2 tstd Dt , hst 1 Dtd 2 hstd Dt −K lim Dt l 0 fst 1 Dtd 2 fstd Dt , lim Dt l 0 tst 1 Dtd 2 tstd Dt , lim Dt l 0 hst 1 Dtd 2 hstd Dt

−k f9std, t9std, h9stdl ■ A unit vector that has the same direction as the tangent vector is called the unit tangent vector T and is defined by Tstd − r9std |r9std| EXAMPLE 1 (a) Find the derivative of rstd −s1 1 t 3d i 1 te2t j 1 sin 2t k. (b) Find the unit tangent vector at the point where t −0. SOLUTION (a) According to Theorem 2, we differentiate each component of r: r9std −3t 2 i 1 s1 2 tde2t j 1 2 cos 2t k (b) Since rs0d −i and r9s0d −j 1 2k, the unit tangent vector at the point s1, 0, 0d is

Ts0d − r9s0d |r9s0d| −j 1 2k s1 1 4 − s5 j 1 s5 k ■ EXAMPLE 2 For the curve rstd −st i 1 s2 2 td j, find r9std and sketch the position vector rs1d and the tangent vector r9s1d. SOLUTION We have r9std − 2st i 2 j and r9s1d −1 2 i 2 j The curve is a plane curve and elimination of the parameter from the equations x −st , y −2 2 t gives y −2 2 x 2, x > 0. In Figure 2 we draw the position vector rs1d −i 1 j starting at the origin and the tangent vector r9s1d starting at the corresponding point s1, 1d. ■ EXAMPLE 3 Find parametric equations for the tangent line to the helix with parametric equations x −2 cos t y −sin t z −t at the point s0, 1, y2d. SOLUTION The vector equation of the helix is rstd −k2 cos t, sin t, tl, so r9std −k22 sin t, cos t, 1l FIGURE 2 Notice from Figure 2 that the tangent vector points in the direction of increasing t. (See Exercise 60.) r(1) rª(1) (1, 1) y

# CHAPTER 13    Vector Functions

The parameter value corresponding to the point s0, 1, y2d is t − y2, so the tangent vector there is r9s y2d −k22, 0, 1l. The tangent line is the line through s0, 1, y2d parallel to the vector k22, 0, 1l, so by Equations 12.5.2 its parametric equations are

x −22t y −1 z −

2 1 t ■ z _1 _2 y _0.5 0.5 Just as for real-valued functions, the second derivative of a vector function r is the derivative of r9, that is, r0 −sr9d9. For instance, the second derivative of the function in Example 3 is r0std −k22 cos t, 2sin t, 0l ■ Differentiation Rules The next theorem shows that the differentiation formulas for real-valued functions have their counterparts for vector-valued functions. 3 Theorem Suppose u and v are differentiable vector functions, c is a scalar, and f is a real-valued function. Then 1. d dt fustd 1 vstdg −u9std 1 v9std 2. d dt fcustdg −cu9std 3. d dt f fstd ustdg −f9std ustd 1 fstd u9std 4. d dt fustd vstdg −u9std vstd 1 ustd v9std 5. d dt fustd 3 vstdg −u9std 3 vstd 1 ustd 3 v9std 6. d dt fus fstddg −f9stdu9s fstdd (Chain Rule) This theorem can be proved either directly from Definition 1 or by using Theorem 2 and the corresponding differentiation formulas for real-valued functions. The proof of Formula 4 follows; the remaining formulas are left as exercises. The helix and the tangent line in Example 3 are shown in Figure 3. FIGURE 3 In Section 13.4 we will see how r9std and r0std can be interpreted as the velocity and acceleration vectors of a particle moving through space with position vector rstd at time t.

SECTION 13.2 Derivatives and Integrals of Vector Functions PROOF OF FORMULA 4 Let ustd −k f1std, f2std, f3stdl vstd −kt1std, t2std, t3stdl Then ustd vstd −f1std t1std 1 f2std t2std 1 f3std t3std −o i−1 fistd tistd so the ordinary Product Rule gives dt fustd vstdg −d dt o i−1 fistd tistd −o i−1 dt f fistd tistdg −o i−1 f f9i std tistd 1 fistd t9istdg −o i−1 f9i std tistd 1 o i−1 fistd t9istd

−u9std vstd 1 ustd v9std

■ We use Formula 4 to prove the following theorem. 4 Theorem If |rstd| −c (a constant), then r9std is orthogonal to rstd for all t. PROOF Since rstd rstd −|rstd| 2 −c 2 and c 2 is a constant, Formula 4 of Theorem 3 gives 0 −d dt frstd rstdg −r9std rstd 1 rstd r9std −2r9std rstd Thus r9std rstd −0, which says that r9std is orthogonal to rstd. ■ Geometrically, Theorem 4 says that if a curve lies on a sphere with center the origin, then the tangent vector r9std is always perpendicular to the position vector rstd. (See Figure 4.) ■ Integrals The definite integral of a continuous vector function rstd can be defined in much the same way as for real-valued functions except that the integral is a vector. But then we can express the integral of r in terms of the integrals of its component functions f, t, and h as follows. (We use the notation of Chapter 5.) y b a rstd dt −lim nl ` o n i−1 rst* i d Dt −lim nl ` FSo n i−1 fst* i d DtD i 1So n i−1 tst* i d DtD j 1So n i−1 hst* i d DtD kG and so

y b a rstd dt −Sy b a fstd dtD i 1Sy b a tstd dtD j 1Sy b a hstd dtD k z y r(t) rª(t) FIGURE 4

# CHAPTER 13    Vector Functions

This means that we can evaluate an integral of a vector function by integrating each component function. We can extend the Fundamental Theorem of Calculus to continuous vector functions as follows: y b a rstd dt −Rstdg b a −Rsbd 2 Rsad where R is an antiderivative of r, that is, R9std −rstd. We use the notation y rstd dt for indefinite integrals (antiderivatives). EXAMPLE 4 If rstd −2 cos t i 1 sin t j 1 2t k, then y rstd dt −Sy 2 cos t dtD i 1Sy sin t dtD j 1Sy 2t dtD k −2 sin t i 2 cos t j 1 t 2 k 1 C where C is a vector constant of integration, and

y

y2 rstd dt −f2 sin t i 2 cos t j 1 t 2 kg0

y2 −2i 1 j 1 4 k ■ 13.2 Exercises 1. The figure shows a curve C given by a vector function rstd.

(a) Draw the vectors rs4.5d 2 rs4d and rs4.2d 2 rs4d.

(b) Draw the vectors rs4.5d 2 rs4d 0.5 and rs4.2d 2 rs4d 0.2

(c) Write expressions for r9s4d and the unit tangent vector Ts4d.

(d) Draw the vector Ts4d. y R Q P r(4.5) r(4.2) r(4) 2. (a) Make a large sketch of the curve described by the vector function rstd −kt 2, tl, 0 < t < 2, and draw the vectors rs1d, rs1.1d, and rs1.1d 2 rs1d.

(b) Draw the vector r9s1d starting at (1, 1), and compare it with the vector rs1.1d 2 rs1d 0.1

Explain why these vectors are so close to each other in length and direction. 3–8 (a) Sketch the plane curve with the given vector equation. (b) Find r9std. (c) Sketch the position vector rstd and the tangent vector r9std for the given value of t. 3. rstd −kt 2 2, t 2 1 1l, t −21 4. rstd −kt 2, t 3l, t −1 5. rstd −e2t i 1 et j, t −0 6. rstd −e t i 1 2t j, t −0 7. rstd −4 sin t i 2 2 cos t j, t −3 y4 8. rstd −scos t 1 1d i 1 ssin t 2 1d j, t −2 y3 9–16 Find the derivative of the vector function. 9. rstd −kst 2 2 , 3, 1yt 2l 10. rstd −ke2t, t 2 t 3, ln tl 11. rstd −t 2 i 1 cosst 2d j 1 sin2t k 12. rstd − 1 1 t i 1 t 1 1 t j 1 t 2 1 1 t k 13. rstd −t sin t i 1 e t cos t j 1 sin t cos t k 14. rstd −sin2at i 1 te bt j 1 cos2ct k 15. rstd −a 1 t b 1 t 2 c 16. rstd −t a 3 sb 1 t cd

SECTION 13.2 Derivatives and Integrals of Vector Functions 36. At what point do the curves r1std −kt, 1 2 t, 3 1 t 2l and r2ssd −k3 2 s, s 2 2, s 2 l intersect? Find their angle of intersection correct to the nearest degree. 37–42 Evaluate the integral. 37. y 0 st i 2 t 3 j 1 3t 5 kd dt 38. y 1 (2t 3y2 i 1 st 1 1dst k) dt 39. y 0 S t 1 1 i 1 t 2 1 1 j 1 t t 2 1 1 kD dt 40. y

y4 ssec t tan t i 1 t cos 2t j 1 sin2 2t cos 2t kd dt 41. y S 1 1 t 2 i 1 tet2 j 1 st kD dt 42. y St cos t 2 i 1 1 t j 1 sec 2t kD dt 43. Find rstd if r9std −2t i 1 3t 2 j 1 st k and rs1d −i 1 j. 44. Find rstd if r9std −t i 1 e t j 1 te t k and rs0d −i 1 j 1 k. 45. Prove Formula 1 of Theorem 3. 46. Prove Formula 3 of Theorem 3. 47. Prove Formula 5 of Theorem 3. 48. Prove Formula 6 of Theorem 3. 49. If ustd −ksin t, cos t, tl and vstd −kt, cos t, sin tl, use Formula 4 of Theorem 3 to find dt fustd vstdg 50. If u and v are the vector functions in Exercise 49, use Formula 5 of Theorem 3 to find dt fustd 3 vstdg 51. Find f 9s2d, where f std −ustd vstd, us2d −k1, 2, 21l, u9s2d −k3, 0, 4l, and vstd −kt, t 2, t 3l. 52. If rstd −ustd 3 vstd, where u and v are the vector functions in Exercise 51, find r9s2d. 53. If rstd −a cos t 1 b sin t, where a and b are constant vectors, show that rstd 3 r9std − a 3 b. 54. If r is the vector function in Exercise 53, show that r0std 1 2rstd −0. 55. Show that if r is a vector function such that r0 exists, then dt frstd 3 r9stdg −rstd 3 r0std 17–20 Find the unit tangent vector Tstd at the point with the given value of the parameter t. 17. rstd −kt 2 2 2t, 1 1 3t, 1 3t 3 1 1 2t 2l, t −2 18. rstd −ktan21t, 2e 2t, 8te tl, t −0 19. rstd −cos t i 1 3t j 1 2 sin 2t k, t −0 20. rstd −sin2 t i 1 cos2 t j 1 tan2 t k, t − y4 21–22 Find the unit tangent vector Tstd at the given point on the curve. 21. rstd −kt 3 1 1, 3t 2 5, 4yt l, s2, 22, 4d 22. rstd −sin t i 1 5t j 1 cos t k, s0, 0, 1d 23. If rstd −kt 4, t, t 2 l, find r9std, Ts1d, r0std, and r9std 3 r0std. 24. If rstd −ke 2t, e23t, t l, find r9s0d, Ts0d, r0s0d, and r9s0d 3 r0s0d. 25–28 Find parametric equations for the tangent line to the curve with the given parametric equations at the specified point. 25. x −t 2 1 1, y −4st , z −e t 22t; s2, 4, 1d 26. x −lnst 1 1d, y −t cos 2t, z −2t; s0, 0, 1d 27. x −e2t cos t, y −e2t sin t, z −e2t; s1, 0, 1d 28. x −st 2 1 3 , y −lnst 2 1 3d, z −t; s2, ln 4, 1d 29. Find a vector equation for the tangent line to the curve of intersection of the cylinders x 2 1 y 2 −25 and y 2 1 z 2 −20 at the point s3, 4, 2d. 30. Find the point on the curve rstd −k2 cos t, 2 sin t, e t l, 0 < t < , where the tangent line is parallel to the plane s3 x 1 y −1. 31–33 Find parametric equations for the tangent line to the curve with the given parametric equations at the specified point. Illustrate by graphing both the curve and the tangent line on a common screen. 31. x −t, y −e2t, z −2t 2 t 2; s0, 1, 0d 32. x −2 cos t, y −2 sin t, z −4 cos 2t; (s3 , 1, 2) 33. x −t cos t, y −t, z −t sin t; s2 , , 0d 34. (a) Find the point of intersection of the tangent lines to the curve rstd −ksin t, 2 sin t, cos tl at the points where t −0 and t −0.5.

(b) Illustrate by graphing the curve and both tangent lines. 35. The curves r1std −kt, t 2, t 3l and r2std −ksin t, sin 2t, tl intersect at the origin. Find their angle of intersection correct to the nearest degree. ; ;
