# 10.4 Calculus in Polar Coordinates

67. Investigate the family of curves with polar equations r −1 1 c cos , where c is a real number. How does the shape change as c changes? 68. Investigate the family of polar curves r −1 1 cosn , where ;

; n is a positive integer. How does the shape change as n increases? What happens as n becomes large? Explain the shape for large n by considering the graph of r as a function of in Cartesian coordinates.

In this project you will discover the interesting and beautiful shapes that members of families of polar curves can take. You will also see how the shape of the curve changes when you vary the constants.

1. (a) Investigate the family of curves defined by the polar equations r −sin n , where n is a positive integer. How is the number of loops related to n? (b) What happens if the equation in part (a) is replaced by r −| sin n |? 2. A family of curves is given by the equations r −1 1 c sin n , where c is a real number and n is a positive integer. How does the graph change as n increases? How does it change as c changes? Illustrate by graphing enough members of the family to support your conclusions.

3. A family of curves has polar equations

r −1 2 a cos 1 1 a cos

Investigate how the graph changes as the number a changes. In particular, you should identify the transitional values of a for which the basic shape of the curve changes.

4. The astronomer Giovanni Cassini (1625 –1712) studied the family of curves with polar equations r 4 2 2c2r 2 cos 2 1 c 4 2 a 4 −0  where a and c are positive real numbers. These curves are called the ovals of Cassini even though they are oval shaped only for certain values of a and c. (Cassini thought that these curves might represent planetary orbits better than Kepler’s ellipses.) Investigate the variety of shapes that these curves may have. In particular, how are a and c related to each other when the curve splits into two parts? DISCOVERY PROJECT ; FAMILIES OF POLAR CURVES

Calculus in Polar Coordinates

In this section we apply the methods of calculus to find areas, arc lengths, and tangents involving polar curves.

■ Area To develop the formula for the area of a region whose boundary is given by a polar equation, we need to use the formula for the area of a sector of a circle:

1 | A −1 | 2r 2

where, as in Figure 1, r is the radius and is the radian measure of the central angle. Formula 1 follows from the fact that the area of a sector is proportional to its central angle: A −s y2dr 2 −1 2r 2 . (See also Exercise 7.3.41.) 10.4

¨ r

FIGURE 1

Let 5 be the region, illustrated in Figure 2, bounded by the polar curve r −fs d and by the rays −a and −b, where f is a positive continuous function and where 0 , b 2 a < 2. We divide the interval fa, bg into subintervals with endpoints 0, 1, 2, . . . , n and equal width D . The rays − i then divide 5 into n smaller regions with central angle D − i 2 i21. If we choose i* in the ith subinterval f i21, ig, then the area DAi of the ith region is approximated by the area of the sector of a circle with central angle D and radius fs i*d. (See Figure 3.) Thus from Formula 1 we have DAi < 1 2f fs i*dg2 D and so an approximation to the total area A of 5 is

2 A < o n

i−1 1 2f fs i*dg2 D

It appears from Figure 3 that the approximation in (2) improves as n l `. But the sums in (2) are Riemann sums for the function ts d −1 2f fs dg2, so

lim n l ` o n

i−1 1 2f fs i*dg2 D −y a 1 | b | 2f fs dg2 d

It therefore appears plausible (and can in fact be proved) that the formula for the area A of the polar region 5 is

3 A −y a 1 | b | 2f fs dg2 d

Formula 3 is often written as

4 A −y b a 1 2r 2 d

with the understanding that r −fs d. Note the similarity between Formulas 1 and 4. When we apply Formula 3 or 4, it is helpful to think of the area as being swept out by a rotating ray through O that starts with angle a and ends with angle b.

EXAMPLE 1 Find the area enclosed by one loop of the four-leaved rose r −cos 2 . SOLUTION The curve r −cos 2 was sketched in Example 10.3.8. Notice from Figure 4 that the region enclosed by the right loop is swept out by a ray that rotates from −2y4 to −y4. Therefore Formula 4 gives

A −y 2y4 1 | y4 | 2r 2 d −1 | 2 y | y4 2y4 cos2 2 d

Because the region is symmetric about the polar axis −0, we can write

A −2 ? 1 2 y y4 0 cos2 2 d

−y y4 0 1 2s1 1 cos 4 d d fbecause cos2u −1 2s1 1 cos 2udg

−1 2f 1 1 | 4 sin 4 g0 | y4 − 8 ■ O ¨=b b ¨=a r=f(¨)

a

FIGURE 2

O ¨=b

¨=a ¨=¨i-1 ¨=¨i

Î¨ f(¨i*)

FIGURE 3

r=cos 2¨ ¨=π 4

¨=_π 4

FIGURE 4

EXAMPLE 2 Find the area of the region that lies inside the circle r −3 sin and outside the cardioid r −1 1 sin . SOLUTION The cardioid (see Example 10.3.7) and the circle are sketched in Figure 5 and the desired region is shaded. The values of a and b in Formula 4 are deter­ mined by finding the points of intersection of the two curves. They intersect when 3 sin −1 1 sin . This gives sin −1 2, so −y6, 5y6. The desired area can be found by subtracting the area inside the cardioid between −y6 and −5y6 from the area inside the circle from y6 to 5y6. Thus

A −1 2 y y6 s3 sin d2 d 2 1 | 5y6 | 2 y | 5y6 y6 s1 1 sin d2 d

Since the region is symmetric about the vertical axis −y2, we can write A −2F 1 2 y y6 9 sin2 d 2 1 | y2 | 2 y | y2 y6 s1 1 2 sin 1 sin2 d d G −y y2 y6 s8 sin2 2 1 2 2 sin d d

−y y2 y6 s3 2 4 cos 2 2 2 sin d d fbecause sin2 −1 2s1 2 cos 2 dg

−3 2 2 sin 2 1 2 cos gy6 y2 − ■

Example 2 illustrates the procedure for finding the area of the region bounded by two polar curves. In general, let 5 be a region, as illustrated in Figure 6, that is bounded by curves with polar equations r −fs d, r −ts d, −a, and −b, where fs d > ts d > 0 and 0 , b 2 a < 2. The area A of 5 is found by subtracting the area inside r −ts d from the area inside r −fs d, so using Formula 3 we have A −y b a 1 2f fs dg2 d 2 y a 1 | b | 2fts dg2 d

−1 2 y | a (f fs dg2 2 fts dg2) d | b CAUTION The fact that a single point has many representations in polar coordinates sometimes makes it difficult to find all the points of intersection of two polar curves. For instance, it is obvious from Figure 5 that the circle and the cardioid have three points of intersection; however, in Example 2 we solved the equations r −3 sin and r −1 1 sin and found only two such points, ( 3 2, y6) and ( 3 2, 5y6). The origin is also a point of intersection, but we can’t find it by solving the equations of the curves because the origin has no single representation in polar coordinates that satisfies both equations. Notice that, when represented as s0, 0d or s0, d, the origin satisfies r −3 sin and so it lies on the circle; when represented as s0, 3y2d, it satisfies r −1 1 sin and so it lies on the cardioid. Think of two points moving along the curves as the parameter value increases from 0 to 2. On one curve the origin is reached at −0 and −; on the other curve it is reached at −3y2. The points don’t collide at the origin because they reach the origin at differ­ent times, but the curves intersect there nonetheless. (See also Exercises 10.1.55 – 57.) Thus, to find all points of intersection of two polar curves, it is recommended that you draw the graphs of both curves. It is especially convenient to use a graphing calculator or computer to help with this task. O ¨=5π 6 ¨=π 6 r=3 sin ¨

r=1+sin ¨

FIGURE 5

O ¨=b

¨=a r=f(¨)

r=g(¨)

FIGURE 6

EXAMPLE 3 Find all points of intersection of the curves r −cos 2 and r −1 2. SOLUTION If we solve the equations r −cos 2 and r −1 2 simultaneously, we get cos 2 −1 2 and, therefore, 2 −y3, 5y3, 7y3, 11y3. Thus the values of between 0 and 2 that satisfy both equations are −y6, 5y6, 7y6, 11y6. We have found four points of inter­section: (1 2, y6), (1 | 2, 5y6), (1 | 2, 7y6), and (1 | 2, 11y6). However, you can see from Figure 7 that the curves have four other points of inter­section—namely, (1 | 2, y3), (1 | 2, 2y3), (1 | 2, 4y3), and (1 2, 5y3). These can be found using symmetry or by noticing that another equation of the circle is r −21 2 and then solving the equations r −cos 2 and r −21 2 simultaneously. ■

■ Arc Length Recall from Section 10.3 that rectangular coordinates sx, yd and polar coordinates sr, d are related by the equations x −r cos , y −r sin . Regarding as a parameter allows us to write parametric equations for a polar curve r −fs d as follows.

5 x −r cos −fs d cos y −r sin −fs d sin

To find the length of a polar curve r −fs d, a ⩽ ⩽b, we start with Equations 5 and differentiate with respect to (using the Product Rule):

dx d −dr d cos 2 r sin dy d −dr d sin 1 r cos

Then, using cos2 1 sin2 −1, we have S dx d D 2 1S dy d D 2 −S dr d D 2 cos2 2 2r dr d cos sin 1 r 2 sin2

− 1 S dr d D 2 sin2 1 2r dr d sin cos 1 r 2 cos2 −S dr d D 2 1 r 2

Assuming that f9 is continuous, we can use Theorem 10.2.5 to write the arc length as

L −y b

a ÎS dx d D 2 1S dy d D 2 d

Therefore the length of a curve with polar equation r −fs d, a < < b, is

6 L −y b

a Îr 2 1S dr d D 2 d FIGURE 7 r=cos 2¨ 1 2 r= ” , ’ 1 2 π 3 ” , ’ 1 2 π 6

Parametric equations for a polar curve

EXAMPLE 4 Find the length of the cardioid r −1 1 sin . SOLUTION The cardioid is shown in Figure 8. (We sketched it in Example 10.3.7.) Its full length is given by the parameter interval 0 < < 2, so Formula 6 gives

L −y 2

0 Îr 2 1S dr d D 2 d −y 2 0 ss1 1 sin d2 1 cos2 d −y 2 0 s2 1 2 sin d

We could evaluate this integral by multiplying and dividing the integrand by s2 2 2 sin , or we could use mathematical software. In any event, we find that the length of the cardioid is L −8. ■

■ Tangents To find a tangent line to a polar curve r −fs d, we again regard as a parameter and write parametric equations for the curve following Equations 5:

x −r cos −fs d cos y −r sin −fs d sin

Then, using the method for finding the slope of a parametric curve (Equation 10.2.1) and the Product Rule, we have

7 dy dx − dy d dx d − dr d sin 1 r cos dr d cos 2 r sin We locate horizontal tangents by finding the points where dyyd −0 (provided that dxyd ± 0). Likewise, we locate vertical tangents at the points where dxyd −0 (provided that dyyd ± 0). Notice that if we are looking for tangent lines at the pole, then r −0 and Equation 7 simplifies to dy dx −tan if dr d ± 0

For instance, in Example 10.3.8 we found that r −cos 2 −0 when −y4 or 3y4. This means that the lines −y4 and −3y4 (or y −x and y −2x) are tangent lines to r −cos 2 at the origin.

EXAMPLE 5 (a) For the cardioid r −1 1 sin of Example 4, find the slope of the tangent line when −y3. (b) Find the points on the cardioid where the tangent line is horizontal or vertical.

SOLUTION Using Equation 7 with r −1 1 sin , we have

dy dx − dr d sin 1 r cos dr d cos 2 r sin −cos sin 1 s1 1 sin d cos cos cos 2 s1 1 sin d sin

−cos s1 1 2 sin d 1 2 2 sin2 2 sin − cos s1 1 2 sin d s1 1 sin ds1 2 2 sin d O

FIGURE 8 r −1 1 sin

(a) The slope of the tangent at the point where −y3 is

dy dx Z −y3 − cossy3df1 1 2 sinsy3dg f1 1 sinsy3dgf1 2 2 sinsy3dg − 1 | 2(1 1 s3 | ) (1 1 s3 | y2)(1 2 s3 | )

− 1 1 s3 (2 1 s3 | )(1 2 s3 | ) − 1 1 s3 21 2 s3 −21

(b) Observe that

dy d −cos s1 1 2 sin d −0 when − | 2 , 3 | 2 , 7 | 6 , 11 6

dx d −s1 1 sin ds1 2 2 sin d −0 when −3 2 , 6 , 5 6

Therefore there are horizontal tangents at the points s2, y2d, ( 1 2, 7y6), ( 1 2, 11y6) and vertical tangents at ( 3 2, y6) and ( 3 2, 5y6). When −3y2, both dyyd and dxyd are 0, so we must be careful. Using l’Hospital’s Rule, we have

lim ls3y2d2 dy dx −S lim l s3y2d2 1 1 2 sin 1 2 2 sin DS lim l s3y2d2 cos 1 1 sin D −21 3 lim l s3y2d2 cos 1 1 sin −21 3 lim l s3y2d2 2sin cos −`

By symmetry, lim l s3y2d1 dy dx −2`

Thus there is a vertical tangent line at the pole (see Figure 9). ■

NOTE Instead of having to remember Equation 7, we could employ the method used to derive it. For instance, in Example 5 we could have written parametric equations for the curve as x −r cos −s1 1 sin d cos −cos 1 1 2 sin 2

y −r sin −s1 1 sin d sin −sin 1 sin2 Then we have

dy dx −dyyd dxyd −cos 1 2 sin cos 2sin 1 cos 2 − cos 1 sin 2 2sin 1 cos 2

which is equivalent to our previous expression. ” , ’ ” , ’ | 5π | ” , ’ 6 3 2

7π 6 1 2 ” , ’ 11π 6 1 2 3 2 π 6 m=_1 ”1+ , ’ π 3 œ„3 2 ”2, ’ π 2

” ’ | 0, | 3π 2

FIGURE 9 Tangent lines for r −1 1 sin

10.4 Exercises

1–4 Find the area of the region that is bounded by the given curve and lies in the specified sector. 1. r −s2 , 0 < < y2 2. r −e , 3y4 < < 3y2 3. r −sin 1 cos , 0 < <

4. r −1y , y2 < < 2

5–8 Find the area of the shaded region. 5.

r@= sin 2¨ 6.

r=2+cos ¨

7.

r=4+3 sin ¨ 8.

r= œ„„„„ | ln ¨ | , 1¯¨¯2π

9–12 Sketch the curve and find the area that it encloses. 9. r −4 cos 10. r −2 1 2 cos

11. r −3 2 2 sin 12. r −2 sin 3

13–16 Graph the curve and find the area that it encloses. 13. r −2 1 sin 4 14. r −3 2 2 cos 4 15. r −s1 1 cos2s5 d 16. r −1 1 5 sin 6

17–21 Find the area of the region enclosed by one loop of the curve. 17. r −4 cos 3 18. r 2 −4 cos 2

19. r −sin 4 20. r −2 sin 5

21. r −1 1 2 sin (inner loop)

22. Find the area enclosed by the loop of the strophoid r −2 cos 2 sec .

23–28 Find the area of the region that lies inside the first curve and outside the second curve. 23. r −4 sin , r −2

24. r −1 2 sin , r −1 25. r 2 −8 cos 2 , r −2

26. r −1 1 cos , r −2 2 cos

27. r −3 cos , r −1 1 cos

28. r −3 sin , r −2 2 sin ; 29–34 Find the area of the region that lies inside both curves. 29. r −3 sin , r −3 cos

30. r −1 1 cos , r −1 2 cos

31. r −sin 2 , r −cos 2

32. r −3 1 2 cos , r −3 1 2 sin

33. r 2 −2 sin 2 , r −1

34. r −a sin , r −b cos , a . 0, b . 0

35. Find the area inside the larger loop and outside the smaller loop of the limaçon r −1 2 1 cos .

36. Find the area between a large loop and the enclosed small loop of the curve r −1 1 2 cos 3 .

37–42 Find all points of intersection of the given curves. 37. r −sin , r −1 2 sin

38. r −1 1 cos , r −1 2 sin

39. r −2 sin 2 , r −1

40. r − cos , r − sin 2

41. r 2 −2 cos 2 , r −1

42. r 2 −sin 2 , r 2 −cos 2

43–46 Find the area of the shaded region. 43. r=3+2 cos ¨

r=sin 2¨

44.

r=œ„2 cos ¨ r@=œ„3 sin 2¨

53–54 Find the exact length of the portion of the curve shown in blue. 53. r=3+3 sin ¨

54. r=¨+2

2

55–56 Find the exact length of the curve. Use a graph to determine the parameter interval. 55. r −cos4s y4d 56. r −cos2s y2d

57–58 Set up, but do not evaluate, an integral to find the length of the portion of the curve shown in blue. 57. r=cos(¨/5)

58. r=sin ¨ ¨

59–62 Use a calculator or computer to find the length of the curve correct to four decimal places. If necessary, graph the curve to determine the parameter interval. 59. One loop of the curve r −cos 2 60. r −tan , y6 < < y3 61. r −sins6 sin d 62. r −sins y4d ; 45.

r=3 cos ¨ r=1+cos ¨

46. r=1-2 sin ¨

47. The points of intersection of the cardioid r −1 1 sin and the spiral loop r −2 , 2y2 < < y2, can’t be found exactly. Use a graph to find the approximate values of at which the curves intersect. Then use these values to estimate the area that lies inside both curves.

48. When recording live performances, sound engineers often use a microphone with a cardioid pickup pattern because it suppresses noise from the audience. Suppose the microphone is placed 4 m from the front of the stage (as in the figure) and the boundary of the optimal pickup region is given by the cardioid r −8 1 8 sin , where r is measured in meters and the microphone is at the pole. The musicians want to know the area they will have on stage within the optimal

stage

audience microphone 12 m

4 m

49–52 Find the exact length of the polar curve. 49. r −2 cos , 0 < < 50. r −e y2, 0 < < y2

51. r − 2, 0 < < 2 52. r −2s1 1 cos d ;
