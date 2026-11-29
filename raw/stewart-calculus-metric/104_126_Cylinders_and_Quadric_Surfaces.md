# 12.6 Cylinders and Quadric Surfaces

SECTION 12.6 Cylinders and Quadric Surfaces Cylinders and Quadric Surfaces We have already looked at two special types of surfaces: planes (in Section 12.5) and spheres (in Section 12.1). Here we investigate two other types of surfaces: cylinders and quadric surfaces. In order to sketch the graph of a surface, it is useful to determine the curves of intersection of the surface with planes parallel to the coordinate planes. These curves are called traces (or cross-sections) of the surface. ■ Cylinders A cylinder is a surface that consists of all lines (called rulings) that are parallel to a given line and pass through a given plane curve. EXAMPLE 1 Sketch the graph of the surface z −x 2. SOLUTION Notice that the equation of the graph, z −x 2, doesn’t involve y. This means that any vertical plane with equation y −k (parallel to the xz-plane) intersects the graph in a curve with equation z −x 2. So these vertical traces are parabolas. Figure 1 shows how the graph is formed by taking the parabola z −x 2 in the xz-plane and moving it in the direction of the y-axis. The graph is a surface, called a parabolic cylinder, made up of infinitely many shifted copies of the same parabola. Here the rulings of the cylinder are parallel to the y-axis. ■ In Example 1 the variable y is missing from the equation of the cylinder. This is typical of a surface whose rulings are parallel to one of the coordinate axes. If one of the variables x, y, or z is missing from the equation of a surface, then the surface is a cylinder. EXAMPLE 2 Identify and sketch the surfaces. (a) x 2 1 y 2 −1 (b) y 2 1 z 2 −1 SOLUTION (a) Since z is missing and the equations x 2 1 y 2 −1, z −k represent a circle with radius 1 in the plane z −k, the surface x 2 1 y 2 −1 is a circular cylinder whose axis is 12.6 y z FIGURE 1 The surface z −x 2 is a parabolic cylinder.

2. If the clipped line segment is projected onto the screen window, identify the resulting line segment. 3. Use parametric equations to plot the edges of the screen window, the clipped line segment, and its projection onto the screen window. Then add sight lines connecting the viewpoint to each end of the clipped segments to verify that the projection is correct. 4. A rectangle with vertices s621, 2147, 206d, s563, 31, 242d, s657, 2111, 86d, and s599, 67, 122d is added to the scene. The line L intersects this rectangle. To make the rectangle appear opaque, a programmer can use hidden line rendering, which removes portions of objects that are behind other objects. Identify the portion of L that should be removed. ;

# CHAPTER 12    Vectors and the Geometry of Space

the z-axis. (See Figure 2. We first encountered this surface in Example 12.1.2.) Here the rulings are vertical lines. (b) In this case x is missing and the surface is a circular cylinder whose axis is the x-axis. (See Figure 3.) It is obtained by taking the circle y 2 1 z2 −1, x −0 in the yz-plane and moving it parallel to the x-axis. y z FIGURE 2 x 2 1 y 2 −1 z y FIGURE 3 y 2 1 z2 −1  ■ NOTE When you are dealing with surfaces, it is important to recognize that an equation like x 2 1 y 2 −1 represents a cylinder and not a circle. The trace of the cylinder x 2 1 y 2 −1 in the xy-plane is the circle with equations x 2 1 y 2 −1, z −0. ■ Quadric Surfaces A quadric surface is the graph of a second-degree equation in three variables x, y, and z. The most general such equation is Ax 2 1 By 2 1 Cz2 1 Dxy 1 Eyz 1 Fxz 1 Gx 1 Hy 1 Iz 1 J −0 where A, B, C, . . . , J are constants, but by translation and rotation it can be brought into one of the two standard forms Ax 2 1 By 2 1 Cz2 1 J −0 or Ax 2 1 By 2 1 Iz −0 Quadric surfaces are the counterparts in three dimensions of the conic sections in the plane. (See Section 10.5 for a review of conic sections.) EXAMPLE 3 Use traces to sketch the quadric surface with equation x 2 1 y 2 9 1 z2 4 −1 SOLUTION By substituting z −0, we find that the trace in the xy-plane is x 2 1 y 2y9 −1, which we recognize as an equation of an ellipse. In general, the horizontal trace in the plane z −k is x 2 1 y 2 9 −1 2 k 2 4 z −k which is an ellipse, provided that k 2 , 4, that is, 22 , k , 2. (If |k| −2 , the trace consists of a single point, and the trace is empty for |k| . 2 .)

SECTION 12.6 Cylinders and Quadric Surfaces Similarly, vertical traces parallel to the yz- and xz-planes are also ellipses: y 2 9 1 z2 4 −1 2 k 2 x −k sif 21 , k , 1d x 2 1 z2 4 −1 2 k 2 y −k sif 23 , k , 3d Figure 4 shows how drawing some traces indicates the shape of the surface. It’s called an ellipsoid because all of its traces are ellipses. Notice that it is symmetric with respect to each coordinate plane; this is because its equation involves only even powers of x, y, and z. ■ EXAMPLE 4 Use traces to sketch the surface z −4x 2 1 y 2. SOLUTION If we put x −0, we get z −y 2, so the yz-plane intersects the surface in a parabola. If we put x −k (a constant), we get z −y 2 1 4k 2. This means that if we slice the graph with any plane parallel to the yz-plane, we obtain a parabola that opens upward. Similarly, if y −k, the trace is z −4x 2 1 k 2, which is again a parabola that opens upward. If we put z −k, we get the horizontal traces 4x 2 1 y 2 −k, which we recognize as a family of ellipses sk . 0d . Knowing the shapes of the traces, we can sketch the graph in Figure 5. Because of the elliptical and parabolic traces, the quadric surface z −4x 2 1 y 2 is called an elliptic paraboloid. ■ EXAMPLE 5 Sketch the surface z −y 2 2 x 2. SOLUTION The traces in the vertical planes x −k are the parabolas z −y 2 2 k 2, which open upward. The traces in y −k are the parabolas z −2x 2 1 k 2, which open downward. The horizontal traces are y 2 2 x 2 −k, a family of hyperbolas. We draw the families of traces in Figure 6, and we show how the traces appear when placed in their correct planes in Figure 7. Traces in x=k are z=¥-k@. Traces in z=k are ¥-≈=k. _1 _1 Traces in x=k y z _1 Traces in y=k are z=_≈+k@. Traces in y=k y z _1 Traces in z=k y z _1 z y y z y z FIGURE 5 The surface z −4x 2 1 y 2 is an elliptic paraboloid. Horizontal traces are ellipses; vertical traces are parabolas. FIGURE 6 Vertical traces are parabolas; horizontal traces are hyperbolas. All traces are labeled with the value of k. FIGURE 7 Traces moved to their correct planes FIGURE 4 The ellipsoid x 2 1 y 2 9 1 z 2 4 −1 (0, 3, 0) (0, 0, 2) (1, 0, 0) y z

# CHAPTER 12    Vectors and the Geometry of Space

In Figure 8 we fit together the traces from Figure 7 to form the surface z −y 2 2 x 2, a hyperbolic paraboloid. Notice that the shape of the surface near the origin resembles that of a saddle. This surface will be investigated further in Section 14.7 when we discuss saddle points. z z y y  ■ EXAMPLE 6 Sketch the surface x 2 4 1 y 2 2 z 2 4 −1. SOLUTION The trace in any horizontal plane z −k is the ellipse x 2 4 1 y 2 −1 1 k 2 z −k but the traces in the xz- and yz-planes are the hyperbolas x 2 4 2 z2 4 −1 y −0 and y2 2 z2 4 −1 x −0 This surface is called a hyperboloid of one sheet and is sketched in Figure 9.

(0, 1, 0) (2, 0, 0) y z  ■ The idea of using traces to draw a surface is employed in three-dimensional graphing software. In most such software, traces in the vertical planes x −k and y −k are drawn for equally spaced values of k . Table 1 shows computer-drawn graphs of the six basic types of quadric surfaces in standard form. All surfaces are symmetric with respect to the z-axis. If a quadric surface is symmetric about a different axis, its equation changes accordingly. FIGURE 8 Two views of the surface z −y 2 2 x 2, a hyperbolic paraboloid FIGURE 9 The surface x 2 4 1 y2 2 z2 4 −1, a hyperboloid of one sheet

SECTION 12.6 Cylinders and Quadric Surfaces EXAMPLE 7 Identify and sketch the surface 4x 2 2 y 2 1 2z2 1 4 −0. SOLUTION Dividing by 24, we first put the equation in standard form: 2x 2 1 y 2 4 2 z2 2 −1 Table 1 Graphs of Quadric Surfaces Surface Equation Surface Equation Ellipsoid z y x 2 a 2 1 y 2 b 2 1 z 2 c 2 −1 All traces are ellipses. If a −b −c, the ellipsoid is a sphere. Cone z y z 2 c 2 −x 2 a 2 1 y 2 b 2 Horizontal traces are ellipses. Vertical traces in the planes x −k and y −k are hyperbolas if k ± 0 but are pairs of lines if k −0. Elliptic Paraboloid z y z c −x 2 a 2 1 y 2 b 2 Horizontal traces are ellipses. Vertical traces are parabolas. The variable raised to the first power indicates the axis of the paraboloid. Hyperboloid of One Sheet z y x 2 a 2 1 y 2 b 2 2 z 2 c 2 −1 Horizontal traces are ellipses. Vertical traces are hyperbolas. The axis of symmetry corresponds to the variable whose coefficient is negative. Hyperbolic Paraboloid z y z c −x 2 a 2 2 y 2 b 2 Horizontal traces are hyperbolas. Vertical traces are parabolas. The case where c , 0 is illustrated. Hyperboloid of Two Sheets z y 2 x 2 a 2 2 y 2 b 2 1 z 2 c 2 −1 Horizontal traces in z −k are ellipses if k . c or k , 2c. Vertical traces are hyperbolas. The two minus signs indicate two sheets.

# CHAPTER 12    Vectors and the Geometry of Space

Comparing this equation with Table 1, we see that it represents a hyperboloid of two sheets, the only difference being that in this case the axis of the hyperboloid is the y-axis. The traces in the xy- and yz-planes are the hyperbolas 2x 2 1 y 2 4 −1 z −0 and y 2 4 2 z2 2 −1 x −0 The surface has no trace in the xz-plane, but traces in the vertical planes y −k for |k| . 2 are the ellipses x 2 1 z2 2 −k 2 4 2 1 y −k which can be written as x 2 k 2 4 2 1 z 2 2S k 2 4 2 1D −1 y −k These traces are used to make the sketch in Figure 10. ■ EXAMPLE 8 Classify the quadric surface x 2 1 2z2 2 6x 2 y 1 10 −0. SOLUTION By completing the square we rewrite the equation as y 2 1 −sx 2 3d2 1 2z2 Comparing this equation with Table 1, we see that it represents an elliptic paraboloid. Here, however, the axis of the paraboloid is parallel to the y-axis, and it has been shifted so that its vertex is the point s3, 1, 0d. The traces in the plane y −k sk . 1d are the ellipses sx 2 3d2 1 2z2 −k 2 1 y −k The trace in the xy-plane is the parabola with equation y −1 1 sx 2 3d2, z −0. The paraboloid is sketched in Figure 11. ■ ■ Applications of Quadric Surfaces Examples of quadric surfaces can be found in the world around us. In fact, the world itself is a good example. Although the earth is commonly modeled as a sphere, a more accurate model is an ellipsoid because the earth’s rotation has caused a flattening at the poles. (See Exercise 51.) Circular paraboloids, obtained by rotating a parabola about its axis, are used to collect and reflect light, sound, and radio and television signals [see Figure 12(a)]. In a radio telescope, for instance, signals from distant stars that strike the bowl are all reflected to the receiver at the focus and are therefore amplified. (The idea is explained in Problem 22 in the Problems Plus following Chapter 3.) The same principle applies to microphones and satellite dishes in the shape of paraboloids. Cooling towers for nuclear reactors are usually designed in the shape of hyperboloids of one sheet [Figure 12(b)] for reasons of structural stability. Pairs of hyperboloids are z (0, 2, 0) (0, _2, 0) y FIGURE 10 The surface 4x 2 2 y 2 1 2z2 1 4 −0, a hyperboloid of two sheets (3, 1, 0) y z FIGURE 11 x 2 1 2z2 2 6x 2 y 1 10 −0, a paraboloid

SECTION 12.6 Cylinders and Quadric Surfaces used to transmit rotational motion between skew axes. [See Figure 12(c); the cogs of the gears are the generating lines of the hyperboloids. See Exercise 53.] FIGURE 12 Applications of quadric surfaces Petr Student / Shutterstock.com (a) A satellite dish reflects signals to

the focus of a paraboloid. (c) Gears in the shape of hyperboloids mesh

and rotate along skew axes. (b) Nuclear reactors have cooling towers in

the shape of hyperboloids. 12.6 Exercises 1. (a) What does the equation y −x 2 represent as a curve in R2 ?

(b) What does it represent as a surface in R3?

(c) What does the equation z −y 2 represent? 2. (a) Sketch the graph of y −e x as a curve in R2.

(b) Sketch the graph of y −e x as a surface in R3.

(c) Describe and sketch the surface z −e y. 3–8 Describe and sketch the surface. 3. x 2 1 z 2 −4 4. y 2 1 9z 2 −9 5. x 2 1 y 1 1 −0 6. z −2sx 7. xy −1 8. z −sin y 9–10 Write an equation whose graph could be the surface shown. 9. z y 10. z y 11. (a) Find and identify the traces of the quadric surface x 2 1 y2 2 z2 −1 and explain why the graph looks like the graph of the hyperboloid of one sheet in Table 1.

(b) If we change the equation in part (a) to x 2 2 y2 1 z2 −1, how is the graph affected?

(c) What if we change the equation in part (a) to x 2 1 y2 1 2y 2 z2 −0? 12. (a) Find and identify the traces of the quadric surface 2x 2 2 y2 1 z2 −1 and explain why the graph looks like the graph of the hyperboloid of two sheets in Table 1.

(b) If the equation in part (a) is changed to x 2 2 y2 2 z2 −1, what happens to the graph? Sketch the new graph. 13–22 Use traces to sketch and identify the surface. 13. x −y 2 1 4z2 14. 4x 2 1 9y 2 1 9z 2 −36 15. x 2 −4y 2 1 z 2 16. z 2 2 4x 2 2 y 2 −4 17. 9y 2 1 4z 2 −x 2 1 36 18. 3x 2 1 y 1 3z 2 −0 19. x 2 9 1 y 2 25 1 z 2 4 −1 20. 3x 2 2 y 2 1 3z 2 −0 21. y −z2 2 x 2 22. x −y 2 2 z2

# CHAPTER 12    Vectors and the Geometry of Space

23–30 Match the equation with its graph (labeled I–VIII). Give reasons for your choice. 23. x 2 1 4y 2 1 9z2 −1 24. 9x 2 1 4y 2 1 z2 −1 25. x 2 2 y 2 1 z2 −1 26. 2x 2 1 y 2 2 z2 −1 27. y −2x 2 1 z2 28. y 2 −x 2 1 2z2 29. x 2 1 2z2 −1 30. y −x 2 2 z2 z y z z y z y z y z y z y y z 31–32 Sketch and identify a quadric surface that could have the traces shown. 31. Traces in x −k Traces in y −k z k=_2 k=_1 k=1 k=0 k=2 k=1 k=0 z y 32. Traces in x −k Traces in z −k y k=1 z y k=0 k=0 k=0 k=1 k=2 k=2 k=2 33–40 Reduce the equation to one of the standard forms, classify the surface, and sketch it. 33. y 2 −x 2 1 1 9z 2 34. 4x 2 2 y 1 2z 2 −0 35. x 2 1 2y 2 2z2 −0 36. y 2 −x 2 1 4z 2 1 4 37. x 2 1 y 2 2 2x 2 6y 2 z 1 10 −0 38. x 2 2 y 2 2 z 2 2 4x 2 2z 1 3 −0 39. x 2 2 y 2 1 z 2 2 4x 2 2z −0 40. 4x 2 1 y 2 1 z 2 2 24x 2 8y 1 4z 1 55 −0 41–44 Graph the surface. Experiment with viewpoints and with domains for the variables until you get a good view of the surface. 41. 24x 2 2 y 2 1 z2 −1 42. x 2 2 y 2 2 z −0 43. 24x 2 2 y 2 1 z2 −0 44. x 2 2 6x 1 4y 2 2 z −0 45. Sketch the region bounded by the surfaces z −sx 2 1 y 2 and x 2 1 y 2 −1 for 1 < z < 2. 46. Sketch the region bounded by the paraboloids z −x 2 1 y 2 and z −2 2 x 2 2 y 2. 47. Find an equation for the surface obtained by rotating the curve y −sx about the x-axis. 48. Find an equation for the surface obtained by rotating the line z −2y about the z-axis. 49. Find an equation for the surface consisting of all points that are equidistant from the point s21, 0, 0d and the plane x −1. Identify the surface. 50. Find an equation for the surface consisting of all points P for which the distance from P to the x-axis is twice the distance from P to the yz-plane. Identify the surface. ;

# CHAPTER 12    Review

51. Traditionally, the earth’s surface has been modeled as a sphere, but the World Geodetic System of 1984 (WGS-84) uses an ellipsoid as a more accurate model. It places the center of the earth at the origin and the north pole on the positive z-axis. The distance from the center to the poles is 6356.523 km and the distance to a point on the equator is 6378.137 km.

(a) Find an equation of the earth’s surface as used by WGS-84.

(b) Curves of equal latitude are traces in the planes z −k. What is the shape of these curves?

(c) Meridians (curves of equal longitude) are traces in planes of the form y −mx. What is the shape of these meridians? 52. A cooling tower for a nuclear reactor is to be constructed in the shape of a hyperboloid of one sheet [see Figure 12(b)]. The diameter at the base is 280 m and the minimum diameter, 500 m above the base, is 200 m. Find an equation for the tower. 53. Show that if the point sa, b, cd lies on the hyperbolic paraboloid z −y 2 2 x 2, then the lines with parametric equations x −a 1 t, y −b 1 t, z −c 1 2sb 2 adt and x −a 1 t, y −b 2 t, z −c 2 2sb 1 adt both lie entirely on this paraboloid. (This shows that the hyperbolic paraboloid is what is called a ruled surface; that is, it can be generated by the motion of a straight line. In fact, this exercise shows that through each point on the hyperbolic paraboloid there are two generating lines. The only other quadric surfaces that are ruled surfaces are cylinders, cones, and hyperbo­ loids of one sheet.) 54. Show that the curve of intersection of the surfaces x 2 1 2y 2 2 z2 1 3x −1 and 2x 2 1 4y 2 2 2z2 2 5y −0 lies in a plane. 55. Graph the surfaces z −x 2 1 y 2 and z −1 2 y 2 on a common screen using the domain | x| < 1.2, | y| < 1.2 and observe the curve of intersection of these surfaces. Show that the projection of this curve onto the xy-plane is an ellipse. ; REVIEW CONCEPT CHECK 1. What is the difference between a vector and a scalar? 2. How do you add two vectors geometrically? How do you add them algebraically? 3. If a is a vector and c is a scalar, how is ca related to a geo­metrically? How do you find ca algebraically? 4. How do you find the vector from one point to another? 5. How do you find the dot product a b of two vectors if you know their lengths and the angle between them? What if you know their components? 6. How are dot products useful? 7. Write expressions for the scalar and vector projections of b onto a. Illustrate with diagrams. 8. How do you find the cross product a 3 b of two vectors if you know their lengths and the angle between them? What if you know their components? 9. How are cross products useful? 10. (a) How do you find the area of the parallelogram deter­ mined by a and b?

(b) How do you find the volume of the parallelepiped determined by a, b, and c? 11. How do you find a vector perpendicular to a plane? 12. How do you find the angle between two intersecting planes? 13. Write a vector equation, parametric equations, and sym­metric equations for a line. 14. Write a vector equation and a scalar equation for a plane. 15. (a) How do you tell if two vectors are parallel?

(b) How do you tell if two vectors are perpendicular?

(c) How do you tell if two planes are parallel? 16. (a) Describe a method for determining whether three points P, Q, and R lie on the same line.

(b) Describe a method for determining whether four points P, Q, R, and S lie in the same plane. 17. (a) How do you find the distance from a point to a line?

(b) How do you find the distance from a point to a plane?

(c) How do you find the distance between two lines? 18. What are the traces of a surface? How do you find them? 19. Write equations in standard form of the six types of quadric surfaces. Answers to the Concept Check are available at StewartCalculus.com.

# CHAPTER 12    Vectors and the Geometry of Space

1. (a) Find an equation of the sphere that passes through the point s6, 22, 3d and has center s21, 2, 1d.

(b) Find the curve in which this sphere intersects the yz-plane.

(c) Find the center and radius of the sphere x 2 1 y2 1 z2 2 8x 1 2y 1 6z 1 1 −0 2. Copy the vectors in the figure and use them to draw each of the following vectors.

(a) a 1 b (b) a 2 b

(c) 21 2 a (d) 2a 1 b a b 3. If u and v are the vectors shown in the figure, find u v and | u 3 v|. Is u 3 v directed into the page or out of it? 45° |v|=3 |u|=2 4. Calculate the given quantity if a −i 1 j 2 2k b −3i 2 2j 1 k c −j 2 5k

(a) 2a 1 3b (b) |b|

(c) a b (d) a 3 b EXERCISES Determine whether the statement is true or false. If it is true, explain why. If it is false, explain why or give an example that disproves the statement. 1. If u −ku1, u2 l and v −kv1, v2 l , then u v −ku1v1, u2v2 l. 2. For any vectors u and v in V3 , | u 1 v| −| u| 1 | v|. 3. For any vectors u and v in V3 , | u v| −| u|| v|. 4. For any vectors u and v in V3 , | u 3 v| −| u|| v|. 5. For any vectors u and v in V3 , u v −v u. 6. For any vectors u and v in V3 , u 3 v −v 3 u. 7. For any vectors u and v in V3 , | u 3 v| −| v 3 u|. 8. For any vectors u and v in V3 and any scalar k , ksu vd −skud v 9. For any vectors u and v in V3 and any scalar k , ksu 3 vd −skud 3 v 10. For any vectors u, v, and w in V3 , su 1 vd 3 w −u 3 w 1 v 3 w 11. For any vectors u, v, and w in V3, u sv 3 wd −su 3 vd w 12. For any vectors u, v, and w in V3, u 3 sv 3 wd −su 3 vd 3 w 13. For any vectors u and v in V3, su 3 vd u −0. 14. For any vectors u and v in V3, su 1 vd 3 v −u 3 v. 15. The vector k3, 21, 2 l is parallel to the plane 6x 2 2y 1 4z −1 16. A linear equation Ax 1 By 1 Cz 1 D −0 represents a line in space. 17. The set of points 5sx, y, zd | x 2 1 y 2 −16 is a circle. 18. In R3 the graph of y −x 2 is a paraboloid. 19. If u v −0, then u −0 or v −0. 20. If u 3 v −0, then u −0 or v −0. 21. If u v −0 and u 3 v −0, then u −0 or v −0. 22. If u and v are in V3, then | u v| < | u| | v|. TRUE-FALSE QUIZ

15–17 Find parametric equations for the line. 15. The line through s4, 21, 2d and s1, 1, 5d 16. The line through s1, 0, 21d and parallel to the line 3sx 2 4d −1 2y −z 1 2 17. The line through s22, 2, 4d and perpendicular to the plane 2x 2 y 1 5z −12 18–20 Find an equation of the plane. 18. The plane through s2, 1, 0d and parallel to x 1 4y 2 3z −1 19. The plane through s3, 21, 1d, s4, 0, 2d, and s6, 3, 1d 20. The plane through s1, 2, 22d that contains the line x −2t, y −3 2 t, z −1 1 3t 21. Find the point in which the line with parametric equations x −2 2 t, y −1 1 3t, z −4t intersects the plane 2x 2 y 1 z −2. 22. Find the distance from the origin to the line x −1 1 t, y −2 2 t, z −21 1 2t. 23. Determine whether the lines given by the symmetric equations x 2 1 −y 2 2 −z 2 3

and x 1 1 −y 2 3 −z 1 5

are parallel, skew, or intersecting. 24. (a) Show that the planes x 1 y 2 z −1 and 2x 2 3y 1 4z −5 are neither parallel nor perpendicular.

(b) Find, correct to the nearest degree, the angle between these planes. 25. Find an equation of the plane through the line of intersection of the planes x 2 z −1 and y 1 2z −3 and perpendicular to the plane x 1 y 2 2z −1. 26. (a) Find an equation of the plane that passes through the points As2, 1, 1d, Bs21, 21, 10d, and Cs1, 3, 24d.

(b) Find symmetric equations for the line through B that is perpendicular to the plane in part (a).

(c) A second plane passes through s2, 0, 4d and has normal vector k2, 24, 23 l. Show that the acute angle between the planes is approximately 43°.

(d) Find parametric equations for the line of intersection of the two planes. 27. Find the distance between the planes 3x 1 y 2 4z −2 and 3x 1 y 2 4z −24.

(e) |b 3 c| (f ) a sb 3 cd

(g) c 3 c (h) a 3 sb 3 cd

( i ) compa b ( j) proja b

(k) The angle between a and b (correct to the nearest degree) 5. Find the values of x such that the vectors k3, 2, x l and k2x, 4, x l are orthogonal. 6. Find two unit vectors that are orthogonal to both j 1 2k and i 2 2j 1 3k. 7. Suppose that u sv 3 wd −2. Find the value of each of the following.

(a) su 3 vd w (b) u sw 3 vd

(c) v su 3 wd (d) su 3 vd v 8. Show that if a, b, and c are in V3, then sa 3 bd fsb 3 cd 3 sc 3 adg −fa sb 3 cdg 2 9. Find the acute angle between two diagonals of a cube. 10. Given the points As1, 0, 1d, Bs2, 3, 0d, Cs21, 1, 4d, and Ds0, 3, 2d, find the volume of the parallelepiped with adjacent edges AB, AC, and AD. 11. (a) Find a vector perpendicular to the plane through the points As1, 0, 0d, Bs2, 0, 21d, and Cs1, 4, 3d.

(b) Find the area of triangle ABC. 12. A constant force F −3i 1 5j 1 10k moves an object along the line segment from s1, 0, 2d to s5, 3, 8d. Find the work done if the distance is measured in meters and the force in newtons. 13. A boat is pulled onto shore using two ropes, as shown in the diagram. If a force of 255 N is needed, find the magnitude of the force in each rope. 20° 30° 255 N 14. Find the magnitude of the torque about P if a 50-N force is applied as shown. P 40 cm 50 N 30°

# CHAPTER 12    Review

# CHAPTER 12    Vectors and the Geometry of Space

28–36 Identify and sketch the graph of each surface. 28. x −3 29. x −z 30. y −z2 31. x 2 −y 2 1 4z2 32. 4x 2 y 1 2z −4 33. 24x 2 1 y 2 2 4z2 −4 34. y 2 1 z2 −1 1 x 2 35. 4x 2 1 4y 2 2 8y 1 z2 −0 36. x −y2 1 z2 2 2y 2 4z 1 5 37. An ellipsoid is created by rotating the ellipse 4x 2 1 y 2 −16 about the x-axis. Find an equation of the ellipsoid. 38. A surface consists of all points P such that the distance from P to the plane y −1 is twice the distance from P to the point s0, 21, 0d. Find an equation for this surface and identify it.

1. Each edge of a cubical box has length 1 m. The box contains nine spherical balls with the same radius r. The center of one ball is at the center of the cube and it touches the other eight balls. Each of the other eight balls touches three sides of the box. Thus the balls are tightly packed in the box (see the figure). Find r. (If you have trouble with this problem, read about the problem-solving strategy entitled Use Analogy in Principles of Problem Solving following Chapter 1.) 2. Let B be a solid box with length L , width W, and height H. Let S be the set of all points that are a distance at most 1 from some point of B. Express the volume of S in terms of L, W, and H. 3. Let L be the line of intersection of the planes cx 1 y 1 z −c and x 2 cy 1 cz −21, where c is a real number.

(a) Find symmetric equations for L.

(b) As the number c varies, the line L sweeps out a surface S. Find an equation for the curve of intersection of S with the horizontal plane z −t (the trace of S in the plane z −t).

(c) Find the volume of the solid bounded by S and the planes z −0 and z −1. 4. A plane is capable of flying at a speed of 180 kmyh in still air. The pilot takes off from an airfield and heads due north according to the plane’s compass. After 30 minutes of flight time, the pilot notices that, due to the wind, the plane has actually traveled 80 km in the direction N 5° E.

(a) What is the wind velocity?

(b) In what direction should the pilot have headed to reach the intended destination? 5. Suppose v1 and v2 are vectors with | v1| −2, | v2| −3, and v1 v2 −5. Let v3 −projv1 v2,

v4 −projv2 v3, v5 −projv3 v4, and so on. Compute ` n−1| vn|. 6. Find an equation of the largest sphere that passes through the point s21, 1, 4d and is such that each of the points sx, y, zd inside the sphere satisfies the condition x 2 1 y 2 1 z 2 , 136 1 2sx 1 2y 1 3zd 7. Suppose a block of mass m is placed on an inclined plane, as shown in the figure. The block’s descent down the plane is slowed by friction; if is not too large, friction will prevent the block from moving at all. The forces acting on the block are the weight W, where | W| −mt (t is the acceleration due to gravity); the normal force N (the normal component of the reac­tionary force of the plane on the block), where | N| −n; and the force F due to friction, which acts parallel to the inclined plane, opposing the direction of motion. If the block is at rest and is increased, | F| must also increase until ultimately | F| reaches its maximum, beyond which the block begins to slide. At this angle s , it has been observed that | F| is proportional to n. Thus, when | F| is maximal, we can say that | F| −sn , where s is called the coefficient of static friction and depends on the materials that are in contact.

(a) Observe that N 1 F 1 W −0 and deduce that s −tan s .

(b) Suppose that, for . s , an additional outside force H is applied to the block, horizon­ tally from the left, and let | H| −h. If h is small, the block may still slide down the plane; if h is large enough, the block will move up the plane. Let hmin be the smallest value of h that allows the block to remain motionless (so that | F| is maximal).

By choosing the coordinate axes so that F lies along the x-axis, resolve each force into components parallel and perpendicular to the inclined plane and show that hmin sin 1 mt cos −n and hmin cos 1 sn −mt sin

(c) Show that hmin −mt tans 2sd

Does this equation seem reasonable? Does it make sense for −s? Does it make sense as l 90° ? Explain. 1 m 1 m 1 m FIGURE FOR PROBLEM 1 N F W ¨ FIGURE FOR PROBLEM 7 Problems Plus

(d) Let hmax be the largest value of h that allows the block to remain motionless. (In which direction is F heading?) Show that hmax −mt tans 1sd

Does this equation seem reasonable? Explain. 8. A solid has the following properties. When illuminated by rays parallel to the z-axis, its shadow is a circular disk. If the rays are parallel to the y-axis, its shadow is a square. If the rays are parallel to the x-axis, its shadow is an isosceles triangle. (In Exercise 12.1.52 you were asked to describe and sketch an example of such a solid, but there are many such solids.) Assume that the projection onto the xz-plane is a square whose sides have length 1.

(a) What is the volume of the largest such solid?

(b) Is there a smallest volume?
