# 16.5 Curl and Divergence

and C is any positively oriented simple closed curve that encloses the origin.

32. Calculate yC F dr, where Fsx, yd −kx 2 1 y, 3x 2 y 2l and C is the positively oriented boundary curve of a region D that has area 6.

33. If F is the vector field of Example 5, show that yC F dr −0 for every simple closed path that does not pass through or enclose the origin.

34. Complete the proof of the special case of Green’s Theorem by proving Equation 3.

35. Use Green’s Theorem to prove the change of variables formula for a double integral (Formula 15.9.9) for the case where f sx, yd −1:

y Ry dx dy −y Sy Z −sx, yd −su, vd Z du dv Here R is the region in the xy-plane that corresponds to the region S in the uv-plane under the transformation given by x −tsu, vd, y −hsu, vd.  [Hint: Note that the left side is AsRd and apply the first part of Equation 5. Convert the line integral over −R to a line integral over −S and apply Green’s Theorem in the uv-plane.] 26. Let D be a region bounded by a simple closed path C in the xy-plane. Use Green’s Theorem to prove that the coordi­nates of the centroid sx, yd of D are x −1 2A yC x 2 dy y −2 1 2A yC y 2 dx where A is the area of D. 27. Use Exercise 26 to find the centroid of a quarter-circular region of radius a. 28. Use Exercise 26 to find the centroid of the triangle with vertices s0, 0d, sa, 0d, and sa, bd, where a . 0 and b . 0. 29. A plane lamina with constant density sx, yd − occupies a region in the xy-plane bounded by a simple closed path C. Show that its moments of inertia about the axes are

Ix −2 | 3 yC y 3 dx Iy − | 3 yC x 3 dy

(See Section 15.4.) 30. Use Exercise 29 to find the moment of inertia of a circular disk of radius a with constant density about a diameter. (Compare with Example 15.4.4.) 31. Use the method of Example 5 to calculate yC F dr, where Fsx, yd −2xy i 1 sy 2 2 x 2d j sx 2 1 y 2d2

Curl and Divergence

In this section we define two operations that can be performed on vector fields and that play a basic role in the applications of vector calculus to fluid flow and electricity and magnetism. Each operation resembles differentiation, but one produces a vector field whereas the other produces a scalar field.

■ Curl If F −P i 1 Q j 1 R k is a vector field on R 3 and the partial derivatives of P, Q, and R all exist, then the curl of F is the vector field on R 3 defined by

1 curl F −S −R −y 2 −Q −zD i 1S −P −z 2 −R −xD j 1S −Q −x 2 −P −yD k

As an aid to our memory, let’s rewrite Equation 1 using operator notation. We introduce the vector differential operator = (“del”) as

= −i − | −x 1 j − | −y 1 k − −z 16.5

It has meaning when it operates on a scalar function to produce the gradient of f:

=f −i −f | −x 1 j −f | −y 1 k −f | −z −−f | −x i 1 −f | −y j 1 −f −z k

If we think of = as a vector with components −y−x, −y−y, and −y−z, we can also consider the formal cross product of = with the vector field F as follows:

= 3 F − i | j | k − −x − −y − −z P | Q | R −S −R −y 2 −Q −zD i 1S −P −z 2 −R −xD j 1S −Q −x 2 −P −yD k −curl F So the easiest way to remember Definition 1 is by means of the symbolic expression

2 curl F −= 3 F

EXAMPLE 1 If Fsx, y, zd −xz i 1 xyz j 2 y 2 k, find curl F. SOLUTION Using Equation 2, we have

curl F −= 3 F − i | j | k − −x − −y − −z xz | xyz | 2y 2 −F − −y s2y 2d 2 − −z sxyzdG i 2F − −x s2y 2d 2 − −z sxzdG j 1F − −x sxyzd 2 − −y sxzdG k −s22y 2 xyd i 2 s0 2 xd j 1 syz 2 0d k

−2ys2 1 xd i 1 x j 1 yz k  ■

Recall that the gradient of a function f of three variables is a vector field on R 3 and so we can compute its curl. The following theorem says that the curl of a gradient vector field is 0.

3 Theorem If f is a function of three variables that has continuous secondorder partial derivatives, then curls=f d −0 Most computer algebra systems have commands that compute the curl and divergence of vector fields. If you have access to a CAS, use these commands to check the answers to the examples and exercises in this section.

PROOF We have

curls=f d −= 3 s=f d − i | j | k − −x − −y − −z −f −x −f −y −f −z −S −2f −y −z 2 −2f −z −yD i 1S −2f −z −x 2 −2f −x −zD j 1S −2f −x −y 2 −2f −y −xD k −0 i 1 0 j 1 0 k −0

by Clairaut’s Theorem. ■

Since a conservative vector field is one for which F −=f, Theorem 3 can be re­phrased as follows: If F is conservative, then curl F −0.

This gives us a way of verifying that a vector field is not conservative.

EXAMPLE 2 Show that the vector field Fsx, y, zd −xz i 1 xyz j 2 y 2 k is not conservative.

SOLUTION In Example 1 we showed that

curl F −2ys2 1 xd i 1 x j 1 yz k

This shows that curl F ± 0 and so, by the remarks preceding this example, F is not conservative. ■

The converse of Theorem 3 is not true in general, but the following theorem says the converse is true if F is defined everywhere. (More generally it is true if the domain is simply-connected, that is, “has no hole.”) Theorem 4 is the three-dimensional version of Theorem 16.3.6. Its proof requires Stokes’ Theorem and is sketched at the end of Section 16.8.

4 Theorem If F is a vector field defined on all of R 3 whose component functions have continuous partial derivatives and curl F −0, then F is a conservative vector field.

EXAMPLE 3 (a) Show that Fsx, y, zd −y 2z3 i 1 2xyz3 j 1 3xy 2z2 k

is a conservative vector field. (b) Find a function f such that F −=f. Notice the similarity to what we know from Section 12.4: a 3 a −0 for every three-dimensional vector a.

Compare this with Exercise 16.3.35.

SOLUTION (a) We compute the curl of F:

curl F −= 3 F − i | j | k − −x − −y − −z y2z3 | 2xyz3 | 3xy2z2

−s6xyz2 2 6xyz2d i 2 s3y 2z2 2 3y 2z2d j 1 s2yz3 2 2yz3d k

−0

Since curl F −0 and the domain of F is R 3, F is a conservative vector field by Theorem 4. (b) The technique for finding f was given in Section 16.3. We have

5 fxsx, y, zd −y 2z3

6 fysx, y, zd −2xyz3

7 fzsx, y, zd −3xy 2z2

Integrating (5) with respect to x, we obtain

8 fsx, y, zd −xy 2z3 1 tsy, zd

Differentiating (8) with respect to y, we get fysx, y, zd −2xyz3 1 tysy, zd, so comparison with (6) gives tysy, zd −0. Thus tsy, zd −hszd and fzsx, y, zd −3xy 2z2 1 h9szd

Then (7) gives h9szd −0. Therefore

fsx, y, zd −xy 2z3 1 K ■

The reason for the name curl is that the curl vector is associated with rotations. One connection is explained in Exercise 39. Another occurs when F represents the velocity field in fluid flow (see Example 16.1.3). In Section 16.8 we show that particles near sx, y, zd in the fluid tend to rotate about the axis that points in the direction of curl Fsx, y, zd, following the right-hand rule, and the length of this curl vector is a measure of how quickly the particles move around the axis (see Figure 1). If curl F −0 at a point P, then the fluid is free from rotations at P and F is called irrota­tional at P. In this case, a tiny paddle wheel moves with the fluid but doesn’t rotate about its axis. If curl F ± 0, the paddle wheel rotates about its axis. As an illustration, each vector field F in Figure 2 represents the velocity field of a fluid. In Figure 2(a), curl F ± 0 at most points, including P1 and P2. A tiny paddle wheel placed at P1 would rotate counterclockwise about its axis (the fluid near P1 flows roughly in the same direction but with greater velocity on one side of the point than on the other), so the curl vector at P1 points in the direction of k. Similarly, a paddle wheel at P2 would rotate clockwise and the curl vector there points in the direction of 2k. In Figure 2(b), curl F −0 everywhere. A paddle wheel placed at P moves with the fluid but doesn’t rotate about its axis. (x, y, z) curl F(x, y, z)

FIGURE 1

y

P¡ P™

(a) F(x, y, z)=sin y i+cos x j curl F(x, y, z)=_(sin x+cos y) k P

(b) F(x, y, z)=2xy i+(≈+y) j curl F(x, y, z)=0 x y

x

FIGURE 2 Velocity fields in fluid flow. (Only the part of F in the xy-plane is shown; the vector field looks the same in all horizontal planes because F is independent of z and the z-component is 0.)

■ Divergence If F −P i 1 Q j 1 R k is a vector field on R 3 and −Py−x, −Qy−y, and −Ry−z exist, then the divergence of F is the function of three variables defined by

9 div F −−P | −x 1 −Q | −y 1 −R −z

(If F is a vector field on R2, then div F is a function of two variables defined similarly to the three-variable case.) Observe that curl F is a vector field but div F is a scalar field. In terms of the gradient operator = −s−y−xd i 1 s−y−yd j 1 s−y−zd k, the divergence of F can be written symbolically as the dot product of = and F:

10 div F −= F

EXAMPLE 4 If Fsx, y, zd −xz i 1 xyz j 2 y 2 k, find div F. SOLUTION By the definition of divergence (Equation 9 or 10), we have

div F −= F −− | −x sxzd 1 − | −y sxyzd 1 − −z s2y 2d −z 1 xz ■

If F is a vector field on R 3, then curl F is also a vector field on R 3. As such, we can compute its divergence. The next theorem shows that the result is 0.

11 Theorem If F −P i 1 Q j 1 R k is a vector field on R 3 and P, Q, and R have continuous second-order partial derivatives, then div curl F −0 In Section 16.8 we give a more detailed explanation of curl and its interpretation (as a consequence of Stokes' Theorem).

PROOF Using the definitions of divergence and curl, we have div curl F −= s= 3 Fd

−− −x S −R −y 2 −Q −zD 1 − −y S −P −z 2 −R −xD 1 − −z S −Q −x 2 −P −yD −−2R | −x −y 2 −2Q | −x −z 1 −2P | −y −z 2 −2R | −y −x 1 −2Q | −z −x 2 −2P −z −y

−0

because the terms cancel in pairs by Clairaut’s Theorem. ■

EXAMPLE 5 Show that the vector field Fsx, y, zd −xz i 1 xyz j 2 y 2 k can’t be written as the curl of another vector field, that is, F ± curl G for any vector field G. SOLUTION In Example 4 we showed that

div F −z 1 xz

and therefore div F ± 0. If it were true that F −curl G, then Theorem 11 would give

div F −div curl G −0

which contradicts div F ± 0. Therefore F is not the curl of another vector field. ■

Again, the reason for the name divergence can be understood in the context of fluid flow. If Fsx, y, zd is the velocity of a fluid (or gas), then div Fsx, y, zd represents the net rate of change (with respect to time) of the mass of fluid (or gas) flowing from the point sx, y, zd per unit volume. In other words, div Fsx, y, zd measures the tendency of the fluid to diverge from the point sx, y, zd. If div F −0, then F is said to be incompressible. As an illustration, each vector field F in Figure 3 represents the velocity field of a fluid. In Figure 3(a), div F ± 0 in general. For instance, at the point P1, div F is negative (the vectors that start near P1 are shorter than those that end near P1, so the net flow is inward there). At the point P2, div F is positive (the vectors that start near P2 are longer than those that end near P2, so the net flow is outward there). In Figure 3(b), div F −0 everywhere (the vectors that start and end near any point P are about the same length).

y

x P¡ P™

(a) F(x, y, z)=(1+≈) i+y j div F(x, y, z)=2x+1 y

x P

(b) F(x, y, z)=_x i+y j div F(x, y, z)=0 Note the analogy with the scalar triple product: a sa 3 bd −0.

The reason for this interpretation of div F will be explained at the end of Section 16.9 as a consequence of the Divergence Theorem.

FIGURE 3 Velocity fields in fluid flow. (Only the part of F in the xy-plane is shown; the vector field looks the same in all horizontal planes because F is independent of z and the z-component is 0.)

Another differential operator occurs when we compute the divergence of a gradient vector field =f. If f is a function of three variables, we have

divs=f d −= s=f d −−2f | −x 2 1 −2f | −y 2 1 −2f −z2

and this expression occurs so often that we abbreviate it as = 2 f. The operator

= 2 −= =

is called the Laplace operator because of its relation to Laplace’s equation

= 2 f −−2f | −x 2 1 −2f | −y 2 1 −2f −z2 −0

We can also apply the Laplace operator = 2 to a vector field

F −P i 1 Q j 1 R k

in terms of its components:

= 2F −= 2P i 1 = 2Q j 1 = 2R k

■ Vector Forms of Green’s Theorem The curl and divergence operators allow us to rewrite Green’s Theorem in versions that will be useful in our later work. We suppose that the plane region D, its boundary curve C, and the functions P and Q satisfy the hypotheses of Green’s Theorem. Then we consider the vector field F −P i 1 Q j. Its line integral is

yC F dr − yC P dx 1 Q dy

and, regarding F as a vector field on R3 with third component 0, we have

curl F − i | j | k − −x − −y − −z Psx, yd | Qsx, yd | 0 −S −Q −x 2 −P −yD k

Therefore scurl Fd k −S −Q −x 2 −P −yD k k −−Q −x 2 −P −y

and we can now rewrite the equation in Green’s Theorem in the vector form

12 yC F dr −yC F T ds −y Dy scurl Fd k dA

Equation 12 expresses the line integral of the tangential component of F along C as the double integral of the vertical component of curl F over the region D enclosed by C. We now derive a similar formula involving the normal component of F.

If C is given by the vector equation rstd −xstd i 1 ystd j a < t < b then the unit tangent vector (see Section 13.2) is

Tstd − x9std |r9std| i 1 y9std |r9std| j

You can verify that the outward unit normal vector to C is given by

nstd − y9std |r9std| i 2 x9std |r9std| j

(See Figure 4.) Then, from Equation 16.2.3, we have

yC F n ds −y | a sF ndstd|r9std| dt | b −y b a F Psxstd, ystdd y9std |r9std| 2 Qsxstd, ystdd x9std |r9std| G|r9std| dt −y b a Psxstd, ystdd y9std dt 2 Qsxstd, ystdd x9std dt

−yC P dy 2 Q dx −y Dy S −P −x 1 −Q −yD dA by Green’s Theorem. But the integrand in this double integral is just the divergence of F. So we have a second vector form of Green’s Theorem.

13 yC F n ds −y Dy div Fsx, yd dA This version says that the line integral of the normal component of F along C is equal to the double integral of the divergence of F over the region D enclosed by C. 0 y

x D C r(t) n(t) T(t)

FIGURE 4

16.5 Exercises

1–8 Find (a) the curl and (b) the divergence of the vector field. 1. Fsx, y, zd −xy 2z 2 i 1 x 2yz 2 j 1 x 2y 2z k 2. Fsx, y, zd −x 3yz 2 j 1 y 4z 3 k 3. Fsx, y, zd −xye z i 1 yze x k 4. Fsx, y, zd −sin yz i 1 sin zx j 1 sin xy k

5. Fsx, y, zd − sx 1 1 z i 1 sy 1 1 x j 1 sz 1 1 y k 6. Fsx, y, zd −lns2y 1 3zd i 1 lnsx 1 3zd j 1 lnsx 1 2yd k 7. Fsx, y, zd −ke x sin y, e y sin z , e z sin xl 8. Fsx, y, zd −karctansxyd, arctansyzd, arctanszxdl 9–12 The vector field F is shown in the xy-plane and looks the same in all other horizontal planes. (In other words, F is inde­pen­- d­ent of z and its z-component is 0.) (a) Is div F positive, negative, or zero at P? Explain. (b) Determine whether curl F −0. If not, in which direction does curl F point at P? 9. y

x 0 P 10. y

x 0 P

25. divsF 1 Gd −div F 1 div G

26. curlsF 1 Gd −curl F 1 curl G

27. divs f Fd −f div F 1 F =f

28. curls f Fd −f curl F 1 s=f d 3 F

29. divsF 3 Gd −G curl F 2 F curl G 30. divs=f 3 =td −0 31. curlscurl Fd −gradsdiv Fd 2 = 2 F

32–34 Let r −x i 1 y j 1 z k and r −| r|. 32. Verify each identity. (a) = r −3 (b) = srrd −4r (c) = 2r 3 −12r

33. Verify each identity. (a) =r −ryr (b) = 3 r −0 (c) =s1yrd −2ryr 3 (d) = ln r −ryr 2

34. If F −ryr p, find div F. Is there a value of p for which div F −0?

35. Use Green’s Theorem in the form of Equation 13 to prove Green’s first identity:

y Dy f =2t dA −yC f s=td n ds 2 y Dy =f =t dA where D and C satisfy the hypotheses of Green’s Theorem and the appropriate partial derivatives of f and t exist and are continuous. (The quantity =t n −Dn t occurs in the line integral; it is the directional derivative in the direction of the normal vector n and is called the normal derivative of t.) 36. Use Green’s first identity (Exercise 35) to prove Green’s second identity:

y Dy s f =2t 2 t=2f d dA − yC s f =t 2 t=f d n ds where D and C satisfy the hypotheses of Green’s Theorem and the appropriate partial derivatives of f and t exist and are continuous. 37. Recall from Section 14.3 that a function t is called harmonic on D if it satisfies Laplace’s equation, that is, =2t −0 on D. Use Green’s first identity (with the same hypotheses as in Exercise 35) to show that if t is harmonic on D, then yC Dn t ds −0. Here Dn t is the normal derivative of t defined in Exercise 35.

38. Use Green’s first identity to show that if f is harmonic on D, and if f sx, yd −0 on the boundary curve C, then yyD | =f | 2 dA −0. (Assume the same hypotheses as in Exercise 35.) 11. y

x 0 P 12. y

0 P

x

13. (a) Verify Formula 3 for f sx, y, zd −sin xyz. (b) Verify Formula 11 for Fsx, y, zd −xyz 2 i 1 x 2yz 3 j 1 y 2 k. 14. Let f be a scalar field and F a vector field. State whether each expression is meaningful. If not, explain why. If so, state whether it is a scalar field or a vector field. (a) curl f (b) grad f (c) div F (d) curlsgrad f d (e) grad F (f) gradsdiv Fd (g) divsgrad f d (h) gradsdiv f d (i) curlscurl Fd (j) divsdiv Fd (k) sgrad f d 3 sdiv Fd (l) divscurlsgrad f dd 15–20 Determine whether or not the vector field is conservative. If it is conservative, find a function f such that F −=f. 15. Fsx, y, zd −k2xy 3z 2, 3x 2y 2z 2, 2x 2y 3zl 16. Fsx, y, zd −kyz, xz 1 y, xy 2 xl 17. Fsx, y, zd −kln y, sxyyd 1 ln z, yyzl 18. Fsx, y, zd −yz sin xy i 1 xz sin xy j 2 cos xy k 19. Fsx, y, zd −yz 2e xz i 1 ze xz j 1 xyze xz k 20. Fsx, y, zd −e z cos x i 1 e y cos z j 1 se z sin x 2 e y sin zd k

21. Is there a vector field G on R 3 such that curl G −kx sin y, cos y, z 2 xyl? Explain. 22. Is there a vector field G on R 3 such that curl G −kx, y, zl? Explain. 23. Show that any vector field of the form Fsx, y, zd −f sxd i 1 tsyd j 1 hszd k where f, t, h are differentiable functions, is irrotational. 24. Show that any vector field of the form Fsx, y, zd −f sy, zd i 1 tsx, zd j 1 hsx, yd k is incompressible.

25–31 Prove the identity, assuming that the appropriate partial derivatives exist and are continuous. If f is a scalar field and F, G are vector fields, then f F, F G, and F 3 G are defined by s f Fdsx, y, zd −fsx, y, zd Fsx, y, zd sF Gdsx, y, zd −Fsx, y, zd Gsx, y, zd sF 3 Gdsx, y, zd −Fsx, y, zd 3 Gsx, y, zd
